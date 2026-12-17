#!/usr/bin/env python
"""POST HOC (exploratory, not in the addendum): is the record template used *as a record-specific signal*?  Inference-time intervention on the saved
ROC+TM models (nothing is re-trained): every annotation-centred test record is classified (i) with its own template (reproduces the stored result) and
(ii) with the template of a *different* record of the same database (record i gets the template of record i+1, cyclic, in the stored record order; ROC is
applied as in training).  If the models only used the template as a generic extra input, (ii) would match (i); a drop shows that the model reads the
record's own morphology.  Evaluated for the CNN and LightGBM ROC+TM models, main seeds, DS2 (record 202 excluded), SVDB and INCART.
Writes results_v3/posthoc_template_swap.json: pooled F1_SV (seed mean), its record-cluster bootstrap 95 % interval and the paired difference, and the
count of non-V beats predicted V.  No label is used to build any template."""
import sys, json, pickle
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np, torch
torch.set_num_threads(2)
from ecgdet.config import load_config
from ecgdet.data.records import records_for
from ecgdet.data.prepare import get_record
from ecgdet.models.cnn import build_model
from ecgdet.training.trainer import TorchPredictor
from ecgdet.preprocessing.windows import pad_signal, extract, rr_features
from ecgdet.preprocessing.record_rel import template_of
from ecgdet.evaluation.endtoend import centres_for
from ecgdet.evaluation.scoring import score_record, metrics_pooled
from ecgdet.statistics.stats import bootstrap_weights, pooled_metric

cfg = load_config("v3"); res = Path(cfg["paths"]["results"]); models = Path(cfg["paths"]["models"]); seeds = cfg["seeds"]["main"]
tol = int(round(cfg["matching"]["tol_ms"] * cfg["signal"]["fs"] / 1000)); half = int(round(cfg["signal"]["snap_win_ms"] * cfg["signal"]["fs"] / 1000))
L, R = cfg["window"]["left"], cfg["window"]["right"]; B, bseed = cfg["bootstrap"]["B"], cfg["bootstrap"]["seed"]

def load_pred(arch, seed):
    if arch == "lgbm":
        p = pickle.load(open(models / f"lgbm_ROCTM_s{seed}.pkl", "rb")); p.tm = True; p.roc = True; return p
    tc = cfg.get("train", {}); m = build_model("cnn", 4, tc.get("dropout", 0.3), tc.get("inorm", False), in_ch=2)
    m.load_state_dict(torch.load(models / f"cnn_ROCTM_s{seed}.pt", map_location="cpu")); p = TorchPredictor(m, 4, tm=True); p.roc = True; return p

out = {}
for dbk, db, split in (("ds2", "mitdb", "ds2"), ("svdb", "svdb", None), ("incartdb", "incartdb", None)):
    recs = [get_record(db, r, cfg) for r in records_for(db, cfg, split)]; n = len(recs)
    pre = []                                            # per record: padded signal, annotation-centred (ROC-shifted) centres, windows, own template, RR features
    for r in recs:
        c = centres_for(r, "annotation", "ref", half, True); sp = pad_signal(r.sig); w = extract(sp, c, L, R) if len(c) else np.zeros((0, L + R), np.float32)
        pre.append((c, w, template_of(w), rr_features(c, cfg["signal"]["fs"]) if len(c) else None))
    for arch in ("cnn", "lgbm"):
        C = {"own": [], "swap": []}; Fp = {"own": [], "swap": []}
        for seed in seeds:
            pred = load_pred(arch, seed); cs = {"own": [], "swap": []}; fs = {"own": [], "swap": []}
            for i, r in enumerate(recs):
                c, w, T_own, rr = pre[i]
                for arm, T in (("own", T_own), ("swap", pre[(i + 1) % n][2])):
                    if len(c) == 0: cs[arm].append(np.zeros((4, 6), np.int64)); fs[arm].append(np.zeros(5, np.int64)); continue
                    p = pred.predict_proba(np.stack([w, np.broadcast_to(T, w.shape)], 1), rr)
                    conf, fp = score_record(r.ref_pos, r.ref_cls, c, p.argmax(1), tol); cs[arm].append(conf); fs[arm].append(fp)
            for arm in cs: C[arm].append(np.stack(cs[arm])); Fp[arm].append(np.stack(fs[arm]))
            print(dbk, arch, seed, "done", flush=True)
        C = {k: np.stack(v) for k, v in C.items()}; Fp = {k: np.stack(v) for k, v in Fp.items()}            # [S,R,4,6], [S,R,5]
        W = bootstrap_weights(n, B, bseed); pt = {}; bt = {}
        for arm in C: pt[arm], bt[arm] = pooled_metric(C[arm], Fp[arm], "f1_sv", None, W)
        d = bt["own"] - bt["swap"]; row = {"n_records": n, "seeds": list(seeds), "f1_sv_own": float(pt["own"]), "f1_sv_swap": float(pt["swap"]), "diff_own_minus_swap": float(pt["own"] - pt["swap"]),
               "diff_ci95": [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))], "ci95_own": [float(np.percentile(bt["own"], 2.5)), float(np.percentile(bt["own"], 97.5))],
               "ci95_swap": [float(np.percentile(bt["swap"], 2.5)), float(np.percentile(bt["swap"], 97.5))]}
        for arm in C:                                                                                  # non-V beats predicted V, V correct (seed mean)
            cm = C[arm].sum(1); row[f"nonV_predicted_V_{arm}"] = float((cm[:, [0, 1, 3], 2].sum(1)).mean()); row[f"V_correct_{arm}"] = float(cm[:, 2, 2].mean()); row[f"V_total_{arm}"] = float(cm[:, 2, :].sum(1).mean())
        # sanity: own-template counts must equal the stored annotation-mode (no TTA) counts of the main run when the same records are used
        sf = res / "counts" / f"{arch}_ROCTM_s{seeds[0]}.npz"
        if sf.exists():
            z = np.load(sf); k = f"{dbk}|annotation|0|conf"
            if k in z:
                st = z[k]
                if dbk == "ds2": names = json.load(open(res / "counts" / "_records.json"))["ds2"]; keep = [j for j, nm in enumerate(names) if str(nm) != "202"]; st = st[keep]
                row["matches_stored_run"] = bool(st.shape == C["own"][0].shape and np.array_equal(st, C["own"][0]))
        out[f"{dbk}|{arch}"] = row; print(dbk, arch, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items() if k in ("f1_sv_own", "f1_sv_swap", "diff_own_minus_swap", "matches_stored_run")}, flush=True)
json.dump(out, open(res / "posthoc_template_swap.json", "w"), indent=1)
