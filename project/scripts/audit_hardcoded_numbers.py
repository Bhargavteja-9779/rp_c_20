#!/usr/bin/env python
"""Claim-evidence audit helper: lists every numeric literal in the manuscript templates that is NOT produced by a {{placeholder}}.
Section numbers, hypothesis/RQ labels, citation keys, years and figure/table cross-references are ignored; everything else must be justified
(design constants such as 'five seeds', threshold values fixed in the protocol, etc.). Output: results/audit/hardcoded_numbers.txt"""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; MAN = ROOT / "manuscript"
files = sorted(MAN.glob("manuscript_template_*.md")) + [MAN / "manuscript_meta.py"]
out = []
for f in files:
    txt = f.read_text()
    txt = re.sub(r"\{\{.*?\}\}", " <PH> ", txt, flags=re.S); txt = re.sub(r"\[@[^\]]*\]|\[\[[^\]]*\]\]", " ", txt); txt = re.sub(r"<<[^>]*>>", " ", txt)
    for n, line in enumerate(txt.splitlines(), 1):
        l = re.sub(r"^#+ [\d.]+", "", line)                              # heading numbers
        l = re.sub(r"\b(H|RQ|B|R|S|DS|v)\d+[a-z]?\b", " ", l)           # labels: H1, RQ3, B2, R3, DS1, v2
        l = re.sub(r"\b(19|20)\d\d\b", " ", l)                            # years
        l = re.sub(r"Sections? S?\d+(\.\d+)?|Sections [S\d–.]+|deviations? [\d–]+|\bS\d(\.\d+)?\b", " ", l)
        hits = re.findall(r"(?<![\w.])\d+(?:[.,]\d+)?(?:\s?%| ?Hz| ?ms| ?dB| ?s\b| ?min\b| ?h\b)?", l)
        if hits: out.append(f"{f.name}:{n}: {hits}  | {line.strip()[:150]}")
(ROOT / "results" / "audit").mkdir(parents=True, exist_ok=True)
(ROOT / "results" / "audit" / "hardcoded_numbers.txt").write_text("\n".join(out)); print(len(out), "lines with numeric literals outside placeholders")
