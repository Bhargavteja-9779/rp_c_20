#!/usr/bin/env python
"""Addendum v4, H14: is a label-free indicator of a detector's record-level offset predictive of the detector-induced loss of a classifier?
Indicator z(r,d) = |o_det(r,d) - o_train| : o_det = ROC offset of detector d's own centres on record r (no labels); o_train = median ROC offset of the ANNOTATION
centres over the DS1 training records (the annotation convention the classifier was trained on).
Outcome L(r,d,model) = misclassification rate among matched reference beats (confusion columns 0-4) in detector mode - the same in annotation mode, seed-averaged;
records with < 50 matched beats in either mode are dropped.
Statistic: Spearman rho between z and L, pooled over detectors, per database; 95 % record-cluster bootstrap interval (B = 2000, seed 20261217).
POST HOC (not in the addendum, added after the H14 result for the ROC+TM models was seen): the same statistic for a second label-free indicator, the within-record scatter sd(r,d) = SD_i (snap(c_i) - c_i) of the detector centres.
Models: v1 standard LightGBM, v2 standard CNN, v3 ROC+TM LightGBM and CNN. Writes results_v4/loss_indicator.json."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np
from scipy.stats import rankdata
from ecgdet.config import load_config
from ecgdet.data.records import records_for
from ecgdet.data.prepare import get_record
from ecgdet.pipeline import _count_table
from ecgdet.data.records import split_validation
from ecgdet.preprocessing.record_rel import roc_offset
from ecgdet.preprocessing.detectors import DETECTORS
from ecgdet.analysis import load_all

cfg4 = load_config("v4"); half = int(round(cfg4["signal"]["snap_win_ms"] * cfg4["signal"]["fs"] / 1000)); B, seed = cfg4["bootstrap"]["B"], cfg4["bootstrap"]["seed"]
stores = {"v1": load_all(load_config("full")), "v2": load_all(load_config("v2")), "v3": load_all(load_config("v3"))}
names = stores["v3"][2]; excl = {str(x) for x in cfg4["data"]["ds2_primary_exclude"]}
tr_ids, _ = split_validation(cfg4, _count_table(cfg4))
o_train = float(np.median([roc_offset(r.bp, np.sort(r.ref_pos), half) for r in (get_record("mitdb", i, cfg4) for i in tr_ids)])); print("o_train (samples):", o_train, "from", len(tr_ids), "training records", flush=True)
SEEN = ["xqrs", "pantompkins1985", "hamilton2002"]
def spearman(x, y): return float(np.corrcoef(rankdata(x), rankdata(y))[0, 1])
def merr(conf):                                      # [R,4,6] seed-mean -> (matched-beat error [R], matched [R])
    m = conf[:, :, :5].sum((1, 2)); ok = np.stack([conf[:, k, k] for k in range(4)], 1).sum(1)
    return 1 - ok / np.maximum(m, 1), m
MODELS = {"LightGBM standard (v1)": ("v1", "lgbm:base"), "CNN standard (v2)": ("v2", "cnn:base"), "LightGBM ROC+TM (v3)": ("v3", "lgbm:ROCTM"), "CNN ROC+TM (v3)": ("v3", "cnn:ROCTM")}
out = {"o_train": o_train, "n_train_records": len(tr_ids), "models": {}, "z_mean": {}}; rng = np.random.default_rng(seed)
for dbk, db, split in (("ds2", "mitdb", "ds2"), ("svdb", "svdb", None), ("incartdb", "incartdb", None)):
    recs = [get_record(db, r, cfg4) for r in records_for(db, cfg4, split)]; nm = [r.name for r in recs]
    z = {d: np.array([abs(roc_offset(r.bp, np.sort(np.asarray(r.det[d], dtype=np.int64)), half) - o_train) for r in recs], dtype=float) for d in DETECTORS}
    from ecgdet.preprocessing.signal import snap_to_fiducial
    def _sd(r, d):
        c = np.sort(np.asarray(r.det[d], dtype=np.int64)); return float(np.std(snap_to_fiducial(r.bp, c, half) - c)) if len(c) >= 5 else 0.0
    sdv = {d: np.array([_sd(r, d) for r in recs]) for d in DETECTORS}
    out["z_mean"][dbk] = {d: float(z[d].mean()) for d in DETECTORS}; out.setdefault("sd_mean", {})[dbk] = {d: float(sdv[d].mean()) for d in DETECTORS}
    for mname, (src, key) in MODELS.items():
        S = stores[src][0][key][dbk]; ann = np.stack(S["annotation"]["conf"]).mean(0); Ea, Ma = merr(ann)
        for dset_name, dset, ind in (("seen", SEEN, z), ("all5", DETECTORS, z), ("sd_posthoc_seen", SEEN, sdv), ("sd_posthoc_all5", DETECTORS, sdv)):
            X, Y, G = [], [], []
            for d in dset:
                C = np.stack(S[d]["conf"]).mean(0); Ed, Md = merr(C); keep = (Ma >= 50) & (Md >= 50)
                X += list(ind[d][keep]); Y += list((Ed - Ea)[keep]); G += list(np.where(keep)[0])
            X, Y, G = np.array(X), np.array(Y), np.array(G); R = len(recs); rho = spearman(X, Y); bs = []
            by = {g: np.where(G == g)[0] for g in np.unique(G)}; ug = np.array(list(by))
            for _ in range(B):
                sel = np.concatenate([by[g] for g in rng.choice(ug, len(ug))]); bs.append(spearman(X[sel], Y[sel]))
            if dset_name in ("seen", "sd_posthoc_seen"): out.setdefault("pairs", {}).setdefault(mname, {}).setdefault(dset_name, {})[dbk] = {"x": [float(v) for v in X], "y": [float(v) for v in Y]}      # for the scatter figure
            out["models"].setdefault(mname, {}).setdefault(dset_name, {})[dbk] = {"rho": rho, "ci95": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], "n_pairs": int(len(X)), "n_records": int(len(ug)), "mean_loss": float(Y.mean())}
            print(mname, dset_name, dbk, round(rho, 3), [round(float(np.percentile(bs, q)), 3) for q in (2.5, 97.5)], len(X), flush=True)
Path(cfg4["paths"]["results"]).mkdir(exist_ok=True); json.dump(out, open(Path(cfg4["paths"]["results"]) / "loss_indicator.json", "w"), indent=1)
