# Novelty map (Phase 4)

Existing A — Ravier 2007: detector errors reduce *binary* beat classification (single classical detector, MIT-BIH).
Existing B — Llamedo 2011/2012: AAMI-compliant, cross-database (MITDB/SVDB/INCART) classical-feature classifier.
Existing C — Liu 2018: ten QRS detectors benchmarked on six databases (no classifier).
Existing D — Xu 2019: alignment as an element of a deep end-to-end beat classifier (MIT-BIH).
Existing E — Med Eng Phys 2026: DB shift + noise + embedded; inputs annotation-centred; QRS detection unmeasured; record-cluster intervals; flags 201/202 subject sharing.
Existing F — Domain-adaptation papers (Chen 2020; Zhang 2021): patient-level invariance learning.

**Proposed work — genuinely different elements (as far as the searches show):**
1. *End-to-end, detector-in-the-loop, AAMI-style scoring of modern multi-class deep classifiers* on three databases with five detectors (one held out) — combines A's question with B's databases and D/E's model class.
2. *Alignment-information diagnostic*: offset-only discriminability and annotation→detector transfer gap (no prior alignment-information analysis found).
3. *Empirical-offset Detector-Aware Training (DAT)*: jitter sampled from detector-vs-annotation offsets measured on **training** records, plus an explicit non-beat class and test-time offset ensembling; compared against uniform jitter and snap-to-fiducial controls.
4. Record-cluster statistics and open code.

**Novelty risks (kept visible):** jitter augmentation, reject class and TTA are standard; claim is limited to the measured gap, diagnostic and the specific empirical-offset construction. Search scope: OpenAlex, PubMed, arXiv (titles/abstracts, 2020–2026 plus targeted older searches) — **not** patents (no patent-database access in this environment; patent search not performed) and not full-text.

## Update after adversarial review round 2 (prior-art re-search, performed after the experiments)

Two additional works were found that perturb R-peak positions or segmentation and therefore narrow the novelty claim; both are now cited in Related Work and the contribution statement was softened:

- **Existing G — Dias et al. 2021 (Comput Methods Programs Biomed 202:105948, DOI 10.1016/j.cmpb.2021.105948).** Adds jitter to the *annotated* R-wave positions at test time to probe the robustness of a feature-based inter-patient classifier. Synthetic perturbation, single method; no real detectors, no missed-beat / false-detection accounting, no training against the perturbation (verified against the Crossref record; claim limited to what the title/abstract state).
- **Existing H — Li et al. 2026 (DeepArrhythmia, arXiv:2605.16441; preprint, not peer reviewed).** Controlled masking, mislocalisation (6–30 samples) and spurious peaks for its own multimodal, tool-based method. Synthetic perturbations of one method.
- **Seen but not cited, not verified:** an arXiv preprint on R-peak alignment ("Rlign", arXiv:2407.15555) turned up in the search; its content was not read beyond the listing, so it is neither cited nor used to support or reject a claim.

Consequence: the claim "first to study detector effects" is **not** made. What remains (bounded by abstract-level searches in Crossref, OpenAlex, PubMed and arXiv; no patent search, no full-text reading): (i) real detectors with AAMI one-to-one matching and class-wise accounting of missed beats and false detections, (ii) several classifier families and three databases, (iii) the alignment-information diagnostic, (iv) DAT built from measured detector offsets with controls and ablation. Post-experiment finding that further limits (iv): uniform jitter with the same spread performs about as well as the measured offsets, so the empirical-offset construction is not shown to be necessary.
