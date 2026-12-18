"""Loading of saved models (addendum v5: inference only). An 'arm' is (architecture, variant, results directory of the protocol that trained it)."""
from __future__ import annotations
import pickle
from pathlib import Path
import torch
from ..config import ROOT
from ..models.cnn import build_model
from ..training.pool import VARIANTS
from ..training.trainer import TorchPredictor

# arm key -> (arch, variant, results directory holding models/). Keys follow the analysis convention <arch>:<variant>.
ARMS = {
    "lgbm:base": ("lgbm", "base", "results"), "lgbm:JX": ("lgbm", "JX", "results"), "lgbm:ROCTM": ("lgbm", "ROCTM", "results_v3"), "lgbm:RJXTM": ("lgbm", "RJXTM", "results_v3"),
    "cnn:base": ("cnn", "base", "results_v2"), "cnn:JX": ("cnn", "JX", "results_v2"), "cnn:ROCTM": ("cnn", "ROCTM", "results_v3"), "cnn:RJXTM": ("cnn", "RJXTM", "results_v3"),
    "tiny:base": ("tiny", "base", "results"), "tiny:JX": ("tiny", "JX", "results"), "tiny:ROCTM": ("tiny", "ROCTM", "results_v4"),
    "resnet:base": ("resnet", "base", "results"), "resnet:JX": ("resnet", "JX", "results"), "resnet:ROCTM": ("resnet", "ROCTM", "results_v4"),
}

def load_arm(key: str, seed: int):
    """Returns (predictor with .roc/.tm set, n_out, align). Nothing is trained or tuned."""
    arch, variant, d = ARMS[key]; v = VARIANTS[variant]; n_out = 5 if v["x"] else 4; tm = bool(v.get("tm", False)); roc = bool(v.get("roc", False))
    mdir = Path(ROOT) / d / "models"
    if arch == "lgbm": pred = pickle.load(open(mdir / f"lgbm_{variant}_s{seed}.pkl", "rb"))
    else:
        m = build_model(arch, n_out, 0.3, False, in_ch=2 if tm else 1); m.load_state_dict(torch.load(mdir / f"{arch}_{variant}_s{seed}.pt", map_location="cpu")); pred = TorchPredictor(m, n_out, tm=tm)
    pred.tm = tm; pred.roc = roc
    return pred, n_out, "snap" if v["align"] == "snap" else "ref"
