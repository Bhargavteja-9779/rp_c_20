# ecgdet – heartbeat classification behind real QRS detectors: detector-in-the-loop evaluation, record-relative inputs and a label-free self-check

Code, protocol and results accompanying the manuscript *When the Beat Finder Is Wrong: Making Wearable-ECG Heartbeat Classifiers Reliable Behind Real QRS Detectors*.

## What is here
| Path | Content |
|---|---|
| `src/ecgdet/` | package: data handling, QRS detectors, matching/scoring, models, detector-aware training pool, trainer, statistics, audit, analysis, figures, tables |
| `run_all.py` | single entry point: `--mode quick` (pipeline smoke test, **numbers are not results**), `--mode full` (pre-registered experiments, "v1") `--mode v2` (post-hoc re-run of the neural arms with the recipe chosen by DS1-only cross-validation) or `--mode lgbmctl` (post-hoc LightGBM controls U / CA / DIL against the DAT variant; deviation 13) or `--mode v3` (protocol addendum v3: record-relative representation ROC / TM, test-set run of the arm selected on DS1-only CV; deviation 14; the DS1 development study is `scripts/dev_v3_cv.py`, the offset analysis `scripts/roc_offset_analysis.py`, the post-hoc template-swap test `scripts/posthoc_template_swap.py`, run after `--mode v3`) `--mode v4` (addendum v4: ROC+TM for ResNet-1D and TinyDS, stages `train`, then `online` for the causal evaluation of the saved v3 models, then `analysis`; the label-free loss indicator is `scripts/loss_indicator.py`) |
| `scripts/download_ltdb.py` | addendum v5: downloads the first hour of the seven MIT-BIH Long-Term ECG Database records into `data/raw/ltdb/`; `python run_all.py --mode v5 --stages v5,v5posthoc,analysis` then evaluates all saved models on it (H15), scores 60-s segments (H16) and adds the post-hoc confidence and noise baselines; inference only, but it needs the trained models of the earlier modes (not distributed because of their size; regenerate them with the earlier modes' `--stages train`) |
| `scripts/scan_icentia.py`, `scripts/download_icentia.py` | addendum v6: `scan_icentia.py DEST_DIR experiments/icentia_scan_s00.csv` counts the beat annotations of segment s00 of Icentia11k patients p00000–p00159 and applies the declared selection rule (first 12 patients with ≥ 30 V annotations in the first 3,600 s); `download_icentia.py` downloads the selected segments into `data/raw/icentia/`; `python run_all.py --mode v6 --stages v5,v5posthoc,analysis` then applies the saved models unchanged (H17, H18; results in `results_v6/`) |
| `config/default.yaml`, `config/quick.yaml`, `config/v2.yaml` | all hyper-parameters, seeds, splits (full / quick / v2 overlays) |
| `experiments/PREREGISTRATION.md` | hypotheses, protocol and statistics fixed before test data were scored |
| `results/deviations.md` | chronological log of every deviation from the protocol |
| `results/` | machine-generated results: `raw_results.csv`, `metrics.json`, `statistics.json`, `audit/`, `efficiency.json`, `noise_robustness.json`, `shift_curves.json`, `counts/` (per-run confusion counts), `logs/` |
| `tests/` | unit and smoke tests (`pytest tests`) |
| `scripts/citation_audit.py` | verifies every reference against Crossref / arXiv / OpenAlex |
| `scripts/dev_baseline_cv.py` | DS1-only record-grouped cross-validation used for the post-hoc baseline-strength check (results: `results/dev_baseline_cv*.json`) |
| `scripts/bbb_composition.py` | descriptive audit of bundle-branch-block beats per record (`results/bbb_composition.json`) |
| `manuscript/` | manuscript template, builder (`build_manuscript.py`) and the code that resolves every number from the result files |
| `supplementary/` | exploratory DS1-only shortcut probe run before the protocol was written |

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt           # CPU PyTorch is sufficient; CUDA / Apple-MPS are auto-detected
python scripts/download_data.py           # PhysioNet: mitdb, svdb, incartdb, nstdb (~1 GB, public, no login)
python -m pytest tests -q
python run_all.py --mode quick            # ~3 min, 4 CPU cores: verifies the pipeline end to end (writes results_quick/)
python run_all.py --mode full             # all experiments (~hours on 4 CPU cores; resumable, one result file per run)
```
Stages can be run separately: `--stages prepare,audit,train,analysis,posthoc,efficiency,tables,figures` (the post-hoc fusion/shift experiments are `posthoc_fusion`, `posthoc_shift`, `posthoc_analysis`). `--mode v2` and `--mode lgbmctl` reuse the data cache of `--mode full` and write to `results_v2/` and `results_lgbmctl/` (the latter compares with the `lgbm:JX` results of the full run, so run `--mode full` first). Interrupted `train` stages resume from the stored per-run result files.

## Building the manuscript
```bash
python manuscript/build_manuscript.py out.docx pdf       # writes the short main paper out.docx and the separate Supplementary_Material.docx (+ PDFs); resolves every {{placeholder}} from results/*.json (+ results_v2/ ... results_v6/); aborts on an unresolved one
python manuscript/build_cover_letter.py cover_letter.docx
```
In the exported submission package the results live in `results/` (`results/v2`, `results/lgbm_controls`) and the figures in `figures/`; build there with
`ECGDET_RESULTS=$PWD/results ECGDET_FIGURES=$PWD/figures python code/manuscript/build_manuscript.py out.docx pdf`.
`manuscript/manuscript_template_main.md` is the main paper and `manuscript/manuscript_template_supp.md` the Supplementary Material (sections S0–S4; figures and tables numbered Fig. S1…, Table S1…). Author names, declarations and the repository URL are bracketed placeholders in `manuscript/manuscript_meta.py`.

## Experimental design in one paragraph
Beat classifiers (CNN, residual CNN, depthwise-separable CNN, LightGBM, logistic regression) are trained on 18 MIT-BIH DS1 records and tested on 21 DS2 records (record 202 excluded: same subject as 201), 78 SVDB and 75 INCART records. Every test set is scored twice: with windows centred on reference annotations (the usual protocol) and with windows centred on the output of five QRS detectors (end-to-end, AAMI EC57 matching, missed beats and false detections counted). Detector-aware training (empirical-offset jitter J, non-beat class X, test-time offset ensembling T) and three controls are compared with record-cluster bootstrap and Holm-corrected tests.

## Data
Public PhysioNet databases are downloaded by `scripts/download_data.py` (not redistributed here). INCART DOI and licensing are those of PhysioNet.

## Determinism and compute
Seeds are fixed in `config/default.yaml` (main 11,22,33,44,55; ablation 11,22,33). Torch runs on one thread per worker; results can differ in the last digits between CPU architectures.

## Limitations to keep in mind
See the manuscript. In short: INCART patient IDs are unavailable; models are small by design (CPU budget); hyper-parameters were not tuned; unseen-detector results depend on the NeuroKit2 implementations used.
