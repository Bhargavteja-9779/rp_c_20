#!/usr/bin/env python
"""Build the manuscript DOCX (and PDF via LibreOffice) from manuscript_template.md + machine-written result files.
No result number is typed by hand: every {{...}} placeholder is resolved from results/*.json; unresolved placeholders abort the build.

Template syntax
  # Heading 1 | ## Heading 2 | blank-line separated paragraphs | **bold** | *italic* | x_{sub} | x^{sup}
  [@key1;key2]                     citation (numbered by order of first appearance; keys from results/citations/references_verified.json)
  {{M2|...}} / {{S2|...}}          same as M / S but read from results_v2/ (post-hoc re-run)
  {{ML|...}} / {{SL|...}}          same as M / S but read from results_lgbmctl/ (post-hoc LightGBM controls)
  {{M|db|method|mode|field|fmt}}   metrics.json            {{S|ctype|db|tag|mode|field|fmt}}  statistics.json (field: estimate, ci, p_holm, p_boot, rank_biserial, wilcoxon_p_holm)
  {{A|dotted.path|fmt}} audit.json {{E|dotted.path|fmt}}   efficiency.json   {{N|method|noisekey|mode|fmt}} noise_robustness.json   {{X|method|db|mode|class|field|fmt}} error_decomposition.json   {{P|dotted.path|fmt}} posthoc_results.json   {{D|name|fmt}} derived.py values
  [[fig:name]] / [[tab:name]] = cross-reference number   <<fig:filename_without_ext|Caption>>   <<tab:name|Caption>>   (tables are produced by tables_manuscript.py)
"""
import json, re, subprocess, sys
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

import os
ROOT = Path(__file__).resolve().parents[1]; RES = Path(os.environ.get("ECGDET_RESULTS", ROOT / "results")); FIG = Path(os.environ.get("ECGDET_FIGURES", ROOT / "figures"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

def jl(p): return json.load(open(p)) if Path(p).exists() else None

class Ctx:
    def __init__(self):
        self.M, self.S, self.A, self.E, self.N = (jl(RES / f) for f in ["metrics.json", "statistics.json", "audit/audit.json", "efficiency.json", "noise_robustness.json"])
        self.X, self.P, self.SH, self.PR, self.V, self.B = (jl(RES / f) for f in ["error_decomposition.json", "posthoc_results.json", "shift_curves.json", "per_record_error.json", "vfp_by_record.json", "bbb_composition.json"])
        self.JK = jl(RES / "jackknife.json")
        cv = {}
        for f in ("dev_baseline_cv.json", "dev_baseline_cv_r67.json"):
            d = jl(RES / f)
            if d: cv.update({k: v for k, v in d["results"].items()})
        self.CV = cv
        from types import SimpleNamespace
        V2 = RES.parent / "results_v2" if (RES.parent / "results_v2").exists() else RES / "v2"; self.v2 = SimpleNamespace(M=jl(V2 / "metrics.json"), S=jl(V2 / "statistics.json"))
        LC = RES.parent / "results_lgbmctl" if (RES.parent / "results_lgbmctl").exists() else RES / "lgbm_controls"; self.lc = SimpleNamespace(M=jl(LC / "metrics.json"), S=jl(LC / "statistics.json"))
        V3 = RES.parent / "results_v3" if (RES.parent / "results_v3").exists() else RES / "v3"; self.v3 = SimpleNamespace(M=jl(V3 / "metrics.json"), S=jl(V3 / "statistics.json"), CVL=jl(V3 / "dev_cv_lgbm.json"), CVC=jl(V3 / "dev_cv_cnn.json"), R=jl(V3 / "roc_offsets.json"), V=jl(V3 / "vfp_by_record.json"), W=jl(V3 / "posthoc_template_swap.json"))
        V4 = RES.parent / "results_v4" if (RES.parent / "results_v4").exists() else RES / "v4"; self.v4 = SimpleNamespace(M=jl(V4 / "metrics.json"), S=jl(V4 / "statistics.json"), LI=jl(V4 / "loss_indicator.json"))
        V5 = RES.parent / "results_v5" if (RES.parent / "results_v5").exists() else RES / "v5"; self.v5 = SimpleNamespace(M=jl(V5 / "metrics.json"), S=jl(V5 / "statistics.json"), REF=jl(V5 / "referral.json"), BL=jl(V5 / "referral_baselines.json"))
        V6 = RES.parent / "results_v6" if (RES.parent / "results_v6").exists() else RES / "v6"; self.v6 = SimpleNamespace(M=jl(V6 / "metrics.json"), S=jl(V6 / "statistics.json"), REF=jl(V6 / "referral.json"), BL=jl(V6 / "referral_baselines.json"), HYP=jl(V6 / "hypotheses_v6.json"), COH=jl(V6 / "cohort.json"), PP=jl(V6 / "per_patient.json"), LOO=jl(V6 / "loo_posthoc.json"), LOOR=jl(V6 / "loo_referral_posthoc.json"))
        self.refs = {r["key"]: r for r in jl(RES / "citations" / "references_verified.json")}
        self.order: list[str] = []
        import derived; self.D = derived.compute(self)
    def cite(self, keys):
        nums = []
        for k in keys:
            if k not in self.refs: raise KeyError(f"unknown reference key {k}")
            if self.refs[k]["status"] != "VERIFIED": raise ValueError(f"reference {k} is not verified: {self.refs[k]['status']}")
            if k not in self.order: self.order.append(k)
            nums.append(self.order.index(k) + 1)
        nums = sorted(set(nums)); out, i = [], 0
        while i < len(nums):                                   # compress runs 1,2,3 -> 1-3
            j = i
            while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1: j += 1
            out.append(f"{nums[i]}–{nums[j]}" if j - i >= 2 else ",".join(str(n) for n in nums[i:j + 1])); i = j + 1
        return "[" + ",".join(out) + "]"

def fmt(v, f):
    if v is None: raise ValueError("value is None")
    if f == "p":
        return "<0.001" if v < 0.001 else f"{v:.3f}"
    if f == "pct": return f"{100 * v:.1f}%"
    if f.endswith("d") and "," in f: return format(int(v), f)
    return format(v, f)

def dotted(d, path):
    for k in (path.split("/") if "/" in path else path.split(".")):                # use "/" when a key itself contains a dot
        d = d[int(k)] if isinstance(d, list) else d[k]
    return d

def resolve(ctx: Ctx, spec: str) -> str:
    p = spec.split("|"); t = p[0]
    if t in ("M2", "S2"):                                             # same syntax as M / S, resolved from results_v2/ (post-hoc stronger-regularisation re-run)
        ctx, p[0] = ctx.v2, t[0]; spec = "|".join(p); t = p[0]
    if t in ("M3", "S3"):                                             # same syntax as M / S, resolved from results_v3/ (v3 addendum: record-relative representation)
        ctx, p[0] = ctx.v3, t[0]; spec = "|".join(p); t = p[0]
    if t in ("M4", "S4"):                                             # same syntax as M / S, resolved from results_v4/ (addendum v4: online operation, other architectures)
        ctx, p[0] = ctx.v4, t[0]; spec = "|".join(p); t = p[0]
    if t in ("ML", "SL"):                                             # same syntax as M / S, resolved from results_lgbmctl/ (post-hoc LightGBM controls)
        ctx, p[0] = ctx.lc, t[0]; spec = "|".join(p); t = p[0]
    if t == "M":
        v = ctx.M[p[1]][p[2]][p[3]]; v = dotted(v, p[4]) if "." in p[4] else v[p[4]]; return fmt(v, p[5])
    if t == "V3": return fmt(dotted(ctx.v3.V[p[1]][p[2]], p[3]), p[4])                 # {{V3|db|method|dotted.path|fmt}} results_v3/vfp_by_record.json
    if t == "W3": return fmt(dotted(ctx.v3.W[f"{p[1]}|{p[2]}"], p[3]), p[4])                    # {{W3|db|arch|field|fmt}} results_v3/posthoc_template_swap.json (template-swap test)
    if t == "Q5": return fmt(dotted(ctx.v5.REF, p[1]), p[2])                            # {{Q5|dotted/path|fmt}} results_v5/referral.json (H16, self-check referral)
    if t == "M5": return fmt(ctx.v5.M[f"{p[1]}|{p[2]}"][p[3]], p[4])                  # {{M5|arm|mode|field|fmt}} results_v5/metrics.json (fresh database; arm e.g. lgbm:base, cnn:JX+T)
    if t == "S5":                                                                      # {{S5|ctype|mode|metric|field|fmt}} results_v5/statistics.json (H15, fresh database)
        hits = [x for x in ctx.v5.S if x["ctype"] == p[1] and x["mode"] == p[2]]
        if len(hits) != 1: raise KeyError(f"statistic {spec}: {len(hits)} matches")
        v = hits[0][p[3]]
        return f"{v['ci_lo']:{p[5]}}, {v['ci_hi']:{p[5]}}" if p[4] == "ci" else fmt(v[p[4]], p[5])
    if t == "Q6": return fmt(dotted(ctx.v6.REF, p[1]), p[2])                            # {{Q6|dotted/path|fmt}} results_v6/referral.json (H18, wearable patch)
    if t == "M6": return fmt(ctx.v6.M[f"{p[1]}|{p[2]}"][p[3]], p[4])                  # {{M6|arm|mode|field|fmt}} results_v6/metrics.json (wearable patch)
    if t == "S6":                                                                      # {{S6|ctype|mode|metric|field|fmt}} results_v6/statistics.json (H17, wearable patch)
        hits = [x for x in ctx.v6.S if x["ctype"] == p[1] and x["mode"] == p[2]]
        if len(hits) != 1: raise KeyError(f"statistic {spec}: {len(hits)} matches")
        v = hits[0][p[3]]
        return f"{v['ci_lo']:{p[5]}}, {v['ci_hi']:{p[5]}}" if p[4] == "ci" else fmt(v[p[4]], p[5])
    if t == "L4": return fmt(dotted(ctx.v4.LI, p[1]), p[2])                            # {{L4|dotted.path|fmt}} results_v4/loss_indicator.json (H14)
    if t == "R3": return fmt(ctx.v3.R[p[1]][p[2]][p[3]], p[4])                       # {{R3|db|detector|field|fmt}} results_v3/roc_offsets.json
    if t == "B": return fmt(ctx.B["per_record"][p[1]][p[2]], p[3])                       # {{B|record|field|fmt}} bbb_composition.json
    if t == "BT": return fmt(ctx.B["totals"][p[1]][p[2]], p[3])
    if t == "V": return fmt(dotted(ctx.V[p[1]][p[2]], p[3]), p[4])                     # {{V|db|method|dotted.path|fmt}} vfp_by_record.json
    if t == "A": return fmt(dotted(ctx.A, p[1]), p[2])
    if t == "E": return fmt(dotted(ctx.E, p[1]), p[2])
    if t == "D": return fmt(ctx.D[p[1]], p[2])
    if t == "P": return fmt(dotted(ctx.P, p[1]), p[2])
    if t == "X": return fmt(ctx.X[p[1]][p[2]][p[3]][p[4]][p[5]], p[6])           # {{X|method|db|mode|class|field|fmt}}
    if t == "N": return fmt(ctx.N[p[1]][p[2]][p[3]]["f1_sv"], p[4])
    if t == "S":
        ct, db, tag, mode, field, f = p[1:7]
        side = "B" if ct.startswith(("C1", "S1", "H9")) else "A"                  # C1/S1 compare annotation (A) with a detector mode (B): the mode is on side B
        hits = [s for s in ctx.S if s["ctype"] == ct and s["db"] == db and s["tag"] == tag and s[side].split("@")[1] == mode]
        if len(hits) != 1: raise KeyError(f"statistic {spec}: {len(hits)} matches")
        s = hits[0]
        if field == "ci": return f"{s['ci_lo']:{f}}, {s['ci_hi']:{f}}"
        return fmt(s[field], f)
    raise ValueError(spec)

INLINE = re.compile(r"(\*\*.+?\*\*|\*.+?\*|_\{.+?\}|\^\{.+?\})")
def add_runs(par, text, size=None, base_bold=False):
    for chunk in INLINE.split(text):
        if not chunk: continue
        if chunk.startswith("**"):
            for part in re.split(r"(_\{[^}]*\}|\^\{[^}]*\})", chunk[2:-2]):
                if not part: continue
                if part.startswith("_{"): r = par.add_run(part[2:-1]); r.font.subscript = True
                elif part.startswith("^{"): r = par.add_run(part[2:-1]); r.font.superscript = True
                else: r = par.add_run(part)
                r.bold = True
                if size: r.font.size = Pt(size)
            continue
        elif chunk.startswith("*"): r = par.add_run(chunk[1:-1]); r.italic = True; r.bold = base_bold
        elif chunk.startswith("_{"): r = par.add_run(chunk[2:-1]); r.font.subscript = True; r.bold = base_bold
        elif chunk.startswith("^{"): r = par.add_run(chunk[2:-1]); r.font.superscript = True; r.bold = base_bold
        else: r = par.add_run(chunk); r.bold = base_bold
        if size: r.font.size = Pt(size)

def set_cell_border(cell, **kw):
    tcPr = cell._tc.get_or_add_tcPr(); b = tcPr.find(qn("w:tcBorders"))
    if b is None: b = OxmlElement("w:tcBorders"); tcPr.append(b)
    for edge, val in kw.items():
        el = OxmlElement(f"w:{edge}"); el.set(qn("w:val"), val.get("val", "single")); el.set(qn("w:sz"), str(val.get("sz", 4))); el.set(qn("w:color"), "000000"); b.append(el)

def add_table(doc, rows, header, widths=None, size=7.5):
    t = doc.add_table(rows=1, cols=len(header)); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]; c.text = ""; add_runs(c.paragraphs[0], str(h), size, base_bold=True); set_cell_border(c, top={"sz": 8}, bottom={"sz": 6})
    for r in rows:
        cells = t.add_row().cells
        for i, v in enumerate(r): cells[i].text = ""; add_runs(cells[i].paragraphs[0], str(v), size)
    for c in t.rows[-1].cells: set_cell_border(c, bottom={"sz": 8})
    trPr = t.rows[0]._tr.get_or_add_trPr(); h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); trPr.append(h)          # repeat the header row on every page
    for row in t.rows:
        trPr = row._tr.get_or_add_trPr(); cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trPr.append(cs)
    for c in t.rows[0].cells:
        for p in c.paragraphs: p.paragraph_format.keep_with_next = True
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs: p.paragraph_format.space_after = Pt(0); p.paragraph_format.space_before = Pt(0)
    if len(rows) <= 10:                                                                                  # short tables stay on one page
        for row in t.rows[:-1]:
            for c in row.cells:
                for p in c.paragraphs: p.paragraph_format.keep_with_next = True
    if widths:
        t.autofit = False
        for i, w in enumerate(widths): t.columns[i].width = Inches(w)
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Inches(w)
    return t

def page_number_footer(doc):
    p = doc.sections[0].footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = p.add_run()
    for tag, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag: e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), tag)
        else: e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt
        r._r.append(e)

def add_line_numbers(doc):
    sp = doc.sections[0]._sectPr; ln = OxmlElement("w:lnNumType"); ln.set(qn("w:countBy"), "1"); ln.set(qn("w:restart"), "continuous"); sp.append(ln)

def reference_text(r) -> str:
    au = r.get("authors") or [r.get("first_author", "")]
    def short(a): 
        fam, _, giv = a.partition(", "); ini = "".join(w[0] + "." for w in re.split(r"[\s\-]+", giv) if w and w[0].isalpha()); return f"{fam} {ini}".strip()
    names = ", ".join(short(a) for a in au[:6]) + (" et al." if len(au) > 6 else "")
    ven = (r.get("venue") or "").replace("&amp;", "&"); vol = f" {r['volume']}" if r.get("volume") else ""; iss = f"({r['issue']})" if r.get("issue") else ""; pg = f":{r['pages']}" if r.get("pages") else ""
    doi = r.get("doi") or ""; doi = f" https://doi.org/{doi}" if doi.startswith("10.") else (f" {doi}" if doi else "")
    return f"{names} ({r.get('year')}) {r['title'].replace('&amp;', '&')}. {ven}{vol}{iss}{pg}.{doi}".replace("..", ".")

def _new_doc():
    doc = Document(); st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(11); st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    for s in doc.sections: s.left_margin = s.right_margin = Cm(2.5); s.top_margin = s.bottom_margin = Cm(2.5)
    for name, size in (("Heading 1", 14), ("Heading 2", 12), ("Heading 3", 11)):
        h = doc.styles[name]; h.font.name = "Times New Roman"; h.font.size = Pt(size); h.font.bold = True; h.font.color.rgb = RGBColor(0, 0, 0); h.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    page_number_footer(doc); add_line_numbers(doc); return doc

DIRECTIVE = re.compile(r"<<(fig|tab|stab):([^|>]+)(?:\||>>)")

def _labels(main_text: str, supp_text: str) -> dict:
    """Numbering by order of appearance: the main paper gets Fig. 1.. / Table 1.., the supplement Fig. S1.. / Table S1.. (tables built from <<tab:..>> and <<stab:..>> share one counter). [[fig:name]], [[tab:name]] and [[stab:name]] resolve across both documents."""
    lab = {}
    for text, pre in ((main_text, ""), (supp_text, "S")):
        nf = nt = 0
        for m in DIRECTIVE.finditer(text):
            kind, name = m.groups()
            if kind == "fig":
                if ("fig", name) not in lab: nf += 1; lab[("fig", name)] = f"Fig. {pre}{nf}"
            elif ("tab", name) not in lab: nt += 1; lab[("tab", name)] = f"Table {pre}{nt}"
    return lab

def _render(ctx, lab, template_text, title, authors_block, abstract, keywords, declarations, SUPP, ref_range=None, ref_heading="References", cited_log=None):
    """Render one document (main paper or supplement). Returns (doc, cited keys in order of first citation within this document)."""
    doc = _new_doc(); cited: list[str] = []
    def para(text, align=None, bold=False, size=None, space=6, italic=False):
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(space); p.paragraph_format.line_spacing = 1.15
        if align: p.alignment = align
        add_runs(p, text, size, base_bold=bold)
        if italic:
            for r in p.runs: r.italic = True
        return p
    def sub(text):
        text = re.sub(r"\[\[(fig|tab|stab):([^\]]+)\]\]", lambda m: lab[("fig" if m.group(1) == "fig" else "tab", m.group(2))], text)
        text = re.sub(r"\{\{(.+?)\}\}", lambda m: resolve(ctx, m.group(1)), text)
        def cite(m):
            keys = [k.strip().lstrip("@") for k in m.group(1).split(";")]
            for k in keys:
                if k not in cited: cited.append(k)
            return ctx.cite(keys)
        return re.sub(r"\[@([^\]]+)\]", cite, text)
    t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = t.add_run(title); r.bold = True; r.font.size = Pt(16)
    for a in authors_block: para(a, WD_ALIGN_PARAGRAPH.CENTER, size=10.5, space=2)
    doc.add_paragraph()
    if abstract: para("**Abstract**", space=2); para(sub(abstract), space=4); para(f"**Keywords:** {keywords}", space=10)
    figs = tabs = 0; buf: list[str] = []
    def flush():
        nonlocal buf
        if buf: para(sub(" ".join(buf))); buf = []
    import tables_manuscript as TM
    for line in template_text.splitlines():
        s = line.strip()
        if not s: flush(); continue
        if s.startswith("<!--"): continue
        m = re.match(r"<<(fig|tab):([^|>]+)\|(.+)>>$", s); ms = re.match(r"<<stab:([^|>]+)>>$", s)
        if m or ms:
            flush()
            if ms:
                name = ms.group(1); cap, header, rows, widths = SUPP[name]; cap = sub(cap); kind = "tab"
            else:
                kind, name, cap = m.groups(); cap = sub(cap)
            label = lab[("fig" if kind == "fig" else "tab", name)]
            if kind == "fig":
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run().add_picture(str(FIG / f"{name}.png"), width=Inches(6.2))
                p.paragraph_format.keep_with_next = True; para(f"**{label}** {cap}", size=9.5, space=10)
            else:
                para(f"**{label}** {cap}", size=9.5, space=2).paragraph_format.keep_with_next = True
                if not ms: header, rows, widths = TM.TABLES[name](ctx, sub)
                add_table(doc, rows, header, widths); doc.add_paragraph().paragraph_format.space_after = Pt(4)
            continue
        if s.startswith("## "): flush(); doc.add_heading(sub(s[3:]), level=2); continue
        if s.startswith("# "): flush(); doc.add_heading(sub(s[2:]), level=1); continue
        if s.startswith("- "): flush(); p = doc.add_paragraph(style="List Bullet"); add_runs(p, sub(s[2:])); p.paragraph_format.space_after = Pt(2); continue
        buf.append(s)
    flush()
    for head, body in declarations: doc.add_heading(head, level=2); para(sub(body))
    doc.add_heading(ref_heading, level=1)
    for k in sorted(cited, key=ctx.order.index):
        i = ctx.order.index(k) + 1; p = para(f"[{i}] {reference_text(ctx.refs[k])}", size=9.5, space=3); p.paragraph_format.left_indent = Cm(0.8); p.paragraph_format.first_line_indent = Cm(-0.8)
    return doc, cited

def build(main_template: Path, supp_template: Path, out_main: Path, out_supp: Path, title: str, authors_block: list[str], abstract: str, keywords: str, declarations: list[tuple[str, str]], SUPP: dict, supp_title: str, supp_declarations=None):
    """Main paper and separate supplementary material from one context: citation numbers are shared (the main paper cites first, so its numbers are 1..n; the supplement re-uses them and continues after n for references only it cites)."""
    ctx = Ctx(); mt, st_ = Path(main_template).read_text(), Path(supp_template).read_text(); lab = _labels(mt, st_)
    doc_m, cited_m = _render(ctx, lab, mt, title, authors_block, abstract, keywords, declarations, SUPP)
    doc_s, cited_s = _render(ctx, lab, st_, supp_title, authors_block, None, None, supp_declarations or [], SUPP, ref_heading="References cited in the supplement (numbers as in the main paper; references first cited here continue the numbering)")
    for out, doc in ((out_main, doc_m), (out_supp, doc_s)): Path(out).parent.mkdir(parents=True, exist_ok=True); doc.save(out)
    unresolved = [k for k in ctx.order if ctx.refs[k]["status"] != "VERIFIED"]; assert not unresolved
    ctx.cited_main, ctx.cited_supp = cited_m, cited_s; return ctx

def to_pdf(docx: Path):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(docx.parent), str(docx)], check=True, capture_output=True, timeout=240)

if __name__ == "__main__":
    import manuscript_meta as MM
    here = Path(__file__).parent; out_main = Path(sys.argv[1]); out_supp = Path(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "pdf" else out_main.with_name("Supplementary_Material.docx")
    ctx = build(here / "manuscript_template_main.md", here / "manuscript_template_supp.md", out_main, out_supp, MM.TITLE, MM.AUTHORS, MM.ABSTRACT, MM.KEYWORDS, MM.DECLARATIONS, MM.SUPP, MM.SUPP_TITLE, getattr(MM, "SUPP_DECLARATIONS", None))
    print("references cited: main", len(ctx.cited_main), "supplement", len(ctx.cited_supp), "total", len(ctx.order))
    if "pdf" in sys.argv[2:]: to_pdf(out_main); to_pdf(out_supp)
