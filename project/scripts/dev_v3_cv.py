#!/usr/bin/env python
"""v3 DEVELOPMENT study on MIT-BIH DS1 ONLY (see experiments/PREREGISTRATION_ADDENDUM_v3.md section 2). DS2, SVDB and INCART are never touched.
Folds as in dev_baseline_cv.py: sorted DS1 record at position i -> fold i % 4; inner validation = training positions 3 and 11; seed 11.
CV score = mean over the modes {annotation, xqrs, pantompkins1985, hamilton2002} of the pooled F1_SV (unseen detectors are not used).
usage: dev_v3_cv.py lgbm|cnn  ARM1,ARM2,...  [workers] [outfile]"""
import sys, json, time, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np
MODES = ["annotation", "xqrs", "pantompkins1985", "hamilton2002"]

def job(args):
    from ecgdet.config import load_config
    from ecgdet.data.records import DS1
    from ecgdet.data.prepare import get_record
    from ecgdet.training.pool import TrainPool, VARIANTS
    from ecgdet.training.trainer import train_torch, TorchPredictor, fit_classical
    from ecgdet.evaluation.endtoend import evaluate_modes
    import torch; torch.set_num_threads(1)
    kind, arm, fold = args; cfg = load_config("v3"); ds1 = sorted(DS1); test_ids = [r for i, r in enumerate(ds1) if i % 4 == fold]; tr_all = [r for r in ds1 if r not in test_ids]
    va_ids = [tr_all[3], tr_all[11]]; tr_ids = [r for r in tr_all if r not in va_ids]
    tr = [get_record("mitdb", r, cfg) for r in tr_ids]; va = [get_record("mitdb", r, cfg) for r in va_ids]; te = [get_record("mitdb", r, cfg) for r in test_ids]
    seen = cfg["detectors"]["seen"]; ptr = TrainPool(tr, seen, cfg); pva = TrainPool(va, seen, cfg, offset_pools=ptr.offset_pools, offset_pools_roc=ptr.offset_pools_roc)
    if kind == "cnn": model, n_out, _ = train_torch("cnn", arm, ptr, pva, 11, cfg, threads=1); pred = TorchPredictor(model, n_out, tm=VARIANTS[arm].get("tm", False))
    else: pred, n_out = fit_classical("lgbm", arm, ptr, 11, cfg)
    pred.roc = bool(VARIANTS[arm].get("roc", False))
    modes = [m for m in MODES]
    o = evaluate_modes(pred, te, modes, "ref", cfg, tta=False, n_out=n_out)
    return kind, arm, fold, {m: (c.sum(0).tolist(), f.sum(0).tolist()) for (m, _), (c, f) in o.items()}

if __name__ == "__main__":
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    from ecgdet.evaluation.scoring import metrics_pooled
    kind = sys.argv[1]; arms = sys.argv[2].split(","); nw = int(sys.argv[3]) if len(sys.argv) > 3 else 4; outname = sys.argv[4] if len(sys.argv) > 4 else f"dev_cv_{kind}.json"
    jobs = [(kind, a, f) for a in arms for f in range(4)]; out = {}; t0 = time.time()
    with ProcessPoolExecutor(max_workers=nw, mp_context=mp.get_context("spawn")) as ex:
        for k, a, fold, r in ex.map(job, jobs):
            out.setdefault(a, {})[fold] = r; print(f"{k}:{a} fold {fold} done ({(time.time()-t0)/60:.1f} min)", flush=True)
    res = {}
    for a, folds in out.items():
        row = {}
        for mode in MODES:
            C = np.sum([np.array(folds[f][mode][0]) for f in folds], 0); F = np.sum([np.array(folds[f][mode][1]) for f in folds], 0); m = metrics_pooled(C, F)
            row[mode] = {"f1_sv": float(m["f1_sv"]), "f1": np.asarray(m["f1"]).round(3).tolist(), "se": np.asarray(m["se"]).round(3).tolist(), "ppv": np.asarray(m["ppv"]).round(3).tolist()}
        row["cv_score"] = float(np.mean([row[m]["f1_sv"] for m in MODES])); res[a] = row
        print(f"{kind}:{a} CV score {row['cv_score']:.4f} | " + " ".join(f"{m[:4]} {row[m]['f1_sv']:.3f}" for m in MODES), flush=True)
    p = Path(__file__).resolve().parents[1] / "results_v3" / outname; p.parent.mkdir(exist_ok=True); json.dump({"arms": arms, "results": res, "modes": MODES}, open(p, "w"), indent=1)
