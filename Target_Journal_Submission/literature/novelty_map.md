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

## Round-3 prior-art update (v3 addendum: record-level offset calibration and record template)

Searches (web search, standard mode, 2026-12; abstracts/snippets only unless stated):
* "R-peak detector misalignment offset ... inter-patient end-to-end" → DeepArrhythmia (arXiv 2605.16441; detector failure modes: masking, mislocalisation, spurious detections; already in round 2), Rlign (arXiv 2407.15555; template alignment; **seen, not read in full, not cited**), a CinC 2026 *preliminary-programme abstract* (Espinoza et al., "Explicit physiological knowledge enhances inter-patient robustness in single-lead beatwise ECG classification?", oracle vs rule-based vs CNN detector on MITDB/SVDB/INCART/QT; reports 75.36 % for the oracle under inter-patient conditions vs 78.60 % for the rule-based configuration). **Abstract only, no DOI, no full text, preliminary; not cited as evidence.** It confirms that detector-in-the-loop inter-patient comparison is of current interest; it does not use detector-aware training, record-level calibration or template-relative inputs as far as the abstract shows.
* "QRS fiducial offset per recording calibration" → no paper found that estimates a detector's systematic fiducial offset per record without labels and re-centres the windows (a patent, US 5817027, describes aligning beats to a template and correcting per-beat times by a median across leads; different setting and not a classification study).
* "beat minus record median template, label-free patient adaptation" → patient-specific/adaptive classification is a large literature (local classifiers trained on patient-labelled beats, i-vector patient adaptation, patient-dependent normalisation, template-matching classifiers). Label-free per-record template-relative inputs are therefore **not claimed as new in principle**. What is new here, to the best of this search (which is a search, not proof of absence): their combination with label-free record-level offset calibration, evaluated in a detector-in-the-loop, cross-database, record-cluster-bootstrap protocol with matched controls.

Consequence for the claims: the manuscript describes ROC+TM as "a simple combination of known ideas, evaluated under a protocol that exposes whether it works", never as a new family of methods.

## Round-4 prior-art note (v4 addendum: online operation, other architectures, label-free loss indicator)

A further abstract-level search was made through the Crossref API (three queries on online/adaptive heartbeat classification, running-template normalisation in real-time beat classification and test-time adaptation of ECG classifiers to unseen patients). The result lists were dominated by unrelated or low-relevance items (real-time beat-by-beat systems, lightweight pipelines, student theses); one query was rate-limited and returned nothing and was not repeated. **No work was found that estimates detector offset and record template from past beats only and evaluates the result behind real QRS detectors**, but the search was shallow and noisy and is not proof of absence. Consequence: the online result is presented as a *check that the offline gain does not depend on looking ahead*, not as a new family of online-adaptation methods; no new reference was added, and the existing statement that patient-adaptive and template-based classifiers are a long-standing literature (Hu 1997; de Chazal & Reilly 2006) is unchanged. A label-free indicator of detector-induced loss is likewise offered as a screening aid whose correlations are moderate (H14), not as a validated quality index.

## Round-5 prior-art note (v5 addendum: self-check referral and fresh-database test)

Searches (Crossref API with a generic user agent, plus two standard web searches; titles, abstracts and snippets only, 2026-12; no patent-database search, no full-text reading):

* **Abstention / reject option in ECG beat classification exists.** Zidelmal et al. embed a reject option in an SVM heartbeat classifier (Int J Pattern Recognit Artif Intell 2012, DOI 10.1142/S0218001412500012) and set reject thresholds from error and rejection costs (Comput Methods Programs Biomed 2013, DOI 10.1016/j.cmpb.2013.05.011). Both reject on the classifier's own decision score, per beat, on MIT-BIH. Both verified in Crossref (title, first author, year, DOI). Cited in Related Work.
* **General selective prediction**: Chow 1970 (DOI 10.1109/TIT.1970.1054406) and Geifman and El-Yaniv 2017 (arXiv 1705.08500); **signal-quality indices**: Clifford et al. 2012 (DOI 10.1088/0967-3334/33/9/1419). All three verified.
* **Detector disagreement as a trigger.** Two searches found no peer-reviewed study that uses the disagreement of two QRS detectors, or the scatter of one detector's fiducial offsets, to decide which minutes of a recording a heartbeat classifier should not be trusted on. Patent-style multi-channel and noise-ratio gating rules turned up (not read beyond the listing, not cited, not evidence about the claim). The absence is bounded by the searches above; it is not proof.
* A 2022 comparison of five wearables (PMC9534432) uses a noise-to-signal index and RR-interval agreement across *devices*; it neither classifies beats nor refers segments. Seen in a search listing only; not cited.

Consequence for the claims: abstention is **not** claimed as new. The self-check is described as a detector-based trigger for a known mechanism, evaluated against the classifier's own confidence and a plain signal-noise score in a post-hoc comparison (Section 4.12 of the manuscript), and only on four databases with the limits stated there.

## Round-6 prior-art note (v6 addendum: wearable chest-patch test)

Searches (Crossref API with a generic user agent, one standard web search; titles, abstracts and snippets only, 2026-12; no patent-database search):

* **Cheng et al. 2026** (Physiological Measurement 47(11):115006, DOI 10.1088/1361-6579/aebae3; verified in Crossref; abstract read, full text not read) separates *un-analyzable input* from *misclassification* in single-lead wearable ECG on three databases (Holter, handheld, patch) with an unsupervised morphological analyzability criterion, and reports that the ordering of a gate versus classifier confidence depends on the accounting and the corpus. It works at window level on rhythm/diagnostic labels, not on beat classification behind a QRS detector, and it does not propose a record-relative input. It is cited as related work for the self-check result (gate versus confidence ordering is corpus-dependent) and as support for the point that a chest-patch corpus differs in kind from Holter data; it is **not** claimed as prior art for the record-relative input.
* **Icentia11k** (Tan et al., PhysioNet dataset, 2022, DOI 10.13026/kk0v-r952; verified in DataCite): the dataset used for the wearable test. A companion arXiv paper on the dataset was not retrievable from this environment and is not cited.
* No new search result changes the novelty statement of the earlier rounds: the record-relative input is still described as a simple combination of known ideas, and abstention as established.
