# Review round 2 — novelty and prior art

**Brief.** Try to find the paper's idea already published; attack each contribution claim.

Searches repeated after the experiments (Crossref, OpenAlex, PubMed, arXiv; titles and abstracts only; no patent search): detector-in-the-loop heartbeat classification, R-peak jitter / mislocalisation robustness, QRS-detector effect on classification, augmentation with detector offsets.

| # | Severity | Finding | Action taken | Status |
|---|---|---|---|---|
| 2.1 | Major | **Dias et al. 2021** (Comput Methods Programs Biomed 202:105948) already adds jitter to annotated R-wave positions to test the robustness of an inter-patient feature-based classifier. | Cited in Related Work; claim narrowed to what the search shows; `literature/novelty_map.md` and `literature_matrix.md` updated. | Closed (claim narrowed). |
| 2.2 | Major | **DeepArrhythmia** (arXiv:2605.16441, preprint, 2026) perturbs R-peak positions (masking, 6–30-sample mislocalisation, spurious peaks) for its own multimodal method. | Cited as an unreviewed preprint; distinguished (synthetic, one method, test time only). | Closed (claim narrowed). |
| 2.3 | Moderate | Jitter augmentation, a reject class and test-time augmentation are each standard; DAT is a recombination. The ablation and controls then showed that uniform jitter with the same spread does about as well as the *measured* offsets (CNN, v1; sign depends on the database in v2). | Introduction frames DAT as a recipe built from measured offsets that is evaluated against controls; the Discussion states that necessity of measured offsets is **not** shown, for the CNN (pre-registered controls) or for LightGBM (post-hoc controls added in round 8). | Closed by weakening the claim. |
| 2.4 | Minor | An arXiv preprint on R-peak alignment ("Rlign", arXiv:2407.15555) appeared in the search; only its listing was seen. | Not cited and not used to support or refute anything; recorded in `novelty_map.md`. | Open: a full-text read would be needed before any statement about it. |
| 2.5 | Minor | Claim that the effect of detectors is "not quantified for modern multi-class deep classifiers" could be read as universal. | Wording bounded: "in the literature we screened"; Section 3.10 states the scope of the search (abstract-level, no patents). | Closed. |

**Residual risk.** Abstract-level screening can miss relevant work; a domain reviewer may know of unlisted studies of detector effects on beat classification. The paper's novelty rests on the combination (real detectors, AAMI one-to-one accounting, several classifier families and databases, alignment-information diagnostic, DAT with controls), which is modest.
