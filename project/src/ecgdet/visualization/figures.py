"""Publication figures generated only from machine-written result files (results/*.json)."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch

# validated categorical slots (scripts/validate_palette.js, light surface): blue, orange, aqua, violet, green; markers/linestyles give redundant encoding
C = {"blue": "#257de0", "orange": "#f47230", "aqua": "#00b894", "violet": "#6a4ce2", "green": "#008a17", "grey": "#666666"}
STYLE = {"cnn:base": ("Standard training", C["blue"], "o", "-"), "cnn:JX+T": ("DAT (J+X+T)", C["orange"], "s", "-"), "cnn:CA+T": ("Canonical alignment", C["violet"], "^", "--"),
         "cnn:DIL+T": ("Direct detector-output training", C["green"], "D", "-."), "cnn:U+T": ("Uniform jitter + X + T", C["aqua"], "v", ":")}
MODE_LABEL = {"annotation": "Annotation", "xqrs": "XQRS", "pantompkins1985": "Pan-Tompkins", "hamilton2002": "Hamilton", "elgendi2010": "Elgendi*", "rodrigues2021": "Rodrigues*"}
DB_LABEL = {"ds2": "MIT-BIH DS2", "svdb": "MIT-BIH SVDB", "incartdb": "INCART"}
MODES = list(MODE_LABEL)
INK, GRID = "#191919", "#d9d9d9"

def _style():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": "#8a8a8a", "axes.linewidth": 0.6, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
                         "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True,
                         "legend.frameon": False, "figure.dpi": 150, "savefig.dpi": 300, "savefig.bbox": "tight", "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlelocation": "left"})

def _save(fig, d: Path, name: str):
    d.mkdir(parents=True, exist_ok=True); fig.savefig(d / f"{name}.png"); fig.savefig(d / f"{name}.pdf"); plt.close(fig)

def _load(res: Path, name: str):
    p = res / name; return json.load(open(p)) if p.exists() else None

def fig_concept(d: Path):
    fig, ax = plt.subplots(figsize=(7.2, 3.75)); ax.axis("off"); ax.set_xlim(-1.5, 101.5); ax.set_ylim(-20.5, 34)
    def box(x, y, w, h, t, fc="#f2f2f2", ec="#8a8a8a", fs=6.4):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.0,rounding_size=1.2", fc=fc, ec=ec, lw=0.8)); ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=fs, color=INK)
    def arrow(x0, y0, x1, y1): ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color="#555555", lw=0.9))
    def row(y, specs, gap=4.0):
        x = 0.0; xs = []
        for w, t, fc, ec in specs: box(x, y, w, 8, t, fc, ec); xs.append((x, x + w)); x += w + gap
        for (a0, a1), (b0, b1) in zip(xs[:-1], xs[1:]): arrow(a1 + 0.5, y + 4, b0 - 0.5, y + 4)
        assert xs[-1][1] <= 101, xs
    G, GE, O, OE, B_, BE = "#f2f2f2", "#8a8a8a", "#fdeee5", C["orange"], "#e8f1fb", C["blue"]
    ax.text(0, 32.0, "A  Conventional protocol", fontsize=8.5, fontweight="bold", color=INK); ax.text(0, 17.8, "B  Detector-in-the-loop protocol with DAT", fontsize=8.5, fontweight="bold", color=INK)
    row(22.0, [(17, "ECG record\n+ reference\nannotations", G, GE), (21, "Windows centred on\nannotated R-peak", G, GE), (19, "Beat classifier\n(N / S / V / F)", G, GE), (24, "Accuracy / F1 on\nannotated beats\n(detector never run)", B_, BE)], gap=5.0)
    row(7.0, [(10, "ECG\nrecord", G, GE), (17.5, "QRS detector\n(any; offsets and\nfalse alarms)", O, OE), (19.5, "Windows at detected\npositions;\ntest-time offsets \u00b14", O, OE), (18.5, "Classifier N/S/V/F\n+ non-beat class X", O, OE), (18.5, "End-to-end F1\n(missed beats and\nfalse alarms count)", B_, BE)], gap=3.8)
    ax.text(0, 1.2, "Training: class-conditional empirical offset jitter (J) + false-detection class (X)", fontsize=6.4, color="#555555", ha="left")
    GR, GRE = "#e9f5ec", C["green"]
    ax.text(0, -4.6, "C  Wearable use: label-free adaptation and a self-check that refers doubtful minutes to a person", fontsize=8.5, fontweight="bold", color=INK)
    row(-14.5, [(9, "ECG\npatch", G, GE), (12, "QRS\ndetector", O, OE), (18, "Record calibration\n(ROC + TM;\nno labels)", GR, GRE), (12, "Beat\nclassifier", G, GE), (19, "Self-check per 60 s:\ndetector disagreement\n+ offset scatter", GR, GRE), (15, "Refer the least\ntrustworthy 20 %\nto a clinician", GR, GRE)], gap=3.2)
    ax.text(0, -19.2, "Green = components added in this work; no beat labels of the wearer are needed at any step.", fontsize=6.4, color="#555555", ha="left")
    _save(fig, d, "fig01_concept")

def fig_modes(d: Path, M: dict):
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.6), sharey=False)
    for ax, db in zip(axs, ["ds2", "svdb", "incartdb"]):
        for k, (key, off) in enumerate([("cnn:base", -0.19), ("cnn:JX+T", 0.19)]):
            lab, col, mk, ls = STYLE[key]; xs, ys, lo, hi = [], [], [], []
            for i, m in enumerate(MODES):
                e = M.get(db, {}).get(key, {}).get(m)
                if e: xs.append(i + off); ys.append(e["f1_sv_mean"]); lo.append(e["f1_sv_mean"] - e["f1_sv_ci95"][0]); hi.append(e["f1_sv_ci95"][1] - e["f1_sv_mean"])
            ax.bar(xs, ys, width=0.36, color=col, label=lab, edgecolor="white", linewidth=0.8); ax.errorbar(xs, ys, yerr=[lo, hi], fmt="none", ecolor=INK, elinewidth=0.7, capsize=1.5)
        ax.set_xticks(range(len(MODES))); ax.set_xticklabels([MODE_LABEL[m] for m in MODES], rotation=40, ha="right"); ax.set_title(DB_LABEL[db], pad=14)
    top = max(max((M.get(db, {}).get(k, {}).get(m, {}).get("f1_sv_ci95", [0, 0])[1] for m in MODES for k in ("cnn:base", "cnn:JX+T")), default=0.5) for db in ("ds2", "svdb", "incartdb"))
    for ax in axs: ax.set_ylim(0, min(1.0, 1.12 * top))
    axs[0].set_ylabel("End-to-end F1$_{SV}$"); h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc="upper center", ncol=2, fontsize=7.5, bbox_to_anchor=(0.5, 1.04))
    fig.text(0.99, -0.02, "* detector never used to build training offset / false-alarm pools. Error bars: 95% record-cluster bootstrap interval.", ha="right", fontsize=6.3, color="#555555")
    fig.tight_layout(); _save(fig, d, "fig02_f1sv_by_mode")

def fig_forest(d: Path, ST: list):
    rows = [s for s in ST if s["ctype"] == "C2_DAT_vs_standard" and s["tag"] == "cnn"]
    if not rows: return
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.6), sharex=True)
    for ax, db in zip(axs, ["ds2", "svdb", "incartdb"]):
        rr = [s for s in rows if s["db"] == db]
        for i, m in enumerate(MODES[1:]):
            s = next((x for x in rr if x["A"].endswith("@" + m)), None)
            if not s: continue
            sig = s.get("p_holm") is not None and s["p_holm"] < 0.05
            ax.errorbar(s["estimate"], i, xerr=[[s["estimate"] - s["ci_lo"]], [s["ci_hi"] - s["estimate"]]], fmt="o" if sig else "o", mfc=C["orange"] if sig else "white", mec=C["orange"], ecolor=C["orange"], capsize=2, ms=4.5, lw=1)
        ax.axvline(0, color=INK, lw=0.7); ax.set_yticks(range(len(MODES) - 1)); ax.set_yticklabels([MODE_LABEL[m] for m in MODES[1:]] if db == "ds2" else []); ax.invert_yaxis(); ax.set_title(DB_LABEL[db])
        ax.set_xlabel("$\\Delta$F1$_{SV}$ (DAT $-$ standard)")
    fig.text(0.99, -0.02, "Filled marker: Holm-adjusted p < 0.05 (record-cluster bootstrap). Bars: 95% interval. CNN, 5 seeds.", ha="right", fontsize=6.3, color="#555555")
    fig.tight_layout(); _save(fig, d, "fig03_dat_vs_standard_forest")

def fig_ablation(d: Path, M: dict):
    order = [("cnn:base", "Standard"), ("cnn:base+T", "T only"), ("cnn:X+T", "−J (X+T)"), ("cnn:J+T", "−X (J+T)"), ("cnn:JX", "−T (J+X)"), ("cnn:JX+T", "DAT (J+X+T)"), ("cnn:U+T", "U (uniform)"), ("cnn:CA+T", "CA (canonical)"), ("cnn:DIL+T", "DIL (direct)")]
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.9), sharey=True)
    for ax, db in zip(axs, ["ds2", "svdb", "incartdb"]):
        for i, (key, lab) in enumerate(order):
            v = [M.get(db, {}).get(key, {}).get(m, {}).get("f1_sv_mean") for m in MODES[1:]]; v = [x for x in v if x is not None]
            if not v: continue
            col = C["orange"] if key == "cnn:JX+T" else (C["blue"] if key == "cnn:base" else C["grey"])
            ax.plot([min(v), max(v)], [i, i], color=col, lw=2.2, solid_capstyle="round"); ax.plot(np.mean(v), i, "o", color=col, ms=5, mec="white", mew=0.8)
        ax.set_yticks(range(len(order))); ax.set_yticklabels([o[1] for o in order]); ax.invert_yaxis(); ax.set_title(DB_LABEL[db]); ax.set_xlabel("End-to-end F1$_{SV}$")
    fig.text(0.99, -0.02, "Dot: mean over the five detectors; bar: range across detectors (CNN, 3–5 seeds).", ha="right", fontsize=6.3, color="#555555")
    fig.tight_layout(); _save(fig, d, "fig04_ablation_controls")

def fig_noise(d: Path, N: dict, kind: str):
    modes = ["annotation", "xqrs", "pantompkins1985", "hamilton2002", "elgendi2010"]; snrs = [24, 12, 6, 0]
    fig, axs = plt.subplots(1, 5, figsize=(7.4, 2.3), sharey=True)
    for ax, m in zip(axs, modes):
        for key, (lab, col, mk, ls) in STYLE.items():
            if key not in N: continue
            ys = [N[key].get(f"noise_{kind}_{s}", {}).get(m, {}).get("f1_sv") for s in snrs]
            if any(y is None for y in ys): continue
            ax.plot(range(4), ys, color=col, marker=mk, ls=ls, ms=4, lw=1.3, label=lab)
        ax.set_xticks(range(4)); ax.set_xticklabels(snrs); ax.set_title(MODE_LABEL[m], fontsize=8); ax.set_xlabel("SNR (dB)")
    axs[0].set_ylabel("End-to-end F1$_{SV}$"); h, l = axs[-1].get_legend_handles_labels()
    if h: fig.legend(h, l, loc="lower center", ncol=5, fontsize=6.8, bbox_to_anchor=(0.5, -0.12))
    fig.tight_layout(); _save(fig, d, f"fig05_noise_{kind}")

def fig_shift(d: Path, S: dict):
    fig, axs = plt.subplots(1, 4, figsize=(7.4, 2.2), sharey=True)
    for ax, (k, nm) in zip(axs, enumerate(["N", "S", "V", "F"])):
        for key, (lab, col, mk, ls) in STYLE.items():
            if key not in S: continue
            sh = np.array(S[key]["shifts"]) / 360.0 * 1000; se = np.array(S[key]["se"])[:, k]
            ax.plot(sh, se, color=col, ls=ls, lw=1.3, marker=mk, ms=2.8, label=lab)
        ax.set_title(f"Class {nm}"); ax.set_xlabel("Input shift (ms)")
    axs[0].set_ylabel("Sensitivity (annotation-centred, DS2)"); h, l = axs[0].get_legend_handles_labels()
    if h: fig.legend(h, l, loc="lower center", ncol=5, fontsize=6.8, bbox_to_anchor=(0.5, -0.14))
    fig.tight_layout(); _save(fig, d, "fig06_shift_sensitivity")

def fig_alignment(d: Path, A: dict):
    diag = A.get("alignment_info_offset_only", {}); fig, ax = plt.subplots(figsize=(3.6, 2.5)); x = 0
    ticks, labs = [], []
    for j, (nm, lab, col) in enumerate([("V_vs_N", "V vs N", C["orange"]), ("S_vs_N", "S vs N", C["blue"])]):
        for i, db in enumerate(["ds2", "svdb", "incartdb"]):
            e = (diag.get(db) or {}).get(nm)
            if not e: continue
            xp = i + (j - 0.5) * 0.3
            ax.errorbar(xp, e["auc"], yerr=[[e["auc"] - e["ci95"][0]], [e["ci95"][1] - e["auc"]]] if e.get("ci95") else None, fmt="o" if j == 0 else "s", color=col, capsize=2, ms=4.5, label=lab if i == 0 else None)
    ax.axhline(0.5, color=INK, lw=0.7); ax.axhline(0.6, color=C["grey"], lw=0.7, ls="--"); ax.set_xticks(range(3)); ax.set_xticklabels([DB_LABEL[k] for k in ["ds2", "svdb", "incartdb"]], rotation=20, ha="right")
    ax.set_ylabel("AUC of annotation offset alone"); ax.set_ylim(0.3, 1.0); ax.legend(loc="upper right", fontsize=7); ax.text(2.4, 0.605, "pre-registered 0.60", ha="right", va="bottom", fontsize=6.3, color="#555555")
    fig.tight_layout(); _save(fig, d, "fig07_alignment_information")

def fig_efficiency(d: Path, E: dict):
    names = [("cnn_out4", "CNN"), ("cnn_out5", "CNN+X"), ("resnet_out4", "ResNet"), ("resnet_out5", "ResNet+X"), ("tiny_out4", "TinyDS"), ("tiny_out5", "TinyDS+X")]
    fig, axs = plt.subplots(1, 2, figsize=(5.6, 2.3))
    ys = [E["models"][k]["latency_ms_batch1"] for k, _ in names]; ps = [E["models"][k]["params"] / 1e3 for k, _ in names]
    axs[0].barh(range(6), ps, color=C["blue"], edgecolor="white"); axs[0].set_yticks(range(6)); axs[0].set_yticklabels([n for _, n in names]); axs[0].invert_yaxis(); axs[0].set_xlabel("Parameters (thousand)")
    axs[1].barh(range(6), ys, color=C["orange"], edgecolor="white"); axs[1].set_yticks(range(6)); axs[1].set_yticklabels([]); axs[1].invert_yaxis(); axs[1].set_xlabel("Latency, 1 beat (ms, 1 CPU thread)")
    fig.tight_layout(); _save(fig, d, "fig08_efficiency")

def fig_missed(d: Path, DEC: dict):
    """Class-dependent QRS-detector failure: missed-beat rate by class and detector (reference beats, CNN-independent) and false detections per 1000 reference beats."""
    base = DEC.get("cnn:base", {}); dets = MODES[1:]; cols = {0: C["blue"], 1: C["aqua"], 2: C["orange"]}; names = {0: "N", 1: "S", 2: "V"}
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.7), sharey=True)
    for ax, db in zip(axs, ["ds2", "svdb", "incartdb"]):
        for k in (0, 1, 2):
            v = [100 * base.get(db, {}).get(m, {}).get("NSVF"[k], {}).get("missed_rate", np.nan) for m in dets]
            ax.bar(np.arange(len(dets)) + (k - 1) * 0.27, np.maximum(v, 1e-3), width=0.25, color=cols[k], label=f"class {names[k]}", edgecolor="white", linewidth=0.6)
        ax.set_yscale("log"); ax.set_ylim(0.05, 100); ax.set_xticks(range(len(dets))); ax.set_xticklabels([MODE_LABEL[m] for m in dets], rotation=40, ha="right"); ax.set_title(DB_LABEL[db])
    axs[0].set_ylabel("Beats missed by the detector (%)"); axs[0].legend(loc="upper left", fontsize=7, ncol=3, columnspacing=0.8, handlelength=1.2)
    fig.tight_layout(); _save(fig, d, "fig09_detector_misses_by_class")

def fig_fusion(d: Path, M: dict, P: dict):
    """Post-hoc: F1_SV with single seen detectors vs fused detections (union / 2-of-3 vote), standard CNN and DAT."""
    modes = [("xqrs", "XQRS"), ("pantompkins1985", "Pan-Tompkins"), ("hamilton2002", "Hamilton"), ("union3", "Union of 3"), ("vote2of3", "2-of-3 vote")]
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.7))
    for ax, db in zip(axs, ["ds2", "svdb", "incartdb"]):
        for k, (key, var, off) in enumerate([("cnn:base", "base", -0.19), ("cnn:JX+T", "JX", 0.19)]):
            lab, col, mk, ls = STYLE[key]; ys, lo, hi = [], [], []
            for m, _ in modes:
                if m in ("union3", "vote2of3"): e = (P.get("fusion", {}).get(var, {}).get(db, {}).get(m)); y = e["f1_sv"] if e else np.nan; ci = e["ci95"] if e else [np.nan, np.nan]
                else: e = M.get(db, {}).get(key, {}).get(m); y = e["f1_sv_mean"] if e else np.nan; ci = e["f1_sv_ci95"] if e else [np.nan, np.nan]
                ys.append(y); lo.append(y - ci[0]); hi.append(ci[1] - y)
            x = np.arange(len(modes)) + off; ax.bar(x, ys, width=0.36, color=col, label=lab, edgecolor="white", linewidth=0.8); ax.errorbar(x, ys, yerr=[lo, hi], fmt="none", ecolor=INK, elinewidth=0.7, capsize=1.5)
        ax.set_xticks(range(len(modes))); ax.set_xticklabels([n for _, n in modes], rotation=40, ha="right"); ax.set_title(DB_LABEL[db], pad=14); ax.set_ylim(0, 0.6)
    axs[0].set_ylabel("End-to-end F1$_{SV}$"); h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc="upper center", ncol=2, fontsize=7.5, bbox_to_anchor=(0.5, 1.04))
    fig.text(0.99, -0.02, "Post-hoc (not pre-registered). Fusion uses only the three seen detectors. Error bars: 95% record-cluster bootstrap interval.", ha="right", fontsize=6.3, color="#555555")
    fig.tight_layout(); _save(fig, d, "fig10_detector_fusion_posthoc")

def fig_shift_arch(d: Path, P: dict, S: dict):
    """Post-hoc: input-shift sensitivity of V-beat detection for CNN, ResNet, TinyDS and LightGBM (standard vs DAT)."""
    fig, axs = plt.subplots(1, 4, figsize=(7.4, 2.3), sharey=True); archs = [("cnn", "CNN"), ("tiny", "TinyDS"), ("resnet", "ResNet"), ("lgbm", "LightGBM")]
    for ax, (a, nm) in zip(axs, archs):
        for var, (lab, col, mk, ls) in [("base", STYLE["cnn:base"]), ("JX", STYLE["cnn:JX+T"])]:
            src = S.get(f"cnn:{var}") if a == "cnn" else P.get("shift", {}).get(f"{a}:{var}")
            if not src: continue
            sh = np.array(src["shifts"]) / 360.0 * 1000; se = np.array(src["se"])[:, 2]; ax.plot(sh, se, color=col, ls=ls, marker=mk, ms=3, lw=1.3, label=lab)
        ax.set_title(nm); ax.set_xlabel("Input shift (ms)")
    axs[0].set_ylabel("Sensitivity, class V (DS2)"); h, l = axs[0].get_legend_handles_labels()
    if h: fig.legend(h, l, loc="lower center", ncol=2, fontsize=7, bbox_to_anchor=(0.5, -0.14))
    fig.tight_layout(); _save(fig, d, "fig11_shift_by_architecture_posthoc")


V3_STYLE = {"v1:lgbm:base": ("Standard", C["grey"], "o"), "v1:lgbm:JX": ("DAT (J+X)", C["orange"], "s"), "v3:lgbm:ROCTM": ("ROC+TM (M)", C["blue"], "^"), "v3:lgbm:RJXTM": ("ROC+TM+J+X", C["green"], "D")}

def fig_v3_modes(d: Path, M3: dict):
    """LightGBM F1_SV per evaluation mode: standard, DAT, M = ROC+TM and M + DAT (v3 addendum). Bars: seed-mean point estimate; error bars: 95 % record-cluster bootstrap."""
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.7), sharey=False); keys = list(V3_STYLE); w = 0.2
    for ax, db in zip(axs, ["ds2", "svdb", "incartdb"]):
        for k, key in enumerate(keys):
            lab, col, _ = V3_STYLE[key]; xs, ys, lo, hi = [], [], [], []
            for i, m in enumerate(MODES):
                e = M3.get(db, {}).get(key, {}).get(m)
                if e: xs.append(i + (k - 1.5) * w); ys.append(e["f1_sv_mean"]); lo.append(e["f1_sv_mean"] - e["f1_sv_ci95"][0]); hi.append(e["f1_sv_ci95"][1] - e["f1_sv_mean"])
            ax.bar(xs, ys, width=w * 0.92, color=col, label=lab, edgecolor="white", linewidth=0.6); ax.errorbar(xs, ys, yerr=[lo, hi], fmt="none", ecolor=INK, elinewidth=0.6, capsize=1.2)
        ax.set_xticks(range(len(MODES))); ax.set_xticklabels([MODE_LABEL[m] for m in MODES], rotation=40, ha="right"); ax.set_title(DB_LABEL[db], pad=14); ax.set_ylim(0, 1.0)
    axs[0].set_ylabel("End-to-end F1$_{SV}$ (LightGBM)"); h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc="upper center", ncol=4, fontsize=7.5, bbox_to_anchor=(0.5, 1.05))
    fig.text(0.99, -0.02, "* detector never used to build training offset / false-alarm pools. Error bars: 95% record-cluster bootstrap interval.", ha="right", fontsize=6.3, color="#555555")
    fig.tight_layout(); _save(fig, d, "fig13_v3_lgbm_modes")

def fig_v3_roc(d: Path, R: dict):
    """Systematic offset of each detector, per record, before and after record-level offset calibration (ROC)."""
    dets = ["xqrs", "pantompkins1985", "hamilton2002", "elgendi2010", "rodrigues2021"]; fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.6), sharey=True)
    for ax, db in zip(axs, ["ds2", "svdb", "incartdb"]):
        for i, det in enumerate(dets):
            e = R[db][det]
            for off, key, col in ((-0.17, "record_offsets_raw", C["grey"]), (0.17, "record_offsets_roc", C["blue"])):
                v = np.array(e[key]); ax.scatter(i + off + np.linspace(-0.06, 0.06, len(v)), v, s=4, color=col, alpha=0.55, linewidths=0)
                ax.hlines(np.median(v), i + off - 0.13, i + off + 0.13, color=INK, linewidth=1.0)
        ax.axhline(0, color=INK, linewidth=0.6); ax.set_xticks(range(len(dets))); ax.set_xticklabels([MODE_LABEL[m] for m in dets], rotation=40, ha="right"); ax.set_title(DB_LABEL[db])
    axs[0].set_ylabel("Record-level mean offset,\ndetector - annotation (samples)")
    fig.legend([Line2D([0], [0], marker="o", color="w", markerfacecolor=C["grey"], markersize=4), Line2D([0], [0], marker="o", color="w", markerfacecolor=C["blue"], markersize=4)], ["Raw detector output", "After ROC"], loc="upper center", ncol=2, fontsize=7.5, bbox_to_anchor=(0.5, 1.06))
    fig.tight_layout(); _save(fig, d, "fig14_v3_roc_offsets")

V4_STYLE = {"cnn": [("v2:cnn:base", "Standard", C["grey"]), ("v3:cnn:ROCTM", "ROC+TM, offline", C["blue"]), ("v4:cnn:ROCTMonline", "ROC+TM, online (causal)", C["aqua"])],
            "lgbm": [("v1:lgbm:base", "Standard", C["grey"]), ("v3:lgbm:ROCTM", "ROC+TM, offline", C["blue"]), ("v4:lgbm:ROCTMonline", "ROC+TM, online (causal)", C["aqua"])]}

def fig_v4_online(d: Path, M4: dict):
    """Addendum v4, H12: end-to-end F1_SV of the standard model, offline ROC+TM and online (causal) ROC+TM, CNN (top) and LightGBM (bottom). Bars: seed mean; error bars: 95 % record-cluster bootstrap."""
    fig, axs = plt.subplots(2, 3, figsize=(7.4, 4.6), sharey=True); w = 0.26
    for r, arch in enumerate(("cnn", "lgbm")):
        for ax, db in zip(axs[r], ["ds2", "svdb", "incartdb"]):
            for k, (key, lab, col) in enumerate(V4_STYLE[arch]):
                xs, ys, lo, hi = [], [], [], []
                for i, m in enumerate(MODES):
                    e = M4.get(db, {}).get(key, {}).get(m)
                    if e: xs.append(i + (k - 1) * w); ys.append(e["f1_sv_mean"]); lo.append(e["f1_sv_mean"] - e["f1_sv_ci95"][0]); hi.append(e["f1_sv_ci95"][1] - e["f1_sv_mean"])
                ax.bar(xs, ys, width=w * 0.92, color=col, label=lab, edgecolor="white", linewidth=0.6); ax.errorbar(xs, ys, yerr=[lo, hi], fmt="none", ecolor=INK, elinewidth=0.6, capsize=1.2)
            ax.set_xticks(range(len(MODES))); ax.set_xticklabels([MODE_LABEL[m] for m in MODES], rotation=40, ha="right"); ax.set_ylim(0, 1.0)
            if r == 0: ax.set_title(DB_LABEL[db], pad=4)
        axs[r][0].set_ylabel("End-to-end F1$_{SV}$ (" + ("CNN" if arch == "cnn" else "LightGBM") + ")")
    h, l = axs[0][0].get_legend_handles_labels(); fig.legend(h, l, loc="upper center", ncol=3, fontsize=7.5, bbox_to_anchor=(0.5, 1.03))
    fig.text(0.99, -0.01, "* detector never used to build training offset / false-alarm pools. Error bars: 95% record-cluster bootstrap interval.", ha="right", fontsize=6.3, color="#555555")
    fig.tight_layout(rect=(0, 0, 1, 0.96)); _save(fig, d, "fig15_v4_online")

def fig_v4_indicator(d: Path, LI: dict):
    """Addendum v4, H14: per-record loss (matched-beat error with the detector minus with the annotation) against two label-free indicators, LightGBM standard vs ROC+TM; seen detectors pooled."""
    fig, axs = plt.subplots(2, 3, figsize=(7.4, 4.4), sharey="row"); rows = (("seen", "|offset - training convention| (samples)  [declared]"), ("sd_posthoc_seen", "within-record scatter of detector centres (samples)  [post hoc]"))
    for r, (dset, xl) in enumerate(rows):
        for ax, db in zip(axs[r], ["ds2", "svdb", "incartdb"]):
            for mname, col, lab in (("LightGBM standard (v1)", C["grey"], "Standard"), ("LightGBM ROC+TM (v3)", C["blue"], "ROC+TM")):
                pr = LI["pairs"][mname][dset][db]; ax.scatter(pr["x"], pr["y"], s=5, color=col, alpha=0.45, linewidths=0, label=lab)
            rho = [LI["models"][m][dset][db]["rho"] for m in ("LightGBM standard (v1)", "LightGBM ROC+TM (v3)")]
            ax.axhline(0, color=INK, linewidth=0.5); ax.text(0.97, 0.96, f"Spearman ρ: {rho[0]:.2f} / {rho[1]:.2f}", transform=ax.transAxes, ha="right", va="top", fontsize=6.6)
            ax.set_xlabel(xl if db == "svdb" else "", fontsize=6.8)
            if r == 0: ax.set_title(DB_LABEL[db], pad=4)
        axs[r][0].set_ylabel("Loss\n(error with detector\n- error with annotation)", fontsize=6.8); axs[r][0].set_ylim(-0.4, 0.6)
    h, l = axs[0][0].get_legend_handles_labels(); fig.legend(h, l, loc="upper center", ncol=2, fontsize=7.5, bbox_to_anchor=(0.5, 1.03), markerscale=2)
    fig.tight_layout(rect=(0, 0, 1, 0.96)); _save(fig, d, "fig16_v4_loss_indicator")

V5_STYLE = {"lgbm": [("lgbm:base", "Standard", C["grey"]), ("lgbm:JX", "DAT", C["orange"]), ("lgbm:ROCTM", "ROC+TM", C["blue"]), ("lgbm:RJXTM", "ROC+TM+J+X", C["aqua"])],
            "cnn": [("cnn:base", "Standard", C["grey"]), ("cnn:JX+T", "DAT", C["orange"]), ("cnn:ROCTM", "ROC+TM", C["blue"]), ("cnn:RJXTM", "ROC+TM+J+X", C["aqua"])]}

def fig_v5_fresh(d: Path, M5: dict, name: str = "fig17_v5_fresh", what: str = "LTDB, first 60 min of seven records"):
    """Addendum v5, H15: end-to-end F1_V on the database that no earlier protocol had used (LTDB, first 60 min of seven records), LightGBM (top) and CNN (bottom). Bars: mean of five seeds; error bars: SD over seeds."""
    fig, axs = plt.subplots(2, 1, figsize=(6.4, 4.6), sharey=True); w = 0.2
    for ax, arch in zip(axs, ("lgbm", "cnn")):
        for k, (key, lab, col) in enumerate(V5_STYLE[arch]):
            xs = [i + (k - 1.5) * w for i in range(len(MODES))]; e = [M5[f"{key}|{m}"] for m in MODES]
            ax.bar(xs, [x["f1_V"] for x in e], width=w * 0.92, color=col, label=lab, edgecolor="white", linewidth=0.6); ax.errorbar(xs, [x["f1_V"] for x in e], yerr=[x["f1_V_sd"] for x in e], fmt="none", ecolor=INK, elinewidth=0.6, capsize=1.2)
        ax.set_xticks(range(len(MODES))); ax.set_xticklabels([MODE_LABEL[m] for m in MODES]); ax.set_ylim(0, 1.0); ax.set_ylabel("End-to-end F1$_V$ (" + ("LightGBM" if arch == "lgbm" else "CNN") + ")")
    h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc="upper center", ncol=4, fontsize=7.5, bbox_to_anchor=(0.5, 1.03))
    fig.text(0.99, -0.01, "* detector never used to build training offset / false-alarm pools. Error bars: SD over five seeds.", ha="right", fontsize=6.3, color="#555555")
    fig.tight_layout(rect=(0, 0, 1, 0.96)); _save(fig, d, name)

def fig_v5_referral(d: Path, R5: dict):
    """Addendum v5, H16: change in F1 when the q highest-scoring (least reliable) segments are handed to a clinician, declared score C, standard LightGBM (top) and CNN (bottom), seen detectors. Right column: the database that no earlier protocol had used."""
    fig, axs = plt.subplots(2, 4, figsize=(7.6, 4.2), sharex=True, sharey="row"); cols = {"xqrs": C["blue"], "pantompkins1985": C["orange"], "hamilton2002": C["aqua"]}; q = [100 * x for x in R5["q"]]
    for r, arm in enumerate(("lgbm:base", "cnn:base")):
        for c, db in enumerate(("ds2", "svdb", "incartdb", "ltdb")):
            ax = axs[r][c]
            for det, col in cols.items(): ax.plot(q, R5["cells"][db][det]["curve"]["C"][arm], color=col, linewidth=1.3, label=MODE_LABEL[det])
            ax.axhline(0, color=INK, linewidth=0.6); ax.axvline(20, color="#999999", linewidth=0.6, linestyle=":")
            if r == 0: ax.set_title({"ds2": "MIT-BIH DS2", "svdb": "SVDB", "incartdb": "INCART", "ltdb": "LTDB (new)"}[db], pad=4)
            if r == 1: ax.set_xlabel("Segments referred (%)")
        axs[r][0].set_ylabel("Change in F1\n(" + ("LightGBM" if arm.startswith("lgbm") else "CNN") + ")")
    h, l = axs[0][0].get_legend_handles_labels(); fig.legend(h, l, loc="upper center", ncol=3, fontsize=7.5, bbox_to_anchor=(0.5, 1.03))
    fig.text(0.99, -0.01, "F1_SV (F1_V for LTDB) of the segments kept, minus F1 of all segments. Dotted line: declared operating point (20 %). Random referral = 0 in expectation.", ha="right", fontsize=6.0, color="#555555")
    fig.tight_layout(rect=(0, 0, 1, 0.95)); _save(fig, d, "fig18_v5_referral")

HEAD_ARCH = (("lgbm", "LightGBM"), ("cnn", "CNN"), ("resnet", "ResNet-1D"), ("tiny", "TinyDS"))

def headline_cells(S3: list, S4: list, S5: list) -> dict:
    """Paired differences (record-relative ROC+TM minus the standard model of the same architecture) for every database x detector cell, from the statistics files of the confirmatory protocols.
    retro: {arch: [(db, detector, estimate, lo, hi, p_holm)]} on MIT-BIH DS2, SVDB and INCART (F1_SV; addenda v3 and v4); fresh: {arch: [(detector, estimate, lo, hi)]} on LTDB (F1_V; addendum v5)."""
    def pick(S, ct, tag=None): return [x for x in S if x["ctype"] == ct and (tag is None or x["tag"] == tag)]
    src = {"lgbm": pick(S3, "H7b_M_vs_standard"), "cnn": pick(S3, "H10_cnnM_vs_standard"), "resnet": pick(S4, "H13_ROCTM_vs_standard", "resnet"), "tiny": pick(S4, "H13_ROCTM_vs_standard", "tiny")}
    retro = {a: [(x["db"], x["A"].split("@")[1], x["estimate"], x["ci_lo"], x["ci_hi"], x["p_holm"]) for x in h] for a, h in src.items()}
    ct5 = {"lgbm": "H15b_lgbm_ROCTM_vs_standard", "cnn": "H15a_cnn_ROCTM_vs_standard", "resnet": "H15d_resnet_ROCTM_vs_standard", "tiny": "H15d_tiny_ROCTM_vs_standard"}
    fresh = {a: [(x["mode"], x["f1_V"]["estimate"], x["f1_V"]["ci_lo"], x["f1_V"]["ci_hi"]) for x in S5 if x["ctype"] == c and x["mode"] != "annotation"] for a, c in ct5.items()}
    return {"retro": retro, "fresh": fresh}

def wearable_cells(S6: list) -> dict:
    """Addendum v6 (Icentia11k chest patch, 12 patients): {arch: [(detector, estimate, lo, hi)]} of the paired differences in F1_V (ROC+TM minus standard)."""
    ct = {"lgbm": "H17b_lgbm_ROCTM_vs_standard", "cnn": "H17a_cnn_ROCTM_vs_standard", "resnet": "H17d_resnet_ROCTM_vs_standard", "tiny": "H17d_tiny_ROCTM_vs_standard"}
    return {a: [(x["mode"], x["f1_V"]["estimate"], x["f1_V"]["ci_lo"], x["f1_V"]["ci_hi"]) for x in S6 if x["ctype"] == c and x["mode"] != "annotation"] for a, c in ct.items()}

def fig_headline(d: Path, S3: list, S4: list, S5: list, S6: list | None = None):
    """Headline figure: gain of the record-relative representation (ROC+TM) over the standard model of the same architecture, every cell of every confirmatory protocol. No new training: the points are the paired differences of the statistics files."""
    H = headline_cells(S3, S4, S5); dbs = (("ds2", "MIT-BIH DS2", C["blue"]), ("svdb", "SVDB", C["orange"]), ("incartdb", "INCART", C["green"]))
    W6 = wearable_cells(S6) if S6 else None
    if W6: fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(8.6, 3.5), gridspec_kw={"width_ratios": [1.55, 1.0, 1.0]}, sharey=True)
    else: fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.4, 3.5), gridspec_kw={"width_ratios": [1.55, 1.0]}, sharey=True)
    for i, (a, lab) in enumerate(HEAD_ARCH):
        cells = H["retro"][a]; n, npos, nsig = len(cells), sum(c[2] > 0 for c in cells), sum(c[5] < 0.05 and c[2] > 0 for c in cells)
        for k, (db, dl, col) in enumerate(dbs):
            y = i + (k - 1) * 0.22
            for c in [c for c in cells if c[0] == db]:
                ax.plot([c[3], c[4]], [y, y], color=col, linewidth=0.7, alpha=0.35, solid_capstyle="butt", zorder=2)
                ax.scatter([c[2]], [y], s=22, marker="o", facecolor=col if c[5] < 0.05 else "white", edgecolor=col, linewidths=1.0, zorder=3)
        ax.text(0.595, i, f"{npos}/{n} \u2191\n{nsig} sig.", ha="right", va="center", fontsize=6.6, color=INK)
        fc = H["fresh"][a]; yy = i
        for j, c in enumerate(sorted(fc, key=lambda z: MODES.index(z[0]))):
            y = yy + (j - 2) * 0.13; bx.plot([c[2], c[3]], [y, y], color=C["violet"], linewidth=0.8, alpha=0.4, solid_capstyle="butt", zorder=2)
            bx.scatter([c[1]], [y], s=22, marker="o", facecolor=C["violet"] if c[2] > 0 else "white", edgecolor=C["violet"], linewidths=1.0, zorder=3)
        bx.text(0.995, i - 0.34, f"{sum(c[1] > 0 for c in fc)}/{len(fc)} \u2191", ha="right", va="center", fontsize=6.6, color=INK)
        if W6:
            for j, c in enumerate(sorted(W6[a], key=lambda z: MODES.index(z[0]))):
                y = i + (j - 2) * 0.13; cx.plot([c[2], c[3]], [y, y], color=C["aqua"], linewidth=0.8, alpha=0.4, solid_capstyle="butt", zorder=2)
                cx.scatter([c[1]], [y], s=22, marker="o", facecolor=C["aqua"] if c[2] > 0 else "white", edgecolor=C["aqua"], linewidths=1.0, zorder=3)
            cx.text(0.995, i - 0.34, f"{sum(c[1] > 0 for c in W6[a])}/{len(W6[a])} \u2191", ha="right", va="center", fontsize=6.6, color=INK)
    for x_ in ((ax, bx, cx) if W6 else (ax, bx)): x_.axvline(0, color=INK, linewidth=0.7, zorder=1); x_.grid(axis="y", visible=False)
    ax.set_xlim(-0.22, 0.6); bx.set_xlim(-0.25, 1.0); ax.set_ylim(3.6, -0.6)
    ax.set_yticks(range(4)); ax.set_yticklabels([l for _, l in HEAD_ARCH]); ax.set_xlabel("\u0394F1$_{SV}$: ROC+TM minus standard model"); bx.set_xlabel("\u0394F1$_{V}$: ROC+TM minus standard model")
    ax.set_title("A  Three test databases (five detectors each)", pad=4); bx.set_title("B  Fresh database (LTDB)", pad=4)
    bx.set_xticks([-0.25, 0, 0.25, 0.5, 0.75, 1.0] if not W6 else [0, 0.25, 0.5, 0.75])
    if W6: cx.set_xticks([0, 0.25, 0.5, 0.75]); cx.set_xlim(-0.25, 1.0); cx.set_xlabel("\u0394F1$_{V}$: ROC+TM minus standard model"); cx.set_title("C  Wearable patch (Icentia11k)", pad=4)
    hs = [Line2D([0], [0], marker="o", linestyle="", color=c, markerfacecolor=c, label=l, markersize=5) for _, l, c in dbs] + [Line2D([0], [0], marker="o", linestyle="", color="#555555", markerfacecolor="white", label="not significant (hollow)", markersize=5)]
    fig.legend(handles=hs, loc="upper center", ncol=4, fontsize=7, bbox_to_anchor=(0.5, 1.04))
    fig.text(0.5, -0.03, "Panel A: filled = Holm-adjusted p < 0.05 (record-cluster bootstrap); bars: 95 % intervals. Panel B: seven records; panel C: twelve patients (one wearable chest patch); filled = interval above 0 (descriptive).\nTop to bottom in each row of B and C: XQRS, Pan-Tompkins, Hamilton, Elgendi*, Rodrigues* (* unseen); in A the order within a database has no meaning.", ha="center", va="top", fontsize=5.8, color="#555555")
    fig.tight_layout(rect=(0, 0, 1, 0.95)); _save(fig, d, "fig19_headline_record_relative")


def fig_v6_patients(d: Path, PP: dict, COH: dict):
    """Addendum v6: per-patient change in F1_V (record-relative arm minus standard arm) for the five H17 comparisons and the five detectors; one row per patient (number of V beats in brackets). Blue = the record-relative arm is better."""
    from ..preprocessing.detectors import DETECTORS
    comps = [("H17a", "CNN"), ("H17b", "LightGBM"), ("H17c", "LightGBM\nRJXTM vs DAT"), ("H17d_tiny", "TinyDS"), ("H17d_resnet", "ResNet-1D")]; recs = COH["records"]
    fig, axs = plt.subplots(1, 5, figsize=(9.0, 3.9), sharey=True); im = None
    for ax, (h, lab) in zip(axs, comps):
        Mx = np.full((len(recs), len(DETECTORS)), np.nan)
        for j, m in enumerate(DETECTORS):
            pat = {p["record"]: p for p in PP[h]["modes"][m]["patients"]}
            for i, r in enumerate(recs):
                if r["record"] in pat: Mx[i, j] = pat[r["record"]]["f1_a"] - pat[r["record"]]["f1_b"]
        im = ax.imshow(Mx, cmap="RdBu", vmin=-0.6, vmax=0.6, aspect="auto"); ax.set_title(lab, fontsize=7.6, pad=3)
        ax.set_xticks(range(len(DETECTORS))); ax.set_xticklabels(["XQ", "PT", "HA", "EL*", "RO*"], fontsize=6.4); ax.grid(False)
    axs[0].set_yticks(range(len(recs))); axs[0].set_yticklabels([f"{r['record'].replace('_s00', '')} (V={r['V']})" for r in recs], fontsize=6.4)
    cb = fig.colorbar(im, ax=axs, shrink=0.8, pad=0.015); cb.set_label("\u0394F1$_V$ (record-relative minus standard)", fontsize=7); cb.ax.tick_params(labelsize=6.4)
    fig.text(0.01, -0.02, "Columns: XQRS, Pan-Tompkins, Hamilton, Elgendi*, Rodrigues* (* unseen). Patients with at least 10 V beats; F1$_V$ of one patient, mean of five seeds; colour scale saturates at \u00b10.6. Third panel: ROC+TM+J+X against DAT.", fontsize=5.8, color="#555555")
    _save(fig, d, "fig21_v6_patients")

def make_figures(cfg: dict, fig_dir: Path | None = None):
    _style(); res = Path(cfg["paths"]["results"]); d = fig_dir or (res.parent / "figures" if cfg["mode"] == "full" else res / "figures")
    M, ST, N, S, A, E = (_load(res, f) for f in ["metrics.json", "statistics.json", "noise_robustness.json", "shift_curves.json", "audit/audit.json", "efficiency.json"])
    fig_concept(d); DEC = _load(res, "error_decomposition.json")
    if DEC: fig_missed(d, DEC)
    if M: fig_modes(d, M); fig_ablation(d, M)
    if ST: fig_forest(d, ST)
    if N:
        for kind in cfg["robustness"]["noise_types"]: fig_noise(d, N, kind)
    if S: fig_shift(d, S)
    if A: fig_alignment(d, A)
    if E: fig_efficiency(d, E)
    P = _load(res, "posthoc_results.json")
    if P and M and P.get("fusion"): fig_fusion(d, M, P)
    if P and S and P.get("shift"): fig_shift_arch(d, P, S)
    r3 = res.parent / "results_v3"                                                         # v3 addendum figures (results_v3/ in the project layout)
    M3, R3 = (_load(r3, f) for f in ("metrics.json", "roc_offsets.json"))
    if M3: fig_v3_modes(d, M3)
    if R3: fig_v3_roc(d, R3)
    r4 = res.parent / "results_v4"                                                         # v4 addendum figures
    M4, LI4 = (_load(r4, f) for f in ("metrics.json", "loss_indicator.json"))
    if M4 and any("v4:cnn:ROCTMonline" in v for v in M4.values()): fig_v4_online(d, M4)
    if LI4 and "pairs" in LI4: fig_v4_indicator(d, LI4)
    r5 = res.parent / "results_v5"                                                         # v5 addendum figures
    M5, R5 = (_load(r5, f) for f in ("metrics.json", "referral.json"))
    if M5 and "lgbm:base|xqrs" in M5: fig_v5_fresh(d, M5)
    if R5 and "cells" in R5: fig_v5_referral(d, R5)
    r6 = res.parent / "results_v6"                                                         # v6 addendum figures (wearable patch)
    M6, PP6, COH6 = (_load(r6, f) for f in ("metrics.json", "per_patient.json", "cohort.json"))
    if M6 and "lgbm:base|xqrs" in M6: fig_v5_fresh(d, M6, "fig20_v6_fresh")
    if PP6 and COH6: fig_v6_patients(d, PP6, COH6)
    S3_, S4_, S5_, S6_ = (_load(r3, "statistics.json"), _load(r4, "statistics.json"), _load(r5, "statistics.json"), _load(res.parent / "results_v6", "statistics.json"))
    if S3_ and S4_ and S5_: fig_headline(d, S3_, S4_, S5_, S6_)
    return d
