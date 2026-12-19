"""Addendum v5 analysis: H15 (fresh database, all saved arms) and H16 (label-free self-check referral at segment level).
Everything is computed from the stored count arrays of results_v5 (counts/ = per-record counts on the fresh database, segments/ = per-segment counts and scores)."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
from .pipeline import FRESH_ARMS, SEG_ARMS, log
from .preprocessing.detectors import DETECTORS
from .evaluation.scoring import metrics_pooled
from .statistics.stats import bootstrap_weights, pooled_metric, paired_boot, holm

SEEN = ["xqrs", "pantompkins1985", "hamilton2002"]; QS = [round(0.05 * i, 2) for i in range(0, 11)]
SEED_B = 20261217; B = 2000
FLAG = {"cnn:JX": 1, "tiny:JX": 1, "resnet:JX": 1}                      # convention of the earlier protocols: DAT models of the neural architectures include test-time ensembling (+T); LightGBM DAT is plain (lgbm:JX)

def _fdb(cfg) -> str: return cfg.get("fresh_db", "ltdb")                                  # v5: ltdb; v6: icentia
def _sdbs(cfg) -> list: return cfg.get("seg_dbs", ["ds2", "svdb", "incartdb", "ltdb"])

def _load_fresh(res: Path, seeds, key: str, flag: int, modes, fdb: str = "ltdb"):
    z = [np.load(res / "counts" / f"{key.replace(':', '_')}_s{s}.npz") for s in seeds]
    return {m: (np.stack([a[f"{fdb}|{m}|{flag}|conf"] for a in z]).astype(np.int64), np.stack([a[f"{fdb}|{m}|{flag}|fp"] for a in z]).astype(np.int64)) for m in modes}

def _h15(cfg, res: Path) -> tuple[list, dict]:
    seeds = cfg["seeds"]["main"]; modes = ["annotation"] + DETECTORS; fdb = _fdb(cfg); names = json.load(open(res / "counts" / "_records.json"))[fdb]; W = bootstrap_weights(len(names), B, SEED_B)
    F = {}                                                                           # (arm, flag) -> {mode: (conf, fp)}
    def get(key, flag=None):
        flag = FLAG.get(key, 0) if flag is None else flag
        if (key, flag) not in F: F[(key, flag)] = _load_fresh(res, seeds, key, flag, modes, fdb)
        return F[(key, flag)]
    # (name, A, flagA, B, flagB, family)
    C = [("H15a_cnn_ROCTM_vs_standard", "cnn:ROCTM", None, "cnn:base", None), ("H15b_lgbm_ROCTM_vs_standard", "lgbm:ROCTM", None, "lgbm:base", None),
         ("H15c_lgbm_RJXTM_vs_DAT", "lgbm:RJXTM", None, "lgbm:JX", None), ("H15c_lgbm_RJXTM_vs_DAT_withT", "lgbm:RJXTM", None, "lgbm:JX", 1),
         ("H15d_tiny_ROCTM_vs_standard", "tiny:ROCTM", None, "tiny:base", None), ("H15d_resnet_ROCTM_vs_standard", "resnet:ROCTM", None, "resnet:base", None),
         ("X_lgbm_ROCTM_vs_DAT", "lgbm:ROCTM", None, "lgbm:JX", None), ("X_cnn_ROCTM_vs_DAT", "cnn:ROCTM", None, "cnn:JX", None),
         ("X_tiny_ROCTM_vs_DAT", "tiny:ROCTM", None, "tiny:JX", None), ("X_resnet_ROCTM_vs_DAT", "resnet:ROCTM", None, "resnet:JX", None),
         ("X_lgbm_RJXTM_vs_standard", "lgbm:RJXTM", None, "lgbm:base", None), ("X_cnn_RJXTM_vs_standard", "cnn:RJXTM", None, "cnn:base", None), ("X_cnn_RJXTM_vs_DAT", "cnn:RJXTM", None, "cnn:JX", None)]
    out = []
    for name, a, fa, b, fb in C:
        A, Bm = get(a, fa), get(b, fb); rows = []
        for mode in modes:
            row = {"ctype": name, "db": fdb, "mode": mode, "a": a, "b": b}
            for mname, metric, cls in (("f1_V", "f1", 2), ("f1_SV", "f1_sv", None), ("f1_S", "f1", 1)):
                r = paired_boot(A[mode], Bm[mode], metric, W, cls); row[mname] = {k: float(v) for k, v in r.items()}
            rows.append(row)
        det_rows = [r for r in rows if r["mode"] != "annotation"]; ph = holm([r["f1_V"]["p_boot"] for r in det_rows])
        for r, p in zip(det_rows, ph): r["f1_V"]["p_holm"] = p
        out += rows
    metrics = {}
    for (key, flag), d in F.items():
        for mode, (conf, fp) in d.items():
            m = metrics_pooled(conf.sum(1), fp.sum(1)); metrics[f"{key}{'+T' if flag else ''}|{mode}"] = {"f1_V": float(m["f1"][:, 2].mean()), "f1_V_sd": float(m["f1"][:, 2].std(ddof=1)), "f1_SV": float(m["f1_sv"].mean()), "f1_S": float(m["f1"][:, 1].mean()), "f1_N": float(m["f1"][:, 0].mean()), "f1_F": float(m["f1"][:, 3].mean()),
                                                      "se_V": float(m["se"][:, 2].mean()), "ppv_V": float(m["ppv"][:, 2].mean()), "missed": float(m["missed"].mean()), "false_det": float(m["false_det"].mean())}
    return out, metrics

# ---------------------------------------------------------------------------------------------- H16
def _ref_top(score: np.ndarray, q: float) -> np.ndarray:
    n = len(score); k = int(round(q * n)); order = np.lexsort((np.arange(n), -score)); m = np.zeros(n, bool); m[order[:k]] = True; return m

def _c_score(s1: np.ndarray, u1: np.ndarray, which: str = "C") -> np.ndarray:
    n = len(s1); r1, r2 = rankdata(s1) / n, rankdata(u1) / n
    return {"C": 0.5 * (r1 + r2), "S1": r1, "U1": r2}[which]

def _f1(conf, fp, keep, metric):
    """conf [A,S,N,4,6], fp [A,S,N,5] -> seed-mean F1 of the retained segments, per arm [A]."""
    m = metrics_pooled(conf[:, :, keep].sum(-3), fp[:, :, keep].sum(-2)); v = m["f1_sv"] if metric == "f1_sv" else m["f1"][..., 2]; return v.mean(1)

def _sv_errors(conf, fp):
    """per segment, per arm (seed-mean): errors that hurt F1_SV = S/V reference beats not labelled correctly + false S/V labels. conf [A,S,N,4,6]"""
    e = 0.0
    for k in (1, 2):
        e = e + (conf[..., k, :].sum(-1) - conf[..., k, k]); e = e + (conf[..., :, k].sum(-1) + fp[..., k] - conf[..., k, k])
    return e.mean(1)                                                                  # [A,N]

def _h16(cfg, res: Path) -> dict:
    seeds = cfg["seeds"]["main"]; sc = np.load(res / "segments" / "scores.npz"); names = json.load(open(res / "segments" / "_records.json")); rng = np.random.default_rng(SEED_B)
    Z = {k: [np.load(res / "segments" / f"{k.replace(':', '_')}_s{s}.npz") for s in seeds] for k in SEG_ARMS}; out = {"q": QS, "arms": SEG_ARMS, "cells": {}}
    fdb = _fdb(cfg)
    for db in _sdbs(cfg):
        metric = "f1" if db == fdb else "f1_sv"; mname = "f1_V" if db == fdb else "f1_SV"
        for det in DETECTORS:
            conf = np.stack([np.stack([z[f"{db}|{det}|conf"] for z in Z[k]]) for k in SEG_ARMS]).astype(np.int64); fp = np.stack([np.stack([z[f"{db}|{det}|fp"] for z in Z[k]]) for k in SEG_ARMS]).astype(np.int64)
            rec = Z[SEG_ARMS[0]][0][f"{db}|{det}|rec"]; s1, u1 = sc[f"{db}|{det}|s1"], sc[f"{db}|{det}|u1"]
            assert len(rec) == len(s1) == conf.shape[2], (db, det, len(rec), len(s1), conf.shape)
            use = np.ones(len(rec), bool)
            if db == "ds2": use = rec != names["ds2"].index("202")                    # record 202 excluded (primary analysis)
            conf, fp, rec, s1, u1 = conf[:, :, use], fp[:, :, use], rec[use], s1[use], u1[use]
            recs_u = np.unique(rec); by = [np.where(rec == r)[0] for r in recs_u]; N = len(rec); allm = np.ones(N, bool)
            f_all = _f1(conf, fp, allm, metric); cell = {"n_seg": int(N), "n_rec": int(len(recs_u)), "metric": mname, "f1_all": {k: float(v) for k, v in zip(SEG_ARMS, f_all)}}
            sv_ref = conf[0, 0][:, 1:3].sum((-1, -2)); err = _sv_errors(conf, fp)
            def delta(score, q, idx=None):
                keep = ~_ref_top(score, q); return _f1(conf, fp, keep, metric) - f_all
            cell["curve"] = {w: {k: [float(x) for x in np.array([delta(_c_score(s1, u1, w), q) for q in QS])[:, a]] for a, k in enumerate(SEG_ARMS)} for w in ("C", "S1", "U1")}
            q20 = {}
            for q in (0.1, 0.2, 0.3):
                dC = delta(_c_score(s1, u1), q)                                         # point estimate, declared score
                bs = np.empty((B, len(SEG_ARMS)))
                for b in range(B):                                                      # record-cluster bootstrap; ranking and referral are recomputed inside every resample
                    idx = np.concatenate([by[i] for i in rng.integers(0, len(by), len(by))]); sc_b = _c_score(s1[idx], u1[idx]); keep = ~_ref_top(sc_b, q)
                    bs[b] = _f1(conf[:, :, idx], fp[:, :, idx], keep, metric) - _f1(conf[:, :, idx], fp[:, :, idx], np.ones(len(idx), bool), metric)
                q20[str(q)] = {k: {"delta": float(dC[a]), "ci": [float(np.percentile(bs[:, a], 2.5)), float(np.percentile(bs[:, a], 97.5))]} for a, k in enumerate(SEG_ARMS)}
            cell["q"] = q20
            rnd = np.mean([delta(rng.random(N), 0.2) for _ in range(200)], 0); cell["random20"] = {k: float(v) for k, v in zip(SEG_ARMS, rnd)}
            cell["S1_20"] = {k: float(v) for k, v in zip(SEG_ARMS, delta(_c_score(s1, u1, "S1"), 0.2))}; cell["U1_20"] = {k: float(v) for k, v in zip(SEG_ARMS, delta(_c_score(s1, u1, "U1"), 0.2))}
            cell["oracle20"] = {k: float(_f1(conf[a:a + 1], fp[a:a + 1], ~_ref_top(err[a], 0.2), metric)[0] - f_all[a]) for a, k in enumerate(SEG_ARMS)}
            refm = _ref_top(_c_score(s1, u1), 0.2); cell["sv_share_referred"] = float(sv_ref[refm].sum() / max(sv_ref.sum(), 1)); cell["sv_beats"] = int(sv_ref.sum())
            cell["spearman_C_err"] = {k: float(__import__("scipy.stats", fromlist=["spearmanr"]).spearmanr(_c_score(s1, u1), err[a])[0]) for a, k in enumerate(SEG_ARMS)}
            out["cells"].setdefault(db, {})[det] = cell
    return out

def stage_analysis_v5(cfg: dict):
    res = Path(cfg["paths"]["results"]); st, met = _h15(cfg, res); json.dump(st, open(res / "statistics.json", "w")); json.dump(met, open(res / "metrics.json", "w"))
    log(cfg, f"v5 H15: {len(st)} comparisons"); ref = _h16(cfg, res); json.dump(ref, open(res / "referral.json", "w")); log(cfg, "v5 H16: referral analysis written")


# ---------------------------------------------------------------------------------------------- POST-HOC baselines for the referral score (not declared in addendum v5)
def _h16_baselines(cfg, res: Path) -> dict:
    """Referral at 20 % with (a) the classifier's own confidence (lowest mean max-probability), (b) a signal-noise proxy (highest), (c) the declared self-check score C, for the standard LightGBM and CNN; seen detectors."""
    seeds = cfg["seeds"]["main"]; sc = np.load(res / "segments" / "scores.npz"); names = json.load(open(res / "segments" / "_records.json")); noise = np.load(res / "segments_posthoc" / "noise.npz"); rng = np.random.default_rng(SEED_B)
    arms = ["lgbm:base", "cnn:base"]; Z = {k: [np.load(res / "segments" / f"{k.replace(':', '_')}_s{s}.npz") for s in seeds] for k in arms}; P = {k: [np.load(res / "segments_posthoc" / f"{k.replace(':', '_')}_s{s}.npz") for s in seeds] for k in arms}
    out = {"cells": {}}
    fdb = _fdb(cfg)
    for db in _sdbs(cfg):
        metric = "f1" if db == fdb else "f1_sv"
        for det in SEEN:
            conf = np.stack([np.stack([z[f"{db}|{det}|conf"] for z in Z[k]]) for k in arms]).astype(np.int64); fp = np.stack([np.stack([z[f"{db}|{det}|fp"] for z in Z[k]]) for k in arms]).astype(np.int64)
            mconf = np.stack([np.mean([p[f"{db}|{det}|mconf"] for p in P[k]], 0) for k in arms]); rec = Z[arms[0]][0][f"{db}|{det}|rec"]; s1, u1, nz = sc[f"{db}|{det}|s1"], sc[f"{db}|{det}|u1"], noise[db]
            use = np.ones(len(rec), bool)
            if db == "ds2": use = rec != names["ds2"].index("202")
            conf, fp, rec, s1, u1, nz, mconf = conf[:, :, use], fp[:, :, use], rec[use], s1[use], u1[use], nz[use], mconf[:, use]
            f_all = _f1(conf, fp, np.ones(len(rec), bool), metric); cell = {}
            for name, fn in (("C", lambda a: _c_score(s1, u1)), ("confidence", lambda a: 1 - mconf[a]), ("noise", lambda a: nz)):
                d = [float(_f1(conf[a:a + 1], fp[a:a + 1], ~_ref_top(fn(a), 0.2), metric)[0] - f_all[a]) for a in range(len(arms))]; cell[name] = dict(zip(arms, d))
            cell["C_conf_spearman"] = {k: float(__import__("scipy.stats", fromlist=["spearmanr"]).spearmanr(_c_score(s1, u1), 1 - mconf[a])[0]) for a, k in enumerate(arms)}
            out["cells"].setdefault(db, {})[det] = cell
    return out

def stage_analysis_v5_posthoc(cfg: dict):
    res = Path(cfg["paths"]["results"]); json.dump(_h16_baselines(cfg, res), open(res / "referral_baselines.json", "w")); log(cfg, "v5 post-hoc referral baselines written")
