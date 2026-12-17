# Review round 7 — writing, structure and journal guidelines

**Brief.** Does the manuscript read as a finished article that follows the target journal's requirements?

| # | Severity | Finding | Action taken | Status |
|---|---|---|---|---|
| 7.1 | Major | The target journal's author guidelines (Springer Nature, JKSU-CIS) are behind a login wall and could not be read; formatting follows generic Springer Nature conventions. | Recorded as unverified in `journal_selection/journal_verification.md`; the manuscript is a clean single-column DOCX with line numbers, unstructured abstract (247 words), keywords, declarations and numbered references. **Authors must check word limit, abstract format, reference style and APC against the live guidelines before submission.** | **Open / disclosed.** |
| 7.2 | Moderate | Hand-typed numbers can drift from the results. | Every result number is a placeholder resolved from the result files; unresolved placeholders abort the build. `scripts/audit_hardcoded_numbers.py` lists the remaining literals (37 lines: design constants, thresholds, record IDs); none is a result. Cross-references to figures/tables are generated automatically, so adding Figure 1 renumbered all others consistently. | Closed. |
| 7.3 | Moderate | Declarations: author names, affiliations, funding, competing interests, repository DOI and author contributions are placeholders; the AI-authorship statement must be checked against the journal's AI policy (unverified). | Placeholders are explicit and bracketed in the manuscript and cover letter. | **Open — author action.** |
| 7.4 | Minor | Caption/label problems (bold-with-subscript headings printed `F1_{SV}` literally; "Annotatio n" header wrap; "(None)" in a reference). | Renderer fixed (subscripts inside bold, column widths); reference curated. | Closed. |
| 7.5 | Minor | Length ≈ 12,000 words including tables and references; 28 pages in the PDF with line numbers. | Journal limit unverified; Related Work and 4.8/4.9 can be shortened on request. | Open (depends on 7.1). |
| 7.6 | Check | Citation audit: 35 references, all verified against Crossref, arXiv or OpenAlex records (author, title, year, venue, DOI where one exists); AAMI EC57 itself is described but not cited as a reference because its text could not be verified. | `results/citations/references_verified.json`. | Closed / disclosed. |

**Residual risk.** Formatting rework may be needed once the guidelines can be read.
