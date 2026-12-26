# 门 A 逐页目检记录 · B 车道阶段 3 英文稿 v4（Traffic Injury Prevention）

> 日期：2026-12-27 ｜ 本轮改动仅回应门 B v3 复评的 4 项澄清：主稿第 81 行 single-vehicle share trend 措辞、第 57 行 joint cluster-robust Wald test 表述、标题块字数 5,982 改为 5,985、Appendix 指针文件名改为 v4。Appendix 新增 Table A4、A5、A6 表注与 Table A7 表注补充句，并把 Table A4 至 A7 逐表分页以保持表与表注同页。无数字、结论、表值或文献改动。
> 检查对象：主稿 `GateA_proof_Manuscript_en_v4_TrafficInjuryPrevention.pdf`（16 页，221,894 字节，SHA-256 `2f502f94926346f5018b1320446d85672b5becbc3aa054e4a081195d3c5b748b`）与 Appendix `GateA_proof_Appendix_en_v4_TrafficInjuryPrevention.pdf`（6 页，216,165 字节，SHA-256 `3152120a31ebf3f7413defb6548189a675bdd91887f91626540e66539b0c5962`）。
> 源文件：`Manuscript_en_v4_TrafficInjuryPrevention.md`（SHA-256 `ec76b1734b0a0e3eddb21313c56bcf58069c004c696c6cd6d76e556a324eaba3`）与 `Appendix_en_v4_TrafficInjuryPrevention.md`（SHA-256 `c131e2c69934bb8bc5a627a84035ad28d67d4817602d03d466dba871b42090b2`）。
> 方法：`_src/round017_wz/stage3/build_gate_a_proof_v4.py` 采用与 v2、v3 相同的 A4 审阅稿版式（2.54 cm 页边距，Times New Roman 12 pt，表格网格线、表头重复、行不跨页），对 Appendix 的 Table A4 至 A7 各加段前分页，使大表与表注完整同页，经 Word COM 导出 PDF，`render_pages.py --dpi 110` 渲染至 `_src/round017_wz/stage3/pages_v4/main/p001.png` 至 `p016.png` 与 `pages_v4/appendix/p001.png` 至 `p006.png`。自动检查见 `gate_a_layout_check_v4.json` 与 `gate_a_proof_v4_meta.json`。

## 一、v3 与 v4 渲染稿逐页文本比对

- `_src/round017_wz/stage3/diff_proof_v3_v4.py` 比对结果：主稿 16 页对 16 页，文字变化为第 1 页字数、第 5 页 joint cluster-robust Wald test 与相邻折行、第 7 页 share trend、第 16 页 Appendix 指针文件名，其余 12 页文本一致。Appendix 由 5 页增至 6 页：Table A2 与 A3 所在第 2 页文字不变，第 1 页仅 Appendix 抬头文件名改为 v4，第 3 至 6 页分别为 Table A4、A5、A6、A7 及其表注。

## 二、改动页逐页目检

- 主稿第 1 页：题名四行完整，作者、单位、通讯方式、ORCID 完整，Word count 显示 5,985 words，图表合计 12 项说明完整，Abstract 起排，无越界。
- 主稿第 5 页：Methods 州级分析段完整，两向固定效应句现为 reported their joint cluster-robust Wald test，后续折行正常，页面无重叠。
- 主稿第 7 页：single-vehicle 句现为 with a 2000–2024 share trend of −0.413% per year（95% CI −0.634 to −0.191），数值与 Table A5 的 crash count 趋势区分清楚，无裁切。
- 主稿第 16 页：Table 2 与 Note 完整同页，Figure captions 三段完整，Appendix 指针句写明 Appendix_en_v4_TrafficInjuryPrevention.md。
- Appendix 第 3 页：Table A4 完整同页，表注含 R² 口径、within-state 线性年系数解释与 F(24, 36) 的 cluster-robust Wald 说明（24 个年哑变量，37 个州簇减一得 36 分母自由度），表注完整无截断。
- Appendix 第 4 页：Table A5（20 行）完整同页，表注说明 single-vehicle 行为事故计数、份额趋势见正文，版面充足。
- Appendix 第 5 页：Table A6（16 个情景行）完整同页，表注说明 +8.673% 类型未知份额趋势为正文补充结果且不属十六项预设规格。
- Appendix 第 6 页：Table A7 完整同页，表注补充卡方检验使用未合并 FARS 代码（功能等级 10 类、照明 9 类），城乡检验用展示的 5 类，表注尾部完整，页码 Page 1 of 6 至 Page 6 of 6 连续。

## 三、自动检查与结论

- `gate_a_layout_check_v4.json`：主稿 16 页、Appendix 6 页，全部 A4（595.3×841.9 pt），越出页面边界的文本块 0 个，图线边界 0 个越界，占位符命中 0 处。
- 文本抽取核对 25 项全部命中（题名、各主要章节、Table 1、Table 2、Figure 3、Appendix 指针与关键数值 18,884、21,092、32.90 等）。
- 改动页 8 页（主稿 4 页、Appendix 4 页）已用 read_image 目检，其余页文字与 v2、v3 逐页一致（v3 改动的第 14 页 URL 已在 v3 门 A 记录中目检）。无文字重叠、裁切、表头错位、孤立表注或越界。
- 主稿 v4 与 Appendix v4 复跑 `gate_text` 均为 FAIL 0 / WARN 0，`writing_check` 通过（破折号 0、分号 0、AI 腔 0）。

结论：门 A 渲染目检对当前英文稿 v4 与 Appendix v4 判 PASS（主稿 16 页、Appendix 6 页全部受检，本轮改动 8 页逐页看图，其余页文字与此前已看版本一致）。

