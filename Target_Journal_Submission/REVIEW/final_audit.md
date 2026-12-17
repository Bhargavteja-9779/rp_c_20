# Final audit (Phases 34–35, 41–42) — updated after the record-relative revision (addendum v3)

Produced by the AI research agent that carried out the project; not an independent audit. Numbers below are taken from the machine-written result files.

## 1. Decision (Phase 42)

**READY FOR SUBMISSION — conditional on the author-side items in Section 5, with MEDIUM-TO-HIGH rejection risk (Section 4).**

"Ready" here means: the study is complete, every number in the manuscript is generated from result files, claims are limited to the evidence, negative and post-hoc results are disclosed, the code reproduces the analysis, and no further experiment is *required* to make the manuscript internally honest. It does **not** mean that acceptance is likely.

What changed since the first package: after the first version the manuscript was a measurement study with mostly negative hypotheses (risk categories 1–3 were rated High). The revision added a constructive, label-free method (record-level offset calibration ROC and a record template TM), pre-declared in an addendum that was committed before any of its results existed, developed on DS1 only, and tested once on the untouched test sets. Outcome, stated plainly: the declared CNN hypothesis (H10) is supported (13/15 cells positive, 7 significant, none significantly negative); the LightGBM comparison with standard training (H7b) is supported at the threshold and not on DS2; the comparison with detector-aware training (H7) and the component ablations (H11) are **not** supported; the best arm (ROC+TM combined with detector-aware training) is a post-hoc finding. The CNN stays below LightGBM in every cell. These weaknesses cannot be repaired by wording; they are in the Abstract, Results, Discussion and Limitations. With more compute the first things to do would be a stronger neural baseline trained on more than 18 records and retraining with shuffled templates.

## 2. Consistency audit (Phase 34)

| Check | Method | Result |
|---|---|---|
| Every result number comes from a result file | All numbers in the text are `{{placeholders}}`; the build aborts on an unresolved one; `scripts/audit_hardcoded_numbers.py` lists literals outside placeholders | 0 unresolved placeholders in the rendered text (36 pages); the remaining literals (53 lines) are design constants, thresholds, database facts, record IDs and seeds (`supplementary/hardcoded_numbers_audit.txt`). Four hard-coded or over-broad statements found in the revision draft were replaced (round 11, item 11.6). |
| Abstract ↔ Results ↔ Discussion ↔ Conclusion | Read the rendered text end to end after the last edit; each directional claim traced to a table or statistic | Overclaims found and fixed (rounds 10 and 11). Abstract 231 words. |
| Table/figure numbering and cross-references | Automatic numbering from the order of first use; 14 figures, 12 tables, supplementary Tables S1–S3 | Consistent in the rendered DOCX/PDF (36 pages) |
| Hypothesis status | H1 not supported (CNN, competent detectors); H2a partially; H2b not supported; H3 not supported for any model (CNN 1 of 18 Holm-significant; DAT significantly helps LightGBM and logistic regression with Pan–Tompkins and Hamilton); H4 supported only for J; H5 not supported/weak; H6 partly. **Addendum v3:** H7 not supported; H7b supported (borderline, none on DS2); H8 met (one significant database: SVDB); H10 supported; H10b supported (secondary); H11 not supported for LightGBM (CNN: the template carries the gain) | Same wording in Abstract, Section 4.10 (Table 11, computed from the statistics file with the declared criteria) and Discussion |
| Pre-registration vs deviations | `supplementary/PREREGISTRATION.md` and `code/experiments/PREREGISTRATION_ADDENDUM_v3.md` vs `deviations.md` (14 items) vs Table S2 | All deviations listed; the addendum precedes every v3 result (commits 8670f58, c365a5e); post-hoc analyses labelled in text |
| Citations | `scripts/citation_audit.py`: 37 references, all VERIFIED against Crossref / arXiv / OpenAlex records; display-field curation documented | Closed. AAMI EC57 text not cited (not verifiable). Preprints marked. |
| Code ↔ paper | Config values and method statements compared (rounds 4 and 11); ROC/TM described in Methods 3.7 | Consistent; the own-template re-evaluation reproduces the stored counts exactly (swap test sanity check, 6 of 6 database × model cells) |
| Unit tests | `python -m pytest tests -q` | 14 passed |

## 3. Reproducibility audit (Phase 35)

| Item | Status |
|---|---|
| Fixed seeds, splits, bootstrap seed | `config/default.yaml`, `config/v3.yaml`; seeds 11, 22, 33, 44, 55 (main) and 11, 22, 33 (ablation) fixed before any result; unchanged after results were seen |
| Environment | `requirements.txt`, `environment.yml`; Python 3.13, torch 2.16 CPU; CPU only |
| Data | public PhysioNet; `scripts/download_data.py`; data not redistributed |
| Smoke test | `python run_all.py --mode quick` completed in 1.1 min after the last code change; numbers are not results |
| Stages run for the v3 part | DS1-only CV (`scripts/dev_v3_cv.py`); `python run_all.py --mode v3` (32 tasks: 16 LightGBM at ≈ 3 min and 16 CNN at ≈ 8 min each, ≈ 2.9 core-hours; analysis 342 comparisons in 13.9 min on 4 cores); `scripts/roc_offset_analysis.py`; `scripts/posthoc_template_swap.py` (≈ 5 min) |
| Earlier stages | `--mode full --stages tables,figures`; `--mode lgbmctl`; `--mode v2` (35 tasks); analysis stages (406 / 262 / 45 paired comparisons for v1 / v2 / LightGBM controls). Single-thread time ≈ 15.8 core-hours (v1) + 4.0 (v2) + 0.6 (controls) |
| **Not done** | A complete from-scratch re-execution of the v1 training grid after the last edit was **not** repeated; stored per-run confusion counts (`results/counts_v1/`, `results/v3/counts/`) regenerate every table, figure and statistic through the analysis stage. `--mode full --stages tables,figures` was not re-run after the v3 figures were added; the v3 figures are produced by the figure stage of the same code and were rendered and inspected. Timing figures depend on the container. Results can differ in the last digits across CPU architectures. |

## 4. Rejection-risk report (Phase 41; categories as defined by the agent)

| # | Category | Risk | Why / mitigation |
|---|---|---|---|
| 1 | Novelty / prior art | **Medium–high** (was High) | New: label-free record-level offset calibration + record template, detector-agnostic, evaluated behind five real detectors; no paper found that does this, but patient-adaptive and template classifiers exist (Hu 1997; de Chazal & Reilly 2006) and the search was abstract-level (no patents, no full texts; Rlign preprint seen, not read). A combination of known ideas, stated as such. |
| 2 | Significance / impact | **Medium–high** (was High) | CNN gain is large and mostly significant (H10), but LightGBM gains on the DS2 benchmark are small and not significant, M does not beat detector-aware training (H7), and the best arm is post hoc. |
| 3 | Baseline strength / comparison with the literature | **Medium–high** (was High) | The CNN is below LightGBM in all 15 cells even with the new representation; no comparison with published F1 values (protocols differ, stated); LightGBM untuned. |
| 4 | Statistical validity | Medium | Record-cluster bootstrap, Holm within families, jackknife; three-seed ablations under-powered; INCART clusters are not patients; many post-hoc looks; Holm not applied across all 342 stored comparisons. |
| 5 | Methodological soundness / code-vs-paper | Low–medium | Audited in rounds 4 and 11; documented deviations; the representation is offline/transductive (label-free); the swap test shows strong dependence on the template (an unrepresentative template would be harmful). |
| 6 | Data leakage | Low | Audit found no near-duplicates; record 202 excluded with sensitivity reported; DS1-only development for v3 (DS2, SVDB, INCART untouched until the single test run). |
| 7 | Dataset / external validity | Medium | Three public databases, one lead, 18 training records, truncated and resampled external records; part of the SVDB gain is a cross-database annotation-convention effect (stated). |
| 8 | Reproducibility | Low | Code, configs, logs, counts, addendum and deviation log provided; DOI repository still to be created by the authors. |
| 9 | Writing / presentation | Medium–high | 36 pages, ≈ 19,000 words including tables and references; long for the journal's typical method-paper format; the journal's length and format rules are unverified. |
| 10 | Journal fit / scope | Medium | Plausible (AI and signal processing; one recent ECG paper in the 41-paper sample); recent papers are method proposals, which the revision now matches better; guidelines unreadable (login wall). |
| 11 | Ethics / AI-authorship / policy | Medium | Public de-identified data; AI-agent authorship disclosed but the journal's policy is unverified; authors must take responsibility. |
| 12 | Citation integrity | Low | 37/37 verified; two items are preprints (marked). |
| 13 | Process / timeline (72-day ceiling) | Medium | Measured median acceptance for 2026 is 69 d (IQR 53–94 d), 54.8 % of papers ≤ 72 d, i.e. ≈ 45 % exceed 72 d; first-decision time, acceptance rate, JCR quartile and APC unverified. This is a property of the journal, not of the manuscript, and no guarantee. |

## 5. Open items that only the authors can close

1. Author names, affiliations, corresponding author, author contributions, funding, competing interests (bracketed placeholders in the manuscript and cover letter).
2. Check the live JKSU-CIS author guidelines (length, abstract format, reference style, AI-use policy, APC) and adapt formatting; confirm JCR quartile and JIF in JCR.
3. Create a persistent public repository (DOI) and insert its URL.
4. Decide whether the AI-agent authorship disclosure is acceptable to the journal and to the institution.
5. Optionally read the Rlign preprint (arXiv:2407.15555) and the CinC 2026 programme abstract (if a full paper appears) before submission; both were seen but not read in full and are not cited.
6. Consider shortening the manuscript (e.g. moving Sections 4.5–4.9 to the supplement) if the journal's length limit requires it.

## 6. Post-hoc / non-pre-registered analyses (all labelled in the manuscript)

v2 re-run with stronger regularisation (deviations 9–10); per-window normalisation probe, rejected (11–12); F1_V/F1_S decomposition; detector-fusion and shift experiments (ResNet, TinyDS, LightGBM); per-record error analysis; leave-one-record-out jackknife; record-202 sensitivity reporting; LightGBM controls (13). **Addendum v3 (14):** the ROC+TM+J+X arms for LightGBM (seeds 44/55 added after seeds 11–33 were scored) and the CNN, the comparisons X1–X5, the ROC offset analysis, the per-record false-positive counts and the template-swap test are post hoc; H7–H11 are confirmatory with respect to the addendum but were declared after the v1/v2 results were known.
