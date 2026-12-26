# -*- coding: utf-8 -*-
"""Gate A proof build v5 for B-lane stage 3 (work-zone fatal crashes, Traffic Injury Prevention).

Renders Manuscript_en_v5_TrafficInjuryPrevention.md and Appendix_en_v5_TrafficInjuryPrevention.md
into Word proofs (A4, 12 pt Times New Roman, tables with grid borders) and converts them to PDF
via Word COM so Gate A can render every page and read it.

Does not change any word, number, punctuation or table cell of the source Markdown.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

import win32com.client as win32
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-工作区致命事故")
SRC_MAIN = ROOT / "Manuscript_en_v5_TrafficInjuryPrevention.md"
SRC_APP = ROOT / "Appendix_en_v5_TrafficInjuryPrevention.md"
OUT_MAIN_DOCX = ROOT / "GateA_proof_Manuscript_en_v5_TrafficInjuryPrevention.docx"
OUT_MAIN_PDF = ROOT / "GateA_proof_Manuscript_en_v5_TrafficInjuryPrevention.pdf"
OUT_APP_DOCX = ROOT / "GateA_proof_Appendix_en_v5_TrafficInjuryPrevention.docx"
OUT_APP_PDF = ROOT / "GateA_proof_Appendix_en_v5_TrafficInjuryPrevention.pdf"
META_JSON = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round017_wz\stage3\gate_a_proof_v5_meta.json")

FONT = "Times New Roman"
BODY_PT = 12
SMALL_PT = 9
NOTE_PT = 10
REF_PT = 10.5


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def set_run_font(run, size=BODY_PT, bold=False, italic=False, color=None):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = RGBColor(*color)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), FONT)
    rFonts.set(qn("w:hAnsi"), FONT)
    rFonts.set(qn("w:eastAsia"), FONT)
    rFonts.set(qn("w:cs"), FONT)


def add_rich_text(par, text, size=BODY_PT, base_bold=False, base_italic=False):
    """Add text to paragraph, honouring **bold** markers only (source has no single-star italics)."""
    parts = text.split("**")
    for i, seg in enumerate(parts):
        if not seg:
            continue
        r = par.add_run(seg)
        set_run_font(r, size=size, bold=(base_bold or i % 2 == 1), italic=base_italic)
    return par


def paragraph(doc, text, size=BODY_PT, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT,
              before=0, after=6, line=1.15, first_indent=None, left_indent=None,
              hanging=None, keep_next=False, keep_together=False):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if first_indent is not None:
        pf.first_line_indent = Cm(first_indent)
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    if hanging is not None:
        pf.first_line_indent = Cm(-hanging)
    pf.keep_with_next = keep_next
    pf.keep_together = keep_together
    if text:
        add_rich_text(p, text, size=size, base_bold=bold, base_italic=italic)
    return p


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run("Page ")
    set_run_font(r1, size=9)
    for instr in ("PAGE", "NUMPAGES"):
        fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr} "
        fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
        r = p.add_run(); set_run_font(r, size=9)
        r._r.append(fld1); r._r.append(it); r._r.append(fld2)
        if instr == "PAGE":
            rmid = p.add_run(" of "); set_run_font(rmid, size=9)


def set_cell_borders(cell, sz=4, color="000000"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn("w:tcBorders"))
    if tcBorders is None:
        tcBorders = OxmlElement("w:tcBorders")
        tcPr.append(tcBorders)
    for edge in ("top", "left", "bottom", "right"):
        el = tcBorders.find(qn("w:" + edge))
        if el is None:
            el = OxmlElement("w:" + edge)
            tcBorders.append(el)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)


def set_cell_shading(cell, fill="F2F2F2"):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit")
    trPr.append(el)


def set_row_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    trPr.append(el)


def set_cell_margins(table, top=30, bottom=30, left=60, right=60):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement("w:" + k)
        el.set(qn("w:w"), str(v))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.append(mar)


def parse_alignment(sep_line):
    cells = [c.strip() for c in sep_line.strip().strip("|").split("|")]
    out = []
    for c in cells:
        if c.startswith(":") and c.endswith(":"):
            out.append(WD_ALIGN_PARAGRAPH.CENTER)
        elif c.endswith(":"):
            out.append(WD_ALIGN_PARAGRAPH.RIGHT)
        else:
            out.append(WD_ALIGN_PARAGRAPH.LEFT)
    return out


def add_table(doc, raw_lines, tno):
    rows_raw = []
    for ln in raw_lines:
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            s = s[1:-1]
        rows_raw.append([c.strip() for c in s.split("|")])
    header = rows_raw[0]
    aligns = parse_alignment(raw_lines[1])
    body = rows_raw[2:]
    ncol = len(header)
    for r in body:
        if len(r) != ncol:
            raise ValueError(f"table {tno}: column mismatch ({len(r)} != {ncol}): {r}")
    table = doc.add_table(rows=1 + len(body), cols=ncol)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    set_cell_margins(table)
    # header
    hdr = table.rows[0]
    set_row_header(hdr)
    set_row_cant_split(hdr)
    for j, txt in enumerate(header):
        cell = hdr.cells[j]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(txt)
        set_run_font(r, size=SMALL_PT, bold=True)
        set_cell_borders(cell)
        set_cell_shading(cell)
    # body
    keep_whole = len(body) <= 9
    for i, row_vals in enumerate(body, start=1):
        row = table.rows[i]
        set_row_cant_split(row)
        for j, txt in enumerate(row_vals):
            cell = row.cells[j]
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = aligns[j] if j < len(aligns) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            if keep_whole and i < len(body):
                p.paragraph_format.keep_with_next = True
            add_rich_text(p, txt, size=SMALL_PT)
            set_cell_borders(cell)
    if keep_whole:
        for cell in hdr.cells:
            for p in cell.paragraphs:
                p.paragraph_format.keep_with_next = True
    return table


HEADINGS = None


def build_docx(src_md: Path, out_docx: Path, doc_label: str):
    lines = src_md.read_text(encoding="utf-8").splitlines()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(2.54)
    sec.right_margin = Cm(2.54)
    add_page_number_footer(sec)

    # document default style
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(BODY_PT)

    blocks = []
    i = 0
    n = len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1
            continue
        if s.startswith("|"):
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip())
                i += 1
            blocks.append(("table", tbl))
            continue
        if s.startswith("### "):
            blocks.append(("h2", s[4:].strip()))
            i += 1
            continue
        if s.startswith("## "):
            blocks.append(("h1", s[3:].strip()))
            i += 1
            continue
        if s.startswith("# "):
            blocks.append(("title", s[2:].strip()))
            i += 1
            continue
        # paragraph: join consecutive non-blank, non-special lines
        para_lines = [s]
        i += 1
        while i < n:
            ns = lines[i].strip()
            if not ns or ns.startswith("|") or ns.startswith("#"):
                break
            para_lines.append(ns)
            i += 1
        blocks.append(("p", " ".join(para_lines)))

    table_no = 0
    in_refs = False
    counts = {"title": 0, "h1": 0, "h2": 0, "p": 0, "table": 0}
    for kind, val in blocks:
        counts[kind] += 1
        if kind == "title":
            p = paragraph(doc, val, size=16, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                          before=0, after=10, line=1.1, keep_next=True)
        elif kind == "h1":
            in_refs = val.strip().lower() == "references"
            paragraph(doc, val, size=14, bold=True, before=14, after=6, line=1.1,
                      keep_next=True)
        elif kind == "h2":
            hp = paragraph(doc, val, size=12, bold=True, before=10, after=4, line=1.1,
                           keep_next=True)
            if any(val.startswith(f"Table A{n}.") for n in (4, 5, 6, 7)):
                hp.paragraph_format.page_break_before = True
        elif kind == "p":
            txt = val
            is_note = txt.startswith("Note:")
            is_figcap = txt.startswith("**Figure ")
            is_ref = in_refs and not txt.startswith("**")
            if is_ref:
                paragraph(doc, txt, size=REF_PT, before=0, after=3, line=1.05, left_indent=0.5,
                          hanging=0.5, align=WD_ALIGN_PARAGRAPH.LEFT)
            elif is_note:
                paragraph(doc, txt, size=NOTE_PT, before=2, after=8, line=1.1,
                          align=WD_ALIGN_PARAGRAPH.LEFT)
            elif is_figcap:
                paragraph(doc, txt, size=11, before=4, after=8, line=1.15,
                          align=WD_ALIGN_PARAGRAPH.LEFT)
            else:
                paragraph(doc, txt, size=BODY_PT, before=0, after=6, line=1.15,
                          align=WD_ALIGN_PARAGRAPH.LEFT)
        elif kind == "table":
            table_no += 1
            add_table(doc, val, table_no)
            # small gap after table
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            r = p.add_run("")
            set_run_font(r, size=6)

    doc.core_properties.title = doc_label
    doc.core_properties.author = "Chengxuan Wang"
    doc.save(str(out_docx))
    return counts, len(blocks)


def convert_to_pdf(pairs):
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    results = []
    try:
        for src, dst in pairs:
            doc = word.Documents.Open(str(src), ReadOnly=True, AddToRecentFiles=False)
            doc.ExportAsFixedFormat(str(dst), 17)
            pages = doc.ComputeStatistics(2)
            doc.Close(False)
            results.append({"docx": str(src), "pdf": str(dst), "pages": int(pages)})
    finally:
        word.Quit()
    return results


def main():
    c_main, n_main = build_docx(SRC_MAIN, OUT_MAIN_DOCX, "Gate A proof - Manuscript (work-zone fatal crashes)")
    c_app, n_app = build_docx(SRC_APP, OUT_APP_DOCX, "Gate A proof - Appendix (work-zone fatal crashes)")
    pdfs = convert_to_pdf([(OUT_MAIN_DOCX, OUT_MAIN_PDF), (OUT_APP_DOCX, OUT_APP_PDF)])

    # PDF text sanity: key strings present
    import pymupdf
    checks = []
    def pdf_text(p):
        d = pymupdf.open(str(p))
        t = "\n".join(pg.get_text() for pg in d)
        npages = len(d)
        d.close()
        return t, npages

    t_main, p_main = pdf_text(OUT_MAIN_PDF)
    t_app, p_app = pdf_text(OUT_APP_PDF)
    keys_main = [
        "Twenty-five years of fatal work-zone crashes",
        "Abstract", "Methods", "Results", "Discussion", "Conclusions",
        "References", "Table 1.", "Table 2.", "Figure 3.",
        "18,884", "21,092", "32.90", "Appendix Tables A1–A7",
        "state-year discontinuities in work-zone type coding",
    ]
    def nows(s):
        return "".join(s.split())

    for k in keys_main:
        checks.append({"scope": "main", "key": k, "present": nows(k) in nows(t_main)})
    keys_app = ["Table A1.", "Table A2.", "Table A3.", "Table A4.", "Table A5.",
                "Table A6.", "Table A7.", "3,001", "18,884",
                "state-year discontinuities in work-zone type coding"]
    for k in keys_app:
        checks.append({"scope": "appendix", "key": k, "present": nows(k) in nows(t_app)})

    # page map: first 80 chars per page
    def page_map(p):
        d = pymupdf.open(str(p))
        rows = []
        for i, pg in enumerate(d, 1):
            txt = re.sub(r"\s+", " ", pg.get_text()).strip()
            rows.append({"page": i, "chars": len(txt), "head": txt[:130]})
        d.close()
        return rows

    meta = {
        "generated": __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source_main": str(SRC_MAIN), "source_main_sha256": sha256(SRC_MAIN),
        "source_appendix": str(SRC_APP), "source_appendix_sha256": sha256(SRC_APP),
        "main": {"docx": str(OUT_MAIN_DOCX), "pdf": str(OUT_MAIN_PDF),
                 "docx_sha256": sha256(OUT_MAIN_DOCX), "pdf_sha256": sha256(OUT_MAIN_PDF),
                 "pdf_pages": p_main, "blocks": n_main, "counts": c_main,
                 "page_map": page_map(OUT_MAIN_PDF)},
        "appendix": {"docx": str(OUT_APP_DOCX), "pdf": str(OUT_APP_PDF),
                     "docx_sha256": sha256(OUT_APP_DOCX), "pdf_sha256": sha256(OUT_APP_PDF),
                     "pdf_pages": p_app, "blocks": n_app, "counts": c_app,
                     "page_map": page_map(OUT_APP_PDF)},
        "word_pdf_pages": pdfs,
        "pdf_text_checks": checks,
        "all_text_checks_pass": all(c["present"] for c in checks),
    }
    META_JSON.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"main_pages": p_main, "appendix_pages": p_app,
                      "checks": sum(1 for c in checks if c["present"]), "checks_total": len(checks),
                      "main_counts": c_main, "appendix_counts": c_app}, ensure_ascii=False))
    return 0 if meta["all_text_checks_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
