"""One-to-one greedy matching of detections to reference beats within a tolerance (AAMI EC57: 150 ms)."""
from __future__ import annotations
import numpy as np

def match(ref: np.ndarray, det: np.ndarray, tol: int):
    """Return (det_of_ref, ref_of_det): index of matched partner or -1. Pairs are accepted by increasing distance."""
    ref = np.asarray(ref, dtype=np.int64); det = np.asarray(det, dtype=np.int64)
    det_of_ref = np.full(len(ref), -1, dtype=np.int64); ref_of_det = np.full(len(det), -1, dtype=np.int64)
    if len(ref) == 0 or len(det) == 0: return det_of_ref, ref_of_det
    lo = np.searchsorted(det, ref - tol, side="left"); hi = np.searchsorted(det, ref + tol, side="right")
    cnt = hi - lo
    if cnt.sum() == 0: return det_of_ref, ref_of_det
    ri = np.repeat(np.arange(len(ref)), cnt)
    di = np.concatenate([np.arange(a, b) for a, b in zip(lo, hi) if b > a])
    dist = np.abs(det[di] - ref[ri])
    order = np.lexsort((di, dist))                       # deterministic tie-break
    for k in order:
        r, d = ri[k], di[k]
        if det_of_ref[r] < 0 and ref_of_det[d] < 0:
            det_of_ref[r] = d; ref_of_det[d] = r
    return det_of_ref, ref_of_det
