# 本刊自引检索与核验 · Traffic Injury Prevention（阶段3-B-工作区致命事故）

> 日期：2026-12-27 ｜ 目标刊：Traffic Injury Prevention（Taylor & Francis，ISSN 1538-9588，eISSN 1538-957X）｜ 规则依据：`质量标准.md` 第三、五、七、九节，`00_运行手册.md` 第十节，`目标刊推荐.md` 第四节第 9 项。
> 结论：检索并逐条核验 Traffic Injury Prevention 自身文章 8 条（2022–2026 年），`reference_verify` 8/8 VERIFIED，`retraction_check` 8/8 clear，`paper_get` 8/8 命中该刊。拟正文实质引用 8 条，其中核心 6 条（必引）与补强 2 条（按词数决定），满足本刊自引至少 3 条并留有余量。

## 一、检索执行记录

- 检索时间：2026-12-27。
- 检索通道：`paper_search` 聚合 Crossref 与 PubMed，共 5 组检索式，返回 72 条记录。逐条读取题名与摘要初筛后，Traffic Injury Prevention 自身文章去重 46 条，其中 2021–2026 年 39 条，再按近 5 年与主题直接相关两条口径筛出候选 8 条。
- 逐条核验：Crossref REST API 取卷期页与作者，`paper_get` 取摘要与 PMID，`reference_verify` 逐条验真，`retraction_check` 逐条查撤稿与更正通知，`paper_cite` 从 DOI 注册库生成 BibTeX，`academic_cite` 生成 APA（2 条成功，其余 6 条触发 429 限流，改用 `paper_cite` 与 `reference_verify` 双通道）。

| 组 | 检索式 | 来源 | 年份限定 | 返回 |
|---|---|---|---|---:|
| 1 | work zone fatal crashes traffic injury prevention United States | Crossref + PubMed | 无 | 15 |
| 2 | pedestrian fatalities United States FARS Traffic Injury Prevention | Crossref + PubMed | 2020 起 | 15 |
| 3 | work zone crashes fatalities characteristics Traffic Injury Prevention 2021 2022 2023 2024 2025 | Crossref | 2020 起 | 12 |
| 4 | "work zone" fatal crash FARS United States 2025 | Crossref | 2020 起 | 15，无该刊命中 |
| 5 | "Traffic Injury Prevention" construction zone lane closure crash severity | Crossref | 2020 起 | 15 |

- 检索缺口：OpenAlex 限流（retry after 16460 秒），Semantic Scholar 在首组检索中限流，Google Scholar 未查询，理由是 Crossref 为 Taylor & Francis 的 DOI 注册库，覆盖该刊全部 DOI，PubMed 交叉复核已足够。8 条均按摘要与 Crossref 元数据核对主题，未做全文精读，正文只引用摘要中明确报告的事实，不引申未报告内容。

## 二、8 条候选逐条核验

| 编号 | BibTeX 键 | 作者与年份 | 题名（原文） | 卷（期）：页 / 上线日期 | DOI | PMID | 核验 |
|---:|---|---|---|---|---|---|---|
| 1 | Islam_2022 | Islam, M. (2022) | An empirical analysis of driver injury severities in work-zone and non-work-zone crashes involving single-vehicle large trucks | 23(7): 398–403 / 2022-07-27 | 10.1080/15389588.2022.2101643 | 35896030 | VERIFIED / clear |
| 2 | Islam_2024 | Islam, M. (2024) | Assessing the effects of geometry and non-geometry related factors in work-zone crashes | 25(3): 492–498 / 2024-03-05 | 10.1080/15389588.2024.2321914 | 38441943 | VERIFIED / clear |
| 3 | Hoque_2026 | Hoque, M. N., Bhattacharjee, K., & Nnaji, C. (2026) | Mapping crash types across work zone functional areas: A context-aware predictive framework | online first, 1–9 / 2026-08-21 | 10.1080/15389588.2026.2716367 | 42628108 | VERIFIED / clear |
| 4 | McMillan_2025 | McMillan, J., Hill, L., Moran, R. J., Garfein, R. S., & Hacker, S. (2025) | Real-time driver alerts to improve CMV safety in California work zones: a naturalistic study | 26(sup1) / 2025-09-15 | 10.1080/15389588.2025.2547950 | 40952835 | VERIFIED / clear |
| 5 | Thomas_2023 | Thomas, M., Tillman, P., & Riemann, B. L. (2023) | Blood alcohol concentration as a measure of risk among pedestrian fatalities in the U.S., 2016–2020 | 24(7): 513–520 / 2023-07-17 | 10.1080/15389588.2023.2229469 | 37459210 | VERIFIED / clear |
| 6 | Rahman_2022 | Rahman, M., Kockelman, K. M., & Perrine, K. A. (2022) | Investigating risk factors associated with pedestrian crash occurrence and injury severity in Texas | 23(5): 283–289 / 2022-05-18 | 10.1080/15389588.2022.2059474 | 35584352 | VERIFIED / clear |
| 7 | Viano_2025 | Viano, D. C. (2025) | NASS-CDS national estimates of fatalities do not match FARS census | 26(7): 794–797 / 2025-03-04 | 10.1080/15389588.2025.2451575 | 40036299 | VERIFIED / clear |
| 8 | Viano_2026 | Viano, D. C. (2026) | Traffic fatalities in 50 U.S. States and District of Columbia from 1970–2024 | online first, 1–17 / 2026-09-23 | 10.1080/15389588.2026.2727003 | 42776628 | VERIFIED / clear |

各条摘要要点（正文引用只写这些事实）：

1. Islam 2022：佛罗里达 2011–2019 年工作区与非工作区单车大型卡车事故，随机参数 logit 模型。工作区内农村州际高速与城市州际高速的驾驶员伤害严重度概率分别约为非工作区的 14 倍与 6 倍，车速低于限速 10 英里/时对应严重概率比非工作区低 1.3 倍。
2. Islam 2024：佛罗里达单车工作区事故，随机参数 logit 模型，比较几何因素与非几何因素（以人的因素为主）两类事故，两类参数模式显著不同。
3. Hoque 2026：多州 20,617 条工作区事故记录，按工作区四个功能分区建立分段多项 logit 分类器，区分追尾、侧擦、驶出道路、正面/迎面与翻覆五类事故，总体准确率 0.74–0.77。
4. McMillan 2025：加州 9 县 4,080 个工作区，2024 年 4 月 1 日至 12 月 23 日共 228,713 车次。收到车内提醒的车辆在提醒后 10 秒内、原车速高于 55 英里/时组比对照组多减速最多 0.5 英里/时（p=0.02），减速幅度大约 30%。
5. Thomas 2023：FARS 2016–2020 年 33,375 名行人死亡，保留分析 25,077 例（75.1%），74.0% 检测酒精，40.9% 呈阳性。
6. Rahman 2022：得克萨斯 2010–2019 年 78,497 起行人事故，负二项与异方差有序 probit 模型。限速越高事故频次越低但死亡更多，夜间无路灯与当事人饮酒时伤害更严重。
7. Viano 2025：NASS-CDS 全国死亡估计与 FARS 普查不一致（OpenAlex 记为 editorial，Crossref 记为 journal-article，正文按文章引用，不标注文章类型）。
8. Viano 2026：1970–2024 年美国 50 州与哥伦比亚特区 FARS 死亡趋势，按 2024 年与 1970 年死亡数比率分高、中、低三组，高比率组比 1970 年增加 22.9±38.6%，低比率组下降 60.0±7.9%。

## 三、正文实质引用方案

规则要求本刊文章在正文实质引用，不得只在参考文献表硬凑。8 条均给出拟引用章节、草稿句与对应本文结果的对话位置。核心 6 条为 1、2、3、4、5、7，补强 2 条为 6、8。

| 编号 | 拟引用章节 | 对应本文结果或论述位置 |
|---:|---|---|
| 1 | Introduction | 州级严重度建模与本文全国 25 年普查互补，引出全国层面空白 |
| 2 | Introduction | 州级几何因素研究与本文类型编码审计互补，不重复严重度建模 |
| 3 | Introduction | 近期工作区研究转向分段预测，本文做全国负担与测量审计 |
| 4 | Discussion | 对照本文 2015–2024 年工作区事故 48.51% 位于州际与高速、61.77% 位于城市，讨论干预方向 |
| 5 | Discussion | 对照本文行人死亡占 14.72%、2024 年占 18.35%，讨论行人负担与行为危险因素 |
| 6 | Discussion | 对照本文 2015–2024 年 27.99% 工作区事故在黑暗无照明条件下，讨论行人道路环境风险 |
| 7 | Discussion | 对应本文用 person 表逐人校正行人字段（`PEDS` 4,019 对比实际 3,105）与外部 11 项核对 |
| 8 | Discussion | 对照 2020–2024 年州层类型未知份额中位数 22.73%、最高 97.50%、48 个州年断点，讨论州际异质性 |

拟写英文句草稿（写稿时按上下文微调，数字不得改）：

1. "State-level studies have modeled injury severity within work zones, including a Florida analysis of single-vehicle large-truck crashes from 2011 to 2019 that reported higher driver injury severity on rural and urban Interstate highways inside work zones than outside them (Islam, 2022)."
2. "A related Florida analysis distinguished geometry-related from non-geometry-related contributors in single-vehicle work-zone crashes and found distinct parameter patterns for the two groups (Islam, 2024)."
3. "Recent work has classified crash types across work-zone functional areas using 20,617 multi-state work-zone crash records (Hoque et al., 2026)."
4. "In a California naturalistic evaluation of 228,713 vehicle visits at 4,080 work zones, location-based in-cab alerts to commercial motor vehicle drivers produced small speed reductions within the first 10 seconds after the alert (McMillan et al., 2025)."
5. "FARS-based analyses have documented the scale and composition of pedestrian fatalities, including 33,375 pedestrian deaths in 2016–2020, of which 25,077 were retained for analysis and 74.0% were tested for alcohol, with 40.9% screening positive (Thomas et al., 2023)."
6. "A Texas analysis of 78,497 pedestrian crashes from 2010 to 2019 found that higher speed limits were associated with lower crash frequencies but more deaths, and that crashes were more likely to be severe or fatal at night without overhead lighting (Rahman et al., 2022)."
7. "The choice of national data system matters: a 2025 article in Traffic Injury Prevention reported that NASS-CDS national estimates of fatalities do not match the FARS census (Viano, 2025)."
8. "State-level FARS analyses from 1970 to 2024 show persistent heterogeneity, with states in the highest fatality-ratio group increasing fatalities by 22.9±38.6% since 1970 while the lowest-ratio group reduced fatalities by 60.0±7.9% (Viano, 2026)."

## 四、统一题录与格式复核

- 8 条 DOI 由 `paper_cite` 从 Crossref 注册库返回 BibTeX，BibTeX 存于 `_cache/tip_selfcitations.bib`，Crossref 元数据 JSON 存于 `_cache/crossref_tip_selfcitations.json`，结构化核验记录存于 `本刊自引核验.json`。
- Hoque 2026 与 Viano 2026 为 online first，卷期未分配，页码 1–9 与 1–17，按 Taylor & Francis 惯例以 DOI 与上线日期引用。McMillan 2025 刊于 26(sup1)，无页码，以 DOI 引用。Viano 2025 在 OpenAlex 记为 editorial，在 Crossref 记为 journal-article，正文只按文章引用其数据比较结论，不标注文章类型。
- Taylor & Francis 参考文献样式的具体细则（作者缩写、年份位置、DOI 前缀）在写稿前从该刊官网 Instructions for Authors 页面逐条复核，上一轮已记录 AAAM 托管 2025-26 版 PDF 链接 404（见 `目标刊推荐.md` 第四节与第六节）。

## 五、筛选排除记录

- 窗口外：Williams 等 2005（10.1080/15389580590969085）、Ishak 等 2012（10.1080/15389588.2011.644606）、Meng 与 Weng 2013（10.1080/15389588.2012.708886）、Fell 2014（10.1080/15389588.2013.838230）、Yang 等 2014 综述（10.1080/15389588.2014.948615）等超过 5 年，不列入候选，其中 Yang 等 2014 已在阶段 1 作为邻近文献核验。
- 主题较远：Terranova 2025 两轮车致死（10.1080/15389588.2025.2494235）、Mallory 2024 车辆行人保护与伤害模式（10.1080/15389588.2023.2281271）、Kedia 2023 老年人物质驾驶（10.1080/15389588.2023.2188435）、Scanlon 2026 城市基准（10.1080/15389588.2026.2684002）、Viano 2026 四十国比较（10.1080/15389588.2026.2729615）与可预防死亡（10.1080/15389588.2026.2697355）等，与本文三条主线对话点弱，不作自引候选。
- 重复报告：Viano 2026 多篇同主题文章只保留与州层趋势最直接相关的一篇（10.1080/15389588.2026.2727003），其余不重复引用。

## 六、核验日志与结论

- `reference_verify`：8 条全部 VERIFIED，0 条 CHECK，0 条 NOT FOUND。
- `retraction_check`：8 条全部 clear（Crossref 无撤稿、关注或更正通知，clear 只表示无登记通知，不等于有效性证明）。
- `paper_get`：8 条 venue 均为 Traffic Injury Prevention，摘要与主题判定一致。
- 计数：核验 8 条，核心 6 条（必引），补强 2 条（按词数决定），2022–2026 年 8 条，均满足「本刊自引至少 3 条」。
- 下一步：写英文稿 v1 时把核心 6 条与补强 2 条写入 Introduction 与 Discussion，参考文献表列全 8 条。写完后用脚本统计正文 TIP 引用条数与参考文献表中的 TIP 条数，确认均不少于 3 条，并把「本刊自引 ≥3 条（已核实）」及计数写入 `投稿前检查记录`。
- 本轮未修改 A 车道目录、共享台账、锁、看板与阶段 1/2 文件，未投稿。
