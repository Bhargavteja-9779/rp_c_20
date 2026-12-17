"""Stage: data/leakage audit, detector-only characterisation, and the alignment-information diagnostic (H2a)."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from .data.records import records_for, split_validation, DS1, DS2, MIT_EXCLUDED
from .data.prepare import get_record
from .preprocessing.detectors import DETECTORS
from .preprocessing.matching import match
from .preprocessing.signal import snap_to_fiducial, offsets_to_fiducial
from .preprocessing.windows import pad_signal, extract
from .pipeline import _count_table, log

def _tol(cfg): return int(round(cfg["matching"]["tol_ms"] * cfg["signal"]["fs"] / 1000))

def stage_audit(cfg: dict) -> dict:
    out_dir = Path(cfg["paths"]["results"]) / "audit"; out_dir.mkdir(parents=True, exist_ok=True)
    A: dict = {}
    # ---- (1) splits
    counts = _count_table(cfg); tr, va = split_validation(cfg, counts)
    tot = lambda ids: np.sum([counts[r] for r in ids], axis=0).tolist()
    ds2_ids = records_for("mitdb", cfg, "ds2"); ds2_full = records_for("mitdb", cfg, "ds2_full")
    A["split"] = {"train_records": tr, "val_records": va, "ds2_primary": ds2_ids, "ds2_full": ds2_full, "excluded_paced": MIT_EXCLUDED,
                  "train_counts_NSVFQ": tot(tr), "val_counts_NSVFQ": tot(va),
                  "disjoint_train_val_test": not (set(tr) | set(va)) & set(ds2_full),
                  "shared_subject_note": "records 201 (DS1) and 202 (DS2) are the same subject; 202 excluded from primary DS2, included in sensitivity analysis"}
    # ---- (2) detector-only characterisation (Se / +P / offset by class) per db and detector
    det = {}
    for db, split in [("mitdb", "ds1"), ("mitdb", "ds2"), ("svdb", None), ("incartdb", None)]:
        recs = [get_record(db, r, cfg) for r in records_for(db, cfg, split)]; key = f"{db}:{split}"; det[key] = {}
        for d in DETECTORS:
            TP = FN = FP = 0; offs = {c: [] for c in range(5)}
            for r in recs:
                dr, rd = match(r.ref_pos, r.det[d], _tol(cfg)); m = dr >= 0
                TP += int(m.sum()); FN += int((~m).sum()); FP += int((rd < 0).sum())
                for c in range(5):
                    s = m & (r.ref_cls == c)
                    if s.any(): offs[c].append(r.det[d][dr[s]] - r.ref_pos[s])
            summ = {}
            for c, nm in enumerate(["N", "S", "V", "F", "Q"]):
                o = np.concatenate(offs[c]) if offs[c] else np.zeros(0)
                summ[nm] = {"n": int(len(o)), "mean_samples": float(o.mean()) if len(o) else None, "sd_samples": float(o.std()) if len(o) else None}
            det[key][d] = {"sensitivity": TP / max(TP + FN, 1), "ppv": TP / max(TP + FP, 1), "TP": TP, "FN": FN, "FP": FP, "offset_by_class": summ}
    A["detectors"] = det
    # ---- (3) near-duplicate audit (annotation-centred windows, standardised, cosine similarity)
    rng = np.random.default_rng(7); L, R = cfg["window"]["left"], cfg["window"]["right"]
    def sample_windows(recs, n):
        W = []; per = max(1, n // max(len(recs), 1))
        for r in recs:
            idx = np.where(r.ref_cls < 4)[0]
            if len(idx) == 0: continue
            sel = rng.choice(idx, size=min(per, len(idx)), replace=False)
            W.append(extract(pad_signal(r.sig), r.ref_pos[sel], L, R))
        W = np.concatenate(W); W = (W - W.mean(1, keepdims=True)) / (W.std(1, keepdims=True) + 1e-6); return W / np.linalg.norm(W, axis=1, keepdims=True)
    train_recs = [get_record("mitdb", r, cfg) for r in tr]
    Wtr = sample_windows(train_recs, 6000); dup = {}
    for name, recs in [("ds2", [get_record("mitdb", r, cfg) for r in ds2_full]), ("svdb", [get_record("svdb", r, cfg) for r in records_for("svdb", cfg)]),
                       ("incartdb", [get_record("incartdb", r, cfg) for r in records_for("incartdb", cfg)])]:
        Wt = sample_windows(recs, 3000); mx = (Wt @ Wtr.T).max(1)
        dup[name] = {"n_test_windows": int(len(Wt)), "max_cosine_median": float(np.median(mx)), "frac_gt_0.995": float((mx > 0.995).mean()), "frac_gt_0.999": float((mx > 0.999).mean())}
    # within-train baseline: windows of validation records vs train windows (different patients)
    Wv = sample_windows([get_record("mitdb", r, cfg) for r in va], 2000); mxv = (Wv @ Wtr.T).max(1)
    dup["val_vs_train"] = {"n_test_windows": int(len(Wv)), "max_cosine_median": float(np.median(mxv)), "frac_gt_0.995": float((mxv > 0.995).mean()), "frac_gt_0.999": float((mxv > 0.999).mean())}
    # 201 vs 202 explicit
    if 201 in DS1 and 202 in DS2:
        w1 = sample_windows([get_record("mitdb", 201, cfg)], 1500); w2 = sample_windows([get_record("mitdb", 202, cfg)], 1500)
        mx12 = (w2 @ w1.T).max(1); dup["rec202_vs_rec201"] = {"max_cosine_median": float(np.median(mx12)), "frac_gt_0.995": float((mx12 > 0.995).mean())}
    A["near_duplicates"] = dup
    # ---- (4) alignment-information diagnostic: offset-only logistic regression (H2a)
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import roc_auc_score
    half = int(round(cfg["signal"]["snap_win_ms"] * cfg["signal"]["fs"] / 1000))
    def offs(recs):
        o, c, g = [], [], []
        for k, r in enumerate(recs):
            m = r.ref_cls < 4
            if m.any(): o.append(offsets_to_fiducial(r.bp, r.ref_pos[m], half) / cfg["signal"]["fs"] * 1000.0); c.append(r.ref_cls[m]); g.append(np.full(int(m.sum()), k))
        return np.concatenate(o), np.concatenate(c), np.concatenate(g)
    feat = lambda o: np.c_[o, np.abs(o)]
    otr, ctr, _ = offs(train_recs); diag = {"train_offset_ms": {nm: {"mean": float(otr[ctr == k].mean()), "sd": float(otr[ctr == k].std()), "n": int((ctr == k).sum())} for k, nm in enumerate("NSVF")}}
    brng = np.random.default_rng(cfg["bootstrap"]["seed"])
    for name, recs in [("ds2", [get_record("mitdb", r, cfg) for r in ds2_ids]), ("svdb", [get_record("svdb", r, cfg) for r in records_for("svdb", cfg)]), ("incartdb", [get_record("incartdb", r, cfg) for r in records_for("incartdb", cfg)])]:
        ote, cte, gte = offs(recs); diag[name] = {"test_offset_ms": {nm: {"mean": float(ote[cte == k].mean()) if (cte == k).any() else None, "sd": float(ote[cte == k].std()) if (cte == k).any() else None, "n": int((cte == k).sum())} for k, nm in enumerate("NSVF")}}
        for pos, nm in [(2, "V_vs_N"), (1, "S_vs_N"), (3, "F_vs_N")]:
            mtr = (ctr == 0) | (ctr == pos)
            if (ctr == pos).sum() < 10 or ((cte == pos).sum() < 5): diag[name][nm] = None; continue
            clf = LogisticRegression(class_weight="balanced", max_iter=500).fit(feat(otr[mtr]), (ctr[mtr] == pos).astype(int))
            mte = (cte == 0) | (cte == pos); y = (cte[mte] == pos).astype(int); sc = clf.predict_proba(feat(ote[mte]))[:, 1]; g = gte[mte]
            auc = roc_auc_score(y, sc); aucs = []
            ug = np.unique(g)
            for _ in range(min(cfg["bootstrap"]["B"], 1000)):
                pick = brng.choice(ug, size=len(ug)); sel = np.concatenate([np.where(g == u)[0] for u in pick]); yy = y[sel]
                if 0 < yy.sum() < len(yy): aucs.append(roc_auc_score(yy, sc[sel]))
            diag[name][nm] = {"auc": float(auc), "ci95": [float(np.percentile(aucs, 2.5)), float(np.percentile(aucs, 97.5))] if aucs else None, "n_pos": int(y.sum()), "n_neg": int((1 - y).sum())}
    A["alignment_info_offset_only"] = diag
    # ---- (5) class composition of every evaluation set (reference beats, AAMI classes N,S,V,F,Q)
    comp = {}
    for name, recs in [("train", train_recs), ("val", [get_record("mitdb", r, cfg) for r in va]), ("ds2", [get_record("mitdb", r, cfg) for r in ds2_ids]),
                       ("ds2_with_202", [get_record("mitdb", r, cfg) for r in ds2_full]), ("svdb", [get_record("svdb", r, cfg) for r in records_for("svdb", cfg)]),
                       ("incartdb", [get_record("incartdb", r, cfg) for r in records_for("incartdb", cfg)])]:
        cc = np.sum([np.bincount(r.ref_cls, minlength=5)[:5] for r in recs], axis=0)
        comp[name] = {"n_records": len(recs), "hours": float(sum(len(r.sig) for r in recs) / cfg["signal"]["fs"] / 3600), "beats_NSVFQ": [int(v) for v in cc]}
    A["composition"] = comp
    json.dump(A, open(out_dir / "audit.json", "w"), indent=1); json.dump(A["split"], open(out_dir / "split_audit.json", "w"), indent=1); log(cfg, "audit done -> audit.json")
    return A
