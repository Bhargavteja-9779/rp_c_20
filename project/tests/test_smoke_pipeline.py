"""End-to-end smoke test on synthetic records: training -> detector-in-the-loop evaluation -> metrics (a trained tiny model must beat chance)."""
import copy, numpy as np
from ecgdet.config import load_config
from ecgdet.training.pool import TrainPool
from ecgdet.training.trainer import train_torch, TorchPredictor, fit_classical
from ecgdet.evaluation.endtoend import evaluate_modes
from ecgdet.evaluation.scoring import metrics_from_counts
from test_core import _synthetic_record

def test_train_and_evaluate_synthetic():
    cfg = copy.deepcopy(load_config("quick")); cfg["train"]["epochs"] = 15; cfg["train"]["batch"] = 32
    seen = ["xqrs", "pantompkins1985", "hamilton2002"]
    tr = TrainPool([_synthetic_record(i, 120) for i in range(3)], seen, cfg); va = TrainPool([_synthetic_record(9, 120)], seen, cfg, offset_pools=tr.offset_pools)
    model, n_out, hist = train_torch("tiny", "JX", tr, va, seed=1, cfg=cfg); assert n_out == 5 and len(hist) == 15 and hist[-1]["train_loss"] < hist[0]["train_loss"]
    te = [_synthetic_record(20, 100)]; o = evaluate_modes(TorchPredictor(model, n_out), te, ["annotation", "xqrs", "hamilton2002"], "ref", cfg, tta=True, n_out=n_out)
    assert set(o) == {(m, f) for m in ["annotation", "xqrs", "hamilton2002"] for f in (0, 1)}
    for (mode, f), (conf, fp) in o.items():
        m = metrics_from_counts(conf, fp); assert m["se"][0] > 0.9 and m["se"][2] > 0.9, (mode, f, m["se"])             # N and V are trivially separable
    conf, fp = o[("xqrs", 0)]; assert conf[..., 5].sum() == 0                                                              # xqrs detects every synthetic beat

def test_classical_fit_runs():
    cfg = load_config("quick"); seen = ["xqrs", "hamilton2002"]; tr = TrainPool([_synthetic_record(i, 120) for i in range(2)], seen, cfg)
    pred, n_out = fit_classical("lgbm", "JX", tr, 1, cfg); w = tr.windows(tr.draw("base", np.random.default_rng(0))["idx"][:50]); rr = np.ones((50, 7), np.float32)
    assert pred.predict_proba(w, rr).shape == (50, 5)
