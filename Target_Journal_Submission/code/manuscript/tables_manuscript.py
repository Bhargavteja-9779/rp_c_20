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

TABLES = {"v1v2": v1v2, "c2_components": c2_components, "noise": noise, "data": data, "detectors": detectors, "main_f1": main_f1, "c2_cnn": c2_cnn, "ablation": ablation, "efficiency": efficiency}
