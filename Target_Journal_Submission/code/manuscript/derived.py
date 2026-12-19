"""Derived scalar values used in the manuscript text (computed from the result files only)."""
import numpy as np
DETS5 = ("xqrs", "pantompkins1985", "hamilton2002", "elgendi2010", "rodrigues2021")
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
    S3 = getattr(getattr(ctx, "v3", None), "S", None)
    if S3:                                                                  # v3 addendum (record-relative representation): counts over the 15 (database x detector) cells
        def summ(name, ct, tag=None):
            h = [x for x in S3 if x["ctype"] == ct and (tag is None or x["tag"] == tag)]
            if not h: return
            D[f"v3_{name}_n"], D[f"v3_{name}_pos"], D[f"v3_{name}_neg"] = float(len(h)), float(sum(x["estimate"] > 0 for x in h)), float(sum(x["estimate"] < 0 for x in h))
            D[f"v3_{name}_sigpos"], D[f"v3_{name}_signeg"] = float(sum(x["p_holm"] < 0.05 and x["estimate"] > 0 for x in h)), float(sum(x["p_holm"] < 0.05 and x["estimate"] < 0 for x in h))
            D[f"v3_{name}_min"], D[f"v3_{name}_max"] = min(x["estimate"] for x in h), max(x["estimate"] for x in h)
            for db in ("ds2", "svdb", "incartdb"):
                hd = [x for x in h if x["db"] == db]; D[f"v3_{name}_{db}_sigpos"] = float(sum(x["p_holm"] < 0.05 and x["estimate"] > 0 for x in hd)); D[f"v3_{name}_{db}_pos"] = float(sum(x["estimate"] > 0 for x in hd)); D[f"v3_{name}_{db}_n"] = float(len(hd))
        for name, ct, tag in (("h7", "H7_M_vs_DAT", None), ("h7b", "H7b_M_vs_standard", None), ("h8", "H8_M_vs_standard_annotation", "lgbm"), ("h8c", "H8_cnnM_vs_standard_annotation", "cnn"), ("h10", "H10_cnnM_vs_standard", None), ("h10b", "H10b_cnnM_vs_DAT", None),
                              ("x1", "X1_cnnM_vs_lgbmM", None), ("x2", "X2_M_vs_cnnDAT", None), ("x3", "X3_RJXTM_vs_DAT", None), ("x3b", "X3b_RJXTM_vs_standard", None), ("x3a", "X3_RJXTM_vs_standard_annotation", None),
                              ("x4", "X4_cnnRJXTM_vs_standard", None), ("x4a", "X4_cnnRJXTM_vs_standard_annotation", None), ("x4b", "X4b_cnnRJXTM_vs_DAT", None), ("x4c", "X4c_cnnRJXTM_vs_cnnM", None), ("x5", "X5_cnnRJXTM_vs_lgbmRJXTM", None),
                              ("h11_roc", "H11_ablation_lgbm", "ROC"), ("h11_tm", "H11_ablation_lgbm", "TM"), ("h11_rjxtm", "H11_ablation_lgbm", "RJXTM"), ("h11c_roc", "H11_ablation_cnn", "ROC"), ("h11c_tm", "H11_ablation_cnn", "TM")):
            summ(name, ct, tag)
        for nm, cv in (("l", getattr(ctx.v3, "CVL", None)), ("c", getattr(ctx.v3, "CVC", None))):
            if cv:
                for arm, v in cv["results"].items(): D[f"cv3{nm}_{arm}"] = v["cv_score"]
                for arm, v in cv["results"].items():
                    for m in cv["modes"]: D[f"cv3{nm}_{arm}_{m[:4]}"] = v[m]["f1_sv"]
    S4 = getattr(getattr(ctx, "v4", None), "S", None)
    if S4:                                                                  # v4 addendum (online operation, other architectures): counts over the 15 (database x detector) cells
        def summ4(name, ct, tag=None):
            h = [x for x in S4 if x["ctype"] == ct and (tag is None or x["tag"] == tag)]
            if not h: return
            D[f"v4_{name}_n"], D[f"v4_{name}_pos"], D[f"v4_{name}_neg"] = float(len(h)), float(sum(x["estimate"] > 0 for x in h)), float(sum(x["estimate"] < 0 for x in h))
            D[f"v4_{name}_sigpos"], D[f"v4_{name}_signeg"] = float(sum(x["p_holm"] < 0.05 and x["estimate"] > 0 for x in h)), float(sum(x["p_holm"] < 0.05 and x["estimate"] < 0 for x in h))
            D[f"v4_{name}_min"], D[f"v4_{name}_max"], D[f"v4_{name}_mean"] = min(x["estimate"] for x in h), max(x["estimate"] for x in h), float(np.mean([x["estimate"] for x in h]))
            for db in ("ds2", "svdb", "incartdb"):
                hd = [x for x in h if x["db"] == db]; D[f"v4_{name}_{db}_sigpos"] = float(sum(x["p_holm"] < 0.05 and x["estimate"] > 0 for x in hd)); D[f"v4_{name}_{db}_pos"] = float(sum(x["estimate"] > 0 for x in hd)); D[f"v4_{name}_{db}_n"] = float(len(hd))
        for name, ct, tag in (("h12a", "H12a_cnnOnline_vs_standard", None), ("h12b", "H12b_lgbmOnline_vs_standard", None), ("h12a_ann", "H12a_cnnOnline_vs_standard_annotation", None), ("h12b_ann", "H12b_lgbmOnline_vs_standard_annotation", None),
                              ("h12c_cnn", "H12c_cnnOnline_vs_offline", None), ("h12c_lgbm", "H12c_lgbmOnline_vs_offline", None), ("h12d_cnn", "H12d_cnnOnline_vs_DAT", None), ("h12d_lgbm", "H12d_lgbmOnline_vs_DAT", None),
                              ("h13_tiny", "H13_ROCTM_vs_standard", "tiny"), ("h13_resnet", "H13_ROCTM_vs_standard", "resnet"), ("h13b_tiny", "H13b_ROCTM_vs_DAT", "tiny"), ("h13b_resnet", "H13b_ROCTM_vs_DAT", "resnet"),
                              ("h13a_tiny", "H13_ROCTM_vs_standard_annotation", "tiny"), ("h13a_resnet", "H13_ROCTM_vs_standard_annotation", "resnet")):
            summ4(name, ct, tag)
        # retained share of the offline gain (ratio of the means over the 15 cells; the offline and online comparisons are against the same standard models)
        M3s, M4s = getattr(ctx.v3, "S", None), S4
        def gain(S, ct): h = [x["estimate"] for x in S if x["ctype"] == ct]; return float(np.mean(h)) if h else None
        for nm, c_on, c_off in (("cnn", "H12a_cnnOnline_vs_standard", "H10_cnnM_vs_standard"), ("lgbm", "H12b_lgbmOnline_vs_standard", "H7b_M_vs_standard")):
            a, b = gain(S4, c_on), gain(M3s, c_off)
            if a is not None and b: D[f"v4_ret_{nm}"], D[f"v4_gain_on_{nm}"], D[f"v4_gain_off_{nm}"] = a / b, a, b
    LI = getattr(getattr(ctx, "v4", None), "LI", None)
    if LI:                                                                  # H14: label-free indicators of the detector-induced loss
        for suf, mn in (("lgbm_std", "LightGBM standard (v1)"), ("cnn_std", "CNN standard (v2)"), ("lgbm_m", "LightGBM ROC+TM (v3)"), ("cnn_m", "CNN ROC+TM (v3)")):
            z, sd = LI["models"][mn]["seen"], LI["models"][mn]["sd_posthoc_seen"]
            D[f"v4_h14_ok_{suf}"] = float(sum(z[db]["rho"] > 0 and z[db]["ci95"][0] > 0 for db in z)); D[f"v4_h14_sd_gt_{suf}"] = float(sum(sd[db]["rho"] > z[db]["rho"] for db in z))
            D[f"v4_h14_sdok_{suf}"] = float(sum(sd[db]["rho"] > 0 and sd[db]["ci95"][0] > 0 for db in sd))
            D[f"v4_h14_zmin_{suf}"], D[f"v4_h14_zmax_{suf}"] = min(z[db]["rho"] for db in z), max(z[db]["rho"] for db in z); D[f"v4_h14_sdmin_{suf}"], D[f"v4_h14_sdmax_{suf}"] = min(sd[db]["rho"] for db in sd), max(sd[db]["rho"] for db in sd)
    S5 = getattr(getattr(ctx, "v5", None), "S", None)
    if S5:                                                                  # v5 addendum, H15: fresh database (LTDB), 5 detector cells per comparison, primary metric F1_V
        for name, ct in (("h15a", "H15a_cnn_ROCTM_vs_standard"), ("h15b", "H15b_lgbm_ROCTM_vs_standard"), ("h15c", "H15c_lgbm_RJXTM_vs_DAT"), ("h15c_t", "H15c_lgbm_RJXTM_vs_DAT_withT"), ("h15d_tiny", "H15d_tiny_ROCTM_vs_standard"), ("h15d_resnet", "H15d_resnet_ROCTM_vs_standard"),
                         ("x_lgbm_dat", "X_lgbm_ROCTM_vs_DAT"), ("x_cnn_dat", "X_cnn_ROCTM_vs_DAT"), ("x_tiny_dat", "X_tiny_ROCTM_vs_DAT"), ("x_resnet_dat", "X_resnet_ROCTM_vs_DAT"), ("x_lgbm_rjx", "X_lgbm_RJXTM_vs_standard"), ("x_cnn_rjx", "X_cnn_RJXTM_vs_standard"), ("x_cnn_rjx_dat", "X_cnn_RJXTM_vs_DAT")):
            h = [x for x in S5 if x["ctype"] == ct and x["mode"] != "annotation"]; a = [x for x in S5 if x["ctype"] == ct and x["mode"] == "annotation"]
            if not h: continue
            e = [x["f1_V"]["estimate"] for x in h]
            D[f"v5_{name}_n"], D[f"v5_{name}_pos"], D[f"v5_{name}_neg"] = float(len(h)), float(sum(v > 0 for v in e)), float(sum(v < 0 for v in e))
            D[f"v5_{name}_cipos"], D[f"v5_{name}_cineg"] = float(sum(x["f1_V"]["ci_lo"] > 0 for x in h)), float(sum(x["f1_V"]["ci_hi"] < 0 for x in h))
            D[f"v5_{name}_min"], D[f"v5_{name}_max"], D[f"v5_{name}_mean"] = min(e), max(e), float(np.mean(e))
            D[f"v5_{name}_sv_pos"] = float(sum(x["f1_SV"]["estimate"] > 0 for x in h))
            if a: D[f"v5_{name}_ann"], D[f"v5_{name}_ann_cipos"] = a[0]["f1_V"]["estimate"], float(a[0]["f1_V"]["ci_lo"] > 0)
    R5 = getattr(getattr(ctx, "v5", None), "REF", None)
    if R5:                                                                  # v5 addendum, H16: self-check referral (q = 20 %), cells = database x detector
        SEENd = ("xqrs", "pantompkins1985", "hamilton2002"); cells = R5["cells"]
        for arm, nm in (("lgbm:base", "lgbm_std"), ("cnn:base", "cnn_std"), ("lgbm:ROCTM", "lgbm_m"), ("cnn:ROCTM", "cnn_m")):
            seen = [cells[db][d]["q"]["0.2"][arm] for db in ("ds2", "svdb", "incartdb") for d in SEENd]; dl = [x["delta"] for x in seen]
            D[f"v5_h16_{nm}_n"], D[f"v5_h16_{nm}_pos"], D[f"v5_h16_{nm}_cipos"] = float(len(seen)), float(sum(v > 0 for v in dl)), float(sum(x["ci"][0] > 0 for x in seen))
            D[f"v5_h16_{nm}_min"], D[f"v5_h16_{nm}_max"], D[f"v5_h16_{nm}_mean"] = min(dl), max(dl), float(np.mean(dl))
            for db in ("ds2", "svdb", "incartdb", "ltdb"):
                dd = [cells[db][d]["q"]["0.2"][arm]["delta"] for d in SEENd]; D[f"v5_h16_{nm}_{db}_mean"] = float(np.mean(dd)); D[f"v5_h16_{nm}_{db}_pos"] = float(sum(v > 0 for v in dd))
            al = [cells[db][d]["q"]["0.2"][arm]["delta"] for db in ("ds2", "svdb", "incartdb") for d in DETS5]; D[f"v5_h16_{nm}_all5_pos"], D[f"v5_h16_{nm}_all5_n"] = float(sum(v > 0 for v in al)), float(len(al))
            lt = [cells["ltdb"][d]["q"]["0.2"][arm] for d in SEENd]; D[f"v5_h16_{nm}_lt_pos"] = float(sum(x["delta"] > 0 for x in lt)); D[f"v5_h16_{nm}_lt_cipos"] = float(sum(x["ci"][0] > 0 for x in lt))
            D[f"v5_h16_{nm}_rand"] = float(np.mean([cells[db][d]["random20"][arm] for db in ("ds2", "svdb", "incartdb") for d in SEENd]))
            D[f"v5_h16_{nm}_s1"] = float(np.mean([cells[db][d]["S1_20"][arm] for db in ("ds2", "svdb", "incartdb") for d in SEENd])); D[f"v5_h16_{nm}_u1"] = float(np.mean([cells[db][d]["U1_20"][arm] for db in ("ds2", "svdb", "incartdb") for d in SEENd]))
            D[f"v5_h16_{nm}_orac"] = float(np.mean([cells[db][d]["oracle20"][arm] for db in ("ds2", "svdb", "incartdb") for d in SEENd]))
            for qq, tag in (("0.1", "q10"), ("0.3", "q30")): D[f"v5_h16_{nm}_{tag}"] = float(np.mean([cells[db][d]["q"][qq][arm]["delta"] for db in ("ds2", "svdb", "incartdb") for d in SEENd]))
        for arm, nm in (("lgbm:base", "lgbm_std"), ("cnn:base", "cnn_std")):
            rr = [cells[db][d]["spearman_C_err"][arm] for db in ("ds2", "svdb", "incartdb") for d in DETS5]
            D[f"v5_h16_{nm}_rho_n"], D[f"v5_h16_{nm}_rho_pos"], D[f"v5_h16_{nm}_rho_min"], D[f"v5_h16_{nm}_rho_med"], D[f"v5_h16_{nm}_rho_max"] = float(len(rr)), float(sum(v > 0 for v in rr)), min(rr), float(np.median(rr)), max(rr)
            for d, tag in (("elgendi2010", "elg"), ("rodrigues2021", "rod")):
                v = [cells[db][d]["q"]["0.2"][arm]["delta"] for db in ("ds2", "svdb", "incartdb", "ltdb")]; D[f"v5_h16_{nm}_{tag}_pos"], D[f"v5_h16_{nm}_{tag}_mean"], D[f"v5_h16_{nm}_{tag}_n"] = float(sum(x > 0 for x in v)), float(np.mean(v)), float(len(v))
        D["v5_h16_share"] = float(np.mean([cells[db][d]["sv_share_referred"] for db in ("ds2", "svdb", "incartdb") for d in SEENd]))
        D["v5_h16_a_met"] = float(D["v5_h16_lgbm_std_pos"] >= 6 and D["v5_h16_lgbm_std_cipos"] >= 3); D["v5_h16_b_met"] = float(D["v5_h16_cnn_std_pos"] >= 6 and D["v5_h16_cnn_std_cipos"] >= 3)
        D["v5_h16_c_met"] = float(D["v5_h16_lgbm_std_lt_pos"] >= 2 and D["v5_h16_cnn_std_lt_pos"] >= 2)
    BL = getattr(getattr(ctx, "v5", None), "BL", None)                      # post-hoc baselines (results_v5/referral_baselines.json): point estimates only
    if BL:
        bc = BL["cells"]; cells12 = [(db, d) for db in ("ds2", "svdb", "incartdb", "ltdb") for d in ("xqrs", "pantompkins1985", "hamilton2002")]
        for arm, nm in (("lgbm:base", "lgbm"), ("cnn:base", "cnn")):
            for sc, tag in (("C", "c"), ("confidence", "conf"), ("noise", "noise")):
                v = [bc[db][d][sc][arm] for db, d in cells12]; D[f"v5_bl_{nm}_{tag}_pos"], D[f"v5_bl_{nm}_{tag}_n"], D[f"v5_bl_{nm}_{tag}_mean"] = float(sum(x > 0 for x in v)), float(len(v)), float(np.mean(v))
                for db in ("ds2", "svdb", "incartdb", "ltdb"): D[f"v5_bl_{nm}_{tag}_{db}"] = float(np.mean([bc[db][d][sc][arm] for d in ("xqrs", "pantompkins1985", "hamilton2002")]))
            D[f"v5_bl_{nm}_conf_gt_c"] = float(sum(bc[db][d]["confidence"][arm] > bc[db][d]["C"][arm] for db, d in cells12)); D[f"v5_bl_{nm}_noise_gt_c"] = float(sum(bc[db][d]["noise"][arm] > bc[db][d]["C"][arm] for db, d in cells12))
            D[f"v5_bl_{nm}_rho_med"] = float(np.median([bc[db][d]["C_conf_spearman"][arm] for db, d in cells12])); D[f"v5_bl_{nm}_c_gt_conf"] = float(sum(bc[db][d]["C"][arm] > bc[db][d]["confidence"][arm] for db, d in cells12))
    VF = getattr(getattr(ctx, "v3", None), "V", None)
    if VF and "ds2" in VF and "v2:cnn:base" in VF["ds2"] and "v3:cnn:ROCTM" in VF["ds2"]:
        D["v3_vfp_cut_ds2"] = 1 - VF["ds2"]["v3:cnn:ROCTM"]["total_nonV_predicted_V"] / VF["ds2"]["v2:cnn:base"]["total_nonV_predicted_V"]
    S3h, S4h, S5h = (getattr(getattr(ctx, v, None), "S", None) for v in ("v3", "v4", "v5"))
    if S3h and S4h and S5h:                                                # v6 headline: counts over the confirmatory comparisons of ROC+TM against the standard model of the same architecture (descriptive pooling; no new analysis)
        pk = lambda S, ct, tag=None: [x for x in S if x["ctype"] == ct and (tag is None or x["tag"] == tag)]
        src = {"lgbm": pk(S3h, "H7b_M_vs_standard"), "cnn": pk(S3h, "H10_cnnM_vs_standard"), "resnet": pk(S4h, "H13_ROCTM_vs_standard", "resnet"), "tiny": pk(S4h, "H13_ROCTM_vs_standard", "tiny")}
        c5 = {"lgbm": "H15b_lgbm_ROCTM_vs_standard", "cnn": "H15a_cnn_ROCTM_vs_standard", "resnet": "H15d_resnet_ROCTM_vs_standard", "tiny": "H15d_tiny_ROCTM_vs_standard"}
        allc = [x for h in src.values() for x in h]; est = [x["estimate"] for x in allc]
        D["head_n"], D["head_pos"] = float(len(allc)), float(sum(v > 0 for v in est)); D["head_sigpos"], D["head_signeg"] = float(sum(x["p_holm"] < 0.05 and x["estimate"] > 0 for x in allc)), float(sum(x["p_holm"] < 0.05 and x["estimate"] < 0 for x in allc))
        D["head_min"], D["head_max"], D["head_mean"], D["head_median"] = min(est), max(est), float(np.mean(est)), float(np.median(est))
        for db in ("ds2", "svdb", "incartdb"):
            hd = [x for x in allc if x["db"] == db]; D[f"head_{db}_n"], D[f"head_{db}_pos"], D[f"head_{db}_mean"] = float(len(hd)), float(sum(x["estimate"] > 0 for x in hd)), float(np.mean([x["estimate"] for x in hd]))
            D[f"head_{db}_sigpos"] = float(sum(x["p_holm"] < 0.05 and x["estimate"] > 0 for x in hd))
        lt_all = []
        for a, h in src.items():
            e = [x["estimate"] for x in h]; D[f"head_{a}_n"], D[f"head_{a}_pos"], D[f"head_{a}_mean"], D[f"head_{a}_median"] = float(len(h)), float(sum(v > 0 for v in e)), float(np.mean(e)), float(np.median(e))
            D[f"head_{a}_sigpos"], D[f"head_{a}_signeg"] = float(sum(x["p_holm"] < 0.05 and x["estimate"] > 0 for x in h)), float(sum(x["p_holm"] < 0.05 and x["estimate"] < 0 for x in h))
            for db in ("ds2", "svdb", "incartdb"): D[f"head_{a}_{db}_pos"], D[f"head_{a}_{db}_mean"] = float(sum(x["estimate"] > 0 for x in h if x["db"] == db)), float(np.mean([x["estimate"] for x in h if x["db"] == db]))
            lt = [x["f1_V"] for x in S5h if x["ctype"] == c5[a] and x["mode"] != "annotation"]; lt_all += lt
            D[f"head_{a}_lt_n"], D[f"head_{a}_lt_pos"], D[f"head_{a}_lt_cipos"], D[f"head_{a}_lt_median"] = float(len(lt)), float(sum(x["estimate"] > 0 for x in lt)), float(sum(x["ci_lo"] > 0 for x in lt)), float(np.median([x["estimate"] for x in lt]))
        D["head_lt_n"], D["head_lt_pos"], D["head_lt_cipos"] = float(len(lt_all)), float(sum(x["estimate"] > 0 for x in lt_all)), float(sum(x["ci_lo"] > 0 for x in lt_all))
        D["head_lt_min"], D["head_lt_max"] = min(x["estimate"] for x in lt_all), max(x["estimate"] for x in lt_all)
    V6 = getattr(ctx, "v6", None)
    if V6 is not None and V6.S:                                              # addendum v6 (wearable chest patch): H17 replication of H15 with the same code, H18, cohort descriptives
        S6 = V6.S; c6 = {"lgbm": "H17b_lgbm_ROCTM_vs_standard", "cnn": "H17a_cnn_ROCTM_vs_standard", "resnet": "H17d_resnet_ROCTM_vs_standard", "tiny": "H17d_tiny_ROCTM_vs_standard", "rjxtm": "H17c_lgbm_RJXTM_vs_DAT", "rjxtmT": "H17c_lgbm_RJXTM_vs_DAT_withT"}; ic_all = []
        for a, c in c6.items():
            rows = [x["f1_V"] for x in S6 if x["ctype"] == c and x["mode"] != "annotation"]; e = [x["estimate"] for x in rows]; ann = [x["f1_V"]["estimate"] for x in S6 if x["ctype"] == c and x["mode"] == "annotation"]
            D[f"ic_{a}_n"], D[f"ic_{a}_pos"], D[f"ic_{a}_cipos"], D[f"ic_{a}_ciposneg"] = float(len(rows)), float(sum(v > 0 for v in e)), float(sum(x["ci_lo"] > 0 for x in rows)), float(sum(x["ci_hi"] < 0 for x in rows))
            D[f"ic_{a}_min"], D[f"ic_{a}_max"], D[f"ic_{a}_median"], D[f"ic_{a}_mean"], D[f"ic_{a}_ann"] = min(e), max(e), float(np.median(e)), float(np.mean(e)), (ann[0] if ann else float("nan"))
            D[f"ic_{a}_holm"] = float(sum((x.get("p_holm") is not None and x["p_holm"] < 0.05 and x["estimate"] > 0) for x in rows))
            if a in ("lgbm", "cnn", "resnet", "tiny"): ic_all += rows
        D["head_ic_n"], D["head_ic_pos"], D["head_ic_cipos"] = float(len(ic_all)), float(sum(x["estimate"] > 0 for x in ic_all)), float(sum(x["ci_lo"] > 0 for x in ic_all))
        D["head_ic_min"], D["head_ic_max"], D["head_ic_median"] = min(x["estimate"] for x in ic_all), max(x["estimate"] for x in ic_all), float(np.median([x["estimate"] for x in ic_all]))
        if "head_n" in D:                                                    # all fresh-patient cells (LTDB + wearable) and all cells of the study; descriptive pooling
            D["head_fresh_n"], D["head_fresh_pos"], D["head_fresh_cipos"] = D["head_lt_n"] + D["head_ic_n"], D["head_lt_pos"] + D["head_ic_pos"], D["head_lt_cipos"] + D["head_ic_cipos"]
            D["head_all_n"], D["head_all_pos"] = D["head_n"] + D["head_fresh_n"], D["head_pos"] + D["head_fresh_pos"]
        H6 = V6.HYP or {}
        for h, key in (("a", "H17a_cnn_ROCTM_vs_standard"), ("b", "H17b_lgbm_ROCTM_vs_standard"), ("c", "H17c_lgbm_RJXTM_vs_DAT"), ("d_tiny", "H17d_tiny_ROCTM_vs_standard"), ("d_resnet", "H17d_resnet_ROCTM_vs_standard")):
            if key in H6.get("H17", {}): D[f"ic_h17{h}_met"], D[f"ic_h17{h}_strict"] = float(H6["H17"][key]["supported"]), float(H6["H17"][key]["strictly_supported"])
        if "H18a" in H6:
            D["ic_h18a_met"], D["ic_h18b_met"] = float(H6["H18a"]["met"]), float(H6["H18b"]["met"])
            for arm, nm in (("lgbm:base", "lgbm"), ("cnn:base", "cnn")):
                D[f"ic_h18a_{nm}_pos"], D[f"ic_h18a_{nm}_mean"] = float(H6["H18a"][arm]["n_pos"]), float(np.mean(H6["H18a"][arm]["delta20"])); D[f"ic_h18a_{nm}_cipos"] = float(sum(ci[0] > 0 for ci in H6["H18a"][arm]["ci"]))
                D[f"ic_h18b_{nm}_pos"], D[f"ic_h18b_{nm}_mean"] = float(H6["H18b"][arm]["n_pos"]), float(np.mean(H6["H18b"][arm]["delta20"]))
        if V6.COH:
            R6 = V6.COH["records"]; D["ic_n_pat"] = float(len(R6)); D["ic_N"], D["ic_S"], D["ic_V"], D["ic_Q"] = (float(sum(r[k] for r in R6)) for k in ("N", "S", "V", "Q")); D["ic_qshare"] = V6.COH["q_share_pooled"]
            D["ic_off_med"], D["ic_off_mad"], D["ic_off_p05"], D["ic_off_p95"] = (V6.COH["offset_pooled"][k] for k in ("median", "mad", "p05", "p95")); D["ic_hours"] = float(sum(r["seconds"] for r in R6) / 3600)
            nb = [r["N"] + r["S"] + r["V"] for r in R6]; D["ic_seen_fail_n"] = float(sum(min(r["n_det"][d] for d in ("xqrs", "pantompkins1985", "hamilton2002")) < 0.5 * nb_ for r, nb_ in zip(R6, nb)))
            D["ic_qmax"] = max(r["q_share"] for r in R6); D["ic_vmax_share"] = max(r["V"] for r in R6) / D["ic_V"]
        if V6.PP:
            for h, pp in V6.PP.items():
                for m, v in pp["modes"].items(): D[f"ic_pp_{h}_{m}_better"], D[f"ic_pp_{h}_{m}_worse"], D[f"ic_pp_{h}_{m}_tied"], D[f"ic_pp_{h}_{m}_n"] = float(v["n_better"]), float(v["n_worse"]), float(v["n_tied"]), float(v["n"])
        if V6.COH:
            for r in V6.COH["records"]:
                k = r["record"][:6]
                for c in ("N", "S", "V", "Q"): D[f"ic_{k}_{c}"] = float(r[c])
                D[f"ic_{k}_vshare"] = r["V"] / D["ic_V"]
            D["ic_seen_lt100_n"] = float(sum(min(r["n_det"][d] for d in ("xqrs", "pantompkins1985", "hamilton2002")) < 100 for r in V6.COH["records"]))
            D["ic_unseen_ok_n"] = float(sum(all(r["n_det"][d] >= 0.5 * (r["N"] + r["S"] + r["V"]) for d in ("elgendi2010", "rodrigues2021")) for r in V6.COH["records"] if min(r["n_det"][d] for d in ("xqrs", "pantompkins1985", "hamilton2002")) < 0.5 * (r["N"] + r["S"] + r["V"])))
        if V6.LOO:
            cells = [(h, m) for h in V6.LOO for m in V6.LOO[h]]; D["ic_loo_n"], D["ic_loo_allpos"] = float(len(cells)), float(sum(V6.LOO[h][m]["n_loo_pos"] == 12 for h, m in cells))
            for a, h in (("lgbm", "H17b"), ("cnn", "H17a")):
                D[f"ic_{a}_xqrs_pooled"], D[f"ic_{a}_xqrs_loomin"] = V6.LOO[h]["xqrs"]["pooled"], V6.LOO[h]["xqrs"]["loo_min"]
            names6 = [r["record"][:6] for r in V6.COH["records"]]; D["ic_p00010_fpv_lgbm_xqrs"] = V6.LOO["H17b"]["xqrs"]["false_v_removed"][names6.index("p00010")]
        if V6.REF:
            R6 = V6.REF["cells"]["icentia"]; BL6 = V6.BL["cells"]["icentia"] if V6.BL else None; SEEN3 = ("xqrs", "pantompkins1985", "hamilton2002")
            D["ic_share"] = float(np.mean([R6[d]["sv_share_referred"] for d in SEEN3])); D["ic_orac_xqrs"] = R6["xqrs"]["oracle20"]["lgbm:base"]
            if BL6:
                D["ic_conf_gt_c_lgbm"] = float(sum(BL6[d]["confidence"]["lgbm:base"] > BL6[d]["C"]["lgbm:base"] for d in SEEN3)); D["ic_conf_lt_c_cnn"] = float(sum(BL6[d]["confidence"]["cnn:base"] < BL6[d]["C"]["cnn:base"] for d in SEEN3))
            if V6.LOOR: D["ic_loo_ref_c_min"] = min(v["loo_min"] for d in V6.LOOR.values() for k, v in d.items() if k.endswith("|C")); D["ic_loo_ref_conf_min"] = min(v["loo_min"] for d in V6.LOOR.values() for k, v in d.items() if k.endswith("|confidence"))
    if "cv3l_ROCTM" in D: D["cv3_m_margin"] = D["cv3l_ROCTM"] - max(D["cv3l_base"], D["cv3l_JX"])
    return D
