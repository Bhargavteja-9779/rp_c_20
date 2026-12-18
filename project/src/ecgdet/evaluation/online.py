"""Online (causal) operation of the record-relative representation (addendum v4, H12).
The saved ROC+TM models are applied with record-level offset and record template estimated from PAST beats only:
blocks of `block_s` seconds; the parameters of the block starting at s come from the centres in [max(0, s - win_s), max(s, warm_s)) (trailing window; the first
`warm_s` seconds use the first `warm_s` seconds = a start-up delay that is reported); the window end is extended forward if it holds fewer than `min_beats` centres.
`block_s = win_s = warm_s = inf` reproduces the offline v3 procedure exactly (used as a code check against the stored counts)."""
from __future__ import annotations
import numpy as np
from ..preprocessing.windows import pad_signal, extract, rr_features
from ..preprocessing.signal import snap_to_fiducial
from ..preprocessing.record_rel import template_of
from .scoring import score_record

def online_predict(predictor, rec, c_raw: np.ndarray, cfg: dict, half: int, block_s: float = 30.0, win_s: float = 300.0, warm_s: float = 60.0, min_beats: int = 20):
    """Returns (calibrated centres, class predictions) for the raw (sorted) centres c_raw of one record under causal parameter estimation."""
    fs = cfg["signal"]["fs"]; L, R = cfg["window"]["left"], cfg["window"]["right"]; sigp = pad_signal(rec.sig); n = len(c_raw)
    d = (snap_to_fiducial(rec.bp, c_raw, half) - c_raw).astype(np.int64)                       # per-beat distance to the canonical fiducial (label-free)
    rr = rr_features(c_raw, fs); t = c_raw / fs
    blk = np.zeros(n, dtype=np.int64) if not np.isfinite(block_s) else np.floor(t / block_s).astype(np.int64)
    c_cal = c_raw.copy(); pred = np.zeros(n, dtype=np.int64)
    for b in np.unique(blk):
        idx = np.where(blk == b)[0]; s = 0.0 if not np.isfinite(block_s) else b * block_s
        lo_t = -np.inf if not np.isfinite(win_s) else max(0.0, s - win_s); hi_t = np.inf if not np.isfinite(warm_s) else max(s, warm_s)
        w_idx = np.where((t >= lo_t) & (t < hi_t))[0]
        if len(w_idx) < min_beats:                                                                 # extend the window end forward (stated look-ahead; rare)
            first = np.searchsorted(t, lo_t, side="left"); w_idx = np.arange(first, min(n, first + min_beats))
        o = int(np.round(np.median(d[w_idx]))) if len(w_idx) >= 5 else 0
        T = template_of(extract(sigp, c_raw[w_idx] + o, L, R)) if len(w_idx) else np.zeros(L + R, np.float32)
        c_cal[idx] = c_raw[idx] + o; w = extract(sigp, c_cal[idx], L, R)
        x = np.stack([w, np.broadcast_to(T, w.shape)], 1) if getattr(predictor, "tm", False) else w
        pred[idx] = predictor.predict_proba(x, rr[idx]).argmax(1)
    return c_cal, pred

def evaluate_online(predictor, records, modes, cfg: dict, **kw):
    """{mode: (conf[R,4,6], fp[R,5])} under causal parameter estimation (annotation-centred: annotations play the detector)."""
    tol = int(round(cfg["matching"]["tol_ms"] * cfg["signal"]["fs"] / 1000)); half = int(round(cfg["signal"]["snap_win_ms"] * cfg["signal"]["fs"] / 1000)); out = {}
    for mode in modes:
        cs, fs_ = [], []
        for rec in records:
            c = np.sort(np.asarray(rec.ref_pos if mode == "annotation" else rec.det[mode], dtype=np.int64))
            if len(c) == 0:
                cs.append(np.zeros((4, 6), np.int64)); fs_.append(np.zeros(5, np.int64)); continue
            c_cal, p = online_predict(predictor, rec, c, cfg, half, **kw)
            conf, fp = score_record(rec.ref_pos, rec.ref_cls, c_cal, p, tol); cs.append(conf); fs_.append(fp)
        out[mode] = (np.stack(cs), np.stack(fs_))
    return out
