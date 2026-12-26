# 门 B 多厂商对抗审稿记录 · 复评 v4（round-017 候选 1 · 美国工作区致命交通事故 2000–2024 · Traffic Injury Prevention）

- 日期：2026-12-27
- 审稿对象：`Manuscript_en_v4_TrafficInjuryPrevention.md`（266 行，52,345 字符，52,758 字节，SHA-256 `ec76b1734b0a0e3eddb21313c56bcf58069c004c696c6cd6d76e556a324eaba3`）与 `Appendix_en_v4_TrafficInjuryPrevention.md`（SHA-256 `c131e2c69934bb8bc5a627a84035ad28d67d4817602d03d466d871b42090b2`）。
- 依据：`质量标准.md` 第九节，修订稿复评至少 2 家且含至少 1 家新厂商确认 P0 清零。
- 审稿轮次：v4 确认复评，审核 v3 复评提出的 4 处澄清在 v4 是否落实、有无新增问题。DeepSeek deepseek-v4-pro（复核角色），inclusionAI Ling-flash-2.0（新厂商独立），ByteDance Seed-OSS-36B-Instruct（新厂商对抗），另启动 Qwen3.8-27B 作为连续厂商核对。三家在记录时已返回，Qwen3.8-27B 结果未在 v4 阶段返回，由 v5 确认轮覆盖。
- 记录校验：本记录 writing_check 通过（破折号 0、分号 0、AI 腔 0）。

## 一、审稿厂商与调用记录

1. deepseek-v4-pro（DeepSeek API，复核）：max_tokens 32,000，prompt 20,707 tokens，completion 15,940 tokens（reasoning 15,166），elapsed 149.3 秒，finish stop，请求时间 2026-12-27T02:12:32。提示词 `gateB_en_v4_prompt_deepseek.txt`（SHA-256 `17e0b20196f9c569...`），原始回复 `gateB_en_v4_deepseek_raw.json`，文本 `gateB_en_v4_deepseek_text.txt`（3,294 字符）。Verdict = Accept，No P0 remains，No P1/P2。
2. inclusionAI Ling-flash-2.0（SiliconFlow，新厂商）：max_tokens 8,000，prompt 25,174 tokens，completion 1,144 tokens，elapsed 21.8 秒，finish stop，请求时间 2026-12-27T02:12:32。原始回复 `gateB_en_v4_ling_raw.json`，文本 `gateB_en_v4_ling_text.txt`（4,149 字符）。Verdict = Minor revision，No P0 issues remain，三项所谓 P1 为摘要主语、Table A7 表注（v4 已有但误读未见到）、文献补充，均非实质数据或分析缺陷。
3. ByteDance Seed-OSS-36B-Instruct（SiliconFlow，新厂商对抗）：max_tokens 12,000，prompt 25,231 tokens，completion 2,766 tokens（reasoning 1,791），elapsed 101.8 秒，finish stop，请求时间 2026-12-27T02:12:32。原始回复 `gateB_en_v4_seed_raw.json`，文本 `gateB_en_v4_seed_text.txt`（3,774 字符）。Verdict = Minor revision，No P0 remains，P1 为摘要主语、低未知州历史说明、州级跳变例子补充。
4. Qwen3.8-27B（SiliconFlow）：2026-12-27T02:12:32 发起，max_tokens 12,000，至本记录写入时仍在推理未返回（v3 同类调用耗时 834.9 秒），不计入 v4 结论，其结果与后续 v5 确认另记。

## 二、v3 四问复核结果

三家均确认 Qwen P1-1（single-vehicle 份额趋势措辞）、Qwen P1-2（卡方未合并类别说明）、Qwen P1-3（F(24, 36) 聚类稳健 Wald 依据）、Seed P1-1（州固定效应系数与 R² 说明）在 v4 已 FIXED：v4 正文 share trend 与 Table A5 表注一致，Table A7 表注写明 10 类与 9 类未合并代码，Methods 与 Table A4 表注写明聚类稳健 Wald 与 24 与 36 自由度，Table A4 表注写明 within-state 系数解释与 R² 结局。DeepSeek 另确认 Table A6 表注说明补充结果、无占位符、数字互相对账成立。

## 三、问题裁决

1. 摘要 trend 主语与比较对象：Seed 在 v3 与 v4 两次、Ling 在 v4 再次指出摘要句 The 2000–2024 trend was not significant ... the 2010–2024 trend was positive ..., faster than all fatal crashes 的主语与比较对象可更明确。裁决：采纳为 P1 澄清，在 v5 仅改该摘要句为 The 2000–2024 trend in work-zone crashes was not significant ... and the 2010–2024 work-zone crash trend was positive ..., faster than the trend for all fatal crashes，数字不变，再做最终确认。
2. 低未知州历史说明（Seed）：正文 Methods 已写明低未知州按 2020–2024 份额低于 10% 定义，未称历史稳定，且实测 13 州中 AL、IA、KY、NJ、NM、WA 在较早五年段高于 10%，不加稳定表述，不改稿。
3. Table A7 表注（Ling）：v4 文本已含 The chi-square tests used the ungrouped FARS categories (10 functional-class codes and 9 lighting codes) before the small residual categories were combined in this table, while the rural-urban test used the five codes displayed，Ling 在状态段也称确认，P1 项为自相矛盾误读，不改稿。
4. 文献补充（Ling 建议加 Viano 2026）：Viano 2026 与 Viano 2025 已在 22 条文献内并在正文引用，无需新增。
5. 州级跳变例子（Seed）：Discussion 已有 Texas 40.00%（2021）至 1.08%（2022）例子，不重复添加。
6. 低未知州 R² 与政策扩展等可选建议不采纳，理由同 v3 记录。

## 四、结论与下一步

- 门 B v4 确认结论：3 家有效返回厂商（含 2 家新厂商）均 No P0 remains，确认 v3 的 4 项澄清已 FIXED。仅摘要主语澄清还需修改，已在 v5 落实并进入最终确认。
- 下一步：v5 最终确认复评，随后同步 Gate A、Gate C、writing-gate、公开仓库与 paper_quality_gate 至 v5。未改 A 车道目录、共享台账、锁、看板、PROGRESS.md、PENDING.md、阶段 1 与阶段 2 文件，未投稿。

