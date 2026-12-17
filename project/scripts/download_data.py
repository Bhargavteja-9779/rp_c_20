#!/usr/bin/env python
"""Download the four public PhysioNet databases used in the paper into data/raw/ (requires internet; no credentials)."""
import sys
from pathlib import Path
import wfdb
RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
DBS = {"mitdb": "mitdb", "svdb": "svdb", "nstdb": "nstdb", "incartdb": "incartdb"}
for name, db in DBS.items():
    d = RAW / name
    if d.exists() and any(d.iterdir()): print(f"{name}: already present"); continue
    d.mkdir(parents=True, exist_ok=True); print(f"downloading {db} -> {d}", flush=True); wfdb.dl_database(db, str(d))
print("done")
