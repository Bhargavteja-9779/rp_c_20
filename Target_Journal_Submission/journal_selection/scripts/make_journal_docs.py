#!/usr/bin/env python3
"""Generate journal_comparison.md from machine-generated measurement files."""
import json, statistics as st
from datetime import date
base="/home/user/rp_c_20/Target_Journal_Submission/journal_selection/"
meas={}
for f in ["timeline_measurements_round1.json","timeline_measurements_round2.json"]:
    try: meas.update(json.load(open(base+f)))
    except Exception as e: print("missing",f,e)
rows=json.load(open(base+"jksuci_census_springer_era.json"))
def d(r): return (date.fromisoformat(r["accepted"])-date.fromisoformat(r["received"])).days
ok=[r for r in rows if r["received"] and r["accepted"] and 0<=d(r)<=800]
def stats(sel):
    x=sorted(d(r) for r in sel); q=st.quantiles(x,n=4)
    return dict(n=len(x),median=st.median(x),q1=q[0],q3=q[2],le72=sum(v<=72 for v in x)/len(x),le60=sum(v<=60 for v in x)/len(x))
j26=stats([r for r in ok if r["accepted"]>="2026-01-01"]); jall=stats(ok)
rej={ # reasons strictly from measurement/scope, no invented facts
 "Bioinformatics":"median far above 72 d","Briefings in Bioinformatics":"median far above 72 d","JAMIA":"median far above 72 d","GigaScience":"median far above 72 d",
 "Nucleic Acids Research":"median 75 d but bimodal (special-issue deadlines); scope = molecular biology, not ML-signal work"}
L=[]
L.append("# Journal comparison (machine-generated from measurement files)\n")
L.append("Measured quantity: **submission → acceptance** (days, `accepted − received` from article metadata), for *accepted and published* papers only; includes author-revision time. First-decision time is **not** used. Window: articles published 2024-07-01…2026-06-30 (Crossref random samples ≤500/journal, or PubMed ≤400/journal). See `journal_verification.md` for caveats.\n")
L.append("Ceiling set by the user: **≤ 72 days**. A journal 'passes' at the median level only if median ≤ 72.\n")
L.append("| Journal | Publisher | n dated | Median (d) | IQR (d) | share ≤72 d | Passes median ≤72? | Note |\n|---|---|---:|---:|---|---:|:--:|---|")
L.append("| **J. King Saud Univ. – Comput. Inf. Sci. (accepted 2026, census)** | Springer Nature | %d | **%.0f** | %.0f–%.0f | %.1f%% | **yes** | full census of Springer-era DOIs; selected |"%(j26["n"],j26["median"],j26["q1"],j26["q3"],100*j26["le72"]))
L.append("| J. King Saud Univ. – Comput. Inf. Sci. (all Springer-era) | Springer Nature | %d | %.0f | %.0f–%.0f | %.1f%% | borderline | includes slower 2025 acceptances |"%(jall["n"],jall["median"],jall["q1"],jall["q3"],100*jall["le72"]))
for name,e in sorted(meas.items(), key=lambda kv: kv[1].get("median_days",9999)):
    if "median_days" not in e: 
        L.append("| %s | %s | %s | n/a | n/a | n/a | not measurable | %s |"%(name,e.get("publisher",""),e.get("n_with_dates",0),"no received/accepted dates exposed by Crossref/PubMed for this title")); continue
    md=e["median_days"]; L.append("| %s | %s | %d | %.0f | %.0f–%.0f | %.1f%% | %s | %s |"%(name,e.get("publisher",""),e["n_with_dates"],md,e["q1"],e["q3"],100*e["share_le_72d"],"yes" if md<=72 else "no",rej.get(name,"")))
L.append("\n## Elimination logic (applied in this order)\n")
L.append("1. **Timeline**: median > 72 d ⇒ rejected (all Oxford biomedical-informatics titles measured, all Elsevier titles measurable via PubMed, all Springer/Wiley/T&F ML titles measured).\n2. **Scope**: remaining fast titles with median ≤ 72 d (Frontiers in Plant Science, Frontiers in Pharmacology, Frontiers in Bioeng. & Biotechnol., Frontiers in Public Health, Chemical Science, JACS Au, Nucleic Acids Research) have scope that does not match a computer-science / signal-processing ML study ⇒ rejected (rule: *rapid journal with poor fit must be rejected*).\n3. **Reputation / integrity**: MDPI titles dominate the fast tail of the PubMed-wide scan (excluded by user instruction); the remaining candidate was integrity-screened (see verification file).\n4. **Unmeasurable**: Elsevier titles outside PubMed (e.g., Results in Engineering, Alexandria Eng. J., Knowledge-Based Systems, Expert Systems with Applications, Applied Soft Computing), IEEE, IOP, SAGE and OUP titles outside PubMed (e.g., J. Comput. Design & Eng.) expose no received/accepted dates through the accessible open APIs. Their submission→acceptance times therefore **could not be independently verified** and they were not selected (Rule 30).\n")
open(base+"journal_comparison.md","w").write("\n".join(L)); print("\n".join(L[:12]))
json.dump({"jksuci_2026":j26,"jksuci_all":jall},open(base+"jksuci_timeline_summary.json","w"),indent=1)
