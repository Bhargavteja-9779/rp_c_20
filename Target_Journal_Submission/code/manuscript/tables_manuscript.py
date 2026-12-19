"""Compact manuscript tables, built from the result files only. Each builder returns (header, rows, column_widths_in_inches)."""
import numpy as np

MODES = ["annotation", "xqrs", "pantompkins1985", "hamilton2002", "elgendi2010", "rodrigues2021"]
MODE_H = {"annotation": "Annotation", "xqrs": "XQRS", "pantompkins1985": "Pan–Tompkins", "hamilton2002": "Hamilton", "elgendi2010": "Elgendi*", "rodrigues2021": "Rodrigues*"}
DB_H = {"ds2": "MIT-BIH DS2", "svdb": "SVDB", "incartdb": "INCART"}
METH = {"cnn:base": "CNN, standard", "cnn:JX+T": "CNN, DAT", "resnet:base": "ResNet, standard", "resnet:JX+T": "ResNet, DAT", "tiny:base": "TinyDS, standard", "tiny:JX+T": "TinyDS, DAT",
        "lgbm:base": "LightGBM, standard", "lgbm:JX": "LightGBM, J+X", "logreg:base": "Logistic reg., standard", "logreg:JX": "Logistic reg., J+X"}
f3 = lambda x: f"{x:.3f}"
def pfmt(p): return "–" if p is None else ("<0.001" if p < 0.001 else f"{p:.3f}")

def data(ctx, sub):
    c = ctx.A["composition"]; names = {"train": "MIT-BIH DS1 train", "val": "MIT-BIH DS1 validation", "ds2": "MIT-BIH DS2 (primary)", "ds2_with_202": "MIT-BIH DS2 incl. rec. 202", "svdb": "SVDB (first 10 min)", "incartdb": "INCART (first 10 min)"}
    rows = [[names[k], v["n_records"], f"{v['hours']:.1f}"] + [f"{n:,}" for n in v["beats_NSVFQ"]] for k, v in c.items()]
    return ["Set", "Records", "Hours", "N", "S", "V", "F", "Q (ignored)"], rows, [1.8, 0.6, 0.5, 0.7, 0.6, 0.6, 0.5, 0.8]

def detectors(ctx, sub):
    rows = []; D = ctx.A["detectors"]
    for key, nm in [("mitdb:ds1", "DS1"), ("mitdb:ds2", "DS2"), ("svdb:None", "SVDB"), ("incartdb:None", "INCART")]:
        for d in ["xqrs", "pantompkins1985", "hamilton2002", "elgendi2010", "rodrigues2021"]:
            v = D[key][d]; o = v["offset_by_class"]
            fm = lambda c: f"{o[c]['mean_samples']:+.1f} ± {o[c]['sd_samples']:.1f}" if o[c]["n"] else "–"
            rows.append([nm, MODE_H[d], f"{v['sensitivity']:.3f}", f"{v['ppv']:.3f}", fm("N"), fm("S"), fm("V")])
    return ["Set", "Detector", "Se", "+P", "Offset N (samples)", "Offset S", "Offset V"], rows, [0.7, 1.0, 0.5, 0.5, 1.2, 1.2, 1.2]

def main_f1(ctx, sub):
    rows = []
    for db in ["ds2", "svdb", "incartdb"]:
        for m, lab in METH.items():
            if m not in ctx.M.get(db, {}): continue
            r = [DB_H[db] if m == "cnn:base" else "", lab]
            for mode in MODES:
                e = ctx.M[db][m].get(mode); r.append(f3(e["f1_sv_mean"]) if e else "–")
            rows.append(r)
    return ["Database", "Model"] + [MODE_H[m] for m in MODES], rows, [0.8, 1.3] + [0.72] * 6

def c2_cnn(ctx, sub):
    rows = []
    for db in ["ds2", "svdb", "incartdb"]:
        for mode in MODES:
            h = [s for s in ctx.S if s["ctype"] == ("C2_DAT_vs_standard_annotation" if mode == "annotation" else "C2_DAT_vs_standard") and s["db"] == db and s["tag"] == "cnn" and s["A"].endswith("@" + mode)]
            if not h: continue
            s = h[0]; rows.append([DB_H[db] if mode == "annotation" else "", MODE_H[mode], f3(s["point_b"]), f3(s["point_a"]), f"{s['estimate']:+.3f}", f"[{s['ci_lo']:+.3f}, {s['ci_hi']:+.3f}]", pfmt(s.get("p_holm")), pfmt(s.get("wilcoxon_p_holm")),
                                  "–" if s.get("rank_biserial") is None else f"{s['rank_biserial']:+.2f}"])
    return ["Database", "Mode", "Standard", "DAT", "Δ F1_{SV}", "95% CI", "p_{Holm}", "Wilcoxon p_{Holm}", "r_{rb}"], rows, [0.9, 0.9, 0.65, 0.55, 0.65, 1.1, 0.6, 0.8, 0.5]

def ablation(ctx, sub):
    order = [("cnn:base", "Standard"), ("cnn:base+T", "T only"), ("cnn:J+T", "J + T (no X)"), ("cnn:X+T", "X + T (no J)"), ("cnn:JX", "J + X (no T)"), ("cnn:JX+T", "DAT (J + X + T)"),
             ("cnn:U+T", "U: uniform jitter + X + T"), ("cnn:CA+T", "CA: canonical alignment (+ T)"), ("cnn:DIL+T", "DIL: direct detector-output learning (+ T)")]
    rows = []
    for key, lab in order:
        r = [lab]
        for db in ["ds2", "svdb", "incartdb"]:
            v = [ctx.M.get(db, {}).get(key, {}).get(m, {}).get("f1_sv_mean") for m in MODES[1:]]; v = [x for x in v if x is not None]
            r += [f3(np.mean(v)) if v else "–", f"{min(v):.3f}–{max(v):.3f}" if v else "–"]
        rows.append(r)
    return ["Variant", "DS2 mean", "range", "SVDB mean", "range", "INCART mean", "range"], rows, [2.4, 0.65, 0.95, 0.65, 0.95, 0.7, 0.95]

def efficiency(ctx, sub):
    rows = []
    for k, lab in [("cnn_out4", "CNN"), ("cnn_out5", "CNN + X"), ("resnet_out4", "ResNet"), ("resnet_out5", "ResNet + X"), ("tiny_out4", "TinyDS"), ("tiny_out5", "TinyDS + X")]:
        v = ctx.E["models"][k]; rows.append([lab, f"{v['params']:,}", f"{v['flops_per_window'] / 1e6:.2f}", f"{v['size_kb']:.0f}", f"{v['latency_ms_batch1']:.2f}", f"{v['throughput_beats_per_s_batch1024']:,.0f}"])
    rows.append(["LightGBM", "–", "–", "–", "–", f"{ctx.E['models']['lgbm']['throughput_beats_per_s_batch1024']:,.0f}"])
    return ["Model", "Parameters", "MFLOPs / window", "Size (kB)", "Latency, 1 beat (ms)", "Throughput (beats/s)"], rows, [1.2, 0.9, 1.0, 0.8, 1.2, 1.2]

def noise(ctx, sub):
    D = ctx.D; rows = [["clean", "–", f3(D["noise_clean_base"]), f3(D["noise_clean_dat"]), f"{D['noise_clean_dat'] - D['noise_clean_base']:+.3f}"]]
    for kind, nm in (("em", "electrode motion"), ("ma", "muscle artefact")):
        for snr in (24, 12, 6, 0):
            rows.append([nm if snr == 24 else "", f"{snr} dB", f3(D[f"noise_{kind}_{snr}_base"]), f3(D[f"noise_{kind}_{snr}_dat"]), f"{D[f'noise_diff_{kind}_{snr}']:+.3f}"])
    return ["Noise type", "SNR", "CNN, standard", "CNN, DAT", "Δ (DAT − standard)"], rows, [1.4, 0.7, 1.2, 1.2, 1.4]

def c2_components(ctx, sub):
    """Post-hoc: DAT minus standard, separately for F1 of class V and class S (CNN and LightGBM), with Holm significance flag."""
    rows = []
    def cell(ct, db, tag, mode):
        h = [x for x in ctx.S if x["ctype"] == ct and x["db"] == db and x["tag"] == tag and x["A"].split("@")[1] == mode]
        if not h: return "–"
        x = h[0]; return f"{x['estimate']:+.3f}{'*' if x['p_holm'] < 0.05 else ''}"
    for db in ["ds2", "svdb", "incartdb"]:
        for mode in MODES[1:]:
            rows.append([DB_H[db] if mode == "xqrs" else "", MODE_H[mode], cell("P2_C2_F1V", db, "cnn", mode), cell("P2_C2_F1S", db, "cnn", mode), cell("P2_C2_F1V", db, "lgbm", mode), cell("P2_C2_F1S", db, "lgbm", mode)])
    return ["Database", "Detector", "CNN: Δ F1_{V}", "CNN: Δ F1_{S}", "LightGBM: Δ F1_{V}", "LightGBM: Δ F1_{S}"], rows, [1.0, 1.0, 1.0, 1.0, 1.2, 1.2]

def v1v2(ctx, sub):
    """CNN end-to-end F1_SV in the pre-registered analysis (v1) and the post-hoc stronger-regularisation re-run (v2)."""
    rows = []; M2 = ctx.v2.M or {}
    for db in ["ds2", "svdb", "incartdb"]:
        for mode in MODES:
            g = lambda M, m: (f3(M[db][m][mode]["f1_sv_mean"]) if M and db in M and m in M[db] and mode in M[db][m] else "–")
            rows.append([DB_H[db] if mode == "annotation" else "", MODE_H[mode], g(ctx.M, "cnn:base"), g(ctx.M, "cnn:JX+T"), g(M2, "cnn:base"), g(M2, "cnn:JX+T"), g(ctx.M, "lgbm:base"), g(ctx.M, "lgbm:JX")])
    return ["Database", "Mode", "v1 standard", "v1 DAT", "v2 standard", "v2 DAT", "LightGBM standard", "LightGBM J+X"], rows, [1.0, 0.9, 0.7, 0.7, 0.7, 0.7, 0.8, 0.8]

def v3main(ctx, sub):
    """End-to-end F1_SV of the record-relative method (addendum v3) next to the standard and DAT models (CNN: v2 recipe, five seeds; LightGBM: v1)."""
    M3 = ctx.v3.M or {}; cols = [("v2:cnn:base", "CNN standard"), ("v2:cnn:JX+T", "CNN DAT"), ("v3:cnn:ROCTM", "CNN ROC+TM"), ("v3:cnn:RJXTM", "CNN ROC+TM+J+X"),
                                 ("v1:lgbm:base", "LGBM standard"), ("v1:lgbm:JX", "LGBM DAT (J+X)"), ("v3:lgbm:ROCTM", "LGBM ROC+TM"), ("v3:lgbm:RJXTM", "LGBM ROC+TM+J+X")]
    rows = []
    for db in ["ds2", "svdb", "incartdb"]:
        for mode in MODES:
            r = [DB_H[db] if mode == "annotation" else "", MODE_H[mode]]
            for key, _ in cols:
                e = M3.get(db, {}).get(key, {}).get(mode); r.append(f3(e["f1_sv_mean"]) if e else "–")
            rows.append(r)
    return ["Database", "Mode"] + [c[1] for c in cols], rows, [0.62, 0.78] + [0.63] * 8

def v3cv(ctx, sub):
    """DS1-only development study (4-fold record-grouped CV): F1_SV pooled over folds, by evaluation mode (the unseen detectors are not used)."""
    arms = [("base", "–"), ("JX", "J, X"), ("ROC", "ROC"), ("TM", "TM"), ("ROCTM", "ROC, TM"), ("TMX", "TM, X"), ("JXTM", "J, X, TM"), ("RJX", "ROC, J, X"), ("RJXTM", "ROC, TM, J, X")]
    L, C = ctx.v3.CVL["results"], (ctx.v3.CVC or {}).get("results", {}); md = ["annotation", "xqrs", "pantompkins1985", "hamilton2002"]; rows = []
    for a, comp in arms:
        r = L[a]; rows.append(["LightGBM", a, comp, f3(r["cv_score"])] + [f3(r[m]["f1_sv"]) for m in md])
    for a, comp in (("base", "–"), ("ROCTM", "ROC, TM")):
        if a in C: r = C[a]; rows.append(["CNN", a, comp, f3(r["cv_score"])] + [f3(r[m]["f1_sv"]) for m in md])
    return ["Model", "Arm", "Components", "CV score"] + [MODE_H[m] for m in md], rows, [0.8, 0.8, 1.2, 0.8] + [0.8] * 4

def v3hyp(ctx, sub):
    """Outcome of the pre-declared hypotheses of the addendum, computed from the statistics file with the declared criteria."""
    D = ctx.D; ok = lambda b: "supported" if b else "not supported"; g = lambda k: D[f"v3_{k}"]
    def cell(n): return f"{g(n + '_pos'):.0f}/{g(n + '_n'):.0f} positive; {g(n + '_sigpos'):.0f} significant" + (f"; {g(n + '_signeg'):.0f} significantly negative" if g(n + "_signeg") else "")
    rows = [["H7", "LightGBM ROC+TM > LightGBM DAT (J+X)", "≥ 10/15 positive and ≥ 5/15 significant", cell("h7"), ok(g("h7_pos") >= 10 and g("h7_sigpos") >= 5)],
            ["H7b", "LightGBM ROC+TM > LightGBM standard", "same", cell("h7b"), ok(g("h7b_pos") >= 10 and g("h7b_sigpos") >= 5)],
            ["H8", "annotation-centred F1_SV of LightGBM ROC+TM > standard", "positive in ≥ 2/3 databases, ≥ 1 significant", cell("h8"), ok(g("h8_pos") >= 2 and g("h8_sigpos") >= 1)],
            ["H10", "CNN ROC+TM > CNN standard (v2 recipe)", "≥ 10/15 positive and ≥ 5/15 significant", cell("h10"), ok(g("h10_pos") >= 10 and g("h10_sigpos") >= 5)],
            ["H10b", "CNN ROC+TM > CNN DAT (secondary)", "same", cell("h10b"), ok(g("h10b_pos") >= 10 and g("h10b_sigpos") >= 5)],
            ["H11a", "removing TM from LightGBM ROC+TM lowers F1_SV", "≥ 10/15 positive", cell("h11_roc"), ok(g("h11_roc_pos") >= 10)],
            ["H11b", "removing ROC from LightGBM ROC+TM lowers F1_SV", "≥ 10/15 positive", cell("h11_tm"), ok(g("h11_tm_pos") >= 10)]]
    return ["", "Hypothesis", "Declared criterion", "Result (15 cells)", "Verdict"], rows, [0.45, 2.0, 1.6, 1.7, 0.75]

def v4hyp(ctx, sub):
    """Outcome of the hypotheses declared in addendum v4 (H12, H13, H14), computed from the statistics files with the declared criteria."""
    D = ctx.D; ok = lambda b: "supported" if b else "not supported"; g = lambda k: D[f"v4_{k}"]
    def cell(n): return f"{g(n + '_pos'):.0f}/{g(n + '_n'):.0f} positive; {g(n + '_sigpos'):.0f} significant" + (f"; {g(n + '_signeg'):.0f} significantly negative" if g(n + "_signeg") else "")
    crit = "≥ 10/15 positive and ≥ 5/15 significant"
    rows = [["H12a", "CNN ROC+TM, online (causal) > CNN standard", crit, cell("h12a"), ok(g("h12a_pos") >= 10 and g("h12a_sigpos") >= 5)],
            ["H12b", "LightGBM ROC+TM, online (causal) > LightGBM standard", crit, cell("h12b"), ok(g("h12b_pos") >= 10 and g("h12b_sigpos") >= 5)],
            ["H13", "TinyDS ROC+TM > TinyDS standard (v1)", crit, cell("h13_tiny"), ok(g("h13_tiny_pos") >= 10 and g("h13_tiny_sigpos") >= 5)],
            ["H13", "ResNet-1D ROC+TM > ResNet-1D standard (v1)", crit, cell("h13_resnet"), ok(g("h13_resnet_pos") >= 10 and g("h13_resnet_sigpos") >= 5)],
            ["H14", "indicator z predicts the loss of the standard LightGBM (Spearman ρ > 0, 95 % interval excluding 0)", "≥ 2 of 3 databases", f"{D['v4_h14_ok_lgbm_std']:.0f}/3 databases", ok(D["v4_h14_ok_lgbm_std"] >= 2)],
            ["H12c", "online vs offline ROC+TM (descriptive)", "none declared", f"CNN {g('h12c_cnn_mean'):+.3f}, LightGBM {g('h12c_lgbm_mean'):+.3f} (mean difference over 15 cells)", "–"]]
    return ["", "Hypothesis", "Declared criterion", "Result", "Verdict"], rows, [0.5, 2.1, 1.4, 1.9, 0.75]

def v4arch(ctx, sub):
    """End-to-end F1_SV of ResNet-1D and TinyDS: pre-registered standard and DAT models (v1) next to ROC+TM (addendum v4; v1 recipe, five seeds)."""
    M4 = ctx.v4.M or {}; cols = [("v1:tiny:base", "TinyDS standard"), ("v1:tiny:JX+T", "TinyDS DAT"), ("v4:tiny:ROCTM", "TinyDS ROC+TM"), ("v1:resnet:base", "ResNet standard"), ("v1:resnet:JX+T", "ResNet DAT"), ("v4:resnet:ROCTM", "ResNet ROC+TM")]
    rows = []
    for db in ["ds2", "svdb", "incartdb"]:
        for mode in MODES:
            r = [DB_H[db] if mode == "annotation" else "", MODE_H[mode]]
            for key, _ in cols:
                e = M4.get(db, {}).get(key, {}).get(mode); r.append(f3(e["f1_sv_mean"]) if e else "–")
            rows.append(r)
    return ["Database", "Mode"] + [c[1] for c in cols], rows, [0.7, 0.85] + [0.8] * 6

def v4ind(ctx, sub):
    """H14: Spearman correlation between a label-free per-record indicator and the detector-induced loss (seen detectors pooled), per database; 95 % record-cluster bootstrap intervals."""
    LI = ctx.v4.LI; rows = []
    for mn in ("LightGBM standard (v1)", "CNN standard (v2)", "LightGBM ROC+TM (v3)", "CNN ROC+TM (v3)"):
        for ds, lab in (("seen", "z (declared)"), ("sd_posthoc_seen", "scatter (post hoc)")):
            e = LI["models"][mn][ds]; rows.append([mn if ds == "seen" else "", lab] + [f"{e[db]['rho']:+.2f} [{e[db]['ci95'][0]:+.2f}, {e[db]['ci95'][1]:+.2f}]" for db in ("ds2", "svdb", "incartdb")])
    return ["Model", "Indicator", "MIT-BIH DS2", "SVDB", "INCART"], rows, [1.5, 1.2, 1.3, 1.3, 1.3]

def hypsum(ctx, sub):
    """One-page overview of all hypotheses of the three protocols (H1-H6 pre-registered; H7-H11 addendum v3; H12-H14 addendum v4; H15-H16 addendum v5) with their verdicts; H7-H16 are computed from the statistics files with the declared criteria."""
    D = ctx.D; ok = lambda b: "supported" if b else "not supported"; g3 = lambda k: D[f"v3_{k}"]; g4 = lambda k: D[f"v4_{k}"]
    two = lambda a, b: g3(a) >= 10 and g3(b) >= 5
    rows = [["H1", "pre-registered", "detector-in-the-loop F1_SV of the standard CNN is lower than annotation-centred with every detector (gap > 0.02)", "not supported (only the weak Elgendi detector costs significantly)"],
            ["H2a", "pre-registered", "the annotation offset alone discriminates V from N (AUC > 0.60)", "partly (lower interval bound > 0.60 on INCART only)"],
            ["H2b", "pre-registered", "the CNN relies on the annotation alignment (Se_V falls when re-aligned)", "not supported"],
            ["H3", "pre-registered", "DAT beats the standard CNN with every detector on every database", "not supported for the CNN; DAT helps LightGBM and logistic regression with Pan–Tompkins and Hamilton"],
            ["H4", "pre-registered", "removing any DAT component lowers F1_SV", "supported only for the jitter J"],
            ["H5", "pre-registered", "DAT degrades more slowly with noise", "not supported (electrode motion), weak (muscle artefact)"],
            ["H6", "pre-registered", "the DAT advantage persists on external databases and for an unseen detector", "partly"],
            ["H7", "addendum v3", "LightGBM ROC+TM beats LightGBM DAT", ok(two("h7_pos", "h7_sigpos"))],
            ["H7b", "addendum v3", "LightGBM ROC+TM beats LightGBM standard", ok(two("h7b_pos", "h7b_sigpos")) + " (none significant on DS2)"],
            ["H8", "addendum v3", "ROC+TM also improves the annotation-centred F1_SV of LightGBM", ok(g3("h8_pos") >= 2 and g3("h8_sigpos") >= 1) + " (one significant database)"],
            ["H10", "addendum v3", "CNN ROC+TM beats the standard CNN", ok(two("h10_pos", "h10_sigpos"))],
            ["H11", "addendum v3", "removing ROC or TM from LightGBM ROC+TM lowers F1_SV", ok(g3("h11_roc_pos") >= 10 and g3("h11_tm_pos") >= 10)],
            ["H12", "addendum v4", "ROC+TM keeps its gain with causal (online) estimation (CNN, LightGBM)", ok(g4("h12a_pos") >= 10 and g4("h12a_sigpos") >= 5 and g4("h12b_pos") >= 10 and g4("h12b_sigpos") >= 5)],
            ["H13", "addendum v4", "ROC+TM beats the standard model for ResNet-1D and TinyDS", ok(g4("h13_tiny_pos") >= 10 and g4("h13_tiny_sigpos") >= 5 and g4("h13_resnet_pos") >= 10 and g4("h13_resnet_sigpos") >= 5)],
            ["H14", "addendum v4", "a label-free offset indicator predicts the detector-induced loss of the standard LightGBM", ok(D["v4_h14_ok_lgbm_std"] >= 2) + " (moderate correlations)"]]
    if "v5_h15a_pos" in D:
        g5 = lambda k: D[f"v5_{k}"]
        rows += [["H15", "addendum v5", "on a database no earlier analysis had used (LTDB), ROC+TM beats the standard model (CNN, LightGBM, TinyDS, ResNet-1D; F1_V, 4 of 5 detectors each)", ok(all(g5(k) >= 4 for k in ("h15a_pos", "h15b_pos", "h15d_tiny_pos", "h15d_resnet_pos")))],
                 ["H15c", "addendum v5", "on LTDB, LightGBM ROC+TM+J+X beats LightGBM DAT (4 of 5 detectors)", ok(g5("h15c_pos") >= 4)],
                 ["H16", "addendum v5", "the self-check (refer the 20 % least reliable segments) raises F1 of the segments kept: standard LightGBM and CNN on the three test databases (≥ 6/9 cells, ≥ 3 with interval above 0) and on LTDB (≥ 2/3 detectors)", ok(g5("h16_a_met") and g5("h16_b_met") and g5("h16_c_met"))]]
    if "ic_h17a_met" in D:
        ok2 = lambda b: "supported" if b else "not supported"; gi = lambda k: D[f"ic_{k}"]
        rows += [["H17", "addendum v6", "on twelve patients of a chest-worn patch (Icentia11k), ROC+TM beats the standard model (CNN, LightGBM, TinyDS, ResNet-1D; F1_V, 4 of 5 detectors each); strict reading: also ≥ 3 intervals above 0", ok2(all(gi(k) >= 4 for k in ("cnn_pos", "lgbm_pos", "tiny_pos", "resnet_pos"))) + " in direction; strict reading met for " + (", ".join(n for n, k in (("CNN", "a"), ("LightGBM", "b"), ("TinyDS", "d_tiny"), ("ResNet-1D", "d_resnet")) if D.get(f"ic_h17{k}_strict")) or "none")],
                 ["H17c", "addendum v6", "on the patch, LightGBM ROC+TM+J+X beats LightGBM DAT (4 of 5 detectors)", ok2(gi("rjxtm_pos") >= 4) + f" ({gi('rjxtm_cipos'):.0f} intervals above 0)"],
                 ["H18", "addendum v6", "on the patch, the self-check raises F1_V of the segments kept (standard LightGBM and CNN, ≥ 2 of 3 seen detectors) and so does the classifier's own confidence (standard LightGBM)", ok2(D["ic_h18a_met"] and D["ic_h18b_met"])]]
    return ["", "Source", "Hypothesis (abbreviated)", "Verdict"], rows, [0.45, 0.95, 3.2, 2.0]

def v5hyp(ctx, sub):
    """Outcome of each hypothesis declared in addendum v5 with the declared criterion (all numbers from the statistics / referral files)."""
    D = ctx.D; ok = lambda b: "supported" if b else "not supported"; g = lambda k: D[f"v5_{k}"]; f0 = lambda v: f"{v:.0f}"
    cell = lambda nm: f"{f0(g(nm + '_pos'))}/5 positive; {f0(g(nm + '_cipos'))} with interval above 0"
    rows = [["H15a", "CNN ROC+TM > standard CNN (F1_V, LTDB)", "≥ 4 of 5 detectors", cell("h15a"), ok(g("h15a_pos") >= 4)],
            ["H15b", "LightGBM ROC+TM > standard LightGBM", "≥ 4 of 5", cell("h15b"), ok(g("h15b_pos") >= 4)],
            ["H15c", "LightGBM ROC+TM+J+X > LightGBM DAT", "≥ 4 of 5", cell("h15c"), ok(g("h15c_pos") >= 4)],
            ["H15d", "TinyDS ROC+TM > TinyDS standard", "≥ 4 of 5", cell("h15d_tiny"), ok(g("h15d_tiny_pos") >= 4)],
            ["H15d", "ResNet-1D ROC+TM > ResNet-1D standard", "≥ 4 of 5", cell("h15d_resnet"), ok(g("h15d_resnet_pos") >= 4)],
            ["H16a", "self-check (20 % referred) raises F1_SV of the standard LightGBM, 3 databases × 3 seen detectors", "≥ 6/9 cells positive and ≥ 3 with interval above 0", f"{f0(g('h16_lgbm_std_pos'))}/9 positive; {f0(g('h16_lgbm_std_cipos'))} with interval above 0", ok(g("h16_a_met"))],
            ["H16b", "same, standard CNN", "same", f"{f0(g('h16_cnn_std_pos'))}/9 positive; {f0(g('h16_cnn_std_cipos'))} with interval above 0", ok(g("h16_b_met"))],
            ["H16c", "same on LTDB (F1_V), standard LightGBM and standard CNN", "≥ 2 of 3 seen detectors for each", f"LightGBM {f0(g('h16_lgbm_std_lt_pos'))}/3, CNN {f0(g('h16_cnn_std_lt_pos'))}/3 positive", ok(g("h16_c_met"))]]
    return ["", "Hypothesis", "Declared criterion", "Result", "Verdict"], rows, [0.45, 2.1, 1.3, 2.0, 0.75]

def v5fresh(ctx, sub):
    """F1_V on the fresh database for every detector and every arm (mean of five seeds)."""
    M = ctx.v5.M; arms = [("lgbm:base", "LightGBM standard"), ("lgbm:JX", "LightGBM DAT"), ("lgbm:ROCTM", "LightGBM ROC+TM"), ("lgbm:RJXTM", "LightGBM ROC+TM+J+X"), ("cnn:base", "CNN standard"), ("cnn:JX+T", "CNN DAT"), ("cnn:ROCTM", "CNN ROC+TM"), ("cnn:RJXTM", "CNN ROC+TM+J+X")]
    names = {"annotation": "Annotation", "xqrs": "XQRS", "pantompkins1985": "Pan–Tompkins", "hamilton2002": "Hamilton", "elgendi2010": "Elgendi*", "rodrigues2021": "Rodrigues*"}
    rows = [[names[m]] + [f"{M[f'{a}|{m}']['f1_V']:.3f}" for a, _ in arms] for m in names]
    return ["Mode"] + [n.replace(" ", "\n", 1) if False else n for _, n in arms], rows, [0.85] + [0.7] * 8

def v5arch(ctx, sub):
    M = ctx.v5.M; arms = [("tiny:base", "TinyDS standard"), ("tiny:JX+T", "TinyDS DAT"), ("tiny:ROCTM", "TinyDS ROC+TM"), ("resnet:base", "ResNet standard"), ("resnet:JX+T", "ResNet DAT"), ("resnet:ROCTM", "ResNet ROC+TM")]
    names = {"annotation": "Annotation", "xqrs": "XQRS", "pantompkins1985": "Pan–Tompkins", "hamilton2002": "Hamilton", "elgendi2010": "Elgendi*", "rodrigues2021": "Rodrigues*"}
    rows = [[names[m]] + [f"{M[f'{a}|{m}']['f1_V']:.3f}" for a, _ in arms] for m in names]
    return ["Mode"] + [n for _, n in arms], rows, [0.9] + [0.85] * 6

def v5ref(ctx, sub):
    """Change in F1 when 20 % of the segments are referred (declared score C), per database and seen detector."""
    R = ctx.v5.REF["cells"]; arms = [("lgbm:base", "LightGBM standard"), ("cnn:base", "CNN standard"), ("lgbm:ROCTM", "LightGBM ROC+TM"), ("cnn:ROCTM", "CNN ROC+TM")]
    dbn = {"ds2": "MIT-BIH DS2", "svdb": "SVDB", "incartdb": "INCART", "ltdb": "LTDB (new; F1_V)"}; dn = {"xqrs": "XQRS", "pantompkins1985": "Pan–Tompkins", "hamilton2002": "Hamilton"}; rows = []
    for db in dbn:
        for d in dn:
            c = R[db][d]; rows.append([dbn[db] if d == "xqrs" else "", dn[d], f"{c['f1_all']['lgbm:base']:.3f}"] + [f"{c['q']['0.2'][a]['delta']:+.3f} [{c['q']['0.2'][a]['ci'][0]:+.3f}, {c['q']['0.2'][a]['ci'][1]:+.3f}]" for a, _ in arms])
    return ["Database", "Detector", "F1 all (LightGBM std.)"] + [n for _, n in arms], rows, [0.95, 0.85, 0.7, 1.05, 1.05, 1.05, 1.05]

def v5bl(ctx, sub):
    """Post-hoc comparison of three referral triggers at the 20 % operating point (point estimates; seen detectors; standard LightGBM and CNN)."""
    B = ctx.v5.BL["cells"]; dbn = {"ds2": "MIT-BIH DS2", "svdb": "SVDB", "incartdb": "INCART", "ltdb": "LTDB (F1_V)"}; dn = {"xqrs": "XQRS", "pantompkins1985": "Pan–Tompkins", "hamilton2002": "Hamilton"}; rows = []
    for db in dbn:
        for d in dn:
            rows.append([dbn[db] if d == "xqrs" else "", dn[d]] + [f"{B[db][d][sc][arm]:+.3f}" for arm in ("lgbm:base", "cnn:base") for sc in ("C", "confidence", "noise")])
    D = ctx.D; rows.append(["Mean (12 cells)", ""] + [f"{D[f'v5_bl_{nm}_{tg}_mean']:+.3f}" for nm in ("lgbm", "cnn") for tg in ("c", "conf", "noise")])
    rows.append(["Cells above 0", ""] + [f"{D[f'v5_bl_{nm}_{tg}_pos']:.0f}/12" for nm in ("lgbm", "cnn") for tg in ("c", "conf", "noise")])
    return ["Database", "Detector", "LightGBM C", "LightGBM confidence", "LightGBM noise", "CNN C", "CNN confidence", "CNN noise"], rows, [0.95, 0.9, 0.7, 0.8, 0.7, 0.7, 0.8, 0.7]

def q1(ctx, sub):
    """Main-text Table 1: what a real beat finder costs the two standard (pre-registered) models; F1_SV by evaluation mode."""
    rows = []
    for db in ["ds2", "svdb", "incartdb"]:
        for m, lab in (("cnn:base", "CNN, standard"), ("lgbm:base", "LightGBM, standard")):
            r = [DB_H[db] if m == "cnn:base" else "", lab]
            for mode in MODES:
                e = ctx.M[db][m].get(mode); r.append(f3(e["f1_sv_mean"]) if e else "–")
            rows.append(r)
    return ["Database", "Model"] + [MODE_H[m] for m in MODES], rows, [0.9, 1.35] + [0.7] * 6

def claims(ctx, sub):
    """Main-text Table 2: the declared claims on which the paper rests, with the verdict computed from the statistics files (verdicts from hypsum) and the cell counts."""
    D = ctx.D; V = {r[0]: r[3] for r in hypsum(ctx, sub)[1]}; c = lambda k: f"{D[k]:.0f}"
    cap = lambda t: t[0].upper() + t[1:]
    rows = [["H1", "With every detector the end-to-end F1_{SV} of the standard CNN is more than 0.02 below its annotation-centred value", cap(V["H1"]),
             f"3 competent detectors: {c('c1_cnn_seen_n_sig')} of {c('c1_cnn_seen_n')} losses significant (largest {D['c1_cnn_seen_max_est']:+.3f})"],
            ["H3", "Detector-aware training (DAT) beats the standard CNN with every detector on every database", cap(V["H3"]), f"{c('c2_cnn_n_positive')} of {c('c2_cnn_n_total')} cells positive, {c('c2_cnn_n_sig')} significant"],
            ["H7b", "LightGBM with record-relative input (ROC+TM) beats the standard LightGBM", cap(V["H7b"]), f"{c('v3_h7b_pos')} of {c('v3_h7b_n')} cells positive, {c('v3_h7b_sigpos')} significant, {c('v3_h7b_signeg')} significantly lower"],
            ["H10", "CNN with ROC+TM beats the standard CNN", cap(V["H10"]), f"{c('v3_h10_pos')} of {c('v3_h10_n')} cells positive, {c('v3_h10_sigpos')} significant, {c('v3_h10_signeg')} significantly lower"],
            ["H7", "LightGBM with ROC+TM beats LightGBM trained with DAT", cap(V["H7"]), f"{c('v3_h7_pos')} of {c('v3_h7_n')} cells positive, {c('v3_h7_sigpos')} significant, {c('v3_h7_signeg')} significantly lower"],
            ["H12", "ROC+TM keeps its gain when estimated from past beats only (CNN, LightGBM)", cap(V["H12"]), f"CNN {c('v4_h12a_pos')} of {c('v4_h12a_n')}, LightGBM {c('v4_h12b_pos')} of {c('v4_h12b_n')} cells positive"],
            ["H13", "ROC+TM beats the standard model for ResNet-1D and TinyDS", cap(V["H13"]), f"ResNet-1D {c('v4_h13_resnet_pos')} of {c('v4_h13_resnet_n')}, TinyDS {c('v4_h13_tiny_pos')} of {c('v4_h13_tiny_n')} cells positive"],
            ["H15", "On a database no earlier step had used (LTDB; F1_{V}; five detectors), ROC+TM beats the standard model of the same architecture (at least 4 of 5)", cap(V["H15"]),
             f"CNN {c('v5_h15a_pos')}, LightGBM {c('v5_h15b_pos')}, TinyDS {c('v5_h15d_tiny_pos')}, ResNet-1D {c('v5_h15d_resnet_pos')} of 5 detectors"],
            ["H16", "Referring the 20 % least reliable minutes, scored from the QRS detector, raises the F1 of the minutes kept (standard LightGBM and CNN)", cap(V["H16"]),
             f"LightGBM {c('v5_h16_lgbm_std_pos')} and CNN {c('v5_h16_cnn_std_pos')} of 9 cells positive (6 needed); fresh database met ({c('v5_h16_lgbm_std_lt_pos')} and {c('v5_h16_cnn_std_lt_pos')} of 3)"]]
    if "ic_h17a_met" in D:
        rows += [["H17", "On twelve patients of a chest-worn patch (F1_{V}; five detectors), ROC+TM beats the standard model of the same architecture (at least 4 of 5)", cap(V["H17"]),
                  f"CNN {c('ic_cnn_pos')}, LightGBM {c('ic_lgbm_pos')}, TinyDS {c('ic_tiny_pos')}, ResNet-1D {c('ic_resnet_pos')} of 5 detectors; only {c('head_ic_cipos')} of {c('head_ic_n')} intervals above 0; gains carried by a few patients"],
                 ["H18", "On the patch, the self-check (standard LightGBM and CNN) and the classifier's own confidence (standard LightGBM) raise the F1 of the minutes kept", cap(V["H18"]),
                  f"self-check: LightGBM {c('ic_h18a_lgbm_pos')} and CNN {c('ic_h18a_cnn_pos')} of 3 detectors; confidence, LightGBM: {c('ic_h18b_lgbm_pos')} of 3 ({D['ic_h18b_lgbm_mean']:+.3f} on average)"]]
    return ["", "Claim declared before the result existed", "Verdict", "Evidence"], rows, [0.4, 2.6, 1.15, 2.3]

def selfcheck(ctx, sub):
    """Main-text Table 3: the self-check and the two reference triggers at the 20 % operating point (cells = database x seen detector)."""
    D = ctx.D; c = lambda k: f"{D[k]:.0f}"
    rows = []
    for nm, lab in (("lgbm", "LightGBM"), ("cnn", "CNN")):
        rows.append([f"{lab}, standard", f"{c(f'v5_h16_{nm}_std_pos')} / 9", c(f"v5_h16_{nm}_std_cipos"), f"{c(f'v5_h16_{nm}_std_lt_pos')} / 3" + (f"; patch {c(f'ic_h18a_{nm}_pos')} / 3 ({D[f'ic_h18a_{nm}_mean']:+.3f}); patch, confidence {c(f'ic_h18b_{nm}_pos')} / 3 ({D[f'ic_h18b_{nm}_mean']:+.3f})" if "ic_h18a_met" in D else ""),
                     f"{c(f'v5_bl_{nm}_c_pos')} / 12 ({D[f'v5_bl_{nm}_c_mean']:+.3f})", f"{c(f'v5_bl_{nm}_conf_pos')} / 12 ({D[f'v5_bl_{nm}_conf_mean']:+.3f})", f"{c(f'v5_bl_{nm}_noise_pos')} / 12 ({D[f'v5_bl_{nm}_noise_mean']:+.3f})"])
    for nm, lab in (("lgbm", "LightGBM"), ("cnn", "CNN")):
        rows.append([f"{lab}, ROC+TM", f"{c(f'v5_h16_{nm}_m_pos')} / 9", c(f"v5_h16_{nm}_m_cipos"), f"{c(f'v5_h16_{nm}_m_lt_pos')} / 3", "–", "–", "–"])
    return ["Model", "Self-check: cells > 0 (test databases)", "Intervals > 0", "Self-check: fresh database (LTDB; wearable patch: self-check, confidence)", "Self-check: cells > 0 (mean change)", "Confidence: cells > 0 (mean change)", "Noise proxy: cells > 0 (mean change)"], rows, [1.1, 0.85, 0.55, 1.45, 0.95, 0.95, 0.95]

TABLES = {"q1": q1, "claims": claims, "selfcheck": selfcheck, "v5bl": v5bl, "hypsum": hypsum, "v5hyp": v5hyp, "v5fresh": v5fresh, "v5arch": v5arch, "v5ref": v5ref, "v4hyp": v4hyp, "v4arch": v4arch, "v4ind": v4ind, "v3main": v3main, "v3cv": v3cv, "v3hyp": v3hyp, "v1v2": v1v2, "c2_components": c2_components, "noise": noise, "data": data, "detectors": detectors, "main_f1": main_f1, "c2_cnn": c2_cnn, "ablation": ablation, "efficiency": efficiency}

# ------------------------------------------------------------------ addendum v6 (wearable chest patch, Icentia11k)
_DET6 = {"annotation": "Annotation", "xqrs": "XQRS", "pantompkins1985": "Pan–Tompkins", "hamilton2002": "Hamilton", "elgendi2010": "Elgendi*", "rodrigues2021": "Rodrigues*"}

def v6fresh(ctx, sub):
    """F1_V on the wearable-patch database for every detector and every arm of LightGBM and the CNN (mean of five seeds)."""
    M = ctx.v6.M; arms = [("lgbm:base", "LightGBM standard"), ("lgbm:JX", "LightGBM DAT"), ("lgbm:ROCTM", "LightGBM ROC+TM"), ("lgbm:RJXTM", "LightGBM ROC+TM+J+X"), ("cnn:base", "CNN standard"), ("cnn:JX+T", "CNN DAT"), ("cnn:ROCTM", "CNN ROC+TM"), ("cnn:RJXTM", "CNN ROC+TM+J+X")]
    rows = [[_DET6[m]] + [f"{M[f'{a}|{m}']['f1_V']:.3f}" for a, _ in arms] for m in _DET6]
    return ["Mode"] + [n for _, n in arms], rows, [0.85] + [0.7] * 8

def v6arch(ctx, sub):
    M = ctx.v6.M; arms = [("tiny:base", "TinyDS standard"), ("tiny:JX+T", "TinyDS DAT"), ("tiny:ROCTM", "TinyDS ROC+TM"), ("resnet:base", "ResNet standard"), ("resnet:JX+T", "ResNet DAT"), ("resnet:ROCTM", "ResNet ROC+TM")]
    rows = [[_DET6[m]] + [f"{M[f'{a}|{m}']['f1_V']:.3f}" for a, _ in arms] for m in _DET6]
    return ["Mode"] + [n for _, n in arms], rows, [0.9] + [0.85] * 6

def v6coh(ctx, sub):
    """The twelve patients: annotated beats in the first hour, share of Q annotations, detections of XQRS and Elgendi, reference offset."""
    C = ctx.v6.COH; rows = []
    for r in C["records"]:
        rows.append([r["record"].replace("_s00", ""), f"{r['N']:,}", f"{r['S']:,}", f"{r['V']:,}", f"{r['q_share']:.2f}", f"{r['n_det']['xqrs']:,}", f"{r['n_det']['elgendi2010']:,}", f"{r['offset_median']:+.0f}"])
    return ["Patient", "N", "S", "V", "Q share", "XQRS detections", "Elgendi* detections", "Median offset (samples)"], rows, [0.8, 0.6, 0.55, 0.55, 0.65, 0.95, 1.0, 1.0]

def v6ref(ctx, sub):
    """Addendum v6: change in F1_V when 20 % of segments are referred (self-check C and the classifier's own confidence), seen detectors, standard LightGBM and CNN, plus ROC+TM models (descriptive)."""
    R = ctx.v6.REF["cells"]["icentia"]; BL = ctx.v6.BL["cells"]["icentia"] if ctx.v6.BL else None; dn = {"xqrs": "XQRS", "pantompkins1985": "Pan–Tompkins", "hamilton2002": "Hamilton"}; rows = []
    for d in dn:
        c = R[d]; q = c["q"]["0.2"]
        rows.append([dn[d], f"{c['f1_all']['lgbm:base']:.3f}"] + [f"{q[a]['delta']:+.3f} [{q[a]['ci'][0]:+.3f}, {q[a]['ci'][1]:+.3f}]" for a in ("lgbm:base", "cnn:base", "lgbm:ROCTM", "cnn:ROCTM")] + ([f"{BL[d]['confidence']['lgbm:base']:+.3f}", f"{BL[d]['confidence']['cnn:base']:+.3f}"] if BL else ["", ""]))
    return ["Detector", "F1_V all (LightGBM std.)", "LightGBM std., C", "CNN std., C", "LightGBM ROC+TM, C", "CNN ROC+TM, C", "LightGBM std., confidence", "CNN std., confidence"], rows, [0.85, 0.75, 1.05, 1.05, 1.05, 1.05, 0.8, 0.8]

def v6pp(ctx, sub):
    """Per-patient direction of the five H17 comparisons: number of patients (with at least 10 V beats) whose F1_V is higher with the record-relative arm, per detector."""
    P = ctx.v6.PP; dn = {k: v for k, v in _DET6.items() if k != "annotation"}; names = {"H17a": "CNN: ROC+TM vs standard", "H17b": "LightGBM: ROC+TM vs standard", "H17c": "LightGBM: ROC+TM+J+X vs DAT", "H17d_tiny": "TinyDS: ROC+TM vs standard", "H17d_resnet": "ResNet-1D: ROC+TM vs standard"}; rows = []
    for h, nm in names.items():
        rows.append([nm] + [f"{P[h]['modes'][m]['n_better']}/{P[h]['modes'][m]['n']}" for m in dn])
    return ["Comparison"] + list(dn.values()), rows, [1.9] + [0.8] * 5

def v6hyp(ctx, sub):
    """Outcome of each hypothesis declared in addendum v6 with the declared criterion (all numbers from the statistics / referral files)."""
    D = ctx.D; ok = lambda b: "supported" if b else "not supported"; g = lambda k: D[f"ic_{k}"]; f0 = lambda v: f"{v:.0f}"
    cell = lambda nm: f"{f0(g(nm + '_pos'))}/5 positive; {f0(g(nm + '_cipos'))} with interval above 0"; strict = lambda k: "yes" if D.get(f"ic_h17{k}_strict") else "no"
    rows = [["H17a", "CNN ROC+TM > standard CNN (F1_V, patch)", "≥ 4 of 5 detectors", cell("cnn"), ok(g("cnn_pos") >= 4), strict("a")],
            ["H17b", "LightGBM ROC+TM > standard LightGBM", "≥ 4 of 5", cell("lgbm"), ok(g("lgbm_pos") >= 4), strict("b")],
            ["H17c", "LightGBM ROC+TM+J+X > LightGBM DAT", "≥ 4 of 5", cell("rjxtm"), ok(g("rjxtm_pos") >= 4), strict("c")],
            ["H17d", "TinyDS ROC+TM > TinyDS standard", "≥ 4 of 5", cell("tiny"), ok(g("tiny_pos") >= 4), strict("d_tiny")],
            ["H17d", "ResNet-1D ROC+TM > ResNet-1D standard", "≥ 4 of 5", cell("resnet"), ok(g("resnet_pos") >= 4), strict("d_resnet")],
            ["H18a", "self-check (20 % referred) raises F1_V of the standard LightGBM and of the standard CNN", "≥ 2 of 3 seen detectors for each", f"LightGBM {f0(g('h18a_lgbm_pos'))}/3 ({f0(g('h18a_lgbm_cipos'))} intervals above 0), CNN {f0(g('h18a_cnn_pos'))}/3 ({f0(g('h18a_cnn_cipos'))})", ok(g("h18a_met")), "–"],
            ["H18b", "the classifier's own confidence raises F1_V of the standard LightGBM", "≥ 2 of 3 seen detectors", f"{f0(g('h18b_lgbm_pos'))}/3 (mean {g('h18b_lgbm_mean'):+.3f}); CNN, descriptive: {f0(g('h18b_cnn_pos'))}/3 ({g('h18b_cnn_mean'):+.3f})", ok(g("h18b_met")), "–"]]
    return ["", "Hypothesis", "Declared criterion", "Result", "Direction criterion", "Strict reading (≥ 3 intervals above 0)"], rows, [0.45, 2.0, 1.1, 2.0, 0.8, 0.8]

TABLES.update({"v6hyp": v6hyp, "v6fresh": v6fresh, "v6arch": v6arch, "v6coh": v6coh, "v6ref": v6ref, "v6pp": v6pp})
