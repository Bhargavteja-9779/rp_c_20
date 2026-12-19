"""Configuration loading (YAML with quick/full overlay), seeding and hardware detection."""
from __future__ import annotations
import copy, os, random
from pathlib import Path
import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[2]  # project/

def _merge(a: dict, b: dict) -> dict:
    out = copy.deepcopy(a)
    for k, v in b.items():
        out[k] = _merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out

def load_config(mode: str = "full") -> dict:
    cfg = yaml.safe_load(open(ROOT / "config" / "default.yaml"))
    if mode != "full":
        cfg = _merge(cfg, yaml.safe_load(open(ROOT / "config" / f"{mode}.yaml")))
    cfg["mode"] = mode
    # quick: separate results *and* cache; v2 (stronger neural recipe, post-hoc): separate results/models, shared record cache with the full run
    out = {"full": "results", "quick": "results_quick", "v2": "results_v2", "lgbmctl": "results_lgbmctl", "v3": "results_v3", "v4": "results_v4", "v5": "results_v5", "v6": "results_v6"}[mode]
    for k, v in cfg["paths"].items():
        if k == "raw" or (mode in ("v2", "lgbmctl", "v3", "v4", "v5", "v6") and k == "cache"): cfg["paths"][k] = str(ROOT / v)
        else: cfg["paths"][k] = str(ROOT / v.replace("results", out, 1))
    for p in cfg["paths"].values():
        if not p.endswith("raw"):
            Path(p).mkdir(parents=True, exist_ok=True)
    return cfg

def set_seed(seed: int) -> None:
    random.seed(seed); np.random.seed(seed)
    try:
        import torch
        torch.manual_seed(seed)
        if torch.cuda.is_available(): torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass

def get_device(prefer: str | None = None):
    """CPU / CUDA / Apple-Silicon MPS autodetection (no NVIDIA assumed)."""
    import torch
    if prefer: return torch.device(prefer)
    if torch.cuda.is_available(): return torch.device("cuda")
    if getattr(torch.backends, "mps", None) and torch.backends.mps.is_available(): return torch.device("mps")
    return torch.device("cpu")

def hardware_report() -> dict:
    import platform, torch
    return {"platform": platform.platform(), "cpu_count": os.cpu_count(), "torch": torch.__version__,
            "cuda": torch.cuda.is_available(), "mps": bool(getattr(torch.backends, "mps", None) and torch.backends.mps.is_available())}
