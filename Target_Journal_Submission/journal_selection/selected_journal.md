# SELECTED TARGET JOURNAL (Phase 0 record)

| Field | Value | Verification status |
|---|---|---|
| **TARGET JOURNAL** | Journal of King Saud University – Computer and Information Sciences (JKSU-CIS) | verified (Crossref journal record + article DOIs) |
| **PUBLISHER** | Springer Nature (Crossref: *Springer-Verlag*; articles under DOI prefix `10.1007/s44443-`). Hosted/administered by King Saud University. Earlier volumes were Elsevier (`10.1016/j.jksuci.*`); several web sources still list Elsevier – outdated. | verified via Crossref (2026 DOIs) |
| **ISSN** | 1319-1578 (print), 2213-1248 (electronic) | verified (Crossref) |
| **JCR STATUS** | Reported as JCR-indexed (Science Citation Index Expanded / ESCI not distinguished) | **not verified in JCR itself** – Clarivate JCR portal is not accessible from this environment; taken from VU Amsterdam Journal Publishing Guide (which cites JCR 2024) and wos-journal.info |
| **JCR QUARTILE** | Q1, *Computer Science, Information Systems* (rank 31 / 258 per VU guide citing JCR 2024) | secondary source; **author must confirm in JCR before submission** |
| **JOURNAL IMPACT FACTOR** | 6.1 (JCR 2024 per VU guide); 6.4 per wos-journal.info/research.com (disagreement noted). OpenAlex 2-year mean citedness = 11.6 (different metric, not a JIF) | secondary; unverified in JCR |
| **JCR SUBJECT CATEGORY** | Computer Science, Information Systems | secondary |
| **VERIFIED REVIEW/DECISION TIMELINE** | *First-decision time could not be verified* (Springer journal-metrics page redirects to a login wall for automated access; not circumvented). | **unverified** |
| **VERIFIED ACCEPTANCE TIMELINE** | **Measured by us** from Crossref `received`/`accepted` metadata (full census of Springer-era DOIs, n = 1,499 dated articles): articles *accepted in 2026* (n = 1,042): **median 69 d, IQR 53–94 d, 54.8 % ≤ 72 d, 37.1 % ≤ 60 d**; all Springer-era acceptances: median 74 d (IQR 56–100); articles accepted in 2025: median 87 d (the process became faster in 2026). Population = accepted papers only; includes revision time. **A median ≤ 72 d is not a guarantee for any individual manuscript** (45 % of 2026 acceptances took > 72 d). | measured, reproducible (`scripts/jksuci_census.py`) |
| **APC** | ≈ USD 2,090 (OpenAlex `apc_usd`); older aggregators list USD 1,350 (Elsevier-era). Waiver policy mentioned by DOAJ. | **conflicting – verify on publisher page** |
| **SCOPE FIT** | Journal's own description (via search): refereed international journal covering foundations of computing and applications, incl. AI and signal processing. Recent issues contain wearable-ECG learning (10.1007/s44443-026-01144-0), wearable-sensor sequence recognition (10.1007/s44443-026-01053-2), conformal uncertainty (10.1007/s44443-025-00175-3). | partially verified |
| **RESEARCH FIT** | Machine learning for physiological-signal analysis with an evaluation-methodology contribution – within "AI and signal processing applications". | judged |
| **KEY AUTHOR GUIDELINES** | **Could not be retrieved** (login redirect). The manuscript follows generic Springer Nature conventions (structured Declarations section, data/code-availability statements, numbered references, ≤ ~250-word abstract, 4–6 keywords, Word submission). *All of these are assumptions to be checked against the live guidelines before submission.* | **unverified** |
| **KEY REJECTION RISKS** | (1) very high volume (≈ 1,500 records since 2025-01) → editors screen hard for novelty/clarity; (2) novelty of an evaluation-protocol paper may be judged incremental; (3) the 72-day figure is a median, not a promise; (4) JIF/quartile need confirmation; (5) biomedical application with public data only → ethics statement simple but must be explicit. | – |

## Requirement-by-requirement outcome
* Q1 JCR: *probable, secondary evidence only.*
* JIF ≥ ~6 : *6.1–6.4 per secondary sources.*
* ≤ 72-day acceptance (user's hard ceiling): **met at the median for 2026 acceptances (69 d)** by direct measurement; **not met for 45 % of individual papers**; no journal in the reputable, non-MDPI, CS-scope set that I could measure did better (see `journal_comparison.md`).
* Higher-IF Oxford/Elsevier/Springer alternatives (Bioinformatics, Briefings in Bioinformatics, JAMIA, GigaScience, CBM, J. Biomed. Inform., Neural Networks, Knowledge-Based Systems…) were measured or found unmeasurable and **fail the 72-day ceiling or cannot be verified**.
