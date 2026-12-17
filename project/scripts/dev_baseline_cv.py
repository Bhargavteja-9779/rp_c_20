#!/usr/bin/env python
"""DEVELOPMENT study on MIT-BIH DS1 ONLY (record-grouped 4-fold cross-validation; DS2, SVDB and INCART are never touched).
Question: is the pre-registered neural training recipe (v1) a competitive baseline, or do simple regularisation / class-weight changes help the *standard* model?
Folds are fixed ex ante: sorted DS1 record at position i -> fold i % 4. Inner validation (epoch selection) = training records at positions 3 and 11."""
import sys, json, copy, time, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np

RECIPES = {
    "R0_v1":            dict(cw_power=0.5, wd=1e-4, dropout=0.3, epochs=12),
    "R1_cw0":           dict(cw_power=0.0, wd=1e-4, dropout=0.3, epochs=12),
    "R2_cw025":         dict(cw_power=0.25, wd=1e-4, dropout=0.3, epochs=12),
    "R3_reg":           dict(cw_power=0.5, wd=1e-2, dropout=0.5, epochs=12),
    "R4_cw0_reg_e6":    dict(cw_power=0.0, wd=1e-2, dropout=0.5, epochs=6),
    "R5_e5":            dict(cw_power=0.5, wd=1e-4, dropout=0.3, epochs=5),
    "R6_inorm":         dict(cw_power=0.5, wd=1e-4, dropout=0.3, epochs=12, inorm=True),      # added post-hoc (deviation 11)
    "R7_reg_inorm":     dict(cw_power=0.5, wd=1e-2, dropout=0.5, epochs=12, inorm=True),
}
def job(args):
    from ecgdet.config import load_config
    from ecgdet.data.records import DS1
    from ecgdet.data.prepare import get_record
    from ecgdet.training.pool import TrainPool
    from ecgdet.training.trainer import train_torch, TorchPredictor, fit_classical
    from ecgdet.evaluation.endtoend import evaluate_modes
    import torch; torch.set_num_threads(1)
    kind, name, fold = args; cfg = load_config("full"); ds1 = sorted(DS1); test_ids = [r for i, r in enumerate(ds1) if i % 4 == fold]; tr_all = [r for r in ds1 if r not in test_ids]
    va_ids = [tr_all[3], tr_all[11]]; tr_ids = [r for r in tr_all if r not in va_ids]
    tr = [get_record("mitdb", r, cfg) for r in tr_ids]; va = [get_record("mitdb", r, cfg) for r in va_ids]; te = [get_record("mitdb", r, cfg) for r in test_ids]
    seen = cfg["detectors"]["seen"]; ptr = TrainPool(tr, seen, cfg); pva = TrainPool(va, seen, cfg, offset_pools=ptr.offset_pools)
    rc = RECIPES[name]; cfg["train"].update(rc); cfg["train"].setdefault("inorm", False)
    if kind == "cnn": model, n_out, _ = train_torch("cnn", "base", ptr, pva, 11, cfg, threads=1); pred = TorchPredictor(model, n_out)
    else: pred, n_out = fit_classical("lgbm", "base", ptr, 11, cfg)
    o = evaluate_modes(pred, te, ["annotation", "xqrs"], "ref", cfg, tta=False, n_out=n_out)
    return kind, name, fold, {m: (c.sum(0).tolist(), f.sum(0).tolist()) for (m, _), (c, f) in o.items()}

if __name__ == "__main__":
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    from ecgdet.evaluation.scoring import metrics_pooled
    nw = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    sel = sys.argv[2].split(",") if len(sys.argv) > 2 else list(RECIPES)                  # recipes to run (default: all)
    outname = sys.argv[3] if len(sys.argv) > 3 else "dev_baseline_cv.json"
    jobs = [("cnn", n, f) for n in sel for f in range(4)] + ([("lgbm", n, f) for n in ("R0_v1", "R1_cw0") for f in range(4)] if len(sys.argv) <= 2 else [])
    out = {}; t0 = time.time()
    with ProcessPoolExecutor(max_workers=nw, mp_context=mp.get_context("spawn")) as ex:
        for kind, name, fold, r in ex.map(job, jobs):
            out.setdefault(f"{kind}:{name}", {})[fold] = r; print(f"{kind}:{name} fold {fold} done ({(time.time()-t0)/60:.1f} min)", flush=True)
    res = {}
    for key, folds in out.items():
        row = {}
        for mode in ("annotation", "xqrs"):
            C = np.sum([np.array(folds[f][mode][0]) for f in folds], 0); F = np.sum([np.array(folds[f][mode][1]) for f in folds], 0); m = metrics_pooled(C, F)
            row[mode] = {"f1_sv": float(m["f1_sv"]), "se": m["se"].round(3).tolist(), "ppv": m["ppv"].round(3).tolist()}
        row["mean_f1_sv"] = 0.5 * (row["annotation"]["f1_sv"] + row["xqrs"]["f1_sv"]); res[key] = row; print(key, round(row["mean_f1_sv"], 3), row["annotation"]["se"], row["annotation"]["ppv"])
    p = Path(__file__).resolve().parents[1] / "results" / outname; json.dump({"recipes": {k: RECIPES[k] for k in sel}, "results": res}, open(p, "w"), indent=1)
