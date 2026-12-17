"""Record-relative representation (v3 addendum, results/deviations.md item 14).
(i)  ROC - label-free record-level offset calibration: the median distance between the centres a detector (or the annotation) delivers
     and the canonical fiducial (arg-max |band-pass| within +-snap window) is subtracted from *all* centres of that record.
     Unlike per-beat canonical alignment (CA) it keeps the beat-to-beat (class-dependent) residual offsets.
(ii) TM  - record template: the element-wise median of all windows of the record (computed from the record's own centres, no labels) and
     template-relative features (similarity, shift-tolerant similarity, residual energy, amplitude ratio, residual samples)."""
from __future__ import annotations
import numpy as np
from .signal import snap_to_fiducial

C0, C1 = 48, 168                                   # central 120 samples (-60 ... +60 around the window centre at index 108)
LAGS = [-12, -10, -8, -6, -4, -2, 2, 4, 6, 8, 10, 12]
N_TM = 6 + 63

def roc_offset(bp: np.ndarray, centres: np.ndarray, half: int) -> int:
    c = np.asarray(centres, dtype=np.int64)
    if len(c) < 5: return 0
    return int(np.round(np.median(snap_to_fiducial(bp, c, half) - c)))

def template_of(W: np.ndarray, max_n: int = 1500) -> np.ndarray:
    """Median window of (n, L) windows (evenly sub-sampled to max_n rows); zeros if empty."""
    if len(W) == 0: return np.zeros(W.shape[1] if W.ndim == 2 else 252, dtype=np.float32)
    if len(W) > max_n: W = W[np.linspace(0, len(W) - 1, max_n).astype(np.int64)]
    return np.median(W, axis=0).astype(np.float32)

def _nz(x: np.ndarray) -> np.ndarray:
    x = x - x.mean(1, keepdims=True)
    return x / (np.linalg.norm(x, axis=1, keepdims=True) + 1e-6)

def tm_features(w: np.ndarray, T: np.ndarray) -> np.ndarray:
    """w, T: (N,252) (T may be a broadcast view). Returns (N, 69): corr, best shift-tolerant corr, best lag (samples), residual energy ratio,
    peak-to-peak ratio, max |residual|, then the residual (w - T) sampled every 4th sample."""
    wc, Tc = w[:, C0:C1], T[:, C0:C1]; wn = _nz(wc)
    c0 = (wn * _nz(Tc)).sum(1); best = c0.copy(); lag = np.zeros(len(w), dtype=np.float32)
    for l in LAGS:
        cr = (wn * _nz(T[:, C0 + l:C1 + l])).sum(1); up = cr > best; best = np.where(up, cr, best); lag = np.where(up, l, lag)
    r = w - T; rc = r[:, C0:C1]
    e = (rc ** 2).sum(1) / ((Tc ** 2).sum(1) + 1e-3)
    p2p = (wc.max(1) - wc.min(1)) / (Tc.max(1) - Tc.min(1) + 1e-3)
    return np.concatenate([np.stack([c0, best, lag, np.log1p(e), np.clip(p2p, 0, 10), np.abs(rc).max(1)], 1), r[:, ::4]], 1).astype(np.float32)
