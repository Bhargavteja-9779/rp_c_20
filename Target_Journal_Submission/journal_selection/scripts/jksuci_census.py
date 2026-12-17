#!/usr/bin/env python3
"""Full census of JKSU-CIS articles deposited under the Springer prefix (10.1007/s44443-*): received/accepted dates from Crossref."""
import json, urllib.request, time, statistics as st, collections, sys
from datetime import datetime
from dateutil import parser as dp
UA={"User-Agent":"journal-timeline-audit/1.0"}
def get(u):
    for i in range(6):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read())
        except Exception as e: time.sleep(4*(i+1)); err=e
    raise err
cursor="*"; rows=[]; first_issued=[]
while True:
    d=get("https://api.crossref.org/works?filter=issn:1319-1578,prefix:10.1007,type:journal-article&select=DOI,assertion,issued,title&rows=200&cursor="+cursor)["message"]
    for it in d["items"]:
        rec=acc=None
        for a in it.get("assertion") or []:
            n=(a.get("name") or "").lower()
            try:
                if n=="received": rec=dp.parse(a["value"],dayfirst=True,default=datetime(1900,1,1)).date()
                if n=="accepted": acc=dp.parse(a["value"],dayfirst=True,default=datetime(1900,1,1)).date()
            except Exception: pass
        iss=it.get("issued",{}).get("date-parts",[[None]])[0]
        rows.append({"doi":it["DOI"],"received":str(rec) if rec else None,"accepted":str(acc) if acc else None,"issued":iss})
    if not d["items"] or not d.get("next-cursor"): break
    cursor=d["next-cursor"]; time.sleep(1.0)
json.dump(rows,open("jksuci_census_springer_era.json","w"))
days=[(datetime.fromisoformat(r["accepted"])-datetime.fromisoformat(r["received"])).days for r in rows if r["received"] and r["accepted"]]
days=[x for x in days if 0<=x<=800]
print("DOIs:",len(rows),"with both dates:",len(days)); q=st.quantiles(days,n=4)
print("median",st.median(days),"IQR",q[0],q[2],"share<=72d",round(sum(x<=72 for x in days)/len(days),3),"share<=60d",round(sum(x<=60 for x in days)/len(days),3))
byacc=collections.defaultdict(list)
for r in rows:
    if r["received"] and r["accepted"]:
        dd=(datetime.fromisoformat(r["accepted"])-datetime.fromisoformat(r["received"])).days
        if 0<=dd<=800: byacc[r["accepted"][:7]].append(dd)
print("--- by acceptance month (n, median, share<=72d)")
for k in sorted(byacc): v=byacc[k]; print(k,len(v),st.median(v),round(sum(x<=72 for x in v)/len(v),2))
first=min((r["received"] for r in rows if r["received"]),default=None); print("earliest received:",first)
print("earliest issued:",min((tuple(r["issued"]) for r in rows if r["issued"] and r["issued"][0]),default=None))
