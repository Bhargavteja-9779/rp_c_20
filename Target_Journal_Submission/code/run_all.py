#!/usr/bin/env python
"""Reproduce every number, table and figure.   python run_all.py --mode quick|full  [--stages prepare,audit,train,analysis,efficiency,figures,tables]
quick: ~minutes on 4 CPU cores (small subset, pipeline smoke test only; numbers are NOT results).  full: all experiments in the manuscript (resumable)."""
import argparse, sys, time, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from ecgdet.config import load_config, hardware_report

ALL = ["prepare", "audit", "train", "online", "analysis", "posthoc", "efficiency", "tables", "figures"]
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--mode", choices=["quick", "full", "v2", "lgbmctl", "v3", "v4", "v5", "v6"], default="quick"); ap.add_argument("--stages", default=",".join(ALL)); ap.add_argument("--workers", type=int, default=None)
    ap.add_argument("--only", default=None, help="comma-separated task-id prefixes (train stage)")
    a = ap.parse_args(); cfg = load_config(a.mode); stages = a.stages.split(","); t0 = time.time()
    from ecgdet.pipeline import log
    log(cfg, f"mode={a.mode} stages={stages} hardware={json.dumps(hardware_report())}")
    if "prepare" in stages:
        from ecgdet.data.prepare import prepare_all; prepare_all(cfg, log=lambda m: log(cfg, m))
    if "audit" in stages:
        from ecgdet.audit import stage_audit; stage_audit(cfg)
    if "train" in stages:
        from ecgdet.pipeline import stage_train_eval; stage_train_eval(cfg, workers=a.workers, only=a.only.split(",") if a.only else None)
    if "online" in stages and cfg["mode"] == "v4":
        from ecgdet.pipeline import stage_online; stage_online(cfg)
    if "v5" in stages and cfg["mode"] in ("v5", "v6"):
        from ecgdet.pipeline import stage_v5; stage_v5(cfg, workers=a.workers)
    if "v5posthoc" in stages and cfg["mode"] in ("v5", "v6"):
        from ecgdet.pipeline import stage_v5_posthoc; stage_v5_posthoc(cfg, workers=a.workers)
    if "analysis" in stages:
        from ecgdet.analysis import stage_analysis, stage_analysis_lgbmctl, stage_analysis_v3, stage_analysis_v4
        from ecgdet.analysis_v5 import stage_analysis_v5
        if cfg["mode"] == "v5" and "v5posthoc" in stages:
            from ecgdet.analysis_v5 import stage_analysis_v5_posthoc; stage_analysis_v5_posthoc(cfg)
        if cfg["mode"] == "v6":
            from ecgdet.analysis_v6 import stage_analysis_v6; stage_analysis_v6(cfg)
        else: stage_analysis_lgbmctl(cfg) if cfg["mode"] == "lgbmctl" else stage_analysis_v3(cfg) if cfg["mode"] == "v3" else stage_analysis_v4(cfg) if cfg["mode"] == "v4" else stage_analysis_v5(cfg) if cfg["mode"] == "v5" else stage_analysis(cfg)
    if any(x in stages for x in ("posthoc", "posthoc_fusion", "posthoc_shift", "posthoc_analysis")):     # exploratory, NOT pre-registered; re-uses saved models (the three parts can run in parallel processes)
        from ecgdet.posthoc import stage_posthoc, stage_posthoc_shift, analyze_posthoc
        if "posthoc" in stages or "posthoc_fusion" in stages: stage_posthoc(cfg)
        if "posthoc" in stages or "posthoc_shift" in stages: stage_posthoc_shift(cfg)
        if "posthoc" in stages or "posthoc_analysis" in stages: analyze_posthoc(cfg)
    if "efficiency" in stages:
        from ecgdet.efficiency import stage_efficiency; stage_efficiency(cfg)
    if "tables" in stages:
        from ecgdet.tables import make_tables; make_tables(cfg)
    if "figures" in stages:
        from ecgdet.visualization.figures import make_figures; make_figures(cfg)
    log(cfg, f"finished in {(time.time()-t0)/60:.1f} min")
if __name__ == "__main__": main()
