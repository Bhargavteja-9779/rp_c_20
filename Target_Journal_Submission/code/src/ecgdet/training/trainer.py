"""Training of torch models and fitting of classical baselines; Predictor wrappers (with test-time offset ensembling)."""
from __future__ import annotations
import copy, time
import numpy as np
import torch, torch.nn as nn, torch.nn.functional as F
from ..config import set_seed
from ..models.cnn import build_model
from ..models.classical import fit_B1, fit_B2
from .pool import TrainPool, VARIANTS, class_weights

def _tm_input(w0: torch.Tensor, T: torch.Tensor) -> torch.Tensor:
    """Two-channel template input: [beat, beat - record template]. w0, T: (B,252)."""
    return torch.stack([w0, w0 - T], 1)

class TorchPredictor:
    def __init__(self, model: nn.Module, n_out: int, device="cpu", tm: bool = False):
        self.model, self.n_out, self.device, self.tm = model.to(device).eval(), n_out, device, tm
    @torch.no_grad()
    def predict_proba(self, w: np.ndarray, rr: np.ndarray, bs: int = 4096) -> np.ndarray:
        """w: (N,252), or (N,2,252) = [beat window, record template] for template variants."""
        out = np.empty((len(w), self.n_out), dtype=np.float32)
        for i in range(0, len(w), bs):
            wb = torch.from_numpy(np.ascontiguousarray(w[i:i + bs])); x = (_tm_input(wb[:, 0], wb[:, 1]) if self.tm else wb.unsqueeze(1)).to(self.device); r = torch.from_numpy(rr[i:i + bs]).to(self.device)
            out[i:i + bs] = F.softmax(self.model(x, r), 1).cpu().numpy()
        return out

def train_torch(arch: str, variant: str, pool_tr: TrainPool, pool_val: TrainPool, seed: int, cfg: dict, log=None, threads: int = 1):
    torch.set_num_threads(threads); set_seed(seed)
    tc = cfg["train"]; n_out = 5 if VARIANTS[variant]["x"] else 4; tm = VARIANTS[variant].get("tm", False)
    model = build_model(arch, n_out, tc.get("dropout", 0.3), tc.get("inorm", False), in_ch=2 if tm else 1); cwp = tc.get("cw_power", 0.5)
    rng = np.random.default_rng(seed); vrng = np.random.default_rng(999)
    val = pool_val.draw(variant, vrng); wv0, Tv = pool_val.inputs(val); wv = _tm_input(torch.from_numpy(wv0), torch.from_numpy(Tv)) if tm else torch.from_numpy(wv0).unsqueeze(1); rv = torch.from_numpy(val["rr"]); yv = torch.from_numpy(val["y"])
    d0 = pool_tr.draw(variant, np.random.default_rng(seed + 1)); cw = torch.from_numpy(class_weights(d0["y"], n_out, cwp))
    steps = tc["epochs"] * int(np.ceil(len(d0["y"]) / tc["batch"]))
    opt = torch.optim.AdamW(model.parameters(), lr=tc["lr"], weight_decay=tc["wd"]); sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=tc["lr"], total_steps=steps + 5, pct_start=0.15)
    best, best_state, hist = 1e9, None, []
    for ep in range(tc["epochs"]):
        t0 = time.time(); d = pool_tr.draw(variant, rng); n = len(d["y"]); perm = rng.permutation(n); model.train(); tl = 0.0
        for i in range(0, n, tc["batch"]):
            b = perm[i:i + tc["batch"]]
            w0, Tb = pool_tr.inputs(d, b); x = torch.from_numpy(w0).unsqueeze(1)
            sc = torch.empty(len(b), 1, 1).uniform_(*tc["amp_scale"]); x = x * sc + tc["noise_sd"] * torch.randn_like(x)
            if tm: x = _tm_input(x[:, 0], torch.from_numpy(Tb) * sc[:, 0])                  # the template is scaled with the beat; noise only on the beat channel
            loss = F.cross_entropy(model(x, torch.from_numpy(d["rr"][b])), torch.from_numpy(d["y"][b]), weight=cw)
            opt.zero_grad(set_to_none=True); loss.backward(); opt.step(); sched.step(); tl += float(loss.detach()) * len(b)
        model.eval()
        with torch.no_grad(): vl = float(F.cross_entropy(torch.cat([model(wv[j:j + 4096], rv[j:j + 4096]) for j in range(0, len(yv), 4096)]), yv, weight=cw))
        hist.append({"epoch": ep, "train_loss": tl / n, "val_loss": vl, "sec": time.time() - t0})
        if vl < best: best, best_state = vl, copy.deepcopy(model.state_dict())
        if log: log(f"[{arch}/{variant}/s{seed}] ep{ep} train {tl/n:.4f} val {vl:.4f} ({time.time()-t0:.0f}s)")
    model.load_state_dict(best_state)
    return model, n_out, hist

def fit_classical(kind: str, variant: str, pool_tr: TrainPool, seed: int, cfg: dict):
    from ..models.classical import morph_scalars
    n_out = 5 if VARIANTS[variant]["x"] else 4; tm = VARIANTS[variant].get("tm", False)
    d = pool_tr.draw(variant, np.random.default_rng(seed + 1)); w, T = pool_tr.inputs(d)
    if tm: w = np.stack([w, T], 1)
    cw = class_weights(d["y"], n_out, cfg["train"].get("cw_power", 0.5)); sw = cw[d["y"]]
    if kind == "logreg": return fit_B1(w, d["rr"], d["y"], sw, n_out), n_out
    assert not (tm and kind != "lgbm"), "template features are implemented for LightGBM and the CNN only"
    return fit_B2(w, d["rr"], d["y"], sw, n_out, seed, tm=tm), n_out
