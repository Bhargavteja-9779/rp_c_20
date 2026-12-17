"""Statistics: record-cluster bootstrap, paired comparisons, Wilcoxon signed-rank, Holm correction."""
from __future__ import annotations
import numpy as np
from scipy.stats import wilcoxon, rankdata
from ..evaluation.scoring import metrics_pooled

def bootstrap_weights(R: int, B: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed); idx = rng.integers(0, R, size=(B, R))
    W = np.zeros((B, R), dtype=np.float64)
    for b in range(B): W[b] = np.bincount(idx[b], minlength=R)
    return W

def pooled_metric(conf, fp, metric: str, cls: int | None = None, W: np.ndarray | None = None):
    """conf [S,R,4,6], fp [S,R,5]. Returns (point[S-averaged], boot[B]) of metric (seed-averaged)."""
    def val(C, F):
        m = metrics_pooled(C, F)[metric]
        return m if cls is None else m[..., cls]
    point = float(np.mean(val(conf.sum(1), fp.sum(1))))
    if W is None: return point, None
    Cb = np.tensordot(W, conf, axes=(1, 1)); Fb = np.tensordot(W, fp, axes=(1, 1))            # [B,S,4,6], [B,S,5]
    return point, val(Cb, Fb).mean(-1)

def seed_values(conf, fp, metric, cls=None):
    m = metrics_pooled(conf.sum(1), fp.sum(1))[metric]; return m if cls is None else m[..., cls]

def paired_boot(a, b, metric, W, cls=None):
    pa, ba = pooled_metric(a[0], a[1], metric, cls, W); pb, bb = pooled_metric(b[0], b[1], metric, cls, W)
    d = ba - bb; est = pa - pb; B = len(d)
    p = min(1.0, 2 * (min((d <= 0).sum(), (d >= 0).sum()) + 1) / (B + 1))
    return {"estimate": est, "ci_lo": float(np.percentile(d, 2.5)), "ci_hi": float(np.percentile(d, 97.5)), "p_boot": p, "point_a": pa, "point_b": pb}

def record_error_rate(conf):
    """per-record beat-level error rate (missed beats count as errors), seed-averaged: [R] (nan if no reference beats)."""
    n = conf.sum((-1, -2)); correct = np.stack([conf[..., k, k] for k in range(4)], -1).sum(-1)
    e = 1 - correct / np.maximum(n, 1); e = np.where(n > 0, e, np.nan); return e.mean(0)

def wilcoxon_paired(ea, eb):
    ok = ~(np.isnan(ea) | np.isnan(eb)); d = (ea - eb)[ok]; d = d[d != 0]
    if len(d) < 6: return {"p": None, "rank_biserial": None, "n": int(len(d))}
    w = wilcoxon(d); r = rankdata(np.abs(d)); rb = float((r[d > 0].sum() - r[d < 0].sum()) / r.sum())
    return {"p": float(w.pvalue), "rank_biserial": rb, "n": int(len(d))}

def holm(ps: list[float | None]) -> list[float | None]:
    idx = [i for i, p in enumerate(ps) if p is not None]; order = sorted(idx, key=lambda i: ps[i]); m = len(order); out = list(ps); run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * ps[i])); out[i] = run
    return out
