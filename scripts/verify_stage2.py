# -*- coding: utf-8 -*-
"""阶段2-B-工作区致命事故：独立复核。直接从原始 FARS zip 重算并断言，输出 verify_stage2_result.json。"""
import zipfile, csv, io, os, json, sys, collections, math
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CACHE = os.path.join(HERE, "_cache_round017")
S2 = os.path.join(ROOT, "阶段2-B-工作区致命事故")
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
nat = {int(r["year"]): r for r in res["national_burden"]["series_table"]}
ASSERTS = []
def check(name, expected, actual, tol=1e-6):
    if isinstance(expected, (int, float)) and isinstance(actual, (int, float)):
        ok = abs(expected - actual) <= tol
    else:
        ok = expected == actual
    ASSERTS.append({"name": name, "expected": expected, "actual": actual, "pass": bool(ok)})
    return ok

def open_csv(z, suffix):
    names = [n for n in z.namelist() if n.lower().endswith(suffix)]
    return io.TextIOWrapper(z.open(names[0]), encoding="latin-1", newline="")

def header(rd):
    h = [c.strip().lstrip("\ufeff").replace("ï»¿", "") for c in next(rd)]
    return h, {c: i for i, c in enumerate(h)}

raw_year = {}
tot = collections.Counter(); type_crash = collections.Counter(); type_fatal = collections.Counter()
pertyp = collections.Counter(); state_year = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
missing_code = 0
for year in range(2000, 2025):
    z = zipfile.ZipFile(os.path.join(CACHE, f"FARS{year}NationalCSV.zip"))
    rd = csv.reader(open_csv(z, "accident.csv")); h, idx = header(rd)
    wzcol = "WRK_ZONE" if "WRK_ZONE" in idx else "C_M_ZONE"
    iwz = idx[wzcol]; ist = idx["STATE"]
    y = collections.Counter(); tc = collections.Counter(); tf = collections.Counter()
    wz_cases = set(); stc = collections.Counter()
    for row in rd:
        if len(row) <= iwz: continue
        fat = int(row[idx["FATALS"]]) if row[idx["FATALS"]].strip().isdigit() else 0
        y["all_crashes"] += 1; y["all_fatalities"] += fat
        v = row[iwz].strip()
        if v in {"1","2","3","4"}:
            y["wz_crashes"] += 1; y["wz_fatalities"] += fat
            tc[v] += 1; tf[v] += fat
            if row[idx["PEDS"]].strip().isdigit(): y["peds_field"] += int(row[idx["PEDS"]])
            if row[idx["VE_FORMS"]].strip() == "1": y["single"] += 1
            wz_cases.add(row[idx["ST_CASE"]].strip())
            state_year[row[ist].strip()][year][v] += 1
        elif v not in {"0"}:
            missing_code += 1
    rd2 = csv.reader(open_csv(z, "person.csv")); h2, idx2 = header(rd2)
    pf = collections.Counter()
    for row in rd2:
        if row[idx2["ST_CASE"]].strip() in wz_cases:
            inj = row[idx2["INJ_SEV"]].strip() if idx2["INJ_SEV"] < len(row) else ""
            pt = row[idx2["PER_TYP"]].strip() if idx2["PER_TYP"] < len(row) else ""
            if inj == "4":
                pf[pt] += 1
    raw_year[year] = {"all_crashes": y["all_crashes"], "all_fatalities": y["all_fatalities"], "wz_crashes": y["wz_crashes"],
                      "wz_fatalities": y["wz_fatalities"], "type_crashes": dict(tc), "type_fatalities": dict(tf),
                      "single": y["single"], "peds_field": y["peds_field"], "person_total": sum(pf.values()),
                      "pertyp": dict(pf)}
    for k in ["all_crashes","all_fatalities","wz_crashes","wz_fatalities","single","peds_field","person_total"]:
        tot[k] += y[k]
    for k, n in tc.items(): type_crash[k] += n
    for k, n in tf.items(): type_fatal[k] += n
    for k, n in pf.items(): pertyp[k] += n
    check(f"year_{year}_wz_crashes", nat[year]["wz_crashes"], y["wz_crashes"])
    check(f"year_{year}_wz_fatalities", nat[year]["wz_fatalities"], y["wz_fatalities"])
    check(f"year_{year}_type4_share", nat[year]["type4_share_pct"], round(tc.get("4",0)/y["wz_crashes"]*100, 2), 0.01)
    check(f"year_{year}_single_share", nat[year]["single_vehicle_share_pct"], round(y["single"]/y["wz_crashes"]*100, 2), 0.01)
    check(f"year_{year}_type_sum", y["wz_crashes"], sum(tc.values()))
    check(f"year_{year}_fatal_sum", y["wz_fatalities"], sum(tf.values()))
    check(f"year_{year}_person_sum", y["wz_fatalities"], sum(pf.values()))

# aggregate checks
check("total_all_crashes_881056", 881056, tot["all_crashes"])
check("total_all_fatalities_965736", 965736, tot["all_fatalities"])
check("total_wz_crashes_18884", 18884, tot["wz_crashes"])
check("total_wz_fatalities_21092", 21092, tot["wz_fatalities"])
check("type1_13283", 13283, type_crash["1"])
check("type2_1598", 1598, type_crash["2"])
check("type3_290", 290, type_crash["3"])
check("type4_3713", 3713, type_crash["4"])
check("type1_fatal_14932", 14932, type_fatal["1"])
check("type2_fatal_1775", 1775, type_fatal["2"])
check("type3_fatal_317", 317, type_fatal["3"])
check("type4_fatal_4068", 4068, type_fatal["4"])
check("single_25y_9304", 9304, tot["single"])
check("single_25y_share_49.27", 49.27, round(tot["single"]/tot["wz_crashes"]*100, 2), 0.01)
check("pedestrian_25y_3105", 3105, pertyp.get("5",0))
check("driver_25y_13116", 13116, pertyp.get("1",0))
check("passenger_25y_4467", 4467, pertyp.get("2",0))
check("bicyclist_25y_227", 227, pertyp.get("6",0))
check("peds_field_25y_4019", 4019, tot["peds_field"])
check("missing_wz_code_53", 53, missing_code)
check("peds_2024_192", 192, raw_year[2024]["peds_field"])
check("person_2024_total_850", 850, raw_year[2024]["person_total"])
check("person_2024_ped_156", 156, raw_year[2024]["pertyp"].get("5",0))
check("person_2024_driver_523", 523, raw_year[2024]["pertyp"].get("1",0))
check("person_2024_passenger_150", 150, raw_year[2024]["pertyp"].get("2",0))
check("person_2024_bicyclist_13", 13, raw_year[2024]["pertyp"].get("6",0))
check("type_fatal_2024_c1_500", 500, raw_year[2024]["type_fatalities"].get("1",0))
check("type_fatal_2024_c2_61", 61, raw_year[2024]["type_fatalities"].get("2",0))
check("type_fatal_2024_c3_17", 17, raw_year[2024]["type_fatalities"].get("3",0))
check("type_fatal_2024_c4_272", 272, raw_year[2024]["type_fatalities"].get("4",0))
check("type1_change_2000_2024_-42.58", -42.58, round((raw_year[2024]["type_crashes"].get("1",0)-raw_year[2000]["type_crashes"].get("1",0))/raw_year[2000]["type_crashes"]["1"]*100, 2), 0.02)
check("type4_change_2000_2024_483.72", 483.72, round((raw_year[2024]["type_crashes"].get("4",0)-raw_year[2000]["type_crashes"].get("4",0))/raw_year[2000]["type_crashes"]["4"]*100, 2), 0.05)
check("growth_2010_2024_wz_46.45", 46.45, round((raw_year[2024]["wz_crashes"]-raw_year[2010]["wz_crashes"])/raw_year[2010]["wz_crashes"]*100, 2), 0.02)
check("growth_2010_2024_all_19.81", 19.81, round((raw_year[2024]["all_crashes"]-raw_year[2010]["all_crashes"])/raw_year[2010]["all_crashes"]*100, 2), 0.02)
check("growth_2010_2024_fatal_45.05", 45.05, round((raw_year[2024]["wz_fatalities"]-raw_year[2010]["wz_fatalities"])/raw_year[2010]["wz_fatalities"]*100, 2), 0.02)

# state checks (recompute from raw)
abbr = {"6":"CA","12":"FL","48":"TX","51":"VA","40":"OK","39":"OH","5":"AR"}
def state_share(stf, y0, y1):
    c = collections.Counter()
    for yr in range(y0, y1+1):
        c.update(state_year[stf].get(yr, {}))
    n = sum(c.values()); t4 = c.get("4",0)
    return n, t4, round(t4/n*100, 2) if n else 0
checks_state = [("6",2000,2004,3.33),("6",2020,2024,50.85),("12",2020,2024,90.34),("48",2020,2024,15.27),("51",2020,2024,97.5),("39",2020,2024,94.79),("5",2020,2024,89.71)]
for stf, y0, y1, exp in checks_state:
    n, t4, sh = state_share(stf, y0, y1)
    check(f"state_{abbr[stf]}_{y0}_{y1}_share4", exp, sh, 0.02)
# state delta top3 = 556
delta = {}
for stf in state_year:
    n1, t41, _ = state_share(stf, 2000, 2004); n3, t43, _ = state_share(stf, 2020, 2024)
    if n1 and n3: delta[stf] = t43 - t41
check("delta_type4_total_1110", 1110, sum(delta.values()))
check("delta_type4_top3_556", 556, sum(sorted(delta.values(), reverse=True)[:3]))
check("delta_type4_positive_states_36", 36, sum(1 for v in delta.values() if v>0))

# compare results JSON state summary
sc = res["state_coding"]
check("results_top3_share_pct_50.09", 50.09, sc["top3_delta_share_pct"], 0.02)
check("results_low_states_n_13", 13, len(sc["low_states_2020_2024"]))
check("results_jumps_48", 48, sc["jumps_ge_20pp"]["n_state_years"])
check("results_jump_states_18", 18, sc["jumps_ge_20pp"]["n_states"])
# external
for e in res["external_validation"]:
    check("ext_match_"+e["item"], True, e["match"])
check("ext_2024_wz_763", 763, raw_year[2024]["wz_crashes"])
check("ext_2024_fatal_850", 850, raw_year[2024]["wz_fatalities"])
check("ext_peak_2002_1186", 1186, raw_year[2002]["wz_fatalities"])
check("ext_low_2010_586", 586, raw_year[2010]["wz_fatalities"])

out = {"script": "_src/round017_radar/verify_stage2.py", "source": "independent recomputation from FARS 2000-2024 zip",
       "summary": {"total": len(ASSERTS), "failed": int(sum(1 for a in ASSERTS if not a["pass"]))},
       "assertions": ASSERTS}
with open(os.path.join(S2, "verify_stage2_result.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("VERIFY", out["summary"])
for a in ASSERTS:
    if not a["pass"]: print("FAIL", a)
