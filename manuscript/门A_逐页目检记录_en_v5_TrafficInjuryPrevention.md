# 门 A 逐页目检记录 · B 车道阶段 3 英文稿 v5（Traffic Injury Prevention）

> 日期：2026-12-27 ｜ 本轮改动仅把摘要 Results 首句明确到 work-zone crashes（+8 词），数字不变，主稿字数仍为 5,985 词（摘要 427 词），Appendix 与 v4 相同仅抬头文件名改为 v5。主稿因摘要增词产生全篇重排，16 页均重新渲染并逐页目检。
> 检查对象：主稿 `GateA_proof_Manuscript_en_v5_TrafficInjuryPrevention.pdf`（16 页，222,535 字节，SHA-256 `d59ecdb9cb8e633e8955318f92de1e0442bc059a417a2f10c1b6c30c0f3a9bba`）与 Appendix `GateA_proof_Appendix_en_v5_TrafficInjuryPrevention.pdf`（6 页，216,165 字节，SHA-256 `3c7e13023b3422520200553651782ac491fae094d0b78bdd6464518313c56c29`）。
> 源文件：`Manuscript_en_v5_TrafficInjuryPrevention.md`（SHA-256 `05803ad78dbb61c00acb47890978839031e1fc0b0c6cbbde76f3876846fb12a9`）与 `Appendix_en_v5_TrafficInjuryPrevention.md`（SHA-256 `6386e40588926b2078abd60e89fffe55d140ab39d162b3d82604486bc2a9cce8`）。
> 方法：`_src/round017_wz/stage3/build_gate_a_proof_v5.py` 沿用 v4 版式与 Appendix Table A4 至 A7 分页，经 Word COM 导出 PDF，`render_pages.py --dpi 110` 渲染至 `_src/round017_wz/stage3/pages_v5/main/p001.png` 至 `p016.png` 与 `pages_v5/appendix/p001.png` 至 `p006.png`。自动检查见 `gate_a_layout_check_v5.json` 与 `gate_a_proof_v5_meta.json`。

## 一、v4 与 v5 渲染稿文本比对

- `_src/round017_wz/stage3/fulltext_v4_v5.py` 对两份主稿 PDF 全篇归一化文本比对，差异仅为摘要新句的三处增词、因折行新增的断词空格与 Appendix 指针文件名 v4 改 v5，无其他文字、数字或标点改动。Appendix 6 页仅第 1 页抬头文件名改动，第 2 至 6 页文本与 v4 逐页一致。主稿因增加 8 词整体重排，16 页页边界全部变化。

## 二、主稿 16 页逐页目检

- 第 1 页：题名、作者、单位、通讯、ORCID、Word count 5,985 words、图表 12 项与 Abstract 起排完整，摘要 Results 新句写明 The 2000–2024 trend in work-zone crashes ... the 2010–2024 work-zone crash trend ... faster than the trend for all fatal crashes，数字与 CI 清晰无越界。
- 第 2 页：摘要余段与 Conclusions、Keywords、Introduction 前两段完整，页码 Page 2 of 16。
- 第 3 页：Introduction 余段完整，四问段与 STROBE 声明完整，页末自然接 Methods。
- 第 4 页：Methods 标题、Data source、Definitions 三段与 Statistical analysis 起排完整，486,160,019 字节与 53 条 code 8 等关键数字上屏。
- 第 5 页：Statistical analysis 余段含 joint cluster-robust Wald test 句，Sensitivity analyses 与外部核对段完整。
- 第 6 页：Analysis plan 与断言说明、Results 标题、Data validation 段与 Twenty-five-year burden 段完整。
- 第 7 页：斜率差检验、份额趋势、single-vehicle 段含 2000–2024 share trend 句、类型构成段完整。
- 第 8 页：州级分布、48 次跳变、固定效应与两向固定效应 F(24, 36)=2.44、Spearman 0.517、低未知州与其余 25 州趋势、人员构成段完整。
- 第 9 页：道路功能等级、城乡五类与照明分布、Sensitivity analyses 段完整。
- 第 10 页：Discussion 标题、Principal findings、Work-zone type coding as a measurement problem 前两段完整。
- 第 11 页：测量问题余段、Vulnerable road users 与道路环境段完整。
- 第 12 页：监测与报告建议段、Comparison with prior literature 段完整。
- 第 13 页：比较段余句、Limitations 九项与 Conclusions 完整。
- 第 14 页：Acknowledgments、Funding、Disclosure、Use of generative AI、Data availability（真实 GitHub URL）、References 前 10 条完整。
- 第 15 页：References 余 12 条、Tables 标题、Table 1 与 Note 完整同页。
- 第 16 页：Table 2 与 Note 完整同页、Figure captions 三段完整、Appendix 指针句写明 Appendix_en_v5_TrafficInjuryPrevention.md。

## 三、Appendix 逐页目检

- 第 1 页：Appendix 抬头文件名改为 Manuscript_en_v5_TrafficInjuryPrevention.md，Table A1 与 Note 完整同页，无越界。
- 第 2 至 6 页：与 v4 逐页文本一致，v4 阶段已逐页目检（A2 与 A3 同页，A4、A5、A6、A7 各占一页且表注同页），本轮未改版面，继续有效。

## 四、自动检查与结论

- `gate_a_layout_check_v5.json`：主稿 16 页、Appendix 6 页，全部 A4，越出页面边界文本块 0 个，图线越界 0 个，占位符 0 处。
- 文本抽取核对 25 项全部命中。主稿 v5 与 Appendix v5 的 `gate_text` 均为 FAIL 0 / WARN 0，`writing_check` 通过。
- 主稿 16 页本轮全部用 read_image 目检，无重叠、裁切、错误分页或空白页。Appendix 第 1 页本轮目检，第 2 至 6 页沿用 v4 目检。

结论：门 A 渲染目检对当前英文稿 v5 与 Appendix v5 判 PASS（主稿 16 页全部本轮目检，Appendix 共 6 页受检）。
