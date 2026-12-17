import json, urllib.request, urllib.parse, time, xml.etree.ElementTree as ET, sys
UA={"User-Agent":"prior-art-probe/1.0"}
def get(u):
    for i in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e: time.sleep(3*(i+1)); err=e
    raise err
Q={
 "interpatient_dl":'("inter-patient"[tiab] OR interpatient[tiab] OR "patient-independent"[tiab]) AND (heartbeat[tiab] OR "heart beat"[tiab] OR "beat classification"[tiab]) AND (MIT-BIH[tiab]) AND ("deep learning"[tiab] OR "neural network"[tiab] OR convolutional[tiab]) AND 2019:2026[dp]',
 "cross_db":'(heartbeat[tiab] OR arrhythmia[tiab]) AND (INCART[tiab] OR "St. Petersburg"[tiab] OR "supraventricular arrhythmia database"[tiab]) AND (generaliz*[tiab] OR cross-database[tiab] OR external[tiab])',
 "qrs_det_bench":'"QRS detection"[tiab] AND (benchmark[tiab] OR comparison[tiab] OR evaluation[tiab]) AND (database[tiab]) AND (algorithm[tiab] OR algorithms[tiab])',
 "ecg_tta":'("test-time"[tiab] OR "test time"[tiab]) AND (ECG[tiab] OR electrocardiogram[tiab]) AND (augmentation[tiab] OR adaptation[tiab])',
 "ecg_shift_aug":'(ECG[tiab] OR electrocardiogram[tiab]) AND (augmentation[tiab]) AND (robust*[tiab] OR generaliz*[tiab]) AND (deep learning[tiab])',
 "ds1ds2_stats":'(heartbeat[tiab] OR arrhythmia[tiab]) AND (MIT-BIH[tiab]) AND (bootstrap[tiab] OR "confidence interval"[tiab] OR "statistical"[tiab]) AND (patient[tiab] OR record[tiab]) AND classification[tiab]',
}
out={}
for tag,q in Q.items():
    r=json.loads(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=8&sort=relevance&term="+urllib.parse.quote(q)))["esearchresult"]
    ids=r["idlist"]; out[tag]={"count":r["count"],"papers":[]}
    if ids:
        root=ET.fromstring(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id="+",".join(ids)))
        for a in root.findall(".//PubmedArticle"):
            doi=[x.text for x in a.findall(".//ArticleId") if x.get("IdType")=="doi"]
            out[tag]["papers"].append({"pmid":a.findtext(".//PMID"),"title":a.findtext(".//ArticleTitle"),"year":a.findtext(".//PubDate/Year") or (a.findtext(".//PubDate/MedlineDate") or "")[:4],
              "journal":a.findtext(".//Journal/Title"),"doi":doi[0] if doi else None,"authors":[(x.findtext("LastName") or "")+" "+(x.findtext("Initials") or "") for x in a.findall(".//Author")[:3]],
              "abstract":" ".join("".join(t.itertext()) for t in a.findall(".//AbstractText"))})
    time.sleep(0.6)
json.dump(out,open("pubmed_abstracts.json","w"),indent=1)
for tag,v in out.items():
    print("\n##",tag,"count",v["count"])
    for p in v["papers"]: print("  [%s] %s | %s | %s | %s"%(p["year"],(p["title"] or "")[:95],(p["journal"] or "")[:34],p["pmid"],p["doi"]))
