#!/usr/bin/env python
"""Addendum v6: scan the beat annotations of segment s00 of Icentia11k patients p00000 ... p00159 (PhysioNet 'icentia11k-continuous-ecg' 1.0, CC BY-NC-SA 4.0)
and apply the declared selection rule: the FIRST 12 patients, in ID order, whose s00 holds >= 30 'V' annotations in its first 3600 s (900,000 samples at 250 Hz).
Only annotation files (.atr, ~50 kB) are used; no signal sample is read.  Run it as   python -I scripts/scan_icentia.py DEST_DIR [OUT.csv]
(DEST_DIR must be a new or empty directory: downloaded files are untrusted data and are only parsed by wfdb)."""
import csv, collections, sys, time, warnings
from pathlib import Path
import numpy as np
import requests, wfdb
warnings.filterwarnings("ignore")
BASE = "https://physionet.org/files/icentia11k-continuous-ecg/1.0"; UA = {"User-Agent": "ecgdet-reproduction/1.0"}
N_SCAN, LIM, MIN_V, N_SELECT = 160, 900_000, 30, 12

def fetch(patient: int, ext: str, dest: Path) -> Path:
    p = f"p{patient:05d}"; out = dest / f"{p}_s00.{ext}"
    for _ in range(5):
        if out.exists() and out.stat().st_size > 0 and not out.read_bytes()[:6] == b"<html>": return out
        r = requests.get(f"{BASE}/p{patient // 1000:02d}/{p}/{p}_s00.{ext}", headers=UA, timeout=90)
        if r.status_code == 200 and not r.content[:6] == b"<html>": out.write_bytes(r.content); return out
        time.sleep(2)
    raise RuntimeError(f"could not fetch {out.name}")

if __name__ == "__main__":
    dest = Path(sys.argv[1]); dest.mkdir(parents=True, exist_ok=True); out_csv = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("icentia_scan_s00.csv")
    rows = []
    for i in range(N_SCAN):
        fetch(i, "hea", dest); fetch(i, "atr", dest); a = wfdb.rdann(str(dest / f"p{i:05d}_s00"), "atr"); s = np.asarray(a.sample); sym = np.array(a.symbol); w = s < LIM
        c = collections.Counter(sym[w]); notes = sorted({n for n, ww in zip(a.aux_note, w) if ww and n and n != ")"})
        rows.append({"patient": f"p{i:05d}", "N": c.get("N", 0), "S": c.get("S", 0), "V": c.get("V", 0), "Q": c.get("Q", 0), "rhythm_notes": ";".join(notes)})
    sel = [r["patient"] for r in rows if r["V"] >= MIN_V][:N_SELECT]
    for r in rows: r["selected"] = int(r["patient"] in sel)
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("selected:", sel); print("V in cohort:", sum(r["V"] for r in rows if r["selected"]), "S in cohort:", sum(r["S"] for r in rows if r["selected"]))
