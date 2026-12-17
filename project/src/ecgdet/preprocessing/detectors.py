"""QRS detector wrappers. All detectors run on the same pre-processed 360 Hz signal (deviation from native
settings is documented in the manuscript)."""
from __future__ import annotations
import numpy as np

DETECTORS = ["xqrs", "pantompkins1985", "hamilton2002", "elgendi2010", "rodrigues2021"]

def detect(name: str, sig: np.ndarray, fs: int = 360) -> np.ndarray:
    if name == "xqrs":
        from wfdb.processing import xqrs_detect
        p = xqrs_detect(sig=sig.astype(np.float64), fs=fs, verbose=False)
    else:
        import neurokit2 as nk
        _, info = nk.ecg_peaks(sig.astype(np.float64), sampling_rate=fs, method=name, correct_artifacts=False)
        p = info["ECG_R_Peaks"]
    p = np.unique(np.asarray(p, dtype=np.int64))
    return p[(p >= 0) & (p < len(sig))]
