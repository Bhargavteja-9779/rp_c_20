"""Addendum v6 analysis (wearable chest patch, Icentia11k): H17a-d (replication of H15 with the same code), H18a-c (self-check and confidence referral on the new database)
plus the declared descriptive items (cohort table, Q share, reference-offset distribution, per-patient comparison). Inference results come from results_v6 (counts/, segments/, segments_posthoc/)."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from .pipeline import log, _v5_records
from .preprocessing.detectors import DETECTORS
from .preprocessing.signal import snap_to_fiducial
from .evaluation.scoring import metrics_pooled
from .analysis_v5 import stage_analysis_v5, stage_analysis_v5_posthoc, _load_fresh, FLAG, SEEN

RENAME = {"H15a": "H17a", "H15b": "H17b", "H15c": "H17c", "H15d": "H17d"}
HYP = {"H17a": ["H17a_cnn_ROCTM_vs_standard"], "H17b": ["H17b_lgbm_ROCTM_vs_standard"], "H17c": ["H17c_lgbm_RJXTM_vs_DAT"], "H17d": ["H17d_tiny_ROCTM_vs_standard", "H17d_resnet_ROCTM_vs_standard"]}

def _verdicts(st: list) -> dict:
    out = {}
    for h, names in HYP.items():
        for nm in names:
            rows = [r for r in st if r["ctype"] == nm and r["mode"] != "annotation"]; est = [r["f1_V"]["estimate"] for r in rows]; lo = [r["f1_V"]["ci_lo"] for r in rows]; ph = [r["f1_V"].get("p_holm") for r in rows]
            n_pos = int(sum(e > 0 for e in est)); n_str = int(sum(l > 0 for l in lo))
            out[nm] = {"hypothesis": h, "n_cells": len(rows), "n_pos": n_pos, "n_ci_pos": n_str, "n_holm_sig_pos": int(sum((p is not None and p < 0.05 and e > 0) for p, e in zip(ph, est))), "supported": n_pos >= 4, "strictly_supported": bool(n_pos >= 4 and n_str >= 3),
                       "modes": [r["mode"] for r in rows], "estimate": est, "ci_lo": lo, "ci_hi": [r["f1_V"]["ci_hi"] for r in rows]}
    return out

def _referral_verdicts(ref: dict, base: dict, db: str) -> dict:
    cells = ref["cells"][db]; out = {"H18a": {}, "H18b": {}}
    for arm in ("lgbm:base", "cnn:base"):
        d = [cells[det]["q"]["0.2"][arm]["delta"] for det in SEEN]; out["H18a"][arm] = {"delta20": d, "n_pos": int(sum(x > 0 for x in d)), "ci": [cells[det]["q"]["0.2"][arm]["ci"] for det in SEEN]}
    for arm in ("lgbm:base", "cnn:base"):
        d = [base["cells"][db][det]["confidence"][arm] for det in SEEN]; out["H18b"][arm] = {"delta20": d, "n_pos": int(sum(x > 0 for x in d))}
    out["H18a"]["met"] = bool(all(out["H18a"][a]["n_pos"] >= 2 for a in ("lgbm:base", "cnn:base"))); out["H18b"]["met"] = bool(out["H18b"]["lgbm:base"]["n_pos"] >= 2)
    return out

def _cohort(cfg, res: Path) -> dict:
    fdb = cfg["fresh_db"]; recs = _v5_records(cfg, [fdb])[fdb]; half = int(round(cfg["signal"]["snap_win_ms"] * cfg["signal"]["fs"] / 1000)); rows = []; offs = []
    for r in recs:
        cls = r.ref_cls; ann = r.ref_pos; o = snap_to_fiducial(r.bp, ann, half) - ann if len(ann) else np.zeros(0, np.int64); offs.append(o)
        rows.append({"record": r.name, "seconds": float(len(r.sig) / cfg["signal"]["fs"]), "N": int((cls == 0).sum()), "S": int((cls == 1).sum()), "V": int((cls == 2).sum()), "F": int((cls == 3).sum()), "Q": int((cls == 4).sum()), "q_share": float((cls == 4).mean()) if len(cls) else float("nan"),
                     "offset_median": float(np.median(o)) if len(o) else float("nan"), "offset_mad": float(1.4826 * np.median(np.abs(o - np.median(o)))) if len(o) else float("nan"), "n_det": {d: int(len(r.det[d])) for d in DETECTORS}})
    a = np.concatenate(offs); return {"records": rows, "offset_pooled": {"median": float(np.median(a)), "p05": float(np.percentile(a, 5)), "p95": float(np.percentile(a, 95)), "mad": float(1.4826 * np.median(np.abs(a - np.median(a))))}, "q_share_pooled": float(sum(x["Q"] for x in rows) / max(sum(x["N"] + x["S"] + x["V"] + x["F"] + x["Q"] for x in rows), 1))}

def _per_patient(cfg, res: Path) -> dict:
    """Per-patient F1_V (mean over seeds) of both arms of every H17 comparison, for the five detectors: among the patients with >= 10 V beats, how many have a higher (by more than 0.01), a lower or a tied F1_V with the record-relative arm."""
    seeds = cfg["seeds"]["main"]; modes = DETECTORS; fdb = cfg["fresh_db"]; names = json.load(open(res / "counts" / "_records.json"))[fdb]; out = {}
    pairs = {"H17a": ("cnn:ROCTM", "cnn:base"), "H17b": ("lgbm:ROCTM", "lgbm:base"), "H17c": ("lgbm:RJXTM", "lgbm:JX"), "H17d_tiny": ("tiny:ROCTM", "tiny:base"), "H17d_resnet": ("resnet:ROCTM", "resnet:base")}
    for h, (a, b) in pairs.items():
        A = _load_fresh(res, seeds, a, FLAG.get(a, 0), modes, fdb); Bm = _load_fresh(res, seeds, b, FLAG.get(b, 0), modes, fdb); rows = {}
        for mode in modes:
            ca, fa = A[mode]; cb, fb = Bm[mode]; per = []
            for i, nm in enumerate(names):
                nv = int(ca[0, i, 2].sum())
                if nv < 10: continue
                fa_ = metrics_pooled(ca[:, i], fa[:, i])["f1"][:, 2].mean(); fb_ = metrics_pooled(cb[:, i], fb[:, i])["f1"][:, 2].mean(); per.append({"record": nm, "n_V": nv, "f1_a": float(fa_), "f1_b": float(fb_)})
            rows[mode] = {"patients": per, "n_better": int(sum(p["f1_a"] - p["f1_b"] > 0.01 for p in per)), "n_worse": int(sum(p["f1_b"] - p["f1_a"] > 0.01 for p in per)), "n_tied": int(sum(abs(p["f1_a"] - p["f1_b"]) <= 0.01 for p in per)), "n": len(per)}
        out[h] = {"a": a, "b": b, "modes": rows}
    return out

def _loo(cfg, res: Path) -> dict:
    """POST HOC (not declared in addendum v6): leave-one-patient-out. For every H17 comparison and detector, the pooled difference in F1_V (record-relative arm minus standard arm, seed-mean) recomputed with each patient left out in turn:
    the smallest and largest of the 12 values, the number of leave-one-out differences above 0, the patient whose removal lowers the difference most, and per patient the change in the number of false V labels (non-V beats and false detections labelled V; positive = fewer with the record-relative arm)."""
    seeds = cfg["seeds"]["main"]; fdb = cfg["fresh_db"]; names = json.load(open(res / "counts" / "_records.json"))[fdb]; out = {}
    pairs = {"H17a": ("cnn:ROCTM", "cnn:base"), "H17b": ("lgbm:ROCTM", "lgbm:base"), "H17c": ("lgbm:RJXTM", "lgbm:JX"), "H17d_tiny": ("tiny:ROCTM", "tiny:base"), "H17d_resnet": ("resnet:ROCTM", "resnet:base")}
    f1v = lambda c, f: float(metrics_pooled(c.sum(1), f.sum(1))["f1"][:, 2].mean())
    for h, (a, b) in pairs.items():
        A = _load_fresh(res, seeds, a, FLAG.get(a, 0), DETECTORS, fdb); Bm = _load_fresh(res, seeds, b, FLAG.get(b, 0), DETECTORS, fdb); out[h] = {}
        for m in DETECTORS:
            ca, fa = A[m]; cb, fb = Bm[m]; full = f1v(ca, fa) - f1v(cb, fb); loo = []
            for i in range(len(names)):
                k = [j for j in range(len(names)) if j != i]; loo.append(f1v(ca[:, k], fa[:, k]) - f1v(cb[:, k], fb[:, k]))
            w = int(np.argmin(loo)); fpv = lambda c, f, i: float((c[:, i, [0, 1, 3], 2].sum(-1) + f[:, i, 2]).mean())                     # non-V beats labelled V + false detections labelled V (seed mean)
            out[h][m] = {"pooled": full, "loo_min": float(min(loo)), "loo_max": float(max(loo)), "n_loo_pos": int(sum(x > 0 for x in loo)), "worst_patient": names[w], "loo": [float(x) for x in loo],
                         "false_v_removed": [fpv(cb, fb, i) - fpv(ca, fa, i) for i in range(len(names))]}
    return out

def _loo_referral(cfg, res: Path) -> dict:
    """POST HOC: leave-one-patient-out for the referral outcome of the standard LightGBM and CNN with the seen detectors: for the declared score C and for the classifier's own confidence, the change in F1_V at q = 20 %
    recomputed after removing each patient (the ranking is recomputed on the remaining segments)."""
    from .analysis_v5 import _c_score, _ref_top, _f1
    seeds = cfg["seeds"]["main"]; fdb = cfg["fresh_db"]; sc = np.load(res / "segments" / "scores.npz"); arms = ["lgbm:base", "cnn:base"]; out = {}
    Z = {k: [np.load(res / "segments" / f"{k.replace(':', '_')}_s{s}.npz") for s in seeds] for k in arms}; P = {k: [np.load(res / "segments_posthoc" / f"{k.replace(':', '_')}_s{s}.npz") for s in seeds] for k in arms}
    for det in SEEN:
        conf = np.stack([np.stack([z[f"{fdb}|{det}|conf"] for z in Z[k]]) for k in arms]).astype(np.int64); fp = np.stack([np.stack([z[f"{fdb}|{det}|fp"] for z in Z[k]]) for k in arms]).astype(np.int64)
        mconf = np.stack([np.mean([p[f"{fdb}|{det}|mconf"] for p in P[k]], 0) for k in arms]); rec = Z[arms[0]][0][f"{fdb}|{det}|rec"]; s1, u1 = sc[f"{fdb}|{det}|s1"], sc[f"{fdb}|{det}|u1"]; out[det] = {}
        for a, arm in enumerate(arms):
            for name in ("C", "confidence"):
                vals = []
                for r in np.unique(rec):
                    use = rec != r; cc, ff = conf[:, :, use], fp[:, :, use]; score = _c_score(s1[use], u1[use]) if name == "C" else 1 - mconf[a][use]
                    allm = np.ones(int(use.sum()), bool); vals.append(float(_f1(cc[a:a + 1], ff[a:a + 1], ~_ref_top(score, 0.2), "f1")[0] - _f1(cc[a:a + 1], ff[a:a + 1], allm, "f1")[0]))
                out[det][f"{arm}|{name}"] = {"loo_min": min(vals), "loo_max": max(vals), "n_loo_pos": int(sum(x > 0 for x in vals)), "loo": vals}
    return out

def stage_analysis_v6(cfg: dict):
    res = Path(cfg["paths"]["results"]); stage_analysis_v5(cfg)
    st = json.load(open(res / "statistics.json"))
    for r in st:
        for k, v in RENAME.items(): r["ctype"] = r["ctype"].replace(k, v)
    json.dump(st, open(res / "statistics.json", "w"))
    if (res / "segments_posthoc" / "noise.npz").exists() and all((res / "segments_posthoc" / f"{k}_s{s}.npz").exists() for k in ("lgbm_base", "cnn_base") for s in cfg["seeds"]["main"]): stage_analysis_v5_posthoc(cfg)
    v = {"H17": _verdicts(st)}; ref = json.load(open(res / "referral.json"))
    if (res / "referral_baselines.json").exists(): v.update(_referral_verdicts(ref, json.load(open(res / "referral_baselines.json")), cfg["fresh_db"]))
    json.dump(v, open(res / "hypotheses_v6.json", "w"), indent=1); json.dump(_cohort(cfg, res), open(res / "cohort.json", "w"), indent=1); json.dump(_per_patient(cfg, res), open(res / "per_patient.json", "w"), indent=1)
    json.dump(_loo(cfg, res), open(res / "loo_posthoc.json", "w"), indent=1)
    if (res / "segments_posthoc").exists(): json.dump(_loo_referral(cfg, res), open(res / "loo_referral_posthoc.json", "w"), indent=1)
    log(cfg, "v6 analysis written: " + "; ".join(f"{k}: {x['n_pos']}/{x['n_cells']} (strict {x['strictly_supported']})" for k, x in v["H17"].items()))
