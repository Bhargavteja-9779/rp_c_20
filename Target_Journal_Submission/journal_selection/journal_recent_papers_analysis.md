# Calibration against recent JKSU-CIS papers

*Purpose.* The user asked that the manuscript be "at the level" of the journal's recently accepted papers, to reduce desk-rejection risk. This note records what could and could not be verified about that level, and how it changed the project.

## What was done

* Source: the public Crossref REST API, filtered with `issn:2213-1248` (JKSU-CIS) and publication dates from 2025-06-01. DOIs were then restricted to the Springer-era prefix `10.1007/s44443-`.
* Queries were topic keywords (deep learning, classification, framework, federated, medical, time series, ECG, etc.). The result is **41 distinct articles** (2025-06 to 2026-12). Raw responses: `scratchpad/dl_untrusted/jksu/` (not copied into the package because they are third-party metadata dumps).
* Abstracts were present in the Crossref record for only **9 of 41** articles. For the other 32 only titles/dates were available. No full text was read. Article-type labels (research article / review) are not in the Crossref record.

## Limits of this sample (stated honestly)

* It is **not a random sample** of the journal. It was retrieved with keyword queries that favour "deep learning/framework/classification" vocabulary, so the finding "most papers are deep-learning method proposals" is partly built into the sampling.
* It says nothing about acceptance rates, reviewer expectations, or editorial triage. Those remain unverified.
* The 41 titles are a convenience sample of a journal that publishes >1,000 articles per year (our earlier census, `jksuci_census_springer_era.json`).

## What the sample shows

Of the 41 titles:

* Reading the titles by hand, **2 of 41 are reviews/surveys** (`s44443-025-00216-x` autonomous-navigation survey; `s44443-026-00975-1` deep learning in optical image cryptosystems). The other 39 are method/system proposals or applied pipelines ("A novel…", "framework", "approach", or a named model such as GATR, D2EBTN, ADoptDeepN, FedBCFA, FuzzyCS-Proto, ECG-FedCS). This is a title-level classification by one reader (the AI agent), not a verified article-type label.
* Topic mix (title-level, not counted precisely): many deep-reinforcement-learning/networking papers, several security/malware and federated-learning papers, several medical-imaging/biomedical classification papers, plus text/multimodal and other applications.
* **One** paper concerns ECG (`10.1007/s44443-026-01144-0`, a federated-learning communication-efficiency framework on CinC 2020, reporting 91.24 % accuracy, 80.8× compression). No inter-patient ECG beat-classification paper was found in the sample.
* All nine available abstracts follow one template: problem → proposed named method → "outperforms state-of-the-art" / "improvement of x–y %" on benchmark datasets. Typical quoted gains are modest (1–6 % over baseline; 1–3 % over SOTA in a 15-dataset medical-imaging paper).
* One abstract (`s44443-026-01091-w`) openly states "dataset-dependent trade-offs between accuracy and F1-score", so honest limitation statements are not disqualifying.

## Consequences for this project

1. **A pure negative-result evaluation is a weak stylistic fit.** Version 1 of the manuscript was an evaluation study whose pre-registered headline hypotheses were mostly not supported. The sample suggests this journal's readership and referees expect a *proposed method with a measurable gain*. That does not mean we may fabricate or tune towards one: the project keeps the pre-registered v1 analysis as confirmatory and reports it in full.
2. **The way to move towards the journal's genre honestly is to add a method contribution that is itself pre-declared and tested once.** The work that follows (addendum v3) proposes label-free, record-level offset calibration and template conditioning, tuned on DS1-only cross-validation, and reports whatever happens on the untouched test sets.
3. **Baseline strength matters more than before.** The v1 CNN was weak in absolute terms (F1_SV 0.35 on DS2 vs 0.52 for LightGBM). Referees comparing with published inter-patient numbers will notice. The method comparison therefore always includes the strongest in-project baseline (LightGBM and the tuned CNN recipe), not only the original CNN.
4. **Wording.** Abstracts in the sample are in plain, claim-forward language. The manuscript abstract was kept ≤250 words, with the explicit statement of what was not supported.

## What remains unverified

* Whether JKSU-CIS referees would regard a modest, honestly-reported method gain as in scope. Unknowable from metadata.
* JCR quartile/JIF (secondary-source figures only), first-decision time, acceptance rate, and the author guidelines (behind a login wall; not circumvented).
