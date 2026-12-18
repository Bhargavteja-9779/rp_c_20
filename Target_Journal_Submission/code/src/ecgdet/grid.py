"""Experiment grid: which (model, variant, seed) combinations are trained/evaluated (fixed ex ante)."""
from __future__ import annotations

def build_tasks(cfg: dict) -> list[dict]:
    main, abl = cfg["seeds"]["main"], cfg["seeds"]["ablation"]; quick = cfg["mode"] == "quick"
    T = []
    if cfg["mode"] == "lgbmctl":                                               # post-hoc controls for LightGBM (3 seeds; no test-time ensembling, as for the DAT variant JX of the classical models)
        for v in ("U", "CA", "DIL"):
            for s in abl: T.append(dict(id=f"lgbm_{v}_s{s}", kind="lgbm", arch="lgbm", variant=v, seed=s, tta=False, noise=False, shift=False))
        return T
    if cfg["mode"] == "v3":                                                    # record-relative representation; M = ROCTM selected on DS1-only CV (experiments/PREREGISTRATION_ADDENDUM_v3.md; results_v3/dev_cv_lgbm.json)
        def add3(arch, variant, seeds, tta):
            for s in seeds: T.append(dict(id=f"{arch}_{variant}_s{s}", kind="torch" if arch == "cnn" else "lgbm", arch=arch, variant=variant, seed=s, tta=tta, noise=False, shift=False))
        add3("lgbm", "ROCTM", main, False)
        for v in ("ROC", "TM"): add3("lgbm", v, abl, False)                      # leave-one-component-out ablations
        add3("lgbm", "RJXTM", main, False)                                      # M + detector-aware training (J+X): declared candidate arm; seeds 11-33 were run with the ablations, 44 and 55 were added afterwards to complete the five pre-registered main seeds (deviation 14)
        add3("cnn", "ROCTM", main, True)
        for v in ("ROC", "TM"): add3("cnn", v, abl, True)
        add3("cnn", "RJXTM", main, True)                                        # post-hoc extension (after the LightGBM and CNN-M test results were seen; deviation 14): CNN version of the best LightGBM arm, five main seeds
        return T
    if cfg["mode"] == "v4":                                                    # addendum v4: H13 (ROC+TM for ResNet-1D and TinyDS, v1 recipe, 5 main seeds) and H12 (online/causal evaluation of the saved v3 ROC+TM models; no training)
        for arch in ("tiny", "resnet"):
            for s in main: T.append(dict(id=f"{arch}_ROCTM_s{s}", kind="torch", arch=arch, variant="ROCTM", seed=s, tta=True, noise=False, shift=False))
        for arch in ("cnn", "lgbm"):
            for s in main: T.append(dict(id=f"{arch}_ROCTMonline_s{s}", kind="online", arch=arch, variant="ROCTMonline", seed=s, tta=False, noise=False, shift=False))
        return T
    if cfg["mode"] == "v2":                                                    # post-hoc stronger-baseline analysis: neural arms only, no noise / shift curves, no ResNet
        def add2(arch, variant, seeds):
            for s in seeds: T.append(dict(id=f"{arch}_{variant}_s{s}", kind="torch", arch=arch, variant=variant, seed=s, tta=True, noise=False, shift=False))
        for v in ("base", "JX"): add2("cnn", v, main)
        for v in ("base", "JX"): add2("tiny", v, main)
        for v in ("J", "X", "U", "CA", "DIL"): add2("cnn", v, abl)
        return T
    def add(kind, arch, variant, seeds, tta=False, noise=False, shift=False):
        for s in seeds:
            T.append(dict(id=f"{arch}_{variant}_s{s}", kind=kind, arch=arch, variant=variant, seed=s, tta=tta, noise=noise, shift=shift))
    # --- main comparison (5 seeds): standard vs DAT for each architecture family
    add("torch", "cnn", "base", main, tta=True, noise=True, shift=True)
    add("torch", "cnn", "JX", main, tta=True, noise=True, shift=True)
    add("torch", "tiny", "base", main, tta=True); add("torch", "tiny", "JX", main, tta=True)
    add("lgbm", "lgbm", "base", main, tta=True); add("lgbm", "lgbm", "JX", main, tta=True)
    add("logreg", "logreg", "base", main[:1], tta=True); add("logreg", "logreg", "JX", main[:1], tta=True)
    if not quick:
        add("torch", "resnet", "base", main, tta=True); add("torch", "resnet", "JX", main, tta=True)
        # --- ablations and controls (3 seeds)
        add("torch", "cnn", "J", abl, tta=True); add("torch", "cnn", "X", abl, tta=True)
        add("torch", "cnn", "U", abl, tta=True, noise=False)
        add("torch", "cnn", "CA", abl, tta=True, noise=True, shift=True)
        add("torch", "cnn", "DIL", abl, tta=True, noise=True, shift=True)
    return T

def noise_modes() -> list[str]:
    return ["annotation", "xqrs", "pantompkins1985", "hamilton2002", "elgendi2010"]
