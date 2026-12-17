"""Training pool: window sampling for the variants (base, J, JX, X, U, CA, DIL) incl. detector-aware training (DAT)."""
from __future__ import annotations
import numpy as np
from ..preprocessing.windows import pad_signal, rr_features, PAD
from ..preprocessing.matching import match
from ..preprocessing.signal import snap_to_fiducial
from ..preprocessing.record_rel import roc_offset, template_of

VARIANTS = {
    "base": dict(align="ref", jitter=None, x=False),
    "J":    dict(align="ref", jitter="emp", x=False),
    "JX":   dict(align="ref", jitter="emp", x=True),
    "X":    dict(align="ref", jitter=None, x=True),
    "U":    dict(align="ref", jitter="uni", x=True),
    "CA":   dict(align="snap", jitter=None, x=False),
    "DIL":  dict(align="dil", jitter=None, x=True),
    # v3 (record-relative representation, results/deviations.md item 14): roc = label-free record-level offset calibration, tm = record template + template-relative inputs
    "ROC":   dict(align="ref", jitter=None, x=False, roc=True),
    "TM":    dict(align="ref", jitter=None, x=False, tm=True),
    "ROCTM": dict(align="ref", jitter=None, x=False, roc=True, tm=True),
    "TMX":   dict(align="ref", jitter=None, x=True, tm=True),
    "JXTM":  dict(align="ref", jitter="emp", x=True, tm=True),
    "RJX":   dict(align="ref", jitter="emp", x=True, roc=True),
    "RJXTM": dict(align="ref", jitter="emp", x=True, roc=True, tm=True),
}

def _rr_unsorted(pos: np.ndarray, fs: int) -> np.ndarray:
    o = np.argsort(pos, kind="stable"); rr = np.empty((len(pos), 7), dtype=np.float32); rr[o] = rr_features(pos[o], fs); return rr

class TrainPool:
    def __init__(self, records: list, seen: list[str], cfg: dict, offset_pools: dict | None = None, offset_pools_roc: dict | None = None):
        self.cfg = cfg; self.fs = cfg["signal"]["fs"]; self.tol = int(round(cfg["matching"]["tol_ms"] * self.fs / 1000))
        self.left, self.right = cfg["window"]["left"], cfg["window"]["right"]; self.half = int(round(cfg["signal"]["snap_win_ms"] * self.fs / 1000))
        sigs, self.base, off = [], [], 0
        for r in records:
            p = pad_signal(r.sig); sigs.append(p); self.base.append(off); off += len(p)
        self.S = np.concatenate(sigs).astype(np.float32); self.records = records
        self.snapped, self.snap_cls = [], []
        for r in records:
            sn = snap_to_fiducial(r.bp, r.ref_pos, self.half) if len(r.ref_pos) else r.ref_pos
            o = np.argsort(sn, kind="stable"); self.snapped.append(sn[o]); self.snap_cls.append(r.ref_cls[o])
        # detector-derived pools: offsets (det - ref) per class, false-detection samples, DIL samples
        pools = {c: [] for c in range(5)}; poolsR = {c: [] for c in range(5)}
        self.fp_idx, self.fp_rr = [], []; self.dil_idx, self.dil_rr, self.dil_y = [], [], []; self.fp_idx_roc, self.fp_rec = [], []; self.o_ref = []
        for k, r in enumerate(records):
            o_ref = roc_offset(r.bp, r.ref_pos, self.half); self.o_ref.append(o_ref)
            for d in seen:
                dp = r.det[d]; dr, rd = match(r.ref_pos, dp, self.tol); m = dr >= 0; o_det = roc_offset(r.bp, dp, self.half)
                for c in range(5):
                    sel = m & (r.ref_cls == c)
                    if sel.any(): pools[c].append(dp[dr[sel]] - r.ref_pos[sel]); poolsR[c].append((dp[dr[sel]] + o_det) - (r.ref_pos[sel] + o_ref))
                rr = rr_features(dp, self.fs)
                un = np.where(rd < 0)[0]
                self.fp_idx.append(self.base[k] + PAD + dp[un]); self.fp_rr.append(rr[un]); self.fp_idx_roc.append(self.base[k] + PAD + dp[un] + o_det); self.fp_rec.append(np.full(len(un), k, dtype=np.int64))
                lab = np.full(len(dp), -1, dtype=np.int64); lab[un] = 4
                mm = np.where(rd >= 0)[0]; cl = r.ref_cls[rd[mm]]; ok = cl < 4; lab[mm[ok]] = cl[ok]
                keep = lab >= 0
                self.dil_idx.append(self.base[k] + PAD + dp[keep]); self.dil_rr.append(rr[keep]); self.dil_y.append(lab[keep])
        cat = lambda L, dt=None: np.concatenate(L) if L else np.zeros((0,), dtype=dt or np.int64)
        self.fp_idx_roc = cat(self.fp_idx_roc); self.fp_rec = cat(self.fp_rec)
        self.fp_idx = cat(self.fp_idx); self.fp_rr = np.concatenate(self.fp_rr) if len(self.fp_rr) else np.zeros((0, 7), np.float32)
        self.dil_idx = cat(self.dil_idx); self.dil_rr = np.concatenate(self.dil_rr) if len(self.dil_rr) else np.zeros((0, 7), np.float32); self.dil_y = cat(self.dil_y)
        def _fin(pl):
            allp = np.concatenate([np.concatenate(v) for v in pl.values() if v]) if any(pl.values()) else np.zeros(1, dtype=np.int64)
            op = {"all": allp}
            for c in range(4):
                v = np.concatenate(pl[c]) if pl[c] else np.zeros(0, dtype=np.int64)
                op[c] = v if len(v) >= 20 else allp
            return op
        if offset_pools is None: offset_pools = _fin(pools)
        self.offset_pools = offset_pools
        self.offset_pools_roc = offset_pools_roc if offset_pools_roc is not None else _fin(poolsR)
        sd = float(np.std(offset_pools["all"])); self.uni_half = int(np.ceil(np.sqrt(3.0) * sd))

    def _jitter(self, cls: np.ndarray, kind: str, rng, roc: bool = False) -> np.ndarray:
        if kind == "uni": return rng.integers(-self.uni_half, self.uni_half + 1, size=len(cls))
        d = np.zeros(len(cls), dtype=np.int64); P = self.offset_pools_roc if roc else self.offset_pools      # roc: residual offsets after record-level calibration
        for c in range(5):
            m = cls == c
            if m.any():
                pool = P[c if c < 4 else "all"]; d[m] = rng.choice(pool, size=int(m.sum()))
        return d

    def draw(self, variant: str, rng: np.random.Generator) -> dict:
        v = VARIANTS[variant]; I, R, Y, K = [], [], [], []; roc, tm = v.get("roc", False), v.get("tm", False); tmpl = []
        if v["align"] in ("ref", "snap"):
            for k, r in enumerate(self.records):
                pos = (self.snapped[k] if v["align"] == "snap" else r.ref_pos).astype(np.int64)
                cls = r.ref_cls if v["align"] == "ref" else self.snap_cls[k]
                if roc: pos = pos + self.o_ref[k]
                if v["jitter"]: pos = pos + self._jitter(cls, v["jitter"], rng, roc)
                rr = _rr_unsorted(pos, self.fs); m = cls < 4; ik = self.base[k] + PAD + pos[m]
                I.append(ik); R.append(rr[m]); Y.append(cls[m].astype(np.int64)); K.append(np.full(int(m.sum()), k, dtype=np.int64))
                if tm: tmpl.append(template_of(self.windows(ik)))                  # template from the record's own (calibrated, jittered) centres, as at test time
            if v["x"] and len(self.fp_idx): I.append(self.fp_idx_roc if roc else self.fp_idx); R.append(self.fp_rr); Y.append(np.full(len(self.fp_idx), 4)); K.append(self.fp_rec)
        else:                                                                       # DIL
            I.append(self.dil_idx); R.append(self.dil_rr); Y.append(self.dil_y); K.append(np.zeros(len(self.dil_y), dtype=np.int64))
        return {"idx": np.concatenate(I), "rr": np.concatenate(R).astype(np.float32), "y": np.concatenate(Y), "rid": np.concatenate(K), "tmpl": np.stack(tmpl) if tm else None}

    def inputs(self, d: dict, b=None):
        """Windows (n,252) and, for template variants, the per-sample record template (n,252) (else None)."""
        idx = d["idx"] if b is None else d["idx"][b]; w = self.windows(idx)
        if d["tmpl"] is None: return w, None
        return w, d["tmpl"][d["rid"] if b is None else d["rid"][b]]

    def windows(self, idx: np.ndarray) -> np.ndarray:
        return self.S[idx[:, None] + np.arange(-self.left, self.right)[None, :]]

def class_weights(y: np.ndarray, n_out: int, power: float = 0.5) -> np.ndarray:
    """(n_N / n_k)^power; power 0.5 is the pre-registered setting, 0 gives uniform weights."""
    n = np.bincount(y, minlength=n_out).astype(np.float64); n = np.maximum(n, 1)
    w = (n[0] / n) ** power
    if n_out == 5: w[4] = 1.0                                                  # pre-registered: X (non-beat) class weight = 1
    return w.astype(np.float32)
