"""Causality test of the online (addendum v4, H12) record-relative estimation: predictions for beats before time T must not change when the signal and the
centres after T (+ the stated start-up period) are removed or altered."""
import sys, types
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ecgdet.evaluation.online import online_predict

CFG = {"signal": {"fs": 360}, "window": {"left": 108, "right": 144}}
class Dummy:                                      # a predictor that depends on the beat and on its template, like the ROC+TM models
    tm = True
    def predict_proba(self, x, rr):
        w, T = x[:, 0], x[:, 1]; s = (np.abs(w - T).sum(1) + 0.01 * np.abs(T).sum(1)) / 10.0
        p = np.stack([np.exp(-s), np.exp(-0.5 * s), np.exp(-0.2 * s), np.ones_like(s)], 1); return p / p.sum(1, keepdims=True)

def make(seconds, seed=0):
    rng = np.random.default_rng(seed); n = int(seconds * 360); sig = rng.normal(0, 0.05, n).astype(np.float32)
    c = 200 + np.cumsum(300 + rng.integers(-5, 6, size=n // 300)); c = c[c < n - 400]
    for ci in c: sig[ci - 3:ci + 4] += np.array([.2, .6, 1., 1.3, 1., .6, .2], dtype=np.float32)
    return types.SimpleNamespace(sig=sig, bp=sig.copy()), np.sort(c).astype(np.int64)

def test_online_is_causal():
    rec, c = make(700); half = 27; T = 200.0
    full = online_predict(Dummy(), rec, c, CFG, half)[1]
    keep = c < int(260 * 360) - 400; cut = types.SimpleNamespace(sig=rec.sig[: int(260 * 360)], bp=rec.bp[: int(260 * 360)])
    part = online_predict(Dummy(), cut, c[keep], CFG, half)[1]
    before = c[keep] < int(T * 360)
    assert before.sum() > 100 and np.array_equal(full[: keep.sum()][before], part[before])

def test_online_future_change_has_no_effect():
    rec, c = make(500); half = 27; T = 200.0; p0 = online_predict(Dummy(), rec, c, CFG, half)[1]
    sig2 = rec.sig.copy(); sig2[int(260 * 360):] *= -3.0                                  # distort the signal after 260 s
    rec2 = types.SimpleNamespace(sig=sig2, bp=sig2.copy()); p1 = online_predict(Dummy(), rec2, c, CFG, half)[1]
    before = c < int(T * 360); assert np.array_equal(p0[before], p1[before])
