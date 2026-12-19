"""Pipeline stages: audit, train+evaluate workers, statistics. Used by run_all.py."""
from __future__ import annotations
import json, os, time, pickle, traceback
from pathlib import Path
import numpy as np

from .config import load_config, set_seed
from .data.records import records_for, split_validation, CLASSES, DS1
from .data.prepare import get_record, get_noisy_record, prepare_all
from .preprocessing.detectors import DETECTORS
from .preprocessing.matching import match
from .preprocessing.signal import snap_to_fiducial
from .training.pool import TrainPool, VARIANTS
from .training.trainer import train_torch, fit_classical, TorchPredictor
from .evaluation.endtoend import evaluate_modes, shift_curve
from .grid import build_tasks, noise_modes

def log(cfg, msg):
    p = Path(cfg["paths"]["results"]) / "logs"; p.mkdir(exist_ok=True, parents=True)
    line = time.strftime("%H:%M:%S ") + msg
    print(line, flush=True); open(p / "run.log", "a").write(line + "\n")

# ------------------------------------------------------------------ per-process caches
_G: dict = {}
def _sets(cfg):
    if "sets" in _G: return _G["sets"]
    tr_ids, va_ids = split_validation(cfg, _count_table(cfg))
    train = [get_record("mitdb", r, cfg) for r in tr_ids]; val = [get_record("mitdb", r, cfg) for r in va_ids]
    test = {"ds2": [get_record("mitdb", r, cfg) for r in records_for("mitdb", cfg, "ds2_full")],
            "svdb": [get_record("svdb", r, cfg) for r in records_for("svdb", cfg)],
            "incartdb": [get_record("incartdb", r, cfg) for r in records_for("incartdb", cfg)]}
    seen = cfg["detectors"]["seen"]
    ptr = TrainPool(train, seen, cfg); pva = TrainPool(val, seen, cfg, offset_pools=ptr.offset_pools, offset_pools_roc=ptr.offset_pools_roc)
    _G["sets"] = dict(train_ids=tr_ids, val_ids=va_ids, test=test, ptr=ptr, pva=pva)
    return _G["sets"]

def _noisy(cfg):
    if "noisy" in _G: return _G["noisy"]
    ids = records_for("mitdb", cfg, "ds2")
    _G["noisy"] = {(k, s): [get_noisy_record(r, k, s, cfg) for r in ids] for k in cfg["robustness"]["noise_types"] for s in cfg["robustness"]["snr_db"]}
    return _G["noisy"]

def _count_table(cfg):
    from .data.records import load_raw_360
    if "counts" in _G: return _G["counts"]
    _G["counts"] = {r: np.bincount(load_raw_360("mitdb", r, cfg)[2], minlength=5)[:5] for r in DS1}
    return _G["counts"]

# ------------------------------------------------------------------ worker
def run_task(task: dict, cfg: dict):
    import torch
    torch.set_num_threads(1)
    out = Path(cfg["paths"]["results"]) / "counts" / f"{task['id']}.npz"; out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists(): return task["id"], "cached", 0.0
    t0 = time.time(); S = _sets(cfg); variant = task["variant"]; align = "snap" if VARIANTS[variant]["align"] == "snap" else "ref"
    hist = None
    if task["kind"] == "torch":
        model, n_out, hist = train_torch(task["arch"], variant, S["ptr"], S["pva"], task["seed"], cfg, threads=1)
        torch.save(model.state_dict(), Path(cfg["paths"]["models"]) / f"{task['id']}.pt"); pred = TorchPredictor(model, n_out, tm=VARIANTS[variant].get("tm", False))
    else:
        pred, n_out = fit_classical(task["kind"], variant, S["ptr"], task["seed"], cfg)
        pickle.dump(pred, open(Path(cfg["paths"]["models"]) / f"{task['id']}.pkl", "wb"))
    t_train = time.time() - t0; pred.roc = bool(VARIANTS[variant].get("roc", False))
    modes = ["annotation"] + DETECTORS + (["annotation_snap"] if align == "ref" and not pred.roc else [])
    res = {}
    for dbk, recs in S["test"].items():
        o = evaluate_modes(pred, recs, modes, align, cfg, tta=task["tta"], n_out=n_out)
        for (mode, f), (conf, fp) in o.items(): res[f"{dbk}|{mode}|{f}|conf"] = conf.astype(np.int32); res[f"{dbk}|{mode}|{f}|fp"] = fp.astype(np.int32)
    if task.get("noise"):
        for (k, s), recs in _noisy(cfg).items():
            o = evaluate_modes(pred, recs, noise_modes(), align, cfg, tta=task["tta"], n_out=n_out)
            for (mode, f), (conf, fp) in o.items(): res[f"noise_{k}_{s}|{mode}|{f}|conf"] = conf.astype(np.int32); res[f"noise_{k}_{s}|{mode}|{f}|fp"] = fp.astype(np.int32)
    if task.get("shift"):
        sc = cfg["shift_curve"]; shifts = list(range(-sc["max_shift"], sc["max_shift"] + 1, sc["step"]))
        ds2 = [r for r in S["test"]["ds2"] if r.name != "202"]
        res["shift|values"] = np.array(shifts); res["shift|counts"] = shift_curve(pred, ds2, shifts, cfg, n_out)
    np.savez_compressed(out, **res)
    json.dump({"task": task, "train_sec": t_train, "total_sec": time.time() - t0, "history": hist}, open(out.with_suffix(".json"), "w"))
    return task["id"], "done", time.time() - t0

def _worker(args):
    task, cfg = args
    try: return run_task(task, cfg)
    except Exception:
        return task["id"], "ERROR " + traceback.format_exc()[-1500:], 0.0

def stage_train_eval(cfg: dict, workers: int | None = None, only: list[str] | None = None):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor, as_completed
    tasks = [t for t in build_tasks(cfg) if t["kind"] != "online"]              # online tasks (addendum v4) re-use saved models and run in stage_online
    if only: tasks = [t for t in tasks if any(t["id"].startswith(o) for o in only)]
    # record names (for stats) – written once from the parent
    (Path(cfg["paths"]["results"]) / "counts").mkdir(parents=True, exist_ok=True); Path(cfg["paths"]["models"]).mkdir(parents=True, exist_ok=True)
    names = {k: [r.name for r in v] for k, v in _sets(cfg)["test"].items()}
    json.dump(names, open(Path(cfg["paths"]["results"]) / "counts" / "_records.json", "w"))
    sp = _sets(cfg); json.dump({"train": sp["train_ids"], "val": sp["val_ids"]}, open(Path(cfg["paths"]["results"]) / "counts" / "_split.json", "w"))
    if any(t.get("noise") for t in tasks): _noisy(cfg)       # build noisy caches in parent (once)
    workers = workers or cfg["train"]["workers"]; log(cfg, f"train/eval: {len(tasks)} tasks, {workers} workers")
    t0 = time.time(); n_done = 0
    ctx = mp.get_context("spawn")
    with ProcessPoolExecutor(max_workers=workers, mp_context=ctx) as ex:
        futs = [ex.submit(_worker, (t, cfg)) for t in tasks]
        for f in as_completed(futs):
            tid, status, sec = f.result(); n_done += 1
            log(cfg, f"[{n_done}/{len(tasks)}] {tid}: {status[:300]} ({sec:.0f}s; elapsed {(time.time()-t0)/60:.1f} min)")
            if status.startswith("ERROR"): raise RuntimeError(f"{tid}: {status}")


def stage_online(cfg: dict):
    """Addendum v4, H12: causal (online) estimation of ROC offset and record template for the saved v3 ROC+TM models (CNN and LightGBM, main seeds); counts in the same format as run_task."""
    import pickle, torch
    from .evaluation.online import evaluate_online
    from .models.cnn import build_model
    from .config import load_config
    torch.set_num_threads(2); v3 = load_config("v3"); res = Path(cfg["paths"]["results"]) / "counts"; res.mkdir(parents=True, exist_ok=True)
    S = {"test": {"ds2": [get_record("mitdb", r, cfg) for r in records_for("mitdb", cfg, "ds2_full")], "svdb": [get_record("svdb", r, cfg) for r in records_for("svdb", cfg)],
                  "incartdb": [get_record("incartdb", r, cfg) for r in records_for("incartdb", cfg)]}}                  # same record order as run_task
    if not (res / "_records.json").exists(): json.dump({k: [r.name for r in v] for k, v in S["test"].items()}, open(res / "_records.json", "w"))
    modes = ["annotation"] + DETECTORS
    for task in [t for t in build_tasks(cfg) if t["kind"] == "online"]:
        out = res / f"{task['id']}.npz"
        if out.exists(): continue
        t0 = time.time(); mdir = Path(v3["paths"]["models"]); tc = v3.get("train", {})
        if task["arch"] == "lgbm": pred = pickle.load(open(mdir / f"lgbm_ROCTM_s{task['seed']}.pkl", "rb"))
        else:
            m = build_model("cnn", 4, tc.get("dropout", 0.3), tc.get("inorm", False), in_ch=2); m.load_state_dict(torch.load(mdir / f"cnn_ROCTM_s{task['seed']}.pt", map_location="cpu")); pred = TorchPredictor(m, 4, tm=True)
        pred.tm = True; pred.roc = True; r = {}
        for dbk, recs in S["test"].items():
            for mode, (conf, fp) in evaluate_online(pred, recs, modes, cfg).items(): r[f"{dbk}|{mode}|0|conf"] = conf.astype(np.int32); r[f"{dbk}|{mode}|0|fp"] = fp.astype(np.int32)
        np.savez_compressed(out, **r); json.dump({"task": task, "total_sec": time.time() - t0, "protocol": "block 30 s, trailing window 300 s, start-up 60 s, min 20 beats"}, open(out.with_suffix(".json"), "w"))
        log(cfg, f"online {task['id']} done ({time.time() - t0:.0f}s)")


# ------------------------------------------------------------------ addendum v5 (inference only on saved models)
FRESH_ARMS = ["lgbm:base", "lgbm:JX", "lgbm:ROCTM", "lgbm:RJXTM", "cnn:base", "cnn:JX", "cnn:ROCTM", "cnn:RJXTM", "tiny:base", "tiny:JX", "tiny:ROCTM", "resnet:base", "resnet:JX", "resnet:ROCTM"]
SEG_ARMS = ["lgbm:base", "cnn:base", "lgbm:ROCTM", "cnn:ROCTM"]

def _v5_records(cfg, which):
    names = {"ds2": ("mitdb", "ds2_full"), "svdb": ("svdb", None), "incartdb": ("incartdb", None), "ltdb": ("ltdb", None), "icentia": ("icentia", None)}
    return {k: [get_record(names[k][0], r, cfg) for r in records_for(names[k][0], cfg, names[k][1])] for k in which}

def _fresh_db(cfg) -> str: return cfg.get("fresh_db", "ltdb")                                  # v5: ltdb; v6: icentia
def _seg_dbs(cfg) -> list: return cfg.get("seg_dbs", ["ds2", "svdb", "incartdb", "ltdb"])    # v5: the four test sets; v6: the new database only

def _v5_worker(args):
    kind, key, seed, cfg = args
    try:
        import torch; torch.set_num_threads(1)
        from .evaluation.arms import load_arm
        from .evaluation.segments import evaluate_segments
        res = Path(cfg["paths"]["results"]); out = res / ("counts" if kind == "fresh" else "segments") / f"{key.replace(':', '_')}_s{seed}.npz"; out.parent.mkdir(parents=True, exist_ok=True)
        if out.exists(): return kind, key, seed, "cached", 0.0
        t0 = time.time(); pred, n_out, align = load_arm(key, seed); r = {}
        if kind == "fresh":
            fdb = _fresh_db(cfg); recs = _v5_records(cfg, [fdb])[fdb]
            for (mode, f), (conf, fp) in evaluate_modes(pred, recs, ["annotation"] + DETECTORS, align, cfg, tta=True, n_out=n_out).items(): r[f"{fdb}|{mode}|{f}|conf"] = conf.astype(np.int32); r[f"{fdb}|{mode}|{f}|fp"] = fp.astype(np.int32)
        else:
            for dbk, recs in _v5_records(cfg, _seg_dbs(cfg)).items():
                for mode, (conf, fp, ri, ki) in evaluate_segments(pred, recs, DETECTORS, cfg).items():
                    r[f"{dbk}|{mode}|conf"] = conf; r[f"{dbk}|{mode}|fp"] = fp; r[f"{dbk}|{mode}|rec"] = ri; r[f"{dbk}|{mode}|seg"] = ki
        np.savez_compressed(out, **r); return kind, key, seed, "done", time.time() - t0
    except Exception:
        return kind, key, seed, "ERROR " + traceback.format_exc()[-1500:], 0.0

def stage_v5(cfg: dict, workers: int | None = None, parts=("fresh", "segments")):
    """H15 (all arms on the fresh database, counts per record) and H16 (segment-level counts of four arms on the four test sets, plus the model-independent self-check scores)."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor, as_completed
    from .evaluation.segments import segment_scores
    res = Path(cfg["paths"]["results"]); (res / "counts").mkdir(parents=True, exist_ok=True); (res / "segments").mkdir(parents=True, exist_ok=True)
    seeds = cfg["seeds"]["main"]; fdb = _fresh_db(cfg); R = _v5_records(cfg, _seg_dbs(cfg)); Rf = R[fdb] if fdb in R else _v5_records(cfg, [fdb])[fdb]
    json.dump({k: [r.name for r in v] for k, v in R.items()}, open(res / "segments" / "_records.json", "w")); json.dump({fdb: [r.name for r in Rf]}, open(res / "counts" / "_records.json", "w"))
    if "segments" in parts and not (res / "segments" / "scores.npz").exists():
        sc = {}
        for dbk, recs in R.items():
            for d in DETECTORS:
                parts_ = [segment_scores(r, d, cfg) for r in recs]
                for f in ("n", "s1", "u1"): sc[f"{dbk}|{d}|{f}"] = np.concatenate([p[f] for p in parts_])
        np.savez_compressed(res / "segments" / "scores.npz", **sc); log(cfg, "v5: self-check scores written")
    tasks = [("fresh", k, s, cfg) for k in FRESH_ARMS for s in seeds] * ("fresh" in parts) + [("segments", k, s, cfg) for k in SEG_ARMS for s in seeds] * ("segments" in parts)
    workers = workers or cfg["train"]["workers"]; log(cfg, f"v5: {len(tasks)} inference tasks, {workers} workers"); t0 = time.time(); n = 0
    with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn")) as ex:
        futs = [ex.submit(_v5_worker, t) for t in tasks]
        for f in as_completed(futs):
            kind, key, seed, status, sec = f.result(); n += 1; log(cfg, f"[{n}/{len(tasks)}] {kind} {key} s{seed}: {status[:300]} ({sec:.0f}s; elapsed {(time.time()-t0)/60:.1f} min)")
            if status.startswith("ERROR"): raise RuntimeError(status)


def _v5b_worker(args):
    key, seed, cfg = args
    try:
        import torch; torch.set_num_threads(1)
        from .evaluation.arms import load_arm
        from .evaluation.segments import segment_confidence
        out = Path(cfg["paths"]["results"]) / "segments_posthoc" / f"{key.replace(':', '_')}_s{seed}.npz"; out.parent.mkdir(parents=True, exist_ok=True)
        if out.exists(): return key, seed, "cached", 0.0
        t0 = time.time(); pred, n_out, align = load_arm(key, seed); r = {}
        for dbk, recs in _v5_records(cfg, _seg_dbs(cfg)).items():
            for mode, v in segment_confidence(pred, recs, DETECTORS, cfg).items(): r[f"{dbk}|{mode}|mconf"] = v
        np.savez_compressed(out, **r); return key, seed, "done", time.time() - t0
    except Exception:
        return key, seed, "ERROR " + traceback.format_exc()[-1500:], 0.0

def stage_v5_posthoc(cfg: dict, workers: int | None = None):
    """POST-HOC (not in addendum v5): baselines for the referral score. (a) classifier confidence (mean max-probability per segment) of the standard LightGBM and CNN, (b) a signal-noise proxy per segment."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor, as_completed
    from .evaluation.segments import segment_noise
    res = Path(cfg["paths"]["results"]); (res / "segments_posthoc").mkdir(parents=True, exist_ok=True); R = _v5_records(cfg, _seg_dbs(cfg))
    if not (res / "segments_posthoc" / "noise.npz").exists(): np.savez_compressed(res / "segments_posthoc" / "noise.npz", **{dbk: np.concatenate([segment_noise(r, cfg) for r in recs]) for dbk, recs in R.items()})
    tasks = [(k, s, cfg) for k in ("lgbm:base", "cnn:base") for s in cfg["seeds"]["main"]]; workers = workers or cfg["train"]["workers"]; t0 = time.time(); n = 0
    with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn")) as ex:
        futs = [ex.submit(_v5b_worker, t) for t in tasks]
        for f in as_completed(futs):
            key, seed, status, sec = f.result(); n += 1; log(cfg, f"[{n}/{len(tasks)}] posthoc confidence {key} s{seed}: {status[:300]} ({sec:.0f}s)")
            if status.startswith("ERROR"): raise RuntimeError(status)
