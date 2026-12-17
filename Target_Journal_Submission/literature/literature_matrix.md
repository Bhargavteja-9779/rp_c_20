# Literature matrix (Phase 3)

**Honesty note.** Full texts are mostly paywalled. Fields were filled **only from abstracts/metadata that I read** (PubMed/Crossref); "n/s" = not stated in the abstract. DOIs were verified against Crossref (or PubMed for those Crossref rate-limited). Code availability was **not checked**.

| Paper (verified DOI) | Year | Venue | Problem | Data | Method | Reported evaluation (as stated) | Detector errors evaluated? | Cross-database? | Alignment analysed? | Gap relative to this work |
|---|---|---|---|---|---|---|---|---|---|---|
| de Chazal, O'Dwyer, Reilly — 10.1109/TBME.2004.827359 | 2004 | IEEE TBME 51(7):1196 | AAMI heartbeat classes | MIT-BIH | morphology + RR features, linear discriminants | inter-patient DS1/DS2 split origin | n/s | no | n/s | defines the DS1/DS2 protocol used here |
| Llamedo & Martínez — 10.1109/TBME.2010.2068048 | 2011 | IEEE TBME 58(3):616 | generalisable heartbeat classifier | MITDB, SVDB, INCART | RR + wavelet features, floating feature selection driven by database generalisation | AAMI Se/+P; MIT-BIH test Se N 95/S 77/V 81 %; INCART "comparable" | n/s | **yes** (3 DBs) | no | classical features, no DL, detector effect not isolated |
| Llamedo, Khawaja, Martínez — 10.1109/TITB.2012.2193408 | 2012 | IEEE TITB | multilead classifier | INCART + private/public | PCA of wavelet leads | Se/+P for N,S,V | n/s | yes | no | multilead; no detector analysis |
| Ravier, Leclerc, Dumez-Viou, Lamarque — 10.1109/TBME.2007.902594 ("Redefining performance evaluation tools for real-time QRS complex classification systems") | 2007 | IEEE TBME 54(9):1706 | effect of QRS detection errors on beat classification | MIT-BIH replayed through real-time system | Hamilton–Tompkins detector + NN, binary normal/abnormal | accuracy 96.72 % → 94.90 % with 1.78 % detector error | **yes** (binary) | no | no | binary, one detector, one DB, pre-DL |
| Xu, Mak, Cheung — 10.1109/JBHI.2018.2871510 | 2019 | IEEE JBHI | end-to-end beat classification with "signal alignment" | MIT-BIH | DNN on aligned beats | Se for S/V ≥ 10 % above SOTA at equal specificity (patient-independent) | n/s | no | alignment is a method component; no leakage/transfer analysis in abstract | alignment treated as preprocessing |
| Liu, Liu, Jiang et al. — 10.1155/2018/9050812 | 2018 | J Healthc Eng | ten QRS detectors compared | six public DBs | classical detectors | F1 > 99 % clean, < 80 % poor-quality | detectors only | yes | no | no classification stage |
| Chen, Wang, Ding — 10.1109/EMBC44109.2020.9175928 | 2020 | EMBC | inter-patient shift | MIT-BIH (abstract) | unsupervised domain adaptation, cluster-aligning loss | improved inter-patient performance | n/s | no | no | patient-level DA, not detector |
| Zhang, Liu, Liang — 10.1155/2021/9946596 | 2021 | J Healthc Eng | inter-patient shift | MIT-BIH | adversarial CNN (subject-invariant features) | n/s in excerpt | n/s | no | no | patient-level DA |
| Zhu, Ma, Zheng — 10.1088/1361-6579/ac58de | 2022 | Physiol Meas | inter-patient 4-class (N/S/V/F) | MIT-BIH | U-net + RR-interval auxiliary waveforms, two-stage | n/s in excerpt | segmentation-style (no explicit detector) | no | no | different formulation; detector-free |
| Han, Park, Min — 10.1088/1361-6579/acb30f | 2023 | Physiol Meas | generalisation of 12-lead classifier | PhysioNet/CinC 2021 | suite incl. mixup, SE, weighted CE; leave-one-dataset-out | n/s | no | yes (dataset-level) | no | multi-label 12-lead task |
| Park, Cho, Bang et al. (Med Eng Phys 147:105013) — 10.1088/1873-4030/aeb4bc (authors and title verified via Crossref 2026-12) | 2026 | Med Eng Phys | patient & database shift, lightweight models, MCU | MIT-BIH DS2 (corrected), INCART, NSTDB | three CNNs, FP16/INT8, 5 seeds | DS2 macro-F1 0.474–0.498; S recall 0.15–0.18; record-cluster AUROC CIs; **record 201/202 share a subject** | **explicitly not measured** ("annotation-centered inputs") | yes (INCART) | no | closest work; leaves detector stage and alignment untouched |
| Luz et al. — 10.1016/j.cmpb.2015.12.008 | 2016 | CMPB 127:144 | survey of beat classification | – | – | – | – | – | – | background |
| Kachuee, Fazeli, Sarrafzadeh — 10.1109/ICHI.2018.00092 | 2018 | IEEE ICHI | deep transferable beat representation | MIT-BIH, PTB | residual CNN | n/s (not read) | n/s | no | no | architecture reference (baseline B4 design inspiration) |
| Hannun et al. — 10.1038/s41591-018-0268-3 | 2019 | Nat Med 25:65 | rhythm classification | single-lead ambulatory | 34-layer residual CNN | cardiologist-level | n/a | no | no | context |
| Geirhos et al. — 10.1038/s42256-020-00257-z | 2020 | Nat Mach Intell 2:665 | shortcut learning | – | conceptual | – | – | – | – | framing of the alignment-information hypothesis |
| Makowski et al. — 10.3758/s13428-020-01516-y | 2021 | Behav Res Methods 53:1689 | NeuroKit2 toolbox | – | software | – | – | – | – | provides Pan–Tompkins/Hamilton/Elgendi detector implementations |
| Moody & Mark — 10.1109/51.932724; Goldberger et al. — 10.1161/01.CIR.101.23.e215 | 2001; 2000 | IEEE EMB Mag; Circulation | databases | MIT-BIH; PhysioNet | – | – | – | – | – | data sources |

## Gap decomposition (Phase 3 deliverable)
* **What exists?** (i) AAMI inter-patient protocols and hundreds of DS1/DS2 classifiers; (ii) classical cross-database studies (Llamedo); (iii) binary-task proof that detector errors hurt (Ravier 2007); (iv) detector-only benchmarks (Liu 2018); (v) recent DB-shift/embedded benchmark with annotation-centred inputs (2026).
* **What does it fail to address?** Detector-in-the-loop scoring of *modern multi-class deep* classifiers across databases; any analysis of whether annotation *alignment* carries class information; a training remedy built from measured detector offsets; statistics at the record-cluster level for these comparisons.
* **Why does it matter?** Reported DS2 numbers are the de-facto yardstick; if they depend on annotation-aligned inputs, deployment performance is overstated.
* **What will this research add?** Quantified gap (RQ1), diagnostic (RQ2), remedy and ablations (RQ3–4), robustness/generalisation/efficiency (RQ5–7).
* **How verified?** Pre-registered hypotheses, paired record-level tests, 5 fixed seeds, 5 detectors incl. one unseen.


**Added after review round 2 (prior-art re-search):**
* Dias et al. 2021 (Comput Methods Programs Biomed 202:105948): jitter of annotated R positions at test time for an inter-patient feature-based classifier; closest synthetic-perturbation prior art. Cited; novelty claim narrowed.
* Li et al. 2026 (DeepArrhythmia, arXiv:2605.16441, preprint): masking / mislocalisation (6-30 samples) / spurious peaks for a multimodal method. Cited as a preprint; novelty claim narrowed.
