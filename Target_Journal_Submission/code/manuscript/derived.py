"""Derived scalar values used in the manuscript text (computed from the result files only)."""
import numpy as np
SEEN = ["xqrs", "pantompkins1985", "hamilton2002"]
def compute(ctx) -> dict:
    D = {}
    if ctx.N and ctx.M:
        for kind in ("em", "ma"):
            for snr in (24, 12, 6, 0):
                b = np.mean([ctx.N["cnn:base"][f"noise_{kind}_{snr}"][d]["f1_sv"] for d in SEEN]); t = np.mean([ctx.N["cnn:JX+T"][f"noise_{kind}_{snr}"][d]["f1_sv"] for d in SEEN])
                D[f"noise_{kind}_{snr}_base"], D[f"noise_{kind}_{snr}_dat"], D[f"noise_diff_{kind}_{snr}"] = b, t, t - b
            for m, nm in (("cnn:base", "base"), ("cnn:JX+T", "dat")):
                clean = np.mean([ctx.M["ds2"][m][d]["f1_sv_mean"] for d in SEEN]); D[f"noise_clean_{nm}"] = clean
                D[f"noise_drop_{kind}_{nm}"] = clean - D[f"noise_{kind}_0_{nm}"]
    if ctx.S:
        est = [s["estimate"] for s in ctx.S if s["ctype"] in ("C2_DAT_vs_standard", "C2_DAT_vs_standard_annotation") and s["tag"] == "cnn"]
        c1 = [x for x in ctx.S if x["ctype"] == "C1_annotation_minus_detector" and x["tag"] == "cnn:base" and x["B"].split("@")[1] in SEEN]
        D["c1_cnn_seen_max_hi"], D["c1_cnn_seen_max_est"], D["c1_cnn_seen_n"] = max(x["ci_hi"] for x in c1), max(x["estimate"] for x in c1), float(len(c1))
        D["c1_cnn_seen_n_sig"] = float(sum(x["p_holm"] < 0.05 for x in c1))
        cl = [x for x in ctx.S if x["ctype"] == "C1_annotation_minus_detector" and x["tag"] == "lgbm:base" and x["B"].split("@")[1] in ("pantompkins1985", "hamilton2002")]
        D["classical_gap_min"], D["classical_gap_max"], D["classical_gap_n"], D["classical_gap_n_sig"] = min(x["estimate"] for x in cl), max(x["estimate"] for x in cl), float(len(cl)), float(sum(x["p_holm"] < 0.05 for x in cl))
        lr = [ctx.M[db]["logreg:base"]["annotation"]["f1_sv_mean"] - ctx.M[db]["logreg:base"][d]["f1_sv_mean"] for db in ("ds2", "svdb", "incartdb") for d in ("pantompkins1985", "hamilton2002")]
        D["logreg_gap_min"], D["logreg_gap_max"] = min(lr), max(lr)
        for nm in ("V", "S"):
            h = [x for x in ctx.S if x["ctype"] == f"P2_C2_F1{nm}" and x["tag"] == "cnn" and x["A"].split("@")[1] != "annotation"]
            D[f"p2_cnn_{nm}_n"], D[f"p2_cnn_{nm}_pos"], D[f"p2_cnn_{nm}_neg"] = float(len(h)), float(sum(x["estimate"] > 0 for x in h)), float(sum(x["estimate"] < 0 for x in h))
            D[f"p2_cnn_{nm}_sigpos"], D[f"p2_cnn_{nm}_signeg"] = float(sum(x["p_holm"] < 0.05 and x["estimate"] > 0 for x in h)), float(sum(x["p_holm"] < 0.05 and x["estimate"] < 0 for x in h))
            D[f"p2_cnn_{nm}_min"], D[f"p2_cnn_{nm}_max"] = min(x["estimate"] for x in h), max(x["estimate"] for x in h)
        D["c4_minus_T_maxabs"] = max(abs(x["estimate"]) for x in ctx.S if x["ctype"] == "C4_ablation" and x["tag"] == "minus_T")
        D["c2_cnn_n_positive"], D["c2_cnn_n_total"] = float(sum(e > 0 for e in est)), float(len(est))
        sig = [s for s in ctx.S if s["ctype"] in ("C2_DAT_vs_standard", "C2_DAT_vs_standard_annotation") and s["tag"] == "cnn" and s["p_holm"] < 0.05]; D["c2_cnn_n_sig"] = float(len(sig))
    S2 = getattr(ctx.v2, "S", None) if getattr(ctx, "v2", None) else None
    if S2:
        SEEN_ = SEEN
        c1 = [x for x in S2 if x["ctype"] == "C1_annotation_minus_detector" and x["tag"] == "cnn:base" and x["B"].split("@")[1] in SEEN_]
        D["v2_c1_cnn_seen_n"], D["v2_c1_cnn_seen_n_sig"], D["v2_c1_cnn_seen_max_est"], D["v2_c1_cnn_seen_max_hi"] = float(len(c1)), float(sum(x["p_holm"] < 0.05 for x in c1)), max(x["estimate"] for x in c1), max(x["ci_hi"] for x in c1)
        for arch in ("cnn", "tiny"):
            h = [x for x in S2 if x["ctype"] in ("C2_DAT_vs_standard", "C2_DAT_vs_standard_annotation") and x["tag"] == arch]
            D[f"v2_c2_{arch}_n"], D[f"v2_c2_{arch}_pos"], D[f"v2_c2_{arch}_sig"] = float(len(h)), float(sum(x["estimate"] > 0 for x in h)), float(sum(x["p_holm"] < 0.05 and x["estimate"] > 0 for x in h))
        for nm in ("V", "S"):
            h = [x for x in S2 if x["ctype"] == f"P2_C2_F1{nm}" and x["tag"] == "cnn" and x["A"].split("@")[1] != "annotation"]
            D[f"v2_p2_cnn_{nm}_n"], D[f"v2_p2_cnn_{nm}_pos"], D[f"v2_p2_cnn_{nm}_sigpos"], D[f"v2_p2_cnn_{nm}_neg"] = float(len(h)), float(sum(x["estimate"] > 0 for x in h)), float(sum(x["p_holm"] < 0.05 and x["estimate"] > 0 for x in h)), float(sum(x["estimate"] < 0 for x in h))
        for tag in ("U", "CA", "DIL"):
            h = [x for x in S2 if x["ctype"] == "C3_DAT_vs_control" and x["tag"] == tag]
            D[f"v2_c3_{tag}_sigpos"], D[f"v2_c3_{tag}_signeg"], D[f"v2_c3_{tag}_n"] = float(sum(x["p_holm"] < 0.05 and x["estimate"] > 0 for x in h)), float(sum(x["p_holm"] < 0.05 and x["estimate"] < 0 for x in h)), float(len(h))
        for tag in ("minus_J", "minus_X", "minus_T", "T_only"):
            h = [x for x in S2 if x["ctype"] == "C4_ablation" and x["tag"] == tag]; D[f"v2_c4_{tag}_sig"], D[f"v2_c4_{tag}_n"] = float(sum(x["p_holm"] < 0.05 for x in h)), float(len(h))
    if getattr(ctx, "JK", None):
        import collections
        g = collections.defaultdict(list)
        for j in ctx.JK: g[j["name"]].append(j)
        for k, v in g.items():
            D[f"jk_{k}_n"], D[f"jk_{k}_stable"] = float(len(v)), float(sum(x["sign_stable"] for x in v))
            D[f"jk_{k}_min"], D[f"jk_{k}_max"] = min(x["jack_min"] for x in v), max(x["jack_max"] for x in v)
    if getattr(ctx, "CV", None):
        for k, v in ctx.CV.items(): D["cv_" + k.replace(":", "_")] = v["mean_f1_sv"]
        if "cnn:R3_reg" in ctx.CV and "cnn:R0_v1" in ctx.CV: D["cv_cnn_R3_minus_R0"] = ctx.CV["cnn:R3_reg"]["mean_f1_sv"] - ctx.CV["cnn:R0_v1"]["mean_f1_sv"]
        for k, v in ctx.CV.items():
            D["cvse_" + k.replace(":", "_")] = v["annotation"]["se"][0]; D["cvppvV_" + k.replace(":", "_")] = v["annotation"]["ppv"][2]
    SHc = ctx.SH
    if SHc:
        for m, nm in (("cnn:base", "cnn_base"), ("cnn:JX", "cnn_dat")):
            se = np.array(SHc[m]["se"])
            for ci, cn in enumerate("NSVF"): D[f"shift_{nm}_se{cn}_min"], D[f"shift_{nm}_se{cn}_max"] = float(se[:, ci].min()), float(se[:, ci].max())
    if ctx.P and "shift" in ctx.P:
        for m, v in ctx.P["shift"].items():
            se = np.array(v["se"]); nm = m.replace(":", "_")
            for ci, cn in enumerate("NSVF"): D[f"pshift_{nm}_se{cn}_min"], D[f"pshift_{nm}_se{cn}_max"] = float(se[:, ci].min()), float(se[:, ci].max())
    if ctx.M and "ds2_all" in ctx.M:                                                           # sensitivity analysis: DS2 including record 202 (same subject as 201)
        for tag, ms in (("cnn", ("cnn:base", "cnn:JX+T")), ("lgbm", ("lgbm:base", "lgbm:JX"))):
            diffs = [abs(ctx.M["ds2_all"][m][mode]["f1_sv_mean"] - ctx.M["ds2"][m][mode]["f1_sv_mean"]) for m in ms for mode in ("annotation", "xqrs", "pantompkins1985", "hamilton2002", "elgendi2010", "rodrigues2021")]
            D[f"ds2all_maxdiff_{tag}"] = max(diffs)
    SL = getattr(getattr(ctx, "lc", None), "S", None)
    if SL:                                                                                       # post-hoc LightGBM controls: DAT (J+X) minus control, per control
        for ctl in ("U", "CA", "DIL"):
            xs = [x for x in SL if x["tag"] == ctl]
            if not xs: continue
            D[f"lc_{ctl}_n"] = float(len(xs)); D[f"lc_{ctl}_pos"] = float(sum(x["estimate"] > 0 for x in xs)); D[f"lc_{ctl}_sigpos"] = float(sum(x["estimate"] > 0 and x["p_holm"] < 0.05 for x in xs))
            D[f"lc_{ctl}_signeg"] = float(sum(x["estimate"] < 0 and x["p_holm"] < 0.05 for x in xs)); D[f"lc_{ctl}_min"], D[f"lc_{ctl}_max"] = min(x["estimate"] for x in xs), max(x["estimate"] for x in xs)
            D[f"lc_{ctl}_maxhi"], D[f"lc_{ctl}_minlo"] = max(x["ci_hi"] for x in xs), min(x["ci_lo"] for x in xs)
    return D
