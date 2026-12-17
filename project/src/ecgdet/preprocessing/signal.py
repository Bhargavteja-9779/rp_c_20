"""Pre-processing: band-pass, per-record amplitude normalisation, canonical-fiducial band-pass and snapping."""
from __future__ import annotations
import numpy as np
from scipy.signal import butter, sosfiltfilt

def _sos(lo, hi, fs, order):
    return butter(order, [lo / (fs / 2), hi / (fs / 2)], btype="band", output="sos")

def preprocess(raw: np.ndarray, cfg: dict) -> np.ndarray:
    """0.5-40 Hz zero-phase band-pass, then (x - median) / (p99 - p1) using ONLY this record's samples."""
    fs = cfg["signal"]["fs"]; lo, hi = cfg["signal"]["band"]
    y = sosfiltfilt(_sos(lo, hi, fs, 3), raw.astype(np.float64))
    p_lo, p_hi = cfg["signal"]["norm_pct"]
    a, b = np.percentile(y, [p_lo, p_hi])
    return ((y - np.median(y)) / (b - a + 1e-8)).astype(np.float32)

def bandpass_snap(sig: np.ndarray, fs: int = 360, lo: float = 5.0, hi: float = 20.0) -> np.ndarray:
    return sosfiltfilt(_sos(lo, hi, fs, 2), sig.astype(np.float64)).astype(np.float32)

def snap_to_fiducial(bp: np.ndarray, centres: np.ndarray, half_win: int) -> np.ndarray:
    """Canonical alignment: move each centre to argmax |bp| within +-half_win samples (same rule for every class/detector)."""
    c = np.clip(centres, half_win, len(bp) - half_win - 1)
    idx = c[:, None] + np.arange(-half_win, half_win + 1)[None, :]
    return (c + np.argmax(np.abs(bp[idx]), axis=1) - half_win).astype(np.int64)

def offsets_to_fiducial(bp: np.ndarray, centres: np.ndarray, half_win: int) -> np.ndarray:
    return snap_to_fiducial(bp, centres, half_win) - centres
