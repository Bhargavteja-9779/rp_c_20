"""POST-HOC (not pre-registered) analysis: detector fusion. The main experiments show that detector-side failures (missed ventricular beats, false alarms)
dominate the loss; fusing the detections of the three *seen* detectors is a classifier-independent remedy. Saved models are re-used; nothing is re-trained.
Everything here is labelled exploratory in the manuscript."""
from __future__ import annotations
import json, pickle
from pathlib import Path
import numpy as np
import torch
from .models.cnn import build_model
from .training.trainer import TorchPredictor
from .evaluation.endtoend import evaluate_modes, shift_curve
from .data.records import records_for
from .data.prepare import get_record
from .pipeline import log

def fuse(dets: list[np.ndarray], gap: int, min_votes: int) -> np.ndarray:
    """Cluster detections of several detectors (positions within `gap` samples of the cluster start); keep clusters with >= min_votes distinct detectors; position = median."""
    if not dets: return np.zeros(0, dtype=np.int64)
    pos = np.concatenate(dets).astype(np.int64); who = np.concatenate([np.full(len(d), i) for i, d in enumerate(dets)]); o = np.argsort(pos, kind="stable"); pos, who = pos[o], who[o]
    out, i, n = [], 0, len(pos)
    while i < n:
        j = i
        while j + 1 < n and pos[j + 1] - pos[i] <= gap: j += 1
        if len(set(who[i:j + 1].tolist())) >= min_votes: out.append(int(np.median(pos[i:j + 1])))
        i = j + 1
    return np.asarray(out, dtype=np.int64)

def stage_posthoc(cfg: dict):
    torch.set_num_threads(1); res = Path(cfg["paths"]["results"]); seen = cfg["detectors"]["seen"]; gap = int(round(0.110 * cfg["signal"]["fs"]))
    tests = {"ds2": [get_record("mitdb", r, cfg) for r in records_for("mitdb", cfg, "ds2_full")], "svdb": [get_record("svdb", r, cfg) for r in records_for("svdb", cfg)],
             "incartdb": [get_record("incartdb", r, cfg) for r in records_for("incartdb", cfg)]}
    for recs in tests.values():
        for r in recs: r.det["union3"] = fuse([r.det[d] for d in seen], gap, 1); r.det["vote2of3"] = fuse([r.det[d] for d in seen], gap, 2)
    out = {}
    for variant, n_out, tta in [("base", 4, True), ("JX", 5, True)]:
        for seed in cfg["seeds"]["main"]:
            f = Path(cfg["paths"]["models"]) / f"cnn_{variant}_s{seed}.pt"
            if not f.exists(): continue
            m = build_model("cnn", n_out); m.load_state_dict(torch.load(f, map_location="cpu")); pred = TorchPredictor(m, n_out)
            for db, recs in tests.items():
                o = evaluate_modes(pred, recs, ["union3", "vote2of3"], "ref", cfg, tta=tta, n_out=n_out)
                for (mode, flag), (conf, fp) in o.items(): out[f"{variant}|{seed}|{db}|{mode}|{flag}"] = {"conf": conf.tolist(), "fp": fp.tolist()}
            log(cfg, f"posthoc fusion: cnn {variant} seed {seed} done")
    names = {k: [r.name for r in v] for k, v in tests.items()}
    json.dump({"names": names, "results": out}, open(res / "posthoc_fusion_counts.json", "w"))
    return out


def stage_posthoc_shift(cfg: dict):
    """POST-HOC: input-shift sensitivity of every architecture (the pre-registered shift curves exist only for the CNN). Annotation-centred DS2 windows are shifted by s samples."""
    torch.set_num_threads(1); res = Path(cfg["paths"]["results"]); shifts = list(range(-30, 31, 6))
    ds2 = [r for r in (get_record("mitdb", x, cfg) for x in records_for("mitdb", cfg, "ds2"))]
    out = {}
    for arch, seeds in [("tiny", cfg["seeds"]["main"]), ("lgbm", cfg["seeds"]["main"]), ("resnet", cfg["seeds"]["main"][:1])]:
        for variant, n_out in [("base", 4), ("JX", 5)]:
            for seed in seeds:
                f = Path(cfg["paths"]["models"]) / (f"{arch}_{variant}_s{seed}." + ("pkl" if arch == "lgbm" else "pt"))
                if not f.exists(): continue
                if arch == "lgbm": pred = pickle.load(open(f, "rb"))
                else: m = build_model(arch, n_out); m.load_state_dict(torch.load(f, map_location="cpu")); pred = TorchPredictor(m, n_out)
                out[f"{arch}|{variant}|{seed}"] = {"shifts": shifts, "counts": shift_curve(pred, ds2, shifts, cfg, n_out).tolist()}
                log(cfg, f"posthoc shift: {arch} {variant} seed {seed} done")
    json.dump(out, open(res / "posthoc_shift_counts.json", "w"))
    return out


def analyze_posthoc(cfg: dict):
    """Summarise the post-hoc results (fusion modes vs single detectors; shift curves per architecture) -> results/posthoc_results.json."""
    from .statistics.stats import bootstrap_weights, pooled_metric, paired_boot
    from .evaluation.scoring import metrics_pooled
    res = Path(cfg["paths"]["results"]); out = {"fusion": {}, "shift": {}}; B, seed = cfg["bootstrap"]["B"], cfg["bootstrap"]["seed"]
    f = res / "posthoc_fusion_counts.json"
    if f.exists():
        J = json.load(open(f)); names, R = J["names"], J["results"]; excl = {str(x) for x in cfg["data"]["ds2_primary_exclude"]}
        from .analysis import load_all
        store, _, _, _ = load_all(cfg)                                                      # single-detector results for the paired comparison (same models/seeds)
        for variant, key in [("base", "cnn:base"), ("JX", "cnn:JX+T")]:
            for db in ["ds2", "svdb", "incartdb"]:
                keep = [i for i, n in enumerate(names[db]) if db != "ds2" or str(n) not in excl]; W = bootstrap_weights(len(keep), B, seed)
                for mode in ["union3", "vote2of3"]:
                    seeds = sorted({int(k.split("|")[1]) for k in R if k.startswith(f"{variant}|") and k.split("|")[2] == db and k.split("|")[3] == mode})
                    if not seeds: continue
                    conf = np.stack([np.array(R[f"{variant}|{s}|{db}|{mode}|1"]["conf"])[keep] for s in seeds]); fp = np.stack([np.array(R[f"{variant}|{s}|{db}|{mode}|1"]["fp"])[keep] for s in seeds])
                    pt, bt = pooled_metric(conf, fp, "f1_sv", None, W); m = metrics_pooled(conf.sum(1), fp.sum(1)); row = {"f1_sv": pt, "ci95": [float(np.percentile(bt, 2.5)), float(np.percentile(bt, 97.5))], "n_seeds": len(seeds),
                        "se": m["se"].mean(0).tolist(), "ppv": m["ppv"].mean(0).tolist(), "missed": m["missed"].mean().item(), "false_det": m["false_det"].mean().item(), "missed_V": float((conf[..., 2, 5].sum(1) / conf[..., 2, :].sum((1, 2))).mean())}
                    for ref in ["xqrs", "pantompkins1985", "hamilton2002"]:                 # paired vs each single detector (same seeds)
                        e = store.get(key, {}).get(db, {}).get(ref)
                        if e and set(seeds) <= set(e["seeds"]):
                            idx = [e["seeds"].index(s) for s in seeds]; a = (conf, fp); b = (np.stack([e["conf"][i] for i in idx]), np.stack([e["fp"][i] for i in idx]))
                            row[f"vs_{ref}"] = paired_boot(a, b, "f1_sv", W)
                    out["fusion"].setdefault(variant, {}).setdefault(db, {})[mode] = row
    g = res / "posthoc_shift_counts.json"
    if g.exists():
        S = json.load(open(g)); groups = {}
        for k, v in S.items(): arch, variant, seed = k.split("|"); groups.setdefault(f"{arch}:{variant}", []).append(np.array(v["counts"]))
        for k, L in groups.items():
            cnt = np.sum(L, 0); out["shift"][k] = {"shifts": S[next(x for x in S if x.startswith(k.replace(":", "|")))]["shifts"], "se": (cnt[..., 0] / np.maximum(cnt[..., 1], 1)).tolist(), "n_models": len(L)}
    json.dump(out, open(res / "posthoc_results.json", "w"), indent=1); log(cfg, "posthoc analysis done"); return out
