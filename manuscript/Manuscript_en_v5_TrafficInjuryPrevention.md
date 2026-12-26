# Twenty-five years of fatal work-zone crashes in the United States, 2000–2024: national burden, state-year discontinuities in work-zone type coding, and person-level composition

**Authors:** Chengxuan Wang

**Affiliation:** School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Corresponding author:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. E-mail: 16263597@cumt.edu.cn. ORCID: 0009-0002-9609-2968

**Word count:** 5,985 words (main text, Introduction through Conclusions, excluding abstract, references, tables and figure captions)

**Number of figures and tables:** 3 figures and 2 tables (main text), plus appendix tables A1–A7 (12 display items in total)

## Abstract

**Objective:** To describe 25 years (2000–2024) of fatal work-zone crashes in the United States, to quantify the rise of the work-zone type unknown code, and to describe the person-level composition of work-zone fatalities after correcting the use of the accident-level PEDS field.

**Methods:** Retrospective analysis of the 25 annual National Highway Traffic Safety Administration Fatality Analysis Reporting System (FARS) National CSV files for 2000–2024 (881,056 fatal crashes, 965,736 fatalities). Work-zone crashes were identified through the C_M_ZONE and WRK_ZONE codes 1–4 (18,884 crashes, 21,092 fatalities). We estimated trends with log-linear regression and quasi-Poisson models, examined the five-year type composition, located state-year discontinuities in the type-unknown share, and fitted a state fixed-effects model with a linear year trend and a two-way fixed-effects model with year indicators. Person-level deaths were counted from the person table. Eleven totals were compared with external sources and sixteen sensitivity specifications were estimated.

**Results:** Work-zone fatal crashes decreased from 914 in 2000 to 763 in 2024 (−16.52%) and work-zone fatalities from 1,026 to 850 (−17.15%). The 2000–2024 trend in work-zone crashes was not significant (−0.758% per year, 95% CI −1.906 to 0.403), whereas the 2000–2019 trend was negative (−2.339% per year, 95% CI −3.756 to −0.901) and the 2010–2024 work-zone crash trend was positive (+3.753% per year, 95% CI 2.889 to 4.624), faster than the trend for all fatal crashes (+2.000% per year, slope difference 0.017 log units per year, t=3.63, p=0.001). The share of work-zone crashes coded type unknown rose from 4.70% to 32.90% (+8.642% per year, 95% CI 7.528 to 9.767), with 48 state-year jumps of at least 20 percentage points in 18 states and a state fixed-effects model with a linear year trend of +1.540 percentage points per year (95% CI 0.878 to 2.202). Year indicators in a two-way fixed-effects model were jointly significant (F(24, 36)=2.44, p=0.007). With the known-type denominator, the construction-zone share was 88.98% in 2000 and 86.91% in 2024 (−0.021% per year, p=0.762). Of 21,092 work-zone fatalities, 62.18% were drivers, 21.18% passengers, 14.72% pedestrians (3,105), 1.08% bicyclists, and 0.16% other nonmotorists. The accident-level PEDS field summed to 4,019, a definitional difference of 914 from the 3,105 person-level pedestrian deaths. In 2015–2024, 48.51% of work-zone crashes occurred on Interstates or freeways and 61.77% in urban areas.

**Conclusions:** Over the 2010–2024 window, fatal work-zone crashes in the United States increased faster than all fatal crashes (slope-difference p=0.001), while the apparent decline in the construction-zone share under the all-work-zone denominator coincided with a rise in the type unknown code. Work-zone analyses should report type-unknown shares explicitly and count pedestrians from person-level fields.

**Keywords:** work zone; fatal crashes; FARS; crash coding; vulnerable road users; traffic safety epidemiology

## Introduction

Work zones are temporary roadway environments created by construction, maintenance, and utility operations. They combine narrowed lanes, lane shifts, reduced speeds, and workers and road users in close proximity, and they are one of the few roadway environments created and removed by administrative decision. In the United States, fatal work-zone crashes are reported by the National Highway Traffic Safety Administration (NHTSA) in the Fatality Analysis Reporting System (FARS). The work-zone field distinguishes construction, maintenance, utility, and work zone type unknown (codes 1 to 4), and this four-category scheme has been documented in the FARS Analytical User Guides since the 2000s. Official summaries from the National Safety Council, the U.S. Department of Transportation Intelligent Transportation Systems Joint Program Office, and the Federal Highway Administration report 763 fatal work-zone crashes and 850 work-zone deaths in 2024, a peak of 1,186 deaths in 2002 and a low of 586 deaths in 2010, and growth of about 46% in fatal work-zone crashes from 2010 to 2024 against about 20% for all fatal crashes. These figures define the current policy picture, but they do not describe how the recorded composition of work-zone crashes has changed or how their measurement has changed over time.

The research literature on work-zone crashes is dominated by state-level analyses with short observation windows. Adeel et al. (2024) analyzed 7,855 work-zone crashes in Tennessee from 2018 to 2022 and applied synthetic oversampling to severity models. Chowdhury et al. (2026) examined direct-impact work-zone crashes in Texas from 2020 to 2024 with heterogeneity and constrained discrete-choice models. Islam (2022) modeled driver injury severity in single-vehicle large-truck crashes in Florida from 2011 to 2019 and reported higher severity on rural and urban Interstate highways inside work zones than outside them. Islam (2024) distinguished geometry-related from non-geometry-related contributors in Florida single-vehicle work-zone crashes and found distinct parameter patterns for the two groups. Arditi et al. (2007) compared nighttime and daytime fatal construction-zone crashes in Illinois from 1996 to 2001. Daniel et al. (2000) analyzed fatal crashes in Georgia work zones, Khattak et al. (2002) examined work-zone presence effects on injury and non-injury crashes, Osman et al. (2018) compared passenger-car injury severity across work-zone configurations, and Shita et al. (2025) predicted injury severity of work-zone crashes along Florida freeways. Hoque et al. (2026) classified crash types across work-zone functional areas using 20,617 multi-state work-zone crash records, and McMillan et al. (2025) evaluated location-based in-cab alerts in a California naturalistic study of 228,713 vehicle visits at 4,080 work zones. Reviews by Yang et al. (2015) and Rathnasiri et al. (2024) note the dominance of single-state studies and the limits of available work-zone data. This body of work has produced detailed severity and factor models, but its findings do not establish the national burden, and state-level windows do not reveal changes in how work-zone type is recorded over a quarter century.

A smaller set of national studies uses FARS. Weng and Meng (2011) compared driver casualty risk across construction, maintenance, and utility work zones with FARS driver records and three logistic models. Das et al. (2023) mined association rules in fatal work-zone crashes from 2016 to 2020. Ullman and Scriba (2004) examined the influence of state crash report forms on work-zone crash data using FARS 1998 to 2000 and estimated that national underreporting could reach 10%, and Ullman et al. (2018) reviewed work-zone crash characteristics and countermeasures for the National Cooperative Highway Research Program. None of these studies presents a 25-year annual series, quantifies the state-level and year-level evolution of the type-unknown code, or describes the person-level composition of work-zone fatalities after correcting the accident-level non-motorist field.

Two measurement facts motivate the present analysis. First, the work-zone type codes include code 4, work zone, type unknown, which is a reporting category rather than a physical work-zone type. If the share of type-unknown records changes over time or differs across states, then type-specific trends based on the all-work-zone denominator conflate changes in work-zone activity with changes in coding practice. Second, the accident-level PEDS field counts forms submitted for persons not in motor vehicles and is not the number of pedestrian fatalities. Counting pedestrians from the person table is therefore the appropriate measurement, and the difference between the two definitions can be quantified directly.

We used the FARS National CSV files for 2000 through 2024 to address four questions. First, what is the 25-year national burden of fatal work-zone crashes and fatalities, and do the 2000–2024, 2000–2019, 2010–2024, and 2015–2024 windows give the same direction? Second, how did the four work-zone type categories evolve, and how much of the change is concentrated in state-year coding discontinuities? Third, what is the person-level composition of work-zone fatalities, and how does it differ from the accident-level PEDS field? Fourth, what are the roadway functional class, urban-rural, and lighting distributions for 2015–2024, the years in which these fields are available? This study provides a national census of 25 years, an audit of work-zone type coding, and a person-level composition corrected against the accident-level field. It is a descriptive epidemiological and measurement analysis. It does not estimate incidence rates, risk ratios, or causal effects, and it is reported according to the STROBE statement (von Elm et al. 2007).

## Methods

### Data source and study population

We analyzed the NHTSA FARS National CSV files for 2000 through 2024, downloaded from the NHTSA FARS data archive in December 2026. The archive contained 25 annual files totaling 486,160,019 bytes, and the 2025 file was not available at retrieval. Each annual archive contains the accident, vehicle, and person tables. All fatal crashes in the 25 files were retained, giving 881,056 fatal crashes and 965,736 fatalities, and the work-zone subset comprised 18,884 crashes and 21,092 fatalities. FARS is a public, de-identified data system, and the analysis used only publicly available files.

### Definitions of work-zone crashes and person-level fatalities

Work-zone status was taken from the accident table. For 2000 to 2008 the field is C_M_ZONE, and for 2009 to 2024 the field is WRK_ZONE. In both periods 0 denotes no work zone, 1 construction, 2 maintenance, 3 utility, and 4 work zone, type unknown. The FARS Analytical User Guides for 2006 and 2009 confirm this coding and the change of field name. Records with codes 1 to 4 were classified as work-zone crashes. In 2010 and 2011, 53 records (19 and 34) carried code 8, which is not one of the four defined work-zone categories (1 to 4). The Analytical User Guides for those two years could not be retrieved, so these records were treated as missing and excluded from work-zone counts, and excluding 2010–2011 was examined as a sensitivity analysis. A single-vehicle crash was defined as a crash with one vehicle form (VE_FORMS = 1).

Person-level fatalities were identified in the person table linked to work-zone crashes by the crash identifier ST_CASE. Records with injury severity fatal (INJ_SEV = 4) were counted. Person type (PER_TYP) was grouped as driver (code 1), passenger (code 2), pedestrian (code 5), bicyclist (code 6), other nonmotorist (codes 7 and 8), and other or unknown (remaining codes). The accident-level PEDS field was retained only for comparison with the person-level pedestrian count, and it was not used as an outcome.

Roadway functional class (FUNC_SYS), rural-urban location (RUR_URB), and lighting condition (LGT_COND) are available in the accident table only from 2015 onward. These three dimensions were therefore analyzed for 2015 to 2024 only and were not compared with earlier years.

### Statistical analysis

Counts and percentages describe the burden. For categorical shares, 95% confidence intervals (CIs) were Wilson intervals. Time trends were estimated in two prespecified ways. First, an ordinary least-squares regression of the natural logarithm of the annual count on year gave the annual percentage change as (exp(b) − 1) × 100, with a 95% CI from the t distribution with n − 2 degrees of freedom and the coefficient of determination R². Second, a Poisson generalized linear model with year as the only covariate was fitted, and when the Pearson dispersion exceeded 1 the standard error was multiplied by the dispersion to give a quasi-Poisson incidence rate ratio (IRR) and 95% CI. Trends were estimated for four windows: 2000–2024, 2000–2019, 2010–2024, and 2015–2024. All four windows are reported for the main series, and no window is presented alone.

Work-zone type composition was summarized for the full 25 years and for five five-year periods (2000–2004, 2005–2009, 2010–2014, 2015–2019, and 2020–2024). Differences in the person-type distribution across the 2000–2004, 2010–2014, and 2020–2024 periods were tested with a chi-square test of independence, and Cramér V quantified the strength of association. The same approach compared the work-zone distribution with the all-fatal-crash distribution for functional class, rural-urban location, and lighting in 2015–2024.

State-level coding patterns were analyzed with a state-year panel of 1,198 rows covering 51 jurisdictions (50 states and the District of Columbia), with one row for each state-year with at least one work-zone crash. The type-unknown share was defined as type 4 work-zone crashes divided by all work-zone crashes in a state-year. For 2020–2024 we summarized the distribution of this share across states with at least 20 work-zone crashes, and we quantified each state's contribution to the national increase in type-unknown crashes from 2000–2004 to 2020–2024. An adjacent-year jump was defined as two consecutive years each with at least 10 work-zone crashes and an absolute change in the type-unknown share of at least 20 percentage points. Among state-year cells with at least 10 work-zone crashes, a state fixed-effects model regressed the type-unknown share on a linear year trend and state indicators, with standard errors clustered by state. A second, two-way fixed-effects specification replaced the linear year term with year indicators and reported their joint cluster-robust Wald test. We also computed the Spearman rank correlation between state type-unknown shares in 2000–2004 and 2020–2024. Low-unknown states were defined as states with a 2020–2024 type-unknown share below 10% and at least 20 work-zone crashes in 2020–2024, and we compared them with the remaining 25 states with at least 20 work-zone crashes. We tested the 2010–2024 difference in growth between work-zone and all fatal crashes with a year-by-series interaction on pooled log counts.

The construction-zone share was computed under two denominators, all work-zone crashes and known-type work-zone crashes (types 1 to 3). Combining construction and maintenance crashes provided an additional test that does not depend on a single category.

### Sensitivity analyses, external validation, and reproducibility

Seven sets of sensitivity analyses with sixteen model specifications were prespecified and executed: excluding 2020 and 2021, excluding the 2009 transition year, excluding 2010 and 2011 (the code 8 years), excluding California, Florida, and Texas, restricting the series to the low-unknown states or to the remaining 25 states, using the known-type denominator for the construction share, and combining construction and maintenance crashes. The sensitivity results were compared with the main results for direction and magnitude.

Eleven workload totals were compared with external sources, with agreement defined after rounding to the precision reported by the source: 2024 fatal work-zone crashes and deaths, 2024 type-specific deaths, 2024 person-type deaths, 2010–2024 growth in work-zone crashes and in all fatal crashes, the 2024 Interstate and freeway share, the peak and low death years and values, the death change since 2010, and the death change since 2021. External values came from the National Safety Council Injury Facts, the U.S. Department of Transportation Intelligent Transportation Systems Joint Program Office, and the Federal Highway Administration.

The analysis plan was written before the main analysis and is retained in the project repository. The main analysis script included 57 internal assertions, and an independent verification script re-parsed the 25 original archive files without using any derived panel or intermediate result and performed 239 assertions. All computations were deterministic. Analyses used Python 3.14 with pandas, NumPy, SciPy, and statsmodels.

## Results

### Data validation and external comparison

The 25 annual files covered 2000 through 2024 without gaps. The sum of the four work-zone type categories equaled 18,884 crashes and 21,092 fatalities, and the person-level work-zone fatality count equaled 21,092. The state-year panel aggregated to the national totals in every year. All 11 external comparisons matched after rounding to the precision reported by the source: 763 fatal work-zone crashes and 850 work-zone deaths in 2024, type-specific deaths of 500, 61, 17, and 272 for construction, maintenance, utility, and unknown, person-type deaths of 523, 150, 156, 13, and 8 for drivers, passengers, pedestrians, bicyclists, and other road users, the 2010–2024 growth of 46.45% for work-zone crashes and 19.81% for all fatal crashes, a 2024 Interstate and freeway share of 45.22%, the 2002 peak of 1,186 deaths, the 2010 low of 586 deaths, the 45.05% increase in deaths since 2010, and the 11.55% decrease since 2021. The 57 assertions in the main analysis and the 239 assertions in the independent verification all passed.

### Twenty-five-year burden and trends

From 2000 to 2024, 18,884 fatal work-zone crashes and 21,092 work-zone fatalities were recorded, representing 2.14% of all fatal crashes and 2.18% of all fatalities. Work-zone crashes decreased from 914 in 2000 to 763 in 2024 (−16.52%) and work-zone fatalities decreased from 1,026 to 850 (−17.15%), while all fatal crashes changed from 37,526 to 36,297 (−3.28%) and all fatalities from 41,945 to 39,254 (−6.42%). The 2002 peak was 1,035 crashes and 1,186 deaths, and the 2010 low was 521 crashes and 586 deaths (Table 1, Figure 1A).

The direction of the trend depended on the window, and all windows are reported. For 2000–2024, the log-linear annual change was not significant for work-zone crashes (−0.758%, 95% CI −1.906 to 0.403, R² 0.074) or for work-zone fatalities (−0.877%, 95% CI −2.029 to 0.288, R² 0.096). For 2000–2019, both series declined (−2.339% and −2.432% per year), and quasi-Poisson IRRs were 0.9751 for crashes and 0.9741 for fatalities. For 2010–2024, both series increased: 521 to 763 crashes (+46.45%) and 586 to 850 fatalities (+45.05%), with annual changes of +3.753% (95% CI 2.889 to 4.624) and +3.658% (95% CI 2.806 to 4.517) and IRRs of 1.0367 and 1.0356 (Table 2). In the same 2010–2024 window, all fatal crashes increased by +2.000% per year (95% CI 1.418 to 2.586, IRR 1.0200) and all fatalities by +1.959% per year (95% CI 1.374 to 2.547, IRR 1.0196). The pooled slope-difference test for 2010–2024 gave a year-by-series interaction of 0.0170 log units per year (SE 0.0047, t=3.63, p=0.001) for crashes and 0.0165 (SE 0.0047, t=3.55, p=0.001) for fatalities. The work-zone share of fatal crashes rose from 1.72% in 2010 to 2.10% in 2024, an annual change of +1.718% (95% CI 1.090 to 2.351), and the share of fatalities rose from 1.78% to 2.17% (+1.667% per year, 95% CI 1.051 to 2.286) (Figure 1B).

Single-vehicle work-zone crashes totaled 9,304 (49.27%) over 25 years. Their share was 50.33% in 2000 and 48.23% in 2024, with a 2000–2024 share trend of −0.413% per year (95% CI −0.634 to −0.191). The 2010–2024 trend of single-vehicle crashes was +3.065% per year (95% CI 2.279 to 3.858).

### Work-zone type composition and type-unknown reporting

Over 25 years, 13,283 crashes (70.34%) were coded construction, 1,598 (8.46%) maintenance, 290 (1.54%) utility, and 3,713 (19.66%) type unknown. Fatalities followed a similar distribution: 14,932 (70.79%), 1,775 (8.42%), 317 (1.50%), and 4,068 (19.29%).

The type composition shifted substantially across five-year periods. The construction share fell from 82.89% in 2000–2004 to 56.86% in 2020–2024, while the type-unknown share rose from 6.98% to 35.34% (Table A2). At the annual level, the type-unknown share increased from 4.70% (43 crashes) in 2000 to 32.90% (251 crashes) in 2024, a log-linear annual change of +8.642% (95% CI 7.528 to 9.767, R² 0.923), and the number of type-unknown crashes rose from 43 to 251 (+483.72%) with an annual change of +7.818% (95% CI 6.488 to 9.165). Construction-zone crashes fell from 775 to 445 (−42.58%) with an annual change of −2.585% (95% CI −3.722 to −1.434), and the construction share under the all-work-zone denominator declined by 1.840% per year (95% CI −2.149 to −1.530). Maintenance crashes fell from 84 to 53 (−36.90%) and utility crashes changed from 12 to 14.

The known-type denominator changed the interpretation. Among crashes coded as construction, maintenance, or utility, the construction share was 88.98% in 2000 and 86.91% in 2024, and its 2000–2024 log-linear trend was −0.021% per year (95% CI −0.166 to 0.123, R² 0.004, p=0.762). The apparent decline in the construction share under the all-work-zone denominator therefore did not persist once type-unknown crashes were excluded (Figure 2). When construction and maintenance were combined, crashes fell from 4,341 in 2000–2004 to 2,579 in 2020–2024 and the trend was −2.594% per year (95% CI −3.647 to −1.529).

### State-level distribution and year-to-year jumps in the type-unknown share

The national increase in type-unknown crashes from 2000–2004 to 2020–2024 was 1,110 crashes (331 to 1,441), and 36 states had a positive change. Three states accounted for 50.09% of the national increase: California 222 (20.00%), Florida 209 (18.83%), and Texas 125 (11.26%). Virginia (71, 6.40%) and Oklahoma (63, 5.68%) followed, and the five largest contributors accounted for 62.16%.

In 2020–2024, among 38 states with at least 20 work-zone crashes, the median type-unknown share was 22.73% (Q1 6.79%, Q3 60.04%), ranging from 0% to 97.50% (Virginia) (Figure 3B). Twelve states had a share of at least 50% and nine of at least 80%, whereas 13 states had a share below 10%. The highest shares were Virginia 97.50%, Ohio 94.79%, Maryland 93.02%, Florida 90.34%, Arkansas 89.71%, South Carolina 87.23%, Wisconsin 84.91%, Nevada 84.31%, and Nebraska 83.33%. The 13 low-unknown states were Alabama, Colorado, Iowa, Illinois, Indiana, Kansas, Kentucky, North Carolina, New Jersey, New Mexico, Oregon, Pennsylvania, and Washington.

There were 48 adjacent-year jumps of at least 20 percentage points in 18 states. The largest were Arkansas in 2014 (0% to 72.73%), Virginia in 2014 (38.46% to 100%), Georgia in 2024 (26.32% to 81.25%), Michigan in 2019 (66.67% to 12.50%), Wisconsin in 2005 (61.90% to 10.00%), Ohio in 2020 (38.89% to 88.89%), and Missouri in 2022 (14.29% to 62.50%). In the state fixed-effects model with a linear year trend (529 state-year cells, 37 states), the estimated annual change in the type-unknown share was +1.540 percentage points per year (95% CI 0.878 to 2.202, R² 0.6156). When the linear year term was replaced by year indicators in a two-way fixed-effects model, the year indicators were jointly significant (F(24, 36)=2.44, p=0.007, R² 0.626). The Spearman correlation between state shares in 2000–2004 and 2020–2024 was 0.517 (p=0.0009, n=38).

The 13 low-unknown states recorded 1,109 work-zone crashes in 2000–2004 and 866 in 2020–2024 (−21.91%), with construction crashes falling from 934 to 705 (−24.52%) and the type-unknown share rising from 2.98% to 4.62%. The remaining 25 states recorded 3,475 and 3,096 crashes (−10.91%), with construction crashes falling from 2,896 to 1,556 (−46.27%) and the type-unknown share rising from 8.03% to 43.73%. In the 2010–2024 window, work-zone crashes rose from 123 to 172 in the 13 low-unknown states (+3.661% per year, 95% CI 2.360 to 4.977, R² 0.7445) and from 376 to 574 in the remaining 25 states (+3.869% per year, 95% CI 2.864 to 4.883, R² 0.8455).

### Person-level composition and vulnerable road users

Among 21,092 work-zone fatalities over 25 years, drivers accounted for 13,116 (62.18%, 95% CI 61.53 to 62.84), passengers 4,467 (21.18%, 95% CI 20.63 to 21.74), pedestrians 3,105 (14.72%, 95% CI 14.25 to 15.21), bicyclists 227 (1.08%, 95% CI 0.95 to 1.22), other nonmotorists 33 (0.16%, 95% CI 0.11 to 0.22), and other or unknown persons 144 (0.68%, 95% CI 0.58 to 0.80). In 2024, among 850 fatalities, 523 were drivers (61.53%), 150 passengers (17.65%), 156 pedestrians (18.35%), 13 bicyclists (1.53%), and 8 other persons.

The composition changed across the 2000–2004, 2010–2014, and 2020–2024 periods (chi-square 162.46, df 10, p=1.0e−29, Cramér V 0.0794). The driver share rose from 60.78% to 63.24%, the passenger share fell from 25.73% to 17.09%, and the pedestrian share rose from 11.91% to 17.72% (Table A3, Figure 3A). Pedestrian deaths increased with a log-linear annual change of +0.907% (95% CI −0.182 to 2.009, p=0.099) and a quasi-Poisson IRR of 1.010 (95% CI 1.000 to 1.020, p=0.051), a direction of increase that did not reach conventional significance.

The accident-level PEDS field summed to 4,019 over 25 years, a difference of 914 from the 3,105 person-level pedestrian deaths, and in 2024 it was 192 against 156, a difference of 36. PEDS counts nonmotorist forms submitted for persons not in motor vehicles rather than deaths, so the gap is a difference in counting unit.

### Roadway functional class, urbanization, and lighting, 2015–2024

For 2015–2024, the last ten years with these fields, 7,578 work-zone crashes were compared with 358,460 all-fatal-crash records. The distributions differed for functional class (chi-square 5,808.44, df 9, p<0.001), rural-urban location (chi-square 79.78, df 4, p=1.9e−16), and lighting (chi-square 57.52, df 8, p=1.4e−9).

Work-zone crashes were concentrated on high-class roads. Interstates accounted for 3,001 crashes (39.60%) and other freeways and expressways for 675 (8.91%), giving 3,676 crashes (48.51%) on Interstates or freeways, against 16.91% of all fatal crashes. Other principal arterials contributed 2,040 (26.92%), minor arterials 1,049 (13.84%), major collectors 517 (6.82%), and local roads 220 (2.90%) (Table A7). In 2024, 345 work-zone crashes (45.22%) occurred on Interstates or freeways.

Urban areas accounted for 4,681 work-zone crashes (61.77%, 95% CI 60.67 to 62.86) and rural areas for 2,887 (38.10%, 95% CI 37.01 to 39.20). The remaining 10 crashes were 8 on trafficways not in the state inventory (0.11%), 1 not reported (0.01%), and 1 unknown (0.01%), so the five categories sum to 7,578 (Table A7). Among all fatal crashes the shares were 57.02% urban and 42.56% rural. In 2024, 471 work-zone crashes (61.73%) were urban and 290 (38.01%) rural, with 1 not reported and 1 unknown.

For lighting, 3,698 work-zone crashes (48.80%) occurred in daylight, 2,121 (27.99%) in darkness without lighting, and 1,394 (18.40%) in darkness with lighting, with dawn 148 (1.95%), dusk 129 (1.70%), and dark with unknown lighting 45 (0.59%). All fatal crashes occurred 46.14% in daylight, 27.30% in unlit darkness, and 20.71% in lit darkness. In 2024, 351 work-zone crashes (46.00%) occurred in daylight and 412 (54.00%) in non-daylight conditions.

### Sensitivity analyses

The direction of the main findings was stable across the seven sets of sensitivity analyses (Table A6). Excluding 2020–2021, the 2000–2024 work-zone crash trend was −1.046% per year (95% CI −2.271 to 0.195) and the 2010–2024 trend was +3.506% (95% CI 2.657 to 4.363). Excluding 2009 gave −0.819% per year for 2000–2024 crashes and −0.930% for fatalities. Excluding 2010–2011, the 2000–2024 work-zone crash trend was −0.847% per year (95% CI −1.870 to 0.186) and the 2010–2024 trend was +3.638% (95% CI 2.463 to 4.827), fatalities changed by −0.966% per year (95% CI −1.991 to 0.071) and +3.552% (95% CI 2.396 to 4.721), and the type-unknown share trend was +8.673% per year (95% CI 7.546 to 9.813). Excluding California, Florida, and Texas, the 2000–2024 state-summed trend was −1.261% per year (95% CI −2.390 to −0.119) and the 2010–2024 trend was +3.200% (95% CI 2.334 to 4.073). Among the 13 low-unknown states, work-zone crashes fell by 1.325% per year (95% CI −2.570 to −0.065) and construction crashes by 1.492% per year (95% CI −2.862 to −0.102) over 2000–2024, while the 2010–2024 trend was +3.661% per year (95% CI 2.360 to 4.977) in these states and +3.869% (95% CI 2.864 to 4.883) in the remaining 25 states. The known-type construction share trend was −0.021% per year (p=0.762), and the combined construction and maintenance trend was −2.594% per year (95% CI −3.647 to −1.529).

## Discussion

### Principal findings

This 25-year census of FARS recorded 18,884 fatal work-zone crashes and 21,092 work-zone fatalities in the United States from 2000 through 2024. The full-period trend was flat, but the result depended on the window: both crashes and fatalities declined over 2000–2019 and rose over 2010–2024 at about 3.7% to 3.8% per year, faster than the 2.0% annual growth of all fatal crashes and all fatalities (slope difference p=0.001). Three additional results organize the paper. The share of work-zone crashes coded type unknown rose from 4.70% to 32.90%, with 48 state-year jumps of at least 20 percentage points in 18 states and a state fixed-effects model with a linear year trend estimating 1.54 percentage points per year. Among crashes with a known work-zone type, the construction share was essentially stable at 88.98% in 2000 and 86.91% in 2024. Person-level counting gave 3,105 pedestrian deaths, or 14.72% of work-zone fatalities, a difference of 914 from the 4,019 produced by summing the accident-level PEDS field.

### Work-zone type coding as a measurement problem

The contrast between the all-work-zone denominator and the known-type denominator is the central measurement result. Under the all-work-zone denominator, the construction share fell from 84.79% to 58.32% over 25 years, a change that could be read as a real shift toward maintenance and utility work or as a decline in construction-zone risk. Under the known-type denominator, that decline essentially disappeared (−0.021% per year, p=0.762), and the increase in type-unknown crashes absorbed most of the difference. The state-level results point in the same direction. Type-unknown shares in 2020–2024 ranged from 0% to 97.50%, 12 states had shares of at least 50%, and 48 state-year jumps of at least 20 percentage points occurred in 18 states, including several abrupt reversals such as Texas falling from 40.00% in 2021 to 1.08% in 2022. Such patterns are difficult to reconcile with abrupt national changes in actual work-zone activity, and they are consistent with changes in how crashes are recorded or coded. Ullman and Scriba (2004) showed with 1998–2000 FARS data that state crash report forms influence work-zone crash data and that national underreporting could reach 10%. The present results concern the type-unknown category rather than underreporting: state report form design may shape both how work-zone crashes are captured and how their type is coded, and the two mechanisms should not be conflated.

Two interpretations are possible for the rise in the type-unknown share, and the present data cannot separate them. The first is a change in state crash report forms or in coding practice, which would reclassify crashes that were previously coded as construction, maintenance, or utility. The second is a change in the composition of work-zone activity itself, for example a larger share of work zones that do not fit the three named types. Several descriptive facts favor the first interpretation as the main contributor: the size of several state-year jumps exceeds what plausible annual changes in work-zone activity could produce, the largest shares in 2020–2024 are concentrated in a handful of states, the known-type construction share is stable, and the low-unknown states show a smaller rise (2.98% to 4.62%) than the remaining states (8.03% to 43.73%). The FARS Analytical User Guides for 2006 and 2009 were available and confirm the four-category coding, but state crash report forms and the 2010–2011 guides were not obtained for this analysis, so we treat the coding interpretation as a hypothesis for follow-up rather than a demonstrated mechanism. Ullman and Scriba's (2004) finding that form design matters identifies the documents needed to test it.

This measurement issue changes how the national trend should be read. The 2010–2024 increase in fatal work-zone crashes is robust to excluding the pandemic years, the 2009 transition year, the code 8 years, and the three largest states, and it appears in both the 13 low-unknown states (+3.661% per year) and the remaining 25 states (+3.869% per year). The increase in total work-zone crashes and deaths is therefore not an artifact of coding. What is affected by coding is the type-specific composition and the share of crashes assigned to construction, maintenance, or utility. Reporting that construction-zone crashes fell by 42.58% from 2000 to 2024 without noting that the type-unknown share rose from 4.70% to 32.90% would misstate what FARS measures.

### Vulnerable road users and the roadway environment

Person-level counting changes the picture of who dies in work-zone crashes. Pedestrians accounted for 3,105 deaths (14.72%) over 25 years and 156 of 850 deaths (18.35%) in 2024. The pedestrian share of work-zone fatalities rose from 11.91% in 2000–2004 to 17.72% in 2020–2024, while the passenger share fell from 25.73% to 17.09%, and the driver share stayed near 62%. The pedestrian trend was positive in both models but did not reach conventional significance (log-linear p=0.099, quasi-Poisson p=0.051), so the direction is reported without a claim of a statistically established increase. The gap between the accident-level PEDS field and person-level counting (4,019 vs 3,105, a difference of 914 over 25 years, and 192 vs 156 in 2024) is large enough that the choice of field determines the reported pedestrian burden, and because the two fields count different units the gap should be read as a definitional difference rather than an error. FARS analyses of pedestrian fatalities have documented the scale and risk profile of this population, including 33,375 pedestrian deaths in 2016–2020 with 74.0% tested for alcohol and 40.9% positive (Thomas et al. 2023), and a Texas analysis of 78,497 pedestrian crashes showing more severe outcomes at night without overhead lighting (Rahman et al. 2022). The present results add the work-zone context: pedestrians are the third largest group among work-zone fatalities, and their share has increased.

The roadway profile of fatal work-zone crashes in 2015–2024 differed from all fatal crashes. Almost half (48.51%) occurred on Interstates or freeways, against 16.91% of all fatal crashes, and 61.77% were urban. A little over one quarter (27.99%) occurred in darkness without lighting. These distributions describe where work-zone deaths occur. They do not estimate risk per mile or per work zone, because FARS has no exposure denominator. The concentration on high-speed, high-volume roads is nonetheless consistent with state-level severity findings. Islam (2022) reported higher driver injury severity on rural and urban Interstate highways inside work zones than outside them among single-vehicle large-truck crashes in Florida, and Islam (2024) found distinct parameter patterns for geometry-related and non-geometry-related work-zone crashes. Hoque et al. (2026) used 20,617 multi-state work-zone records to show that crash types vary across work-zone functional areas. Countermeasures that address speed and lane geometry on high-speed roads are therefore relevant to the places where the national deaths concentrate.

### Implications for monitoring, reporting, and policy

The results imply three practical steps. First, work-zone safety monitoring should report the type-unknown share next to type-specific counts. A construction-zone trend computed with the all-work-zone denominator mixes real change with coding change, and the present data show that this mixture can reverse the apparent direction of the construction share. States or years with a high type-unknown share should be flagged in trend tables, and comparisons across states should use the known-type denominator or restrict to coding-stable states. Second, the FARS work-zone type field and state crash report forms deserve documentation of coding changes. The 48 state-year jumps located here identify where such documentation would be most informative. Third, pedestrian deaths in work zones should be counted from person-level records. Accident-level non-motorist fields such as PEDS were not designed for that purpose, and summing PEDS yields 4,019 against 3,105 person-level pedestrian deaths, 29.4% higher because the units differ.

The trend results also carry a monitoring message. Official summaries highlight the 2010–2024 increase, and our results confirm it. The earlier 2000–2019 decline is equally real in these data, and a presentation that either omits the 2000–2024 flat trend or omits the pre-2010 decline would be incomplete. Both windows belong in reporting. The 2010 low of 521 crashes and 586 deaths and the 2024 values of 763 crashes and 850 deaths are useful reference points, and the 2024 death toll remains 28.3% below the 2002 peak of 1,186.

### Comparison with prior literature

Prior national FARS studies asked different questions. Weng and Meng (2011) compared driver casualty risk across three work-zone types, and Das et al. (2023) mined factors in 2016–2020 work-zone crashes. Neither addressed the 25-year burden or the type-unknown category. State-level studies from Tennessee (Adeel et al. 2024), Texas (Chowdhury et al. 2026), Florida (Islam 2022, 2024, Shita et al. 2025), Illinois (Arditi et al. 2007), and Georgia (Daniel et al. 2000) modeled severity or contributing factors within a single state and a limited window. The national distributions reported here do not replace those models. They provide the population-level context and a measurement audit that those studies assume when they select work-zone crashes by type or by state report codes. The 20,617-record multi-state classification work of Hoque et al. (2026) and the 228,713-visit California naturalistic evaluation of in-cab alerts by McMillan et al. (2025) illustrate two directions for the next step: better classification of crash context across work-zone areas, and low-cost in-vehicle interventions that produced small but measurable speed reductions within 10 seconds of an alert. The present results identify where those interventions matter most: high-speed Interstate and freeway work zones, urban work zones, and dark unlit segments.

Data-source choice also matters for national counting. Viano (2025) reported that NASS-CDS national estimates of fatalities do not match the FARS census, which supports using the FARS census for national totals. Viano (2026) documented persistent state differences in traffic fatality trends from 1970 to 2024, with the highest-ratio states increasing by 22.9±38.6% and the lowest-ratio states decreasing by 60.0±7.9%. Our state-level type-unknown shares show a similar persistence (Spearman rho 0.517 between 2000–2004 and 2020–2024) and caution against interpreting pooled state comparisons without checking state reporting practices.

### Limitations

This analysis has several limitations. First, FARS includes only crashes that result in death and contains no exposure denominator such as vehicle miles traveled, work-zone length, or construction duration. It therefore cannot estimate incidence rates, risk per work zone, or risk ratios, and the counts describe burden only. Second, work-zone type unknown is a FARS code, not an observed physical work-zone type. The state and year patterns are consistent with coding changes, but state crash report forms, the 2010–2011 analytical guides, and state-level reporting guidance were not obtained, so attribution to specific reporting changes is not possible. Third, the data do not identify whether a person killed in a work-zone crash was a worker or a passing road user. Pedestrian deaths are therefore reported as deaths of vulnerable road users and cannot be labeled worker deaths. Fourth, functional class, rural-urban location, and lighting are available only from 2015 onward, so these distributions cover the last ten years and cannot be compared with 2000–2014. Fifth, 53 records with code 8 in 2010 and 2011 were treated as missing because code 8 is not one of the four defined work-zone categories and the 2010–2011 guides could not be retrieved. Excluding 2010–2011 left the 2010–2024 trend essentially unchanged (+3.638% per year). Sixth, the PEDS comparison quantifies a difference in counting unit, and the person-level count depends on the completeness of the person table, which was verified against the accident-level fatality total. Seventh, the 2024 FARS file may receive minor revisions from NHTSA. Eighth, the analysis is descriptive. The associations among window, state, and composition are not causal effects, and residual differences in reporting practice across states remain a source of confounding for any comparison of type-specific counts. Finally, the study does not link work-zone characteristics such as lane closures or enforcement to outcomes, and it leaves those mechanisms to designs with exposure data.

### Conclusions

In the 25 years from 2000 through 2024, 18,884 fatal work-zone crashes killed 21,092 people in the United States. The 2000–2024 trend was flat, with a decline over the 2000–2019 window and growth of about 3.7% to 3.8% per year over the 2010–2024 window, faster than all fatal crashes (slope-difference p=0.001). The recorded work-zone type composition shifted sharply toward the type unknown code, which rose from 4.70% to 32.90% and coincided with most of the apparent decline in the construction-zone share under the all-work-zone denominator. Person-level counting recorded 3,105 pedestrian deaths, 14.72% of work-zone fatalities, 914 fewer than the 4,019 summed from the accident-level PEDS field, a difference in counting unit. Work-zone monitoring should report type-unknown shares explicitly, compare types with a known-type denominator or coding-stable states, and count vulnerable road users from person-level records.

## Acknowledgments

**Funding:** This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors.

**Disclosure statement:** The author declares no competing interests.

**Use of generative AI:** Generative AI tools were used to assist with code drafting and language editing. The author designed the analysis, verified the data processing and statistical output, and takes full responsibility for the content.

## Data availability statement

The FARS data are publicly available from the National Highway Traffic Safety Administration FARS data archive (https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars). The derived national, state-year, person-type, and roadway aggregate tables, the analysis and verification scripts, the analysis plan, and the figure source data are available in the public project repository: https://github.com/wangchengxuanjunhui/fars-work-zone-fatal-crashes. No individual-level or micro-level FARS records are redistributed.

## References

Adeel M, Khattak AJ, Mishra S, Thapa D. 2024. Enhancing work zone crash severity analysis: The role of synthetic minority oversampling technique in balancing minority categories. Accid Anal Prev. 208:107794. doi: 10.1016/j.aap.2024.107794. PMID: 39341131.

Arditi D, Lee D-E, Polat G. 2007. Fatal accidents in nighttime vs. daytime highway construction work zones. J Safety Res. 38(4):399-405. doi: 10.1016/j.jsr.2007.04.001. PMID: 17884426.

Chowdhury TI, Starewich M, Barua S, Tusti AG, Das S. 2026. Impact assessment of contributing factors in direct-impact work zone crashes using heterogeneity and constrained-based discrete choice models. Accid Anal Prev. 231:108485. doi: 10.1016/j.aap.2026.108485. PMID: 41806800.

Daniel J, Dixon K, Jared D. 2000. Analysis of fatal crashes in Georgia work zones. Transp Res Rec. 1715(1):18-23. doi: 10.3141/1715-03.

Das S, Dutta A, Tamakloe R, Khan MN. 2023. Analyzing the time-varying patterns of contributing factors in work zone-related crashes. J Transp Saf Secur. 16(6):655-682. doi: 10.1080/19439962.2023.2246020.

Hoque MN, Bhattacharjee K, Nnaji C. 2026. Mapping crash types across work zone functional areas: A context-aware predictive framework. Traffic Inj Prev. Published online Aug 21:1-9. doi: 10.1080/15389588.2026.2716367. PMID: 42628108.

Islam M. 2022. An empirical analysis of driver injury severities in work-zone and non-work-zone crashes involving single-vehicle large trucks. Traffic Inj Prev. 23(7):398-403. doi: 10.1080/15389588.2022.2101643. PMID: 35896030.

Islam M. 2024. Assessing the effects of geometry and non-geometry related factors in work-zone crashes. Traffic Inj Prev. 25(3):492-498. doi: 10.1080/15389588.2024.2321914. PMID: 38441943.

Khattak AJ, Khattak AJ, Council FM. 2002. Effects of work zone presence on injury and non-injury crashes. Accid Anal Prev. 34(1):19-29. doi: 10.1016/S0001-4575(00)00099-3. PMID: 11789572.

McMillan J, Hill L, Moran RJ, Garfein RS, Hacker S. 2025. Real-time driver alerts to improve CMV safety in California work zones: a naturalistic study. Traffic Inj Prev. 26(sup1):S67-S76. doi: 10.1080/15389588.2025.2547950. PMID: 40952835.

Osman M, Paleti R, Mishra S. 2018. Analysis of passenger-car crash injury severity in different work zone configurations. Accid Anal Prev. 111:161-172. doi: 10.1016/j.aap.2017.11.026. PMID: 29207311.

Rahman M, Kockelman KM, Perrine KA. 2022. Investigating risk factors associated with pedestrian crash occurrence and injury severity in Texas. Traffic Inj Prev. 23(5):283-289. doi: 10.1080/15389588.2022.2059474. PMID: 35584352.

Rathnasiri N, De Silva N, Wijesundara J. 2024. State of the art in work zone safety: A systematic review. Int J Transp Sci Technol. 13:14-28. doi: 10.1016/j.ijtst.2023.11.006.

Shita H, Nayem HM, Alluri P. 2025. Predicting injury severity of work zone crashes along Florida freeways. Transp Res Rec. 2680(1):550-567. doi: 10.1177/03611981251357938.

Thomas M, Tillman P, Riemann BL. 2023. Blood alcohol concentration as a measure of risk among pedestrian fatalities in the U.S., 2016–2020. Traffic Inj Prev. 24(7):513-520. doi: 10.1080/15389588.2023.2229469. PMID: 37459210.

Ullman GL, Pratt M, Fontaine MD, Porter RJ, Medina J. 2018. Analysis of work zone crash characteristics and countermeasures. Washington (DC): National Academies Press. NCHRP Web-Only Document 240. doi: 10.17226/25006.

Ullman GL, Scriba TA. 2004. Revisiting the influence of crash report forms on work zone crash data. Transp Res Rec. 1897(1):180-182. doi: 10.3141/1897-23.

Viano DC. 2025. NASS-CDS national estimates of fatalities do not match FARS census. Traffic Inj Prev. 26(7):794-797. doi: 10.1080/15389588.2025.2451575. PMID: 40036299.

Viano DC. 2026. Traffic fatalities in 50 U.S. states and District of Columbia from 1970–2024. Traffic Inj Prev. Published online Sep 23:1-17. doi: 10.1080/15389588.2026.2727003. PMID: 42776628.

von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. 2007. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 370(9596):1453-1457. doi: 10.1016/S0140-6736(07)61602-X. PMID: 17941714.

Weng J, Meng Q. 2011. Analysis of driver casualty risk for different work zone types. Accid Anal Prev. 43(5):1811-1817. doi: 10.1016/j.aap.2011.04.016. PMID: 21658509.

Yang H, Ozbay K, Ozturk O, Xie K. 2015. Work zone safety analysis and modeling: A state-of-the-art review. Traffic Inj Prev. 16(4):387-396. doi: 10.1080/15389588.2014.948615. PMID: 25133956.

## Tables

### Table 1. National work-zone fatal crashes and fatalities, selected years, 2000–2024

| Year | Work-zone crashes | Work-zone fatalities | Share of all fatal crashes, % | Single-vehicle crashes, % | Type unknown, % |
|---:|---:|---:|---:|---:|---:|
| 2000 | 914 | 1,026 | 2.44 | 50.33 | 4.70 |
| 2002 | 1,035 | 1,186 | 2.69 | 53.72 | 5.51 |
| 2005 | 937 | 1,058 | 2.39 | 49.31 | 8.96 |
| 2010 | 521 | 586 | 1.72 | 50.67 | 15.16 |
| 2015 | 657 | 717 | 2.02 | 46.88 | 19.63 |
| 2019 | 765 | 845 | 2.28 | 47.06 | 36.08 |
| 2020 | 780 | 863 | 2.17 | 51.79 | 36.92 |
| 2021 | 878 | 961 | 2.21 | 45.67 | 41.69 |
| 2024 | 763 | 850 | 2.10 | 48.23 | 32.90 |

Note: Work-zone crashes were identified by C_M_ZONE (2000–2008) and WRK_ZONE (2009–2024) codes 1–4. Single-vehicle crashes were crashes with one vehicle form (VE_FORMS = 1). Type unknown is code 4. The full 25-year series is given in Table A1.

### Table 2. Annual trends in work-zone fatal crashes and fatalities, 2000–2024

| Series | Years | Annual change, % (95% CI) | R² | Quasi-Poisson IRR (95% CI) |
|---|---|---:|---:|---:|
| Work-zone crashes | 2000–2024 | −0.758 (−1.906 to 0.403) | 0.074 | 0.9912 (0.9809 to 1.0016) |
| Work-zone crashes | 2000–2019 | −2.339 (−3.756 to −0.901) | 0.391 | 0.9751 (0.9625 to 0.9879) |
| Work-zone crashes | 2010–2024 | 3.753 (2.889 to 4.624) | 0.875 | 1.0367 (1.0285 to 1.0449) |
| Work-zone crashes | 2015–2024 | 2.554 (0.900 to 4.235) | 0.615 | 1.0252 (1.0108 to 1.0398) |
| Work-zone fatalities | 2000–2024 | −0.877 (−2.029 to 0.288) | 0.096 | 0.9898 (0.9795 to 1.0003) |
| Work-zone fatalities | 2000–2019 | −2.432 (−3.876 to −0.967) | 0.401 | 0.9741 (0.9613 to 0.9871) |
| Work-zone fatalities | 2010–2024 | 3.658 (2.806 to 4.517) | 0.872 | 1.0356 (1.0276 to 1.0437) |
| Work-zone fatalities | 2015–2024 | 2.358 (0.847 to 3.892) | 0.620 | 1.0231 (1.0100 to 1.0364) |

Note: Annual change is from an ordinary least-squares regression of the natural logarithm of the annual count on year, expressed as (exp(b) − 1) × 100. The quasi-Poisson IRR comes from a Poisson generalized linear model of the annual count on year with dispersion-adjusted standard errors and no offset, so it is a count ratio rather than an exposure-adjusted incidence rate ratio. CI, confidence interval. IRR, incidence rate ratio. Trends for comparison series are given in Table A5.

## Figure captions

**Figure 1.** National work-zone fatal crashes and fatalities, 2000–2024. (A) Annual counts of fatal work-zone crashes and work-zone fatalities. (B) Work-zone crashes as a percentage of all fatal crashes and the percentage of work-zone crashes coded type unknown. The light band marks 2010–2024.

**Figure 2.** Work-zone type composition and type-unknown share, 2000–2024. (A) Five-year shares of work-zone crashes coded construction, maintenance, utility, and type unknown. (B) Construction-zone share under the all-work-zone denominator and under the known-type denominator (types 1–3), with the type-unknown share.

**Figure 3.** Person-level composition of work-zone fatalities and state-level type-unknown share. (A) Share of work-zone fatalities by person type in 2000–2004, 2010–2014, and 2020–2024. (B) Distribution of the type-unknown share across 38 states with at least 20 work-zone crashes in 2020–2024.

(Figure files and source data: Figure1.tif, Figure2.tif, Figure3.tif at 600 dpi with source CSVs and figure_sources.json are deposited in the project repository. Captions are final.)

## Appendix

Appendix Tables A1–A7 are provided in the separate file Appendix_en_v5_TrafficInjuryPrevention.md.
