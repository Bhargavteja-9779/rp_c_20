#!/usr/bin/env python
"""Addendum v6: download segment s00 (header, beat annotations, signal; about 2.1 MB per patient) of the 12 selected Icentia11k patients into data/raw/icentia/
(PhysioNet 'icentia11k-continuous-ecg' 1.0, CC BY-NC-SA 4.0; requires internet, no credentials). The patients are those selected by scripts/scan_icentia.py
(first 12 patients in ID order with >= 30 V annotations in the first 900,000 samples of s00; experiments/PREREGISTRATION_ADDENDUM_v6.md).  Only the first 3,600 s are used downstream.
Run as   python -I scripts/download_icentia.py [DEST_DIR]   (default data/raw/icentia, which must be new or empty)."""
import sys, time, warnings
from pathlib import Path
import numpy as np
import requests, wfdb
warnings.filterwarnings("ignore")
PATIENTS = [9, 10, 15, 18, 19, 29, 30, 62, 63, 75, 76, 82]
BASE = "https://physionet.org/files/icentia11k-continuous-ecg/1.0"; UA = {"User-Agent": "ecgdet-reproduction/1.0"}

def fetch(patient: int, ext: str, dest: Path) -> Path:
    p = f"p{patient:05d}"; out = dest / f"{p}_s00.{ext}"
    for _ in range(6):
        if out.exists() and out.stat().st_size > 0 and out.read_bytes()[:6] != b"<html>": return out
        r = requests.get(f"{BASE}/p{patient // 1000:02d}/{p}/{p}_s00.{ext}", headers=UA, timeout=180)
        if r.status_code == 200 and r.content[:6] != b"<html>" and len(r.content) > 0: out.write_bytes(r.content); return out
        time.sleep(3)
    raise RuntimeError(f"could not fetch {out.name}")

if __name__ == "__main__":
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "data" / "raw" / "icentia"; dest.mkdir(parents=True, exist_ok=True)
    for i in PATIENTS:
        for ext in ("hea", "atr", "dat"): fetch(i, ext, dest)
        b = str(dest / f"p{i:05d}_s00"); h = wfdb.rdheader(b); a = wfdb.rdann(b, "atr"); s = np.asarray(a.sample); sym = np.array(a.symbol); w = s < 900_000
        nv = int(((sym == "V") & w).sum()); assert nv >= 30, (i, nv)
        print(f"p{i:05d}", int(h.fs), "Hz", h.sig_name, h.sig_len, "samples;", "N", int(((sym == 'N') & w).sum()), "S", int(((sym == 'S') & w).sum()), "V", nv, "Q", int(((sym == 'Q') & w).sum()), flush=True)
    print("done")
