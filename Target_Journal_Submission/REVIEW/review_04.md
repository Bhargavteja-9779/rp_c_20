# Review round 4 — ML methodology and code-versus-paper audit

**Brief.** Compare every method statement in the manuscript with the code and configuration; look for baselines that are weaker than they should be, hidden tuning, train/test asymmetries.

| # | Severity | Finding | Action taken | Status |
|---|---|---|---|---|
| 4.1 | Major | The Methods said amplitude/noise augmentation was applied to all models; in the code it applies to **neural models only**. | Methods corrected; classical models are stated to be fitted once on one draw of the training pool, without augmentation. | Closed. |
| 4.2 | Major | "Hyper-parameters were not tuned" was true for v1 only. | Methods now separate v1 (not tuned; shared by all variants) from the post-hoc v2 (changes weight decay and dropout only, chosen on DS1-only CV). | Closed. |
| 4.3 | Major | LightGBM/logistic-regression features (centre sample, local extrema, decimated window) are position-dependent by construction, so their detector sensitivity is partly built in. | Stated in Methods 3.5 and as a Discussion caveat ("A caveat on the classical models"): the finding is about fixed-position inputs, not about classical models in general. | Closed. |
| 4.4 | Moderate | Baseline strength (see 1.1). Class weights, schedule, epochs and regularisation were probed on DS1 only. | `scripts/dev_baseline_cv.py`; Table S1. | Open / disclosed. |
| 4.5 | Check (final pass) | Manuscript values vs `config/default.yaml`, `config/v2.yaml` | Window 108/144 samples, δ = 4, snap band 5–20 Hz and ±75 ms, percentile normalisation (1, 99), 600 s truncation, ±150 ms matching tolerance, 12 epochs, batch 256, lr 2e-3, wd 1e-4 (v2: 1e-2), dropout 0.3 (v2: 0.5), bootstrap B = 2000 — all match. | Closed. |
| 4.6 | Check | Documented departures from the pre-registration: OneCycleLR instead of cosine (deviation 3); ResNet width reduced to 16 (deviation 4); calibration metric dropped (deviation 5); DAT for classical models is J+X without T (deviation 6); validation-record rule text corrected (deviation 1). | All in Table S2 and `supplementary/deviations.md`. | Closed. |
| 4.7 | Check | Epoch selection uses weighted validation loss on 4 DS1 records only; test sets never used for selection. The v2 recipe was chosen on DS1 CV only; the `inorm` probe used test-set confusion counts only to *motivate* the candidate (stated in deviation 11). | — | Closed / disclosed. |
| 4.8 | Check | Unit tests (14 pass): matching, scoring, windows, canonical snapping, training pool, statistics, amplitude-invariance of the optional per-window normalisation. | `python -m pytest tests -q` | Closed. |
| 4.9 | Minor | The unseen detectors are NeuroKit2 implementations, not the original code. | Limitation stated. | Open / disclosed. |

**Residual risk.** A stronger neural baseline (larger network, longer training, tuned on a proper validation protocol) might behave differently; the paper says so.
