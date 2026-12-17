# Final audit (Phases 34–35, 41–42)

Produced by the AI research agent that carried out the project; not an independent audit. Numbers below are taken from the machine-written result files.

## 1. Decision (Phase 42)

**READY FOR SUBMISSION — conditional on the author-side items in Section 5, with HIGH rejection risk (Section 4).**

"Ready" here means: the study is complete, every number in the manuscript is generated from result files, claims are limited to the evidence, negative and post-hoc results are disclosed, the code reproduces the analysis, and no further experiment is *required* to make the manuscript internally honest. It does **not** mean that acceptance is likely. The main weaknesses (weak absolute neural-baseline performance, mostly unsupported headline hypotheses, modest novelty) cannot be repaired by wording and were not repaired by the extra experiments that were feasible on 4 CPU cores; they are stated in the paper. With more compute the first thing to do would be a stronger neural baseline trained on more than 18 records.

## 2. Consistency audit (Phase 34)

| Check | Method | Result |
|---|---|---|
| Every result number comes from a result file | All numbers in the text are `{{placeholders}}`; the build aborts on an unresolved one; `scripts/audit_hardcoded_numbers.py` lists literals outside placeholders | 0 unresolved placeholders in the rendered text; 37 lines of remaining literals, all design constants, thresholds, database facts or record IDs (`supplementary/hardcoded_numbers_audit.txt`) |
| Abstract ↔ Results ↔ Discussion ↔ Conclusion | Read the rendered text end to end after the last edit; each directional claim traced to a table or statistic | Overclaims found and fixed (round 10). Abstract 247 words. |
| Table/figure numbering and cross-references | Automatic numbering from the order of first use; 12 figures, 9 tables, supplementary Tables S1–S2 | Consistent in the rendered DOCX/PDF (28 pages) |
| Hypothesis status | H1 not supported (CNN, competent detectors); H2a partially (only INCART lower CI > 0.60); H2b not supported (SVDB/INCART differences have the opposite sign); H3 (DAT better for every detector on every database) not supported for any model; for the CNN 1 of 18 comparisons is Holm-significant, whereas DAT significantly helps LightGBM and logistic regression with Pan–Tompkins and Hamilton; H4 supported only for J; H5 not supported (electrode-motion), weak (muscle); H6 partly | Same wording in Abstract, Section 4 and Discussion |
| Pre-registration vs deviations | `supplementary/PREREGISTRATION.md` vs `deviations.md` (13 items) vs Table S2 | All deviations listed; post-hoc analyses labelled in text |
| Citations | `scripts/citation_audit.py`: 35 references, all VERIFIED against Crossref / arXiv / OpenAlex records; display-field curation documented | Closed. AAMI EC57 text not cited (not verifiable). |
| Code ↔ paper | Config values and method statements compared (round 4) | Consistent after the fixes in 4.1–4.3 |
| Unit tests | `python -m pytest tests -q` | 14 passed |

## 3. Reproducibility audit (Phase 35)

| Item | Status |
|---|---|
| Fixed seeds, splits, bootstrap seed | `config/default.yaml`; unchanged after results were seen |
| Environment | `requirements.txt`, `environment.yml`; Python 3.13, torch 2.16 CPU; CPU only |
| Data | public PhysioNet; `scripts/download_data.py`; data not redistributed |
| Smoke test | `python run_all.py --mode quick` completed in ≈ 1 min after the last code change; numbers are not results |
| Stages re-run after the last code changes | `--mode full --stages tables,figures`; `--mode lgbmctl --stages train,analysis` (9 tasks, 10.2 min, 4 workers); `--mode v2` (35 tasks, 63.5 min); analysis stages (406 / 262 / 45 paired comparisons for v1 / v2 / LightGBM controls) |
| Compute needed | single-thread task time ≈ 15.8 core-hours (v1, 57 tasks) + 4.0 (v2, 35 tasks) + ≈ 0.6 (LightGBM controls); ≈ 5 h wall time on 4 cores |
| **Not done** | A complete from-scratch re-execution of the v1 training grid after the last edit was **not** repeated; the stored per-run confusion counts (`results/counts_v1/`) regenerate every table, figure and statistic through the analysis stage. Timing figures depend on the container. Results can differ in the last digits across CPU architectures. |

## 4. Rejection-risk report (Phase 41; categories as defined by the agent)

| # | Category | Risk | Why / mitigation |
|---|---|---|---|
| 1 | Novelty / prior art | **High** | Detector perturbation studies exist (Dias 2021, DeepArrhythmia preprint, Ravier 2007); DAT is a recombination of standard components; post-hoc controls show measured offsets are not shown to be necessary. Claim narrowed; search abstract-level only, no patent search. |
| 2 | Significance / impact | **High** | Main hypotheses mostly unsupported; contribution is a measurement protocol plus negative results. |
| 3 | Baseline strength / comparison with the literature | **High** | CNN F1_SV 0.35 vs LightGBM 0.52 (DS2); no comparison with published inter-patient CNNs; v2 did not close the gap. Disclosed. |
| 4 | Statistical validity | Medium | Record-cluster bootstrap, Holm, jackknife; but three-seed ablations are under-powered, INCART clusters are not patients, many post-hoc looks. |
| 5 | Methodological soundness / code-vs-paper | Low–medium | Audited in round 4; documented deviations; LightGBM features position-dependent by construction (stated). |
| 6 | Data leakage | Low | Audit found no near-duplicates; record 202 excluded and sensitivity reported. |
| 7 | Dataset / external validity | Medium | Three public databases, one lead, 18 training records, truncated and resampled external records. |
| 8 | Reproducibility | Low | Code, configs, logs, counts and a deviation log provided; DOI repository still to be created by the authors. |
| 9 | Writing / presentation | Medium | ≈ 12,000 words incl. tables and references; target journal's format and limits unverified. |
| 10 | Journal fit / scope | Medium | Plausible (AI and signal processing; recent ECG papers in the journal) but guidelines unreadable. |
| 11 | Ethics / AI-authorship / policy | Medium | Public de-identified data; AI-agent authorship disclosed but the journal's policy is unverified; authors must take responsibility. |
| 12 | Citation integrity | Low | 35/35 verified; two items are preprints (marked). |
| 13 | Process / timeline (72-day ceiling) | Medium | Measured median acceptance for 2026 is 69 d (IQR 53–94 d), 54.8 % of papers ≤ 72 d, i.e. ≈ 45 % exceed 72 d; first-decision time and acceptance rate unverified. This is a property of the journal, not of the manuscript, and no guarantee. |

## 5. Open items that only the authors can close

1. Author names, affiliations, corresponding author, author contributions, funding, competing interests (bracketed placeholders in the manuscript and cover letter).
2. Check the live JKSU-CIS author guidelines (length, abstract format, reference style, AI-use policy, APC) and adapt formatting; confirm JCR quartile and JIF in JCR.
3. Create a persistent public repository (DOI) and insert its URL.
4. Decide whether the AI-agent authorship disclosure is acceptable to the journal and to the institution.
5. Optionally read the Rlign preprint (arXiv:2407.15555) before submission, since it was seen but not read.

## 6. Post-hoc / non-pre-registered analyses (all labelled in the manuscript)

v2 re-run with stronger regularisation (deviations 9–10); per-window normalisation probe, rejected (11–12); F1_V/F1_S decomposition; detector-fusion and shift experiments (ResNet, TinyDS, LightGBM); per-record error analysis; leave-one-record-out jackknife; record-202 sensitivity reporting; LightGBM controls (13).
