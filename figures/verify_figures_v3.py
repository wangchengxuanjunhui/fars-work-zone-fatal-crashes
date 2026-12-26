# -*- coding: utf-8 -*-
"""Independent verification of the Figure 1-3 set for
Manuscript_en_v3_TrafficInjuryPrevention.md (stage 3, B lane).

Checks:
  A. 6 image files exist, RGB, 600 dpi, PNG/TIFF same pixel size, TIFF LZW,
     non-white content bbox inside margins.
  B. The three source CSVs reproduce the stage-2 derived tables numerically
     (national_year_panel.csv, state_year_panel.csv, results_stage2.json).
  C. Figure captions in figure_captions.md match the manuscript legends verbatim.
  D. Key plotted values are stated in the manuscript text.
  E. figure_sources.json hashes match the files on disk.
"""
import csv
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-B-工作区致命事故"
S3 = BASE / "阶段3-B-工作区致命事故"
FIG = S3 / "figures"
MS = S3 / "Manuscript_en_v3_TrafficInjuryPrevention.md"
RES = S2 / "results_stage2.json"
NAT = S2 / "national_year_panel.csv"
STATE = S2 / "state_year_panel.csv"

checks = []


def ck(cond, msg):
    checks.append({"ok": bool(cond), "msg": msg})
    if not cond:
        print("FAIL:", msg)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_csv(p):
    with open(p, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


R = json.loads(RES.read_text(encoding="utf-8"))
ms = MS.read_text(encoding="utf-8")
ms_norm = re.sub(r"\s+", " ", ms)
nat = read_csv(NAT)
state_rows = read_csv(STATE)

# ---------------------------------------------------------------- A. image files
img_info = []
for stem in ("Figure1", "Figure2", "Figure3"):
    png, tif = FIG / (stem + ".png"), FIG / (stem + ".tif")
    ck(png.exists() and tif.exists(), f"{stem}: PNG and TIFF exist")
    im_p, im_t = Image.open(png), Image.open(tif)
    ck(im_p.mode == "RGB", f"{stem}.png mode RGB (got {im_p.mode})")
    ck(im_t.mode == "RGB", f"{stem}.tif mode RGB (got {im_t.mode})")
    ck(im_p.size == im_t.size, f"{stem}: PNG/TIFF same size {im_p.size}")
    dp, dt = im_p.info.get("dpi", (0, 0)), im_t.info.get("dpi", (0, 0))
    ck(abs(dp[0] - 600) < 0.6 and abs(dp[1] - 600) < 0.6, f"{stem}.png 600 dpi (got {dp})")
    ck(abs(dt[0] - 600) < 0.6 and abs(dt[1] - 600) < 0.6, f"{stem}.tif 600 dpi (got {dt})")
    ck(im_t.info.get("compression") == "tiff_lzw",
       f"{stem}.tif LZW compression (got {im_t.info.get('compression')})")
    ck(im_p.size[0] >= 3000 and im_p.size[1] >= 1400, f"{stem}: sufficient pixels {im_p.size}")
    arr = np.asarray(im_p.convert("L"))
    ys, xs = np.where(arr < 250)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())
    w, h = im_p.size
    ck(x0 >= 5 and y0 >= 5 and x1 <= w - 6 and y1 <= h - 6,
       f"{stem}: non-white bbox {x0},{y0}-{x1},{y1} inside {w}x{h} with margin")
    img_info.append({"stem": stem, "size": list(im_p.size), "dpi": [round(float(v), 2) for v in dp[:2]],
                     "png_sha256": sha256(png), "tif_sha256": sha256(tif),
                     "png_bytes": png.stat().st_size, "tif_bytes": tif.stat().st_size,
                     "bbox": [x0, y0, x1, y1]})

# ---------------------------------------------------------------- B. source CSV vs stage-2 tables
f1 = read_csv(FIG / "Figure1_source.csv")
ck(len(f1) == 25, f"Figure1_source.csv rows 25 (got {len(f1)})")
for i, (r1, rn) in enumerate(zip(f1, nat)):
    ck(int(r1["year"]) == int(rn["year"]) == 2000 + i, f"Figure1 row {i} year {r1['year']}")
    ck(int(r1["wz_crashes"]) == int(rn["wz_crashes"]), f"Figure1 row {i} wz_crashes")
    ck(int(r1["wz_fatalities"]) == int(rn["wz_fatalities"]), f"Figure1 row {i} wz_fatalities")
    ck(f"{float(r1['wz_share_crashes_pct']):.4f}" == f"{float(rn['wz_share_crashes_pct']):.4f}",
       f"Figure1 row {i} wz_share_crashes_pct")
    ck(f"{float(r1['type4_share_crashes_pct']):.2f}" == f"{float(rn['type4_share_crashes_pct']):.2f}",
       f"Figure1 row {i} type4_share_crashes_pct")
ck(sum(int(r["wz_crashes"]) for r in f1) == 18884, "Figure1 total wz_crashes 18884")
ck(sum(int(r["wz_fatalities"]) for r in f1) == 21092, "Figure1 total wz_fatalities 21092")

f2 = read_csv(FIG / "Figure2_source.csv")
a2 = [r for r in f2 if r["block"] == "A_five_year"]
b2 = [r for r in f2 if r["block"] == "B_annual"]
ck(len(a2) == 5 and len(b2) == 25, f"Figure2 blocks 5/25 (got {len(a2)}/{len(b2)})")
keys5 = ["2000_2004", "2005_2009", "2010_2014", "2015_2019", "2020_2024"]
for r, k in zip(a2, keys5):
    rec = R["type_composition"]["five_year"][k]
    ck(int(r["wz_crashes"]) == rec["wz_crashes"], f"Figure2A {k} wz_crashes")
    for t in (1, 2, 3, 4):
        ck(f"{float(r[f'type{t}_pct']):.2f}" == f"{rec['shares_pct'][f'type{t}']:.2f}",
           f"Figure2A {k} type{t}_pct")
    ck(abs(sum(float(r[f"type{t}_pct"]) for t in (1, 2, 3, 4)) - 100.0) <= 0.02,
       f"Figure2A {k} shares sum to 100")
for i, (r, rn) in enumerate(zip(b2, nat)):
    ck(int(r["period_or_year"]) == int(rn["year"]), f"Figure2B row {i} year")
    t1, t2, t3, t4 = (int(rn[f"type{t}_crashes"]) for t in (1, 2, 3, 4))
    ck(f"{float(r['type1_share_all_pct']):.2f}" == f"{t1 / (t1 + t2 + t3 + t4) * 100:.2f}",
       f"Figure2B row {i} type1_share_all_pct")
    ck(f"{float(r['type1_share_known_pct']):.2f}" == f"{t1 / (t1 + t2 + t3) * 100:.2f}",
       f"Figure2B row {i} type1_share_known_pct")
    ck(f"{float(r['type4_share_pct']):.2f}" == f"{t4 / (t1 + t2 + t3 + t4) * 100:.2f}",
       f"Figure2B row {i} type4_share_pct")
ck(f"{float(b2[0]['type1_share_known_pct']):.2f}" == "88.98", "Figure2B 2000 known-type 88.98")
ck(f"{float(b2[-1]['type1_share_known_pct']):.2f}" == "86.91", "Figure2B 2024 known-type 86.91")
ck(f"{float(b2[0]['type4_share_pct']):.2f}" == "4.70" and
   f"{float(b2[-1]['type4_share_pct']):.2f}" == "32.90", "Figure2B type4 4.70 -> 32.90")

f3 = read_csv(FIG / "Figure3_source.csv")
a3 = [r for r in f3 if r["block"] == "A_period_person"]
b3 = [r for r in f3 if r["block"] == "B_state_share"]
ck(len(a3) == 15 and len(b3) == 38, f"Figure3 blocks 15/38 (got {len(a3)}/{len(b3)})")
agg = defaultdict(lambda: [0, 0])
for r in state_rows:
    if 2020 <= int(r["year"]) <= 2024:
        agg[r["state_abbr"]][0] += int(r["wz_crashes"])
        agg[r["state_abbr"]][1] += int(r["type4_crashes"])
exp = {s: (v[0], v[1], v[1] / v[0] * 100) for s, v in agg.items() if v[0] >= 20}
ck(len(exp) == 38, f"expected 38 states with >=20 crashes (got {len(exp)})")
for r in b3:
    s = r["period_or_state"]
    wz, t4, sh = exp[s]
    ck(int(r["wz_crashes_2020_2024"]) == wz and int(r["type4_crashes_2020_2024"]) == t4,
       f"Figure3B {s} counts")
    ck(f"{float(r['share_pct']):.2f}" == f"{sh:.2f}", f"Figure3B {s} share")
    ck(int(r["wz_crashes_2020_2024"]) >= 20, f"Figure3B {s} wz>=20")
shares = np.array([exp[r["period_or_state"]][2] for r in b3])
ck(round(float(np.median(shares)), 2) == 22.73, "Figure3B median 22.73")
ck(int((shares >= 50).sum()) == 12 and int((shares >= 80).sum()) == 9 and
   int((shares < 10).sum()) == 13, "Figure3B state count bands 12/9/13")
for lab, key in [("2000–2004", "2000_2004"), ("2010–2014", "2010_2014"), ("2020–2024", "2020_2024")]:
    rows = [r for r in a3 if r["period_or_state"] == lab]
    ck(len(rows) == 5, f"Figure3A {lab} rows 5")
    tot = sum(int(r["deaths"]) for r in rows)
    ck(tot == sum(R["person_composition"]["period_counts"][key].values()),
       f"Figure3A {lab} deaths sum {tot}")
    for r in rows:
        pt = r["person_type"].lower()
        if pt == "other":
            sh = (R["person_composition"]["period_shares_pct"][key]["other_nonmotorist"]
                  + R["person_composition"]["period_shares_pct"][key]["other_unknown"])
        else:
            sh = R["person_composition"]["period_shares_pct"][key][pt]
        ck(f"{float(r['share_pct']):.2f}" == f"{round(sh, 2):.2f}",
           f"Figure3A {lab} {pt} share {r['share_pct']} vs {sh:.2f}")
ck(f"{float([r for r in a3 if r['period_or_state']=='2000–2004' and r['person_type']=='Driver'][0]['share_pct']):.2f}" == "60.78",
   "Figure3A driver 2000-2004 60.78")
ck(f"{float([r for r in a3 if r['period_or_state']=='2020–2024' and r['person_type']=='Pedestrian'][0]['share_pct']):.2f}" == "17.72",
   "Figure3A pedestrian 2020-2024 17.72")

# ---------------------------------------------------------------- C. captions match manuscript
caps_md = (FIG / "figure_captions.md").read_text(encoding="utf-8")
cap_norm = re.sub(r"\s+", " ", caps_md)
ms_caps = re.findall(r"^\*\*Figure [123]\.\*\*.*$", ms, flags=re.M)
ck(len(ms_caps) == 3, f"manuscript has 3 Figure legend lines (got {len(ms_caps)})")
for i, c in enumerate(ms_caps, 1):
    cn = re.sub(r"\s+", " ", c)
    ck(cn in cap_norm, f"Figure {i} legend verbatim in figure_captions.md")
    ck(cn in re.sub(r"\s+", " ", ms), f"Figure {i} legend present in manuscript")
    ck(f"Source data: Figure{i}_source.csv." in caps_md, f"Figure {i} source-data line present")

# ---------------------------------------------------------------- D. key values in manuscript
for v in ["18,884", "21,092", "881,056", "965,736", "4.70%", "32.90%", "88.98%", "86.91%",
          "84.79%", "58.32%", "14.72%", "3,105", "18.35%", "17.72%", "11.91%",
          "60.78%", "63.24%", "25.73%", "17.09%", "22.73%", "97.50%", "38 states"]:
    ck(v in ms, f"key value present in manuscript: {v}")

# ---------------------------------------------------------------- E. figure_sources hashes
fs = json.loads((FIG / "figure_sources.json").read_text(encoding="utf-8"))
for stem in ("Figure1", "Figure2", "Figure3"):
    fm = fs["figures"][stem]
    ck(fm["png"]["sha256"] == sha256(FIG / (stem + ".png")), f"{stem} png sha256 in figure_sources.json")
    ck(fm["tif"]["sha256"] == sha256(FIG / (stem + ".tif")), f"{stem} tif sha256 in figure_sources.json")
    ck(fm["source_csv"]["sha256"] == sha256(FIG / (stem + "_source.csv")),
       f"{stem} source csv sha256 in figure_sources.json")
ck(fs["inputs"]["results_stage2.json"] == sha256(RES), "results_stage2.json hash")
ck(fs["inputs"]["national_year_panel.csv"] == sha256(NAT), "national_year_panel.csv hash")
ck(fs["inputs"]["state_year_panel.csv"] == sha256(STATE), "state_year_panel.csv hash")

failed = [c for c in checks if not c["ok"]]
out = {
    "generated_at": "2026-12-27",
    "n_checks": len(checks),
    "n_failed": len(failed),
    "failed": failed,
    "image_info": img_info,
    "checks": checks,
}
(FIG / "verify_figures_v3.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"n_checks": len(checks), "n_failed": len(failed),
                  "failed": [c["msg"] for c in failed]}, ensure_ascii=False))
sys.exit(1 if failed else 0)
