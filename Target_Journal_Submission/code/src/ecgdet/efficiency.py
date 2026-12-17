"""Stage: computational cost (parameters, FLOPs, size, latency, throughput) and detector run-time."""
from __future__ import annotations
import json, time, io
from pathlib import Path
import numpy as np
import torch
from .models.cnn import build_model, count_params, count_flops
from .models.classical import fit_B2, fit_B1
from .data.prepare import get_record
from .preprocessing.detectors import DETECTORS, detect
from .preprocessing.windows import RR_DIM
from .pipeline import log

def _time(fn, reps=7, warm=2):
    for _ in range(warm): fn()
    t = []
    for _ in range(reps):
        t0 = time.perf_counter(); fn(); t.append(time.perf_counter() - t0)
    return float(np.median(t))

def stage_efficiency(cfg: dict) -> dict:
    torch.set_num_threads(1); out = {"hardware": {"cpu_threads_used": 1, "torch": torch.__version__}, "models": {}, "detectors": {}}
    L = cfg["window"]["left"] + cfg["window"]["right"]; bs = 1024
    x1, r1 = torch.randn(1, 1, L), torch.randn(1, RR_DIM); xb, rb = torch.randn(bs, 1, L), torch.randn(bs, RR_DIM)
    for arch in ["cnn", "resnet", "tiny"]:
        for n_out in (4, 5):
            m = build_model(arch, n_out).eval(); buf = io.BytesIO(); torch.save(m.state_dict(), buf)
            with torch.no_grad():
                lat1 = _time(lambda: m(x1, r1), reps=30); latb = _time(lambda: m(xb, rb), reps=5)
            out["models"][f"{arch}_out{n_out}"] = {"params": count_params(m), "flops_per_window": count_flops(m, L), "size_kb": buf.tell() / 1024,
                "latency_ms_batch1": lat1 * 1e3, "throughput_beats_per_s_batch1024": bs / latb}
    # DAT test-time ensembling costs 3 forward passes per beat
    for arch in ["cnn", "resnet", "tiny"]:
        base = out["models"][f"{arch}_out4"]; dat = out["models"][f"{arch}_out5"]
        out["models"][f"{arch}_DAT_T3"] = {"flops_per_beat": 3 * dat["flops_per_window"], "ratio_flops_vs_base": 3 * dat["flops_per_window"] / base["flops_per_window"],
            "ratio_latency_vs_base_batch1": 3 * dat["latency_ms_batch1"] / base["latency_ms_batch1"], "extra_params_vs_base": dat["params"] - base["params"]}
    # LightGBM / logistic regression inference time (fit on synthetic data only for timing)
    rng = np.random.default_rng(0); w = rng.normal(size=(2000, L)).astype(np.float32); rr = rng.normal(size=(2000, RR_DIM)).astype(np.float32); y = rng.integers(0, 4, 2000); sw = np.ones(2000)
    for name, fit in [("lgbm", lambda: fit_B2(w, rr, y, sw, 4, 0)), ("logreg", lambda: fit_B1(w, rr, y, sw, 4))]:
        p = fit(); t = _time(lambda: p.predict_proba(w[:1024], rr[:1024]), reps=5)
        out["models"][name] = {"throughput_beats_per_s_batch1024": 1024 / t, "latency_ms_per_beat_batched": t / 1024 * 1e3}
    # detector run time on a 10-minute MIT-BIH excerpt (pre-processed signal)
    rec = get_record("mitdb", 100, cfg); sig = rec.sig[: cfg["signal"]["fs"] * 600]
    for d in DETECTORS:
        t = _time(lambda: detect(d, sig, cfg["signal"]["fs"]), reps=3, warm=1)
        out["detectors"][d] = {"sec_per_10min": t, "realtime_factor": 600 / t}
    json.dump(out, open(Path(cfg["paths"]["results"]) / "efficiency.json", "w"), indent=1); log(cfg, "efficiency done")
    return out
