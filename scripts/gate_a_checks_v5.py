# -*- coding: utf-8 -*-
"""Technical checks for Gate A proof PDFs (bounds, page count, placeholders, hashes)."""
import hashlib
import json
import re
import sys
from pathlib import Path

import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-工作区致命事故")
OUT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round017_wz\stage3\gate_a_layout_check_v5.json")
PAIRS = [
    ("main", ROOT / "GateA_proof_Manuscript_en_v5_TrafficInjuryPrevention.pdf",
     ROOT / "GateA_proof_Manuscript_en_v5_TrafficInjuryPrevention.docx"),
    ("appendix", ROOT / "GateA_proof_Appendix_en_v5_TrafficInjuryPrevention.pdf",
     ROOT / "GateA_proof_Appendix_en_v5_TrafficInjuryPrevention.docx"),
]


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check_pdf(pdf: Path, docx: Path, scope: str):
    doc = pymupdf.open(str(pdf))
    pages = []
    violations = []
    placeholders = []
    for i, pg in enumerate(doc, 1):
        r = pg.rect
        # A4 = 595.28 x 841.89
        page_w, page_h = round(r.width, 1), round(r.height, 1)
        blocks = pg.get_text("blocks")
        minx = miny = 1e9
        maxx = maxy = -1e9
        for b in blocks:
            x0, y0, x1, y1 = b[:4]
            minx = min(minx, x0); miny = min(miny, y0)
            maxx = max(maxx, x1); maxy = max(maxy, y1)
            if x0 < -0.5 or y0 < -0.5 or x1 > r.width + 0.5 or y1 > r.height + 0.5:
                violations.append({"page": i, "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)],
                                   "text": b[4][:60].replace("\n", " ")})
        # drawings (table borders) bounds
        dr_max = 0
        for d in pg.get_drawings():
            br = d["rect"]
            dr_max = max(dr_max, br.x0, br.y0, r.width - br.x1, r.height - br.y1)
        text = pg.get_text()
        for m in re.finditer(r"TO_BE_INSERTED|TODO|TBD|XXX|\?\?\?|PLACEHOLDER", text):
            placeholders.append({"page": i, "match": text[max(0, m.start() - 20):m.end() + 30].replace("\n", " ")})
        pages.append({"page": i, "chars": len(text.strip()),
                      "text_bbox": [round(minx, 1), round(miny, 1), round(maxx, 1), round(maxy, 1)] if blocks else None,
                      "page_size_pt": [page_w, page_h], "drawings_min_margin_pt": round(dr_max, 2)})
    doc.close()
    return {
        "scope": scope,
        "pdf": str(pdf),
        "docx": str(docx),
        "pdf_sha256": sha256(pdf),
        "docx_sha256": sha256(docx),
        "pages": len(pages),
        "page_size_a4": all(abs(p["page_size_pt"][0] - 595.3) < 2 and abs(p["page_size_pt"][1] - 841.9) < 2 for p in pages),
        "out_of_page_blocks": violations,
        "placeholders": placeholders,
        "per_page": pages,
    }


def main():
    res = {"generated": __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "documents": {}}
    for scope, pdf, docx in PAIRS:
        res["documents"][scope] = check_pdf(pdf, docx, scope)
    res["all_a4"] = all(d["page_size_a4"] for d in res["documents"].values())
    res["all_bounds_ok"] = all(not d["out_of_page_blocks"] for d in res["documents"].values())
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for k, d in res["documents"].items():
        print(k, "pages", d["pages"], "A4", d["page_size_a4"], "oob", len(d["out_of_page_blocks"]),
              "placeholders", d["placeholders"])
    print("all_bounds_ok", res["all_bounds_ok"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
