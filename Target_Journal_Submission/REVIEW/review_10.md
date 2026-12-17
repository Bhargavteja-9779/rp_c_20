# Review round 10 — final adversarial pass over the finished manuscript and package

**Brief.** Last chance to reject: re-read the rendered text and PDF, re-check every sentence that asserts a result, a cause or a comparison against the files, and look for anything that would embarrass the authors.

| # | Finding | Fix |
|---|---|---|
| 10.1 | "harms the standard CNN" for test-time ensembling alone: this contrast was never in a tested family. | "lowers the point estimate … (not part of the tested families)". |
| 10.2 | "statistically indistinguishable" (DIL vs DAT). | "not significantly different in any comparison, sign depends on the database". |
| 10.3 | "effect indistinguishable from zero" (CNN detector gap). | "an effect close to zero". |
| 10.4 | "which is small relative to what one seed can resolve" (CV margin) had no measurement behind it. | "from a single seed per recipe and fold, which may therefore reflect run-to-run variation". |
| 10.5 | "the error analysis ties the gap to ventricular false positives on BBB records" read as causal. | "associates … its cause was not identified"; the amplitude hypothesis is reported as tested and rejected. |
| 10.6 | "all neural arms were re-run" in v2 (the ResNet, noise and shift experiments were not). | Section 3.10 and 4.9 list exactly which arms were re-run. |
| 10.7 | Contribution list said all deviations were "fixed before test data were scored". | "hypotheses, splits, seeds and statistics … later deviations and post-hoc analyses are logged and labelled". |
| 10.8 | "none of the results depends on the exclusion" of record 202 (only F1_SV of four model variants was checked). | "the F1_SV results of these models do not depend on the exclusion". |
| 10.9 | "Elgendi … 4945 false detections predicted as normal alone" (garbled). | Rewritten: of its false detections the standard CNN labels N beats (seed mean). |
| 10.10 | Discussion/Conclusion still described DAT's CNN gain as "uncertain" without the v2 evidence. | Dedicated paragraph "Robustness to the training recipe"; Abstract and Conclusion state that the V-class gain did not reproduce. |
| 10.11 | Wilcoxon column direction confusion (see 3.5); record-202 result unreported (see 3.6). | Fixed. |
| 10.12 | Rendered-PDF check: figure clipping, orphaned table header, "F1_{SV}" printed literally in a bold heading, supplementary-table layout. | Fixed (see 1.5, 7.4). |
| 10.13 | Every `{{…}}`/`<<…>>`/`[[…]]` marker resolved: 0 unresolved in the rendered text; 35 references cited, 35 verified; 12 figures and 9 tables numbered automatically. | — |
| 10.14 | Package honesty check. The files that need author input are bracketed: author names, affiliations, funding, competing interests, author contributions, repository URL/DOI, journal-policy check for AI disclosure. JCR quartile/JIF, first-decision time, acceptance rate, APC and author guidelines of the target journal are **unverified** and listed as such in `journal_selection/`. | — |

**Result of this round.** No fabricated number, citation or claim of significance was found after the fixes above. What remains are the open items listed in `final_audit.md`.
