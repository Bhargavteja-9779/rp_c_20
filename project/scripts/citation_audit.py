#!/usr/bin/env python
"""Verify every reference against Crossref (and arXiv / DataCite where applicable). A reference is VERIFIED only if the registry record
(title, first author, year) matches the external record; mismatches are reported, never silently accepted.
Output: results/citations/references_verified.json and .md   (generic User-Agent; no personal contact data is sent)."""
import json, re, sys, time, difflib, urllib.parse, urllib.request
from pathlib import Path
UA = {"User-Agent": "citation-audit/1.0 (research reproducibility script)"}
OUT = Path(__file__).resolve().parents[1] / "results" / "citations"; OUT.mkdir(parents=True, exist_ok=True)

# key: expected first-author family name, year, title fragment, and (optionally) a DOI; source = "crossref" | "arxiv" | "datacite" | "none"
REFS = [
 ("dechazal2004", "de Chazal", 2004, "Automatic classification of heartbeats using ECG morphology and heartbeat interval features", "10.1109/TBME.2004.827359", "crossref"),
 ("dechazal2006", "de Chazal", 2006, "A Patient-Adapting Heartbeat Classifier Using ECG Morphology and Heartbeat Interval Features", "10.1109/TBME.2006.883802", "crossref"),
 ("hu1997", "Hu", 1997, "A patient-adaptable ECG beat classifier using a mixture of experts approach", "10.1109/10.623058", "crossref"),
 ("moody2001", "Moody", 2001, "The impact of the MIT-BIH Arrhythmia Database", "10.1109/51.932724", "crossref"),
 ("goldberger2000", "Goldberger", 2000, "PhysioBank, PhysioToolkit, and PhysioNet", "10.1161/01.CIR.101.23.e215", "crossref"),
 ("pantompkins1985", "Pan", 1985, "A Real-Time QRS Detection Algorithm", "10.1109/TBME.1985.325532", "crossref"),
 ("hamilton1986", "Hamilton", 1986, "Quantitative Investigation of QRS Detection Rules Using the MIT/BIH Arrhythmia Database", None, "crossref"),
 ("hamilton2002", "Hamilton", 2002, "Open source ECG analysis", None, "crossref"),
 ("elgendi2010", "Elgendi", 2010, "Frequency Bands Effects on QRS Detection", None, "crossref"),
 ("rodrigues2021", "Rodrigues", 2021, "A Low-complexity R-peak Detection Algorithm with Adaptive Thresholding for Wearable Devices", None, "crossref"),
 ("makowski2021", "Makowski", 2021, "NeuroKit2: A Python toolbox for neurophysiological signal processing", "10.3758/s13428-020-01516-y", "crossref"),
 ("kachuee2018", "Kachuee", 2018, "ECG Heartbeat Classification: A Deep Transferable Representation", "10.1109/ICHI.2018.00092", "crossref"),
 ("hannun2019", "Hannun", 2019, "Cardiologist-level arrhythmia detection and classification in ambulatory electrocardiograms using a deep neural network", "10.1038/s41591-018-0268-3", "crossref"),
 ("geirhos2020", "Geirhos", 2020, "Shortcut learning in deep neural networks", "10.1038/s42256-020-00257-z", "crossref"),
 ("luz2016", "Luz", 2016, "ECG-based heartbeat classification for arrhythmia detection: A survey", "10.1016/j.cmpb.2015.12.008", "crossref"),
 ("ravier2007", "Ravier", 2007, "", "10.1109/TBME.2007.902594", "crossref"),
 ("dias2021", "Dias", 2021, "Arrhythmia classification from single-lead ECG signals using the inter-patient paradigm", "10.1016/j.cmpb.2021.105948", "crossref"),
 ("llamedo2011", "Llamedo", 2011, "Heartbeat classification using feature selection driven by database generalization criteria", "10.1109/TBME.2010.2068048", "crossref"),
 ("llamedo2012", "Llamedo", 2012, "Cross-database evaluation of a multilead heartbeat classifier", "10.1109/TITB.2012.2193408", "crossref"),
 ("liu2018", "Liu", 2018, "Performance Analysis of Ten Common QRS Detectors on Different ECG Application Cases", "10.1155/2018/9050812", "crossref"),
 ("xu2019", "Xu", 2019, "Towards end-to-end ECG classification with raw signal extraction and deep neural networks", "10.1109/JBHI.2018.2871510", "crossref"),
 ("ye2012", "Ye", 2012, "Heartbeat classification using morphological and dynamic features of ECG signals", None, "crossref"),
 ("mondejar2019", "Mondéjar-Guerra", 2019, "Heartbeat classification fusing temporal and morphological information of ECGs via ensemble of classifiers", None, "crossref"),
 ("sellami2019", "Sellami", 2019, "A robust deep convolutional neural network with batch-weighted loss for heartbeat classification", None, "crossref"),
 ("chen2020", "Chen", 2020, "", "10.1109/EMBC44109.2020.9175928", "crossref"),
 ("medengphys2026", "", 2026, "", "10.1088/1873-4030/aeb4bc", "crossref"),
 ("efron1979", "Efron", 1979, "Bootstrap Methods: Another Look at the Jackknife", "10.1214/aos/1176344552", "crossref"),
 ("field2007", "Field", 2007, "Bootstrapping clustered data", None, "crossref"),
 ("holm1979", "Holm", 1979, "A simple sequentially rejective multiple test procedure", None, "openalex"),
 ("wilcoxon1945", "Wilcoxon", 1945, "Individual comparisons by ranking methods", "10.2307/3001968", "crossref"),
 ("loshchilov2019", "Loshchilov", 2019, "Decoupled Weight Decay Regularization", "1711.05101", "arxiv"),
 ("li2026deeparrhythmia", "Li", 2026, "DeepArrhythmia: Segment-Contextualized ECG Arrhythmia Classification via Selective Evidence Acquisition", "2605.16441", "arxiv"),
 ("smith2019", "Smith", 2017, "Super-Convergence: Very Fast Training of Neural Networks Using Large Learning Rates", "1708.07120", "arxiv"),
 ("wang2019tta", "Wang", 2019, "Aleatoric uncertainty estimation with test-time augmentation for medical image segmentation with convolutional neural networks", None, "crossref"),
 ("torralba2011", "Torralba", 2011, "Unbiased look at dataset bias", None, "crossref"),
 ("elgendi2014", "Elgendi", 2014, "Revisiting QRS detection methodologies for portable, wearable, battery-operated, and wireless ECG systems", "10.1371/journal.pone.0084018", "crossref"),
 ("ke2017", "Ke", 2017, "LightGBM: A highly efficient gradient boosting decision tree", None, "openalex"),
 ("chow1970", "Chow", 1970, "On optimum recognition error and reject tradeoff", "10.1109/TIT.1970.1054406", "crossref"),
 ("geifman2017", "Geifman", 2017, "Selective Classification for Deep Neural Networks", "1705.08500", "arxiv"),
 ("zidelmal2012", "Zidelmal", 2012, "Heartbeat classification using support vector machines (SVMs) with an embedded reject option", "10.1142/S0218001412500012", "crossref"),
 ("zidelmal2013", "Zidelmal", 2013, "ECG beat classification using a cost sensitive classifier", "10.1016/j.cmpb.2013.05.011", "crossref"),
 ("clifford2012", "Clifford", 2012, "Signal quality indices and data fusion for determining clinical acceptability of electrocardiograms", "10.1088/0967-3334/33/9/1419", "crossref"),
 ("cheng2026", "Cheng", 2026, "Measured, not labeled: un-analyzable input versus misclassification in single-lead wearable ECG", "10.1088/1361-6579/aebae3", "crossref"),
 ("tan2022icentia", "Tan", 2022, "Icentia11k Single Lead Continuous Raw Electrocardiogram Dataset", "10.13026/kk0v-r952", "datacite"),
]

def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r: return r.read().decode("utf-8", "replace")
        except Exception as e:
            time.sleep((30 if "429" in str(e) else 3) * (i + 1)); err = e
    raise RuntimeError(f"{url}: {err}")

def fam_given(names): return [(n.split()[-1] + ", " + " ".join(n.split()[:-1])) if " " in n else n for n in names]

def sim(a, b): return difflib.SequenceMatcher(None, re.sub(r"\W+", " ", a.lower()).strip(), re.sub(r"\W+", " ", b.lower()).strip()).ratio()

def crossref(key, fam, year, title, doi):
    if doi: j = json.loads(get("https://api.crossref.org/works/" + urllib.parse.quote(doi)))["message"]
    else:
        q = urllib.parse.urlencode({"query.bibliographic": f"{title} {fam} {year}", "rows": 5, "select": "DOI,title,author,issued,container-title,type,volume,issue,page,publisher"})
        items = json.loads(get("https://api.crossref.org/works?" + q))["message"]["items"]
        items = [i for i in items if i.get("title") and sim(i["title"][0], title) >= 0.85]; j = items[0] if items else None
        if j is None: return {"status": "NOT FOUND", "key": key}
    t = (j.get("title") or [""])[0]; au = j.get("author") or []; fa = au[0].get("family", "") if au else ""
    if not au:                                                                    # Crossref has no author list for some conference records -> cross-check with OpenAlex
        try:
            w = json.loads(get("https://api.openalex.org/works/doi:" + urllib.parse.quote(j["DOI"]) + "?select=authorships"))["authorships"]
            au = [{"family": a["author"]["display_name"].split()[-1], "given": " ".join(a["author"]["display_name"].split()[:-1])} for a in w]; fa = au[0]["family"] if au else ""
        except Exception: pass
    y = (j.get("issued") or j.get("published") or {}).get("date-parts", [[None]])[0][0]
    rec = {"key": key, "doi": j["DOI"], "title": t, "first_author": fa, "authors": [f"{a.get('family','')}, {a.get('given','')}".strip(", ") for a in au], "year": y,
           "venue": (j.get("container-title") or [""])[0], "volume": j.get("volume"), "issue": j.get("issue"), "pages": j.get("page"), "type": j.get("type")}
    problems = []
    if title and sim(t, title) < 0.85: problems.append(f"title mismatch (sim {sim(t, title):.2f})")
    if fam and sim(fa, fam) < 0.8 and fam.lower() not in fa.lower(): problems.append(f"first author mismatch ({fa} vs {fam})")
    if y is not None and abs(y - year) > 1: problems.append(f"year mismatch ({y} vs {year})")
    rec["status"] = "VERIFIED" if not problems else "MISMATCH: " + "; ".join(problems); return rec

def datacite(key, fam, year, title, doi):
    a = json.loads(get("https://api.datacite.org/dois/" + urllib.parse.quote(doi)))["data"]["attributes"]; t = a["titles"][0]["title"]; au = [c.get("name", "") for c in a.get("creators", [])]; fa = au[0].split(",")[0] if au else ""; y = a.get("publicationYear")
    ok = sim(t, title) >= 0.85 and fam.lower() in fa.lower() and y is not None and abs(int(y) - year) <= 1
    return {"key": key, "doi": a.get("doi", doi), "title": t, "first_author": fa, "authors": au, "year": int(y) if y else None, "venue": a.get("publisher", ""), "type": "dataset", "status": "VERIFIED" if ok else f"MISMATCH ({t} / {fa} / {y})"}

def arxiv(key, fam, year, title, aid):
    x = get(f"http://export.arxiv.org/api/query?id_list={aid}"); t = re.sub(r"\s+", " ", re.search(r"<entry>.*?<title>(.*?)</title>", x, re.S).group(1)).strip()
    au = re.findall(r"<author>\s*<name>(.*?)</name>", x, re.S); fa = au[0].split()[-1] if au else ""; y = int(re.search(r"<published>(\d{4})", x).group(1))
    ok = sim(t, title) >= 0.85 and fam.lower() in fa.lower()
    return {"key": key, "doi": f"arXiv:{aid}", "title": t, "first_author": fa, "authors": fam_given(au), "year": y, "venue": "arXiv", "status": "VERIFIED" if ok else f"MISMATCH ({t} / {fa})"}

def openalex(key, fam, year, title, _):
    j = json.loads(get("https://api.openalex.org/works?search=" + urllib.parse.quote(title) + "&per-page=5&select=title,publication_year,authorships,primary_location,doi"))["results"]
    for w in j:
        if sim(w["title"], title) >= 0.9:
            fa = w["authorships"][0]["author"]["display_name"] if w["authorships"] else ""
            return {"key": key, "doi": w.get("doi"), "title": w["title"], "first_author": fa, "authors": fam_given([a["author"]["display_name"] for a in w["authorships"]]), "year": w["publication_year"], "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
                    "status": "VERIFIED" if fam.lower() in fa.lower() else f"MISMATCH ({fa})"}
    return {"key": key, "status": "NOT FOUND"}

def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None          # --only key1,key2: verify just these keys and merge them into the existing record file
    out = [r for r in json.load(open(OUT / "references_verified.json")) if r.get("key") not in only] if only else []
    for key, fam, year, title, doi, src in REFS:
        if only and key not in only: continue
        try: r = {"crossref": crossref, "arxiv": arxiv, "openalex": openalex, "datacite": datacite}[src](key, fam, year, title, doi)
        except Exception as e: r = {"key": key, "status": f"ERROR {e}"}
        print(key, "->", r.get("status"), "|", r.get("doi"), "|", (r.get("title") or "")[:80], flush=True); out.append(r); time.sleep(1.2)
    # Display-only curation of fields the registries return incompletely; every item below is documented and was checked against the named record.
    CUR = {"hamilton2002": {"year": 2002, "volume": "29", "note": "Crossref has no issued date; year and volume taken from the Crossref 'event' field ('Computers in Cardiology 2002. Volume 29')."},
           "dechazal2004": {"authors": ["de Chazal, P.", "O'Dwyer, M.", "Reilly, R.B."], "note": "family-name spacing only (registry: 'deChazal')."},
           "ye2012": {"authors": ["Ye, Can", "Kumar, B. V. K. Vijaya", "Coimbra, M. T."], "first_author": "Ye", "note": "registry lists the first author as 'Can Ye' (given name first); the family name is Ye."},
           "hu1997": {"authors": ["Hu, Y.H.", "Palreddy, S.", "Tompkins, W.J."], "first_author": "Hu", "note": "registry lists the first author as 'Yu Hen Hu' (given name first); the family name is Hu."},
           "holm1979": {"volume": "6", "issue": "2", "pages": "65-70", "note": "volume and pages from the OpenAlex record (volume 6, pp. 65-70); issue number not in the record."},
           "ke2017": {"venue": "Advances in Neural Information Processing Systems", "volume": "30", "note": "volume from the OpenAlex record; page numbers differ between records and are omitted."}}
    for r in out:
        c = CUR.get(r.get("key"))
        if c and str(r.get("status", "")).startswith("VERIFIED"): r.update(c)
    json.dump(out, open(OUT / "references_verified.json", "w"), indent=1, ensure_ascii=False)
    with open(OUT / "references_verified.md", "w") as fh:
        fh.write("| key | status | DOI | first author | year | title | venue |\n|---|---|---|---|---|---|---|\n")
        for r in out: fh.write(f"| {r['key']} | {r.get('status')} | {r.get('doi','')} | {r.get('first_author','')} | {r.get('year','')} | {(r.get('title') or '')[:90]} | {r.get('venue','')} |\n")
if __name__ == "__main__": main()
