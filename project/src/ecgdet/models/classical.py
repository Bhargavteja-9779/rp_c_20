"""B1 logistic regression and B2 LightGBM on hand-crafted features (RR + morphology)."""
from __future__ import annotations
import numpy as np
from scipy.stats import skew, kurtosis
from ..preprocessing.record_rel import tm_features

def morph_scalars(w: np.ndarray) -> np.ndarray:
    """8 scalar morphology descriptors from windows (N,252) with the centre at index 108."""
    c = 108; seg = w[:, c - 30:c + 30]
    mx, mn = seg.max(1), seg.min(1); amax = np.abs(seg).max(1) + 1e-6
    width = (np.abs(w[:, c - 60:c + 60]) > 0.3 * amax[:, None]).sum(1)
    return np.stack([w[:, c], mx, mn, w.max(1) - w.min(1), (w ** 2).mean(1), width.astype(np.float32), skew(w, axis=1), kurtosis(w, axis=1)], 1).astype(np.float32)

def features_B1(w, rr): return np.concatenate([rr, morph_scalars(w)], 1)
def features_B2(w, rr): return np.concatenate([rr, morph_scalars(w), w[:, ::4]], 1)
def features_B2tm(w2, rr):
    """w2 (N,2,252): [beat window, record template] -> B2 features + 69 template-relative features (v3)."""
    return np.concatenate([features_B2(w2[:, 0], rr), tm_features(w2[:, 0], w2[:, 1])], 1)

class SklearnPredictor:
    def __init__(self, model, featfn, scaler=None, n_out=4):
        self.model, self.featfn, self.scaler, self.n_out = model, featfn, scaler, n_out
    def predict_proba(self, w, rr):
        X = self.featfn(w, rr)
        if self.scaler is not None: X = self.scaler.transform(X)
        p = self.model.predict_proba(X)
        out = np.zeros((len(X), self.n_out), dtype=np.float32); out[:, self.model.classes_.astype(int)] = p
        return out

def fit_B1(w, rr, y, sw, n_out):
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    X = features_B1(w, rr); sc = StandardScaler().fit(X)
    m = LogisticRegression(max_iter=300).fit(sc.transform(X), y, sample_weight=sw)
    return SklearnPredictor(m, features_B1, sc, n_out)

def fit_B2(w, rr, y, sw, n_out, seed, tm=False):
    import lightgbm as lgb
    ff = features_B2tm if tm else features_B2
    m = lgb.LGBMClassifier(n_estimators=300, learning_rate=0.05, num_leaves=31, subsample=0.8, subsample_freq=1, colsample_bytree=0.8,
                           random_state=seed, n_jobs=1, verbose=-1).fit(ff(w, rr), y, sample_weight=sw)
    p = SklearnPredictor(m, ff, None, n_out); p.tm = tm
    return p
