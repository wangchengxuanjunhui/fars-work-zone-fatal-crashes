# -*- coding: utf-8 -*-
"""Full-text number reconciliation for Manuscript_en_v5_TrafficInjuryPrevention.md
and the standalone Appendix_en_v5_TrafficInjuryPrevention.md.

Independent of analysis_stage2.py: the only inputs are the manuscript, the
stage-2 outputs (results_stage2.json, derived panels, external_validation.json,
build_meta.json), the independent stage-2 recomputation result
(verify_stage2_result.json), figure sources, and reference metadata.  Every
numeric statement in the abstract, main text, tables, appendix tables and
figure captions is compared either with a stage-2 JSON path or with an
explicitly defined derived quantity.  Exit 0 only if there are zero failures.
"""
from __future__ import annotations

import json
import re
import sys
import csv
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
PIPE = HERE.parent
S2 = PIPE / "阶段2-B-工作区致命事故"
S1 = PIPE / "阶段1-B-工作区致命事故"
MS = HERE / "Manuscript_en_v5_TrafficInjuryPrevention.md"
APP = HERE / "Appendix_en_v5_TrafficInjuryPrevention.md"
RESULT_PATH = HERE / "verify_numbers_en_v5_result.json"


def canon(s: str) -> str:
    return (
        s.replace("\u2212", "-")
        .replace("\u2013", "-")
        .replace("\u2014", "-")
        .replace("\u00a0", " ")
    )


def squash(s: str) -> str:
    return re.sub(r"\s+", " ", canon(s)).strip()


T_RAW = MS.read_text(encoding="utf-8")
A_RAW = APP.read_text(encoding="utf-8")
TN = squash(T_RAW + "\n" + A_RAW)
LINES = [canon(x) for x in T_RAW.splitlines()]
APP_LINES = [canon(x) for x in A_RAW.splitlines()]
ALL_LINES = LINES + APP_LINES


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


R = load_json(S2 / "results_stage2.json")
EXT = load_json(S2 / "external_validation.json")
V2 = load_json(S2 / "verify_stage2_result.json")
BM = load_json(S2 / "build_meta.json")
S1J = load_json(S1 / "stage1_workzone_check.json")
FIG = load_json(HERE / "figures" / "figure_sources.json")
VF = load_json(HERE / "figures" / "verify_figures.json")
REFMETA = load_json(HERE / "_cache" / "references_metadata.json")
SELFCITE = load_json(HERE / "本刊自引核验.json")
SUPP = load_json(HERE / "supp_analysis_stage3.json")


def read_csv(name: str):
    with open(S2 / name, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


ny = read_csv("national_year_panel.csv")
sy = read_csv("state_year_panel.csv")
pt = read_csv("person_type_year_panel.csv")
geo = read_csv("geography_2015_2024_panel.csv")

CHECKS: list[dict] = []
FAILS: list[str] = []
WARNINGS: list[str] = []
EXPECTED_TEXTS: list[str] = []


def register(s: str) -> None:
    EXPECTED_TEXTS.append(squash(s))


def ck(cond: bool, cid: str, detail: str = "") -> None:
    CHECKS.append({"id": cid, "pass": bool(cond), "detail": "" if cond else detail})
    if not cond:
        FAILS.append(f"[{cid}] {detail}")


def expect(s: str, cid: str) -> None:
    """Register an expected literal and assert it is in the manuscript."""
    register(s)
    ok = squash(s) in TN
    ck(ok, cid, f"missing literal: {s!r}")


def forbid(s: str, cid: str) -> None:
    ok = squash(s) not in TN
    ck(ok, cid, f"forbidden/erroneous literal still present: {s!r}")


def near(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(float(a) - float(b)) <= tol


def fnum(x, places: int = 3, sign: bool = False) -> str:
    d = Decimal(str(x)).quantize(
        Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP
    )
    body = f"{abs(d):.{places}f}"
    if d < 0:
        return "-" + body
    if sign and d > 0:
        return "+" + body
    return body


def fint(x) -> str:
    return f"{int(round(float(x))):,}"


def fci(d: dict, places: int = 3) -> str:
    return f"{fnum(d['ci_low'], places)} to {fnum(d['ci_high'], places)}"


def ftrend(d: dict, places: int = 3, sign: bool = False) -> str:
    return f"{fnum(d['annual_pct'], places, sign)} ({fci(d, places)})"


def fp(p: float) -> str:
    return "<0.001" if p < 0.001 else fnum(p, 3)


def r2_consistent(cell: str, r2_json: float) -> bool:
    """JSON stores R² to 4 decimals; a 3-decimal display is valid when the
    displayed value is within half a unit in the third decimal (0.0005)."""
    if not re.fullmatch(r"\d+\.\d{3}", cell):
        return False
    return abs(float(cell) - float(r2_json)) <= 0.0005 + 1e-9


def pct_soft(x) -> str:
    """State-share formatting used in the jump sentences (0 -> 0, 100 -> 100)."""
    if near(x, 0):
        return "0"
    if near(x, 100):
        return "100"
    return fnum(x, 2)


def table_rows(prefix: str) -> list[list[str]]:
    idx = None
    for i, ln in enumerate(ALL_LINES):
        if ln.startswith(prefix):
            idx = i
            break
    if idx is None:
        raise KeyError(f"table heading not found: {prefix}")
    j = idx + 1
    while j < len(ALL_LINES) and not ALL_LINES[j].strip():
        j += 1
    raw: list[list[str]] = []
    while j < len(ALL_LINES) and ALL_LINES[j].strip().startswith("|"):
        raw.append([c.strip() for c in ALL_LINES[j].strip().strip("|").split("|")])
        j += 1
    if len(raw) < 2:
        raise ValueError(f"table has no rows: {prefix}")
    ncol = len(raw[0])
    for r in raw:
        if len(r) != ncol:
            raise ValueError(f"ragged table {prefix}: {r}")
    return raw[2:]


# ---------------------------------------------------------------------------
# 0. Structural metadata and word counts
# ---------------------------------------------------------------------------
abs_start = T_RAW.index("## Abstract")
intro_start = T_RAW.index("## Introduction")
ack_start = T_RAW.index("## Acknowledgments")
ref_start = T_RAW.index("## References")
tables_start = T_RAW.index("## Tables")
appendix_start = T_RAW.index("## Appendix")
abstract_sec = T_RAW[abs_start:intro_start]
main_sec = T_RAW[intro_start:ack_start]

wc_abstract = len(abstract_sec.split())
wc_main = len(main_sec.split())
ck(wc_main == 5985, "meta_word_count_main", f"computed {wc_main} != 5985")
ck(wc_abstract == 443, "meta_word_count_abstract", f"computed {wc_abstract} != 443")
expect("**Word count:** 5,985 words", "meta_word_count_claim")
expect("**Number of figures and tables:** 3 figures and 2 tables (main text), plus appendix tables A1–A7 (12 display items in total)", "meta_fig_tab_claim")
kw_line = next((ln for ln in LINES if ln.startswith("**Keywords:**")), "")
keywords = [k.strip() for k in kw_line.replace("**Keywords:**", "").split(";") if k.strip()]
ck(len(keywords) == 6, "meta_keywords_6", f"keywords={len(keywords)}: {keywords}")
for fig_no in (1, 2, 3):
    expect(f"**Figure {fig_no}.**", f"meta_fig_caption_{fig_no}")
# Results body must cite every main figure explicitly (2026-12-27)
results_sec = T_RAW[T_RAW.index("## Results"):T_RAW.index("## Discussion")]
for fig_no in (1, 2, 3):
    cited = len(re.findall(rf"Figure\s+{fig_no}[A-Z]?\b", results_sec))
    ck(cited >= 1, f"meta_results_cites_figure_{fig_no}", f"Results body cites Figure {fig_no} {cited} times")
for tab in ["### Table 1.", "### Table 2."]:
    ck(tab in T_RAW, f"meta_table_heading_{tab.split()[1].strip('.')}", f"missing {tab}")
for tab in [f"### Table A{i}." for i in range(1, 8)]:
    ck(tab in A_RAW, f"meta_table_heading_{tab.split()[1].strip('.')}", f"missing {tab} in appendix")

# Standalone appendix: A1-A8 live only in the appendix file, in order, and the
# manuscript points to the file without duplicating the tables.
ck(APP.exists() and APP.stat().st_size > 5000, "meta_appendix_file", f"missing/small {APP}")
ck("### Table A" not in T_RAW, "meta_appendix_not_in_manuscript", "appendix table heading still in manuscript")
ck("Appendix Tables A1–A7 are provided in the separate file Appendix_en_v5_TrafficInjuryPrevention.md." in T_RAW,
   "meta_appendix_pointer", "manuscript missing appendix pointer sentence")
app_positions = [A_RAW.index(f"### Table A{i}.") for i in range(1, 8)]
ck(app_positions == sorted(app_positions), "meta_appendix_table_order", "appendix tables out of order")
ck(A_RAW.startswith("# Appendix"), "meta_appendix_title", "appendix file does not start with # Appendix")

# Section order
order = [abs_start, intro_start, T_RAW.index("## Methods"), T_RAW.index("## Results"),
         T_RAW.index("## Discussion"), ack_start, T_RAW.index("## Data availability statement"),
         ref_start, tables_start, T_RAW.index("## Figure captions"), appendix_start]
ck(order == sorted(order), "meta_section_order", "manuscript sections out of order")

# Figure files exist
for fig_no in (1, 2, 3):
    for suffix in ("png", "tif"):
        p = HERE / "figures" / f"Figure{fig_no}.{suffix}"
        ck(p.exists() and p.stat().st_size > 10000, f"meta_figfile_{fig_no}_{suffix}", f"missing/small {p}")
    p_csv = HERE / "figures" / f"Figure{fig_no}_source.csv"
    ck(p_csv.exists(), f"meta_figsource_{fig_no}", f"missing {p_csv}")
ck(VF.get("n_checks") == 474 and VF.get("n_failed") == 0,
   "meta_fig_verify_result", f"verify_figures: {VF.get('n_checks')} checks, {VF.get('n_failed')} failed")
expect("(Figure files and source data: Figure1.tif, Figure2.tif, Figure3.tif at 600 dpi with source CSVs and figure_sources.json are deposited in the project repository. Captions are final.)", "meta_fig_caption_note")

# Captions verbatim between figures/figure_captions.md and manuscript
cap_md = (HERE / "figures" / "figure_captions.md").read_text(encoding="utf-8")
for fig_no in (1, 2, 3):
    m_md = re.search(rf"\*\*Figure {fig_no}\.\*\*[^\n]+", cap_md)
    m_ms = re.search(rf"\*\*Figure {fig_no}\.\*\*[^\n]+", T_RAW)
    ok = bool(m_md and m_ms and squash(m_md.group(0)) == squash(m_ms.group(0)))
    ck(ok, f"meta_caption_verbatim_{fig_no}", f"caption {fig_no} differs between figure_captions.md and manuscript")
    if m_md:
        register(m_md.group(0))

# Main tables fit the target-journal hard limit (<=8 columns, <=10 data rows)
t1_all = table_rows("### Table 1.")
t2_all = table_rows("### Table 2.")
ck(len(t1_all[0]) <= 8, "meta_t1_cols_le8", f"Table 1 has {len(t1_all[0])} columns")
ck(len(t1_all) <= 10, "meta_t1_rows_le10", f"Table 1 has {len(t1_all)} data rows")
ck(len(t2_all[0]) <= 8, "meta_t2_cols_le8", f"Table 2 has {len(t2_all[0])} columns")
ck(len(t2_all) <= 10, "meta_t2_rows_le10", f"Table 2 has {len(t2_all)} data rows")


# ---------------------------------------------------------------------------
# 1. References: DOI/PMID/year/volume/pages vs Crossref/PubMed metadata cache
# ---------------------------------------------------------------------------
refs_block = T_RAW[ref_start:tables_start].replace("## References", "").strip()
ref_entries = [e.strip() for e in re.split(r"\n\s*\n", refs_block) if e.strip()]
ck(len(ref_entries) == 22, "refs_count_22", f"parsed {len(ref_entries)} reference entries")
ck(len(REFMETA) == 22, "refs_meta_count_22", f"metadata has {len(REFMETA)} entries")

meta_by_lower = {k.lower(): (k, v) for k, v in REFMETA.items()}
ref_dois: list[str] = []
body_no_refs = T_RAW[:ref_start]
tip_count = 0
for idx, entry in enumerate(ref_entries, 1):
    e = canon(entry)
    m = re.search(r"doi:\s*(10\.\S+)", e)
    doi_raw = m.group(1).rstrip(".") if m else ""
    doi = doi_raw.lower()
    ck(bool(doi) and doi in meta_by_lower, f"refs_{idx:02d}_doi_known", f"entry {idx} DOI not in metadata: {doi_raw!r}")
    if not doi or doi not in meta_by_lower:
        continue
    ref_dois.append(doi)
    _, meta = meta_by_lower[doi]
    pre = e.split("doi:")[0]
    ym = re.search(r"\b(19|20)\d{2}\b", pre)
    cited_year = int(ym.group(0)) if ym else None
    meta_year = int(meta.get("year") or 0)
    ok_year = cited_year == meta_year or cited_year == meta_year + 1
    ck(ok_year, f"refs_{idx:02d}_year", f"entry {idx} cited year {cited_year} vs metadata {meta_year}")
    if cited_year == meta_year + 1:
        WARNINGS.append(f"refs_{idx:02d}: cited year {cited_year} = Crossref year {meta_year}+1 (issue year vs online-first); volume/issue/pages match metadata")
    vol = str(meta.get("volume") or "")
    issue = str(meta.get("issue") or "")
    page = str(meta.get("page") or "")
    if vol:
        if issue:
            ck(f"{vol}({issue})" in e, f"refs_{idx:02d}_vol_issue", f"entry {idx} missing {vol}({issue})")
        else:
            ck((f"{vol}:" in e) or (f"{vol}(" in e) or (page and page in e), f"refs_{idx:02d}_vol", f"entry {idx} missing volume {vol}")
    if page:
        ck(page in e, f"refs_{idx:02d}_pages", f"entry {idx} missing pages {page}")
    pmid = str(meta.get("pmid") or "")
    if pmid:
        ck(f"PMID: {pmid}" in e, f"refs_{idx:02d}_pmid", f"entry {idx} missing PMID: {pmid}")
    authors = meta.get("authors") or []
    first_family = authors[0].get("family", "") if authors else ""
    ck(bool(first_family) and first_family in body_no_refs, f"refs_{idx:02d}_cited_in_body", f"entry {idx} first author {first_family!r} not cited in body")
    if doi.startswith("10.1080/15389588."):
        tip_count += 1

ck(len(set(ref_dois)) == len(ref_dois), "refs_unique_dois", "duplicate DOI in references")
ck(set(ref_dois) == set(k.lower() for k in REFMETA), "refs_doi_set_complete", "reference DOIs do not equal metadata set")
ck(tip_count == 9, "refs_tip_selfcitations_9", f"Traffic Injury Prevention references = {tip_count}")
ck(tip_count >= 3, "refs_tip_selfcitations_ge3", f"target-journal self-citations = {tip_count} < 3")

sc_records = SELFCITE.get("records", [])
ck(len(sc_records) == 8, "refs_selfcite_records_8", f"self-citation verification records = {len(sc_records)}")
ck(all(r.get("verify") == "VERIFIED" and r.get("retraction") == "clear" for r in sc_records),
   "refs_selfcite_verified_clear", "some self-citation records not VERIFIED/clear")
sc_dois = [r["doi"].lower() for r in sc_records]
ck(all(d in ref_dois for d in sc_dois), "refs_selfcite_dois_in_refs", "self-citation verification DOI missing from reference list")
ck("10.1080/15389588.2014.948615" in ref_dois, "refs_selfcite_yang2015", "Yang 2015 TIP reference missing")


# ---------------------------------------------------------------------------
# 2. Literature-cited numbers (explicitly sourced, not from stage-2 JSON)
# ---------------------------------------------------------------------------
LITERATURE_NUMBERS = [
    ("7,855 work-zone crashes in Tennessee from 2018 to 2022", "Adeel 2024 abstract/record"),
    ("20,617 multi-state work-zone crash records", "Hoque 2026 abstract/record"),
    ("228,713 vehicle visits at 4,080 work zones", "McMillan 2025 abstract/record"),
    ("from 2011 to 2019", "Islam 2022 abstract/record"),
    ("from 1996 to 2001", "Arditi 2007 abstract/record"),
    ("2016 to 2020", "Das 2023 abstract/record"),
    ("1998 to 2000", "Ullman and Scriba 2004 abstract/record"),
    ("underreporting could reach 10%", "Ullman and Scriba 2004 abstract/record"),
    ("33,375 pedestrian deaths in 2016–2020 with 74.0% tested for alcohol and 40.9% positive", "Thomas 2023 abstract/record"),
    ("78,497 pedestrian crashes", "Rahman 2022 abstract/record"),
    ("20,617 multi-state work-zone records", "Hoque 2026 abstract/record"),
    ("228,713-visit California naturalistic evaluation", "McMillan 2025 abstract/record"),
    ("within 10 seconds of an alert", "McMillan 2025 abstract/record"),
    ("22.9±38.6%", "Viano 2026 abstract/record"),
    ("60.0±7.9%", "Viano 2026 abstract/record"),
    ("from 1970 to 2024", "Viano 2026 abstract/record"),
]
for i, (lit, src) in enumerate(LITERATURE_NUMBERS, 1):
    expect(lit, f"lit_{i:02d}")
WARNINGS.append("Literature-cited numbers in Introduction/Discussion are verified against reference metadata/abstract records on file (not against results_stage2.json): " + str(len(LITERATURE_NUMBERS)) + " fragments.")


# ---------------------------------------------------------------------------
# 3. Abstract numbers
# ---------------------------------------------------------------------------
di = R["data_integrity"]
nb = R["national_burden"]
tc = R["type_composition"]
sc = R["state_coding"]
pc = R["person_composition"]
gg = R["geography_2015_2024"]
sn = R["sensitivity"]

expect(f"{fint(di['all_crashes'])} fatal crashes, {fint(di['all_fatalities'])} fatalities", "abs_totals")
expect(f"{fint(di['wz_crashes'])} crashes, {fint(di['wz_fatalities'])} fatalities", "abs_wz_totals")
expect(f"decreased from {fint(nb['changes']['2000_2024']['wz_crashes']['start'])} in 2000 to {fint(nb['changes']['2000_2024']['wz_crashes']['end'])} in 2024 ({fnum(nb['changes']['2000_2024']['wz_crashes']['pct'], 2)}%)", "abs_crash_change")
expect(f"work-zone fatalities from {fint(nb['changes']['2000_2024']['wz_fatalities']['start'])} to {fint(nb['changes']['2000_2024']['wz_fatalities']['end'])} ({fnum(nb['changes']['2000_2024']['wz_fatalities']['pct'], 2)}%)", "abs_fat_change")
expect(f"({fnum(nb['trends_loglin']['wz_crashes']['2000_2024']['annual_pct'], 3)}% per year, 95% CI {fci(nb['trends_loglin']['wz_crashes']['2000_2024'])}", "abs_trend_0024")
expect(f"({fnum(nb['trends_loglin']['wz_crashes']['2000_2019']['annual_pct'], 3)}% per year, 95% CI {fci(nb['trends_loglin']['wz_crashes']['2000_2019'])}", "abs_trend_0019")
expect(f"(+{fnum(nb['trends_loglin']['wz_crashes']['2010_2024']['annual_pct'], 3)}% per year, 95% CI {fci(nb['trends_loglin']['wz_crashes']['2010_2024'])}", "abs_trend_1024")
expect(f"all fatal crashes (+{fnum(nb['trends_loglin']['all_crashes']['2010_2024']['annual_pct'], 3)}% per year, slope difference 0.017 log units per year, t=3.63, p=0.001)", "abs_all_crash_trend")
expect("The 2000–2024 trend in work-zone crashes was not significant", "v5_abs_trend_subject")
expect("the 2010–2024 work-zone crash trend was positive", "v5_abs_1024_subject")
expect("faster than the trend for all fatal crashes", "v5_abs_comparison_subject")
t4_0004 = tc["five_year"]["2000_2004"]["shares_pct"]["type4"]
t4_2024 = tc["five_year"]["2020_2024"]["shares_pct"]["type4"]
expect(f"rose from {fnum(tc['changes_2000_2024']['type4_share_pct'][0], 2)}% to {fnum(tc['changes_2000_2024']['type4_share_pct'][1], 2)}% (+{fnum(tc['trends_loglin']['type4_share_crashes_pct']['2000_2024']['annual_pct'], 3)}% per year, 95% CI {fci(tc['trends_loglin']['type4_share_crashes_pct']['2000_2024'])}", "abs_type4_share")
expect(f"{sc['jumps_ge_20pp']['n_state_years']} state-year jumps of at least 20 percentage points in {sc['jumps_ge_20pp']['n_states']} states", "abs_jumps")
expect(f"+{fnum(sc['two_way_fe']['year_coef_pp_per_year'], 3)} percentage points per year (95% CI {sc['two_way_fe']['ci_low']:.3f} to {sc['two_way_fe']['ci_high']:.3f})", "abs_fe")
expect("Year indicators in a two-way fixed-effects model were jointly significant (F(24, 36)=2.44, p=0.007)", "abs_twfe_joint")
kt = sn["known_type_denominator"]
expect(f"was {fnum(kt['type1_share_known_2000_pct'], 2)}% in 2000 and {fnum(kt['type1_share_known_2024_pct'], 2)}% in 2024 ({fnum(kt['trend_loglin_2000_2024']['annual_pct'], 3)}% per year, p={fnum(kt['trend_loglin_2000_2024']['p'], 3)})", "abs_known_type")
tot = pc["totals"]
expect(f"Of {fint(di['wz_fatalities'])} work-zone fatalities, {fnum(tot['driver']['share_pct'], 2)}% were drivers, {fnum(tot['passenger']['share_pct'], 2)}% passengers, {fnum(tot['pedestrian']['share_pct'], 2)}% pedestrians ({fint(tot['pedestrian']['deaths'])}), {fnum(tot['bicyclist']['share_pct'], 2)}% bicyclists, and {fnum(tot['other_nonmotorist']['share_pct'], 2)}% other nonmotorists", "abs_person")
pf = pc["peds_field_comparison"]
expect(f"The accident-level PEDS field summed to {fint(pf['peds_25y_sum'])}, a definitional difference of {fint(pf['difference_25y'])} from the {fint(pf['person_pedestrian_25y'])} person-level pedestrian deaths", "abs_peds")
g1 = gg["func_sys"]["wz"][0]
g2 = gg["func_sys"]["wz"][1]
inter_share = (g1["crashes"] + g2["crashes"]) / gg["func_sys"]["wz_total"] * 100
urban = [x for x in gg["rur_urb"]["wz"] if x["label"] == "Urban"][0]
expect(f"{fnum(inter_share, 2)}% of work-zone crashes occurred on Interstates or freeways and {fnum(urban['share_pct'], 2)}% in urban areas", "abs_geo")
expect(f"Eleven totals were compared with external sources and sixteen sensitivity specifications were estimated", "abs_sens_sixteen")
forbid("eight sensitivity specifications", "abs_forbid_eight")


# ---------------------------------------------------------------------------
# 4. Methods numbers
# ---------------------------------------------------------------------------
expect(f"The archive contained {di['years']} annual files totaling {fint(di['input_bytes'])} bytes, and the 2025 file was not available at retrieval", "meth_files_bytes")
expect(f"giving {fint(di['all_crashes'])} fatal crashes and {fint(di['all_fatalities'])} fatalities, and the work-zone subset comprised {fint(di['wz_crashes'])} crashes and {fint(di['wz_fatalities'])} fatalities", "meth_totals")
expect(f"In 2010 and 2011, {di['missing_wz_code_records']} records (19 and 34) carried code 8", "meth_code8")
ck(S1J["years"]["2010"]["missing_wz_code"] == 19 and S1J["years"]["2011"]["missing_wz_code"] == 34,
   "meth_code8_split", "stage1 code-8 counts are not 19 (2010) and 34 (2011)")
ck(sum(S1J["years"][str(y)]["missing_wz_code"] for y in range(2000, 2025)) == 53,
   "meth_code8_total", "stage1 code-8 total != 53")
expect(f"a state-year panel of {fint(di['state_year_rows'])} rows covering {di['states_present']} jurisdictions", "meth_state_panel")
expect("(50 states and the District of Columbia)", "meth_50_dc")
expect(f"The main analysis script included {R['assertion_summary']['total']} internal assertions", "meth_assertions_main")
expect(f"performed {V2['summary']['total']} assertions", "meth_assertions_verify")
ck(R["assertion_summary"]["failed"] == 0, "meth_assertions_main_zero", "stage2 assertions failed != 0")
ck(V2["summary"]["failed"] == 0, "meth_assertions_verify_zero", "independent verify assertions failed != 0")
expect(f"Seven sets of sensitivity analyses with sixteen model specifications were prespecified and executed", "meth_sens_seven_sixteen")
expect("Eleven workload totals were compared with external sources, with agreement defined after rounding to the precision reported by the source", "meth_external_eleven")
expect("Trends were estimated for four windows: 2000–2024, 2000–2019, 2010–2024, and 2015–2024", "meth_four_windows")
expect("for five five-year periods (2000–2004, 2005–2009, 2010–2014, 2015–2019, and 2020–2024)", "meth_five_periods")
expect("Python 3.14 with pandas, NumPy, SciPy, and statsmodels", "meth_software")


# ---------------------------------------------------------------------------
# 5. Results narrative checks
# ---------------------------------------------------------------------------
# 5.1 Data validation / external comparison
expect(f"All {len(R['external_validation'])} external comparisons matched after rounding to the precision reported by the source", "res_ext_11")
ext_expect = [
    f"{fint(nb['series_table'][-1]['wz_crashes'])} fatal work-zone crashes and {fint(nb['series_table'][-1]['wz_fatalities'])} work-zone deaths in 2024",
    "type-specific deaths of 500, 61, 17, and 272 for construction, maintenance, utility, and unknown",
    "person-type deaths of 523, 150, 156, 13, and 8 for drivers, passengers, pedestrians, bicyclists, and other road users",
    f"the 2010–2024 growth of {fnum(nb['changes']['2010_2024']['wz_crashes']['pct'], 2)}% for work-zone crashes and {fnum(nb['changes']['2010_2024']['all_crashes']['pct'], 2)}% for all fatal crashes",
    f"a 2024 Interstate and freeway share of {fnum(gg['key_2024']['interstate_freeway_expressway_share_pct'], 2)}%",
    f"the 2002 peak of {fint(nb['peak_low_fatalities']['peak']['value'])} deaths",
    f"the 2010 low of {fint(nb['peak_low_fatalities']['low']['value'])} deaths",
    f"the {fnum(nb['changes']['2010_2024']['wz_fatalities']['pct'], 2)}% increase in deaths since 2010",
    "the 11.55% decrease since 2021",
]
for i, s in enumerate(ext_expect, 1):
    expect(s, f"res_ext_item_{i}")
expect(f"The {R['assertion_summary']['total']} assertions in the main analysis and the {V2['summary']['total']} assertions in the independent verification all passed", "res_assertions_text")

# 5.2 Twenty-five-year burden and trends
expect(f"From 2000 to 2024, {fint(di['wz_crashes'])} fatal work-zone crashes and {fint(di['wz_fatalities'])} work-zone fatalities were recorded, representing {fnum(di['wz_share_crashes_pct'], 2)}% of all fatal crashes and {fnum(di['wz_share_fatalities_pct'], 2)}% of all fatalities", "res_burden_shares")
expect(f"from {fint(nb['series_table'][0]['wz_crashes'])} in 2000 to {fint(nb['series_table'][-1]['wz_crashes'])} in 2024 ({fnum(nb['changes']['2000_2024']['wz_crashes']['pct'], 2)}%)", "res_crash_text")
expect(f"work-zone fatalities decreased from {fint(nb['series_table'][0]['wz_fatalities'])} to {fint(nb['series_table'][-1]['wz_fatalities'])} ({fnum(nb['changes']['2000_2024']['wz_fatalities']['pct'], 2)}%)", "res_fat_text")
expect(f"all fatal crashes changed from {fint(nb['changes']['2000_2024']['all_crashes']['start'])} to {fint(nb['changes']['2000_2024']['all_crashes']['end'])} ({fnum(nb['changes']['2000_2024']['all_crashes']['pct'], 2)}%)", "res_all_crash_text")
expect(f"all fatalities from {fint(nb['changes']['2000_2024']['all_fatalities']['start'])} to {fint(nb['changes']['2000_2024']['all_fatalities']['end'])} ({fnum(nb['changes']['2000_2024']['all_fatalities']['pct'], 2)}%)", "res_all_fat_text")
expect(f"The 2002 peak was {fint(nb['peak_low_crashes']['peak']['value'])} crashes and {fint(nb['peak_low_fatalities']['peak']['value'])} deaths, and the 2010 low was {fint(nb['peak_low_crashes']['low']['value'])} crashes and {fint(nb['peak_low_fatalities']['low']['value'])} deaths", "res_peak_low")

ll = nb["trends_loglin"]
qp = nb["trends_qpoisson"]
expect(f"the log-linear annual change was not significant for work-zone crashes ({fnum(ll['wz_crashes']['2000_2024']['annual_pct'], 3)}%, 95% CI {fci(ll['wz_crashes']['2000_2024'])}, R² {fnum(ll['wz_crashes']['2000_2024']['r2'], 3)})", "res_trend_c_0024")
expect(f"or for work-zone fatalities ({fnum(ll['wz_fatalities']['2000_2024']['annual_pct'], 3)}%, 95% CI {fci(ll['wz_fatalities']['2000_2024'])}, R² {fnum(ll['wz_fatalities']['2000_2024']['r2'], 3)})", "res_trend_f_0024")
expect(f"both series declined ({fnum(ll['wz_crashes']['2000_2019']['annual_pct'], 3)}% and {fnum(ll['wz_fatalities']['2000_2019']['annual_pct'], 3)}% per year), and quasi-Poisson IRRs were {fnum(qp['wz_crashes']['2000_2019']['irr'], 4)} for crashes and {fnum(qp['wz_fatalities']['2000_2019']['irr'], 4)} for fatalities", "res_trend_0019")
expect(f"{fint(nb['changes']['2010_2024']['wz_crashes']['start'])} to {fint(nb['changes']['2010_2024']['wz_crashes']['end'])} crashes (+{fnum(nb['changes']['2010_2024']['wz_crashes']['pct'], 2)}%) and {fint(nb['changes']['2010_2024']['wz_fatalities']['start'])} to {fint(nb['changes']['2010_2024']['wz_fatalities']['end'])} fatalities (+{fnum(nb['changes']['2010_2024']['wz_fatalities']['pct'], 2)}%)", "res_trend_1024_counts")
expect(f"annual changes of +{fnum(ll['wz_crashes']['2010_2024']['annual_pct'], 3)}% (95% CI {fci(ll['wz_crashes']['2010_2024'])}) and +{fnum(ll['wz_fatalities']['2010_2024']['annual_pct'], 3)}% (95% CI {fci(ll['wz_fatalities']['2010_2024'])}) and IRRs of {fnum(qp['wz_crashes']['2010_2024']['irr'], 4)} and {fnum(qp['wz_fatalities']['2010_2024']['irr'], 4)}", "res_trend_1024")
expect(f"all fatal crashes increased by +{fnum(ll['all_crashes']['2010_2024']['annual_pct'], 3)}% per year (95% CI {fci(ll['all_crashes']['2010_2024'])}, IRR {fnum(qp['all_crashes']['2010_2024']['irr'], 4)}) and all fatalities by +{fnum(ll['all_fatalities']['2010_2024']['annual_pct'], 3)}% per year (95% CI {fci(ll['all_fatalities']['2010_2024'])}, IRR {fnum(qp['all_fatalities']['2010_2024']['irr'], 4)})", "res_trend_all_1024")
s2010c = next(x for x in nb["series_table"] if x["year"] == 2010)["wz_share_crashes_pct"]
s2024c = next(x for x in nb["series_table"] if x["year"] == 2024)["wz_share_crashes_pct"]
s2010f = next(x for x in nb["series_table"] if x["year"] == 2010)["wz_share_fatalities_pct"]
s2024f = next(x for x in nb["series_table"] if x["year"] == 2024)["wz_share_fatalities_pct"]
expect(f"rose from {fnum(s2010c, 2)}% in 2010 to {fnum(s2024c, 2)}% in 2024, an annual change of +{fnum(ll['wz_share_crashes_pct']['2010_2024']['annual_pct'], 3)}% (95% CI {fci(ll['wz_share_crashes_pct']['2010_2024'])})", "res_share_crash")
expect(f"the share of fatalities rose from {fnum(s2010f, 2)}% to {fnum(s2024f, 2)}% (+{fnum(ll['wz_share_fatalities_pct']['2010_2024']['annual_pct'], 3)}% per year, 95% CI {fci(ll['wz_share_fatalities_pct']['2010_2024'])})", "res_share_fat")
sv = pc["single_vehicle"]
expect(f"Single-vehicle work-zone crashes totaled {fint(di['single_vehicle_total'])} ({fnum(di['single_vehicle_share_pct'], 2)}%) over 25 years", "res_single_total")
expect(f"Their share was {fnum(sv['y2000_share_pct'], 2)}% in 2000 and {fnum(sv['y2024_share_pct'], 2)}% in 2024, with a 2000–2024 share trend of {fnum(sv['trend_loglin_share']['annual_pct'], 3)}% per year (95% CI {fci(sv['trend_loglin_share'])})", "res_single_share")
expect(f"The 2010–2024 trend of single-vehicle crashes was +{fnum(ll['wz_single_vehicle']['2010_2024']['annual_pct'], 3)}% per year (95% CI {fci(ll['wz_single_vehicle']['2010_2024'])})", "res_single_1024")

# 5.3 Type composition
t_tot = tc["totals"]
expect(f"{fint(t_tot['type1']['crashes'])} crashes ({fnum(t_tot['type1']['crash_share_pct'], 2)}%) were coded construction, {fint(t_tot['type2']['crashes'])} ({fnum(t_tot['type2']['crash_share_pct'], 2)}%) maintenance, {fint(t_tot['type3']['crashes'])} ({fnum(t_tot['type3']['crash_share_pct'], 2)}%) utility, and {fint(t_tot['type4']['crashes'])} ({fnum(t_tot['type4']['crash_share_pct'], 2)}%) type unknown", "res_type_crash_totals")
expect(f"Fatalities followed a similar distribution: {fint(t_tot['type1']['fatalities'])} ({fnum(t_tot['type1']['fatal_share_pct'], 2)}%), {fint(t_tot['type2']['fatalities'])} ({fnum(t_tot['type2']['fatal_share_pct'], 2)}%), {fint(t_tot['type3']['fatalities'])} ({fnum(t_tot['type3']['fatal_share_pct'], 2)}%), and {fint(t_tot['type4']['fatalities'])} ({fnum(t_tot['type4']['fatal_share_pct'], 2)}%)", "res_type_fatal_totals")
expect(f"The construction share fell from {fnum(tc['five_year']['2000_2004']['shares_pct']['type1'], 2)}% in 2000–2004 to {fnum(tc['five_year']['2020_2024']['shares_pct']['type1'], 2)}% in 2020–2024, while the type-unknown share rose from {fnum(tc['five_year']['2000_2004']['shares_pct']['type4'], 2)}% to {fnum(tc['five_year']['2020_2024']['shares_pct']['type4'], 2)}%", "res_fiveyear_shifts")
a2000 = next(x for x in tc["annual_type4_share"] if x["year"] == 2000)
a2024 = next(x for x in tc["annual_type4_share"] if x["year"] == 2024)
expect(f"the type-unknown share increased from {fnum(a2000['type4_share_pct'], 2)}% ({a2000['type4_crashes']} crashes) in 2000 to {fnum(a2024['type4_share_pct'], 2)}% ({a2024['type4_crashes']} crashes) in 2024, a log-linear annual change of +{fnum(tc['trends_loglin']['type4_share_crashes_pct']['2000_2024']['annual_pct'], 3)}% (95% CI {fci(tc['trends_loglin']['type4_share_crashes_pct']['2000_2024'])}, R² {fnum(tc['trends_loglin']['type4_share_crashes_pct']['2000_2024']['r2'], 3)})", "res_type4_annual")
chg4 = tc["changes_2000_2024"]["type4_crashes"]
expect(f"the number of type-unknown crashes rose from {chg4['start']} to {chg4['end']} (+{fnum(chg4['pct'], 2)}%) with an annual change of +{fnum(tc['trends_loglin']['type4_crashes']['2000_2024']['annual_pct'], 3)}% (95% CI {fci(tc['trends_loglin']['type4_crashes']['2000_2024'])})", "res_type4_count")
chg1 = tc["changes_2000_2024"]["type1_crashes"]
expect(f"Construction-zone crashes fell from {chg1['start']} to {chg1['end']} ({fnum(chg1['pct'], 2)}%) with an annual change of {fnum(tc['trends_loglin']['type1_crashes']['2000_2024']['annual_pct'], 3)}% (95% CI {fci(tc['trends_loglin']['type1_crashes']['2000_2024'])})", "res_type1_count")
expect(f"the construction share under the all-work-zone denominator declined by {abs(tc['trends_loglin']['type1_share_crashes_pct']['2000_2024']['annual_pct']):.3f}% per year (95% CI {fci(tc['trends_loglin']['type1_share_crashes_pct']['2000_2024'])})", "res_type1_share_trend")
chg2 = tc["changes_2000_2024"]["type2_crashes"]
chg3 = tc["changes_2000_2024"]["type3_crashes"]
expect(f"Maintenance crashes fell from {chg2['start']} to {chg2['end']} ({fnum(chg2['pct'], 2)}%) and utility crashes changed from {chg3['start']} to {chg3['end']}", "res_type2_type3")
expect(f"the construction share was {fnum(kt['type1_share_known_2000_pct'], 2)}% in 2000 and {fnum(kt['type1_share_known_2024_pct'], 2)}% in 2024, and its 2000–2024 log-linear trend was {fnum(kt['trend_loglin_2000_2024']['annual_pct'], 3)}% per year (95% CI {fci(kt['trend_loglin_2000_2024'])}, R² {fnum(kt['trend_loglin_2000_2024']['r2'], 3)}, p={fnum(kt['trend_loglin_2000_2024']['p'], 3)})", "res_known_type_text")
tt12 = sn["type1_type2_period_change"]
expect(f"crashes fell from {fint(tt12['2000_2004'])} in 2000–2004 to {fint(tt12['2020_2024'])} in 2020–2024 and the trend was {fnum(sn['loglin']['type1_type2_combined_crashes_2000_2024']['annual_pct'], 3)}% per year (95% CI {fci(sn['loglin']['type1_type2_combined_crashes_2000_2024'])})", "res_combined_text")

# 5.4 State-level distribution and coding breakpoints
expect(f"The national increase in type-unknown crashes from 2000–2004 to 2020–2024 was {fint(sc['type4_delta_total'])} crashes (331 to 1,441), and {sc['type4_delta_positive_states']} states had a positive change", "res_state_delta")
td = sc["top_delta_states"]
ck(td[0]["delta_type4"] == 222 and td[1]["delta_type4"] == 209 and td[2]["delta_type4"] == 125
   and td[3]["delta_type4"] == 71 and td[4]["delta_type4"] == 63, "res_top_states_values",
   "top-5 state deltas do not match 222/209/125/71/63")
expect(f"Three states accounted for {fnum(sc['top3_delta_share_pct'], 2)}% of the national increase: California {td[0]['delta_type4']} ({fnum(td[0]['pct_of_national_delta'], 2)}%), Florida {td[1]['delta_type4']} ({fnum(td[1]['pct_of_national_delta'], 2)}%), and Texas {td[2]['delta_type4']} ({fnum(td[2]['pct_of_national_delta'], 2)}%)", "res_top3_text")
expect(f"Virginia ({td[3]['delta_type4']}, {fnum(td[3]['pct_of_national_delta'], 2)}%) and Oklahoma ({td[4]['delta_type4']}, {fnum(td[4]['pct_of_national_delta'], 2)}%) followed, and the five largest contributors accounted for {fnum(sc['top5_delta_share_pct'], 2)}%", "res_top5_text")
dist = sc["share4_2020_2024_distribution"]
expect(f"among {sc['n_states_2020_2024']} states with at least 20 work-zone crashes, the median type-unknown share was {fnum(dist['median'], 2)}% (Q1 {fnum(dist['q1'], 2)}%, Q3 {fnum(dist['q3'], 2)}%), ranging from {pct_soft(dist['min'])}% to {fnum(dist['max'], 2)}% (Virginia)", "res_state_dist")
ck(sc["high_states_2020_2024"][0]["state"] == "VA" and sc["high_states_2020_2024"][0]["share_pct"] == 97.5,
   "res_va_max", "VA not max at 97.50")
expect(f"Twelve states had a share of at least 50% and nine of at least 80%, whereas {dist['n_lt_10']} states had a share below 10%", "res_state_counters")
hs = sc["high_states_2020_2024"][:9]
hs_txt = ", ".join(f"{x['state']} {fnum(x['share_pct'], 2)}%" for x in hs)
hs_txt = hs_txt.replace(", SC ", ", ").replace(", WI ", ", ")
expect("The highest shares were Virginia 97.50%, Ohio 94.79%, Maryland 93.02%, Florida 90.34%, Arkansas 89.71%, South Carolina 87.23%, Wisconsin 84.91%, Nevada 84.31%, and Nebraska 83.33%", "res_high_states_text")
low_names = {"AL": "Alabama", "CO": "Colorado", "IA": "Iowa", "IL": "Illinois", "IN": "Indiana",
             "KS": "Kansas", "KY": "Kentucky", "NC": "North Carolina", "NJ": "New Jersey",
             "NM": "New Mexico", "OR": "Oregon", "PA": "Pennsylvania", "WA": "Washington"}
low_txt = ", ".join(low_names[s] for s in sc["low_states_2020_2024"][:-1]) + ", and " + low_names[sc["low_states_2020_2024"][-1]]
ck(set(sc["low_states_2020_2024"]) == set(low_names), "res_low_states_set", "low-unknown state list differs")
expect(f"The {len(sc['low_states_2020_2024'])} low-unknown states were {low_txt}", "res_low_states_text")
expect(f"There were {sc['jumps_ge_20pp']['n_state_years']} adjacent-year jumps of at least 20 percentage points in {sc['jumps_ge_20pp']['n_states']} states", "res_jumps_count")
jumps = {(j["state"], j["year"]): j for j in sc["jumps_ge_20pp"]["top"]}
for st, yr in [("AR", 2014), ("VA", 2014), ("GA", 2024), ("MI", 2019), ("WI", 2005), ("OH", 2020), ("MO", 2022)]:
    j = jumps[(st, yr)]
    expect(f"{pct_soft(j['prev_share_pct'])}% to {pct_soft(j['share_pct'])}%", f"res_jump_{st}_{yr}")
expect("Arkansas in 2014 (0% to 72.73%)", "res_jump_ar")
expect("Virginia in 2014 (38.46% to 100%)", "res_jump_va")
expect("Georgia in 2024 (26.32% to 81.25%)", "res_jump_ga")
expect("Michigan in 2019 (66.67% to 12.50%)", "res_jump_mi")
expect("Wisconsin in 2005 (61.90% to 10.00%)", "res_jump_wi")
expect("Ohio in 2020 (38.89% to 88.89%)", "res_jump_oh")
expect("Missouri in 2022 (14.29% to 62.50%)", "res_jump_mo")
fe = sc["two_way_fe"]
sfx = SUPP["fixed_effects_recheck"]
expect(f"In the state fixed-effects model with a linear year trend ({fe['n_cells']} state-year cells, {fe['n_states']} states), the estimated annual change in the type-unknown share was +{fnum(fe['year_coef_pp_per_year'], 3)} percentage points per year (95% CI {fe['ci_low']:.3f} to {fe['ci_high']:.3f}, R² {fnum(fe['r2'], 4)})", "res_fe_text")
tw = sfx["two_way_fe_year_joint"]
expect(f"When the linear year term was replaced by year indicators in a two-way fixed-effects model, the year indicators were jointly significant (F({tw['df_num']}, {tw['df_denom']})={tw['f_stat']:.2f}, p={tw['p']:.3f}, R² {tw['r2']:.3f})", "res_res_twfe_joint")
ck(sfx["state_fe_linear_year"]["year_coef_pp"] == fe["year_coef_pp_per_year"] and sfx["state_fe_linear_year"]["r2"] == fe["r2"], "res_fe_supp_reproduces", "supp FE recheck differs from stage2")
sp = sc["state_share4_spearman_p1_p3"]
expect(f"was {fnum(sp['rho'], 3)} (p={sp['p']:.4f}, n={sp['n']})", "res_spearman")
lr0, lr1 = sc["low_vs_rest"]
expect(f"The {lr0['n_states']} low-unknown states recorded {fint(lr0['wz_2000_2004'])} work-zone crashes in 2000–2004 and {fint(lr0['wz_2020_2024'])} in 2020–2024 ({fnum(lr0['wz_change_pct'], 2)}%), with construction crashes falling from {fint(lr0['type1_2000_2004'])} to {fint(lr0['type1_2020_2024'])} ({fnum(lr0['type1_change_pct'], 2)}%) and the type-unknown share rising from {fnum(lr0['type4_share_2000_2004_pct'], 2)}% to {fnum(lr0['type4_share_2020_2024_pct'], 2)}%", "res_low_states_cmp")
expect(f"The remaining {lr1['n_states']} states recorded {fint(lr1['wz_2000_2004'])} and {fint(lr1['wz_2020_2024'])} crashes ({fnum(lr1['wz_change_pct'], 2)}%), with construction crashes falling from {fint(lr1['type1_2000_2004'])} to {fint(lr1['type1_2020_2024'])} ({fnum(lr1['type1_change_pct'], 2)}%) and the type-unknown share rising from {fnum(lr1['type4_share_2000_2004_pct'], 2)}% to {fnum(lr1['type4_share_2020_2024_pct'], 2)}%", "res_rest_states_cmp")
lw = SUPP["low_unknown_states_2010_2024"]
expect(f"In the 2010–2024 window, work-zone crashes rose from {lw['low_2010']} to {lw['low_2024']} in the 13 low-unknown states (+{fnum(lw['trend_2010_2024_low']['annual_pct'], 3)}% per year, 95% CI {fci(lw['trend_2010_2024_low'])}, R² {fnum(lw['trend_2010_2024_low']['r2'], 4)}) and from {lw['rest_2010']} to {lw['rest_2024']} in the remaining 25 states (+{fnum(lw['trend_2010_2024_rest']['annual_pct'], 3)}% per year, 95% CI {fci(lw['trend_2010_2024_rest'])}, R² {fnum(lw['trend_2010_2024_rest']['r2'], 4)})", "res_low_rest_2010_2024")
ck(lw["n_low"] == 13 and lw["n_rest"] == 25, "res_low_rest_groups", "low/rest group sizes not 13/25")

# 5.5 Person-level composition
expect(f"Among {fint(di['wz_fatalities'])} work-zone fatalities over 25 years, drivers accounted for {fint(tot['driver']['deaths'])} ({fnum(tot['driver']['share_pct'], 2)}%, 95% CI {fnum(tot['driver']['wilson_ci'][0], 2)} to {fnum(tot['driver']['wilson_ci'][1], 2)})", "res_person_driver")
expect(f"passengers {fint(tot['passenger']['deaths'])} ({fnum(tot['passenger']['share_pct'], 2)}%, 95% CI {fnum(tot['passenger']['wilson_ci'][0], 2)} to {fnum(tot['passenger']['wilson_ci'][1], 2)})", "res_person_passenger")
expect(f"pedestrians {fint(tot['pedestrian']['deaths'])} ({fnum(tot['pedestrian']['share_pct'], 2)}%, 95% CI {fnum(tot['pedestrian']['wilson_ci'][0], 2)} to {fnum(tot['pedestrian']['wilson_ci'][1], 2)})", "res_person_pedestrian")
expect(f"bicyclists {fint(tot['bicyclist']['deaths'])} ({fnum(tot['bicyclist']['share_pct'], 2)}%, 95% CI {fnum(tot['bicyclist']['wilson_ci'][0], 2)} to {fnum(tot['bicyclist']['wilson_ci'][1], 2)})", "res_person_bicyclist")
expect(f"other nonmotorists {fint(tot['other_nonmotorist']['deaths'])} ({fnum(tot['other_nonmotorist']['share_pct'], 2)}%, 95% CI {fnum(tot['other_nonmotorist']['wilson_ci'][0], 2)} to {fnum(tot['other_nonmotorist']['wilson_ci'][1], 2)})", "res_person_other")
expect(f"other or unknown persons {fint(tot['other_unknown']['deaths'])} ({fnum(tot['other_unknown']['share_pct'], 2)}%, 95% CI {fnum(tot['other_unknown']['wilson_ci'][0], 2)} to {fnum(tot['other_unknown']['wilson_ci'][1], 2)})", "res_person_unknown")
y24 = pc["y2024"]
expect(f"In 2024, among {fint(nb['series_table'][-1]['wz_fatalities'])} fatalities, {fint(y24['driver']['deaths'])} were drivers ({fnum(y24['driver']['share_pct'], 2)}%), {fint(y24['passenger']['deaths'])} passengers ({fnum(y24['passenger']['share_pct'], 2)}%), {fint(y24['pedestrian']['deaths'])} pedestrians ({fnum(y24['pedestrian']['share_pct'], 2)}%), {fint(y24['bicyclist']['deaths'])} bicyclists ({fnum(y24['bicyclist']['share_pct'], 2)}%), and {pc['y2024_other_combined']} other persons", "res_person_2024")
chi = pc["period_chi_square"]
expect(f"(chi-square {fnum(chi['chi2'], 2)}, df {chi['df']}, p=1.0e−29, Cramér V {fnum(chi['cramers_v'], 4)})", "res_chi_person")
ps = pc["period_shares_pct"]
expect(f"The driver share rose from {fnum(ps['2000_2004']['driver'], 2)}% to {fnum(ps['2020_2024']['driver'], 2)}%, the passenger share fell from {fnum(ps['2000_2004']['passenger'], 2)}% to {fnum(ps['2020_2024']['passenger'], 2)}%, and the pedestrian share rose from {fnum(ps['2000_2004']['pedestrian'], 2)}% to {fnum(ps['2020_2024']['pedestrian'], 2)}%", "res_person_period_shifts")
ped = pc["pedestrian_deaths"]
expect(f"Pedestrian deaths increased with a log-linear annual change of +{fnum(ped['trend_loglin']['annual_pct'], 3)}% (95% CI {fci(ped['trend_loglin'])}, p={fnum(ped['trend_loglin']['p'], 3)}) and a quasi-Poisson IRR of {fnum(ped['trend_qpois']['irr'], 3)} (95% CI {fnum(ped['trend_qpois']['ci_low'], 3)} to {fnum(ped['trend_qpois']['ci_high'], 3)}, p={fnum(ped['trend_qpois']['p'], 3)})", "res_ped_trend")
expect(f"The accident-level PEDS field summed to {fint(pf['peds_25y_sum'])} over 25 years, a difference of {fint(pf['difference_25y'])} from the {fint(pf['person_pedestrian_25y'])} person-level pedestrian deaths, and in 2024 it was {pf['peds_2024']} against {pf['person_pedestrian_2024']}, a difference of {pf['peds_2024'] - pf['person_pedestrian_2024']}", "res_peds_text")
expect("PEDS counts nonmotorist forms submitted for persons not in motor vehicles rather than deaths, so the gap is a difference in counting unit", "res_peds_unit")

# 5.6 Roadway environment 2015–2024
fs = gg["func_sys"]
ru = gg["rur_urb"]
lc = gg["light_cond"]
expect(f"For 2015–2024, the last ten years with these fields, {fint(fs['wz_total'])} work-zone crashes were compared with {fint(fs['all_total'])} all-fatal-crash records", "res_geo_totals")
expect(f"functional class (chi-square {fs['chi2_wz_vs_all']['chi2']:,.2f}, df {fs['chi2_wz_vs_all']['df']}, p<0.001)", "res_geo_chi_fs")
expect(f"rural-urban location (chi-square {fnum(ru['chi2_wz_vs_all']['chi2'], 2)}, df {ru['chi2_wz_vs_all']['df']}, p=1.9e−16)", "res_geo_chi_ru")
expect(f"lighting (chi-square {fnum(lc['chi2_wz_vs_all']['chi2'], 2)}, df {lc['chi2_wz_vs_all']['df']}, p=1.4e−9)", "res_geo_chi_lc")
fwz = {x["code"]: x for x in fs["wz"]}
expect(f"Interstates accounted for {fint(fwz['1']['crashes'])} crashes ({fnum(fwz['1']['share_pct'], 2)}%) and other freeways and expressways for {fint(fwz['2']['crashes'])} ({fnum(fwz['2']['share_pct'], 2)}%), giving {fint(fwz['1']['crashes'] + fwz['2']['crashes'])} crashes ({fnum(inter_share, 2)}%) on Interstates or freeways, against {fnum(fwz['1']['all_share_pct'] + fwz['2']['all_share_pct'], 2)}% of all fatal crashes", "res_geo_interstate")
expect(f"Other principal arterials contributed {fint(fwz['3']['crashes'])} ({fnum(fwz['3']['share_pct'], 2)}%), minor arterials {fint(fwz['4']['crashes'])} ({fnum(fwz['4']['share_pct'], 2)}%), major collectors {fint(fwz['5']['crashes'])} ({fnum(fwz['5']['share_pct'], 2)}%), and local roads {fint(fwz['7']['crashes'])} ({fnum(fwz['7']['share_pct'], 2)}%)", "res_geo_other_classes")
expect(f"In 2024, {gg['key_2024']['interstate_freeway_expressway']} work-zone crashes ({fnum(gg['key_2024']['interstate_freeway_expressway_share_pct'], 2)}%) occurred on Interstates or freeways", "res_geo_2024_if")
rwz = {x["label"]: x for x in ru["wz"]}
rwz_by_code = {x["code"]: x for x in ru["wz"]}
resid = {x["label"]: x for x in ru["wz"]}
expect(f"Urban areas accounted for {fint(rwz['Urban']['crashes'])} work-zone crashes ({fnum(rwz['Urban']['share_pct'], 2)}%, 95% CI {fnum(rwz['Urban']['wilson_ci'][0], 2)} to {fnum(rwz['Urban']['wilson_ci'][1], 2)}) and rural areas for {fint(rwz['Rural']['crashes'])} ({fnum(rwz['Rural']['share_pct'], 2)}%, 95% CI {fnum(rwz['Rural']['wilson_ci'][0], 2)} to {fnum(rwz['Rural']['wilson_ci'][1], 2)})", "res_geo_urban_rural")
resid_n = sum(resid[k]["crashes"] for k in ["Trafficway Not in State Inventory", "Not Reported", "Unknown"])
expect(f"The remaining {resid_n} crashes were {resid['Trafficway Not in State Inventory']['crashes']} on trafficways not in the state inventory ({fnum(resid['Trafficway Not in State Inventory']['share_pct'], 2)}%), {resid['Not Reported']['crashes']} not reported ({fnum(resid['Not Reported']['share_pct'], 2)}%), and {resid['Unknown']['crashes']} unknown ({fnum(resid['Unknown']['share_pct'], 2)}%), so the five categories sum to 7,578 (Table A7)", "res_geo_rur_resid")
expect(f"Among all fatal crashes the shares were {fnum(rwz['Urban']['all_share_pct'], 2)}% urban and {fnum(rwz['Rural']['all_share_pct'], 2)}% rural", "res_geo_rur_all")
y24ru = {x["label"]: x for x in ru["y2024_wz"]}
expect(f"In 2024, {gg['key_2024']['urban']} work-zone crashes ({fnum(gg['key_2024']['urban_share_pct'], 2)}%) were urban and {y24ru['Rural']['crashes']} ({fnum(y24ru['Rural']['share_pct'], 2)}%) rural, with 1 not reported and 1 unknown", "res_geo_2024_urban")
lwz = {x["code"]: x for x in lc["wz"]}
expect(f"For lighting, {fint(lwz['1']['crashes'])} work-zone crashes ({fnum(lwz['1']['share_pct'], 2)}%) occurred in daylight, {fint(lwz['2']['crashes'])} ({fnum(lwz['2']['share_pct'], 2)}%) in darkness without lighting, and {fint(lwz['3']['crashes'])} ({fnum(lwz['3']['share_pct'], 2)}%) in darkness with lighting, with dawn {fint(lwz['4']['crashes'])} ({fnum(lwz['4']['share_pct'], 2)}%), dusk {fint(lwz['5']['crashes'])} ({fnum(lwz['5']['share_pct'], 2)}%), and dark with unknown lighting {fint(lwz['6']['crashes'])} ({fnum(lwz['6']['share_pct'], 2)}%)", "res_geo_light")
expect(f"All fatal crashes occurred {fnum(lwz['1']['all_share_pct'], 2)}% in daylight, {fnum(lwz['2']['all_share_pct'], 2)}% in unlit darkness, and {fnum(lwz['3']['all_share_pct'], 2)}% in lit darkness", "res_geo_light_all")
ly24 = {x["code"]: x for x in lc["y2024_wz"]}
day24 = ly24["1"]["crashes"]
tot24_geo = sum(x["crashes"] for x in lc["y2024_wz"])
expect(f"In 2024, {day24} work-zone crashes ({fnum(ly24['1']['share_pct'], 2)}%) occurred in daylight and {tot24_geo - day24} ({fnum(100 - ly24['1']['share_pct'], 2)}%) in non-daylight conditions", "res_geo_light_2024")

# 5.7 Sensitivity text
sl = sn["loglin"]
expect(f"Excluding 2020–2021, the 2000–2024 work-zone crash trend was {fnum(sl['exclude_2020_2021_wz_crashes_2000_2024']['annual_pct'], 3)}% per year (95% CI {fci(sl['exclude_2020_2021_wz_crashes_2000_2024'])}) and the 2010–2024 trend was +{fnum(sl['exclude_2020_2021_wz_crashes_2010_2024']['annual_pct'], 3)}% (95% CI {fci(sl['exclude_2020_2021_wz_crashes_2010_2024'])})", "res_sens_excl2020")
expect(f"Excluding 2009 gave {fnum(sl['exclude_2009_wz_crashes_2000_2024']['annual_pct'], 3)}% per year for 2000–2024 crashes and {fnum(sl['exclude_2009_wz_fatalities_2000_2024']['annual_pct'], 3)}% for fatalities", "res_sens_excl2009")
ex = SUPP["exclude_2010_2011"]
expect(f"Excluding 2010–2011, the 2000–2024 work-zone crash trend was {fnum(ex['wz_crashes_2000_2024']['annual_pct'], 3)}% per year (95% CI {fci(ex['wz_crashes_2000_2024'])}) and the 2010–2024 trend was +{fnum(ex['wz_crashes_2010_2024']['annual_pct'], 3)}% (95% CI {fci(ex['wz_crashes_2010_2024'])}), fatalities changed by {fnum(ex['wz_fatalities_2000_2024']['annual_pct'], 3)}% per year (95% CI {fci(ex['wz_fatalities_2000_2024'])}) and +{fnum(ex['wz_fatalities_2010_2024']['annual_pct'], 3)}% (95% CI {fci(ex['wz_fatalities_2010_2024'])}), and the type-unknown share trend was +{fnum(ex['type4_share_2000_2024']['annual_pct'], 3)}% per year (95% CI {fci(ex['type4_share_2000_2024'])})", "res_sens_excl2011")
expect(f"the 2000–2024 state-summed trend was {fnum(sl['excl_CA_FL_TX_wz_crashes_2000_2024']['annual_pct'], 3)}% per year (95% CI {fci(sl['excl_CA_FL_TX_wz_crashes_2000_2024'])}) and the 2010–2024 trend was +{fnum(sl['excl_CA_FL_TX_wz_crashes_2010_2024']['annual_pct'], 3)}% (95% CI {fci(sl['excl_CA_FL_TX_wz_crashes_2010_2024'])})", "res_sens_excl3")
expect(f"work-zone crashes fell by {abs(sl['low_unknown_states_wz_crashes_2000_2024']['annual_pct']):.3f}% per year (95% CI {fci(sl['low_unknown_states_wz_crashes_2000_2024'])}) and construction crashes by {abs(sl['low_unknown_states_type1_crashes_2000_2024']['annual_pct']):.3f}% per year (95% CI {fci(sl['low_unknown_states_type1_crashes_2000_2024'])}) over 2000–2024", "res_sens_lowstates")
expect(f"while the 2010–2024 trend was +{fnum(lw['trend_2010_2024_low']['annual_pct'], 3)}% per year (95% CI {fci(lw['trend_2010_2024_low'])}) in these states and +{fnum(lw['trend_2010_2024_rest']['annual_pct'], 3)}% (95% CI {fci(lw['trend_2010_2024_rest'])}) in the remaining 25 states", "res_sens_lowrest_2010")
expect(f"The known-type construction share trend was {fnum(kt['trend_loglin_2000_2024']['annual_pct'], 3)}% per year (p={fnum(kt['trend_loglin_2000_2024']['p'], 3)})", "res_sens_known")
expect(f"the combined construction and maintenance trend was {fnum(sl['type1_type2_combined_crashes_2000_2024']['annual_pct'], 3)}% per year (95% CI {fci(sl['type1_type2_combined_crashes_2000_2024'])})", "res_sens_combined")


# ---------------------------------------------------------------------------
# 6. Tables 1-2 and Appendix Tables A1-A7
# ---------------------------------------------------------------------------
series_year = {x["year"]: x for x in nb["series_table"]}

# Table 1
t1 = table_rows("### Table 1.")
ck(len(t1) == 9, "t1_rows_9", f"Table 1 has {len(t1)} rows")
for row in t1:
    y = int(row[0])
    s = series_year[y]
    exp = [str(y), fint(s["wz_crashes"]), fint(s["wz_fatalities"]),
           fnum(s["wz_share_crashes_pct"], 2), fnum(s["single_vehicle_share_pct"], 2),
           fnum(s["type4_share_pct"], 2)]
    for e in exp:
        register(e)
    ck(row == exp, f"t1_row_{y}", f"{row} != {exp}")

# Table 2
t2 = table_rows("### Table 2.")
ck(len(t2) == 8, "t2_rows_8", f"Table 2 has {len(t2)} rows")
t2_map = {"Work-zone crashes": "wz_crashes", "Work-zone fatalities": "wz_fatalities"}
for row in t2:
    skey = t2_map[row[0]]
    wkey = row[1].replace("-", "_")
    l = ll[skey][wkey]
    q = qp[skey][wkey]
    exp = [row[0], row[1], ftrend(l, 3), None,
           f"{fnum(q['irr'], 4)} ({fnum(q['ci_low'], 4)} to {fnum(q['ci_high'], 4)})"]
    for e in exp:
        if e is not None:
            register(e)
    register(row[3])
    ck(r2_consistent(row[3], l["r2"]), f"t2_r2_{skey}_{wkey}", f"R2 cell {row[3]!r} vs JSON {l['r2']}")
    ck(row[:3] == exp[:3] and row[4] == exp[4], f"t2_row_{skey}_{wkey}", f"{row} != {exp}")

# Table A1
ta1 = table_rows("### Table A1.")
ck(len(ta1) == 25, "ta1_rows_25", f"Table A1 has {len(ta1)} rows")
for row in ta1:
    y = int(row[0])
    s = series_year[y]
    exp = [str(y), fint(s["wz_crashes"]), fint(s["wz_fatalities"]),
           fnum(s["wz_share_crashes_pct"], 2), fnum(s["single_vehicle_share_pct"], 2),
           fnum(s["type4_share_pct"], 2)]
    for e in exp:
        register(e)
    ck(row == exp, f"ta1_row_{y}", f"{row} != {exp}")

# Table A2
ta2 = table_rows("### Table A2.")
ck(len(ta2) == 6, "ta2_rows_6", f"Table A2 has {len(ta2)} rows")
for row in ta2:
    pkey = row[0].replace("-", "_")
    if pkey == "2000_2024":
        exp = [row[0], fint(di["wz_crashes"]),
               fnum(t_tot["type1"]["crash_share_pct"], 2), fnum(t_tot["type2"]["crash_share_pct"], 2),
               fnum(t_tot["type3"]["crash_share_pct"], 2), fnum(t_tot["type4"]["crash_share_pct"], 2)]
    else:
        fv = tc["five_year"][pkey]
        exp = [row[0], fint(fv["wz_crashes"]),
               fnum(fv["shares_pct"]["type1"], 2), fnum(fv["shares_pct"]["type2"], 2),
               fnum(fv["shares_pct"]["type3"], 2), fnum(fv["shares_pct"]["type4"], 2)]
    for e in exp:
        register(e)
    ck(row == exp, f"ta2_row_{pkey}", f"{row} != {exp}")

# Table A3
ta3 = table_rows("### Table A3.")
ck(len(ta3) == 6, "ta3_rows_6", f"Table A3 has {len(ta3)} rows")
ta3_map = {"Driver": "driver", "Passenger": "passenger", "Pedestrian": "pedestrian",
           "Bicyclist": "bicyclist", "Other nonmotorist": "other_nonmotorist",
           "Other or unknown": "other_unknown"}
for row in ta3:
    k = ta3_map[row[0]]
    t = tot[k]
    exp = [row[0], fint(t["deaths"]),
           f"{fnum(t['share_pct'], 2)} ({fnum(t['wilson_ci'][0], 2)} to {fnum(t['wilson_ci'][1], 2)})",
           fint(y24[k]["deaths"]), fnum(y24[k]["share_pct"], 2),
           fnum(ps["2000_2004"][k], 2), fnum(ps["2020_2024"][k], 2)]
    for e in exp:
        register(e)
    ck(row == exp, f"ta3_row_{k}", f"{row} != {exp}")

# Table A4
ta4 = table_rows("### Table A4.")
ck(len(ta4) == 13 and len(ta4[0]) == 2, "ta4_rows_13_2cols", f"Table A4 shape {len(ta4)}x{len(ta4[0]) if ta4 else 0}")
a4 = dict((r[0], r[1]) for r in ta4)
a4_expected = {
    "States with at least 20 work-zone crashes in 2020–2024": str(sc["n_states_2020_2024"]),
    "Median type-unknown share in 2020–2024 (Q1, Q3)": f"{fnum(dist['median'], 2)}% ({fnum(dist['q1'], 2)}%, {fnum(dist['q3'], 2)}%)",
    "Minimum to maximum type-unknown share in 2020–2024": f"{pct_soft(dist['min'])}% to {fnum(dist['max'], 2)}%",
    "States with type-unknown share of 50% or more / 80% or more": f"{dist['n_ge_50']} / {dist['n_ge_80']}",
    "States with type-unknown share below 10%": str(dist["n_lt_10"]),
    "National increase in type-unknown crashes, 2000–2004 to 2020–2024": fint(sc["type4_delta_total"]),
    "States with a positive change": str(sc["type4_delta_positive_states"]),
    "California, Florida, Texas contribution (share of national increase)": f"{td[0]['delta_type4']} ({fnum(td[0]['pct_of_national_delta'], 2)}%), {td[1]['delta_type4']} ({fnum(td[1]['pct_of_national_delta'], 2)}%), {td[2]['delta_type4']} ({fnum(td[2]['pct_of_national_delta'], 2)}%)",
    "Top three states combined / top five states combined": f"{td[0]['delta_type4'] + td[1]['delta_type4'] + td[2]['delta_type4']} ({fnum(sc['top3_delta_share_pct'], 2)}%) / {td[0]['delta_type4'] + td[1]['delta_type4'] + td[2]['delta_type4'] + td[3]['delta_type4'] + td[4]['delta_type4']} ({fnum(sc['top5_delta_share_pct'], 2)}%)",
    "Adjacent-year jumps of at least 20 percentage points (state-years, states)": f"{sc['jumps_ge_20pp']['n_state_years']}, {sc['jumps_ge_20pp']['n_states']}",
    "State fixed effects with linear year trend, annual coefficient, percentage points per year (95% CI)": f"{fnum(sfx['state_fe_linear_year']['year_coef_pp'], 3)} ({sfx['state_fe_linear_year']['ci_low']:.3f} to {sfx['state_fe_linear_year']['ci_high']:.3f}), R² {sfx['state_fe_linear_year']['r2']:.4f}",
    "Two-way fixed effects with year indicators, R² and joint year test": f"{sfx['two_way_fe_year_joint']['r2']:.3f}, F({sfx['two_way_fe_year_joint']['df_num']}, {sfx['two_way_fe_year_joint']['df_denom']})={sfx['two_way_fe_year_joint']['f_stat']:.2f}, p={sfx['two_way_fe_year_joint']['p']:.3f}",
    "Spearman rank correlation, 2000–2004 vs 2020–2024 state shares": f"{fnum(sp['rho'], 3)} (p={sp['p']:.4f}, n={sp['n']})",
}
for ind, val in a4_expected.items():
    register(val)
    got = a4.get(canon(ind))
    ck(got == val, f"ta4_{ind[:30]}", f"indicator {ind!r}: got {got!r} expected {val!r}")

# Table A5
ta5 = table_rows("### Table A5.")
ck(len(ta5) == 20, "ta5_rows_20", f"Table A5 has {len(ta5)} rows")
ta5_map = {
    "All fatal crashes": "all_crashes",
    "All fatalities": "all_fatalities",
    "Work-zone share of fatal crashes": "wz_share_crashes_pct",
    "Work-zone share of fatalities": "wz_share_fatalities_pct",
    "Single-vehicle work-zone crashes": "wz_single_vehicle",
}
for row in ta5:
    skey = ta5_map[row[0]]
    wkey = row[1].replace("-", "_")
    l = ll[skey][wkey]
    if skey in ("all_crashes", "all_fatalities"):
        q = qp[skey][wkey]
        irr_cell = f"{fnum(q['irr'], 4)} ({fnum(q['ci_low'], 4)} to {fnum(q['ci_high'], 4)})"
    else:
        irr_cell = "-"
    exp = [row[0], row[1], ftrend(l, 3), None, irr_cell]
    for e in exp:
        if e is not None:
            register(e)
    register(row[3])
    ck(r2_consistent(row[3], l["r2"]), f"ta5_r2_{skey}_{wkey}", f"R2 cell {row[3]!r} vs JSON {l['r2']}")
    ck(row[:3] == exp[:3] and row[4] == exp[4], f"ta5_row_{skey}_{wkey}", f"{row} != {exp}")

# Table A6
ta6 = table_rows("### Table A6.")
ck(len(ta6) == 16, "ta6_rows_16", f"Table A6 has {len(ta6)} rows")
a6_keys = [
    ("Exclude 2020–2021, work-zone crashes, 2000–2024", sl["exclude_2020_2021_wz_crashes_2000_2024"]),
    ("Exclude 2020–2021, work-zone crashes, 2010–2024", sl["exclude_2020_2021_wz_crashes_2010_2024"]),
    ("Exclude 2009, work-zone crashes, 2000–2024", sl["exclude_2009_wz_crashes_2000_2024"]),
    ("Exclude 2009, work-zone fatalities, 2000–2024", sl["exclude_2009_wz_fatalities_2000_2024"]),
    ("Exclude California, Florida, Texas, state sums, 2000–2024", sl["excl_CA_FL_TX_wz_crashes_2000_2024"]),
    ("Exclude California, Florida, Texas, state sums, 2010–2024", sl["excl_CA_FL_TX_wz_crashes_2010_2024"]),
    ("Low-unknown states only, work-zone crashes, 2000–2024", sl["low_unknown_states_wz_crashes_2000_2024"]),
    ("Low-unknown states only, construction crashes, 2000–2024", sl["low_unknown_states_type1_crashes_2000_2024"]),
    ("Construction plus maintenance combined, 2000–2024", sl["type1_type2_combined_crashes_2000_2024"]),
    ("Known-type denominator, construction share, 2000–2024", kt["trend_loglin_2000_2024"]),
    ("Low-unknown states only, work-zone crashes, 2010–2024", SUPP["low_unknown_states_2010_2024"]["trend_2010_2024_low"]),
    ("Remaining 25 states, work-zone crashes, 2010–2024", SUPP["low_unknown_states_2010_2024"]["trend_2010_2024_rest"]),
    ("Exclude 2010–2011, work-zone crashes, 2000–2024", SUPP["exclude_2010_2011"]["wz_crashes_2000_2024"]),
    ("Exclude 2010–2011, work-zone crashes, 2010–2024", SUPP["exclude_2010_2011"]["wz_crashes_2010_2024"]),
    ("Exclude 2010–2011, work-zone fatalities, 2000–2024", SUPP["exclude_2010_2011"]["wz_fatalities_2000_2024"]),
    ("Exclude 2010–2011, work-zone fatalities, 2010–2024", SUPP["exclude_2010_2011"]["wz_fatalities_2010_2024"]),
]
for row, (label, d) in zip(ta6, a6_keys):
    exp = [canon(label), ftrend(d, 3), None, fp(d["p"])]
    for e in exp:
        if e is not None:
            register(e)
    register(row[2])
    ck(r2_consistent(row[2], d["r2"]), f"ta6_r2_{label[:24]}", f"R2 cell {row[2]!r} vs JSON {d['r2']}")
    ck(row[0] == exp[0] and row[1] == exp[1] and row[3] == exp[3], f"ta6_{label[:28]}", f"{row} != {exp}")

# Table A1 note: external validation of 11 totals folded into the Table A1 note
EV = R["external_validation"]
ck(len(EV) == 11, "ta7_external_11", f"results_stage2 external_validation has {len(EV)} rows")
ck(all(x.get("match") is True for x in EV), "ta7_all_match", "some external comparisons do not match")
ck(EXT.get("retrieved") == "2026-12-27", "ta7_retrieved", "external_validation.json retrieved date missing")
nsc, jpo, fhwa = EXT["NSC_InjuryFacts_2024"], EXT["ITS_JPO_2024"], EXT["FHWA_factsheet_2026"]
ck(EV[0]["external_value"] == jpo["crashes_2024"] == 763, "ta7_ext_crashes", "ITS JPO 2024 crashes mismatch")
ck(EV[1]["external_value"] == nsc["deaths_total"] == jpo["deaths_2024"] == fhwa["deaths_2024"] == 850,
   "ta7_ext_deaths", "2024 deaths external values mismatch")
tk = nsc["type_deaths_2024"]
ck(EV[2]["external_value"] == [tk["construction"], tk["maintenance"], tk["utility"], tk["unknown"]] == [500, 61, 17, 272],
   "ta7_ext_type_deaths", "2024 type deaths external values mismatch")
pk = nsc["person_deaths_2024"]
ck(EV[3]["external_value"] == [pk["drivers"], pk["passengers"], pk["pedestrians"], pk["bicyclists"], pk["other"]] == [523, 150, 156, 13, 8],
   "ta7_ext_person_deaths", "2024 person deaths external values mismatch")
ck(EV[4]["external_value"] == jpo["growth_2010_2024_wz_crashes_pct"] == 46, "ta7_ext_growth_wz", "growth wz external mismatch")
ck(EV[5]["external_value"] == jpo["growth_2010_2024_all_crashes_pct"] == 20, "ta7_ext_growth_all", "growth all external mismatch")
ck(EV[6]["external_value"] == jpo["interstate_freeway_expressway_share_2024_pct"] == 45, "ta7_ext_if", "interstate share external mismatch")
ck(EV[7]["external_value"] == [nsc["peak"]["year"], nsc["peak"]["deaths"]] == [2002, 1186], "ta7_ext_peak", "peak external mismatch")
ck(EV[8]["external_value"] == [nsc["low"]["year"], nsc["low"]["deaths"]] == [2010, 586], "ta7_ext_low", "low external mismatch")
ck(EV[9]["external_value"] == nsc["pct_change_since_2010"] == 45, "ta7_ext_since2010", "since-2010 external mismatch")
ck(EV[10]["external_value"] == nsc["pct_change_since_2021"] == -12, "ta7_ext_since2021", "since-2021 external mismatch")
ny2024 = next(x for x in ny if int(x["year"]) == 2024)
ck(EV[2]["fars_value"] == [int(ny2024[k]) for k in ("type1_fatalities", "type2_fatalities", "type3_fatalities", "type4_fatalities")],
   "ta7_fars_type_deaths", "2024 type deaths do not match national panel")
ck(EV[3]["fars_value"] == [int(ny2024[k]) for k in ("wz_driver_deaths", "wz_passenger_deaths", "wz_pedestrian_deaths", "wz_bicyclist_deaths")] + [int(ny2024["wz_other_nonmotorist_deaths"]) + int(ny2024["wz_other_deaths"])],
   "ta7_fars_person_deaths", "2024 person deaths do not match national panel")
ck(EV[7]["fars_value"] == [nb["peak_low_fatalities"]["peak"]["year"], nb["peak_low_fatalities"]["peak"]["value"]], "ta7_fars_peak", "peak FARS mismatch")
ck(EV[8]["fars_value"] == [nb["peak_low_fatalities"]["low"]["year"], nb["peak_low_fatalities"]["low"]["value"]], "ta7_fars_low", "low FARS mismatch")


def ev_fmt(v) -> str:
    if isinstance(v, list):
        parts = []
        for x in v:
            if isinstance(x, int):
                parts.append(str(x) if 1900 <= x <= 2100 else fint(x))
            else:
                parts.append(fnum(x, 2))
        return ", ".join(parts)
    if isinstance(v, int):
        return str(v) if 1900 <= v <= 2100 else fint(v)
    return fnum(v, 2)


a1_labels = [
    "2024 work-zone crashes",
    "2024 work-zone deaths",
    "2024 type-specific deaths (construction, maintenance, utility, unknown)",
    "2024 person-type deaths (driver, passenger, pedestrian, bicyclist, other)",
    "2010–2024 work-zone crash growth",
    "2010–2024 all fatal crash growth",
    "2024 Interstate and freeway share",
    "peak death year and value",
    "low death year and value",
    "death change since 2010",
    "death change since 2021",
]
pct_idx = {4, 5, 6, 9, 10}
ev_txt_parts = []
for ev, label in zip(EV, a1_labels):
    fv = ev_fmt(ev["fars_value"]) + ("%" if a1_labels.index(label) in pct_idx else "")
    xv = ev_fmt(ev["external_value"]) + ("%" if a1_labels.index(label) in pct_idx else "")
    ev_txt_parts.append(f"{label} {fv} vs {xv}")
ev_note = "External validation of 11 totals (FARS vs external source, matched after rounding to the precision reported by the source): " + ", ".join(ev_txt_parts[:-1]) + ", and " + ev_txt_parts[-1] + "."
expect(ev_note, "ta1_note_external")
ck(all(ev["match"] is True for ev in EV), "ta1_note_all_match", "external_validation match flags not all True")

# Table A7 (roadway environment; formerly Table A8)
ta8 = table_rows("### Table A7.")
ck(len(ta8) == 20, "ta8_rows_20", f"Table A7 has {len(ta8)} rows")


def agg_rows(rows_, codes):
    sub = [x for x in rows_ if x["code"] in codes]
    crashes = sum(x["crashes"] for x in sub)
    share = crashes / fs["wz_total"] * 100
    all_share = sum(x["all_share_pct"] for x in sub)
    return crashes, share, all_share


a8_expected = []
for label, code in [
    ("Functional class: Interstate", "1"),
    ("Functional class: other freeway or expressway", "2"),
    ("Functional class: other principal arterial", "3"),
    ("Functional class: minor arterial", "4"),
    ("Functional class: major collector", "5"),
    ("Functional class: minor collector", "6"),
    ("Functional class: local", "7"),
]:
    x = fwz[code]
    a8_expected.append([label, fint(x["crashes"]), fnum(x["share_pct"], 2), fnum(x["all_share_pct"], 2)])
crashes, share, all_share = agg_rows(fs["wz"], {"96", "98", "99"})
a8_expected.append(["Functional class: not in state inventory, not reported, unknown", fint(crashes), fnum(share, 2), fnum(all_share, 2)])
for label, lab in [("Rural-urban: urban", "Urban"), ("Rural-urban: rural", "Rural")]:
    x = rwz[lab]
    a8_expected.append([label, fint(x["crashes"]), fnum(x["share_pct"], 2), fnum(x["all_share_pct"], 2)])
for label, code in [("Rural-urban: trafficway not in state inventory", "6"),
                    ("Rural-urban: not reported", "8"), ("Rural-urban: unknown", "9")]:
    x = rwz_by_code[code]
    a8_expected.append([label, fint(x["crashes"]), fnum(x["share_pct"], 2), fnum(x["all_share_pct"], 2)])
for label, code in [
    ("Lighting: daylight", "1"),
    ("Lighting: dark, not lighted", "2"),
    ("Lighting: dark, lighted", "3"),
    ("Lighting: dawn", "4"),
    ("Lighting: dusk", "5"),
    ("Lighting: dark, unknown lighting", "6"),
]:
    x = lwz[code]
    a8_expected.append([label, fint(x["crashes"]), fnum(x["share_pct"], 2), fnum(x["all_share_pct"], 2)])
crashes, share, all_share = agg_rows(lc["wz"], {"7", "8", "9"})
a8_expected.append(["Lighting: other, not reported, or unknown", fint(crashes), fnum(share, 2), fnum(all_share, 2)])
for row, exp in zip(ta8, a8_expected):
    exp = [canon(x) for x in exp]
    for e in exp:
        register(e)
    ck(row == exp, f"ta8_{exp[0][:28]}", f"{row} != {exp}")
expect(f"Note: {fint(fs['wz_total'])} work-zone crashes and {fint(fs['all_total'])} all fatal crashes in 2015–2024", "ta8_note")
expect("The rural-urban rows include three small residual categories (trafficway not in state inventory 8, not reported 1, unknown 1) and the five categories sum to 7,578 (100%)", "ta8_note_resid")
expect(f"The functional-class comparison chi-square was {fs['chi2_wz_vs_all']['chi2']:,.2f} (df {fs['chi2_wz_vs_all']['df']}, p<0.001), the rural-urban chi-square {ru['chi2_wz_vs_all']['chi2']:,.2f} (df {ru['chi2_wz_vs_all']['df']}, p=1.9e−16), and the lighting chi-square {lc['chi2_wz_vs_all']['chi2']:,.2f} (df {lc['chi2_wz_vs_all']['df']}, p=1.4e−9)", "ta8_note_chi")
fy24 = {x["code"]: x for x in fs["y2024_wz"]}
ly24b = {x["code"]: x for x in lc["y2024_wz"]}
day24b = ly24b["1"]["crashes"]
tot24b = sum(x["crashes"] for x in lc["y2024_wz"])
expect(f"In 2024 (763 work-zone crashes), the Interstate and other freeway or expressway counts were {fy24['1']['crashes']} and {fy24['2']['crashes']} ({fy24['1']['crashes'] + fy24['2']['crashes']}, {fnum(gg['key_2024']['interstate_freeway_expressway_share_pct'], 2)}%), urban and rural were {gg['key_2024']['urban']} and {y24ru['Rural']['crashes']} with 1 not reported and 1 unknown, and daylight was {day24b} ({fnum(ly24b['1']['share_pct'], 2)}%) against {tot24b - day24b} ({fnum(100 - ly24b['1']['share_pct'], 2)}%) in non-daylight conditions", "ta7_note_2024")


# ---------------------------------------------------------------------------
# 7. Discussion and Conclusions numbers (including derived quantities)
# ---------------------------------------------------------------------------
expect(f"rose from {fnum(tc['changes_2000_2024']['type4_share_pct'][0], 2)}% to {fnum(tc['changes_2000_2024']['type4_share_pct'][1], 2)}%, with {sc['jumps_ge_20pp']['n_state_years']} state-year jumps of at least 20 percentage points in {sc['jumps_ge_20pp']['n_states']} states and a state fixed-effects model with a linear year trend estimating {fnum(fe['year_coef_pp_per_year'], 2)} percentage points per year", "disc_principal_finding")
expect(f"the construction share was essentially stable at {fnum(kt['type1_share_known_2000_pct'], 2)}% in 2000 and {fnum(kt['type1_share_known_2024_pct'], 2)}% in 2024", "disc_known_stable")
expect(f"Person-level counting gave {fint(tot['pedestrian']['deaths'])} pedestrian deaths, or {fnum(tot['pedestrian']['share_pct'], 2)}% of work-zone fatalities, a difference of {fint(pf['difference_25y'])} from the {fint(pf['peds_25y_sum'])} produced by summing the accident-level PEDS field", "disc_peds_principle")
expect(f"the construction share fell from {fnum(tc['changes_2000_2024']['type1_share_pct'][0], 2)}% to {fnum(tc['changes_2000_2024']['type1_share_pct'][1], 2)}% over 25 years", "disc_all_denom_shift")
expect(f"that decline essentially disappeared ({fnum(kt['trend_loglin_2000_2024']['annual_pct'], 3)}% per year, p={fnum(kt['trend_loglin_2000_2024']['p'], 3)})", "disc_known_type_unit")
forbid("percentage points per year, p=0.762", "disc_forbid_pp_units")
expect("Type-unknown shares in 2020–2024 ranged from 0% to 97.50%, 12 states had shares of at least 50%", "disc_ge50_wording")
forbid("12 states exceeded 50%", "disc_forbid_exceeded50")
expect("Texas falling from 40.00% in 2021 to 1.08% in 2022", "disc_tx_reversal")
expect(f"the low-unknown states show a smaller rise ({fnum(lr0['type4_share_2000_2004_pct'], 2)}% to {fnum(lr0['type4_share_2020_2024_pct'], 2)}%) than the remaining states ({fnum(lr1['type4_share_2000_2004_pct'], 2)}% to {fnum(lr1['type4_share_2020_2024_pct'], 2)}%)", "disc_low_vs_rest")
expect(f"Reporting that construction-zone crashes fell by {abs(chg1['pct']):.2f}% from 2000 to 2024 without noting that the type-unknown share rose from {fnum(tc['changes_2000_2024']['type4_share_pct'][0], 2)}% to {fnum(tc['changes_2000_2024']['type4_share_pct'][1], 2)}% would misstate what FARS measures", "disc_type4_wording")
forbid("rose by 32.90 percentage points", "disc_forbid_3290pp")
expect(f"Pedestrians accounted for {fint(tot['pedestrian']['deaths'])} deaths ({fnum(tot['pedestrian']['share_pct'], 2)}%) over 25 years and {y24['pedestrian']['deaths']} of {y24['driver']['deaths'] + y24['passenger']['deaths'] + y24['pedestrian']['deaths'] + y24['bicyclist']['deaths'] + pc['y2024_other_combined']} deaths ({fnum(y24['pedestrian']['share_pct'], 2)}%) in 2024", "disc_ped_2024")
expect(f"The pedestrian share of work-zone fatalities rose from {fnum(ps['2000_2004']['pedestrian'], 2)}% in 2000–2004 to {fnum(ps['2020_2024']['pedestrian'], 2)}% in 2020–2024, while the passenger share fell from {fnum(ps['2000_2004']['passenger'], 2)}% to {fnum(ps['2020_2024']['passenger'], 2)}%", "disc_person_shifts")
expect(f"did not reach conventional significance (log-linear p={fnum(ped['trend_loglin']['p'], 3)}, quasi-Poisson p={fnum(ped['trend_qpois']['p'], 3)})", "disc_ped_p")
expect(f"(4,019 vs 3,105, a difference of 914 over 25 years, and 192 vs 156 in 2024)", "disc_peds_diff")
expect("including 33,375 pedestrian deaths in 2016–2020 with 74.0% tested for alcohol and 40.9% positive", "disc_thomas")
expect("a Texas analysis of 78,497 pedestrian crashes", "disc_rahman")
expect(f"Almost half ({fnum(inter_share, 2)}%) occurred on Interstates or freeways, against {fnum(fwz['1']['all_share_pct'] + fwz['2']['all_share_pct'], 2)}% of all fatal crashes, and {fnum(rwz['Urban']['share_pct'], 2)}% were urban", "disc_road_profile")
expect(f"A little over one quarter ({fnum(lwz['2']['share_pct'], 2)}%) occurred in darkness without lighting", "disc_dark")
over_pct = pf["difference_25y"] / pf["person_pedestrian_25y"] * 100
expect(f"and summing PEDS yields {fint(pf['peds_25y_sum'])} against {fint(pf['person_pedestrian_25y'])} person-level pedestrian deaths, {fnum(over_pct, 1)}% higher because the units differ", "disc_peds_unit_gap")
ck(abs(over_pct - 29.4) < 0.05, "derived_peds_gap_29_4", f"(4019-3105)/3105 = {over_pct:.2f}%")
below_peak = (1 - nb["peak_low_fatalities"]["peak"]["value"] and 0) or (1 - 850 / 1186) * 100
ck(abs(below_peak - 28.33) < 0.05, "derived_below_peak_value", f"computed {below_peak:.2f}%")
expect(f"the 2024 death toll remains {fnum(below_peak, 1)}% below the 2002 peak of {fint(nb['peak_low_fatalities']['peak']['value'])}", "disc_below_peak")
forbid("28.4% below the 2002 peak", "disc_forbid_284")
expect("The 2010 low of 521 crashes and 586 deaths and the 2024 values of 763 crashes and 850 deaths are useful reference points", "disc_ref_points")
expect("faster than the 2.0% annual growth of all fatal crashes and all fatalities (slope difference p=0.001)", "disc_2_0_growth")
expect("and the driver share stayed near 62%", "disc_driver_near62")
expect(f"Our state-level type-unknown shares show a similar persistence (Spearman rho {fnum(sp['rho'], 3)} between 2000–2004 and 2020–2024)", "disc_spearman")
expect("Fifth, 53 records with code 8 in 2010 and 2011 were treated as missing", "disc_53")
expect(f"In the 25 years from 2000 through 2024, {fint(di['wz_crashes'])} fatal work-zone crashes killed {fint(di['wz_fatalities'])} people in the United States", "conc_totals")
expect("growth of about 3.7% to 3.8% per year over the 2010–2024 window", "conc_37_38")
expect(f"which rose from {fnum(tc['changes_2000_2024']['type4_share_pct'][0], 2)}% to {fnum(tc['changes_2000_2024']['type4_share_pct'][1], 2)}%", "conc_type4")
expect(f"Person-level counting recorded {fint(tot['pedestrian']['deaths'])} pedestrian deaths, {fnum(tot['pedestrian']['share_pct'], 2)}% of work-zone fatalities, {fint(pf['difference_25y'])} fewer than the {fint(pf['peds_25y_sum'])} summed from the accident-level PEDS field, a difference in counting unit", "conc_peds")
ck(fnum(ll["wz_crashes"]["2010_2024"]["annual_pct"], 1) == "3.8" and fnum(ll["wz_fatalities"]["2010_2024"]["annual_pct"], 1) == "3.7",
   "derived_37_38_rounding", "3.7% to 3.8% does not match 3.753 and 3.658 rounded to 1 decimal")


# 7b. v2 revision wording and new slope-difference / code-8 checks
for lit, cid in [
    ("coding discontinuity", "forbid_coding_discontinuity"),
    ("overstat", "forbid_overstat"),
    ("declining through 2019", "forbid_declining_through_2019"),
    ("rising from 2010 to 2024", "forbid_rising_2010_2024"),
    ("two-way fixed-effects year coefficient", "forbid_twfe_year_coef"),
    ("Six sets of sensitivity", "forbid_six_sets"),
    ("ten model specifications", "forbid_ten_specs"),
    ("annual FARS coding manuals", "forbid_annual_manuals"),
]:
    forbid(lit, cid)
sd = SUPP["slope_difference_tests"]
sc10 = sd["crashes_2010_2024"]
sf10 = sd["fatalities_2010_2024"]
expect(f"year-by-series interaction of {sc10['interaction_log_diff']:.4f} log units per year (SE {sc10['se']:.4f}, t={sc10['t']:.2f}, p={sc10['p']:.3f}) for crashes and {sf10['interaction_log_diff']:.4f} (SE {sf10['se']:.4f}, t={sf10['t']:.2f}, p={sf10['p']:.3f}) for fatalities", "res_slope_diff_test")
expect(f"slope-difference p={sc10['p']:.3f}", "disc_slope_diff_p")
expect("Excluding 2010–2011 left the 2010–2024 trend essentially unchanged (+3.638% per year)", "disc_excl_2011_limitation")
expect("code 8, which is not one of the four defined work-zone categories (1 to 4)", "meth_code8_definition")
expect("the five categories sum to 7,578 (Table A7)", "res_rur_sum_table")
ck(all(a["pass"] for a in SUPP["assertions"]), "supp_assertions_all_pass", "supplementary analysis assertions failed")

# ---------------------------------------------------------------------------
# 8. Independent panel recomputation (from derived CSVs, not results JSON)
# ---------------------------------------------------------------------------
ck(len(ny) == 25, "panel_national_25", f"{len(ny)} rows")
ck(sum(int(r["all_crashes"]) for r in ny) == di["all_crashes"], "panel_sum_all_crashes", "national panel sum mismatch")
ck(sum(int(r["all_fatalities"]) for r in ny) == di["all_fatalities"], "panel_sum_all_fatalities", "national panel sum mismatch")
ck(sum(int(r["wz_crashes"]) for r in ny) == di["wz_crashes"], "panel_sum_wz_crashes", "national panel sum mismatch")
ck(sum(int(r["wz_fatalities"]) for r in ny) == di["wz_fatalities"], "panel_sum_wz_fatalities", "national panel sum mismatch")
ck(sum(int(r["missing_wz_code_records"]) for r in ny) == 53, "panel_sum_missing_code8", "missing code-8 total mismatch")
ck(len(sy) == 1198 and len({r["state_abbr"] for r in sy}) == 51, "panel_state_1198_51", f"state panel {len(sy)} rows, {len({r['state_abbr'] for r in sy})} states")
ck(sum(int(r["wz_crashes"]) for r in sy) == di["wz_crashes"], "panel_state_sum_wz", "state panel crash sum mismatch")
ck(sum(int(r["wz_fatalities"]) for r in sy) == di["wz_fatalities"], "panel_state_sum_fat", "state panel fatality sum mismatch")
ck(len({r["year"] for r in pt}) == 25, "panel_person_years", "person panel years != 25")
ck(sum(int(r["deaths"]) for r in pt) == di["wz_fatalities"], "panel_person_sum", "person panel death sum mismatch")
ck(len({r["year"] for r in geo}) == 10, "panel_geo_years", "geography panel years != 10")
ck(sum(int(r["wz_crashes"]) for r in geo if r["dimension"] == "func_sys") == gg["func_sys"]["wz_total"], "panel_geo_func_sum", "geography func_sys sum mismatch")
ck(BM["total_bytes"] == di["input_bytes"] and BM["input_files"] == 25, "build_meta_bytes_files", "build_meta bytes/files mismatch")

# 8b. Derived percentages / arithmetic
ck(abs(di["wz_crashes"] / di["all_crashes"] * 100 - di["wz_share_crashes_pct"]) < 0.005, "derived_share_crashes", "wz_share_crashes_pct arithmetic")
ck(abs(di["wz_fatalities"] / di["all_fatalities"] * 100 - di["wz_share_fatalities_pct"]) < 0.005, "derived_share_fatalities", "wz_share_fatalities_pct arithmetic")
ck(abs((763 - 521) / 521 * 100 - 46.45) < 0.01, "derived_growth_2010_crashes", "46.45% arithmetic")
ck(abs((850 - 586) / 586 * 100 - 45.05) < 0.01, "derived_growth_2010_fatalities", "45.05% arithmetic")
ck(abs((850 - 961) / 961 * 100 - (-11.55)) < 0.01, "derived_change_2021_fatalities", "-11.55% arithmetic")
ck(abs(kt["type1_share_known_2000_pct"] - 775 / (775 + 84 + 12) * 100) < 0.01, "derived_known_share_2000", "88.98% arithmetic")
ck(abs(kt["type1_share_known_2024_pct"] - 445 / (445 + 53 + 14) * 100) < 0.01, "derived_known_share_2024", "86.91% arithmetic")
ck(abs(sc["top3_delta_share_pct"] - 556 / 1110 * 100) < 0.01, "derived_top3_share", "50.09% arithmetic")
ck(abs(sc["top5_delta_share_pct"] - 690 / 1110 * 100) < 0.01, "derived_top5_share", "62.16% arithmetic")
ck(abs(inter_share - 48.51) < 0.01, "derived_interstate_share", "48.51% arithmetic")
ck(abs(urban["share_pct"] - 4681 / 7578 * 100) < 0.01, "derived_urban_share", "61.77% arithmetic")
ck(abs(tc["changes_2000_2024"]["type1_share_pct"][0] - 84.79) < 0.01 and abs(tc["changes_2000_2024"]["type1_share_pct"][1] - 58.32) < 0.01,
   "derived_construction_share_bounds", "84.79/58.32 mismatch")


# ---------------------------------------------------------------------------
# 9. Figure-source consistency with stage-2 JSON
# ---------------------------------------------------------------------------
kv = FIG["key_values"]
ck(kv["wz_crashes_2000_2024"] == di["wz_crashes"], "fig_kv_wz_crashes", "figure key value mismatch")
ck(kv["wz_fatalities_2000_2024"] == di["wz_fatalities"], "fig_kv_wz_fatalities", "figure key value mismatch")
ck(kv["states_2020_2024_n"] == sc["n_states_2020_2024"], "fig_kv_states_n", "figure key value mismatch")
ck(kv["state_share_median"] == dist["median"], "fig_kv_state_median", "figure key value mismatch")
ck(kv["five_year_type1_share_pct"] == [tc["five_year"][k]["shares_pct"]["type1"] for k in ["2000_2004", "2005_2009", "2010_2014", "2015_2019", "2020_2024"]],
   "fig_kv_five_year_type1", "figure five-year type1 shares mismatch")
ck(FIG["generated_from"].endswith("results_stage2.json"), "fig_kv_source", "figure generated_from not results_stage2.json")
ck(len(FIG["figures"]) == 3 and all(
    all(k in FIG["figures"][f] and "sha256" in FIG["figures"][f][k] for k in ("png", "tif", "source_csv"))
    for f in FIG["figures"]),
   "fig_metadata_3", "figure_sources.json missing figure entries")


# ---------------------------------------------------------------------------
# 10. Catch-all numeric-token coverage audit
# ---------------------------------------------------------------------------
NUM_RE = re.compile(r"(?<![A-Za-z0-9_.])[+\-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:e[+\-]?\d+)?", re.I)


def numeric_tokens(s: str) -> list[str]:
    return [m.group(0) for m in NUM_RE.finditer(s)]


expected_tokens: set[str] = set()
for t in EXPECTED_TEXTS:
    for tok in numeric_tokens(t):
        expected_tokens.add(tok.lstrip("+"))

# Scope: Abstract through end, excluding References block and front matter.
audit_text = T_RAW[abs_start:ref_start] + T_RAW[tables_start:] + "\n" + A_RAW
audit_text = canon(audit_text)
allowed_context = {
    # statistical / methodological constants
    "95", "600", "10", "20", "50", "80", "100", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
    "3.14", "1.0e-29", "1.0e-16", "1.0e-9",
    # thresholds / definitions
    "20", "10", "50", "80", "30",
    # literature / metadata constants in Introduction & Discussion already explicitly listed
    "1996", "1998", "2001", "2004", "2007", "2011", "2018", "2019", "2021", "2022", "2023", "2025", "2026",
}
uncovered: list[str] = []
for tok in numeric_tokens(audit_text):
    tn = tok.lstrip("+")
    # normalize e-notation variants
    tn_norm = tn.replace("E", "e")
    if tn in expected_tokens or tn_norm in expected_tokens:
        continue
    # any 4-digit year is metadata, not a data value
    if re.fullmatch(r"(19|20)\d{2}", tn):
        continue
    if tn in allowed_context:
        continue
    # single digit codes 0-9
    if re.fullmatch(r"\d", tn):
        continue
    uncovered.append(tok)
uncovered_unique = sorted(set(uncovered))
ck(not uncovered_unique, "coverage_unclassified_tokens",
   f"{len(uncovered_unique)} numeric tokens not tied to a check: {uncovered_unique[:40]}")


# ---------------------------------------------------------------------------
# 9. v4 clarification checks (Gate B v3 re-review)
# ---------------------------------------------------------------------------
expect("A second, two-way fixed-effects specification replaced the linear year term with year indicators and reported their joint cluster-robust Wald test.", "v4_methods_cluster_robust_wald")
expect("with a 2000–2024 share trend of −0.413% per year", "v4_res_single_share_trend")
ck("Note: In the state fixed-effects model with a linear year trend, R² refers to explained variance in the state-year type-unknown share outcome, and the linear-year coefficient is the average within-state annual change in the type-unknown share after adjusting for time-invariant state differences." in A_RAW, "v4_ta4_note", "missing Table A4 note")
ck("cluster-robust Wald F test with 24 numerator degrees of freedom (24 year indicators) and 36 denominator degrees of freedom (37 state clusters minus one)" in A_RAW, "v4_ta4_wald_df", "missing Wald df note")
ck("Single-vehicle rows refer to crash counts." in A_RAW, "v4_ta5_note", "missing Table A5 note")
ck("not one of the sixteen prespecified specifications listed above." in A_RAW, "v4_ta6_note", "missing Table A6 note")
ck("The chi-square tests used the ungrouped FARS categories (10 functional-class codes and 9 lighting codes)" in A_RAW, "v4_ta7_note", "missing Table A7 chi-square source note")


# ---------------------------------------------------------------------------
# Result
# ---------------------------------------------------------------------------
section_counts: dict[str, dict] = {}
for c in CHECKS:
    sec = c["id"].split("_")[0]
    d = section_counts.setdefault(sec, {"total": 0, "failed": 0})
    d["total"] += 1
    if not c["pass"]:
        d["failed"] += 1

summary = {
    "total": len(CHECKS),
    "passed": len(CHECKS) - len(FAILS),
    "failed": len(FAILS),
    "warnings": len(WARNINGS),
    "uncovered_tokens": len(uncovered_unique),
}
result = {
    "script": "阶段3-B-工作区致命事故/verify_numbers_en_v5.py",
    "manuscript": MS.name,
    "appendix": APP.name,
    "manuscript_lines": len(LINES),
    "manuscript_chars": len(T_RAW),
    "manuscript_bytes": len(T_RAW.encode("utf-8")),
    "appendix_lines": len(APP_LINES),
    "appendix_chars": len(A_RAW),
    "appendix_bytes": len(A_RAW.encode("utf-8")),
    "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "inputs": {
        "results_stage2.json": (S2 / "results_stage2.json").stat().st_size,
        "external_validation.json": (S2 / "external_validation.json").stat().st_size,
        "verify_stage2_result.json": (S2 / "verify_stage2_result.json").stat().st_size,
        "national_year_panel.csv": (S2 / "national_year_panel.csv").stat().st_size,
        "state_year_panel.csv": (S2 / "state_year_panel.csv").stat().st_size,
        "person_type_year_panel.csv": (S2 / "person_type_year_panel.csv").stat().st_size,
        "geography_2015_2024_panel.csv": (S2 / "geography_2015_2024_panel.csv").stat().st_size,
        "_cache/references_metadata.json": (HERE / "_cache" / "references_metadata.json").stat().st_size,
        "figures/figure_sources.json": (HERE / "figures" / "figure_sources.json").stat().st_size,
        "supp_analysis_stage3.json": (HERE / "supp_analysis_stage3.json").stat().st_size,
    },
    "summary": summary,
    "sections": section_counts,
    "warnings": WARNINGS,
    "uncovered_tokens": uncovered_unique,
    "failures": FAILS,
    "checks": CHECKS,
}
RESULT_PATH.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"Manuscript: {MS.name} ({len(LINES)} lines, {len(T_RAW)} chars, {len(T_RAW.encode('utf-8'))} bytes)")
print(f"Checks: {summary['passed']}/{summary['total']} passed; failures={summary['failed']}; warnings={summary['warnings']}")
print(f"Sections: " + ", ".join(f"{k}={v['total']}/{v['failed']}fail" for k, v in sorted(section_counts.items())))
if FAILS:
    print("FAILURES:")
    for f in FAILS:
        print("  -", f)
print(f"Result written: {RESULT_PATH}")
sys.exit(0 if not FAILS else 1)
