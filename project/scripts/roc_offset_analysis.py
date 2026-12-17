#!/usr/bin/env python
"""Does ROC remove the detectors' systematic offset? For every test record and detector: mean matched-pair offset (detector - annotation, samples at 360 Hz, one-to-one +-150 ms matching) before and after record-level offset calibration
(det + o_det) - (ref + o_ref), where o = median(snap(c) - c) is computed from the centres only. Also the within-record spread (SD) and the share of matched beats within +-10 ms. No labels are used by ROC itself; the annotation is used here only to score it.
Writes results_v3/roc_offsets.json (+ per-class mean offset after ROC). Descriptive; part of the v3 addendum analyses."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np
from ecgdet.config import load_config
from ecgdet.data.records import records_for
from ecgdet.data.prepare import get_record
from ecgdet.preprocessing.detectors import DETECTORS
from ecgdet.preprocessing.matching import match
from ecgdet.preprocessing.record_rel import roc_offset

cfg = load_config("v3"); tol = int(round(cfg["matching"]["tol_ms"] * 360 / 1000)); half = int(round(cfg["signal"]["snap_win_ms"] * 360 / 1000)); ten = int(round(0.010 * 360))
out = {}
for dbk, db, split in (("ds2", "mitdb", "ds2"), ("svdb", "svdb", None), ("incartdb", "incartdb", None)):
    recs = [get_record(db, r, cfg) for r in records_for(db, cfg, split)]
    for d in DETECTORS:
        raw_m, roc_m, raw_sd, roc_sd, w10_raw, w10_roc, cls_off = [], [], [], [], [], [], {c: [] for c in range(4)}
        for r in recs:
            dp = r.det[d]; dr, _ = match(r.ref_pos, dp, tol); m = dr >= 0
            if m.sum() < 20: continue
            o_ref, o_det = roc_offset(r.bp, r.ref_pos, half), roc_offset(r.bp, dp, half)
            a = dp[dr[m]] - r.ref_pos[m]; b = (dp[dr[m]] + o_det) - (r.ref_pos[m] + o_ref)
            raw_m.append(a.mean()); roc_m.append(b.mean()); raw_sd.append(a.std()); roc_sd.append(b.std()); w10_raw.append((np.abs(a) <= ten).mean()); w10_roc.append((np.abs(b) <= ten).mean())
            for c in range(4):
                s = r.ref_cls[m] == c
                if s.sum() >= 5: cls_off[c].append(float(b[s].mean()))
        f = lambda x: float(np.mean(x)); g = lambda x: float(np.mean(np.abs(x)))
        out.setdefault(dbk, {})[d] = {"n_records": len(raw_m), "mean_abs_record_offset_raw": g(raw_m), "mean_abs_record_offset_roc": g(roc_m), "sd_across_records_raw": float(np.std(raw_m)), "sd_across_records_roc": float(np.std(roc_m)),
            "mean_within_record_sd_raw": f(raw_sd), "mean_within_record_sd_roc": f(roc_sd), "share_within_10ms_raw": f(w10_raw), "share_within_10ms_roc": f(w10_roc), "class_mean_offset_after_roc": {"NSVF"[c]: (float(np.mean(v)) if v else None) for c, v in cls_off.items()},
            "record_offsets_raw": [float(x) for x in raw_m], "record_offsets_roc": [float(x) for x in roc_m]}
        print(dbk, d, {k: round(v, 2) for k, v in out[dbk][d].items() if isinstance(v, float)}, flush=True)
json.dump(out, open(Path(__file__).resolve().parents[1] / "results_v3" / "roc_offsets.json", "w"), indent=1)
