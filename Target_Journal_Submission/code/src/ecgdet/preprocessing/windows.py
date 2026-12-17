"""Window extraction (vectorised) and RR-interval features."""
from __future__ import annotations
import numpy as np

PAD = 400

def pad_signal(sig: np.ndarray) -> np.ndarray:
    return np.pad(sig, (PAD, PAD), mode="edge")

def extract(sigp: np.ndarray, centres: np.ndarray, left: int, right: int) -> np.ndarray:
    """sigp must come from pad_signal(); centres are in un-padded coordinates. Returns (N, left+right) float32."""
    idx = (np.asarray(centres, dtype=np.int64)[:, None] + PAD) + np.arange(-left, right)[None, :]
    idx = np.clip(idx, 0, len(sigp) - 1)
    return sigp[idx]

RR_DIM = 7

def rr_features(centres: np.ndarray, fs: int = 360) -> np.ndarray:
    """7 RR features from a *sorted* sequence of centres: pre-RR, post-RR, mean of previous 8 RR,
    pre/mean8, post/mean8, pre/record-median, post/record-median. Boundary beats use the record median."""
    c = np.asarray(centres, dtype=np.float64); n = len(c)
    if n == 0: return np.zeros((0, RR_DIM), dtype=np.float32)
    if n == 1: return np.ones((1, RR_DIM), dtype=np.float32)
    rr = np.diff(c) / fs
    med = float(np.median(rr)) if len(rr) else 1.0
    med = med if med > 1e-3 else 1.0
    pre = np.r_[med, rr]; post = np.r_[rr, med]
    cs = np.r_[0.0, np.cumsum(pre)]
    k = np.arange(n); lo = np.maximum(0, k - 8)
    # mean of the previous (up to 8) pre-RR values *before* the current beat (causal); first beat -> median
    prev_sum = cs[k] - cs[lo]; prev_n = (k - lo)
    mean8 = np.where(prev_n > 0, prev_sum / np.maximum(prev_n, 1), med)
    feats = np.stack([pre, post, mean8, pre / mean8, post / mean8, pre / med, post / med], axis=1)
    feats[:, :3] = np.clip(feats[:, :3], 0.05, 5.0); feats[:, 3:] = np.clip(feats[:, 3:], 0.05, 5.0)
    return feats.astype(np.float32)
