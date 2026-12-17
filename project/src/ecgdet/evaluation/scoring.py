"""AAMI-EC57-style end-to-end scoring with detector matching, plus metric derivation from count arrays.
conf[k, j]: reference class k (N,S,V,F) -> predicted j (0..3 class, 4 = X/rejected, 5 = missed by detector)
fp[j]     : unmatched detections predicted j (j=4: correctly rejected false detections)
"""
from __future__ import annotations
import numpy as np
from ..preprocessing.matching import match

def score_record(ref_pos, ref_cls, det_pos, pred, tol: int):
    """det_pos must be sorted; pred has len(det_pos) with values 0..4. Returns conf (4,6) and fp (5,)."""
    conf = np.zeros((4, 6), dtype=np.int64); fp = np.zeros(5, dtype=np.int64)
    det_of_ref, ref_of_det = match(ref_pos, det_pos, tol)
    pred = np.asarray(pred, dtype=np.int64)
    # reference beats of classes 0..3
    for k in range(4):
        idx = np.where(ref_cls == k)[0]
        if len(idx) == 0: continue
        d = det_of_ref[idx]
        miss = d < 0
        conf[k, 5] += miss.sum()
        pj = pred[d[~miss]]
        conf[k, :5] += np.bincount(pj, minlength=5)[:5]
    # unmatched detections (false detections); detections matched to Q (class 4) references are ignored
    un = ref_of_det < 0
    fp += np.bincount(pred[un], minlength=5)[:5]
    return conf, fp

def metrics_pooled(C: np.ndarray, Fp: np.ndarray) -> dict:
    """C (...,4,6) and Fp (...,5) already summed over records."""
    n_ref = C.sum(-1)                                                        # (...,4)
    tp = np.stack([C[..., k, k] for k in range(4)], -1)                      # (...,4)
    pred_n = np.stack([C[..., :, k].sum(-1) + Fp[..., k] for k in range(4)], -1)
    se = tp / np.maximum(n_ref, 1); ppv = tp / np.maximum(pred_n, 1)
    f1 = 2 * se * ppv / np.maximum(se + ppv, 1e-12)
    return {"se": se, "ppv": ppv, "f1": f1, "f1_sv": 0.5 * (f1[..., 1] + f1[..., 2]), "macro4": f1.mean(-1),
            "missed": C[..., 5].sum(-1) / np.maximum(n_ref.sum(-1), 1), "false_det": Fp.sum(-1) / np.maximum(n_ref.sum(-1), 1),
            "n_ref": n_ref}

def metrics_from_counts(conf: np.ndarray, fp: np.ndarray) -> dict:
    """conf (...,R,4,6), fp (...,R,5): pooled over the record axis."""
    return metrics_pooled(conf.sum(axis=-3), fp.sum(axis=-2))
