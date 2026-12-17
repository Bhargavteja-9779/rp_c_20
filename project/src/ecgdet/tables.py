"""Tables (CSV + Markdown) generated from results/*.json. Numbers are never typed by hand."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd

MODE_LABEL = {"annotation": "Annotation", "xqrs": "XQRS", "pantompkins1985": "Pan-Tompkins", "hamilton2002": "Hamilton", "elgendi2010": "Elgendi*", "rodrigues2021": "Rodrigues*"}
DB_LABEL = {"ds2": "MIT-BIH DS2", "svdb": "SVDB", "incartdb": "INCART"}
METH_LABEL = {"cnn:base": "CNN standard", "cnn:base+T": "CNN standard + T", "cnn:JX": "CNN J+X (no T)", "cnn:JX+T": "CNN DAT (J+X+T)", "cnn:J+T": "CNN J+T (no X)", "cnn:X+T": "CNN X+T (no J)",
              "cnn:U+T": "CNN U+X+T", "cnn:CA+T": "CNN canonical align.", "cnn:DIL+T": "CNN direct detector-output", "resnet:base": "ResNet standard", "resnet:JX+T": "ResNet DAT",
              "tiny:base": "TinyDS standard", "tiny:JX+T": "TinyDS DAT", "lgbm:base": "LightGBM standard", "lgbm:JX": "LightGBM J+X", "logreg:base": "Logistic reg. standard", "logreg:JX": "Logistic reg. J+X"}

def _load(res, name):
    p = Path(res) / name; return json.load(open(p)) if p.exists() else None

def _save(df: pd.DataFrame, d: Path, name: str, caption: str = ""):
    d.mkdir(parents=True, exist_ok=True); df.to_csv(d / f"{name}.csv", index=False)
    with open(d / f"{name}.md", "w") as fh:
        fh.write((f"**{caption}**\n\n" if caption else "") + df.to_markdown(index=False) + "\n")

def f3(x): return "–" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.3f}"

def make_tables(cfg: dict, tab_dir: Path | None = None) -> Path:
    res = Path(cfg["paths"]["results"]); d = tab_dir or (res.parent / "tables" if cfg["mode"] == "full" else res / "tables")
    M, ST, E, A, N = (_load(res, f) for f in ["metrics.json", "statistics.json", "efficiency.json", "audit/audit.json", "noise_robustness.json"])
    # T1 composition
    if A and "composition" in A:
        rows = [{"Set": k, "Records": v["n_records"], "Hours": round(v["hours"], 1), **{c: n for c, n in zip(["N", "S", "V", "F", "Q(ignored)"], v["beats_NSVFQ"])}} for k, v in A["composition"].items()]
        _save(pd.DataFrame(rows), d, "table1_data_composition", "Reference-beat composition of each training / validation / test set (AAMI classes).")
    # T2 detector-only
    if A and "detectors" in A:
        rows = []
        for dbk, dd in A["detectors"].items():
            for det, v in dd.items():
                o = v["offset_by_class"]; rows.append({"Set": dbk, "Detector": det, "Se": f3(v["sensitivity"]), "+P": f3(v["ppv"]), "FP": v["FP"], "FN": v["FN"],
                    "Offset N (mean±sd, samples)": f"{o['N']['mean_samples']:.1f}±{o['N']['sd_samples']:.1f}" if o["N"]["n"] else "–", "Offset V": f"{o['V']['mean_samples']:.1f}±{o['V']['sd_samples']:.1f}" if o["V"]["n"] else "–"})
        _save(pd.DataFrame(rows), d, "table2_detector_only", "QRS-detector-only performance and detection-offset statistics (360-Hz samples; detector − reference).")
    # T3 main results: F1_SV by mode, per DB
    if M:
        for db in ["ds2", "svdb", "incartdb"]:
            rows = []
            for m in METH_LABEL:
                if m not in M.get(db, {}): continue
                r = {"Method": METH_LABEL[m]}
                for mode in MODE_LABEL:
                    e = M[db][m].get(mode)
                    r[MODE_LABEL[mode]] = f"{e['f1_sv_mean']:.3f} [{e['f1_sv_ci95'][0]:.3f}, {e['f1_sv_ci95'][1]:.3f}]" + (f" ±{e['f1_sv_sd_seeds']:.3f}" if e["f1_sv_sd_seeds"] is not None else "") if e else "–"
                rows.append(r)
            _save(pd.DataFrame(rows), d, f"table3_f1sv_{db}", f"{DB_LABEL[db]}: end-to-end F1_SV, seed-mean [95% record-cluster bootstrap CI] ± SD over seeds.")
        # per-class secondary (CNN standard vs DAT)
        rows = []
        for db in ["ds2", "svdb", "incartdb"]:
            for m in ["cnn:base", "cnn:JX+T"]:
                for mode in ["annotation", "xqrs", "pantompkins1985", "hamilton2002", "elgendi2010", "rodrigues2021"]:
                    e = M.get(db, {}).get(m, {}).get(mode)
                    if e: rows.append({"DB": DB_LABEL[db], "Method": METH_LABEL[m], "Mode": MODE_LABEL[mode], **{f"Se_{c}": f3(e["se"][i]) for i, c in enumerate("NSVF")}, **{f"+P_{c}": f3(e["ppv"][i]) for i, c in enumerate("NSVF")}, "Missed": f3(e["missed"]), "False det.": f3(e["false_det"])})
        _save(pd.DataFrame(rows), d, "table4_per_class_cnn", "Per-class sensitivity and positive predictivity (CNN), plus missed-beat and false-detection rates (per reference beat).")
    # T5 paired comparisons
    if ST:
        rows = [{"Comparison": s["ctype"], "DB": DB_LABEL.get(s["db"], s["db"]), "Tag": s["tag"], "A": s["A"], "B": s["B"], "Metric": s["metric"], "Δ (A−B)": f3(s["estimate"]), "95% CI": f"[{s['ci_lo']:.3f}, {s['ci_hi']:.3f}]",
                 "p (Holm)": f3(s.get("p_holm")), "Wilcoxon p (Holm)": f3(s.get("wilcoxon_p_holm")), "r_rb": f3(s.get("rank_biserial")), "seeds": s["n_seeds"], "records": s["n_records"]} for s in ST]
        df = pd.DataFrame(rows); _save(df, d, "table5_paired_comparisons_all", "All pre-registered paired comparisons.")
        for ct in sorted(set(df["Comparison"])): _save(df[df["Comparison"] == ct].drop(columns=["Comparison"]), d, f"table5_{ct}", ct)
    # T6 efficiency
    if E:
        rows = [{"Model": k, **{kk: (f"{vv:.2f}" if isinstance(vv, float) else vv) for kk, vv in v.items()}} for k, v in E["models"].items()]
        _save(pd.DataFrame(rows), d, "table6_efficiency", "Parameter count, FLOPs, size, latency and throughput (one CPU thread).")
        rows = [{"Detector": k, "s per 10 min ECG": f"{v['sec_per_10min']:.2f}", "Real-time factor": f"{v['realtime_factor']:.0f}"} for k, v in E["detectors"].items()]
        _save(pd.DataFrame(rows), d, "table6b_detector_runtime", "QRS-detector run time.")
    # T7 noise
    if N:
        rows = []
        for m, dd in N.items():
            for nk, mm in dd.items():
                for mode, v in mm.items(): rows.append({"Method": METH_LABEL.get(m, m), "Noise/SNR": nk.replace("noise_", ""), "Mode": MODE_LABEL.get(mode, mode), "F1_SV": f3(v["f1_sv"]), "95% CI": f"[{v['ci95'][0]:.3f}, {v['ci95'][1]:.3f}]"})
        _save(pd.DataFrame(rows), d, "table7_noise", "End-to-end F1_SV on DS2 with NSTDB noise mixed in.")
    return d
