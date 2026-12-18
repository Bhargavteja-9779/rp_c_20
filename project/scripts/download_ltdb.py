#!/usr/bin/env python
"""Addendum v5: download the first 60 minutes of the seven records of the MIT-BIH Long-Term ECG Database (PhysioNet 'ltdb') into data/raw/ltdb/
(requires internet; no credentials). Only the first 3600 s of the signal and of the beat annotations are kept (declared in experiments/PREREGISTRATION_ADDENDUM_v5.md)."""
import warnings
from pathlib import Path
import wfdb
warnings.filterwarnings("ignore")
RAW = Path(__file__).resolve().parents[1] / "data" / "raw" / "ltdb"; RAW.mkdir(parents=True, exist_ok=True)
RECS = ["14046", "14134", "14149", "14157", "14172", "14184", "15814"]; SEC = 3600
for r in RECS:
    if (RAW / f"{r}.hea").exists() and (RAW / f"{r}.atr").exists(): print(r, "already present"); continue
    h = wfdb.rdheader(r, pn_dir="ltdb"); n = int(SEC * h.fs)
    rec = wfdb.rdrecord(r, pn_dir="ltdb", sampto=n)
    try: rec.wrsamp(write_dir=str(RAW))
    except ValueError:                                                                       # record 15814 is stored in format 310, which wfdb cannot write: keep lead ECG1 only, re-encoded as 16-bit
        wfdb.wrsamp(r, fs=h.fs, units=[rec.units[0]], sig_name=[rec.sig_name[0]], p_signal=rec.p_signal[:, :1], fmt=["16"], write_dir=str(RAW))
    ann = wfdb.rdann(r, "atr", pn_dir="ltdb", sampto=n); ann.wrann(write_dir=str(RAW)); print(r, int(h.fs), "Hz", rec.sig_name, len(rec.d_signal) if rec.d_signal is not None else len(rec.p_signal), "samples", len(ann.sample), "annotations", flush=True)
print("done")
