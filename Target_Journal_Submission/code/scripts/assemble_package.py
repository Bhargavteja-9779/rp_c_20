#!/usr/bin/env python
"""Assemble /Target_Journal_Submission (inside the repository root) from the project: manuscript, code, results, figures, tables, supplementary, REVIEW stays as written.
Large regenerable artefacts (data, caches, trained weights) are not copied."""
import shutil, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]; T = P.parent / "Target_Journal_Submission"
def cp(src, dst, ignore=None):
    src, dst = Path(src), Path(dst)
    if not src.exists(): print("missing", src); return
    if src.is_dir(): shutil.copytree(src, dst, dirs_exist_ok=True, ignore=ignore)
    else: dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src, dst)
IGN = shutil.ignore_patterns("__pycache__", "*.pyc", ".pytest_cache", "cache", "models", "raw")
# code
code = T / "code"
for d in ("src", "tests", "config", "scripts", "experiments", "manuscript", "supplementary"): cp(P / d, code / d, IGN)
cp(P / "run_all.py", code / "run_all.py"); cp(P / "requirements.txt", code / "requirements.txt"); cp(P / "README.md", code / "README.md"); cp(P / "environment.yml", code / "environment.yml")
(code / "experiments").mkdir(exist_ok=True)
# results
res = T / "results"
for f in ("raw_results.csv", "metrics.json", "statistics.json", "error_decomposition.json", "per_record_error.json", "noise_robustness.json", "shift_curves.json", "efficiency.json", "task_times.json",
          "vfp_by_record.json", "bbb_composition.json", "jackknife.json", "posthoc_results.json", "posthoc_fusion_counts.json", "posthoc_shift_counts.json", "dev_baseline_cv.json", "dev_baseline_cv_r67.json", "deviations.md"):
    cp(P / "results" / f, res / f)
cp(P / "results" / "audit", res / "audit"); cp(P / "results" / "citations", res / "citations"); cp(P / "results" / "counts", res / "counts_v1"); cp(P / "results" / "logs", res / "experiment_logs")
if (P / "results_v2").exists():
    for f in ("raw_results.csv", "metrics.json", "statistics.json", "error_decomposition.json", "per_record_error.json", "jackknife.json", "vfp_by_record.json", "task_times.json"): cp(P / "results_v2" / f, res / "v2" / f)
    cp(P / "results_v2" / "counts", res / "v2" / "counts"); cp(P / "results_v2" / "logs", res / "v2" / "experiment_logs")
if (P / "results_lgbmctl").exists():
    for f in ("metrics.json", "statistics.json"): cp(P / "results_lgbmctl" / f, res / "lgbm_controls" / f)
    cp(P / "results_lgbmctl" / "counts", res / "lgbm_controls" / "counts"); cp(P / "results_lgbmctl" / "logs", res / "lgbm_controls" / "experiment_logs")
    cp(P / "results_lgbmctl" / "tables", T / "tables" / "lgbm_controls")
if (P / "results_v3").exists():                                                              # v3 addendum: record-relative representation (DS1-only CV, confirmatory test run, ROC-offset analysis)
    for f in ("metrics.json", "statistics.json", "dev_cv_lgbm.json", "dev_cv_cnn.json", "roc_offsets.json", "vfp_by_record.json", "posthoc_template_swap.json"): cp(P / "results_v3" / f, res / "v3" / f)
    cp(P / "results_v3" / "counts", res / "v3" / "counts"); cp(P / "results_v3" / "logs", res / "v3" / "experiment_logs"); cp(P / "results_v3" / "tables", T / "tables" / "v3")
if (P / "results_v5").exists():                                                              # v5 addendum: fresh database (LTDB) and self-check referral
    for f in ("metrics.json", "statistics.json", "referral.json", "referral_baselines.json"): cp(P / "results_v5" / f, res / "v5" / f)
    cp(P / "results_v5" / "segments_posthoc", res / "v5" / "segments_posthoc")
    cp(P / "results_v5" / "counts", res / "v5" / "counts"); cp(P / "results_v5" / "segments", res / "v5" / "segments"); cp(P / "results_v5" / "logs", res / "v5" / "experiment_logs")
if (P / "results_v6").exists():                                                              # v6 addendum: wearable chest patch (Icentia11k)
    for f in ("metrics.json", "statistics.json", "referral.json", "referral_baselines.json", "hypotheses_v6.json", "cohort.json", "per_patient.json", "loo_posthoc.json", "loo_referral_posthoc.json"): cp(P / "results_v6" / f, res / "v6" / f)
    cp(P / "results_v6" / "segments_posthoc", res / "v6" / "segments_posthoc")
    cp(P / "results_v6" / "counts", res / "v6" / "counts"); cp(P / "results_v6" / "segments", res / "v6" / "segments"); cp(P / "results_v6" / "logs", res / "v6" / "experiment_logs")
if (P / "results_v4").exists():                                                              # v4 addendum: online operation, other architectures, label-free loss indicator
    for f in ("metrics.json", "statistics.json", "loss_indicator.json"): cp(P / "results_v4" / f, res / "v4" / f)
    cp(P / "results_v4" / "counts", res / "v4" / "counts"); cp(P / "results_v4" / "logs", res / "v4" / "experiment_logs"); cp(P / "results_v4" / "tables", T / "tables" / "v4")
# figures and tables
cp(P / "figures", T / "figures"); cp(P / "tables", T / "tables")
cp(P / "results_v2" / "figures", T / "figures" / "v2"); cp(P / "results_v2" / "tables", T / "tables" / "v2")
# supplementary
sup = T / "supplementary"; cp(P / "supplementary", sup); cp(P / "experiments" / "PREREGISTRATION.md", sup / "PREREGISTRATION.md"); cp(P / "results" / "deviations.md", sup / "deviations.md")
cp(P / "results" / "audit" / "hardcoded_numbers.txt", sup / "hardcoded_numbers_audit.txt")
cp(P / "experiments" / "PREREGISTRATION_ADDENDUM_v3.md", sup / "PREREGISTRATION_ADDENDUM_v3.md")
cp(P / "experiments" / "PREREGISTRATION_ADDENDUM_v4.md", sup / "PREREGISTRATION_ADDENDUM_v4.md")
cp(P / "experiments" / "PREREGISTRATION_ADDENDUM_v5.md", sup / "PREREGISTRATION_ADDENDUM_v5.md")
cp(P / "experiments" / "PREREGISTRATION_ADDENDUM_v6.md", sup / "PREREGISTRATION_ADDENDUM_v6.md"); cp(P / "experiments" / "icentia_scan_s00.csv", sup / "icentia_scan_s00.csv")
print("assembled", T)
