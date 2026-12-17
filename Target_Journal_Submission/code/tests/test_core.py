"""Unit tests for matching, scoring, windows/RR features, canonical snapping, statistics and the training pool (synthetic data only)."""
import numpy as np, pytest
from ecgdet.config import load_config
from ecgdet.preprocessing.matching import match
from ecgdet.preprocessing.windows import pad_signal, extract, rr_features, RR_DIM
from ecgdet.preprocessing.signal import snap_to_fiducial, bandpass_snap, preprocess
from ecgdet.evaluation.scoring import score_record, metrics_pooled
from ecgdet.statistics.stats import bootstrap_weights, paired_boot, holm, wilcoxon_paired, record_error_rate
from ecgdet.data.records import Record, add_noise
from ecgdet.training.pool import TrainPool, class_weights, VARIANTS

CFG = load_config("quick")

def test_match_one_to_one_and_tolerance():
    ref = np.array([100, 200, 300]); det = np.array([105, 190, 400, 1000])
    dr, rd = match(ref, det, 20)
    assert list(dr) == [0, 1, -1] and list(rd) == [0, 1, -1, -1]          # 300 has no detection within 20; 400/1000 are false detections
    dr, rd = match(np.array([100]), np.array([95, 108]), 20)               # two candidates -> the nearer one wins, the other is a false detection
    assert dr[0] == 0 and rd[1] == -1
    dr, rd = match(np.array([], dtype=int), np.array([5]), 10); assert rd[0] == -1

def test_score_record_counts():
    ref_pos = np.array([100, 200, 300, 400]); ref_cls = np.array([0, 2, 1, 4])           # N, V, S, Q
    det = np.array([102, 199, 405, 500]); pred = np.array([0, 2, 4, 3])                   # 405 matches the Q beat (ignored), 500 is a false detection predicted F
    conf, fp = score_record(ref_pos, ref_cls, det, pred, tol=20)
    assert conf[0, 0] == 1 and conf[2, 2] == 1 and conf[1, 5] == 1                        # N ok, V ok, S missed by detector
    assert conf.sum() == 3 and fp.tolist() == [0, 0, 0, 1, 0]                             # Q-matched detection ignored; FP of predicted class F counted

def test_metrics_missed_beats_count_as_fn_and_false_dets_as_fp():
    C = np.zeros((4, 6), dtype=np.int64); Fp = np.zeros(5, dtype=np.int64)
    C[2, 2] = 8; C[2, 5] = 2; Fp[2] = 2                                                   # V: 8 TP, 2 missed, 2 false detections labelled V
    m = metrics_pooled(C, Fp)
    assert m["se"][2] == pytest.approx(0.8) and m["ppv"][2] == pytest.approx(0.8)

def test_rr_features_and_extract():
    c = np.arange(0, 3600, 360)                                                           # 1 beat per second
    f = rr_features(c, 360); assert f.shape == (len(c), RR_DIM)
    assert np.allclose(f[3, :2], [1.0, 1.0]) and np.allclose(f[3, 3:], 1.0)
    sig = np.arange(5000, dtype=np.float32); w = extract(pad_signal(sig), np.array([10, 2000]), 108, 144)
    assert w.shape == (2, 252) and w[1, 108] == 2000 and w[0, 0] == 0                     # edge padding at the start

def test_snap_moves_to_peak():
    n = 2000; x = np.zeros(n); x[1000] = 5.0; x[1003] = 1.0                                # impulse-like peak
    sig = np.convolve(x, np.hanning(9), mode="same").astype(np.float32); bp = bandpass_snap(sig, 360)
    s = snap_to_fiducial(bp, np.array([1010]), 27); assert abs(int(s[0]) - 1000) <= 4

def test_preprocess_uses_only_the_record_itself():
    rng = np.random.default_rng(1); raw = rng.normal(size=4000).astype(np.float32); a = preprocess(raw, CFG); b = preprocess(raw.copy(), CFG)
    assert np.allclose(a, b) and abs(np.median(a)) < 0.2

def test_holm_and_bootstrap_paired():
    out = holm([0.01, 0.04, 0.03, None, 0.5]); assert out[3] is None and out[0] == pytest.approx(0.04) and out[4] == pytest.approx(0.5)
    W = bootstrap_weights(20, 200, 1); assert W.shape == (200, 20) and (W.sum(1) == 20).all()
    rng = np.random.default_rng(0)
    def counts(acc):                                                                       # per-record V confusion with accuracy `acc`
        conf = np.zeros((1, 20, 4, 6), dtype=np.int64); fp = np.zeros((1, 20, 5), dtype=np.int64)
        conf[0, :, 2, 2] = rng.binomial(100, acc, 20); conf[0, :, 2, 0] = 100 - conf[0, :, 2, 2]; conf[0, :, 1, 1] = 50; conf[0, :, 0, 0] = 500; return conf, fp
    r = paired_boot(counts(0.95), counts(0.70), "f1_sv", W); assert r["estimate"] > 0 and r["ci_lo"] > 0 and r["p_boot"] < 0.05
    r0 = paired_boot(counts(0.8), counts(0.8), "f1_sv", W); assert r0["ci_lo"] < 0 < r0["ci_hi"]
    w = wilcoxon_paired(np.linspace(0, 1, 30), np.linspace(0, 1, 30) + 0.1); assert w["p"] < 0.01 and w["rank_biserial"] == pytest.approx(-1.0)

def test_add_noise_snr():
    rng = np.random.default_rng(0); raw = np.sin(np.linspace(0, 200, 20000)).astype(np.float32); noise = rng.normal(size=30000).astype(np.float32)
    out = add_noise(raw, noise, 12.0); n = out - raw; e = raw - np.median(raw)
    assert 20 * np.log10(np.sqrt(np.mean(e ** 2)) / np.sqrt(np.mean(n ** 2))) == pytest.approx(12.0, abs=0.2)

def _synthetic_record(seed=0, n_beats=60, fs=360):
    rng = np.random.default_rng(seed); pos = (np.arange(n_beats) * 300 + 400).astype(np.int64); sig = np.zeros(pos[-1] + 600, dtype=np.float32)
    cls = np.where(rng.random(n_beats) < 0.3, 2, 0).astype(np.int8)
    for p, c in zip(pos, cls):
        sig[p - 5:p + 6] += np.hanning(11).astype(np.float32) * (1.0 if c == 0 else -1.5)
    # detectors: a +8-sample shifted detector and one with a false detection
    det = {"xqrs": pos + 8, "pantompkins1985": np.sort(np.r_[pos + 8, pos[3] + 100]), "hamilton2002": pos - 3}
    return Record("mitdb", f"syn{seed}", 360, sig, pos, cls, det=det)

def test_train_pool_variants_labels_and_offsets():
    recs = [_synthetic_record(0), _synthetic_record(1)]; pool = TrainPool(recs, ["xqrs", "pantompkins1985", "hamilton2002"], CFG)
    rng = np.random.default_rng(0)
    base = pool.draw("base", rng); assert set(np.unique(base["y"])) <= {0, 2} and len(base["y"]) == 120
    jx = pool.draw("JX", rng); assert (jx["y"] == 4).sum() == len(pool.fp_idx) and len(pool.fp_idx) == 2                  # one false detection per record for pantompkins
    assert set(np.unique(pool.offset_pools["all"])) == {-3, 8}                                                           # empirical offsets of the seen detectors
    u = pool.draw("U", rng); assert u["rr"].shape == (len(u["y"]), RR_DIM)
    ca = pool.draw("CA", rng); assert (ca["y"] == 2).sum() == (base["y"] == 2).sum()                                      # class labels follow the snapped positions
    dil = pool.draw("DIL", rng); assert set(np.unique(dil["y"])) <= {0, 2, 4}
    cw = class_weights(jx["y"], 5); assert cw[4] == 1.0 and cw[0] == 1.0 and cw[2] > 1.0

def test_validation_rule_matches_preregistration():
    from ecgdet.data.records import split_validation, DS1
    cfg = load_config("full"); counts = {r: np.array([1000, 60 if r in (108, 116, 201, 209) else 0, 300 if r in (108, 116, 201, 209) else 0, 0, 0]) for r in DS1}
    tr, va = split_validation(cfg, counts); assert va == [108, 116, 201, 209] and not set(tr) & set(va) and len(tr) == 18

def test_fuse_detections():
    from ecgdet.posthoc import fuse
    a = np.array([100, 500, 900]); b = np.array([108, 905]); c = np.array([97, 505, 1500])
    u = fuse([a, b, c], 40, 1); assert len(u) == 4 and u[0] == 100 and abs(u[1] - 500) <= 5 and u[3] == 1500
    v = fuse([a, b, c], 40, 2); assert len(v) == 3 and 1500 not in v.tolist()                 # 1500 has a single vote
    assert fuse([], 40, 1).size == 0


def test_window_norm_option_is_amplitude_invariant_and_parameter_free():
    """inorm=True (post-hoc recipe R6/R7) z-scores each window: output is invariant to window gain/offset and adds no parameters."""
    import torch
    from ecgdet.models.cnn import build_model, count_params
    torch.manual_seed(0)
    a, b = build_model("cnn", 5, 0.3, False), build_model("cnn", 5, 0.3, True)
    assert count_params(a) == count_params(b)
    b.load_state_dict(a.state_dict()); b.eval()
    x, rr = torch.randn(3, 1, 252), torch.randn(3, 7)
    with torch.no_grad(): assert torch.allclose(b(x, rr), b(4.0 * x + 2.0, rr), atol=1e-4)
