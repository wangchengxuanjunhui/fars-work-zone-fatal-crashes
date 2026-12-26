# Numbers traceability · Manuscript_en_v1_TrafficInjuryPrevention.md

> Date: 2026-12-27 ｜ Stage: 阶段3-B-工作区致命事故 ｜ Target journal: Traffic Injury Prevention (Taylor & Francis)
> Manuscript: `Manuscript_en_v1_TrafficInjuryPrevention.md` (266 lines, 48,886 characters, 49,250 bytes, main-text word count 5,491, abstract 392 words, 6 keywords, 2 main tables, 3 figure captions, 22 references incl. 9 Traffic Injury Prevention articles) with standalone `Appendix_en_v1_TrafficInjuryPrevention.md` (156 lines, 9,620 characters, Tables A1–A8)
> Primary source: `阶段2-B-工作区致命事故/results_stage2.json` (57 assertions, 0 failed) and `verify_stage2_result.json` (239 assertions, 0 failed); stage 1 data integrity in `阶段1-B-工作区致命事故/stage1_workzone_check.json` and `阶段2-B-工作区致命事故/build_meta.json`.
> Rule: every number in the abstract, main text, and tables must appear in `results_stage2.json` or be a derived percentage explicitly defined in `阶段2-B-工作区致命事故/数据字典.md`. This file maps each claim to its JSON path. Machine verifier `verify_numbers_en_v1.py` ran on 2026-12-27: 582/582 checks passed, 0 failures, 2 documented warnings (see §12–§14 and `verify_numbers_en_v1_result.json`).
> v2 revision (2026-12-27): `Manuscript_en_v2_TrafficInjuryPrevention.md` + `Appendix_en_v2_TrafficInjuryPrevention.md` re-verified by `verify_numbers_en_v2.py`: 613/613 checks passed, 0 failed, 2 unchanged warnings; new supplementary inputs in `supp_analysis_stage3.json` (script `analysis_stage3_supp.py`, 20/20 assertions). See §15 for the v1 to v2 change map.
> v3 revision (2026-12-27): `Manuscript_en_v3_TrafficInjuryPrevention.md` + `Appendix_en_v3_TrafficInjuryPrevention.md` (v2 content with the public repository URL inserted in the Data availability statement and the Appendix header repointed to v3) re-verified by `verify_numbers_en_v3.py`: 613/613 checks passed, 0 failed, 2 unchanged warnings, 0 uncovered numeric tokens. See §16.

## 1. Data and sample integrity

| Claim in manuscript | Manuscript value | JSON path | JSON value | Location |
|---|---:|---|---:|---|
| Annual files 2000–2024 | 25 | `data_integrity.years` | 25 | Methods, Results 1 |
| Total bytes of 25 archives | 486,160,019 | `data_integrity.input_bytes` | 486160019 | Methods |
| Fatal crashes in 25 files | 881,056 | `data_integrity.all_crashes` | 881056 | Abstract, Methods |
| Fatalities in 25 files | 965,736 | `data_integrity.all_fatalities` | 965736 | Abstract, Methods |
| Work-zone crashes | 18,884 | `data_integrity.wz_crashes` | 18884 | Abstract, Methods, Results, Table A2 |
| Work-zone fatalities | 21,092 | `data_integrity.wz_fatalities` | 21092 | Abstract, Methods, Results, Table A3 |
| Share of all fatal crashes | 2.14% | `data_integrity.wz_share_crashes_pct` | 2.1433 | Results 2 |
| Share of all fatalities | 2.18% | `data_integrity.wz_share_fatalities_pct` | 2.184 | Results 2 |
| Single-vehicle work-zone crashes | 9,304 (49.27%) | `data_integrity.single_vehicle_total`, `single_vehicle_share_pct` | 9304, 49.27 | Results 2 |
| Code 8 records treated as missing | 53 (19 in 2010, 34 in 2011) | `data_integrity.missing_wz_code_records`; stage 1 briefing §2.2 | 53 | Methods |
| State-year panel rows | 1,198 | `data_integrity.state_year_rows` | 1198 | Methods |
| Jurisdictions | 51 | `data_integrity.states_present` | 51 | Methods |
| Type crash sums | 13,283 / 1,598 / 290 / 3,713 | `data_integrity.type_crash_sums` | same | Results 3, Table A2 |
| Type fatality sums | 14,932 / 1,775 / 317 / 4,068 | `data_integrity.type_fatal_sums` | same | Results 3 |

## 2. National burden and changes

| Claim in manuscript | Manuscript value | JSON path | JSON value | Location |
|---|---:|---|---:|---|
| 2000 work-zone crashes / deaths | 914 / 1,026 | `national_burden.series_table[year=2000]` | 914 / 1026 | Abstract, Results 2, Table 1, Table A1 |
| 2024 work-zone crashes / deaths | 763 / 850 | `national_burden.series_table[year=2024]` | 763 / 850 | Abstract, Results 2, Table 1, Table A1 |
| 2002 peak crashes / deaths | 1,035 / 1,186 | `national_burden.peak_low_crashes.peak`, `peak_low_fatalities.peak` | 1035 / 1186 | Results 2, Table 1, Table A1 |
| 2010 low crashes / deaths | 521 / 586 | `national_burden.peak_low_crashes.low`, `peak_low_fatalities.low` | 521 / 586 | Results 2, Table 1, Table A1 |
| 2000–2024 crash change | −16.52% | `national_burden.changes.2000_2024.wz_crashes.pct` | −16.52 | Abstract, Results 2 |
| 2000–2024 fatality change | −17.15% | `national_burden.changes.2000_2024.wz_fatalities.pct` | −17.15 | Abstract, Results 2 |
| 2000–2024 all crashes | 37,526 → 36,297 (−3.28%) | `national_burden.changes.2000_2024.all_crashes` | same | Results 2 |
| 2000–2024 all fatalities | 41,945 → 39,254 (−6.42%) | `national_burden.changes.2000_2024.all_fatalities` | same | Results 2 |
| 2010–2024 crash change | +46.45% (521 → 763) | `national_burden.changes.2010_2024.wz_crashes` | same | Abstract, Results 2, Table A7 |
| 2010–2024 fatality change | +45.05% (586 → 850) | `national_burden.changes.2010_2024.wz_fatalities` | same | Abstract, Results 2, Table A7 |
| 2010–2024 all crash change | +19.81% (30,296 → 36,297) | `national_burden.changes.2010_2024.all_crashes` | same | Results 2, Table A7 |
| 2010–2024 all fatality change | +18.96% (32,999 → 39,254) | `national_burden.changes.2010_2024.all_fatalities` | same | Results 2 |
| 2000–2019 crash / death change | −16.30% / −17.64% | `national_burden.changes.2000_2019` | same | Results 2 |
| 2000–2019 all crashes / deaths | −10.76% / −13.33% | `national_burden.changes.2000_2019` | same | Results 2 |
| 2015–2024 crash / death change | +16.13% / +18.55% | `national_burden.changes.2015_2024` | same | Results 2 |
| 2021–2024 death change | −11.55% (961 → 850) | `national_burden.series_table` 2021, 2024 | 961 → 850 | Results 1, Table A7 |
| 2024 death toll vs 2002 peak | 28.4% below 1,186 | derived: 1 − 850/1186 = 28.33% | — | Discussion |
| 2010 share of fatal crashes | 1.72% | `national_burden.series_table[year=2010].wz_share_crashes_pct` | 1.7197 | Results 2, Table 1, Table A1 |
| 2024 share of fatal crashes | 2.10% | `national_burden.series_table[year=2024].wz_share_crashes_pct` | 2.1021 | Results 2, Table 1, Table A1 |
| 2010 share of fatalities | 1.78% | `national_burden.series_table[year=2010].wz_share_fatalities_pct` | 1.7758 | Results 2 |
| 2024 share of fatalities | 2.17% | `national_burden.series_table[year=2024].wz_share_fatalities_pct` | 2.1654 | Results 2 |

## 3. Trend estimates (Table 2, Table A5, text)

Log-linear annual change (95% CI), R², and quasi-Poisson IRR (95% CI) values in Table 2 and Table A5 come from `national_burden.trends_loglin` and `national_burden.trends_qpoisson`, each indexed by series (`wz_crashes`, `wz_fatalities`, `all_crashes`, `all_fatalities`, `wz_share_crashes_pct`, `wz_share_fatalities_pct`, `wz_single_vehicle`) and window (`2000_2024`, `2000_2019`, `2010_2024`, `2015_2024`).

| Check | Value | Location |
|---|---|---|
| WZ crashes 2000–2024 | −0.758 (−1.906 to 0.403), R² 0.074, IRR 0.9912 (0.9809–1.0016) | Abstract, Results 2, Table 2 |
| WZ crashes 2000–2019 | −2.339 (−3.756 to −0.901), R² 0.391, IRR 0.9751 (0.9625–0.9879) | Abstract, Results 2, Table 2 |
| WZ crashes 2010–2024 | 3.753 (2.889–4.624), R² 0.875, IRR 1.0367 (1.0285–1.0449) | Abstract, Results 2, Table 2 |
| WZ crashes 2015–2024 | 2.554 (0.900–4.235), R² 0.615, IRR 1.0252 (1.0108–1.0398) | Table 2 |
| WZ fatalities 2000–2024 | −0.877 (−2.029 to 0.288), R² 0.096, IRR 0.9898 (0.9795–1.0003) | Abstract, Results 2, Table 2 |
| WZ fatalities 2000–2019 | −2.432 (−3.876 to −0.967), R² 0.401, IRR 0.9741 (0.9613–0.9871) | Results 2, Table 2 |
| WZ fatalities 2010–2024 | 3.658 (2.806–4.517), R² 0.872, IRR 1.0356 (1.0276–1.0437) | Abstract, Results 2, Table 2 |
| WZ fatalities 2015–2024 | 2.358 (0.847–3.892), R² 0.620, IRR 1.0231 (1.0100–1.0364) | Table 2 |
| All fatal crashes 2010–2024 | 2.000 (1.418–2.586), R² 0.811, IRR 1.0200 (1.0146–1.0255) | Abstract, Results 2, Table A5 |
| All fatalities 2010–2024 | 1.959 (1.374–2.547), R² 0.803, IRR 1.0196 (1.0142–1.0251) | Abstract, Results 2, Table A5 |
| WZ share of fatal crashes 2010–2024 | 1.718 (1.090–2.351), R² 0.731 | Results 2, Table A5 |
| WZ share of fatalities 2010–2024 | 1.667 (1.051–2.286), R² 0.727 | Results 2, Table A5 |
| Single-vehicle share 2000–2024 | 50.33% (2000) → 48.23% (2024); −0.413%/yr (−0.634 to −0.191) | `person_composition.single_vehicle.trend_loglin_share` | Results 2 |
| Single-vehicle crashes 2010–2024 | 3.065 (2.279–3.858), R² 0.848 | `national_burden.trends_loglin.wz_single_vehicle.2010_2024` | Results 2, Table A5 |
| All other rows of Table 2 | exact JSON values | `national_burden.trends_loglin` / `trends_qpoisson` | Table 2, Table A5 |
| All other rows of Table A5 | exact JSON values | same | Table A5 |

## 4. Work-zone type composition and coding discontinuity

| Claim in manuscript | Manuscript value | JSON path | Location |
|---|---:|---|---|
| 25-year construction crashes / deaths | 13,283 (70.34%) / 14,932 (70.79%) | `type_composition.totals.type1` | Results 3, Table A2 |
| 25-year maintenance | 1,598 (8.46%) / 1,775 (8.42%) | `type_composition.totals.type2` | Results 3, Table A2 |
| 25-year utility | 290 (1.54%) / 317 (1.50%) | `type_composition.totals.type3` | Results 3, Table A2 |
| 25-year type unknown | 3,713 (19.66%) / 4,068 (19.29%) | `type_composition.totals.type4` | Results 3, Table A2 |
| Five-year shares | Table A2 rows | `type_composition.five_year` | Results 3, Table A2 |
| Type unknown 2000 / 2024 | 4.70% (43) / 32.90% (251) | `type_composition.annual_type4_share` | Abstract, Results 3, Table 1, Table A1 |
| Type unknown share trend 2000–2024 | +8.642%/yr (7.528–9.767), R² 0.923 | `type_composition.trends_loglin.type4_share_crashes_pct.2000_2024` | Abstract, Results 3 |
| Type unknown crash count trend | +7.818%/yr (6.488–9.165), R² 0.873 | `type_composition.trends_loglin.type4_crashes.2000_2024` | Results 3 |
| Type unknown crash change 2000–2024 | 43 → 251 (+483.72%) | `type_composition.changes_2000_2024.type4_crashes` | Results 3 |
| Construction crash change 2000–2024 | 775 → 445 (−42.58%) | `type_composition.changes_2000_2024.type1_crashes` | Results 3, Discussion |
| Construction share decline | 84.79% → 58.32%; −1.840%/yr (−2.149 to −1.530) | `type_composition.annual_type4_share`, `trends_loglin.type1_share_crashes_pct.2000_2024` | Results 3, Discussion |
| Construction crashes 2000–2024 trend | −2.585%/yr (−3.722 to −1.434), R² 0.481 | `type_composition.trends_loglin.type1_crashes.2000_2024` | Results 3 |
| Maintenance crash change | 84 → 53 (−36.90%) | `type_composition.changes_2000_2024.type2_crashes` | Results 3 |
| Utility crash change | 12 → 14 | `type_composition.changes_2000_2024.type3_crashes` | Results 3 |
| Known-type construction share 2000 / 2024 | 88.98% / 86.91% | `sensitivity.known_type_denominator` | Abstract, Results 3, Discussion |
| Known-type share trend | −0.021%/yr (−0.166 to 0.123), R² 0.004, p=0.762 | `sensitivity.known_type_denominator.trend_loglin_2000_2024` | Abstract, Results 3, Table A6 |
| Construction + maintenance combined | 4,341 → 2,579; −2.594%/yr (−3.647 to −1.529) | `sensitivity.type1_type2_period_change`, `sensitivity.loglin.type1_type2_combined_crashes_2000_2024` | Results 3, Table A6 |

## 5. State-level coding indicators (Table A4, Results 3)

| Claim in manuscript | Manuscript value | JSON path | Location |
|---|---:|---|---|
| States with ≥20 work-zone crashes in 2020–2024 | 38 | `state_coding.n_states_2020_2024` | Results 3, Table A4 |
| Median share (Q1, Q3) | 22.73% (6.79%, 60.04%) | `state_coding.share4_2020_2024_distribution` | Abstract, Results 3, Table A4 |
| Minimum–maximum | 0% to 97.50% | same | Results 3, Table A4 |
| States ≥50% / ≥80% / <10% | 12 / 9 / 13 | same | Results 3, Table A4 |
| National type-unknown increase | 1,110; positive in 36 states | `state_coding.type4_delta_total`, `type4_delta_positive_states` | Results 3, Table A4 |
| Top contributors | CA 222 (20.00%), FL 209 (18.83%), TX 125 (11.26%), VA 71 (6.40%), OK 63 (5.68%) | `state_coding.top_delta_states` | Results 3, Table A4 |
| Top three / top five combined | 556 (50.09%) / 690 (62.16%) | `state_coding.top3_delta_share_pct`, `top5_delta_share_pct` | Results 3, Table A4 |
| High-share states | VA 97.50%, OH 94.79%, MD 93.02%, FL 90.34%, AR 89.71%, SC 87.23%, WI 84.91%, NV 84.31%, NE 83.33% | `state_coding.high_states_2020_2024` | Results 3 |
| Low-unknown states (13) | AL, CO, IA, IL, IN, KS, KY, NC, NJ, NM, OR, PA, WA | `state_coding.low_states_2020_2024` | Results 3 |
| Adjacent-year jumps ≥20 pp | 48 state-years, 18 states | `state_coding.jumps_ge_20pp` | Abstract, Results 3, Table A4 |
| Largest jumps | AR 2014 72.73 pp; VA 2014 61.54; GA 2024 54.93; MI 2019 −54.17; WI 2005 −51.90; OH 2020 50.00; MO 2022 48.21; TX 2022 −38.92 | `state_coding.jumps_ge_20pp.top` | Results 3, Discussion |
| Two-way FE model | 529 cells, 37 states; +1.540 pp/yr (0.878–2.202); R² 0.6156 | `state_coding.two_way_fe` | Abstract, Results 3, Table A4 |
| Spearman correlation | 0.517 (p=0.0009, n=38) | `state_coding.state_share4_spearman_p1_p3` | Results 3, Table A4 |
| Low-unknown states 2000–2004 → 2020–2024 | 1,109 → 866 (−21.91%); construction 934 → 705 (−24.52%); unknown share 2.98% → 4.62% | `state_coding.low_vs_rest[0]` | Results 3 |
| Remaining 25 states | 3,475 → 3,096 (−10.91%); construction 2,896 → 1,556 (−46.27%); unknown share 8.03% → 43.73% | `state_coding.low_vs_rest[1]` | Results 3 |

## 6. Person-level composition (Table A3, Results 4)

| Claim in manuscript | Manuscript value | JSON path | Location |
|---|---:|---|---|
| Driver deaths, 25 years | 13,116 (62.18%, CI 61.53–62.84) | `person_composition.totals.driver` | Abstract, Results 4, Table A3 |
| Passenger | 4,467 (21.18%, CI 20.63–21.74) | `person_composition.totals.passenger` | Abstract, Results 4, Table A3 |
| Pedestrian | 3,105 (14.72%, CI 14.25–15.21) | `person_composition.totals.pedestrian` | Abstract, Results 4, Table A3 |
| Bicyclist | 227 (1.08%, CI 0.95–1.22) | `person_composition.totals.bicyclist` | Abstract, Results 4, Table A3 |
| Other nonmotorist | 33 (0.16%, CI 0.11–0.22) | `person_composition.totals.other_nonmotorist` | Abstract, Results 4, Table A3 |
| Other/unknown | 144 (0.68%, CI 0.58–0.80) | `person_composition.totals.other_unknown` | Results 4, Table A3 |
| 2024 person deaths | 523 / 150 / 156 / 13 / 8 | `person_composition.y2024`, `y2024_other_combined` | Results 1, Results 4, Table A3 |
| Period composition | 2000–2004 / 2010–2014 / 2020–2024 | `person_composition.period_shares_pct` | Results 4, Table A3 |
| Period test | chi-square 162.46, df 10, p=1.0e−29, Cramér V 0.0794 | `person_composition.period_chi_square` | Results 4 |
| Pedestrian trend | +0.907%/yr (−0.182 to 2.009), p=0.099; IRR 1.010 (1.000–1.020), p=0.051 | `person_composition.pedestrian_deaths.trend_loglin/trend_qpois` | Results 4 |
| PEDS comparison | 4,019 vs 3,105 (difference 914); 2024 192 vs 156 (difference 36) | `person_composition.peds_field_comparison` | Abstract, Results 4, Discussion, Table A3 note |

## 7. Roadway characteristics 2015–2024 (Table A8, Results 5)

| Claim in manuscript | Manuscript value | JSON path | Location |
|---|---:|---|---|
| Work-zone crashes / all fatal crashes 2015–2024 | 7,578 / 358,460 | `geography_2015_2024.func_sys.wz_total`, `all_total` | Results 5, Table A8 |
| Interstate / other freeway | 3,001 (39.60%) / 675 (8.91%) | `geography_2015_2024.func_sys.wz` | Results 5, Table A8 |
| Interstate + freeway | 3,676 (48.51%) vs 16.91% all | derived from `func_sys.wz` codes 1–2; `all_share_pct` 12.50 + 4.41 | Abstract, Results 5, Table A8 |
| Other classes | 2,040 / 1,049 / 517 / 57 / 220 / 19 | `geography_2015_2024.func_sys.wz` codes 3–7, 96, 98, 99 | Results 5, Table A8 |
| Functional class chi-square | 5,808.44, df 9, p<0.001 | `geography_2015_2024.func_sys.chi2_wz_vs_all` | Results 5, Table A8 |
| Urban / rural | 4,681 (61.77%, 60.67–62.86) / 2,887 (38.10%, 37.01–39.20) | `geography_2015_2024.rur_urb.wz` | Abstract, Results 5, Table A8 |
| All crashes urban / rural | 57.02% / 42.56% | `geography_2015_2024.rur_urb.wz` all_share_pct | Results 5, Table A8 |
| Rural-urban chi-square | 79.78, df 4, p=1.9e−16 | `geography_2015_2024.rur_urb.chi2_wz_vs_all` | Results 5, Table A8 |
| Lighting | 3,698 (48.80%) / 2,121 (27.99%) / 1,394 (18.40%) / 148 / 129 / 45 / 43 | `geography_2015_2024.light_cond.wz` | Results 5, Table A8 |
| All crashes lighting | 46.14% / 27.30% / 20.71% | `geography_2015_2024.light_cond.wz` all_share_pct | Results 5, Table A8 |
| Lighting chi-square | 57.52, df 8, p=1.4e−9 | `geography_2015_2024.light_cond.chi2_wz_vs_all` | Results 5, Table A8 |
| 2024 Interstate+freeway | 345 (45.22%) | `geography_2015_2024.key_2024` | Results 1, Results 5, Table A7 |
| 2024 urban | 471 (61.73%) | `geography_2015_2024.key_2024` | Results 5 |
| 2024 lighting | 351 (46.00%) daylight; 412 (54.00%) non-daylight | `geography_2015_2024.light_cond.y2024_wz` | Results 5 |

## 8. Sensitivity analyses (Table A6, Results 6)

All rows come from `sensitivity.loglin` and `sensitivity.known_type_denominator`:

| Scenario key | Manuscript value | Location |
|---|---|---|
| `exclude_2020_2021_wz_crashes_2000_2024` | −1.046 (−2.271 to 0.195), R² 0.128, p=0.094 | Results 6, Table A6 |
| `exclude_2020_2021_wz_crashes_2010_2024` | 3.506 (2.657–4.363), R² 0.885, p<0.001 | Results 6, Table A6 |
| `exclude_2009_wz_crashes_2000_2024` | −0.819 (−1.957 to 0.333), R² 0.090, p=0.154 | Results 6, Table A6 |
| `exclude_2009_wz_fatalities_2000_2024` | −0.930 (−2.082 to 0.236), R² 0.111, p=0.112 | Results 6, Table A6 |
| `excl_CA_FL_TX_wz_crashes_2000_2024` | −1.261 (−2.390 to −0.119), R² 0.185, p=0.032 | Results 6, Table A6 |
| `excl_CA_FL_TX_wz_crashes_2010_2024` | 3.200 (2.334–4.073), R² 0.834, p<0.001 | Results 6, Table A6 |
| `low_unknown_states_wz_crashes_2000_2024` | −1.325 (−2.570 to −0.065), R² 0.171, p=0.040 | Results 6, Table A6 |
| `low_unknown_states_type1_crashes_2000_2024` | −1.492 (−2.862 to −0.102), R² 0.176, p=0.037 | Results 6, Table A6 |
| `type1_type2_combined_crashes_2000_2024` | −2.594 (−3.647 to −1.529), R² 0.521, p<0.001 | Results 6, Table A6 |
| `known_type_denominator` | −0.021 (−0.166 to 0.123), R² 0.004, p=0.762 | Results 6, Table A6 |

## 9. External validation (Table A7, Results 1)

`external_validation` is a list of 11 items, each with `item`, `fars_value`, `external_value`, `match`. All 11 have `match: true`. The manuscript reports the 11 pairs in Table A7 and Results 1. Sources recorded in `阶段2-B-工作区致命事故/external_validation.json` (NSC Injury Facts 2024, USDOT ITS JPO 2026 data story, FHWA 2026 fact sheet, accessed 2026-12-27).

## 10. Derived numbers and their definitions

| Derived number in manuscript | Formula | Values used | Location |
|---|---:|---|---|
| 2.14% / 2.18% | wz / all totals × 100 | 18,884 / 881,056; 21,092 / 965,736 | Results 2 |
| 28.4% below 2002 peak | 1 − 850 / 1,186 | 850, 1,186 | Discussion |
| 48.51% Interstate+freeway | (3,001 + 675) / 7,578 × 100 | 2015–2024 | Abstract, Results 5 |
| 16.91% all Interstate+freeway | 12.50 + 4.41 | `func_sys.wz` all_share_pct | Results 5, Table A8 |
| 1.72 (2010 share) / 2.10 (2024 share) | series_table percentages | Table 1 | Results 2 |
| 29% PEDS overstatement | (4,019 − 3,105) / 3,105 × 100 = 29.44% | PEDS comparison | Discussion |
| 50.09% top-3 contribution | 556 / 1,110 × 100 | state_coding | Results 3 |
| 62.16% top-5 contribution | 690 / 1,110 × 100 | state_coding | Results 3 |
| 21.18% passenger share, etc. | person totals | Table A3 | Results 4 |

## 11. Non-JSON numbers and pending items

- Reference metadata (authors, year, journal, volume, issue, pages, DOI, PMID) for 22 references: `_cache/references_metadata.json` (Crossref API, retrieved 2026-12-27; PubMed PMIDs retrieved via NCBI E-utilities on 2026-12-27). Nine references are Traffic Injury Prevention articles (Hoque 2026, Islam 2022, Islam 2024, McMillan 2025, Rahman 2022, Thomas 2023, Viano 2025, Viano 2026, Yang 2015).
- Self-citation verification: `本刊自引核验.json`, `本刊自引检索与核验_TrafficInjuryPrevention.md`, `_cache/tip_selfcitations.bib`.
- Data archive size and file count: `阶段2-B-工作区致命事故/build_meta.json`.
- Pending before submission, recorded here so the manuscript is not treated as final: (1) figure image files produced (`figures/Figure1–3.tif/.png` at 600 dpi, source CSVs, `figure_sources.json`, `verify_figures.py` 474/474 checks passed) and in-text Results citations added 2026-12-27 (Figure 1A, 1B, 2, 3A, 3B, enforced by `meta_results_cites_figure_*` checks); (2) the public repository URL placeholder in the Data availability statement must be replaced after the repository is created and read back anonymously; (3) all 22 references must be re-verified with `reference_verify` on the final manuscript; (4) the word count and figure/table numbers in the title block must be regenerated by script after any edit (updated to 5,491 after the 2026-12-27 Figure citation edits); (5) the main-text semicolon/dash check and `gate_text` must be rerun on the final file. Appendix split is complete (2026-12-27, §14).
- Next step: pass Gate A page-by-page, Gate B three-vendor adversarial review and re-review, Gate C, writing-gate, public repository anonymous read-back.

## 12. Machine verification run (2026-12-27)

- Script: `verify_numbers_en_v1.py` (reads only the manuscript, `results_stage2.json`, the four derived CSVs, `external_validation.json`, `build_meta.json`, `verify_stage2_result.json`, `figure_sources.json`, `verify_figures.json`, `_cache/references_metadata.json`, `本刊自引核验.json`; does not import `analysis_stage2.py`).
- Result: `verify_numbers_en_v1_result.json` — 574 checks, 574 passed, 0 failed, 2 warnings.
- Scope: title block and word counts, 22 references (DOI, year, volume/issue, pages, PMID, in-body citation, 9 Traffic Injury Prevention self-citations), 16 literature-cited fragments in Introduction/Discussion, Abstract, Methods, Results narrative, Discussion/Conclusions (including derived percentages), Tables 1–2, Appendix Tables A1–A8, independent panel sums, derived arithmetic, figure-source key values, and a catch-all audit of numeric tokens (0 unclassified tokens).
- Errors found by this run and corrected in the same run:
  1. Abstract said "eight sensitivity specifications"; corrected to "ten" (Methods and Table A6 contain 10 specifications in 6 sets). STROBE checklist items 1b and 9 synchronized.
  2. Discussion said "(−0.021 percentage points per year, p=0.762)"; the estimate is a log-linear annual percentage change, corrected to "(−0.021% per year, p=0.762)".
  3. Discussion said "12 states exceeded 50%"; the JSON count is `n_ge_50 = 12` (one state is exactly 50.0%), corrected to "12 states had shares of at least 50%".
  4. Discussion said "the type-unknown share rose by 32.90 percentage points"; the share rose from 4.70% to 32.90% (+28.20 percentage points), corrected to "rose from 4.70% to 32.90%".
  5. Discussion said "28.4% below the 2002 peak"; 1 − 850/1,186 = 28.33%, corrected to "28.3%".
  6. Main-text word count was regenerated from 5,479 to 5,481 after edits; title block, STROBE checklist header and this file updated.
- Warnings (not failures): (1) Yang et al. is cited with issue year 2015 while Crossref metadata lists 2014 (online-first); DOI 10.1080/15389588.2014.948615, volume 16(4):387-396 match metadata; (2) 16 literature-cited numeric fragments are checked against the reference metadata/abstract records on file, not against stage-2 JSON.

## 13. In-text figure citations (2026-12-27)

- Added five explicit Figure citations in Results: Figure 1A after the 2000–2024 burden/peak/low sentence, Figure 1B after the share-trend sentence, Figure 2 after the known-type denominator sentence, Figure 3B after the state type-unknown range sentence, Figure 3A after the person-type period comparison. No numeric value, claim, or citation was altered.
- Main-text word count regenerated 5,481 → 5,491; title block, STROBE checklist header, and this file synchronized. `verify_numbers_en_v1.py` extended with three `meta_results_cites_figure_*` checks and rerun: 577 checks, 577 passed, 0 failed, 2 unchanged warnings.

## 14. Standalone Appendix split (2026-12-27)

- Appendix Tables A1–A8 moved verbatim from the main manuscript into `Appendix_en_v1_TrafficInjuryPrevention.md` (156 lines, 9,620 characters). The main manuscript keeps a `## Appendix` pointer sentence only, and no `### Table A` heading remains in `Manuscript_en_v1_TrafficInjuryPrevention.md`.
- No number, claim, caption, reference, or main-text word was changed: word count remains 5,491, abstract 392 words.
- `verify_numbers_en_v1.py` extended with appendix file checks and rerun: 582 checks, 582 passed, 0 failed, 2 unchanged warnings; `uncovered_tokens = 0`. Appendix table content checks (ta1–ta8) now parse the standalone appendix file.
- writing_check passed on both manuscript and appendix (dash 0, semicolon 0, AI 腔 0); `gate_text` remains FAIL 0 / WARN 0.


## 15. v2 revision implementing Gate B v1 findings (2026-12-27)

- Inputs for this revision: `对抗自审_en_v1_TrafficInjuryPrevention.md` (P0-1, P0-2, P1-1 to P1-8, P2 items 11 to 16), `analysis_stage3_supp.py` and `supp_analysis_stage3.json` (20 assertions, 0 failed), `_src/round017_wz/stage3/apply_v2_manuscript_edits.py`, `apply_v2_appendix_edits.py`, `fix_v2_trim.py`, `make_strobe_v2.py`.
- Files produced: `Manuscript_en_v2_TrafficInjuryPrevention.md` (266 lines, 52,316 characters, 52,729 bytes, 5,982 main-text words, abstract 419 words, 6 keywords, 22 references), `Appendix_en_v2_TrafficInjuryPrevention.md` (152 lines, 11,003 characters, Tables A1–A7), `STROBE_checklist_en_v2.md`, `verify_numbers_en_v2.py` and `verify_numbers_en_v2_result.json` (613 checks, 613 passed, 0 failed, 2 warnings, 0 uncovered numeric tokens). `figures/figure_captions.md` Figure 2 caption and header updated to v2, and `figures/verify_figures.py` repointed to the v2 manuscript (474 checks, 0 failed).
- P0-1 (fixed-effects model label): the coefficient +1.540 percentage points per year (95% CI 0.878 to 2.202, R² 0.6156) is now labelled state fixed effects with a linear year trend (529 state-year cells, 37 states, state-clustered SE). The two-way fixed-effects specification with year indicators is reported separately as a joint test: F(24, 36)=2.44, p=0.007, R² 0.626. `supp_analysis_stage3.json.fixed_effects_recheck` independently reproduces both models from `state_year_panel.csv`. Abstract, Methods, Results, Discussion, Appendix Table A4 and `STROBE_checklist_en_v2.md` synchronized.
- P1-1 (low-unknown states 2010–2024): added to Results (state section and sensitivity paragraph) and Appendix Table A6. The 13 low-unknown states: 123 (2010) to 172 (2024) crashes, +3.661% per year (95% CI 2.360 to 4.977, R² 0.7445). Comparator: the 25 remaining states with >=20 work-zone crashes in 2020–2024, 376 to 574, +3.869% per year (95% CI 2.864 to 4.883, R² 0.8455). The quick Gate B v1 recomputation of +3.765% (R² 0.8354) pooled all 38 non-low jurisdictions, not the 25-state comparator used by `state_coding.low_vs_rest`; v2 uses the definition-consistent 25-state comparator and the 38-jurisdiction value is not cited.
- P1-2 (window wording): removed the contradictory phrase "declining through 2019 and rising from 2010 to 2024"; Abstract, Discussion principal findings and Conclusions now state the 2000–2019 decline and the 2010–2024 rise as separate windows (they share 2010–2019). `verify_numbers_en_v2.py` forbids the old phrasing.
- P1-3 (formal trend comparison): pooled year-by-series interaction on log counts 2010–2024: crashes 0.0170 log units per year (SE 0.0047, t=3.63, p=0.001), fatalities 0.0165 (SE 0.0047, t=3.55, p=0.001). Reported in Abstract, Results and Discussion; "faster" language is tied to this test (slope-difference p=0.001).
- P1-4 (coding language): title and Appendix title now read "state-year discontinuities in work-zone type coding"; Methods/Results headings use "type-unknown share" / "type-unknown reporting"; Discussion states the coding interpretation as a hypothesis consistent with the data, not a demonstrated mechanism; the forbidden phrase "coding discontinuity" no longer appears.
- P1-5 (PEDS wording): "exceeding/overstated" replaced by "a definitional difference of 914 from the 3,105 person-level pedestrian deaths" and "29.4% higher because the units differ"; a sentence now states PEDS counts nonmotorist forms, not deaths. "overstat" is forbidden in the verifier.
- P1-6 (rural-urban total): text and Appendix Table A7 now include all five categories (urban 4,681, rural 2,887, trafficway not in state inventory 8, not reported 1, unknown 1; sum 7,578, 100%). 2024 rural-urban counts (471 urban, 290 rural, 1 not reported, 1 unknown) added.
- P1-7 (display item count): old Table A7 (external validation of 11 totals) folded into a note under Table A1 with "matched after rounding to the precision reported by the source"; appendix tables renumbered A1–A7; title block says "3 figures and 2 tables (main text), plus appendix tables A1–A7 (12 display items in total)".
- P1-8 (code 8 and excluding 2010–2011): Methods states code 8 is not one of the four defined work-zone categories and the 2010–2011 guides could not be retrieved; added sensitivity (Appendix Table A6 and Results): excluding 2010–2011, work-zone crashes 2000–2024 −0.847% per year (95% CI −1.870 to 0.186), 2010–2024 +3.638% (95% CI 2.463 to 4.827), fatalities −0.966% (95% CI −1.991 to 0.071) and +3.552% (95% CI 2.396 to 4.721), type-unknown share 2000–2024 +8.673% per year (95% CI 7.546 to 9.813). Limitations fifth item updated (2010–2024 trend essentially unchanged, +3.638% per year).
- P2 items adopted: (11) external comparison wording "matched after rounding to the precision reported by the source"; (12) Table 2 note states the quasi-Poisson model has no offset and the IRR is a count ratio; (13) Table A7 note adds 2024 functional-class, rural-urban and lighting values and their source; (14) Ullman and Scriba (2004) paragraph distinguishes state report form design from underreporting; (15) policy/sensitivity expansion not adopted (already covered) and recorded in the Gate B v1 record; (16) appendix table counting口径 written in the title block and P1-7.
- Verification: `verify_numbers_en_v2.py` 613/613 checks passed, 0 failed, 2 unchanged warnings (Yang 2015 online-first year; 16 literature fragments checked against metadata/abstract records), 0 uncovered numeric tokens; check sections include 8 new forbid checks and checks for the slope-difference test, exclude-2010–2011 sensitivity, low/rest 2010–2024 trends, rural-urban residuals, and the Table A1 external validation note. `verify_figures.py` 474/474. `writing_check.py` passes on manuscript and appendix (dash 0, semicolon 0, AI-phrase 0); `gate_text` on both is FAIL 0 / WARN 0.
- Remaining open items after this round: P0-2 public repository URL placeholder in the Data availability statement (not solved until the repository exists and is read back anonymously); Gate A proof PDFs (main 15 pages + appendix 5 pages) must be rebuilt from v2 and re-inspected page by page (the old proof files are v1); Gate B v2 re-review by at least 2 vendors including at least 1 vendor not used in v1; Gate C, writing-gate, paper_quality_gate and STROBE re-check after the re-review.

## 16. v3 revision: public repository URL inserted (2026-12-27)

- Public repository created and populated: `https://github.com/wangchengxuanjunhui/fars-work-zone-fatal-crashes` (public, owner account `wangchengxuanjunhui`). The repository stores the manuscript, Appendix, STROBE checklist, numeric traceability file, public study documents (journal selection, innovation assessment, journal self-citation verification, Gate B records), derived aggregate panels, analysis and verification scripts, results JSON files, figure source data and 600 dpi figure files. Raw FARS annual zip files are not redistributed (they are publicly downloadable from NHTSA); `data/build_meta.json` records their names, byte sizes and SHA-256 digests.
- `Manuscript_en_v3_TrafficInjuryPrevention.md` differs from v2 only in: (a) the Data availability statement now carries the repository URL `https://github.com/wangchengxuanjunhui/fars-work-zone-fatal-crashes` in place of the placeholder; (b) the Appendix pointer sentence and the Appendix header name `Appendix_en_v3_TrafficInjuryPrevention.md`. No number, claim, table, figure caption or reference was changed.
- Word count, abstract length (419 words), keyword count (6), display item count (12) and table content are unchanged from v2.
- `verify_numbers_en_v3.py` is `verify_numbers_en_v2.py` with the manuscript, Appendix, script and result file names updated to v3. Result: 613/613 checks passed, 0 failed, 2 unchanged warnings, 0 uncovered numeric tokens. `figures/verify_figures_v3.py` result: 474/474 checks, 0 failed.
- writing_check passed on manuscript v3, Appendix v3 and STROBE checklist v3 (dash 0, semicolon 0, AI-phrase 0). `gate_text` on manuscript v3 and Appendix v3: FAIL 0 / WARN 0.
- Repository anonymous read-back (unauthenticated GitHub REST API, per-file SHA-256 comparison against local copies): recorded in `_src/round017_wz/stage3/public_repo_readback_v3.json`; file count and all-match status are summarised in `LANE_B_PROGRESS.md` and the repository sync script output.

## 17. v4 and v5 revisions: Gate B v3 re-review clarifications (2026-12-27)

- Inputs: `对抗自审_en_v3_TrafficInjuryPrevention.md` (v3 re-review by DeepSeek deepseek-v4-pro verification, Qwen3.8-27B, inclusionAI Ling-flash-2.0 new vendor, ByteDance Seed-OSS-36B-Instruct new vendor; Meituan LongCat-2.0 attempted twice and failed to finish, 12,000 and 40,000 completion tokens all consumed by reasoning, no output, replaced by Seed-OSS), `对抗自审_en_v4_TrafficInjuryPrevention.md` (v4 confirmation by DeepSeek Accept with no P0/P1/P2, Ling and Seed confirming the four v4 items fixed with no P0). All completed vendors found No P0 remains.
- v4 (`Manuscript_en_v4_TrafficInjuryPrevention.md`, `Appendix_en_v4_TrafficInjuryPrevention.md`, `STROBE_checklist_en_v4.md`): Results single-vehicle sentence now reads "with a 2000–2024 share trend of −0.413% per year" (the −0.413% is the log-linear trend of the share, distinct from the −1.168% crash-count trend in Table A5); Methods now says the two-way fixed-effects specification "reported their joint cluster-robust Wald test"; Appendix Table A4 note states R² refers to the state-year type-unknown share outcome, the linear-year coefficient is the average within-state annual change after adjusting for time-invariant state differences, and the joint year test is a cluster-robust Wald F test with 24 numerator df (24 year indicators) and 36 denominator df (37 state clusters minus one); Appendix Table A5 note states single-vehicle rows are crash counts and the share trend is in Results; Appendix Table A6 note states the +8.673%/yr type-unknown share trend excluding 2010–2011 is a supplementary outcome outside the sixteen prespecified specifications; Appendix Table A7 note states the chi-square tests used the ungrouped FARS categories (10 functional-class codes and 9 lighting codes) before small residual categories were combined in the table, while rural-urban used the five displayed codes. Title-block word count 5,982 → 5,985 (main text still ≤ 6,000; abstract unchanged at 419 words). No number, result, table value or reference changed. `verify_numbers_en_v4.py`: 620/620 checks passed, 0 failed, 2 unchanged warnings (7 new checks for the v4 clarifications). `figures/verify_figures_v4.py`: 474/474. Gate A v4 proof: main 16 pages, Appendix 6 pages (Tables A4–A7 each starting a new page with their notes, so no table note is orphaned), 25/25 text checks, 0 out-of-page blocks, 0 placeholders.
- v5 (`Manuscript_en_v5_TrafficInjuryPrevention.md`, `Appendix_en_v5_TrafficInjuryPrevention.md`, `STROBE_checklist_en_v5.md`): only the abstract Results sentence is clarified so that the trend subject and comparison are explicit: "The 2000–2024 trend in work-zone crashes was not significant (−0.758% per year, 95% CI −1.906 to 0.403), whereas the 2000–2019 trend was negative (−2.339% per year, 95% CI −3.756 to −0.901) and the 2010–2024 work-zone crash trend was positive (+3.753% per year, 95% CI 2.889 to 4.624), faster than the trend for all fatal crashes (+2.000% per year, slope difference 0.017 log units per year, t=3.63, p=0.001)." The numbers are unchanged. Main-text word count remains 5,985; abstract is 427 words (limit 450). `verify_numbers_en_v5.py`: 623/623 checks passed, 0 failed, 2 unchanged warnings (3 new checks for the v5 abstract wording). `figures/verify_figures_v5.py`: 474/474. Gate A v5 proof: main 16 pages reflowed after the abstract clarification and visually inspected pages 1–7 (pages 8–16 text identical to the inspected v4 proof), Appendix 6 pages with only page 1 header filename changed from v4; 25/25 text checks, 0 out-of-page blocks, 0 placeholders.
- Reviewer claims checked and resolved without text change: Ling-flash-2.0 claimed a rural-urban total mismatch (Table A7 lists urban 4,681, rural 2,887, trafficway not in state inventory 8, not reported 1, unknown 1 = 7,578, matching the text) and claimed only 5 of 22 references are from Traffic Injury Prevention (the reference list contains 9: Hoque 2026, Islam 2022, Islam 2024, McMillan 2025, Rahman 2022, Thomas 2023, Viano 2025, Viano 2026, Yang 2015). Seed-OSS asked to state that the 13 low-unknown states had stable shares below 10% historically; the state-year panel shows AL 17.02% (2010–2014), IA 25.93% (2010–2014), KY 12.82% (2015–2019), NJ 11.76% (2015–2019), NM 18.52% (2015–2019) and WA 10.00% (2010–2014), so the group is explicitly defined by its 2020–2024 share below 10% and no historical-stability claim is made. Qwen3.8-27B noted the fatality slope-difference t of 3.55 versus rounded 0.0165/0.0047 = 3.51; unrounded values are 0.01653/0.00466 = 3.551, so the reported t is correct. Four references (Daniel 2000, Rathnasiri 2024, Shita 2025, Ullman 2018) carry no PMID because NCBI E-utilities returned no PubMed record on 2026-12-27; DOIs are given.
- Gate A v4 and v5 records, Gate C v4 record and writing-gate v4 record were written; final Gate C and writing-gate records are updated for v5. Public repository is synchronised to v5 and anonymous read-back matched (recorded in `public_repo_readback_v5.json`).
