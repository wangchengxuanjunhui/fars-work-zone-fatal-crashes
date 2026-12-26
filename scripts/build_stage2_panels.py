# -*- coding: utf-8 -*-
"""阶段2-B-工作区致命事故：从 FARS 2000-2024 原始 zip 构建派生面板。

输入：_src/round017_radar/_cache_round017/FARS{year}NationalCSV.zip（25 个）
输出（阶段2-B-工作区致命事故/）：
  national_year_panel.csv
  state_year_panel.csv
  person_type_year_panel.csv
  geography_2015_2024_panel.csv
  external_validation.json
  build_meta.json
"""
import zipfile, csv, io, os, json, sys, hashlib, collections
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache_round017")
OUTDIR = os.path.join(os.path.dirname(os.path.dirname(HERE)), "阶段2-B-工作区致命事故")
os.makedirs(OUTDIR, exist_ok=True)

FIPS = {"1":"AL","2":"AK","4":"AZ","5":"AR","6":"CA","8":"CO","9":"CT","10":"DE","11":"DC","12":"FL","13":"GA",
        "15":"HI","16":"ID","17":"IL","18":"IN","19":"IA","20":"KS","21":"KY","22":"LA","23":"ME","24":"MD",
        "25":"MA","26":"MI","27":"MN","28":"MS","29":"MO","30":"MT","31":"NE","32":"NV","33":"NH","34":"NJ",
        "35":"NM","36":"NY","37":"NC","38":"ND","39":"OH","40":"OK","41":"OR","42":"PA","44":"RI","45":"SC",
        "46":"SD","47":"TN","48":"TX","49":"UT","50":"VT","51":"VA","53":"WA","54":"WV","55":"WI","56":"WY","72":"PR"}
PERTYP_NAME = {"1":"Driver","2":"Passenger","5":"Pedestrian","6":"Bicyclist","7":"Other cyclist","8":"Other nonmotorist",
               "3":"Unknown occupant","4":"Unknown occupant (parked)","9":"Unknown","10":"Other","11":"Other","12":"Other","19":"Other"}

def open_csv(z, suffix):
    names = [n for n in z.namelist() if n.lower().endswith(suffix)]
    return io.TextIOWrapper(z.open(names[0]), encoding="latin-1", newline="")

def header(rd):
    h = [c.strip().lstrip("\ufeff").replace("ï»¿", "") for c in next(rd)]
    return h, {c: i for i, c in enumerate(h)}

nat_rows = []
state_year = collections.defaultdict(lambda: collections.Counter())
person_year = collections.defaultdict(lambda: collections.Counter())
geo_year = collections.defaultdict(lambda: collections.Counter())
file_meta = []
name_check = {}

for year in range(2000, 2025):
    zp = os.path.join(CACHE, f"FARS{year}NationalCSV.zip")
    with open(zp, "rb") as f:
        hsh = hashlib.sha256(f.read()).hexdigest()
    file_meta.append({"file": os.path.basename(zp), "bytes": os.path.getsize(zp), "sha256": hsh})
    z = zipfile.ZipFile(zp)
    rd = csv.reader(open_csv(z, "accident.csv")); h, idx = header(rd)
    wz_col = "WRK_ZONE" if "WRK_ZONE" in idx else "C_M_ZONE"
    iwz = idx[wz_col]
    rec = collections.Counter()
    tc = collections.Counter(); tf = collections.Counter()
    wz_cases = set()
    for row in rd:
        if len(row) <= iwz:
            continue
        fat = int(row[idx["FATALS"]]) if row[idx["FATALS"]].strip().isdigit() else 0
        rec["all_crashes"] += 1; rec["all_fatalities"] += fat
        v = row[iwz].strip()
        st = row[idx["STATE"]].strip()
        if st and int(st) in [int(k) for k in FIPS] and "STATENAME" in idx and idx["STATENAME"] < len(row):
            nm = row[idx["STATENAME"]].strip()
            if nm: name_check.setdefault(st, collections.Counter())[nm] += 1
        if v in {"1","2","3","4"}:
            rec["wz_crashes"] += 1; rec["wz_fatalities"] += fat
            tc[v] += 1; tf[v] += fat
            if row[idx["PEDS"]].strip().isdigit(): rec["wz_peds_field_sum"] += int(row[idx["PEDS"]])
            if row[idx["VE_FORMS"]].strip() == "1": rec["wz_single_vehicle"] += 1
            wz_cases.add(row[idx["ST_CASE"]].strip())
            state_year[(st, year)]["wz_crashes"] += 1
            state_year[(st, year)]["wz_fatalities"] += fat
            state_year[(st, year)][f"type{v}_crashes"] += 1
            state_year[(st, year)][f"type{v}_fatalities"] += fat
        elif v not in {"0"}:
            rec["missing_wz_code_records"] += 1
        if year >= 2015 and v in {"1","2","3","4"}:
            for dim, codecol, namecol in [("func_sys","FUNC_SYS","FUNC_SYSNAME"),("rur_urb","RUR_URB","RUR_URBNAME"),("light_cond","LGT_COND","LGT_CONDNAME")]:
                code = row[idx[codecol]].strip() if codecol in idx and idx[codecol] < len(row) else ""
                label = row[idx[namecol]].strip() if namecol in idx and idx[namecol] < len(row) else ""
                geo_year[(year, dim, code, label)]["wz_crashes"] += 1
        if year >= 2015:
            for dim, codecol, namecol in [("func_sys","FUNC_SYS","FUNC_SYSNAME"),("rur_urb","RUR_URB","RUR_URBNAME"),("light_cond","LGT_COND","LGT_CONDNAME")]:
                code = row[idx[codecol]].strip() if codecol in idx and idx[codecol] < len(row) else ""
                label = row[idx[namecol]].strip() if namecol in idx and idx[namecol] < len(row) else ""
                geo_year[(year, dim, code, label)]["all_crashes"] += 1
    # person
    rd = csv.reader(open_csv(z, "person.csv")); h2, idx2 = header(rd)
    per_cat = collections.Counter()
    for row in rd:
        if row[idx2["ST_CASE"]].strip() in wz_cases:
            inj = row[idx2["INJ_SEV"]].strip() if idx2["INJ_SEV"] < len(row) else ""
            pt = row[idx2["PER_TYP"]].strip() if idx2["PER_TYP"] < len(row) else ""
            if inj == "4":
                if pt == "1": cat = "driver"
                elif pt == "2": cat = "passenger"
                elif pt == "5": cat = "pedestrian"
                elif pt == "6": cat = "bicyclist"
                elif pt in {"7","8"}: cat = "other_nonmotorist"
                else: cat = "other_unknown"
                per_cat[cat] += 1
                person_year[year][cat] += 1
                person_year[year]["total"] += 1
    # national row
    nat = {"year": year, "all_crashes": rec["all_crashes"], "all_fatalities": rec["all_fatalities"],
           "wz_crashes": rec["wz_crashes"], "wz_fatalities": rec["wz_fatalities"],
           "wz_share_crashes_pct": round(rec["wz_crashes"]/rec["all_crashes"]*100, 4),
           "wz_share_fatalities_pct": round(rec["wz_fatalities"]/rec["all_fatalities"]*100, 4),
           "wz_single_vehicle": rec["wz_single_vehicle"],
           "wz_single_vehicle_share_pct": round(rec["wz_single_vehicle"]/rec["wz_crashes"]*100, 2),
           "wz_peds_field_sum": rec["wz_peds_field_sum"],
           "wz_persons_total": 0, "wz_fatal_persons_total": sum(per_cat.values()),
           "missing_wz_code_records": rec["missing_wz_code_records"]}
    for k in range(1, 5):
        nat[f"type{k}_crashes"] = tc.get(str(k), 0)
        nat[f"type{k}_fatalities"] = tf.get(str(k), 0)
    nat["type4_share_crashes_pct"] = round(nat["type4_crashes"]/rec["wz_crashes"]*100, 2)
    nat["type4_share_fatalities_pct"] = round(nat["type4_fatalities"]/rec["wz_fatalities"]*100, 2)
    nat["type1_share_crashes_pct"] = round(nat["type1_crashes"]/rec["wz_crashes"]*100, 2)
    for cat, key in [("driver","wz_driver_deaths"),("passenger","wz_passenger_deaths"),("pedestrian","wz_pedestrian_deaths"),
                     ("bicyclist","wz_bicyclist_deaths"),("other_nonmotorist","wz_other_nonmotorist_deaths"),("other_unknown","wz_other_deaths")]:
        nat[key] = per_cat.get(cat, 0)
    nat["wz_nonmotorist_deaths"] = per_cat.get("pedestrian",0) + per_cat.get("bicyclist",0) + per_cat.get("other_nonmotorist",0)
    nat_rows.append(nat)

# write national panel
cols = list(nat_rows[0].keys())
with open(os.path.join(OUTDIR, "national_year_panel.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(nat_rows)

# state panel
syear_rows = []
for (st, y), c in sorted(state_year.items(), key=lambda kv: (int(kv[0][0]), kv[0][1])):
    n = c.get("wz_crashes", 0)
    t1 = c.get("type1_crashes", 0); t4 = c.get("type4_crashes", 0)
    syear_rows.append({"state_fips": st, "state_abbr": FIPS.get(st, "??"), "year": y, "wz_crashes": n,
                       "wz_fatalities": c.get("wz_fatalities", 0), "type1_crashes": t1, "type2_crashes": c.get("type2_crashes",0),
                       "type3_crashes": c.get("type3_crashes",0), "type4_crashes": t4,
                       "type4_share_pct": round(t4/n*100, 2) if n else 0.0,
                       "type1_share_pct": round(t1/n*100, 2) if n else 0.0,
                       "type4_fatalities": c.get("type4_fatalities",0), "type1_fatalities": c.get("type1_fatalities",0)})
with open(os.path.join(OUTDIR, "state_year_panel.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(syear_rows[0].keys())); w.writeheader(); w.writerows(syear_rows)

# person panel
prows = []
for y in range(2000, 2025):
    for cat in ["driver","passenger","pedestrian","bicyclist","other_nonmotorist","other_unknown"]:
        prows.append({"year": y, "per_typ_group": cat, "deaths": person_year[y].get(cat, 0),
                      "share_pct": round(person_year[y].get(cat,0)/person_year[y].get("total",1)*100, 4)})
with open(os.path.join(OUTDIR, "person_type_year_panel.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["year","per_typ_group","deaths","share_pct"]); w.writeheader(); w.writerows(prows)

# geography panel
grows = []
for (y, dim, code, label), c in sorted(geo_year.items()):
    grows.append({"year": y, "dimension": dim, "code": code, "label": label,
                  "wz_crashes": c.get("wz_crashes",0), "all_crashes": c.get("all_crashes",0)})
with open(os.path.join(OUTDIR, "geography_2015_2024_panel.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["year","dimension","code","label","wz_crashes","all_crashes"]); w.writeheader(); w.writerows(grows)

# state name cross-check using STATENAME in 2015+ data
abbr_expected = {}
for fips, cnt in name_check.items():
    abbr_expected[fips] = cnt.most_common(1)[0][0]

ext = {
  "retrieved": "2026-12-27",
  "NSC_InjuryFacts_2024": {"url": "https://injuryfacts.nsc.org/motor-vehicle/motor-vehicle-safety-issues/work-zones/",
     "deaths_total": 850, "type_deaths_2024": {"construction": 500, "maintenance": 61, "utility": 17, "unknown": 272},
     "person_deaths_2024": {"drivers": 523, "passengers": 150, "pedestrians": 156, "bicyclists": 13, "other": 8},
     "peak": {"year": 2002, "deaths": 1186}, "low": {"year": 2010, "deaths": 586},
     "pct_change_since_2010": 45, "pct_change_since_2021": -12},
  "ITS_JPO_2024": {"url": "https://www.itskrs.its.dot.gov/decision-support/workzone-datastory",
     "crashes_2024": 763, "deaths_2024": 850, "growth_2010_2024_wz_crashes_pct": 46, "growth_2010_2024_all_crashes_pct": 20,
     "interstate_freeway_expressway_share_2024_pct": 45},
  "FHWA_factsheet_2026": {"url": "https://ops-dr.fhwa.dot.gov/publications/HOP-26-060_FHWA_NWZAW_Factsheet.pdf",
     "deaths_2024": 850}
}
with open(os.path.join(OUTDIR, "external_validation.json"), "w", encoding="utf-8") as f:
    json.dump(ext, f, ensure_ascii=False, indent=1)

meta = {"years": list(range(2000, 2025)), "input_files": len(file_meta), "total_bytes": sum(x["bytes"] for x in file_meta),
        "files": file_meta, "row_counts": {"national_year_panel": len(nat_rows), "state_year_panel": len(syear_rows),
        "person_type_year_panel": len(prows), "geography_2015_2024_panel": len(grows)},
        "state_name_mapping_2015_2024": abbr_expected,
        "fips_used": FIPS}
with open(os.path.join(OUTDIR, "build_meta.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)
print("WROTE", OUTDIR)
print("national rows", len(nat_rows), "state-year rows", len(syear_rows), "person rows", len(prows), "geo rows", len(grows))
print("state names sample", list(abbr_expected.items())[:8])
