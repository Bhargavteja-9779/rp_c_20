"""Build and cache all records (pre-processed signal, annotations, detector outputs)."""
from __future__ import annotations
import pickle, time
from pathlib import Path
import numpy as np
from .records import Record, build_record, records_for, load_noise, add_noise, load_raw_360
from ..preprocessing.detectors import DETECTORS, detect
from ..preprocessing.signal import preprocess

def _cache_path(cfg, key): return Path(cfg["paths"]["cache"]) / f"{key}.pkl"

def get_record(db: str, rec: int, cfg: dict, detectors=DETECTORS, keep_raw: bool = False) -> Record:
    p = _cache_path(cfg, f"{db}_{rec}_{'raw' if keep_raw else 'std'}")
    if p.exists():
        r = pickle.load(open(p, "rb"))
        miss = [d for d in detectors if d not in r.det]
        if not miss: return r
    else:
        r = build_record(db, rec, cfg, keep_raw=keep_raw); miss = list(detectors)
    for d in miss: r.det[d] = detect(d, r.sig, cfg["signal"]["fs"])
    r._bp = None
    pickle.dump(r, open(p, "wb"), protocol=4)
    return r

def get_noisy_record(rec: int, kind: str, snr: float, cfg: dict, detectors=DETECTORS) -> Record:
    """DS2 record with NSTDB noise added to the raw (resampled, un-normalised) signal, re-preprocessed, detectors re-run."""
    p = _cache_path(cfg, f"noisy_{rec}_{kind}_{int(snr)}")
    if p.exists():
        r = pickle.load(open(p, "rb"))
        if all(d in r.det for d in detectors): return r
    base = get_record("mitdb", rec, cfg, detectors=[], keep_raw=True)
    noise = load_noise(kind, cfg)
    raw = add_noise(base.raw, noise, snr, offset=(rec * 977) % len(noise))      # deterministic noise offset per record
    r = Record("mitdb", f"{rec}_{kind}{int(snr)}", base.fs0, preprocess(raw, cfg), base.ref_pos, base.ref_cls)
    for d in detectors: r.det[d] = detect(d, r.sig, cfg["signal"]["fs"])
    pickle.dump(r, open(p, "wb"), protocol=4)
    return r

def prepare_all(cfg: dict, log=print) -> dict:
    """Prepare every record needed by the experiments. Returns {'train','test'} bookkeeping."""
    t0 = time.time(); out = {}
    for db, split in [("mitdb", "ds1"), ("mitdb", "ds2_full"), ("svdb", None), ("incartdb", None)]:
        recs = records_for(db, cfg, split); n = 0
        for r in recs:
            get_record(db, r, cfg); n += 1
        out[f"{db}:{split}"] = len(recs); log(f"prepared {db} {split}: {len(recs)} records ({time.time()-t0:.0f}s)")
    ids = records_for("mitdb", cfg, "ds2")                                                  # NSTDB-noise copies of the (primary) DS2 records
    for k in cfg["robustness"]["noise_types"]:
        for snr in cfg["robustness"]["snr_db"]:
            for r in ids: get_noisy_record(r, k, snr, cfg)
        log(f"prepared noisy DS2 ({k}): {len(ids) * len(cfg['robustness']['snr_db'])} records ({time.time()-t0:.0f}s)")
    return out
