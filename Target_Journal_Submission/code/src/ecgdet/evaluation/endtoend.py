"""End-to-end evaluation of a predictor on records under annotation-centred and detector-in-the-loop modes."""
from __future__ import annotations
import numpy as np
from ..preprocessing.windows import pad_signal, extract, rr_features
from ..preprocessing.signal import snap_to_fiducial
from ..preprocessing.record_rel import roc_offset, template_of
from .scoring import score_record

def centres_for(rec, mode: str, align: str, half: int, roc: bool = False) -> np.ndarray:
    c = rec.ref_pos if mode in ("annotation", "annotation_snap") else rec.det[mode]
    c = np.asarray(c, dtype=np.int64)
    if (align == "snap" or mode == "annotation_snap") and len(c): c = snap_to_fiducial(rec.bp, c, half)
    c = np.sort(c)
    if roc and len(c): c = c + roc_offset(rec.bp, c, half)                       # v3: label-free record-level offset calibration (the same rule is applied to annotation-centred training windows)
    return c

def _inp(predictor, sigp, c, o, L, R):
    """Model input for centres c+o: windows (N,252), or [window, record template] (N,2,252) for template predictors (template from the same centres)."""
    w = extract(sigp, c + o, L, R)
    if not getattr(predictor, "tm", False): return w
    T = template_of(w); return np.stack([w, np.broadcast_to(T, w.shape)], 1)

def predict_record(predictor, rec, centres: np.ndarray, cfg: dict, offsets=(0,)) -> np.ndarray:
    """Return probs averaged over centre offsets (RR features always from the un-shifted centres)."""
    L, R = cfg["window"]["left"], cfg["window"]["right"]; sigp = pad_signal(rec.sig)
    rr = rr_features(centres, cfg["signal"]["fs"]); P = None
    for o in offsets:
        p = predictor.predict_proba(_inp(predictor, sigp, centres, o, L, R), rr)
        P = p if P is None else P + p
    return P / len(offsets)

def evaluate_modes(predictor, records, modes, align: str, cfg: dict, tta: bool, n_out: int):
    """Return {(mode, tta_flag): (conf[R,4,6], fp[R,5])}. If tta, both TTA-off (offset 0) and TTA-on are produced from the same forward passes."""
    tol = int(round(cfg["matching"]["tol_ms"] * cfg["signal"]["fs"] / 1000)); half = int(round(cfg["signal"]["snap_win_ms"] * cfg["signal"]["fs"] / 1000))
    d = cfg["tta"]["delta"]; out = {}
    for mode in modes:
        res = {0: ([], []), 1: ([], [])}
        for rec in records:
            c = centres_for(rec, mode, align, half, getattr(predictor, "roc", False))
            if len(c) == 0:
                z = (np.zeros((4, 6), np.int64), np.zeros(5, np.int64)); [res[f][0].append(z[0]) or res[f][1].append(z[1]) for f in (0, 1)]; continue
            if tta:
                sigp = pad_signal(rec.sig); L, R = cfg["window"]["left"], cfg["window"]["right"]; rr = rr_features(c, cfg["signal"]["fs"])
                ps = [predictor.predict_proba(_inp(predictor, sigp, c, o, L, R), rr) for o in (-d, 0, d)]
                preds = {0: ps[1], 1: (ps[0] + ps[1] + ps[2]) / 3}
            else:
                preds = {0: predict_record(predictor, rec, c, cfg)}
            for f, p in preds.items():
                conf, fp = score_record(rec.ref_pos, rec.ref_cls, c, p.argmax(1), tol); res[f][0].append(conf); res[f][1].append(fp)
        for f in ((0, 1) if tta else (0,)):
            out[(mode, f)] = (np.stack(res[f][0]), np.stack(res[f][1]))
    return out

def shift_curve(predictor, records, shifts, cfg: dict, n_out: int):
    """Annotation-centred inputs shifted by s samples; returns per-shift class-wise sensitivity counts (S,4,2): [correct,total]."""
    L, R = cfg["window"]["left"], cfg["window"]["right"]; out = np.zeros((len(shifts), 4, 2), dtype=np.int64)
    for rec in records:
        sigp = pad_signal(rec.sig); m = rec.ref_cls < 4
        if not m.any(): continue
        c = rec.ref_pos; rr = rr_features(c, cfg["signal"]["fs"])
        for i, s in enumerate(shifts):
            p = predictor.predict_proba(extract(sigp, c[m] + s, L, R), rr[m]).argmax(1); y = rec.ref_cls[m]
            for k in range(4):
                sel = y == k; out[i, k, 0] += (p[sel] == k).sum(); out[i, k, 1] += sel.sum()
    return out
