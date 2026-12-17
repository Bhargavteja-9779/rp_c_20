#!/usr/bin/env python3
"""Probe prior-art density with OpenAlex (title/abstract search). Usage: openalex_probe.py queries.txt out.json"""
import json, sys, time, urllib.parse, urllib.request
UA = {"User-Agent": "prior-art-probe/1.0"}
def get(u):
    for i in range(5):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read())
        except Exception as e: time.sleep(2 * (i + 1)); err = e
    raise err
out = {}
for line in open(sys.argv[1]):
    line = line.strip()
    if not line or line.startswith("#"): continue
    tag, q = line.split("|", 1)
    u = "https://api.openalex.org/works?search=%s&filter=from_publication_date:2020-01-01&per-page=6&select=id,doi,title,publication_year,cited_by_count,primary_location,type" % urllib.parse.quote(q)
    r = get(u)
    out[tag] = {"query": q, "count": r["meta"]["count"], "top": [
        {"title": w["title"], "year": w["publication_year"], "cites": w["cited_by_count"], "doi": w.get("doi"),
         "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name")} for w in r["results"]]}
    print("##", tag, "| hits:", r["meta"]["count"], "|", q)
    for w in out[tag]["top"]: print("    %s (%s) [%s] cites=%s" % (w["title"][:100], w["year"], (w["venue"] or "")[:40], w["cites"]))
    time.sleep(0.4)
json.dump(out, open(sys.argv[2], "w"), indent=1)
