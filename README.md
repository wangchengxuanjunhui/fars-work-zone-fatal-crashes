# fars-work-zone-fatal-crashes

Twenty-five years (2000-2024) of fatal work-zone crashes in the United States: national burden, state-year discontinuities in work-zone type coding, and person-level composition. A retrospective census and measurement analysis of the 25 annual National Highway Traffic Safety Administration (NHTSA) Fatality Analysis Reporting System (FARS) National CSV files.

- Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China (ORCID 0009-0002-9609-2968).
- Target journal: Traffic Injury Prevention (Taylor & Francis; ISSN 1538-9588 / eISSN 1538-957X).
- Status: Manuscript v3 (English). Gate B adversarial review v1 (four vendors: DeepSeek deepseek-v4-pro adversarial, Qwen3.6-27B verification, Zhipu glm-4-flash independent third, Moonshot Kimi-K2.6 independent fourth) identified two P0 items (fixed-effects model mislabelled; public repository URL placeholder) and eight P1 items. v2 implemented all P1 fixes and the P0-1 model relabelling. v3 replaces the placeholder with this repository URL; the full verification scripts pass on v3 (613/613 number assertions; 474/474 figure assertions). Gate B v3 re-review (at least two vendors including at least one new vendor), Gate C, writing-gate and the final quality-gate run are recorded in `manuscript/` as they complete. No submission has been made.

## Repository contents

| Path | Content |
|---|---|
| `manuscript/` | English submission manuscript v3 (`Manuscript_en_v3_TrafficInjuryPrevention.md`), standalone Appendix v3 (Tables A1-A7), STROBE checklist v3, numeric traceability document, current quality-gate report, innovation assessment, journal selection and scope alignment, journal self-citation verification, Gate A page-by-page record (v2), and Gate B v1 adversarial review record; Gate B v3 re-review and Gate A v3 records are added on completion |
| `data/` | Derived aggregate panels (national year 2000-2024; state-year 2000-2024; person type by year; roadway 2015-2024; state-year type-4 counts), `results_stage2.json` (57 internal assertions, 0 failed), independent verification result (`verify_stage2_result.json`, 239 assertions, 0 failed), stage-3 supplementary analysis (`analysis_stage3_supp.py` and `supp_analysis_stage3.json`, 20 assertions), external validation totals, build metadata with input file names, sizes and SHA-256 digests, stage-1 feasibility check JSON, analysis plan, data dictionary and results summary |
| `figures/` | Main figures 1-3 as 600 dpi PNG and TIFF, source CSVs, captions, source manifest (`figure_sources.json`), figure generation script, figure verification script and result (474 checks, 0 failed) |
| `scripts/` | Stage-2 panel build, main analysis and independent verification scripts, number reconciliation v3, Gate A proof builder and checks, Gate B prompt builder and vendor runner, and data download script |
| `docs/` | Number reconciliation result (`verify_numbers_en_v3_result.json`, 613 checks, 0 failed, 2 recorded warnings), Crossref/NCBI reference metadata, and Gate B vendor reply archives under `docs/gateB/` |

## Data sources

- NHTSA FARS National CSV files, 2000-2024: 25 annual archives (`FARS{year}NationalCSV.zip`) downloaded from `https://static.nhtsa.gov/nhtsa/downloads/FARS/{year}/National/FARS{year}NationalCSV.zip`, total 486,160,019 bytes, covering 881,056 fatal crashes and 965,736 fatalities. The 2025 file was not available at retrieval (HTTP 404). Raw FARS archives are public and are not redistributed here; `data/build_meta.json` records every file name, byte size and SHA-256 digest.
- External validation totals (11 items) were compared against published totals from the National Safety Council Injury Facts, the USDOT ITS Joint Program Office and the Federal Highway Administration; sources are cited in the manuscript and detailed in `data/external_validation.json`.

## Key data rules

- Work-zone crashes: accident-table `C_M_ZONE` (2000-2008) and `WRK_ZONE` (2009-2024) codes 1-4 (1 construction, 2 maintenance, 3 utility, 4 work zone type unknown). 53 records with code 8 in 2010-2011 were treated as missing.
- Person-level fatalities: person-table `INJ_SEV = 4` grouped by `PER_TYP` (driver 1, passenger 2, pedestrian 5, bicyclist 6, other nonmotorist 7-8). The accident-level `PEDS` field counts non-motorist forms submitted, not deaths, and is used only for the definitional comparison.
- Functional class, rural-urban and lighting fields are analysed for 2015-2024 only.
- Trends: log-linear OLS on log annual counts in four prespecified windows (2000-2024, 2000-2019, 2010-2024, 2015-2024), quasi-Poisson count-ratio models without offset, and a formal year-by-series slope-difference test for 2010-2024.
- State panel: 1,198 state-year rows covering 51 jurisdictions; state fixed effects with a linear year trend (state-clustered SE) reported separately from a two-way fixed-effects model with year indicators (joint year test F(24, 36) = 2.44, p = 0.007).
- No individual-level FARS records are redistributed. All redistributed data are aggregate tables.

## Reproducing the analysis

The scripts were run in a workspace where the project root contained sibling folders `阶段1-B-工作区致命事故/`, `阶段2-B-工作区致命事故/` and `阶段3-B-工作区致命事故/`, and the raw archives in `_src/round017_radar/_cache_round017/`. To rerun from a clone:

1. Download the 25 annual FARS National CSV archives into `_src/round017_radar/_cache_round017/` (run `scripts/download_fars_all.py`; verify each file against the SHA-256 digests in `data/build_meta.json`).
2. Place `scripts/build_stage2_panels.py`, `scripts/analysis_stage2.py` and `scripts/verify_stage2.py` in `_src/round017_radar/`, and place the `data/` files in `阶段2-B-工作区致命事故/` (plus `data/wz_state_year_type4.csv` and `data/stage1_workzone_check.json` in `阶段1-B-工作区致命事故/`).
3. Run `python build_stage2_panels.py` (rebuilds the derived panels and `build_meta.json`), `python analysis_stage2.py` (writes `results_stage2.json`), and `python verify_stage2.py` (independent verification from the raw archives; 239 assertions, 0 failed).
4. Place `data/analysis_stage3_supp.py` and the `data/` files in `阶段3-B-工作区致命事故/` with its sibling folders, then run `python analysis_stage3_supp.py` (writes `supp_analysis_stage3.json`; 20 assertions).
5. Number reconciliation: place `scripts/verify_numbers_en_v3.py`, the manuscript and the Appendix next to the stage-2 folder and run it (613 checks, 0 failed, 2 recorded warnings).
6. Figures: run `figures/make_figures.py` then `figures/verify_figures_v3.py` (474 checks, 0 failed).

The analysis is deterministic (no random seed is used; all outputs are deterministic functions of the 25 input archives and the scripts).

## License and citation

Code and derived aggregate tables are provided for reuse under the MIT License; the manuscript text is the author's work. If you use these data or code before the article is published, please cite this repository and the FARS source: National Highway Traffic Safety Administration. Fatality Analysis Reporting System (FARS) Analytical User's Manual and National CSV files, 2000-2024.
