"""Training of torch models and fitting of classical baselines; Predictor wrappers (with test-time offset ensembling)."""
from __future__ import annotations
import copy, time
import numpy as np
import torch, torch.nn as nn, torch.nn.functional as F
from ..config import set_seed
from ..models.cnn import build_model
from ..models.classical import fit_B1, fit_B2
from .pool import TrainPool, VARIANTS, class_weights

class TorchPredictor:
    def __init__(self, model: nn.Module, n_out: int, device="cpu"):
        self.model, self.n_out, self.device = model.to(device).eval(), n_out, device
    @torch.no_grad()
    def predict_proba(self, w: np.ndarray, rr: np.ndarray, bs: int = 4096) -> np.ndarray:
        out = np.empty((len(w), self.n_out), dtype=np.float32)
        for i in range(0, len(w), bs):
            x = torch.from_numpy(w[i:i + bs]).unsqueeze(1).to(self.device); r = torch.from_numpy(rr[i:i + bs]).to(self.device)
            out[i:i + bs] = F.softmax(self.model(x, r), 1).cpu().numpy()
        return out

def train_torch(arch: str, variant: str, pool_tr: TrainPool, pool_val: TrainPool, seed: int, cfg: dict, log=None, threads: int = 1):
    torch.set_num_threads(threads); set_seed(seed)
    tc = cfg["train"]; n_out = 5 if VARIANTS[variant]["x"] else 4
    model = build_model(arch, n_out, tc.get("dropout", 0.3), tc.get("inorm", False)); cwp = tc.get("cw_power", 0.5)
    rng = np.random.default_rng(seed); vrng = np.random.default_rng(999)
    val = pool_val.draw(variant, vrng); wv = torch.from_numpy(pool_val.windows(val["idx"])).unsqueeze(1); rv = torch.from_numpy(val["rr"]); yv = torch.from_numpy(val["y"])
    d0 = pool_tr.draw(variant, np.random.default_rng(seed + 1)); cw = torch.from_numpy(class_weights(d0["y"], n_out, cwp))
    steps = tc["epochs"] * int(np.ceil(len(d0["y"]) / tc["batch"]))
    opt = torch.optim.AdamW(model.parameters(), lr=tc["lr"], weight_decay=tc["wd"]); sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=tc["lr"], total_steps=steps + 5, pct_start=0.15)
    best, best_state, hist = 1e9, None, []
    for ep in range(tc["epochs"]):
        t0 = time.time(); d = pool_tr.draw(variant, rng); n = len(d["y"]); perm = rng.permutation(n); model.train(); tl = 0.0
        for i in range(0, n, tc["batch"]):
            b = perm[i:i + tc["batch"]]
            x = torch.from_numpy(pool_tr.windows(d["idx"][b])).unsqueeze(1)
            x = x * torch.empty(len(b), 1, 1).uniform_(*tc["amp_scale"]) + tc["noise_sd"] * torch.randn_like(x)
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
    n_out = 5 if VARIANTS[variant]["x"] else 4
    d = pool_tr.draw(variant, np.random.default_rng(seed + 1)); w = pool_tr.windows(d["idx"]); cw = class_weights(d["y"], n_out, cfg["train"].get("cw_power", 0.5)); sw = cw[d["y"]]
    if kind == "logreg": return fit_B1(w, d["rr"], d["y"], sw, n_out), n_out
    return fit_B2(w, d["rr"], d["y"], sw, n_out, seed), n_out
