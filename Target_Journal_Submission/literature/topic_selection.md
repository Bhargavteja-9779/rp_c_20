# Topic discovery & selection (Phases 1–2)

Evidence base: OpenAlex hit counts and top results (`probes_round1.json`, `probes_round2.json`), PubMed/arXiv targeted searches (`pubmed_abstracts.json`), all run on 2026-12-17. OpenAlex search is lexical; *absence of a hit is weak evidence*, *presence of a near-duplicate is strong evidence*.

## Candidate directions evaluated (internal list, 18 items)

| # | Direction | Prior-art density (probe) | Closest competing work found | Verdict |
|---|---|---|---|---|
| C01 | Conformal prediction for ECG arrhythmia | 473 hits | Conformal PPG-arrhythmia (Physiol Meas 2026) | too crowded |
| C02 | Subject-shift conformal for wearable HAR | 1,626 | Person-based conformal calibration of HR intervals (arXiv 2026) | crowded |
| C03 | Cross-database ECG beat generalisation (plain) | 171 | *Patient and database shift in lightweight ECG classification* (Med Eng Phys 2026) | overlaps; reframed (see D-series) |
| C04 | Cross-dataset NIDS generalisation | 1,780 | ≥ 6 papers in 2026 (PLoS ONE, IEEE Access, IoT journal …) | abandon |
| C05 | Leakage audit of IDS datasets | 129 | *Leakage-controlled evaluation protocol … TON_IoT* (2026) | abandon |
| C06 | Leakage-free early dropout prediction (OULAD) | 123 | Calibrated early-warning + fairness + selective prediction (PLoS ONE 2026); cross-presentation study (Appl Sci 2026) | abandon |
| C07 | Time-series anomaly detection evaluation flaws | 6,574 | Wu & Keogh; Kim et al. AAAI 2022; NeurIPS 2024 benchmark | saturated |
| C08 | EEG-MI cross-subject alignment | 680 | many (EEG-DG, Euclidean alignment variants) | saturated |
| C09 | Time-aware cross-project defect prediction | 10,847 | many | saturated |
| C10 | Phishing-URL domain-holdout evaluation | 998 | domain-holdout evaluations 2026 | abandon |
| C11 | TabPFN vs GBDT under clinical site shift | 130 | 3+ 2026 benchmarks incl. BMC MIDM | abandon |
| C12 | Cross-dataset HAR, sensor placement | 2,896 | Sci Data 2024 benchmark | crowded |
| C13 | RUL conformal intervals | 8,923 | ≥ 5 papers | saturated |
| C14 | Credit-scoring drift + calibration | 5,914 | many | saturated |
| C15 | Patient-cluster bootstrap for ECG | 890 | Med Eng Phys 2026 uses record/patient-cluster intervals | covered |
| C16 | Group-aware conformal | 4,356 | hierarchical conformal (2026) | crowded |
| D01–D10 | **Detector-in-the-loop** beat classification, annotation-centred input assumption, alignment/jitter robustness | 16–184 hits, none on point | Ravier 2007 (binary, classical); Llamedo 2011/2012 (AAMI, cross-DB); Liu 2018 (detectors only); Med Eng Phys 2026 *states QRS detection not measured* | **selected** (gap real, partially precedented) |

## Selected topic
**Detector-in-the-loop evaluation and detector-aware training for inter-patient heartbeat classification across MIT-BIH, MIT-BIH SVDB and St Petersburg INCART, including a diagnostic for annotation-alignment information.**

Why this survived: (i) the pipeline assumption "the classifier is fed windows centred on *reference annotations*" is ubiquitous (explicit in the Med Eng Phys 2026 abstract: "preprocessed, annotation-centered inputs … QRS detection … not measured"); (ii) the effect is measurable with open PhysioNet data; (iii) exploratory DS1-only check showed class-dependent annotation offsets (sd 2.6 ms for N vs 19.1 ms for V; offset-only AUC 0.82 for V vs N) – a *mechanism* for inflated reported performance, but also partly morphology, hence the need for a transfer-gap test rather than an assumption; (iv) CPU-feasible; (v) three databases, five detectors, five seeds, record-cluster statistics possible.

## Skeptical-editor stress test (Phase 2) – honest answers
| Question | Answer |
|---|---|
| Reject pre-review as too incremental? | **Real risk.** Components (jitter augmentation, reject class, TTA) are individually known; detector error effects were shown for a binary task in 2007. Defence: first systematic deep-learning-era, multi-detector, multi-database, record-cluster-statistics study with a new alignment-information diagnostic; claims restricted accordingly. Residual risk recorded in the final risk report. |
| Well-established solution? | Partly: AAMI EC57 mandates detector-in-the-loop scoring; ignored by most DL papers. No established training remedy found. |
| Merely combining techniques? | The training scheme is a combination; the *contribution* is the measured gap, the diagnostic and the empirical-offset model. Ablations will state which parts matter (including possible null results). |
| Enough evidence possible? | Yes: ≈ 400 k beats across 3 DBs, 5 seeds, 5 detectors. |
| Strong baselines? | Yes: LightGBM, CNN, ResNet-1D, tiny DS-CNN, logistic regression; plus generic uniform-jitter augmentation as a strong control. |
| Simpler method achieves the same? | Tested directly: snapping detections to a canonical fiducial (classical re-alignment) is a baseline. |
| Gap real or constructed? | Real (documented assumption) – but its *magnitude* is unknown until measured; hypotheses allow null outcomes. |
| Engineering only? | Mitigated by hypothesis tests, ablation, shortcut diagnostic, statistics. |
| Dataset too small? | MITDB small (44 usable records) → we treat records as clusters, report wide CIs, use two external databases. |
| Leakage risk? | High-profile: record 201/202 share a subject (documented in literature); handled (see Phase 8 audit). |
| Weak statistics? | Record-cluster bootstrap, paired Wilcoxon over records, Holm correction, pre-set seeds. |
| Useful beyond one dataset? | Evaluated on 3 databases and 5 detectors; limitation: all Holter/ambulatory, no wearables. |
| Journal expectations? | JKSU-CIS publishes applied AI/signal-processing; rigorous evaluation fits; novelty bar uncertain. |
