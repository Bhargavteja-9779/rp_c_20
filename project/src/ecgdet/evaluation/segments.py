"""Addendum v5, H16: 60-s segments, the label-free self-check scores (scatter S1, partner-detector agreement U1, combined C) and segment-level confusion counts.
Segment layout, scores and counts are defined here once so that they are identical for every model."""
from __future__ import annotations
import numpy as np
from ..preprocessing.signal import snap_to_fiducial
from ..preprocessing.matching import match
from .endtoend import centres_for, predict_record
from .scoring import score_record

PARTNER = {"xqrs": "hamilton2002"}                     # partner of xqrs = hamilton2002; of every other detector = xqrs (declared in the addendum)
def partner_of(det: str) -> str: return PARTNER.get(det, "xqrs")

def n_segments(n_samples: int, fs: int, seg_s: float = 60.0, min_tail_s: float = 30.0) -> int:
    L = n_samples / fs; full = int(L // seg_s); return full + (1 if L - full * seg_s >= min_tail_s else 0)

def seg_index(pos: np.ndarray, fs: int, seg_s: float = 60.0) -> np.ndarray:
    return np.floor(np.asarray(pos, dtype=np.float64) / fs / seg_s).astype(np.int64)

def segment_scores(rec, det: str, cfg: dict, seg_s: float = 60.0) -> dict:
    """Label-free scores per segment for detector `det` on `rec` (model-independent). Returns arrays of length n_seg: n (detections), s1 (scatter, samples; inf if n < 10), u1 (1 - agreement with the partner detector)."""
    fs = cfg["signal"]["fs"]; half = int(round(cfg["signal"]["snap_win_ms"] * fs / 1000)); tol = int(round(cfg["matching"]["tol_ms"] * fs / 1000))
    S = n_segments(len(rec.sig), fs, seg_s); c = np.sort(np.asarray(rec.det[det], dtype=np.int64)); p = np.sort(np.asarray(rec.det[partner_of(det)], dtype=np.int64))
    r = (snap_to_fiducial(rec.bp, c, half) - c).astype(np.float64) if len(c) else np.zeros(0); ic, ip = seg_index(c, fs, seg_s), seg_index(p, fs, seg_s)
    n = np.zeros(S, np.int64); s1 = np.zeros(S); u1 = np.zeros(S)
    for k in range(S):
        a = c[ic == k]; rr = r[ic == k]; b = p[ip == k]; n[k] = len(a)
        s1[k] = np.inf if len(a) < 10 else 1.4826 * np.median(np.abs(rr - np.median(rr)))
        if len(a) + len(b) == 0: u1[k] = 1.0
        else: dr, _ = match(b, a, tol); u1[k] = 1.0 - 2.0 * (dr >= 0).sum() / (len(a) + len(b))
    return {"n": n, "s1": s1, "u1": u1}

def evaluate_segments(predictor, records, modes, cfg: dict, seg_s: float = 60.0):
    """{mode: (conf[S,4,6], fp[S,5], rec_idx[S], seg_idx[S])} over all segments of all records; plain output of the model (offset 0, no test-time ensembling), exactly the v3/v4 primary output."""
    fs = cfg["signal"]["fs"]; half = int(round(cfg["signal"]["snap_win_ms"] * fs / 1000)); tol = int(round(cfg["matching"]["tol_ms"] * fs / 1000)); out = {}
    for mode in modes:
        C, F, R, K = [], [], [], []
        for ri, rec in enumerate(records):
            S = n_segments(len(rec.sig), fs, seg_s); raw = np.sort(np.asarray(rec.det[mode], dtype=np.int64))
            if len(raw) == 0: p = np.zeros(0, np.int64); c = raw
            else:
                c = centres_for(rec, mode, "ref", half, getattr(predictor, "roc", False)); p = predict_record(predictor, rec, c, cfg).argmax(1)
            idet, iref = seg_index(raw, fs, seg_s), seg_index(rec.ref_pos, fs, seg_s)
            for k in range(S):
                dm, rm = idet == k, iref == k
                conf, fp = score_record(rec.ref_pos[rm], rec.ref_cls[rm], c[dm], p[dm], tol)
                C.append(conf); F.append(fp); R.append(ri); K.append(k)
        out[mode] = (np.stack(C).astype(np.int32), np.stack(F).astype(np.int32), np.array(R, np.int32), np.array(K, np.int32))
    return out


def segment_noise(rec, cfg: dict, seg_s: float = 60.0) -> np.ndarray:
    """POST-HOC baseline score (not declared in addendum v5): high-frequency noise proxy per segment = 1.4826 * MAD of the second difference of the pre-processed signal."""
    fs = cfg["signal"]["fs"]; S = n_segments(len(rec.sig), fs, seg_s); x = np.asarray(rec.sig, dtype=np.float64); d2 = x[2:] - 2 * x[1:-1] + x[:-2]; L = int(seg_s * fs)
    return np.array([1.4826 * np.median(np.abs(d2[k * L: min((k + 1) * L, len(d2))] - np.median(d2[k * L: min((k + 1) * L, len(d2))]))) for k in range(S)])

def segment_confidence(predictor, records, modes, cfg: dict, seg_s: float = 60.0):
    """POST-HOC baseline score: mean maximum class probability of the classifier over the detections of each segment (same layout as evaluate_segments). {mode: conf[S]}"""
    fs = cfg["signal"]["fs"]; half = int(round(cfg["signal"]["snap_win_ms"] * fs / 1000)); out = {}
    for mode in modes:
        v = []
        for rec in records:
            S = n_segments(len(rec.sig), fs, seg_s); raw = np.sort(np.asarray(rec.det[mode], dtype=np.int64)); mp = np.zeros(0)
            if len(raw): mp = predict_record(predictor, rec, centres_for(rec, mode, "ref", half, getattr(predictor, "roc", False)), cfg).max(1)
            idet = seg_index(raw, fs, seg_s)
            for k in range(S): v.append(float(mp[idet == k].mean()) if (idet == k).any() else 1.0)
        out[mode] = np.array(v)
    return out
