# Review round 6 — computation, efficiency and practicality

**Brief.** Are cost claims measured, fairly timed and reproducible? Can a reader afford to repeat this?

| # | Severity | Finding | Action taken | Status |
|---|---|---|---|---|
| 6.1 | Major | The first efficiency measurement ran while other jobs were using the CPU, so latencies and throughputs were contaminated. | Efficiency stage re-run on an idle machine (`results/efficiency.json`): CNN 34,692 parameters, 2.77 MFLOPs/window, 0.12 ms single-beat latency and 14,218 beats/s; CNN+X 0.13 ms and 13,569 beats/s; ResNet ≈ 2,981 beats/s; TinyDS ≈ 95,887 beats/s; one CPU thread, batches of 1,024. Detector real-time factors are in the same file. Table 8 and Section 4.7 are generated from it. | Closed. |
| 6.2 | Moderate | The cost of test-time ensembling T was described qualitatively. | Section 4.7 states three forward passes = 3.0× FLOPs; because the ablation shows no benefit from T, J+X is named a defensible default (a recommendation, not a measured advantage). | Closed. |
| 6.3 | Moderate | Reproduction cost was not stated. | Recorded in `results/task_times.json` and `results/v2/`: single-thread task wall time sums to ≈ 15.8 core-hours for the 57 v1 tasks and ≈ 4.0 core-hours for the 35 v2 tasks (4 workers on 4 CPU cores; CPU only). `--mode quick` is a minutes-long smoke test. | Closed. |
| 6.4 | Minor | Efficiency numbers are for small networks on a shared 4-core container; they say nothing about embedded targets. | Stated as CPU-only measurements; no embedded-device claim. | Closed. |
| 6.5 | Minor | The ResNet was not re-run in v2 and has one seed in the post-hoc shift experiment (budget: ≈ 40 min per run). | Stated in Section 4.9 / Limitations. | Open / disclosed. |

**Residual risk.** Timing numbers depend on the container; they are reported with the hardware description in `results/experiment_logs/run.log`.
