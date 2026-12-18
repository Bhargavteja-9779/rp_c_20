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
