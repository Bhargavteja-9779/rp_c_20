"""Addendum v6: the loader reads an Icentia11k-style record (250 Hz, one channel 'ecg', symbols N/S/V/Q) and maps it onto the 360 Hz / AAMI convention of the other databases."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ecgdet.data.records import rec_name, records_for, load_raw_360, ICENTIA, CLASSES

def test_names_and_cohort():
    assert rec_name("icentia", 9) == "p00009_s00" and rec_name("incartdb", 3) == "I03" and rec_name("ltdb", 14046) == "14046"
    assert records_for("icentia", {"data": {}}) == ICENTIA and len(ICENTIA) == 12 and ICENTIA == sorted(ICENTIA)

def test_load_icentia_style_record(tmp_path):
    import wfdb
    fs = 250; n = 20 * fs; x = np.zeros((n, 1)); pos = np.array([100, 600, 1100, 1600, 2100]); sym = ["N", "V", "S", "Q", "N"]
    x[pos, 0] = 1.0
    d = tmp_path / "icentia"; d.mkdir(); wfdb.wrsamp("p00009_s00", fs=fs, units=["mV"], sig_name=["ecg"], p_signal=x, fmt=["16"], write_dir=str(d))
    wfdb.wrann("p00009_s00", "atr", pos, sym, write_dir=str(d))
    cfg = {"paths": {"raw": str(tmp_path)}, "signal": {"fs": 360}}
    raw, p, c, fs0 = load_raw_360("icentia", 9, cfg, max_sec=8)
    assert fs0 == 250 and abs(len(raw) - 8 * 360) <= 1
    assert list(c) == [0, 2, 1, 4, 0][:len(c)] and len(p) == 4          # only the 4 beats inside the first 8 s; Q -> 4 (ignored class); V -> 2; S -> 1
    assert np.all(np.abs(p - np.round(pos[:4] * 1.44)) <= 1)
    assert CLASSES[c[1]] == "V"
