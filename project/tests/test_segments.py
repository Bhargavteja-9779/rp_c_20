"""Unit tests of the self-check scores and of the segment layout (addendum v5)."""
import sys, types
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ecgdet.evaluation.segments import n_segments, seg_index, segment_scores, evaluate_segments

CFG = {"signal": {"fs": 360, "snap_win_ms": 75}, "matching": {"tol_ms": 150}, "window": {"left": 108, "right": 144}}

def make(seconds=300, jitter=0, seed=0):
    rng = np.random.default_rng(seed); fs = 360; n = seconds * fs; sig = np.zeros(n, np.float32)
    c = np.arange(200, n - 400, 300); sig[c] = 1.0; sig[c - 1] = 0.4; sig[c + 1] = 0.4
    det = c + (rng.integers(-jitter, jitter + 1, len(c)) if jitter else 0)
    rec = types.SimpleNamespace(sig=sig, bp=sig.copy(), ref_pos=c.astype(np.int64), ref_cls=np.zeros(len(c), np.int8), det={"xqrs": det.astype(np.int64), "hamilton2002": c.astype(np.int64), "pantompkins1985": det.astype(np.int64)})
    return rec

def test_layout():
    fs = 360
    assert n_segments(600 * fs, fs) == 10 and n_segments(629 * fs, fs) == 10 and n_segments(630 * fs, fs) == 11
    assert list(seg_index(np.array([0, 21599, 21600]), fs)) == [0, 0, 1]

def test_scores_scatter_and_agreement():
    exact = segment_scores(make(300, 0), "pantompkins1985", CFG); jit = segment_scores(make(300, 12), "pantompkins1985", CFG)
    assert (exact["s1"] < 1.0).all() and (jit["s1"] > exact["s1"]).all()             # jittered centres have larger residual scatter
    assert (exact["u1"] == 0).all()                                                    # identical partner (hamilton = reference) -> full agreement
    rec = make(300, 0); rec.det["xqrs"] = rec.det["xqrs"][::2]; sc = segment_scores(rec, "xqrs", CFG)
    assert (sc["u1"] > 0.3).all()                                                      # half the beats missing: Dice agreement ~ 2/3, U1 ~ 1/3
    rec = make(300, 0); rec.det["pantompkins1985"] = rec.det["pantompkins1985"][:3]; assert np.isinf(segment_scores(rec, "pantompkins1985", CFG)["s1"]).all()                  # fewer than 10 detections in every segment

def test_segment_counts_sum_to_record_counts():
    class P:
        roc = False; tm = False
        def predict_proba(self, w, rr): p = np.zeros((len(w), 4)); p[:, 0] = 1; return p
    rec = make(600, 3); out = evaluate_segments(P(), [rec], ["pantompkins1985"], CFG)["pantompkins1985"]
    conf, fp, ri, ki = out; assert conf.shape[0] == 10 and (ri == 0).all() and list(ki) == list(range(10))
    assert conf.sum() == len(rec.ref_pos) or abs(int(conf.sum()) - len(rec.ref_pos)) <= 2     # beats of the dropped tail are not counted
