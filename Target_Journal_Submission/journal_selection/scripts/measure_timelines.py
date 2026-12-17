#!/usr/bin/env python3
"""Empirically measure submission->acceptance times of published articles.

Method (reproducible, no third-party blog numbers):
  * Crossref REST API: Elsevier / Springer / Wiley deposit 'received' and 'accepted'
    dates as `assertion` records.  We draw random samples of research articles published
    in a window and compute accepted - received (days).
  * PubMed E-utilities: for journals indexed in PubMed, <History> holds PubMedPubDate
    entries with PubStatus="received" / "accepted".
Reported: n, median, IQR, share of papers <= 72 days (the user-imposed ceiling).
NOTE: this is the accepted-paper population (rejections are invisible), the same
population publishers' 'submission to acceptance' statistics describe.  It counts the
full time incl. author revision time.  'First decision' times are NOT used here.
"""
import json, sys, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, statistics as st
from datetime import datetime, date
from dateutil import parser as dparser

UA = "journal-timeline-audit/1.0 (academic research script)"
def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:
            time.sleep(4 * (i + 1)); err = e
    raise err

def parse_d(v):
    v = v.strip()
    for pre in ("Received", "Accepted", "Revised"):
        if v.startswith(pre): v = v[len(pre):].strip()
    try:
        return dparser.parse(v, dayfirst=True, default=datetime(1900, 1, 1)).date()
    except Exception:
        return None

def crossref_window(issn, start, end, n_samples=5):
    seen, rows = set(), []
    for _ in range(n_samples):
        url = ("https://api.crossref.org/works?filter=issn:%s,from-pub-date:%s,until-pub-date:%s,type:journal-article"
               "&select=DOI,assertion&sample=100" % (issn, start, end))
        try:
            items = json.loads(get(url))["message"]["items"]
        except Exception as e:
            print("  crossref error", issn, e, file=sys.stderr); continue
        for it in items:
            if it["DOI"] in seen: continue
            seen.add(it["DOI"])
            rec, acc = None, None
            for a in it.get("assertion", []) or []:
                nm = (a.get("name") or "").lower()
                if nm == "received": rec = parse_d(a.get("value", ""))
                elif nm == "accepted": acc = parse_d(a.get("value", ""))
            rows.append((it["DOI"], rec, acc))
        time.sleep(1.5)
    return rows

def pubmed_window(issn_list, start_year, end_year, retmax=400):
    q = "(" + " OR ".join('"%s"[ISSN]' % i for i in issn_list) + ") AND (%d:%d[dp]) AND journal article[pt]" % (start_year, end_year)
    es = json.loads(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=%d&sort=pub_date&term=%s" % (retmax, urllib.parse.quote(q))))
    ids = es["esearchresult"]["idlist"]; total = es["esearchresult"]["count"]
    rows = []
    for k in range(0, len(ids), 100):
        xml = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id=" + ",".join(ids[k:k+100]))
        root = ET.fromstring(xml)
        for art in root.findall(".//PubmedArticle"):
            pmid = art.findtext(".//PMID"); rec = acc = None
            for pd in art.findall(".//PubMedPubDate"):
                s = pd.get("PubStatus")
                try: d = date(int(pd.findtext("Year")), int(pd.findtext("Month")), int(pd.findtext("Day")))
                except Exception: continue
                if s == "received": rec = d
                elif s == "accepted": acc = d
            rows.append((pmid, rec, acc))
        time.sleep(0.4)
    return rows, total

def summarize(rows):
    days = [(a - r).days for _, r, a in rows if r and a and 0 <= (a - r).days <= 800]
    if len(days) < 15: return {"n_with_dates": len(days), "n_total": len(rows)}
    days.sort(); q = st.quantiles(days, n=4)
    return {"n_total": len(rows), "n_with_dates": len(days), "median_days": st.median(days),
            "q1": round(q[0], 1), "q3": round(q[2], 1), "mean": round(st.mean(days), 1),
            "share_le_72d": round(sum(d <= 72 for d in days) / len(days), 3),
            "share_le_60d": round(sum(d <= 60 for d in days) / len(days), 3)}

if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1])); out = {}
    start, end = cfg.get("start", "2025-01-01"), cfg.get("end", "2026-11-30")
    for j in cfg["journals"]:
        name = j["name"]; print("==", name, flush=True)
        res = {"publisher": j.get("publisher"), "issn": j["issn"]}
        if j.get("method", "crossref") == "crossref":
            rows = crossref_window(j["issn"][0], start, end)
            res["method"] = "crossref"; res.update(summarize(rows))
            if res.get("n_with_dates", 0) < 15 and j.get("pubmed"):
                rows, tot = pubmed_window(j["issn"], int(start[:4]), int(end[:4]))
                res["method"] = "pubmed (crossref lacked dates)"; res.update(summarize(rows))
        else:
            rows, tot = pubmed_window(j["issn"], int(start[:4]), int(end[:4]))
            res["method"] = "pubmed"; res["pubmed_total"] = tot; res.update(summarize(rows))
        print("  ", {k: v for k, v in res.items() if k in ("n_with_dates", "median_days", "q1", "q3", "share_le_72d")}, flush=True)
        out[name] = res
    json.dump(out, open(sys.argv[2], "w"), indent=1)
