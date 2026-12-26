# 门 B 多厂商对抗审稿记录 · 复评 v3（round-017 候选 1 · 美国工作区致命交通事故 2000–2024 · Traffic Injury Prevention）

- 日期：2026-12-27
- 审稿对象：`Manuscript_en_v3_TrafficInjuryPrevention.md`（266 行，52,319 字符，52,732 字节，SHA-256 `7504f6a1c54e240dd5324e6e6b286d7c37a4b8d6ae26ed103da1e4de43b2055f`）与 `Appendix_en_v3_TrafficInjuryPrevention.md`（152 行，11,003 字符，11,291 字节，SHA-256 `a4bd1e0bd80300a02f95696e9c5931bd8e85722b79fa9e593121f03448031e2b`）。
- 依据：`质量标准.md` 第八、九节（修订稿复评至少 2 家且含至少 1 家新厂商，确认 P0 清零，P1 未改完须写明理由）。v3 相对 v1 的变化为 v2 落实门 B v1 全部 P1 与 P0-1 模型改名，v3 回填公开仓库 URL 并关掉 P0-2（见 `Numbers_traceability.md` §15、§16）。
- 审稿轮次：英文投稿稿 v3 复评。共调用 5 个厂商模型，4 家完成有效作答（含 2 家 v1 未使用的新厂商），1 家因推理耗尽输出上限失败后换用新厂商。DeepSeek deepseek-v4-pro 为复核角色（v1 对抗角色延续），Qwen3.8-27B 为独立连续厂商，inclusionAI Ling-flash-2.0 为新厂商独立第三家，ByteDance Seed-OSS-36B-Instruct 为新厂商对抗角色。另 Meituan LongCat-2.0 两次调用均在 reasoning 阶段耗尽 max_tokens（12,000 与 40,000）且正文 0 字符，记为失败并以 Seed-OSS 替换。
- 记录校验：本记录 writing_check 通过（破折号 0、分号 0、AI 腔 0）。

## 一、审稿厂商与调用记录

1. 复核角色 deepseek-v4-pro（DeepSeek API）：max_tokens 32,000，temperature 0.2，prompt 24,392 tokens，completion 19,367 tokens（reasoning 18,031），elapsed 181.7 秒，finish stop，请求时间 2026-12-27T01:53:14。提示词 `gateB_en_v3_prompt_deepseek.txt`（SHA-256 `c03c5bfdedbcca71...`），原始回复 `gateB_en_v3_deepseek_raw.json`（62,766 字节），文本转存 `gateB_en_v3_deepseek_text.txt`（5,226 字符）。Verdict = Accept，No P0 remains，No P1 remains，P2 3 项。
2. 独立连续厂商 Qwen3.8-27B（SiliconFlow `Qwen/Qwen3.8-27B`）：max_tokens 12,000，temperature 0.2，prompt 29,546 tokens，completion 28,806 tokens（reasoning 26,752），elapsed 834.9 秒，finish stop，请求时间 2026-12-27T01:53:14。原始回复 `gateB_en_v3_qwen38_raw.json`，文本 `gateB_en_v3_qwen38_text.txt`（7,106 字符）。Verdict = Minor revision，No P0 remains，P1 3 项，P2 4 项。
3. 新厂商独立第三家 inclusionAI Ling-flash-2.0（SiliconFlow `inclusionAI/Ling-flash-2.0`，Ant Group 系厂商，v1 未使用）：max_tokens 12,000，temperature 0.2，prompt 29,568 tokens，completion 2,399 tokens，elapsed 43.1 秒，finish stop，请求时间 2026-12-27T01:53:14。原始回复 `gateB_en_v3_ling_raw.json`，文本 `gateB_en_v3_ling_text.txt`（7,469 字符）。Verdict = Major revision，No P0，P1 2 项，P2 1 项。
4. 新厂商对抗角色 ByteDance Seed-OSS-36B-Instruct（SiliconFlow `ByteDance-Seed/Seed-OSS-36B-Instruct`，v1 未使用）：max_tokens 16,000，temperature 0.2，prompt 29,843 tokens，completion 4,876 tokens（reasoning 2,818），elapsed 118.7 秒，finish stop，请求时间 2026-12-27T02:07:55。原始回复 `gateB_en_v3_seed_raw.json`，文本 `gateB_en_v3_seed_text.txt`（7,484 字符）。Verdict = Minor revision，No P0 remains，P1 3 项，P2 2 项。
5. 失败记录 Meituan LongCat-2.0（SiliconFlow `meituan-longcat/LongCat-2.0`，新厂商）：第一次 max_tokens 12,000，completion 12,000（reasoning 11,999），elapsed 132.8 秒，finish length，正文 0 字符。第二次 max_tokens 40,000，completion 40,000（reasoning 39,999），elapsed 414.1 秒，finish length，正文 0 字符。两次均属推理耗尽未产出，按规则不无限重试，改用 Seed-OSS-36B 完成新厂商对抗角色。两次记录保留于 `gateB_en_v3_longcat_raw.json` 与 `_src/round017_wz/stage3/gateB_en_v3_longcat_raw_trunc18000.json`。
- 构造与调用脚本：`_src/round017_wz/stage3/build_gateB_en_v3_prompt.py`、`run_gateB_en_v3_vendor.py`、`run_gateB_en_v3_all.py`。各厂商提示词均含完整 v3 主稿与附录、v1 问题与修订说明、四问要求、逐条核对要求与固定输出结构，角色分工不同且互不引用。API key 运行时从 `~/.dsh/.credentials.yaml` 读取，未落盘。

## 二、四问回答摘要

- DeepSeek：贡献为 25 年 FARS 全国普查加类型未知编码审计与逐人构成校正，有 18,884 起、已知类型分母稳定性、州年跳变与 PEDS 差异支持。明显强于简单基准，含预设窗口、斜率差检验、双分母、州固定效应与两向固定效应、16 项敏感性与 11 项外源核对。结论未超证据，编码为假设表述，faster 有斜率差检验，PEDS 为口径差异，两个固定效应模型标注正确，两窗口分开陈述。scope 与格式合规（5,982 词、摘要 419 词、6 关键词、12 项图表、22 条文献含 9 条本刊）。
- Qwen3.8-27B：贡献成立，工具链与双分母比较体现增量，编码为假设，两个窗口分开。指出 3 项应改报告问题：single-vehicle 份额趋势 −0.413% 未在 Table A5 标明为份额趋势（表内同时列有事故计数趋势 −1.168%），功能等级与照明卡方 df 9 与 8 对应 10 类与 9 类而未展示合并规则，F(24, 36) 的聚类稳健 Wald 自由度依据未写明。
- Ling-flash-2.0：确认 P0-1、P0-2 与 P1-1 至 P1-8 全部 FIXED，No P0，No P1，Verdict Major revision。其 P1 为 R² 0.6156 的解释说明与所谓城乡合计 7,568 对 7,578 不符，P2 为声称 22 条文献仅 5 条本刊。经独立核对，后两项为误读（见第三节）。
- Seed-OSS-36B：确认 P0 清零与 P1-1 至 P1-8 全部 FIXED，No P0 remains。P1 为州固定效应系数解释、低未知州历史稳定性补充、摘要 trend 主语明确化。P2 为道路环境对策讨论与 Table A5 的 IRR 说明。

## 三、问题清单与逐条裁决

### P0

四家有效完成厂商均明确 no P0 remains。P0-1 固定效应模型误标、P0-2 公开仓库 URL 占位符在 v2 与 v3 已改并获四家确认 FIXED。P0 清零，达成门 B 复评要求（4 家，其中新厂商 2 家）。

### P1 采纳并在 v4 修改

1. Qwen P1-1 single-vehicle 趋势主语：核对 `results_stage2.json`，person_composition.single_vehicle.trend_loglin_share 为 −0.413%（95% CI −0.634 to −0.191），national_burden.trends_loglin.wz_single_vehicle 计数趋势为 −1.168%（−2.253 to −0.070），两者并存不矛盾但正文未写 share。v4 正文改为 with a 2000–2024 share trend of −0.413% per year，并在 Table A5 表注说明表内 single-vehicle 行为事故计数、份额趋势见正文。
2. Qwen P1-2 卡方 df：核对 `results_stage2.json`，功能等级测试用 10 个未合并代码（df 9），照明测试用 9 个代码（df 8），城乡用 5 个代码（df 4），而 Table A7 为展示合并了少量剩余类别（功能等级 8 行、照明 7 行）。v4 在 Table A7 表注补充说明，数值与 df 不变。
3. Qwen P1-3 F(24, 36) 依据：核对 `analysis_stage3_supp.py`，两向固定效应 m 为 37 个州簇下的 cluster-robust Wald F 检验，年哑变量 24 个，分母自由度 36 为州簇数减一。v4 在 Methods 写明 joint cluster-robust Wald test，并在 Table A4 表注写明 24 与 36 自由度的来源。
4. Seed P1-1 与 Ling P1-1 系数与 R² 解释：v4 在 Table A4 表注说明 R² 针对州年类型未知份额结局，线性年系数为控制州不变差异后的平均州内年度变化。
5. Seed P1-3 摘要主语：v4 阶段仅有两家提出摘要 trend 主语与比较对象可更明确，v4 确认轮再次由 Seed 与 Ling 提出，故在 v5 仅改摘要该句为 The 2000–2024 trend in work-zone crashes was not significant ... and the 2010–2024 work-zone crash trend was positive ..., faster than the trend for all fatal crashes，数字未变。

### P1 不采纳并说明理由

6. Ling P1-2 声称城乡合计不符：独立核对 `Appendix_en_v3_TrafficInjuryPrevention.md` Table A7 含 urban 4,681、rural 2,887、trafficway not in state inventory 8、not reported 1、unknown 1，合计 7,578，与正文 4,681+2,887+8+1+1=7,578 一致。Ling 自己在证据句中也写了表内合计 7,578，属误读，不改稿。
7. Seed P1-2 要求写低未知州历史稳定低于 10%：用 stage2 state_year_panel.csv 复算，13 个低未知州中 AL 2010–2014 为 17.02%、IA 2010–2014 为 25.93%、KY 2015–2019 为 12.82%、NJ 2015–2019 为 11.76%、NM 2015–2019 为 18.52%、WA 2010–2014 为 10.00%，该表述不成立。正文与 Methods 已明确低未知州定义为 2020–2024 份额低于 10%，未作历史稳定声明，不改稿。
8. Seed P1-3 补充州级跳变例子：正文 Discussion 已写 Texas 40.00%（2021）至 1.08%（2022）反转，不重复添加。
9. Ling P2 声称仅 5 条本刊文献：核对正文 References，含 Traffic Inj Prev 的条目为 Hoque 2026、Islam 2022、Islam 2024、McMillan 2025、Rahman 2022、Thomas 2023、Viano 2025、Viano 2026、Yang 2015，共 9 条，属误读，不改稿。

### P2 处理

10. 摘要只报事故斜率差不报死亡斜率差（DeepSeek）：v4 建议不采纳，Results 已同时报告 0.0170（t=3.63）与 0.0165（t=3.55），摘要保持简洁。
11. 死亡斜率差 t 值 3.55 与四舍五入后 3.51 的差异（Qwen）：核对 supp_analysis_stage3.json，未舍入为 0.01653 与 0.00466，比值 3.551，报告 3.55 正确，不改稿。
12. 部分文献无 PMID（Qwen）：对 Daniel 2000、Rathnasiri 2024、Shita 2025、Ullman 2018 用 NCBI E-utilities 检索 PubMed，均无记录（Ullman 2018 的 3 条命中为无关工作），属无 PMID 可填而非漏填，保留 DOI。
13. Table A6 未列 +8.673% 类型未知份额剔除 2010–2011 结果（DeepSeek、Qwen）：v4 在 Table A6 表注说明该结果为正文补充结果，不属于 16 项预设规格，不增行。
14. 其他可选润色（Table A5 加份额趋势行、明确份额趋势算法、政策讨论扩展、表 A5 IRR 说明）不采纳，理由为不影响报告正确性且避免表格进一步膨胀。

## 四、分歧裁决

1. Verdict 分歧：DeepSeek Accept，Qwen Minor revision，Seed Minor revision，Ling Major revision。四家均 No P0 remains，分歧集中在报告澄清与两处误读。裁决：P0 清零，P1 采纳第 1 至 5 项并在 v4 与 v5 落实后做确认复评，其余 P1 逐条给出不改理由。
2. 模型失败：LongCat-2.0 两次推理耗尽无正文，未纳入结论，改用 Seed-OSS 完成新厂商对抗角色，记录在案未跳档。

## 五、结论与下一步

- 门 B v3 复评结论：4 家不同厂商独立完成（含 2 家新厂商），全部 No P0 remains，确认 P0-1 与 P0-2 清零。采纳 5 项 P1 报告澄清并在 v4 与 v5 落实，其余 P1 按第三节理由不改。
- 下一步：v4 确认复评（见 `对抗自审_en_v4_TrafficInjuryPrevention.md`）与 v5 最终确认复评，同步数字对账、STROBE、Gate A、Gate C、writing-gate、公开仓库与 paper_quality_gate。未改 A 车道目录、共享台账、锁、看板、PROGRESS.md、PENDING.md、阶段 1 与阶段 2 文件，未投稿。
