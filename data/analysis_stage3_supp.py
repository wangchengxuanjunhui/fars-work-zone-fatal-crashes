# -*- coding: utf-8 -*-
"""Stage-3 supplementary analyses for the v2 revision (round-017 work-zone manuscript).

Supplements stage-2 results without altering stage-2 files:
  S1  low-unknown vs remaining states, 2010-2024 trend (P1-1)
  S2  sensitivity excluding 2010-2011 (code 8 years) (P1-8)
  S3  fixed-effects re-verification: state FE + linear year (m2) and
      two-way FE year dummies (m) with joint year test (P0-1)
  S4  formal slope-difference test: work-zone vs all fatal crashes 2010-2024 (P1-3)

Reads only stage-2 panel CSVs and results_stage2.json.
"""
import json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
S2 = ROOT / "阶段2-B-工作区致命事故"
out = {}

nat = pd.read_csv(S2 / "national_year_panel.csv")
st = pd.read_csv(S2 / "state_year_panel.csv")
res2 = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
nat["year"] = nat["year"].astype(int)
st["year"] = st["year"].astype(int)
st["state_fips"] = st["state_fips"].astype(str)

ASSERTS = []
def check(name, expected, actual, tol=1e-6):
    ok = (abs(expected - actual) <= tol) if isinstance(expected, (int, float)) and isinstance(actual, (int, float)) else (expected == actual)
    ASSERTS.append({"name": name, "expected": expected, "actual": actual, "pass": bool(ok)})
    if not ok:
        print("ASSERT FAIL", name, expected, actual)
    return ok

def loglin(d, col, y0, y1):
    s = d[(d.year >= y0) & (d.year <= y1)].copy()
    x = s["year"].values.astype(float); y = s[col].values.astype(float)
    m = sm.OLS(np.log(y), sm.add_constant(x)).fit()
    b, se = float(m.params[1]), float(m.bse[1])
    tcrit = stats.t.ppf(0.975, len(x) - 2)
    return {"window": [int(y0), int(y1)], "n": int(len(x)),
            "annual_pct": round((math.exp(b) - 1) * 100, 3),
            "ci_low": round((math.exp(b - tcrit * se) - 1) * 100, 3),
            "ci_high": round((math.exp(b + tcrit * se) - 1) * 100, 3),
            "r2": round(float(m.rsquared), 4), "p": float(m.pvalues[1])}

# ---------- S1 low-unknown states 2010-2024 ----------
low = res2["state_coding"]["low_states_2020_2024"]
# The "rest" comparator is the 25 states with >=20 work-zone crashes in
# 2020-2024 that are not in the 13 low-unknown states (same definition as
# stage2 state_coding.low_vs_rest), not all remaining jurisdictions.
ge20 = st[(st.year >= 2020) & (st.year <= 2024)].groupby("state_abbr")["wz_crashes"].sum()
rest_states = sorted(ge20[ge20 >= 20].index.difference(low).tolist())
st["is_low"] = st["state_abbr"].isin(low)
st["is_rest"] = st["state_abbr"].isin(rest_states)
grp = st.groupby("year")[["wz_crashes"]].sum()
grp["low"] = st[st.is_low].groupby("year")["wz_crashes"].sum()
grp["rest"] = st[st.is_rest].groupby("year")["wz_crashes"].sum()
grp = grp.reset_index()
s1 = {"low_states": low, "rest_states": rest_states, "n_low": int(len(low)), "n_rest": int(len(rest_states)),
      "trend_2010_2024_low": loglin(grp, "low", 2010, 2024),
      "trend_2010_2024_rest": loglin(grp, "rest", 2010, 2024),
      "low_2010": int(grp.loc[grp.year == 2010, "low"].iloc[0]),
      "low_2024": int(grp.loc[grp.year == 2024, "low"].iloc[0]),
      "rest_2010": int(grp.loc[grp.year == 2010, "rest"].iloc[0]),
      "rest_2024": int(grp.loc[grp.year == 2024, "rest"].iloc[0])}
out["low_unknown_states_2010_2024"] = s1
check("low_n_13", 13, s1["n_low"])
check("low_2010_123", 123, s1["low_2010"])
check("low_2024_172", 172, s1["low_2024"])
check("low_trend_3.661", 3.661, s1["trend_2010_2024_low"]["annual_pct"], 0.002)
check("low_ci_low_2.360", 2.360, s1["trend_2010_2024_low"]["ci_low"], 0.002)
check("low_ci_high_4.977", 4.977, s1["trend_2010_2024_low"]["ci_high"], 0.002)
check("low_r2_0.7445", 0.7445, s1["trend_2010_2024_low"]["r2"], 0.001)
check("rest_n_25", 25, s1["n_rest"])
# Definition-consistent comparator: the 25 states with >=20 work-zone crashes in
# 2020-2024 that are not low-unknown. A quick check over all 38 non-low
# jurisdictions gave +3.765% (R2 0.8354); the 25-state comparator is +3.869%.
check("rest_trend_3.869", 3.869, s1["trend_2010_2024_rest"]["annual_pct"], 0.002)
check("rest_ci_low_2.864", 2.864, s1["trend_2010_2024_rest"]["ci_low"], 0.002)
check("rest_ci_high_4.883", 4.883, s1["trend_2010_2024_rest"]["ci_high"], 0.002)
check("rest_r2_0.8455", 0.8455, s1["trend_2010_2024_rest"]["r2"], 0.001)

# ---------- S2 exclude 2010-2011 ----------
n2 = nat[~nat.year.isin([2010, 2011])].copy()
s2 = {"note": "national series with 2010 and 2011 (53 code-8 records) removed",
      "exclude_years": [2010, 2011],
      "wz_crashes_2000_2024": loglin(n2, "wz_crashes", 2000, 2024),
      "wz_crashes_2010_2024": loglin(n2, "wz_crashes", 2010, 2024),
      "wz_fatalities_2000_2024": loglin(n2, "wz_fatalities", 2000, 2024),
      "wz_fatalities_2010_2024": loglin(n2, "wz_fatalities", 2010, 2024),
      "type4_share_2000_2024": loglin(n2, "type4_share_crashes_pct", 2000, 2024)}
out["exclude_2010_2011"] = s2
check("excl1011_n_23", 23, s2["wz_crashes_2000_2024"]["n"])
check("excl1011_2010_n_13", 13, s2["wz_crashes_2010_2024"]["n"])

# ---------- S3 fixed-effects re-verification ----------
fe = st[st.wz_crashes >= 10].copy()
fe["year_f"] = fe["year"].astype(str)
X_state = pd.get_dummies(fe["state_fips"], prefix="st", drop_first=True, dtype=float)
X_year = pd.get_dummies(fe["year_f"], prefix="yr", drop_first=True, dtype=float)
y = fe["type4_share_pct"].astype(float)

# m2: state FE + linear year, cluster-robust SE by state
X2 = pd.concat([pd.Series(1.0, index=fe.index, name="const"), fe["year"].astype(float), X_state], axis=1)
m2 = sm.OLS(y, X2).fit(cov_type="cluster", cov_kwds={"groups": fe["state_fips"]})
ci2 = m2.conf_int().loc["year"]
# m: two-way FE (year dummies + state dummies), cluster-robust SE by state
X1 = pd.concat([pd.Series(1.0, index=fe.index, name="const"), X_year, X_state], axis=1)
m1 = sm.OLS(y, X1).fit(cov_type="cluster", cov_kwds={"groups": fe["state_fips"]})
year_terms = [c for c in X1.columns if c.startswith("yr_")]
ft = m1.f_test(" = 0, ".join(year_terms) + " = 0")
s3 = {"n_cells": int(len(fe)), "n_states": int(fe.state_fips.nunique()),
      "n_year_dummies": int(len(year_terms)),
      "state_fe_linear_year": {"year_coef_pp": round(float(m2.params["year"]), 3),
                               "ci_low": round(float(ci2[0]), 3), "ci_high": round(float(ci2[1]), 3),
                               "r2": round(float(m2.rsquared), 4),
                               "p": float(m2.pvalues["year"])},
      "two_way_fe_year_joint": {"r2": round(float(m1.rsquared), 4),
                                "f_stat": round(float(np.squeeze(ft.fvalue)), 3),
                                "df_num": int(ft.df_num), "df_denom": int(ft.df_denom),
                                "p": float(ft.pvalue)},
      "model_aliases": {"m2": "state fixed effects + linear year trend (the model reported as +1.540 pp/yr, R2 0.6156)",
                        "m": "two-way fixed effects with year dummies (no scalar year slope; R2 0.626)"}}
out["fixed_effects_recheck"] = s3
check("m2_coef_1.540", 1.540, s3["state_fe_linear_year"]["year_coef_pp"], 0.001)
check("m2_ci_low_0.878", 0.878, s3["state_fe_linear_year"]["ci_low"], 0.001)
check("m2_ci_high_2.202", 2.202, s3["state_fe_linear_year"]["ci_high"], 0.001)
check("m2_r2_0.6156", 0.6156, s3["state_fe_linear_year"]["r2"], 0.0005)
check("m_r2_0.626", 0.626, s3["two_way_fe_year_joint"]["r2"], 0.0005)

# ---------- S4 slope-difference test 2010-2024 ----------
def slope_diff(col_wz, col_all, y0, y1):
    s = nat[(nat.year >= y0) & (nat.year <= y1)].copy()
    s["yr"] = s["year"].astype(float) - s["year"].mean()
    rows = []
    for lab, col in [("wz", col_wz), ("all", col_all)]:
        for _, r in s.iterrows():
            rows.append({"lab": lab, "yr": float(r["yr"]), "logc": math.log(float(r[col]))})
    d = pd.DataFrame(rows)
    d["wz"] = (d["lab"] == "wz").astype(float)
    d["inter"] = d["yr"] * d["wz"]
    X = pd.concat([pd.Series(1.0, index=d.index, name="const"), d[["yr", "wz", "inter"]]], axis=1)
    m = sm.OLS(d["logc"].values, X).fit()
    b1 = float(m.params["yr"]); b2 = float(m.params["yr"]) + float(m.params["inter"])
    return {"window": [int(y0), int(y1)],
            "wz_log_slope": round(b1, 5), "all_log_slope": round(b2, 5),
            "interaction_log_diff": round(float(m.params["inter"]), 5),
            "se": round(float(m.bse["inter"]), 5),
            "t": round(float(m.tvalues["inter"]), 3), "p": float(m.pvalues["inter"])}
s4 = {"crashes_2010_2024": slope_diff("wz_crashes", "all_crashes", 2010, 2024),
      "fatalities_2010_2024": slope_diff("wz_fatalities", "all_fatalities", 2010, 2024)}
out["slope_difference_tests"] = s4

# ---------- S5 2024 roadway rows (from stage-2 results, cited for Table A8 note) ----------
g = res2["geography_2015_2024"]
s5 = {"key_2024": g["key_2024"],
      "rur_urb_2024": g["rur_urb"]["y2024_wz"],
      "func_sys_2024": g["func_sys"]["y2024_wz"],
      "light_cond_2024": g["light_cond"]["y2024_wz"],
      "rur_urb_full_2015_2024": g["rur_urb"]["wz"]}
out["geography_2024"] = s5
check("rur_total_7578", 7578, sum(x["crashes"] for x in s5["rur_urb_full_2015_2024"]))

out["assertions"] = ASSERTS
out["assertion_summary"] = {"total": len(ASSERTS), "passed": sum(a["pass"] for a in ASSERTS),
                           "failed": sum(not a["pass"] for a in ASSERTS)}
(HERE / "supp_analysis_stage3.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
print("assertions:", out["assertion_summary"])
