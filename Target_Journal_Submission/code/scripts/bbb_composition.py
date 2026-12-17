#!/usr/bin/env python
"""Descriptive data audit (no model involved): share of bundle-branch-block beats (AAMI N class symbols L and R) among the N-class reference beats of every MIT-BIH record
used in this study. Motivated by the per-record error analysis (results/vfp_by_record.json). Writes results/bbb_composition.json."""
import sys, json
from pathlib import Path
import wfdb
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
from ecgdet.data.records import DS1, DS2, AAMI
raw = ROOT / "data" / "raw" / "mitdb"
out = {}
for split, recs in (("ds1", DS1), ("ds2", DS2)):
    for r in recs:
        a = wfdb.rdann(str(raw / str(r)), "atr"); sy = [s for s in a.symbol if s in AAMI]
        n = [s for s in sy if AAMI[s] == 0]; out[str(r)] = {"split": split, "n_N": len(n), "n_L": n.count("L"), "n_R": n.count("R"), "frac_LR_of_N": (n.count("L") + n.count("R")) / max(len(n), 1)}
tot = {s: {k: sum(v[k] for v in out.values() if v["split"] == s) for k in ("n_N", "n_L", "n_R")} for s in ("ds1", "ds2")}
for s in tot: tot[s]["frac_LR_of_N"] = (tot[s]["n_L"] + tot[s]["n_R"]) / tot[s]["n_N"]
json.dump({"per_record": out, "totals": tot}, open(ROOT / "results" / "bbb_composition.json", "w"), indent=1); print(json.dumps(tot))
