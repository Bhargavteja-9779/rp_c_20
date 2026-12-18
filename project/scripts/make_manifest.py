#!/usr/bin/env python
"""Regenerate Target_Journal_Submission/MANIFEST.md: every file is listed with its size, except folders of machine-written per-run count files, which are summarised (count, total size)."""
from pathlib import Path
T = Path(__file__).resolve().parents[2] / "Target_Journal_Submission"
SUMMARISED = ["results/counts_v1", "results/lgbm_controls/counts", "results/v2/counts", "results/v3/counts", "results/v4/counts", "results/v5/counts", "results/v5/segments", "results/v5/segments_posthoc"]
def kb(n): return f"{n / 1e6:.2f} MB" if n >= 1e6 else f"{n / 1e3:.1f} kB"
rows, done = [], set()
for f in sorted(T.rglob("*")):
    if not f.is_file() or f.name == "MANIFEST.md" or "__pycache__" in f.parts: continue
    rel = f.relative_to(T).as_posix(); s = next((d for d in SUMMARISED if rel.startswith(d + "/")), None)
    if s:
        if s in done: continue
        done.add(s); files = [x for x in (T / s).rglob("*") if x.is_file()]
        rows.append((s + "/", f"`{s}/` ({len(files)} files: per-run confusion counts and run metadata)", kb(sum(x.stat().st_size for x in files)))); continue
    rows.append((rel, f"`{rel}`", kb(f.stat().st_size)))
body = "\n".join(f"| {r[1]} | {r[2]} |" for r in sorted(rows, key=lambda r: r[0]))
(T / "MANIFEST.md").write_text("# File manifest (generated; `Target_Journal_Submission/`)\n\nFolders with many machine-written files are summarised (count, total size); every other file is listed.\n\n| path | size |\n|---|---|\n" + body + "\n")
print(len(rows), "entries")
