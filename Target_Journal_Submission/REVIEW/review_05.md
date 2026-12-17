# Review round 5 — dataset quality and external validity

**Brief.** Are the datasets suitable, is the evaluation representative, what do the results not tell us?

| # | Severity | Finding | Action taken | Status |
|---|---|---|---|---|
| 5.1 | Major | Ventricular false positives of the neural models are concentrated in a few bundle-branch-block records (111, 214, 212; 232/231 for other models). | `results/bbb_composition.json`: share of L/R beats among N beats per record and per split (111: 100 %, 214: 100 %, 212: 66 %, 232: ≈100 %, 231: 80 %; DS1 and DS2 both ≈ 17 %). DS1 training contains four such records (109, 118, 124, 207). Reported in Section 4.8 as an association; the cause was not identified (the amplitude hypothesis was tested and rejected, Section 4.9). | Open / disclosed. |
| 5.2 | Moderate | SVDB and INCART are truncated to the first 600 s per record and resampled from 128/257 Hz to 360 Hz; INCART uses lead II only. | Stated in Methods and Limitations; truncation is a compute decision, not a result-driven one. No sensitivity analysis to truncation or resampling was run. | Open / disclosed. |
| 5.3 | Moderate | Only 18 training records, one database; three test databases differ in annotation practice. | Stated; external results are reported per database and are mixed (SVDB especially). | Open / disclosed. |
| 5.4 | Moderate | MITDB paced records are excluded and class Q is ignored in scoring. | Stated in Methods 3.1. | Closed. |
| 5.5 | Moderate | Noise robustness uses NSTDB noise added to DS2 only (not to the external databases); records 118e/119e are not used because they derive from training records. | Stated in Methods 3.1; limitation. | Closed. |
| 5.6 | Check | Per-class prevalence. | Table 1 gives class counts per set; S and F are rare, F1_S is low for every model. | Closed. |
| 5.7 | Check | Clinical claims. | None made; Limitations state that the results characterise algorithms on public benchmarks. | Closed. |

**Residual risk.** Generalisation beyond these three databases and one lead is untested.
