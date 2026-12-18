# Protocol addendum v4 — online (causal) operation, other architectures, label-free predictor of detector-induced loss (declared before any v4 result)

**Status.** Like addendum v3 this is *not* part of the original pre-registration. It was written after the v1, v2 and v3 results were known, in response to the three weaknesses that review round 11 recorded: (i) the record-relative representation of v3 is offline (it uses the whole record), (ii) it was tested on one neural architecture only, and (iii) the study measures the detector-induced loss but does not offer a label-free way to anticipate it. Nothing in v1–v3 is changed. No v4 result existed when this file was committed, and the commit precedes every file under `results_v4/`. The only checks planned before the test run are code-correctness checks that do not expose an outcome of H12–H14: (a) that the online code, switched to "whole record" parameters, reproduces the stored v3 confusion counts exactly, and (b) the quick smoke test.

## 1. H12 — does the gain of ROC+TM survive causal (online) estimation?

* **Procedure (fixed now).** The saved v3 ROC+TM models are used unchanged (no retraining, no tuning). For every test record and every centre set (annotation, or one of the five detectors) the record-level offset *o* and the record template are re-estimated **from past beats only**:
  * the record is cut into blocks of **30 s**;
  * the parameters used for the beats of the block that starts at time *s* are computed from the centres in the window **[max(0, s − 300 s), max(s, 60 s))**, i.e. a trailing window of 300 s, and a start-up period in which the first **60 s** are used for the first two blocks (this is a start-up delay of 60 s that is reported, not hidden);
  * *o* is the rounded median of snap(c) − c over those centres (as in v3) and the template is the element-wise median of the windows around c + *o* (≤ 1500, evenly sub-sampled, as in v3);
  * if the window holds fewer than **20** centres its end is extended forward until it holds 20 (stated look-ahead; expected to be rare);
  * RR features use the un-calibrated centres; beats are classified with their block's parameters; scoring is the v1 one-to-one ±150 ms matching using the calibrated centres.
* **Models and seeds.** CNN and LightGBM ROC+TM, main seeds 11–55. Primary output: plain (no test-time ensembling).
* **Comparisons** (15 cells = 3 databases × 5 detectors; same paired record-cluster bootstrap as v3, Holm per comparison family and database):
  * **H12a** online CNN ROC+TM vs the v2 standard CNN. Supported if ≥ 10/15 cells are positive **and** ≥ 5/15 are significant (the criterion of H10).
  * **H12b** online LightGBM ROC+TM vs the v1 standard LightGBM, same criterion (the criterion of H7b).
  * **H12c** (descriptive) online vs offline ROC+TM on the same models: paired difference per cell, and the **retained share of the gain** = (mean over the 15 cells of online − standard) / (mean over the 15 cells of offline − standard), ratio of means.
* Limits declared in advance: this simulates online operation on recorded signals (no streaming implementation, no timing of a deployed system); the models were trained with whole-record templates; a start-up delay of 60 s and a template staleness of up to 30 s are part of the procedure.

## 2. H13 — does ROC+TM help other neural architectures?

* **Arms.** ResNet-1D and TinyDS with the two-channel template input ([beat, beat − template]) and ROC, i.e. the `ROCTM` variant of v3 applied to the other two architectures; **recipe of v1** (default configuration, not the stronger v2 recipe) so that the pre-registered v1 models of the same architecture are the comparators; five main seeds (11–55); test-time ensembling stored but the primary output is the plain one, as for the v1 standard models.
* **Comparators:** v1 standard (`base`) of the same architecture, same seeds; secondary: v1 DAT (`JX+T`).
* **Hypothesis per architecture:** ROC+TM has higher F1_SV than the v1 standard model; supported if ≥ 10/15 cells are positive and ≥ 5/15 significant after Holm. Reported for both architectures whatever the outcome.
* No hyper-parameter of these arms is tuned; they inherit every setting of v1 and of the v3 CNN arm.

## 3. H14 — a label-free indicator of detector-induced loss (descriptive-confirmatory)

* **Indicator.** For a record *r* and a detector *d*: z(r, d) = | o_det(r, d) − ō_train |, where o_det is the ROC offset of the detector's own centres on the record (no labels) and ō_train is the median ROC offset of the **annotation** centres over the 18 DS1 training records (the annotation convention the classifier was trained on).
* **Outcome.** L(r, d, model) = (misclassification rate among matched reference beats in detector mode) − (the same in annotation mode), averaged over seeds; matched beats are those of columns 0–4 of the confusion matrix; records with fewer than 50 matched beats in either mode are excluded.
* **Statistic.** Spearman ρ between z and L, pooled over the three seen detectors, per database, with a 95 % record-cluster bootstrap interval (2,000 resamples, seed 20261217).
* **Prediction.** For the standard LightGBM (v1 `base`) ρ > 0 with the interval excluding 0 in ≥ 2 of the 3 databases. Reported descriptively for the v2 standard CNN, for LightGBM ROC+TM and for CNN ROC+TM (ROC should remove the dependence on z; this is a descriptive statement, not a criterion), and for all five detectors.

## 4. What is not changed, and how results are reported

* Test sets, detectors, matching, metrics, bootstrap and Holm families are those of v1/v3. No seed, arm, constant or threshold above is changed after results are seen. Everything is reported whether or not it supports a hypothesis. Any analysis that is not listed here is labelled post hoc.
* Compute budget (CPU only, 4 cores): ResNet-1D is the expensive arm (≈ 40 min per task under load in v1).
