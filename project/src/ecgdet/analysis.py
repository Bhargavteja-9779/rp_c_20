"""Stage: aggregate stored count arrays -> raw_results.csv, metrics.json, statistics.json (pre-registered comparisons), noise/shift summaries.

Every number reported in the manuscript is derived from these machine-written files.
"""
from __future__ import annotations
import csv, json
from collections import defaultdict
from pathlib import Path
import numpy as np
from .grid import build_tasks
from .statistics.stats import bootstrap_weights, pooled_metric, paired_boot, record_error_rate, wilcoxon_paired, holm
from .evaluation.scoring import metrics_pooled
from .pipeline import log

DBS = ["ds2", "svdb", "incartdb"]; SENS = ["ds2_all"]
SEEN, UNSEEN = ["xqrs", "pantompkins1985", "hamilton2002"], ["elgendi2010", "rodrigues2021"]
DETS = SEEN + UNSEEN
ARCHS = ["cnn", "resnet", "tiny", "lgbm", "logreg"]

def mkey(arch, variant, tta_flag): return f"{arch}:{variant}" + ("+T" if tta_flag else "")

def _new(): return {"conf": [], "fp": [], "seeds": []}

def load_all(cfg):
    """store[method][db][mode] = {conf: [S arrays (R,4,6)], fp: [...], seeds: [...]}; shift[method][(seed, 'values'|'counts')]."""
    cdir = Path(cfg["paths"]["results"]) / "counts"; names = json.load(open(cdir / "_records.json"))
    store = defaultdict(lambda: defaultdict(lambda: defaultdict(_new))); shift = defaultdict(dict); cost = {}
    for t in build_tasks(cfg):
        f = cdir / f"{t['id']}.npz"
        if not f.exists(): continue
        z = np.load(f); cost[t["id"]] = json.load(open(f.with_suffix(".json")))
        for k in z.files:
            if k.startswith("shift|"):
                shift[mkey(t["arch"], t["variant"], 0)][(t["seed"], k.split("|")[1])] = z[k]; continue
            if not k.endswith("|conf"): continue
            db, mode, flag, _ = k.split("|"); flag = int(flag)
            conf = z[k].astype(np.int64); fp = z[k.replace("|conf", "|fp")].astype(np.int64)
            if db == "ds2":                                   # primary DS2 excludes record 202 (shared subject with 201); sensitivity set keeps all 22 records
                e = store[mkey(t["arch"], t["variant"], flag)]["ds2_all"][mode]; e["conf"].append(conf); e["fp"].append(fp); e["seeds"].append(t["seed"])
                excl = {str(x) for x in cfg["data"]["ds2_primary_exclude"]}; keep = [i for i, n in enumerate(names["ds2"]) if str(n) not in excl]; conf, fp = conf[keep], fp[keep]
                assert len(keep) == len(names["ds2"]) - len(excl & {str(n) for n in names["ds2"]}) and (cfg["mode"] != "full" or len(keep) == 21), "primary DS2 must exclude record 202 (21 records)"
            e = store[mkey(t["arch"], t["variant"], flag)][db][mode]; e["conf"].append(conf); e["fp"].append(fp); e["seeds"].append(t["seed"])
    return store, shift, names, cost

def _stack(e, seeds=None):
    idx = [i for i, s in enumerate(e["seeds"]) if seeds is None or s in seeds]
    return np.stack([e["conf"][i] for i in idx]), np.stack([e["fp"][i] for i in idx]), [e["seeds"][i] for i in idx]

def stage_analysis(cfg: dict):
    store, shift, names, cost = load_all(cfg); res_dir = Path(cfg["paths"]["results"]); B, seed = cfg["bootstrap"]["B"], cfg["bootstrap"]["seed"]
    Ws = {}
    def W(R):
        if R not in Ws: Ws[R] = bootstrap_weights(R, B, seed)
        return Ws[R]
    # ------------------------------------------------------------ raw_results.csv + metrics.json
    cols = ["se_N", "se_S", "se_V", "se_F", "ppv_N", "ppv_S", "ppv_V", "ppv_F", "f1_N", "f1_S", "f1_V", "f1_F", "f1_sv", "macro4", "missed", "false_det"]
    rows, summary = [], {}
    for m, dbs in store.items():
        for db, modes in dbs.items():
            if db.startswith("noise_"): continue
            for mode, e in modes.items():
                conf, fp, seeds = _stack(e); mt = metrics_pooled(conf.sum(1), fp.sum(1))
                for i, s in enumerate(seeds):
                    rows.append([db, m, mode, s] + [float(x) for x in list(mt["se"][i]) + list(mt["ppv"][i]) + list(mt["f1"][i]) + [mt["f1_sv"][i], mt["macro4"][i], mt["missed"][i], mt["false_det"][i]]])
                pt, bt = pooled_metric(conf, fp, "f1_sv", None, W(conf.shape[1]))
                summary.setdefault(db, {}).setdefault(m, {})[mode] = {
                    "f1_sv_mean": pt, "f1_sv_sd_seeds": float(np.std(mt["f1_sv"], ddof=1)) if len(seeds) > 1 else None,
                    "f1_sv_ci95": [float(np.percentile(bt, 2.5)), float(np.percentile(bt, 97.5))], "n_seeds": len(seeds), "n_records": int(conf.shape[1]),
                    "se": [float(x) for x in mt["se"].mean(0)], "ppv": [float(x) for x in mt["ppv"].mean(0)], "f1": [float(x) for x in mt["f1"].mean(0)],
                    "macro4": float(mt["macro4"].mean()), "missed": float(mt["missed"].mean()), "false_det": float(mt["false_det"].mean())}
    with open(res_dir / "raw_results.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["db", "method", "mode", "seed"] + cols); w.writerows(rows)
    json.dump(summary, open(res_dir / "metrics.json", "w"), indent=1)

    # ------------------------------------------------------------ pre-registered paired comparisons
    stats = []
    def entry(m, db, mode):                                                    # never creates entries in the defaultdict store
        e = store.get(m, {}).get(db, {}).get(mode); return e if e and e["seeds"] else None
    def cmp(ctype, db, mA, modeA, mB, modeB, metric="f1_sv", cls=None, tag=""):
        ea, eb = entry(mA, db, modeA), entry(mB, db, modeB)
        if ea is None or eb is None: return
        common = sorted(set(ea["seeds"]) & set(eb["seeds"]))
        if not common: return
        a, b = _stack(ea, common), _stack(eb, common); R = a[0].shape[1]
        r = paired_boot(a, b, metric, W(R), cls); wc = wilcoxon_paired(record_error_rate(a[0]), record_error_rate(b[0]))
        stats.append({"ctype": ctype, "db": db, "A": f"{mA}@{modeA}", "B": f"{mB}@{modeB}", "metric": metric if cls is None else f"{metric}[{'NSVF'[cls]}]", "tag": tag,
                      "n_seeds": len(common), "n_records": R, **r, "wilcoxon_p": wc["p"], "rank_biserial": wc["rank_biserial"], "wilcoxon_n": wc["n"]})
    for db in DBS:
        for m in ["cnn:base", "cnn:JX+T", "resnet:base", "tiny:base", "lgbm:base"]:                                 # C1 / H1: annotation-centred minus detector-in-the-loop
            for d in DETS: cmp("C1_annotation_minus_detector", db, m, "annotation", m, d, tag=m)
        for arch in ARCHS:                                                                                         # C2 / H3: DAT vs standard training
            dat = f"{arch}:JX+T" if arch in ("cnn", "resnet", "tiny") else f"{arch}:JX"                              # pre-registered: no TTA for the classical models
            for d in DETS: cmp("C2_DAT_vs_standard", db, dat, d, f"{arch}:base", d, tag=arch)
            cmp("C2_DAT_vs_standard_annotation", db, dat, "annotation", f"{arch}:base", "annotation", tag=arch)
        for ctrl, key in [("U", "cnn:U+T"), ("CA", "cnn:CA+T"), ("DIL", "cnn:DIL+T")]:                              # C3: controls
            for d in DETS: cmp("C3_DAT_vs_control", db, "cnn:JX+T", d, key, d, tag=ctrl)
        for lab, key in [("minus_T", "cnn:JX"), ("minus_J", "cnn:X+T"), ("minus_X", "cnn:J+T"), ("T_only", "cnn:base+T")]:  # C4: ablations
            for d in DETS: cmp("C4_ablation", db, "cnn:JX+T", d, key, d, tag=lab)
        for cls, nm in [(2, "V"), (1, "S")]:                                                                       # H2b: annotation-aligned vs canonically-aligned test inputs
            cmp("H2b_alignment_transfer", db, "cnn:base", "annotation", "cnn:base", "annotation_snap", metric="se", cls=cls, tag=f"Se_{nm}")
    for db in SENS:                                                                                                # sensitivity: DS2 including record 202
        for d in DETS:
            cmp("S1_annotation_minus_detector", db, "cnn:base", "annotation", "cnn:base", d, tag="cnn:base"); cmp("S2_DAT_vs_standard", db, "cnn:JX+T", d, "cnn:base", d, tag="cnn")
    for db in DBS:                                                                                                 # post-hoc secondary metrics: the two components of F1_SV separately (pre-registered primary metric is their mean)
        for cls, nm in [(2, "V"), (1, "S")]:
            for m in ["cnn:base", "lgbm:base"]:
                for d in DETS: cmp(f"P1_C1_F1{nm}", db, m, "annotation", m, d, metric="f1", cls=cls, tag=m)
            for arch, dat in [("cnn", "cnn:JX+T"), ("lgbm", "lgbm:JX")]:
                for d in DETS: cmp(f"P2_C2_F1{nm}", db, dat, d, f"{arch}:base", d, metric="f1", cls=cls, tag=arch)
    fam = defaultdict(list)
    for i, s in enumerate(stats): fam[(s["ctype"], s["db"])].append(i)
    for idx in fam.values():
        for key, pk in (("p_holm", "p_boot"), ("wilcoxon_p_holm", "wilcoxon_p")):
            for k, p in zip(idx, holm([stats[i][pk] for i in idx])): stats[k][key] = p
    json.dump(stats, open(res_dir / "statistics.json", "w"), indent=1)
    # ------------------------------------------------------------ leave-one-record-out jackknife for the headline comparisons (sign stability)
    jack = []
    def jk(name, db, mA, modeA, mB, modeB, metric="f1_sv", cls=None):
        ea, eb = entry(mA, db, modeA), entry(mB, db, modeB)
        if ea is None or eb is None: return
        common = sorted(set(ea["seeds"]) & set(eb["seeds"])); a, b = _stack(ea, common), _stack(eb, common); R = a[0].shape[1]
        Wj = np.ones((R, R)) - np.eye(R)                                           # row r: all records except r
        pa, ja = pooled_metric(a[0], a[1], metric, cls, Wj); pb, jb = pooled_metric(b[0], b[1], metric, cls, Wj); d = ja - jb
        jack.append({"name": name, "db": db, "A": f"{mA}@{modeA}", "B": f"{mB}@{modeB}", "metric": metric if cls is None else f"{metric}[{'NSVF'[cls]}]", "estimate": pa - pb,
                     "jack_min": float(d.min()), "jack_max": float(d.max()), "sign_stable": bool(np.all(np.sign(d) == np.sign(pa - pb))), "n_records": R})
    for db in DBS:
        for d in ["pantompkins1985", "hamilton2002"]:
            jk("C1_lgbm", db, "lgbm:base", "annotation", "lgbm:base", d); jk("C1_cnn", db, "cnn:base", "annotation", "cnn:base", d)
            jk("C2_lgbm", db, "lgbm:JX", d, "lgbm:base", d); jk("C2_cnn_F1V", db, "cnn:JX+T", d, "cnn:base", d, "f1", 2); jk("C2_cnn_F1SV", db, "cnn:JX+T", d, "cnn:base", d)
        jk("C1_cnn_elgendi", db, "cnn:base", "annotation", "cnn:base", "elgendi2010")
    json.dump(jack, open(res_dir / "jackknife.json", "w"), indent=1)

    # ------------------------------------------------------------ error decomposition: where is performance lost between annotation and detector mode?
    dec = {}
    for m in ["cnn:base", "cnn:JX+T", "resnet:base", "resnet:JX+T", "tiny:base", "tiny:JX+T"]:
        for db in DBS:
            for mode in ["annotation"] + DETS:
                e = entry(m, db, mode)
                if e is None: continue
                conf, fp, seeds = _stack(e); C = conf.sum(1).mean(0); Fp = fp.sum(1).mean(0)                          # seed-mean pooled counts: (4,6), (5,)
                row = {}
                for k, nm in enumerate("NSVF"):
                    n = C[k].sum(); det_n = n - C[k, 5]
                    row[nm] = {"n_ref": float(n), "missed_rate": float(C[k, 5] / max(n, 1)), "rejected_as_X_rate": float(C[k, 4] / max(n, 1)), "correct_given_detected": float(C[k, k] / max(det_n, 1)),
                               "confused_as": [float(C[k, j] / max(n, 1)) for j in range(4)], "false_detections_labelled_as_class": float(Fp[k]), "true_positives": float(C[k, k])}
                row["false_detections_total"] = float(Fp.sum()); row["false_detections_rejected_as_X"] = float(Fp[4])
                dec.setdefault(m, {}).setdefault(db, {})[mode] = row
    json.dump(dec, open(res_dir / "error_decomposition.json", "w"), indent=1)
    # per-record view: which records drive the annotation->detector gap (CNN standard, XQRS), for error analysis
    perrec = {}
    for db in DBS:
        for m in ["cnn:base", "cnn:JX+T"]:
            ea, eb = entry(m, db, "annotation"), entry(m, db, "xqrs")
            if ea is None or eb is None: continue
            ca, fa, _ = _stack(ea); cb, fb, _ = _stack(eb); names_db = [n for n in names["ds2"] if str(n) not in {str(x) for x in cfg["data"]["ds2_primary_exclude"]}] if db == "ds2" else names[db]
            ra, rb = record_error_rate(ca), record_error_rate(cb)
            perrec.setdefault(db, {})[m] = {"records": names_db, "err_annotation": [None if np.isnan(x) else float(x) for x in ra], "err_xqrs": [None if np.isnan(x) else float(x) for x in rb],
                                            "n_ref": [int(x) for x in ca.mean(0).sum((-1, -2))]}
    json.dump(perrec, open(res_dir / "per_record_error.json", "w"), indent=1)
    # where do the ventricular false positives come from? (annotation mode; seed-mean confusion counts per record, N/S/F beats predicted as V)
    vfp = {}
    for db in DBS:
        for m in ["cnn:base", "resnet:base", "tiny:base", "lgbm:base", "logreg:base", "cnn:JX+T", "lgbm:JX"]:
            e = entry(m, db, "annotation")
            if e is None: continue
            conf, _, _ = _stack(e); C = conf.mean(0); names_db = [n for n in names["ds2"] if str(n) not in {str(x) for x in cfg["data"]["ds2_primary_exclude"]}] if db == "ds2" else names[db]
            fpv = C[:, [0, 1, 3], 2].sum(1); tot = float(fpv.sum()); order = np.argsort(-fpv)[:5]
            vfp.setdefault(db, {})[m] = {"total_nonV_predicted_V": tot, "total_V_correct": float(C[:, 2, 2].sum()),
                                         "top_records": [{"record": str(names_db[i]), "nonV_predicted_V": float(fpv[i]), "of_which_N": float(C[i, 0, 2]), "n_ref_N": float(C[i, 0].sum()), "n_ref_V": float(C[i, 2].sum())} for i in order],
                                         "top3_share": float(fpv[order[:3]].sum() / max(tot, 1e-9))}
    json.dump(vfp, open(res_dir / "vfp_by_record.json", "w"), indent=1)
    # ------------------------------------------------------------ noise robustness and shift sensitivity
    noise = {}
    for m, dbs in store.items():
        for db, modes in dbs.items():
            if not db.startswith("noise_"): continue
            for mode, e in modes.items():
                conf, fp, seeds = _stack(e); pt, bt = pooled_metric(conf, fp, "f1_sv", None, W(conf.shape[1]))
                noise.setdefault(m, {}).setdefault(db, {})[mode] = {"f1_sv": pt, "ci95": [float(np.percentile(bt, 2.5)), float(np.percentile(bt, 97.5))], "n_seeds": len(seeds)}
    json.dump(noise, open(res_dir / "noise_robustness.json", "w"), indent=1)
    sh = {}
    for m, d in shift.items():
        seeds = sorted({s for (s, _) in d}); vals = d[(seeds[0], "values")]
        cnt = np.stack([d[(s, "counts")] for s in seeds]).sum(0)                     # pooled over seeds: (S,4,2)
        sh[m] = {"shifts": [int(v) for v in vals], "se": (cnt[..., 0] / np.maximum(cnt[..., 1], 1)).tolist(), "n_seeds": len(seeds)}
    json.dump(sh, open(res_dir / "shift_curves.json", "w"), indent=1)
    json.dump({k: {"train_sec": v["train_sec"], "total_sec": v["total_sec"]} for k, v in cost.items()}, open(res_dir / "task_times.json", "w"), indent=1)
    log(cfg, f"analysis: {len(rows)} raw rows, {len(stats)} paired comparisons")
    return summary, stats


def stage_analysis_lgbmctl(cfg: dict):
    """Post-hoc (not pre-registered): LightGBM trained with uniform jitter (U), canonical alignment (CA) or direct detector-output learning (DIL) versus its DAT variant JX (v1 results, common seeds).
    Same paired record-cluster bootstrap (same resamples as the v1 analysis), Holm within (comparison, database)."""
    from .config import load_config
    store1, _, _, _ = load_all(load_config("full")); store, _, names, _ = load_all(cfg); res_dir = Path(cfg["paths"]["results"]); B, seed = cfg["bootstrap"]["B"], cfg["bootstrap"]["seed"]
    stats, summary = [], {}
    for db in DBS:
        R = None
        for ctl in ("U", "CA", "DIL"):
            for d in DETS:
                ea, eb = store1.get("lgbm:JX", {}).get(db, {}).get(d), store.get(f"lgbm:{ctl}", {}).get(db, {}).get(d)
                if not ea or not eb or not ea["seeds"] or not eb["seeds"]: continue
                common = sorted(set(ea["seeds"]) & set(eb["seeds"])); a, b = _stack(ea, common), _stack(eb, common); R = a[0].shape[1]
                r = paired_boot(a, b, "f1_sv", bootstrap_weights(R, B, seed), None); wc = wilcoxon_paired(record_error_rate(a[0]), record_error_rate(b[0]))
                stats.append({"ctype": "L3_DAT_vs_control_lgbm", "db": db, "A": f"lgbm:JX@{d}", "B": f"lgbm:{ctl}@{d}", "metric": "f1_sv", "tag": ctl, "n_seeds": len(common), "n_records": R, **r,
                              "wilcoxon_p": wc["p"], "rank_biserial": wc["rank_biserial"], "wilcoxon_n": wc["n"]})
                mt = metrics_pooled(b[0].sum(1), b[1].sum(1)); summary.setdefault(db, {}).setdefault(f"lgbm:{ctl}", {})[d] = {"f1_sv_mean": float(np.mean(mt["f1_sv"])), "n_seeds": len(common)}
                mj = metrics_pooled(a[0].sum(1), a[1].sum(1)); summary.setdefault(db, {}).setdefault("lgbm:JX", {})[d] = {"f1_sv_mean": float(np.mean(mj["f1_sv"])), "n_seeds": len(common)}
    fam = defaultdict(list)
    for i, s in enumerate(stats): fam[(s["ctype"], s["db"])].append(i)
    for idx in fam.values():
        for key, pk in (("p_holm", "p_boot"), ("wilcoxon_p_holm", "wilcoxon_p")):
            for k, p in zip(idx, holm([stats[i][pk] for i in idx])): stats[k][key] = p
    json.dump(stats, open(res_dir / "statistics.json", "w"), indent=1); json.dump(summary, open(res_dir / "metrics.json", "w"), indent=1)
    tdir = res_dir / "tables"; tdir.mkdir(exist_ok=True)
    with open(tdir / "table_lgbm_controls.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["db", "detector", "control", "F1_SV DAT (J+X)", "F1_SV control", "delta (DAT - control)", "ci_lo", "ci_hi", "p_holm", "n_seeds"])
        for x in stats:
            d = x["A"].split("@")[1]; w.writerow([x["db"], d, x["tag"], f"{x['point_a']:.4f}", f"{x['point_b']:.4f}", f"{x['estimate']:.4f}", f"{x['ci_lo']:.4f}", f"{x['ci_hi']:.4f}", f"{x['p_holm']:.4f}", x["n_seeds"]])
    print(f"lgbmctl analysis: {len(stats)} comparisons", flush=True)
