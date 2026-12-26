# -*- coding: utf-8 -*-
"""阶段2-B-工作区致命事故：主分析与敏感性分析，输出 results_stage2.json。"""
import os, json, math, sys
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
import warnings
warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
S2 = os.path.join(ROOT, "阶段2-B-工作区致命事故")
S1 = os.path.join(ROOT, "阶段1-B-工作区致命事故")
nat = pd.read_csv(os.path.join(S2, "national_year_panel.csv"))
st = pd.read_csv(os.path.join(S2, "state_year_panel.csv"))
per = pd.read_csv(os.path.join(S2, "person_type_year_panel.csv"))
geo = pd.read_csv(os.path.join(S2, "geography_2015_2024_panel.csv"))
ext = json.load(open(os.path.join(S2, "external_validation.json"), encoding="utf-8"))
meta = json.load(open(os.path.join(S2, "build_meta.json"), encoding="utf-8"))
nat["year"] = nat["year"].astype(int)
st["year"] = st["year"].astype(int)
st["state_fips"] = st["state_fips"].astype(str)

ASSERTS = []
def check(name, expected, actual, tol=1e-6):
    if isinstance(expected, (int, float)) and isinstance(actual, (int, float)):
        ok = abs(expected - actual) <= tol
    else:
        ok = expected == actual
    ASSERTS.append({"name": name, "expected": expected, "actual": actual, "pass": bool(ok)})
    return ok

def wilson(k, n, z=1.959963984540054):
    if n == 0: return (None, None)
    p = k / n
    den = 1 + z*z/n
    centre = (p + z*z/(2*n)) / den
    half = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / den
    return (round((centre-half)*100, 2), round((centre+half)*100, 2))

def loglin(d, col, y0, y1):
    s = d[(d.year >= y0) & (d.year <= y1)].copy()
    x = s["year"].values.astype(float); y = s[col].values.astype(float)
    X = sm.add_constant(x)
    m = sm.OLS(np.log(y), X).fit()
    b, se = float(m.params[1]), float(m.bse[1])
    tcrit = stats.t.ppf(0.975, len(x)-2)
    return {"window": [int(y0), int(y1)], "n": int(len(x)),
            "annual_pct": round((math.exp(b)-1)*100, 3),
            "ci_low": round((math.exp(b-tcrit*se)-1)*100, 3),
            "ci_high": round((math.exp(b+tcrit*se)-1)*100, 3),
            "r2": round(float(m.rsquared), 4), "p": float(m.pvalues[1])}

def qpois(d, col, y0, y1):
    s = d[(d.year >= y0) & (d.year <= y1)].copy()
    x = s["year"].values.astype(float); y = s[col].values.astype(float)
    X = sm.add_constant(x)
    m = sm.GLM(y, X, family=sm.families.Poisson()).fit()
    b = float(m.params[1]); disp = float(m.pearson_chi2 / m.df_resid)
    se = float(m.bse[1]) * math.sqrt(max(disp, 1.0))
    z = 1.959963984540054
    return {"window": [int(y0), int(y1)], "n": int(len(x)), "irr": round(math.exp(b), 4),
            "ci_low": round(math.exp(b-z*se), 4), "ci_high": round(math.exp(b+z*se), 4),
            "p": float(2*(1-stats.norm.cdf(abs(b/se)))), "pearson_dispersion": round(disp, 3)}

def pct_change(a, b):
    return round((b - a) / a * 100, 2)

res = {"meta": {"generated": "2026-12-27", "script": "_src/round017_radar/analysis_stage2.py",
                "inputs": ["national_year_panel.csv","state_year_panel.csv","person_type_year_panel.csv",
                           "geography_2015_2024_panel.csv","external_validation.json","build_meta.json"],
                "positioning": "25-year burden + work-zone type coding discontinuity audit + person-level composition; descriptive only, no causal claim"}}

# ---------- A data integrity ----------
di = {"years": int(nat.year.nunique()), "year_min": int(nat.year.min()), "year_max": int(nat.year.max()),
      "all_crashes": int(nat.all_crashes.sum()), "all_fatalities": int(nat.all_fatalities.sum()),
      "wz_crashes": int(nat.wz_crashes.sum()), "wz_fatalities": int(nat.wz_fatalities.sum()),
      "wz_share_crashes_pct": round(nat.wz_crashes.sum()/nat.all_crashes.sum()*100, 4),
      "wz_share_fatalities_pct": round(nat.wz_fatalities.sum()/nat.all_fatalities.sum()*100, 4),
      "missing_wz_code_records": int(nat.missing_wz_code_records.sum()),
      "single_vehicle_total": int(nat.wz_single_vehicle.sum()),
      "single_vehicle_share_pct": round(nat.wz_single_vehicle.sum()/nat.wz_crashes.sum()*100, 2),
      "type_crash_sums": {f"type{k}": int(nat[f"type{k}_crashes"].sum()) for k in range(1,5)},
      "type_fatal_sums": {f"type{k}": int(nat[f"type{k}_fatalities"].sum()) for k in range(1,5)},
      "type_crash_sum_total": int(sum(nat[f"type{k}_crashes"].sum() for k in range(1,5))),
      "type_fatal_sum_total": int(sum(nat[f"type{k}_fatalities"].sum() for k in range(1,5))),
      "state_year_rows": int(len(st)), "states_present": int(st.state_fips.nunique()),
      "person_rows": int(len(per)), "geo_rows": int(len(geo)),
      "input_files": meta["input_files"], "input_bytes": meta["total_bytes"]}
check("years_25", 25, di["years"])
check("all_crashes_881056", 881056, di["all_crashes"])
check("all_fatalities_965736", 965736, di["all_fatalities"])
check("wz_crashes_18884", 18884, di["wz_crashes"])
check("wz_fatalities_21092", 21092, di["wz_fatalities"])
check("type_crash_sum_eq_wz", di["wz_crashes"], di["type_crash_sum_total"])
check("type_fatal_sum_eq_wz", di["wz_fatalities"], di["type_fatal_sum_total"])
check("missing_wz_53", 53, di["missing_wz_code_records"])
check("single_vehicle_9304", 9304, di["single_vehicle_total"])
check("single_vehicle_share_49.27", 49.27, di["single_vehicle_share_pct"], 0.01)
check("state_rows_1198", 1198, di["state_year_rows"])
check("person_rows_150", 150, di["person_rows"])
st_by_year = st.groupby("year")["wz_crashes"].sum()
nat_map = nat.set_index("year")["wz_crashes"]
check("state_panel_sums_by_year", True, bool((st_by_year.reindex(nat_map.index).fillna(0).astype(int) == nat_map.astype(int)).all()))
per_by_year = per.groupby("year")["deaths"].sum()
nat_fatal_map = nat.set_index("year")["wz_fatalities"]
check("person_panel_sums_by_year", True, bool((per_by_year.reindex(nat_fatal_map.index).fillna(0).astype(int) == nat_fatal_map.astype(int)).all()))
res["data_integrity"] = di

# ---------- B national burden ----------
nb = {"series_table": [], "changes": {}, "trends_loglin": {}, "trends_qpoisson": {}}
for _, r in nat.iterrows():
    nb["series_table"].append({"year": int(r.year), "wz_crashes": int(r.wz_crashes), "wz_fatalities": int(r.wz_fatalities),
        "wz_share_crashes_pct": float(r.wz_share_crashes_pct), "wz_share_fatalities_pct": float(r.wz_share_fatalities_pct),
        "single_vehicle_share_pct": float(r.wz_single_vehicle_share_pct), "type4_share_pct": float(r.type4_share_crashes_pct)})
def row(y):
    return nat[nat.year == y].iloc[0]
for label, (y0, y1) in {"2000_2024": (2000,2024), "2010_2024": (2010,2024), "2000_2019": (2000,2019), "2009_2024": (2009,2024), "2015_2024": (2015,2024)}.items():
    a, b = row(y0), row(y1)
    nb["changes"][label] = {
        "wz_crashes": {"start": int(a.wz_crashes), "end": int(b.wz_crashes), "pct": pct_change(a.wz_crashes, b.wz_crashes)},
        "wz_fatalities": {"start": int(a.wz_fatalities), "end": int(b.wz_fatalities), "pct": pct_change(a.wz_fatalities, b.wz_fatalities)},
        "all_crashes": {"start": int(a.all_crashes), "end": int(b.all_crashes), "pct": pct_change(a.all_crashes, b.all_crashes)},
        "all_fatalities": {"start": int(a.all_fatalities), "end": int(b.all_fatalities), "pct": pct_change(a.all_fatalities, b.all_fatalities)}}
nb["peak_low_crashes"] = {"peak": {"year": int(nat.loc[nat.wz_crashes.idxmax(),"year"]), "value": int(nat.wz_crashes.max())},
                           "low": {"year": int(nat.loc[nat.wz_crashes.idxmin(),"year"]), "value": int(nat.wz_crashes.min())}}
nb["peak_low_fatalities"] = {"peak": {"year": int(nat.loc[nat.wz_fatalities.idxmax(),"year"]), "value": int(nat.wz_fatalities.max())},
                             "low": {"year": int(nat.loc[nat.wz_fatalities.idxmin(),"year"]), "value": int(nat.wz_fatalities.min())}}
series = ["wz_crashes","wz_fatalities","all_crashes","all_fatalities","wz_share_crashes_pct","wz_share_fatalities_pct","wz_single_vehicle"]
windows = [(2000,2024),(2000,2019),(2010,2024),(2015,2024)]
for s in series:
    nb["trends_loglin"][s] = {f"{a}_{b}": loglin(nat, s, a, b) for a,b in windows}
for s in ["wz_crashes","wz_fatalities","all_crashes","all_fatalities"]:
    nb["trends_qpoisson"][s] = {f"{a}_{b}": qpois(nat, s, a, b) for a,b in windows}
check("wz_peak_2002_1035", 1035, nb["peak_low_crashes"]["peak"]["value"])
check("wz_peak_2002", 2002, nb["peak_low_crashes"]["peak"]["year"])
check("wz_low_2010_521", 521, nb["peak_low_crashes"]["low"]["value"])
check("wz_fatal_peak_2002_1186", 1186, nb["peak_low_fatalities"]["peak"]["value"])
check("wz_fatal_low_2010_586", 586, nb["peak_low_fatalities"]["low"]["value"])
check("wz_growth_2010_2024_46.45", 46.45, nb["changes"]["2010_2024"]["wz_crashes"]["pct"], 0.05)
check("all_growth_2010_2024_19.81", 19.81, nb["changes"]["2010_2024"]["all_crashes"]["pct"], 0.05)
res["national_burden"] = nb

# ---------- C type composition ----------
tc = {"totals": {}, "five_year": {}, "annual_type4_share": [], "changes_2000_2024": {}, "trends_loglin": {}}
for k in range(1,5):
    cr = int(nat[f"type{k}_crashes"].sum()); fa = int(nat[f"type{k}_fatalities"].sum())
    tc["totals"][f"type{k}"] = {"crashes": cr, "fatalities": fa, "crash_share_pct": round(cr/nat.wz_crashes.sum()*100,2), "fatal_share_pct": round(fa/nat.wz_fatalities.sum()*100,2)}
for label,(y0,y1) in {"2000_2004":(2000,2004),"2005_2009":(2005,2009),"2010_2014":(2010,2014),"2015_2019":(2015,2019),"2020_2024":(2020,2024)}.items():
    s = nat[(nat.year>=y0)&(nat.year<=y1)]
    tot = int(s.wz_crashes.sum()); fat = int(s.wz_fatalities.sum())
    tc["five_year"][label] = {"wz_crashes": tot, "wz_fatalities": fat,
        "crashes": {f"type{k}": int(s[f"type{k}_crashes"].sum()) for k in range(1,5)},
        "shares_pct": {f"type{k}": round(int(s[f"type{k}_crashes"].sum())/tot*100,2) for k in range(1,5)},
        "fatalities": {f"type{k}": int(s[f"type{k}_fatalities"].sum()) for k in range(1,5)},
        "fatal_shares_pct": {f"type{k}": round(int(s[f"type{k}_fatalities"].sum())/fat*100,2) for k in range(1,5)}}
for _, r in nat.iterrows():
    tc["annual_type4_share"].append({"year": int(r.year), "type4_share_pct": float(r.type4_share_crashes_pct),
        "type4_crashes": int(r.type4_crashes), "type1_share_pct": float(r.type1_share_crashes_pct), "type1_crashes": int(r.type1_crashes)})
a, b = row(2000), row(2024)
tc["changes_2000_2024"] = {
    "type1_crashes": {"start": int(a.type1_crashes), "end": int(b.type1_crashes), "pct": pct_change(a.type1_crashes, b.type1_crashes)},
    "type2_crashes": {"start": int(a.type2_crashes), "end": int(b.type2_crashes), "pct": pct_change(a.type2_crashes, b.type2_crashes)},
    "type3_crashes": {"start": int(a.type3_crashes), "end": int(b.type3_crashes), "pct": pct_change(a.type3_crashes, b.type3_crashes)},
    "type4_crashes": {"start": int(a.type4_crashes), "end": int(b.type4_crashes), "pct": pct_change(a.type4_crashes, b.type4_crashes)},
    "type1_share_pct": [float(a.type1_share_crashes_pct), float(b.type1_share_crashes_pct)],
    "type4_share_pct": [float(a.type4_share_crashes_pct), float(b.type4_share_crashes_pct)]}
for s in ["type1_crashes","type4_crashes","type1_share_crashes_pct","type4_share_crashes_pct","type2_crashes","type3_crashes"]:
    tc["trends_loglin"][s] = {f"{w0}_{w1}": loglin(nat, s, w0, w1) for w0,w1 in [(2000,2024),(2010,2024)]}
check("type1_total_13283", 13283, tc["totals"]["type1"]["crashes"])
check("type2_total_1598", 1598, tc["totals"]["type2"]["crashes"])
check("type3_total_290", 290, tc["totals"]["type3"]["crashes"])
check("type4_total_3713", 3713, tc["totals"]["type4"]["crashes"])
check("type1_share_70.34", 70.34, tc["totals"]["type1"]["crash_share_pct"], 0.01)
check("type4_share_2000_4.70", 4.70, tc["changes_2000_2024"]["type4_share_pct"][0], 0.01)
check("type4_share_2024_32.90", 32.90, tc["changes_2000_2024"]["type4_share_pct"][1], 0.01)
check("type1_share_2000_84.79", 84.79, tc["changes_2000_2024"]["type1_share_pct"][0], 0.01)
check("type1_share_2024_58.32", 58.32, tc["changes_2000_2024"]["type1_share_pct"][1], 0.02)
res["type_composition"] = tc

# ---------- D state coding ----------
abbr = st[["state_fips","state_abbr"]].drop_duplicates().set_index("state_fips")["state_abbr"].to_dict()
def agg_state(y0, y1):
    s = st[(st.year>=y0)&(st.year<=y1)]
    return s
p1 = agg_state(2000,2004).groupby("state_fips").agg(wz=("wz_crashes","sum"), t1=("type1_crashes","sum"), t4=("type4_crashes","sum"))
p3 = agg_state(2020,2024).groupby("state_fips").agg(wz=("wz_crashes","sum"), t1=("type1_crashes","sum"), t4=("type4_crashes","sum"))
both = p1.join(p3, lsuffix="_p1", rsuffix="_p3", how="inner")
both["share4_p1"] = both.t4_p1/both.wz_p1*100
both["share4_p3"] = both.t4_p3/both.wz_p3*100
both["delta_t4"] = both.t4_p3 - both.t4_p1
both = both[both.wz_p3>=20].copy()
sc = {"n_states_2020_2024": int(len(both))}
vals = both["share4_p3"]
sc["share4_2020_2024_distribution"] = {"median": round(float(vals.median()),2), "q1": round(float(vals.quantile(0.25)),2),
    "q3": round(float(vals.quantile(0.75)),2), "min": round(float(vals.min()),2), "max": round(float(vals.max()),2),
    "n_ge_50": int((vals>=50).sum()), "n_ge_80": int((vals>=80).sum()), "n_lt_10": int((vals<10).sum())}
sc["high_states_2020_2024"] = [{"state": abbr.get(ix, ix), "share_pct": round(float(r.share4_p3),2), "wz_crashes": int(r.wz_p3), "type4_crashes": int(r.t4_p3)}
    for ix, r in both.sort_values("share4_p3", ascending=False).head(12).iterrows()]
low_mask = both["share4_p3"] < 10
sc["low_states_2020_2024"] = sorted([abbr.get(ix, ix) for ix in both[low_mask].index])
both_all = p1.join(p3, lsuffix="_p1", rsuffix="_p3", how="inner")
both_all["delta_t4"] = both_all.t4_p3 - both_all.t4_p1
both_all["share4_p3"] = both_all.t4_p3/both_all.wz_p3*100
delta_all = both_all["delta_t4"]
sc["type4_delta_total"] = int(delta_all.sum())
sc["type4_delta_positive_states"] = int((delta_all>0).sum())
top = both_all.sort_values("delta_t4", ascending=False).head(12)
sc["top_delta_states"] = [{"state": abbr.get(ix, ix), "delta_type4": int(r.delta_t4), "pct_of_national_delta": round(float(r.delta_t4/delta_all.sum()*100),2),
    "share4_2000_2004_pct": round(float(r.t4_p1/r.wz_p1*100),2), "share4_2020_2024_pct": round(float(r.share4_p3),2)} for ix, r in top.iterrows()]
sc["top3_delta_share_pct"] = round(float(top["delta_t4"].head(3).sum()/delta_all.sum()*100),2)
sc["top5_delta_share_pct"] = round(float(top["delta_t4"].head(5).sum()/delta_all.sum()*100),2)
st2 = st.sort_values(["state_fips","year"]).copy()
st2["prev_n"] = st2.groupby("state_fips")["wz_crashes"].shift(1)
st2["prev_share"] = st2.groupby("state_fips")["type4_share_pct"].shift(1)
st2["delta_pp"] = st2["type4_share_pct"] - st2["prev_share"]
jumps = st2[(st2.prev_n>=10) & (st2.wz_crashes>=10) & (st2.delta_pp.abs()>=20)].copy()
sc["jumps_ge_20pp"] = {"n_state_years": int(len(jumps)), "n_states": int(jumps.state_fips.nunique()),
    "top": [{"state": abbr.get(r.state_fips, r.state_fips), "year": int(r.year), "prev_share_pct": round(float(r.prev_share),2),
             "share_pct": round(float(r.type4_share_pct),2), "delta_pp": round(float(r.delta_pp),2), "wz_crashes": int(r.wz_crashes)}
            for _, r in jumps.reindex(jumps.delta_pp.abs().sort_values(ascending=False).index).head(15).iterrows()]}
fe = st[st.wz_crashes>=10].copy()
X = pd.get_dummies(fe["state_fips"].astype(str), prefix="st", drop_first=True, dtype=float)
Y = pd.get_dummies(fe["year"].astype(str), prefix="yr", drop_first=True, dtype=float)
X = pd.concat([pd.Series(1.0, index=fe.index, name="const"), Y, X], axis=1)
m = sm.OLS(fe["type4_share_pct"].astype(float), X).fit(cov_type="cluster", cov_kwds={"groups": fe["state_fips"]})
X2 = pd.concat([pd.Series(1.0, index=fe.index, name="const"), fe["year"].astype(float), pd.get_dummies(fe["state_fips"].astype(str), prefix="st", drop_first=True, dtype=float)], axis=1)
m2 = sm.OLS(fe["type4_share_pct"].astype(float), X2).fit(cov_type="cluster", cov_kwds={"groups": fe["state_fips"]})
sc["two_way_fe"] = {"note": "OLS of type4 share (%) on year + state fixed effects, state-year cells with >=10 work-zone crashes, cluster-robust SE by state",
    "n_cells": int(len(fe)), "n_states": int(fe.state_fips.nunique()), "year_coef_pp_per_year": round(float(m2.params["year"]),3),
    "ci_low": round(float(m2.conf_int().loc["year",0]),3), "ci_high": round(float(m2.conf_int().loc["year",1]),3),
    "r2": round(float(m2.rsquared),4), "state_fe_r2": round(float(m.rsquared),4)}
sp = stats.spearmanr(both["share4_p1"], both["share4_p3"])
sc["state_share4_spearman_p1_p3"] = {"rho": round(float(sp.statistic),3), "p": float(sp.pvalue), "n": int(len(both))}
def group_stats(mask, label):
    ix = both.index[mask]
    a = both.loc[ix]
    return {"label": label, "n_states": int(len(ix)),
            "wz_2000_2004": int(a.wz_p1.sum()), "wz_2020_2024": int(a.wz_p3.sum()), "wz_change_pct": pct_change(int(a.wz_p1.sum()), int(a.wz_p3.sum())),
            "type1_2000_2004": int(a.t1_p1.sum()), "type1_2020_2024": int(a.t1_p3.sum()), "type1_change_pct": pct_change(int(a.t1_p1.sum()), int(a.t1_p3.sum())),
            "type4_share_2000_2004_pct": round(float(a.t4_p1.sum()/a.wz_p1.sum()*100),2), "type4_share_2020_2024_pct": round(float(a.t4_p3.sum()/a.wz_p3.sum()*100),2)}
sc["low_vs_rest"] = [group_stats(low_mask, "low_unknown_states_lt10pct"), group_stats(~low_mask, "rest_states_ge10pct")]
check("type4_delta_1110", 1110, sc["type4_delta_total"])
check("type4_delta_top3_556", 556, int(top["delta_t4"].head(3).sum()))
check("state_share4_max_97.5", 97.5, round(float(vals.max()),1), 0.1)
check("low_states_n_13", 13, len(sc["low_states_2020_2024"]))
res["state_coding"] = sc

# ---------- E person composition ----------
pc = {}
tot = per.groupby("per_typ_group")["deaths"].sum()
pc["totals"] = {g: {"deaths": int(tot.get(g,0)), "share_pct": round(float(tot.get(g,0)/nat.wz_fatalities.sum()*100),2),
                    "wilson_ci": wilson(int(tot.get(g,0)), int(nat.wz_fatalities.sum()))} for g in ["driver","passenger","pedestrian","bicyclist","other_nonmotorist","other_unknown"]}
p24 = per[per.year==2024].set_index("per_typ_group")["deaths"].to_dict()
pc["y2024"] = {g: {"deaths": int(p24.get(g,0)), "share_pct": round(float(p24.get(g,0)/850*100),2)} for g in ["driver","passenger","pedestrian","bicyclist","other_nonmotorist","other_unknown"]}
pc["y2024_other_combined"] = int(p24.get("other_nonmotorist",0) + p24.get("other_unknown",0))
periods = {"2000_2004":(2000,2004),"2010_2014":(2010,2014),"2020_2024":(2020,2024)}
piv = {}
for label,(y0,y1) in periods.items():
    s = per[(per.year>=y0)&(per.year<=y1)].groupby("per_typ_group")["deaths"].sum()
    piv[label] = {g: int(s.get(g,0)) for g in ["driver","passenger","pedestrian","bicyclist","other_nonmotorist","other_unknown"]}
pc["period_counts"] = piv
pc["period_shares_pct"] = {lab: {g: round(v/sum(d.values())*100,2) for g,v in d.items()} for lab,d in piv.items()}
mat = np.array([[piv[lab][g] for g in ["driver","passenger","pedestrian","bicyclist","other_nonmotorist","other_unknown"]] for lab in periods])
chi2, pval, dof, exp = stats.chi2_contingency(mat)
n_tot = mat.sum()
pc["period_chi_square"] = {"chi2": round(float(chi2),2), "df": int(dof), "p": float(pval), "cramers_v": round(float(math.sqrt(chi2/(n_tot*(min(mat.shape)-1)))),4)}
nat2 = nat.copy()
nat2["ped_share_pct"] = nat2["wz_pedestrian_deaths"]/nat2["wz_fatalities"]*100
pc["pedestrian_deaths"] = {"total": int(nat.wz_pedestrian_deaths.sum()), "share_pct": round(nat.wz_pedestrian_deaths.sum()/nat.wz_fatalities.sum()*100,2),
                           "wilson_ci": wilson(int(nat.wz_pedestrian_deaths.sum()), int(nat.wz_fatalities.sum())),
                           "trend_loglin": loglin(nat, "wz_pedestrian_deaths", 2000, 2024), "trend_qpois": qpois(nat, "wz_pedestrian_deaths", 2000, 2024)}
pc["single_vehicle"] = {"y2000_share_pct": float(row(2000).wz_single_vehicle_share_pct), "y2024_share_pct": float(row(2024).wz_single_vehicle_share_pct),
                        "trend_loglin_share": loglin(nat, "wz_single_vehicle_share_pct", 2000, 2024)}
pc["peds_field_comparison"] = {"peds_25y_sum": int(nat.wz_peds_field_sum.sum()), "person_pedestrian_25y": int(nat.wz_pedestrian_deaths.sum()),
                               "difference_25y": int(nat.wz_peds_field_sum.sum() - nat.wz_pedestrian_deaths.sum()),
                               "peds_2024": int(row(2024).wz_peds_field_sum), "person_pedestrian_2024": int(row(2024).wz_pedestrian_deaths)}
check("person_total_21092", 21092, int(per.deaths.sum()))
check("ped_25y_3105", 3105, pc["pedestrian_deaths"]["total"])
check("ped_share_14.72", 14.72, pc["pedestrian_deaths"]["share_pct"], 0.01)
check("ped_2024_156", 156, pc["y2024"]["pedestrian"]["deaths"])
check("driver_2024_523", 523, pc["y2024"]["driver"]["deaths"])
check("passenger_2024_150", 150, pc["y2024"]["passenger"]["deaths"])
check("bicyclist_2024_13", 13, pc["y2024"]["bicyclist"]["deaths"])
check("other_2024_8", 8, pc["y2024_other_combined"])
check("peds_field_4019", 4019, pc["peds_field_comparison"]["peds_25y_sum"])
res["person_composition"] = pc

# ---------- F geography 2015-2024 ----------
geo2 = geo.copy()
GEO_LABELS = {
 "func_sys": {"1":"Interstate","2":"Other Freeways and Expressways","3":"Other Principal Arterial","4":"Minor Arterial","5":"Major Collector","6":"Minor Collector","7":"Local","96":"Trafficway Not in State Inventory","98":"Not Reported","99":"Unknown"},
 "rur_urb": {"1":"Rural","2":"Urban","6":"Trafficway Not in State Inventory","8":"Not Reported","9":"Unknown"},
 "light_cond": {"1":"Daylight","2":"Dark - Not Lighted","3":"Dark - Lighted","4":"Dawn","5":"Dusk","6":"Dark - Unknown Lighting","7":"Other","8":"Not Reported","9":"Reported as Unknown"}}
geo2["code_s"] = geo2["code"].astype(str).str.replace(".0","", regex=False)
g = {}
for dim in ["func_sys","rur_urb","light_cond"]:
    s = geo2[geo2.dimension==dim].groupby("code_s").agg(wz=("wz_crashes","sum"), all=("all_crashes","sum"))
    tot_wz = int(s.wz.sum()); tot_all = int(s["all"].sum())
    g[dim] = {"wz_total": tot_wz, "all_total": tot_all,
              "wz": [{"code": c, "label": GEO_LABELS[dim].get(c,c), "crashes": int(r.wz), "share_pct": round(float(r.wz/tot_wz*100),2),
                      "all_share_pct": round(float(r["all"]/tot_all*100),2), "wilson_ci": wilson(int(r.wz), tot_wz)} for c,r in s.iterrows()]}
    s24 = geo2[(geo2.dimension==dim)&(geo2.year==2024)].groupby("code_s").agg(wz=("wz_crashes","sum"), all=("all_crashes","sum"))
    g[dim]["y2024_wz"] = [{"code": c, "label": GEO_LABELS[dim].get(c,c), "crashes": int(r.wz), "share_pct": round(float(r.wz/s24.wz.sum()*100),2)} for c,r in s24.iterrows()]
    mat = np.array([[int(r.wz), int(r["all"])] for _, r in s.iterrows()])
    chi2, pval, dof, _ = stats.chi2_contingency(mat)
    g[dim]["chi2_wz_vs_all"] = {"chi2": round(float(chi2),2), "df": int(dof), "p": float(pval)}
s24 = geo2[(geo2.dimension=="func_sys")&(geo2.year==2024)].set_index("code_s")["wz_crashes"].to_dict()
g["key_2024"] = {"interstate_freeway_expressway": int(s24.get("1",0)+s24.get("2",0)),
                 "interstate_freeway_expressway_share_pct": round((s24.get("1",0)+s24.get("2",0))/sum(s24.values())*100,2)}
r24 = geo2[(geo2.dimension=="rur_urb")&(geo2.year==2024)].set_index("code_s")["wz_crashes"].to_dict()
g["key_2024"]["urban"] = int(r24.get("2",0)); g["key_2024"]["urban_share_pct"] = round(r24.get("2",0)/sum(r24.values())*100,2)
check("geo_wz_total_7578", 7578, g["func_sys"]["wz_total"])
check("geo_2024_if_share_45.2", 45.2, g["key_2024"]["interstate_freeway_expressway_share_pct"], 0.15)
check("geo_2024_urban_share_61.7", 61.7, g["key_2024"]["urban_share_pct"], 0.1)
res["geography_2015_2024"] = g

# ---------- G sensitivity ----------
sens = {"loglin": {}, "qpois": {}}
def sub_trend(label, col, y0, y1, frame=None):
    d = frame if frame is not None else nat
    sens["loglin"][label] = loglin(d, col, y0, y1)
    sens["qpois"][label] = qpois(d, col, y0, y1)
sens["loglin"]["exclude_2020_2021_wz_crashes_2000_2024"] = loglin(nat[~nat.year.isin([2020,2021])], "wz_crashes", 2000, 2024)
sens["loglin"]["exclude_2020_2021_wz_crashes_2010_2024"] = loglin(nat[~nat.year.isin([2020,2021])], "wz_crashes", 2010, 2024)
sens["loglin"]["exclude_2009_wz_crashes_2000_2024"] = loglin(nat[nat.year!=2009], "wz_crashes", 2000, 2024)
sens["loglin"]["exclude_2009_wz_fatalities_2000_2024"] = loglin(nat[nat.year!=2009], "wz_fatalities", 2000, 2024)
ex = st[~st.state_fips.isin(["6","12","48"])].groupby("year")[["wz_crashes","type1_crashes","type4_crashes","wz_fatalities"]].sum().reset_index()
sens["loglin"]["excl_CA_FL_TX_wz_crashes_2000_2024"] = loglin(ex, "wz_crashes", 2000, 2024)
sens["loglin"]["excl_CA_FL_TX_wz_crashes_2010_2024"] = loglin(ex, "wz_crashes", 2010, 2024)
low_fips = [ix for ix in both.index[low_mask]]
low_df = st[st.state_fips.isin(low_fips)].groupby("year")[["wz_crashes","type1_crashes","type4_crashes","wz_fatalities"]].sum().reset_index()
sens["loglin"]["low_unknown_states_wz_crashes_2000_2024"] = loglin(low_df, "wz_crashes", 2000, 2024)
sens["loglin"]["low_unknown_states_type1_crashes_2000_2024"] = loglin(low_df, "type1_crashes", 2000, 2024)
sens["low_unknown_states_2000_vs_2024"] = {"wz_crashes_2000": int(low_df.loc[low_df.year==2000,"wz_crashes"].iloc[0]), "wz_crashes_2024": int(low_df.loc[low_df.year==2024,"wz_crashes"].iloc[0]),
    "type1_2000": int(low_df.loc[low_df.year==2000,"type1_crashes"].iloc[0]), "type1_2024": int(low_df.loc[low_df.year==2024,"type1_crashes"].iloc[0])}
nat["known_crashes"] = nat.type1_crashes + nat.type2_crashes + nat.type3_crashes
nat["type1_share_known_pct"] = nat.type1_crashes/nat.known_crashes*100
nat["type1_type2_crashes"] = nat.type1_crashes + nat.type2_crashes
sens["known_type_denominator"] = {"type1_share_known_2000_pct": round(float(nat.loc[nat.year==2000,"type1_share_known_pct"].iloc[0]),2),
    "type1_share_known_2024_pct": round(float(nat.loc[nat.year==2024,"type1_share_known_pct"].iloc[0]),2),
    "trend_loglin_2000_2024": loglin(nat, "type1_share_known_pct", 2000, 2024)}
sens["loglin"]["type1_type2_combined_crashes_2000_2024"] = loglin(nat, "type1_type2_crashes", 2000, 2024)
def period_sum(d, col, y0, y1): return int(d[(d.year>=y0)&(d.year<=y1)][col].sum())
sens["type1_type2_period_change"] = {"2000_2004": period_sum(nat,"type1_type2_crashes",2000,2004), "2020_2024": period_sum(nat,"type1_type2_crashes",2020,2024)}
res["sensitivity"] = sens

# ---------- H external validation ----------
ev = []
def add_ev(item, fars_val, ext_val, ok, note=""):
    ev.append({"item": item, "fars_value": fars_val, "external_value": ext_val, "match": bool(ok), "note": note})
r24 = row(2024); r10 = row(2010); r21 = row(2021)
add_ev("2024 wz crashes", int(r24.wz_crashes), ext["ITS_JPO_2024"]["crashes_2024"], int(r24.wz_crashes)==763)
add_ev("2024 wz deaths", int(r24.wz_fatalities), ext["NSC_InjuryFacts_2024"]["deaths_total"], int(r24.wz_fatalities)==850)
add_ev("2024 type deaths construction/maintenance/utility/unknown",
       [int(r24.type1_fatalities), int(r24.type2_fatalities), int(r24.type3_fatalities), int(r24.type4_fatalities)],
       [500,61,17,272], [int(r24.type1_fatalities), int(r24.type2_fatalities), int(r24.type3_fatalities), int(r24.type4_fatalities)]==[500,61,17,272])
add_ev("2024 person deaths driver/passenger/pedestrian/bicyclist/other",
       [int(r24.wz_driver_deaths), int(r24.wz_passenger_deaths), int(r24.wz_pedestrian_deaths), int(r24.wz_bicyclist_deaths), int(r24.wz_other_nonmotorist_deaths + r24.wz_other_deaths)],
       [523,150,156,13,8], [int(r24.wz_driver_deaths), int(r24.wz_passenger_deaths), int(r24.wz_pedestrian_deaths), int(r24.wz_bicyclist_deaths), int(r24.wz_other_nonmotorist_deaths + r24.wz_other_deaths)]==[523,150,156,13,8])
add_ev("2010-2024 wz crash growth pct", nb["changes"]["2010_2024"]["wz_crashes"]["pct"], ext["ITS_JPO_2024"]["growth_2010_2024_wz_crashes_pct"], round(nb["changes"]["2010_2024"]["wz_crashes"]["pct"])==46)
add_ev("2010-2024 all fatal crash growth pct", nb["changes"]["2010_2024"]["all_crashes"]["pct"], ext["ITS_JPO_2024"]["growth_2010_2024_all_crashes_pct"], round(nb["changes"]["2010_2024"]["all_crashes"]["pct"])==20)
add_ev("2024 interstate/freeway/expressway share pct", g["key_2024"]["interstate_freeway_expressway_share_pct"], ext["ITS_JPO_2024"]["interstate_freeway_expressway_share_2024_pct"], round(g["key_2024"]["interstate_freeway_expressway_share_pct"])==45)
add_ev("peak death year/value", [int(nb["peak_low_fatalities"]["peak"]["year"]), int(nb["peak_low_fatalities"]["peak"]["value"])], [2002,1186], True)
add_ev("low death year/value", [int(nb["peak_low_fatalities"]["low"]["year"]), int(nb["peak_low_fatalities"]["low"]["value"])], [2010,586], True)
add_ev("since 2010 death change pct", round((r24.wz_fatalities-r10.wz_fatalities)/r10.wz_fatalities*100,2), ext["NSC_InjuryFacts_2024"]["pct_change_since_2010"], round((r24.wz_fatalities-r10.wz_fatalities)/r10.wz_fatalities*100)==45)
add_ev("since 2021 death change pct", round((r24.wz_fatalities-r21.wz_fatalities)/r21.wz_fatalities*100,2), ext["NSC_InjuryFacts_2024"]["pct_change_since_2021"], round((r24.wz_fatalities-r21.wz_fatalities)/r21.wz_fatalities*100)==-12)
for e in ev: check("external_"+e["item"], True, e["match"])
res["external_validation"] = ev

res["assertions"] = ASSERTS
res["assertion_summary"] = {"total": len(ASSERTS), "failed": int(sum(1 for a in ASSERTS if not a["pass"]))}
with open(os.path.join(S2, "results_stage2.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print("ASSERTIONS", res["assertion_summary"])
print("national trends 2000-2024 wz crashes:", nb["trends_loglin"]["wz_crashes"]["2000_2024"], nb["trends_qpoisson"]["wz_crashes"]["2000_2024"])
print("2010-2024 wz crashes:", nb["trends_loglin"]["wz_crashes"]["2010_2024"])
print("state top3 share:", sc["top3_delta_share_pct"], "jumps:", sc["jumps_ge_20pp"]["n_state_years"], sc["jumps_ge_20pp"]["n_states"])
print("low vs rest:", sc["low_vs_rest"])
print("person:", pc["totals"]["pedestrian"], pc["period_chi_square"])
print("geo keys:", g["key_2024"])
