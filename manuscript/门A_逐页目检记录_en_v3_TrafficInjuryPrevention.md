# 门 A 逐页目检记录 · B 车道阶段 3 英文稿 v3（Traffic Injury Prevention）

> 日期：2026-12-27 ｜ 本轮改动：仅把公开仓库 URL 写入 Data availability statement，并把主稿 Appendix 指针句与 Appendix 抬头文件名从 v2 改为 v3。主稿、摘要、表格、图注与文献数字未变。
> 检查对象：主稿 `GateA_proof_Manuscript_en_v3_TrafficInjuryPrevention.pdf`（16 页，221882 字节，SHA-256 `70641447feafbf993ac6e537b207da61b3285244b4cb646aa186fd48b33befbb`）与 Appendix `GateA_proof_Appendix_en_v3_TrafficInjuryPrevention.pdf`（5 页，SHA-256 `a288b34ff4d0abb82c2224e2419a94b180eb561bbbebff37ad624424dff00684`）。
> 源文件：`Manuscript_en_v3_TrafficInjuryPrevention.md`（SHA-256 `7504f6a1c54e240dd5324e6e6b286d7c37a4b8d6ae26ed103da1e4de43b2055f`）与 `Appendix_en_v3_TrafficInjuryPrevention.md`（SHA-256 `a4bd1e0bd80300a02f95696e9c5931bd8e85722b79fa9e593121f03448031e2b`）。
> 方法：`_src/round017_wz/stage3/build_gate_a_proof_v3.py` 沿用 v2 的 A4 审阅稿版式（2.54 cm 页边距，Times New Roman 12 pt，表格网格线、表头重复、行不跨页）经 Word COM 导出 PDF，`render_pages.py --dpi 110` 渲染至 `_src/round017_wz/stage3/pages_v3/main/p001.png` 至 `p016.png` 与 `_src/round017_wz/stage3/pages_v3/appendix/p001.png` 至 `p005.png`。自动边界、占位符与文本抽取检查见 `_src/round017_wz/stage3/gate_a_layout_check_v3.json` 与 `_src/round017_wz/stage3/gate_a_proof_v3_meta.json`。

## 一、v2 与 v3 渲染稿逐页文本比对

- `_src/round017_wz/stage3/diff_proof_v2_v3.py` 对两份 PDF 逐页抽取并归一化空白后比较：主稿 16 页对 16 页，仅第 14 页与第 16 页文字有差异。第 14 页差异为方括号占位符 `[PUBLIC_REPOSITORY_URL_TO_BE_INSERTED_AFTER_REPOSITORY_CREATION]` 替换为 `https://github.com/wangchengxuanjunhui/fars-work-zone-fatal-crashes`。第 16 页差异为 Appendix 指针句文件名 `Appendix_en_v2_TrafficInjuryPrevention.md` 改为 `Appendix_en_v3_TrafficInjuryPrevention.md`。Appendix 5 页对 5 页，仅第 1 页抬头文件名由 v2 改为 v3。
- 其余 18 页（主稿第 1 至 13 页、第 15 页，Appendix 第 2 至 5 页）文字与 v2 逐页完全一致，版式未变，v2 逐页目检结论继续有效，见 `门A_逐页目检记录_en_v2_TrafficInjuryPrevention.md`。

## 二、本轮改动页逐页目检

- 主稿第 14 页：Disclosure statement、Use of generative AI 完整。Data availability statement 段落完整，URL 在行末以连字符折行显示，网址字符清晰、无缺字或溢出。References 标题与 Adeel 2024 至 Rathnasiri 2024 共 12 条完整，悬挂缩进正常，无重叠。
- 主稿第 16 页：Table 2 表题、表头、8 行数据与 Note 完整同页，列宽适配，数值右对齐，无截断。Figure captions 三段完整。末尾括号说明与 Appendix 指针句完整，指针句文件名显示为 Appendix_en_v3_TrafficInjuryPrevention.md。
- Appendix 第 1 页：Appendix 标题、主稿题名、说明段（Manuscript_en_v3_TrafficInjuryPrevention.md）与 Table A1 全表及 Note 完整同页，表头、行线、数值对齐正常。

## 三、自动检查与结论

- `gate_a_layout_check_v3.json`：主稿 16 页、Appendix 5 页，全部 A4（595.3×841.9 pt），越出页面边界的文本块 0 个，图线边界 0 个越界，占位符命中 0 处。v2 存在的公开仓库 URL 占位符已在 v3 清除。
- 文本抽取核对 25 项全部命中（题名、各主要章节、Table 1、Table 2、Figure 3、Appendix 指针与关键数值 18,884、21,092、32.90 等），无缺节缺表。
- 改动 3 页已用 read_image 目检，无文字重叠、裁切或越界。其余 18 页文字与 v2 一致，沿用 v2 逐页目检记录。
- 主稿 v3 与 Appendix v3 复跑 `gate_text` 均为 FAIL 0 / WARN 0，`writing_check` 通过（破折号 0、分号 0、AI 腔 0）。
- 公开仓库 `https://github.com/wangchengxuanjunhui/fars-work-zone-fatal-crashes` 已创建，v3 全套材料 58 个文件上传，匿名 codeload 回读逐文件 SHA-256 比对全部一致，见 `_src/round017_wz/stage3/public_repo_readback_v3.json`。

结论：门 A 渲染目检对当前英文稿 v3 与 Appendix v3 判 PASS（21 页全部受检，本轮改动 3 页逐页看图，其余 18 页与 v2 一致）。P0-2 公开仓库 URL 占位符已闭合并经匿名回读核验。

