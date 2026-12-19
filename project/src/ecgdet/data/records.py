"""Record lists, label maps, loading, resampling and caching for MITDB / SVDB / INCART / NSTDB."""
from __future__ import annotations
from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path
import warnings
import numpy as np
from scipy.signal import resample_poly
from ..preprocessing.signal import preprocess, bandpass_snap

warnings.filterwarnings("ignore", category=DeprecationWarning)

MIT_EXCLUDED = [102, 104, 107, 217]                      # paced rhythm
DS1 = [101, 106, 108, 109, 112, 114, 115, 116, 118, 119, 122, 124, 201, 203, 205, 207, 208, 209, 215, 220, 223, 230]
DS2 = [100, 103, 105, 111, 113, 117, 121, 123, 200, 202, 210, 212, 213, 214, 219, 221, 222, 228, 231, 232, 233, 234]
SVDB = [800 + i for i in range(0, 13)] + [820 + i for i in range(0, 10)] + [840 + i for i in range(0, 55)]
INCART = list(range(1, 76))
LTDB = [14046, 14134, 14149, 14157, 14172, 14184, 15814]   # addendum v5: MIT-BIH Long-Term ECG Database, first 3600 s, lead ECG1 (never used before v5)
ICENTIA = [9, 10, 15, 18, 19, 29, 30, 62, 63, 75, 76, 82]  # addendum v6: Icentia11k chest-patch recordings, segment s00 of these patients, first 3600 s (selection rule: experiments/PREREGISTRATION_ADDENDUM_v6.md)
CLASSES = ["N", "S", "V", "F"]                            # 0..3; 4 = Q (ignored); X = reject/non-beat (model output 4)
AAMI = {"N": 0, "L": 0, "R": 0, "e": 0, "j": 0, "A": 1, "a": 1, "J": 1, "S": 1, "V": 2, "E": 2, "F": 3}
BEAT_SYMBOLS = set("NLRBAaJSVrFejnE/fQ?")
DB_DIR = {"mitdb": "mitdb", "svdb": "svdb", "incartdb": "incartdb", "nstdb": "nstdb", "ltdb": "ltdb", "icentia": "icentia"}
LEAD = {"mitdb": "MLII", "svdb": "ECG1", "incartdb": "II", "ltdb": "ECG1", "icentia": "ecg"}

def rec_name(db: str, rec: int) -> str:
    if db == "icentia": return f"p{rec:05d}_s00"
    return f"I{rec:02d}" if db == "incartdb" else str(rec)

def records_for(db: str, cfg: dict, split: str | None = None) -> list[int]:
    n_tr, n_te = cfg["data"].get("max_train_records"), cfg["data"].get("max_test_records")
    if db == "mitdb":
        if split == "ds1": r = DS1
        elif split == "ds2": r = [x for x in DS2 if x not in cfg["data"]["ds2_primary_exclude"]]
        elif split == "ds2_full": r = DS2
        else: r = DS1 + DS2
        lim = n_tr if split == "ds1" else n_te
        return r[:lim] if lim else r
    if db == "ltdb": return list(LTDB)
    if db == "icentia": return list(ICENTIA)
    r = SVDB if db == "svdb" else INCART
    return r[:n_te] if n_te else r

def split_validation(cfg: dict, counts: dict[int, np.ndarray] | None = None) -> tuple[list[int], list[int]]:
    """Return (train_records, val_records) of DS1 by the pre-registered positional rule."""
    ds1 = sorted(records_for("mitdb", cfg, "ds1")) if cfg["data"].get("max_train_records") is None else sorted(DS1)
    pos = cfg["data"]["val_positions"]
    val = [ds1[i] for i in pos if i < len(ds1)]
    if counts is not None and cfg["data"].get("max_train_records") is None:
        tot = sum(counts[r] for r in val)
        if tot[1] < 50 or tot[2] < 200:
            val = [ds1[i] for i in cfg["data"]["val_positions_fallback"] if i < len(ds1)]
    if cfg["data"].get("max_train_records"):                         # quick mode: smaller deterministic split
        ds1 = sorted(DS1)[: cfg["data"]["max_train_records"] + 2]
        val = ds1[-2:]; ds1 = ds1[:-2]; return ds1, val
    return [r for r in ds1 if r not in val], val

@dataclass
class Record:
    db: str
    name: str
    fs0: int
    sig: np.ndarray                  # preprocessed, 360 Hz, float32
    ref_pos: np.ndarray              # int64, 360 Hz sample index, all beat annotations
    ref_cls: np.ndarray              # int8: 0 N,1 S,2 V,3 F,4 Q(ignored)
    raw: np.ndarray | None = None    # resampled, un-normalised (mV) – needed for noise injection
    det: dict = field(default_factory=dict)   # detector name -> int64 positions
    _bp: np.ndarray | None = None
    @property
    def bp(self) -> np.ndarray:
        if self._bp is None: self._bp = bandpass_snap(self.sig)
        return self._bp

def _channel(sig_names: list[str], want: str) -> int:
    up = [s.upper() for s in sig_names]
    return up.index(want.upper()) if want.upper() in up else 0

def load_raw_360(db: str, rec: int, cfg: dict, max_sec: float | None = None):
    """Load lead, resample to 360 Hz. Returns (raw360 float32, ref_pos360, ref_cls, fs0)."""
    import wfdb
    base = str(Path(cfg["paths"]["raw"]) / DB_DIR[db] / rec_name(db, rec))
    hdr = wfdb.rdheader(base); fs0 = int(round(hdr.fs))
    sampto = int(max_sec * fs0) if max_sec else None
    r = wfdb.rdrecord(base, sampto=sampto)
    x = np.nan_to_num(r.p_signal[:, _channel(r.sig_name, LEAD[db])]).astype(np.float64)
    ann = wfdb.rdann(base, "atr", sampto=sampto)
    keep = [i for i, s in enumerate(ann.symbol) if s in BEAT_SYMBOLS]
    pos0 = np.asarray(ann.sample)[keep]; sym = [ann.symbol[i] for i in keep]
    cls = np.array([AAMI.get(s, 4) for s in sym], dtype=np.int8)
    fs = cfg["signal"]["fs"]
    if fs0 != fs:
        fr = Fraction(fs, fs0).limit_denominator(1000)
        x = resample_poly(x, fr.numerator, fr.denominator)
    pos = np.round(pos0 * fs / fs0).astype(np.int64)
    ok = (pos >= 0) & (pos < len(x))
    return x.astype(np.float32), pos[ok], cls[ok], fs0

def build_record(db: str, rec: int, cfg: dict, keep_raw: bool = False) -> Record:
    ms = cfg["data"]["external_max_sec"] if db in ("svdb", "incartdb") else (cfg["data"].get("fresh_max_sec", 3600) if db in ("ltdb", "icentia") else None)
    raw, pos, cls, fs0 = load_raw_360(db, rec, cfg, ms)
    return Record(db, rec_name(db, rec), fs0, preprocess(raw, cfg), pos, cls, raw if keep_raw else None)

def load_noise(kind: str, cfg: dict) -> np.ndarray:
    import wfdb
    r = wfdb.rdrecord(str(Path(cfg["paths"]["raw"]) / "nstdb" / kind))
    return r.p_signal[:, 0].astype(np.float32)

def add_noise(raw: np.ndarray, noise: np.ndarray, snr_db: float, offset: int = 0) -> np.ndarray:
    """Add NSTDB noise so that 20*log10(rms(ecg)/rms(noise_scaled)) = snr_db (computed on the whole record)."""
    n = np.resize(np.roll(noise, -offset), raw.shape[0]).astype(np.float64)
    n = n - n.mean()
    e = raw.astype(np.float64) - np.median(raw)
    g = np.sqrt(np.mean(e ** 2)) / (np.sqrt(np.mean(n ** 2)) * 10 ** (snr_db / 20.0))
    return (raw + g * n).astype(np.float32)
