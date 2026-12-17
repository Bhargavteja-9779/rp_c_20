# Journal verification log

## What was done
1. **Timeline measurement (primary evidence).** `scripts/measure_timelines.py` draws random samples (Crossref `sample=100` ×5) or PubMed records and computes `accepted − received`. Crossref exposes received/accepted dates for Springer Nature, Taylor & Francis and (some) Wiley titles; PubMed exposes them for many OUP, Elsevier (PubMed-indexed), ACS, RSC, Frontiers and IEEE titles. Output: `timeline_measurements_round1.json`, `timeline_measurements_round2.json`, logs `timeline_round*.log`.
2. **PubMed-wide discovery scan.** `scripts/pubmed_global_scan.py` pulled up to 1,200 ML/AI papers per month (2024-07…2026-05; not random – search-ranked) and computed per-journal medians for 398 journals with ≥ 8 dated papers (`pubmed_global_scan.json`). The fast tail (median < 45 d) is overwhelmingly MDPI (excluded by instruction).
3. **Full census of JKSU-CIS** (`scripts/jksuci_census.py`, `jksuci_census_springer_era.json`): 3,691 Springer-prefix DOIs, 1,499 with both dates; trend by acceptance month (2025: slower; 2026: ~65–78 d monthly medians).
4. **Integrity screening.** Crossref update notices for ISSN 1319-1578: 2 retraction notices, 0 expressions of concern among ≈ 3,400 works. Search for paper-mill/delisting reports on this title returned nothing about the journal (absence of evidence, not proof). Publisher confirmed from Crossref DOI prefixes, not from search summaries (which were out of date).
5. **Scope check** with Crossref title search of recent JKSU-CIS articles.

## Not verifiable here (stated explicitly, per Rules 28–30)
* Clarivate JCR quartile / JIF / category (portal inaccessible; secondary sources only).
* Publisher-reported "submission to first decision" and "submission to acceptance" medians (Springer page behind a login redirect – not circumvented).
* Acceptance rate (not found; **no acceptance rate is claimed**).
* Official author guidelines, article/page limits, reference style, data/code policies (page inaccessible).
* Elsevier journals outside PubMed, IEEE, IOP, SAGE and non-PubMed OUP journals: dates not exposed by open APIs.

## Method caveats
* Only accepted-and-published papers are visible; rejected papers are invisible (same population publishers report).
* Time includes author revision time (the quantity of interest: *final acceptance*).
* Crossref `sample` is random; PubMed discovery scan is not random (ranked by relevance within month) – used only for discovery.
* "Received" can be the date of the *latest* (re)submission for some journals, which would understate time; not checked per journal.
* First-decision times, which several journals advertise, are a different quantity and were not used.
