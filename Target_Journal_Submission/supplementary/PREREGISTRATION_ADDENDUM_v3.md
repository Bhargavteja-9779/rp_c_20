# Protocol addendum v3 — record-relative representation (declared before any v3 result)

**Status.** This addendum is *not* part of the original pre-registration (`PREREGISTRATION.md`, whose confirmatory v1 analysis stays unchanged and is reported in full). It was written after the v1 and v2 results were known, in response to the finding that (a) the v1 detector-aware recipe did not help the neural classifier and (b) neural absolute performance was low. It is written **before any result of any v3 arm exists, on any data** (no DS1 cross-validation, no test set). The commit that adds this file precedes every v3 result file in the git history (`git log`).

## 1. The proposed method (two label-free, detector-agnostic components)

* **ROC — record-level offset calibration.** For each record and each centre set (a detector's output; for annotation-centred inputs, the annotation positions treated as a detector) compute `o = round(median_i(snap(c_i) - c_i))`, where `snap` moves a centre to `argmax |band-pass 5-20 Hz|` within ±75 ms (the same canonical-fiducial rule as the CA control). All centres of that record are shifted by `o`. No labels, no detector identity, no per-beat snapping (so class-dependent residual offsets are preserved; CA removes them and did not help in v1/v2).
* **TM — record template.** For each record and centre set, the template is the element-wise median of all (≤1500, evenly sub-sampled) 252-sample windows of that record. Template-relative inputs: LightGBM gets 69 extra features (Pearson correlation of the central 120 samples with the template; best shift-tolerant correlation and its lag over ±12 samples; log residual-energy ratio; peak-to-peak ratio; max |residual|; residual sampled every 4th sample). The CNN gets a second input channel (beat − template); the template is scaled together with the beat by the amplitude augmentation. The template uses the record's own centres only (offline, as the record-median RR features already do); a causal variant is **not** part of the confirmatory set.
* Both are combined with the existing detector-aware training (J: class-conditional empirical offset jitter, here drawn from the *residual* offsets after ROC when ROC is on; X: non-beat class).

## 2. Development (DS1 only; DS2, SVDB, INCART are not touched)

* LightGBM (hyper-parameters identical to v1, no tuning), 4-fold record-grouped CV on DS1 exactly as `scripts/dev_baseline_cv.py` (fold = position mod 4, inner validation = training positions 3 and 11), seed 11.
* Candidate arms (fixed now; no arm will be added after seeing results): `base`, `JX` (v1 DAT), `ROC`, `TM`, `ROCTM`, `TMX`, `JXTM`, `RJX`, `RJXTM`.
* CV score = mean over the modes {annotation, xqrs, pantompkins1985, hamilton2002} of the pooled F1_SV. The **unseen** detectors (Elgendi, Rodrigues) are *not* used for any selection.
* **Selection rule.** Among the new arms (all but `base`, `JX`), the one with the highest CV score is the candidate *M*; arms within 0.01 of the best are tie-broken towards fewer components (order: ROC/TM/TMX < ROCTM/JXTM/RJX < RJXTM). *M* is **adopted** only if its CV score exceeds `max(base, JX)` by at least **0.03** (the same margin used for the v2 recipe). If not adopted, no v3 test-set run of a "method" is made and the negative result is reported.
* CNN: the CNN version of *M* (same components) is run through the identical 4-fold CV against the adopted v2 CNN recipe (wd 1e-2, dropout 0.5) for information; it is run on the test sets regardless of its CV outcome (hypothesis H10 is confirmatory).

## 3. Confirmatory test protocol (run once)

* Test sets, detectors, matching, metrics, bootstrap (B = 2000, seed 20261217, record clusters), Holm per (comparison family, database), Wilcoxon on per-record error — all as in v1.
* Arms: *M* with LightGBM and CNN, 5 seeds (11–55). Leave-one-component-out ablations of *M* with LightGBM (3 seeds, 11–33). Comparators are the existing results: LightGBM `base` and `JX` (v1, 5 seeds); CNN `base` and `JX+T` under the v2 recipe (5 seeds). Common seeds are paired.
* Hypotheses (each reported as number of positive cells and number significant after Holm, over the 15 cells = 3 databases × 5 detectors, plus the DS2/SVDB/INCART annotation-centred cell):
  * **H7** LightGBM-*M* has higher F1_SV than LightGBM-DAT (`JX`). *Supported* if ≥ 10/15 cells have a positive estimate **and** ≥ 5/15 are significant after Holm.
  * **H7b** the same against LightGBM `base` (standard training).
  * **H8** *M* also improves annotation-centred F1_SV over `base` (positive in ≥ 2/3 databases, ≥ 1 significant).
  * **H9** *M* narrows the annotation→detector gap relative to `base` (descriptive: report both gaps with CIs).
  * **H10** CNN-*M* has higher F1_SV than the v2 CNN `base` (same criterion as H7), and, secondarily, than the v2 CNN DAT.
  * **H11** (ablation) removing a component of *M* lowers F1_SV (per component: positive in ≥ 10/15 cells).
* Everything is reported whether or not it supports the hypotheses. No seed, arm or threshold is changed after results are seen.

## 4. Limits declared in advance

* The template is offline and record-level (needs the whole record or a long window); a causal / online version is future work unless explicitly added as a labelled post-hoc analysis.
* A record dominated by a non-normal morphology (e.g. bundle-branch-block records, MIT-BIH 207-like ventricular runs) will have a template of that morphology; behaviour on such records is reported in the error analysis.
* Literature numbers are not used for claims unless verified from the source text.
