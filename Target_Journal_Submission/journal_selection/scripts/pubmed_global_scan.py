#!/usr/bin/env python3
"""Data-driven journal discovery: scan PubMed for ML/AI papers, group by journal, compute
median submission->acceptance (from <PubMedPubDate PubStatus=received|accepted>).
Output: JSON {issn: {title, n, median, q1, q3, share_le_72}} for journals with n_dates >= 8.
"""
import json, sys, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, statistics as st, collections
from datetime import date
UA = {"User-Agent": "journal-timeline-audit/1.0"}
def get(url, tries=5):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
        except Exception as e:
            time.sleep(3 * (i + 1)); err = e
    raise err
TERM = '("machine learning"[tiab] OR "deep learning"[tiab] OR "neural network"[tiab] OR "artificial intelligence"[tiab] OR "random forest"[tiab] OR "convolutional"[tiab]) AND journal article[pt] AND hasabstract'
months = []
y, m = 2024, 7
while (y, m) <= (2026, 5):
    months.append((y, m)); m += 1
    if m == 13: y, m = y + 1, 1
by = collections.defaultdict(lambda: {"title": None, "days": [], "n": 0, "pubtypes": 0})
for (y, m) in months:
    t = TERM + ' AND ("%04d/%02d/01"[dp] : "%04d/%02d/28"[dp])' % (y, m, y, m)
    es = json.loads(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=1200&term=" + urllib.parse.quote(t)))
    ids = es["esearchresult"]["idlist"]
    print(y, m, "count", es["esearchresult"]["count"], "fetch", len(ids), flush=True)
    for k in range(0, len(ids), 200):
        root = ET.fromstring(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id=" + ",".join(ids[k:k+200])))
        for art in root.findall(".//PubmedArticle"):
            j = art.find(".//Journal"); 
            if j is None: continue
            issn = j.findtext("ISSN") or art.findtext(".//ISSNLinking") or "NA"
            rec = acc = None
            for pd in art.findall(".//PubMedPubDate"):
                s = pd.get("PubStatus")
                try: d = date(int(pd.findtext("Year")), int(pd.findtext("Month")), int(pd.findtext("Day")))
                except Exception: continue
                if s == "received": rec = d
                elif s == "accepted": acc = d
            e = by[issn]; e["title"] = j.findtext("Title"); e["n"] += 1
            if rec and acc and 0 <= (acc - rec).days <= 800: e["days"].append((acc - rec).days)
        time.sleep(0.7)
out = {}
for issn, e in by.items():
    d = sorted(e["days"])
    if len(d) < 8: continue
    q = st.quantiles(d, n=4) if len(d) >= 4 else [None, None, None]
    out[issn] = {"title": e["title"], "n_sampled": e["n"], "n_dates": len(d), "median": st.median(d), "q1": q[0], "q3": q[2], "share_le_72": round(sum(x <= 72 for x in d) / len(d), 3)}
json.dump(out, open(sys.argv[1], "w"), indent=1)
print("journals with >=8 dated papers:", len(out))
