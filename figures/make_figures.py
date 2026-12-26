# -*- coding: utf-8 -*-
"""Stage 3 (B lane): fatal work-zone crashes in the United States, 2000-2024.

Builds Figure 1 to Figure 3 for Manuscript_en_v1_TrafficInjuryPrevention.md from
the stage-2 derived tables only (no network, no raw FARS re-parsing).

Inputs (阶段2-B-工作区致命事故):
  results_stage2.json, national_year_panel.csv, state_year_panel.csv

Outputs (阶段3-B-工作区致命事故/figures):
  Figure1.png / Figure1.tif / Figure1_source.csv
  Figure2.png / Figure2.tif / Figure2_source.csv
  Figure3.png / Figure3.tif / Figure3_source.csv
  figure_captions.md, figure_sources.json
"""
import csv
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-B-工作区致命事故"
S3 = BASE / "阶段3-B-工作区致命事故"
OUT = S3 / "figures"
OUT.mkdir(parents=True, exist_ok=True)
RES = S2 / "results_stage2.json"
NAT = S2 / "national_year_panel.csv"
STATE = S2 / "state_year_panel.csv"
MS = S3 / "Manuscript_en_v1_TrafficInjuryPrevention.md"

# Okabe-Ito colour-blind-safe palette
BLUE = "#0072B2"
SKY = "#56B4E9"
VERM = "#D55E00"
GREEN = "#009E73"
PURPLE = "#CC79A7"
NAVY = "#08306B"
BAND = "#E6EEF5"
GREY = "#4D4D4D"

plt.rcParams.update({
    "font.family": "Arial",
    "font.sans-serif": ["Arial", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "font.size": 7.3,
    "axes.labelsize": 7.2,
    "xtick.labelsize": 6.8,
    "ytick.labelsize": 6.8,
    "legend.fontsize": 6.0,
    "figure.dpi": 150,
    "savefig.dpi": 600,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.3,
    "ytick.major.size": 2.3,
    "mathtext.default": "regular",
})


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def save(fig, stem):
    p_png = OUT / (stem + ".png")
    p_tif = OUT / (stem + ".tif")
    fig.savefig(p_png, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.03)
    fig.savefig(p_tif, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.03,
                pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    # enforce RGB (no alpha) and keep 600 dpi metadata; TIFF keeps LZW compression
    for p in (p_png, p_tif):
        im = Image.open(p)
        if im.mode != "RGB":
            im = im.convert("RGB")
        kw = {"dpi": (600, 600)}
        if p.suffix.lower() in (".tif", ".tiff"):
            kw["compression"] = "tiff_lzw"
        im.save(p, **kw)
    return p_png, p_tif


def write_csv(name, header, rows):
    p = OUT / name
    with open(p, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)
    return p


# ------------------------------------------------------------------ data
R = json.loads(RES.read_text(encoding="utf-8"))

nat = read_csv(NAT)
years = [int(r["year"]) for r in nat]
assert years == list(range(2000, 2025)), years
wz_crashes = np.array([int(r["wz_crashes"]) for r in nat])
wz_fatalities = np.array([int(r["wz_fatalities"]) for r in nat])
all_crashes = np.array([int(r["all_crashes"]) for r in nat])
all_fatalities = np.array([int(r["all_fatalities"]) for r in nat])
share_wz = np.array([float(r["wz_share_crashes_pct"]) for r in nat])
type4_share_pct = np.array([float(r["type4_share_crashes_pct"]) for r in nat])
type1 = np.array([int(r["type1_crashes"]) for r in nat])
type2 = np.array([int(r["type2_crashes"]) for r in nat])
type3 = np.array([int(r["type3_crashes"]) for r in nat])
type4 = np.array([int(r["type4_crashes"]) for r in nat])

assert int(wz_crashes.sum()) == 18884 == R["data_integrity"]["wz_crashes"]
assert int(wz_fatalities.sum()) == 21092 == R["data_integrity"]["wz_fatalities"]
assert int(all_crashes.sum()) == 881056 == R["data_integrity"]["all_crashes"]
assert int(all_fatalities.sum()) == 965736 == R["data_integrity"]["all_fatalities"]
assert int(type1.sum()) == 13283 and int(type2.sum()) == 1598
assert int(type3.sum()) == 290 and int(type4.sum()) == 3713
for i in range(25):
    assert int(type1[i] + type2[i] + type3[i] + type4[i]) == int(wz_crashes[i])
    assert f"{type4[i] / wz_crashes[i] * 100:.2f}" == f"{type4_share_pct[i]:.2f}", years[i]
    assert abs(round(wz_crashes[i] / all_crashes[i] * 100, 4) - share_wz[i]) < 5e-4, years[i]

# five-year composition (Figure 2A)
FIVE = [("2000–2004", "2000_2004"), ("2005–2009", "2005_2009"),
        ("2010–2014", "2010_2014"), ("2015–2019", "2015_2019"),
        ("2020–2024", "2020_2024")]
five = {}
for lab, key in FIVE:
    rec = R["type_composition"]["five_year"][key]
    assert rec["wz_crashes"] == sum(rec["crashes"].values())
    for k in ("type1", "type2", "type3", "type4"):
        assert f"{rec['crashes'][k] / rec['wz_crashes'] * 100:.2f}" == f"{rec['shares_pct'][k]:.2f}", (key, k)
    five[key] = rec
assert sum(five[k]["wz_crashes"] for _, k in FIVE) == 18884
assert sum(five[k]["crashes"]["type4"] for _, k in FIVE) == 3713

# construction share under both denominators (Figure 2B)
share_all = type1 / wz_crashes * 100.0
share_known = type1 / (type1 + type2 + type3) * 100.0
assert round(share_all[0], 2) == 84.79 and round(share_all[-1], 2) == 58.32
assert round(share_known[0], 2) == 88.98 and round(share_known[-1], 2) == 86.91
assert round(share_known[0], 2) == R["sensitivity"]["known_type_denominator"]["type1_share_known_2000_pct"]
assert round(share_known[-1], 2) == R["sensitivity"]["known_type_denominator"]["type1_share_known_2024_pct"]

# state-level type-unknown share, 2020-2024, states with >= 20 work-zone crashes (Figure 3B)
st = read_csv(STATE)
agg = defaultdict(lambda: [0, 0])
for r in st:
    y = int(r["year"])
    if 2020 <= y <= 2024:
        agg[r["state_abbr"]][0] += int(r["wz_crashes"])
        agg[r["state_abbr"]][1] += int(r["type4_crashes"])
states = [(s, v[0], v[1], v[1] / v[0] * 100.0) for s, v in agg.items() if v[0] >= 20]
states.sort(key=lambda x: (-x[3], x[0]))
assert len(states) == 38 == R["state_coding"]["n_states_2020_2024"]
shares = np.array([x[3] for x in states])
dist = R["state_coding"]["share4_2020_2024_distribution"]
assert round(float(np.median(shares)), 2) == dist["median"] == 22.73
assert int((shares >= 50).sum()) == dist["n_ge_50"] == 12
assert int((shares >= 80).sum()) == dist["n_ge_80"] == 9
assert int((shares < 10).sum()) == dist["n_lt_10"] == 13
assert round(float(shares.max()), 1) == dist["max"] == 97.5
assert round(float(shares.min()), 1) == dist["min"] == 0.0
assert states[0][0] == "VA" and states[1][0] == "OH"

# person-level composition across three periods (Figure 3A)
PC = R["person_composition"]
PERIODS = [("2000–2004", "2000_2004"), ("2010–2014", "2010_2014"),
           ("2020–2024", "2020_2024")]
PERSON_ROWS = []
person_share = {}
for lab, key in PERIODS:
    cnt = PC["period_counts"][key]
    sh = PC["period_shares_pct"][key]
    total = sum(cnt.values())
    for k in ("driver", "passenger", "pedestrian", "bicyclist", "other_nonmotorist", "other_unknown"):
        assert f"{cnt[k] / total * 100:.2f}" == f"{sh[k]:.2f}", (key, k, cnt[k], total, sh[k])
    other_n = cnt["other_nonmotorist"] + cnt["other_unknown"]
    other_pct = other_n / total * 100.0
    assert f"{other_pct:.2f}" == f"{round(sh['other_nonmotorist'] + sh['other_unknown'], 2):.2f}"
    person_share[key] = {
        "driver": sh["driver"], "passenger": sh["passenger"],
        "pedestrian": sh["pedestrian"], "bicyclist": sh["bicyclist"],
        "other": other_pct, "total_deaths": total,
    }
    for k, label in (("driver", "Driver"), ("passenger", "Passenger"),
                     ("pedestrian", "Pedestrian"), ("bicyclist", "Bicyclist"),
                     ("other", "Other")):
        deaths = cnt[k] if k != "other" else other_n
        PERSON_ROWS.append([lab, label, deaths, round(person_share[key][k], 2)])


# ------------------------------------------------------------------ Figure 1
def figure1():
    fig, (axA, axB) = plt.subplots(1, 2, figsize=(6.5, 2.95))
    fig.subplots_adjust(left=0.082, right=0.925, top=0.855, bottom=0.155, wspace=0.36)

    # (A) annual counts
    axA.axvspan(2009.5, 2024.8, color=BAND, lw=0, zorder=0)
    axA.plot(years, wz_crashes, color=BLUE, lw=1.35, marker="o", ms=2.2, mew=0.5,
             label="Fatal work-zone crashes", zorder=3)
    axA.plot(years, wz_fatalities, color=VERM, lw=1.35, marker="s", ms=2.0, mew=0.5,
             label="Work-zone fatalities", zorder=3)
    axA.set_xlim(1999.2, 2024.8)
    axA.set_ylim(0, 1260)
    axA.set_yticks([0, 200, 400, 600, 800, 1000, 1200])
    axA.set_xticks([2000, 2005, 2010, 2015, 2020, 2024])
    axA.set_ylabel("Annual count")
    axA.tick_params(axis="both", labelsize=6.8)
    axA.spines[["top", "right"]].set_visible(False)
    axA.legend(loc="upper right", frameon=False, fontsize=6.1, handlelength=1.5,
               borderaxespad=0.25, labelspacing=0.35)
    axA.text(0.0, 1.035, "(A)", transform=axA.transAxes, fontsize=8.4,
             fontweight="bold", va="bottom")

    # (B) work-zone share of all fatal crashes + type-unknown share
    axB.axvspan(2009.5, 2024.8, color=BAND, lw=0, zorder=0)
    axB2 = axB.twinx()
    ln1, = axB.plot(years, share_wz, color=BLUE, lw=1.35, marker="o", ms=2.2, mew=0.5,
                    label="Work-zone share of all fatal crashes", zorder=3)
    ln2, = axB2.plot(years, type4_share_pct, color=VERM, lw=1.35, marker="^", ms=2.3,
                     mew=0.5, label="Type unknown share", zorder=3)
    axB.set_xlim(1999.2, 2024.8)
    axB.set_ylim(1.55, 2.95)
    axB.set_yticks([1.6, 2.0, 2.4, 2.8])
    axB2.set_ylim(0, 46)
    axB2.set_yticks([0, 10, 20, 30, 40])
    axB.set_xticks([2000, 2005, 2010, 2015, 2020, 2024])
    axB.set_ylabel("Share of all fatal crashes (%)", color=BLUE)
    axB2.set_ylabel("Coded type unknown (%)", color=VERM)
    axB.tick_params(axis="y", colors=BLUE, labelsize=6.8)
    axB2.tick_params(axis="y", colors=VERM, labelsize=6.8)
    axB.tick_params(axis="x", labelsize=6.8)
    axB.spines["top"].set_visible(False)
    axB.spines["right"].set_visible(False)
    axB2.spines["top"].set_visible(False)
    axB2.tick_params(axis="y", colors=VERM)
    axB.legend([ln1, ln2], [ln1.get_label(), ln2.get_label()], loc="lower right",
               frameon=False, fontsize=5.9, handlelength=1.5, borderaxespad=0.3,
               labelspacing=0.35)
    axB.text(0.0, 1.035, "(B)", transform=axB.transAxes, fontsize=8.4,
             fontweight="bold", va="bottom")

    p_png, p_tif = save(fig, "Figure1")
    rows = [[int(y), int(c), int(f), f"{s:.4f}", f"{t:.2f}"]
            for y, c, f, s, t in zip(years, wz_crashes, wz_fatalities, share_wz, type4_share_pct)]
    p_csv = write_csv("Figure1_source.csv",
                      ["year", "wz_crashes", "wz_fatalities",
                       "wz_share_crashes_pct", "type4_share_crashes_pct"], rows)
    return p_png, p_tif, p_csv


# ------------------------------------------------------------------ Figure 2
def figure2():
    fig, (axA, axB) = plt.subplots(
        1, 2, figsize=(6.5, 3.15), gridspec_kw={"width_ratios": [1.0, 1.10]})
    fig.subplots_adjust(left=0.075, right=0.985, top=0.855, bottom=0.27, wspace=0.30)

    # (A) five-year stacked shares
    x = np.arange(len(FIVE))
    segs = [("type1", BLUE, "Construction"), ("type2", GREEN, "Maintenance"),
            ("type3", PURPLE, "Utility"), ("type4", VERM, "Type unknown")]
    xlabels = []
    for i, (lab, key) in enumerate(FIVE):
        rec = five[key]
        bottom = 0.0
        for k, col, name in segs:
            h = rec["crashes"][k] / rec["wz_crashes"] * 100.0
            axA.bar(x[i], h, bottom=bottom, width=0.66, color=col,
                    edgecolor="white", linewidth=0.45, zorder=2)
            if k != "type3":
                axA.text(x[i], bottom + h / 2.0, f"{rec['shares_pct'][k]:.1f}",
                         ha="center", va="center", color="white", fontsize=5.7,
                         fontweight="bold", zorder=3)
            bottom += h
        assert abs(bottom - 100.0) < 1e-6
        xlabels.append(lab.replace("–", "–\n"))
    axA.set_ylim(0, 100)
    axA.set_yticks([0, 20, 40, 60, 80, 100])
    axA.set_xticks(x)
    axA.set_xticklabels(xlabels, fontsize=6.3)
    axA.set_ylabel("Share of work-zone crashes (%)")
    axA.tick_params(axis="both", labelsize=6.8)
    axA.spines[["top", "right"]].set_visible(False)
    axA.text(0.0, 1.035, "(A)", transform=axA.transAxes, fontsize=8.4,
             fontweight="bold", va="bottom")

    handlesA = [Patch(facecolor=c, edgecolor="none", label=l) for _, c, l in segs]
    fig.legend(handles=handlesA, loc="lower left", bbox_to_anchor=(0.075, 0.0),
               ncol=2, fontsize=5.8, frameon=False, handlelength=1.0, handleheight=0.8,
               columnspacing=0.9, handletextpad=0.35, labelspacing=0.3)

    # (B) construction share under two denominators and type-unknown share
    axB.plot(years, share_all, color=BLUE, lw=1.4, marker="o", ms=2.1, mew=0.5,
             label="Construction, all work zones", zorder=3)
    axB.plot(years, share_known, color="#000000", lw=1.3, ls=(0, (4.0, 1.6)),
             label="Construction, known type only", zorder=3)
    axB.plot(years, type4_share_pct, color=VERM, lw=1.4, marker="^", ms=2.2, mew=0.5,
             label="Type unknown", zorder=3)
    axB.set_xlim(1999.2, 2026.9)
    axB.set_ylim(0, 100)
    axB.set_yticks([0, 20, 40, 60, 80, 100])
    axB.set_xticks([2000, 2005, 2010, 2015, 2020, 2024])
    axB.set_ylabel("Share of work-zone crashes (%)")
    axB.tick_params(axis="both", labelsize=6.8)
    axB.spines[["top", "right"]].set_visible(False)
    axB.text(2024.6, share_known[-1], "86.9", va="center", ha="left", fontsize=5.9, color="#000000")
    axB.text(2024.6, share_all[-1], "58.3", va="center", ha="left", fontsize=5.9, color=BLUE)
    axB.text(2024.6, type4_share_pct[-1], "32.9", va="center", ha="left", fontsize=5.9, color=VERM)
    axB.legend(loc="center left", bbox_to_anchor=(0.01, 0.42), frameon=False,
               fontsize=6.0, handlelength=1.6, labelspacing=0.35)
    axB.text(0.0, 1.035, "(B)", transform=axB.transAxes, fontsize=8.4,
             fontweight="bold", va="bottom")

    p_png, p_tif = save(fig, "Figure2")
    # source CSV: two blocks sharing one header
    header = ["block", "period_or_year", "wz_crashes",
              "type1_pct", "type2_pct", "type3_pct", "type4_pct",
              "type1_share_all_pct", "type1_share_known_pct", "type4_share_pct"]
    rows = []
    for lab, key in FIVE:
        rec = five[key]
        rows.append(["A_five_year", lab, rec["wz_crashes"],
                     f"{rec['shares_pct']['type1']:.2f}", f"{rec['shares_pct']['type2']:.2f}",
                     f"{rec['shares_pct']['type3']:.2f}", f"{rec['shares_pct']['type4']:.2f}",
                     "", "", ""])
    for i, y in enumerate(years):
        rows.append(["B_annual", str(y), int(wz_crashes[i]),
                     "", "", "", "",
                     f"{share_all[i]:.2f}", f"{share_known[i]:.2f}", f"{type4_share_pct[i]:.2f}"])
    p_csv = write_csv("Figure2_source.csv", header, rows)
    return p_png, p_tif, p_csv


# ------------------------------------------------------------------ Figure 3
def figure3():
    fig = plt.figure(figsize=(6.5, 4.85))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.05, 1.25], wspace=0.34,
                          left=0.105, right=0.975, top=0.925, bottom=0.095)
    axA = fig.add_subplot(gs[0, 0])
    axB = fig.add_subplot(gs[0, 1])

    # (A) person-type shares in three periods (horizontal grouped bars)
    cats = [("driver", "Driver"), ("passenger", "Passenger"), ("pedestrian", "Pedestrian"),
            ("bicyclist", "Bicyclist"), ("other", "Other")]
    colors_p = ["#9ECAE1", "#4292C6", "#08306B"]
    y0 = np.arange(len(cats))[::-1].astype(float)
    offs = [0.27, 0.0, -0.27]
    for j, (lab, key) in enumerate(PERIODS):
        vals = [person_share[key][k] for k, _ in cats]
        axA.barh(y0 + offs[j], vals, height=0.25, color=colors_p[j], label=lab,
                 edgecolor="none", zorder=2)
        for yi, v in zip(y0 + offs[j], vals):
            if v >= 5.0:
                axA.text(v + 0.9, yi, f"{v:.1f}", va="center", ha="left",
                         fontsize=5.7, color="#333333", zorder=3)
    axA.set_yticks(y0)
    axA.set_yticklabels([l for _, l in cats], fontsize=6.7)
    axA.set_ylim(-0.55, 4.55)
    axA.set_xlim(0, 72)
    axA.set_xticks([0, 20, 40, 60])
    axA.set_xlabel("Share of work-zone fatalities (%)")
    axA.tick_params(axis="x", labelsize=6.7)
    axA.tick_params(axis="y", length=0)
    axA.spines[["top", "right"]].set_visible(False)
    axA.legend(loc="lower right", frameon=False, fontsize=6.0, handlelength=1.0,
               handleheight=0.8, labelspacing=0.3, borderaxespad=0.25)
    axA.text(0.0, 1.035, "(A)", transform=axA.transAxes, fontsize=8.4,
             fontweight="bold", va="bottom")

    # (B) state-level type-unknown share, 38 states (ascending, highest at top)
    st_asc = sorted(states, key=lambda x: (x[3], x[0]))
    labels = [s[0] for s in st_asc]
    vals = [s[3] for s in st_asc]
    ypos = np.arange(len(labels))
    axB.barh(ypos, vals, height=0.74, color=BLUE, edgecolor="none", zorder=2)
    axB.set_yticks(ypos)
    axB.set_yticklabels(labels, fontsize=5.4)
    axB.set_ylim(-0.8, len(labels) - 0.2)
    axB.set_xlim(0, 100)
    axB.set_xticks([0, 25, 50, 75, 100])
    axB.set_xlabel("Type-unknown share, 2020–2024 (%)")
    axB.tick_params(axis="x", labelsize=6.7)
    axB.tick_params(axis="y", length=0, pad=1.5)
    axB.spines[["top", "right"]].set_visible(False)
    axB.grid(axis="x", color="#DCDCDC", lw=0.45, zorder=0)
    axB.set_axisbelow(True)
    axB.text(0.0, 1.035, "(B)", transform=axB.transAxes, fontsize=8.4,
             fontweight="bold", va="bottom")

    p_png, p_tif = save(fig, "Figure3")
    header = ["block", "period_or_state", "person_type", "deaths",
              "share_pct", "wz_crashes_2020_2024", "type4_crashes_2020_2024"]
    rows = []
    for r in PERSON_ROWS:
        rows.append(["A_period_person", r[0], r[1], r[2], f"{r[3]:.2f}", "", ""])
    for s, wz, t4, sh in sorted(states, key=lambda x: (-x[3], x[0])):
        rows.append(["B_state_share", s, "", "", f"{sh:.2f}", wz, t4])
    p_csv = write_csv("Figure3_source.csv", header, rows)
    return p_png, p_tif, p_csv


# ------------------------------------------------------------------ run
out = {"Figure1": figure1(), "Figure2": figure2(), "Figure3": figure3()}

# captions: take the three Figure legends verbatim from the manuscript
ms_text = MS.read_text(encoding="utf-8")
caps = re.findall(r"^\*\*Figure ([123])\.\*\*.*$", ms_text, flags=re.M)
cap_lines = re.findall(r"^\*\*Figure [123]\.\*\*.*$", ms_text, flags=re.M)
assert len(caps) == len(cap_lines) == 3, (caps, cap_lines)
cap_out = ["# Figure captions (verbatim from Manuscript_en_v1_TrafficInjuryPrevention.md)", ""]
for i, c in enumerate(cap_lines, 1):
    cap_out += [c, f"Source data: Figure{i}_source.csv.", ""]
(OUT / "figure_captions.md").write_text("\n".join(cap_out), encoding="utf-8")

# figure_sources.json
fig_meta = {}
for stem in ("Figure1", "Figure2", "Figure3"):
    p_png, p_tif, p_csv = out[stem]
    im = Image.open(p_png)
    dpi = im.info.get("dpi", (0, 0))
    fig_meta[stem] = {
        "png": {"name": p_png.name, "bytes": p_png.stat().st_size,
                "sha256": sha256(p_png), "size_px": list(im.size),
                "mode": im.mode, "dpi": [round(float(dpi[0]), 2), round(float(dpi[1]), 2)]},
        "tif": {"name": p_tif.name, "bytes": p_tif.stat().st_size,
                "sha256": sha256(p_tif), "size_px": list(Image.open(p_tif).size),
                "compression": Image.open(p_tif).info.get("compression"),
                "dpi": [round(float(x), 2) for x in Image.open(p_tif).info.get("dpi", (0, 0))]},
        "source_csv": {"name": p_csv.name, "bytes": p_csv.stat().st_size,
                       "sha256": sha256(p_csv)},
    }

sources = {
    "generated_from": str(RES),
    "generated_at": "2026-12-27",
    "script": "figures/make_figures.py",
    "inputs": {
        "results_stage2.json": sha256(RES),
        "national_year_panel.csv": sha256(NAT),
        "state_year_panel.csv": sha256(STATE),
    },
    "figures": fig_meta,
    "key_values": {
        "wz_crashes_2000_2024": int(wz_crashes.sum()),
        "wz_fatalities_2000_2024": int(wz_fatalities.sum()),
        "all_crashes_2000_2024": int(all_crashes.sum()),
        "all_fatalities_2000_2024": int(all_fatalities.sum()),
        "annual_series": {
            "year": years,
            "wz_crashes": [int(v) for v in wz_crashes],
            "wz_fatalities": [int(v) for v in wz_fatalities],
            "wz_share_crashes_pct": [round(float(v), 4) for v in share_wz],
            "type4_share_crashes_pct": [round(float(v), 2) for v in type4_share_pct],
        },
        "five_year_shares_pct": {k: five[k]["shares_pct"] for _, k in FIVE},
        "five_year_type4_share_pct": [five[k]["shares_pct"]["type4"] for _, k in FIVE],
        "five_year_type1_share_pct": [five[k]["shares_pct"]["type1"] for _, k in FIVE],
        "construction_share_all_2000_2024_pct": [round(float(share_all[0]), 2),
                                                  round(float(share_all[-1]), 2)],
        "construction_share_known_2000_2024_pct": [round(float(share_known[0]), 2),
                                                    round(float(share_known[-1]), 2)],
        "type4_share_2000_2024_pct": [round(float(type4_share_pct[0]), 2),
                                       round(float(type4_share_pct[-1]), 2)],
        "person_period_shares_pct": person_share,
        "states_2020_2024_n": len(states),
        "state_share_median": round(float(np.median(shares)), 2),
        "state_share_min_max": [round(float(shares.min()), 2), round(float(shares.max()), 2)],
        "state_shares": [{"state": s, "wz_crashes": w, "type4_crashes": t,
                          "share_pct": round(sh, 2)} for s, w, t, sh in states],
    },
}
(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

for stem in ("Figure1", "Figure2", "Figure3"):
    p_png, p_tif, p_csv = out[stem]
    print(f"{stem}: PNG {p_png.stat().st_size} B, TIF {p_tif.stat().st_size} B, "
          f"CSV {p_csv.stat().st_size} B")
print("figures done:", OUT)
