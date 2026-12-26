# 门 A 逐页目检记录 · B 车道阶段 3 英文稿 v2（Traffic Injury Prevention）

> 日期：2026-12-27 ｜ 检查对象：主稿 `GateA_proof_Manuscript_en_v2_TrafficInjuryPrevention.pdf`（16 页，222,092 字节，SHA-256 `685bc0575a02282d5ad09f45e793814b20826e89ef215ebc4e059f7755578384`）与 Appendix `GateA_proof_Appendix_en_v2_TrafficInjuryPrevention.pdf`（5 页，215,333 字节，SHA-256 `aaf9b6d8cb82372eee7a0bc69acac5bd98245a208da86b1aa475702a04a74df2`）。
> 源文件：`Manuscript_en_v2_TrafficInjuryPrevention.md`（SHA-256 `9a8433eea2e68c151ed30c1d15ca450b3fcb9a024db76cf82cf23487e8f12f85`）与 `Appendix_en_v2_TrafficInjuryPrevention.md`（SHA-256 `c4871b89814319219715068fdb300f5e55f179941ce7aea15e6309f85b1d35c4`）。
> 方法：`_src/round017_wz/stage3/build_gate_a_proof_v2.py` 把两份 Markdown 原样排成 Word 审阅稿（A4，2.54 cm 页边距，Times New Roman 12 pt，表格网格线、表头重复、行不跨页），经 Word COM 导出 PDF 后，用 `render_pages.py --dpi 110` 渲染至 `_src/round017_wz/stage3/pages_v2/main/p001.png` 至 `p016.png` 与 `_src/round017_wz/stage3/pages_v2/appendix/p001.png` 至 `p005.png`，21 页逐页用 read_image 目检。自动边界与占位符扫描见 `_src/round017_wz/stage3/gate_a_layout_check_v2.json` 与 `_src/round017_wz/stage3/gate_a_proof_v2_meta.json`。

## 一、主稿逐页记录（16 页）

- 第 1 页：题名三行完整（Twenty-five years of fatal work-zone crashes in the United States, 2000–2024: national burden, state-year discontinuities in work-zone type coding, and person-level composition），Authors、Affiliation、Corresponding author、Word count（5,982 words）、Number of figures and tables（3 figures and 2 tables plus appendix tables A1–A7，12 display items）五行齐全，无越界。Abstract 起排，**Objective**、**Methods**、**Results** 三段完整，Results 在 “and” 处自然跨页，未见裁切重叠。
- 第 2 页：Results 余句、**Conclusions**、**Keywords** 六词完整。Introduction 标题与前两段起排，段间空行清楚，无文字压边。
- 第 3 页：Introduction 余三段（含四问段与 STROBE 声明）完整。Methods 标题，Data source and study population 小标题与首段起排，末尾自然跨页。标题层级清楚，无重叠。
- 第 4 页：Data source 余句（486,160,019 字节、881,056 起事故、965,736 人死亡），Definitions of work-zone crashes and person-level fatalities 三段（C_M_ZONE 与 WRK_ZONE 代码 1 至 4、2010 与 2011 年 53 条 code 8 及排除 2010–2011 敏感性、INJ_SEV=4、PER_TYP、PEDS、FUNC_SYS、RUR_URB、LGT_COND 口径均上屏），Statistical analysis 小标题与首段起排。上标样式正常，无公式溢出。
- 第 5 页：Statistical analysis 余两段（四窗口、五年期、1,198 行 51 辖区、州固定效应与线性年趋势、双向固定效应年哑变量联合检验、Spearman、13 个低未知州、斜率差检验），Sensitivity analyses 三段（七组十六项敏感性、11 项外源核对、57 项断言、239 项断言起排）。无重叠。
- 第 6 页：Sensitivity 尾句（Python 3.14 与 pandas、NumPy、SciPy、statsmodels），Results 标题，Data validation and external comparison 段（11 项全部匹配，2024 年 763 起与 850 人，五类死亡 523、150、156、13、8 等），Twenty-five-year burden and trends 两段（914 至 763、1,026 至 850、各窗口趋势、斜率差 0.0170 与 0.0165、Figure 1A 与 Figure 1B 引用）。负号与短横线字符显示正常。
- 第 7 页：单车事故段（9,304 起，49.27%），Work-zone type composition and type-unknown reporting 四段（25 年构成 70.34%、六类份额、五年段 82.89% 至 56.86%、年度 4.70% 至 32.90%、已知类型分母 88.98% 至 86.91%、施工加维护合并），State-level distribution and year-to-year jumps 前两段（1,110 起增量、前三州 50.09%、前五州 62.16%、38 州中位数 22.73%、13 个低未知州名单）。数字与符号无乱码。
- 第 8 页：48 次相邻年跳变与 18 州、州固定效应 +1.540（95% CI 0.878 至 2.202，R² 0.6156）、双向固定效应 F(24, 36)=2.44（p=0.007，R² 0.626）、Spearman 0.517，13 个低未知州与其余 25 州 2010–2024 年 +3.661% 与 +3.869%。Person-level composition 三段（3,105 名行人 14.72%、PEDS 4,019 差异 914、Table A3 与 Figure 3A 引用）。Roadway functional class 小标题与首段起排。
- 第 9 页：道路功能等级细节（州际公路 3,001 起 39.60%、合计 48.51% 对全致命事故 16.91%、城市 61.77%、乡村 38.10%、剩余三类 8+1+1、照明 3,698 起 48.80%、2024 年 471 与 290），Sensitivity analyses 段（表 A6 各情景与 2010–2011 排除结果），Discussion 标题与 Principal findings 起排。无断行错位。
- 第 10 页：Principal findings 余句，Work-zone type coding as a measurement problem 两段（全工作区分母 84.79% 至 58.32%、已知类型分母 −0.021%、德州 40.00% 至 1.08%、Ullman and Scriba 2004、两种解释及主解释依据）。段内编号与百分比显示正常。
- 第 11 页：测量问题尾段（2010–2024 趋势排除流行年、2009、code 8 与三州后稳健），Vulnerable road users and the roadway environment 三段（行人 3,105 与 156、两种模型 p=0.099 与 p=0.051、Thomas et al. 2023、Rahman et al. 2022、Islam 2022、Islam 2024、Hoque et al. 2026）。引用格式统一。
- 第 12 页：Implications for monitoring, reporting, and policy 两段（三项措施、29.4% 差异、2002 峰值与 28.3%），Comparison with prior literature 两段（Weng and Meng 2011、Das et al. 2023、Viano 2025/2026、22.9±38.6% 与 60.0±7.9%）。无文字溢出。
- 第 13 页：比较段余句，Limitations 一段九项局限完整，Conclusions 一段收束，Acknowledgments 与 Funding 起排。无裁切。
- 第 14 页：Disclosure statement、Use of generative AI、Data availability statement（含方括号占位符 `[PUBLIC_REPOSITORY_URL_TO_BE_INSERTED_AFTER_REPOSITORY_CREATION]`，跨行折排为 CREATIO 与 N]），References 标题与前 12 条（Adeel 2024 至 Rathnasiri 2024）起排，悬挂缩进正常。
- 第 15 页：References 余 10 条（Shita 2025 至 Yang 2015）完整，Tables 标题，Table 1 表题、表头、9 个年份行（2000 至 2024）与 Note 完整同页，无跨页断表。页面下部留白，Table 2 整体移至下一页。
- 第 16 页：Table 2 表题、表头、8 行趋势数据与 Note 完整同页（列宽适配，CI 与 IRR 数值右对齐，无截断）。Figure captions 标题与 Figure 1、Figure 2、Figure 3 三段图注完整，图注下说明段（Figure1.tif 至 Figure3.tif 600 dpi 与 figure_sources.json）完整。Appendix 指针段写明 Appendix Tables A1–A7 在独立文件。

## 二、Appendix 逐页记录（5 页）

- 第 1 页：Appendix 标题、主稿题名、说明段（Manuscript_en_v2_TrafficInjuryPrevention.md），Table A1（25 个年份行，6 列，表头灰底）完整同页，Note 含 11 项外源核对全部数值。表头与行线完整，无错位。
- 第 2 页：Table A2（6 个五年段行）完整同页，Table A3（6 类人员行，7 列，95% CI 列换行可读）与 Note（PEDS 4,019 与 192 对比 3,105 与 156），Table A4（州级类型编码指标，14 行）起排。
- 第 3 页：Table A4 余行（州固定效应 +1.540、双向固定效应 F(24, 36)=2.44、Spearman 0.517），Table A5（20 行趋势，含三个比较系列与份额系列），Table A6 表题、表头与前 3 个情景行起排，行高随文本换行适配。
- 第 4 页：Table A6 续页，表头自动重复，余下 15 个情景行（含排除 2010–2011 四项）完整。Table A7 表题、表头与前 10 行（功能等级 8 行与城乡 2 行）起排。列宽与数值对齐无异常。
- 第 5 页：Table A7 续页，表头重复，剩余城乡残差 3 行与照明 6 行、Note（7,578 与 358,460、三小类 8+1+1、卡方值、2024 年分布）完整。表格结束后页面余白，无文字缺失。页码 Page 1 of 5 至 Page 5 of 5 连续。

## 三、发现与处理

1. 占位符（已知待办，未在本轮修）：主稿第 14 页 Data availability statement 含 `[PUBLIC_REPOSITORY_URL_TO_BE_INSERTED_AFTER_REPOSITORY_CREATION]`。这是公开仓库尚未创建时预留的 URL 占位符，属待办内容而非版面缺陷。公开仓库创建并匿名回读一致后必须回填真实 URL 并重过本门禁，回填前不得投稿。自动扫描确认两份 PDF 仅此 1 处占位符，无 TODO、TBD、??? 残留。
2. 跨页长表：Appendix 表 A6 与表 A7 跨页，表头行自动重复，行不跨页，未出现表题孤立或行截断。主稿 Table 1 与 Table 2 均完整同页。
3. 文本抽取核对：`build_gate_a_proof_v2.py` 的 25 项文本检查全部命中（含题名关键词组 state-year discontinuities in work-zone type coding，按去空白归一化匹配以兼容 PDF 折行换行），主稿 16 页与 Appendix 5 页均含全部关键章节、表题与关键数值。
4. 图件未嵌入主稿：按 Traffic Injury Prevention 投稿惯例，图件为独立 600 dpi TIF 文件，主稿保留 Figure captions 节。三张图已在前轮用 read_image 目检，本门禁核对了主稿图注与页面上屏一致。
5. 版式定位说明：本次为 Gate A 内部审阅稿（A4，12 pt，1.15 倍行距，单栏），不是最终期刊投稿排版。正式投稿排版待门 B 复评、门 C 与公开仓库完成后按 T&F 官网最新 Instructions for Authors 制作并重新过门 A。

## 四、自动检查与结论

- 自动检查 `gate_a_layout_check_v2.json`：主稿 16 页、Appendix 5 页，全部 A4（595.3×841.9 pt），越出页面边界的文本块 0 个，图线边界 0 个越界，占位符命中 1 处（第 14 页数据可用性 URL 占位符）。
- 文本抽取核对 25 项全部命中（题名、各主要章节、Table 1、Table 2、Figure 3、Appendix 指针与关键数值 18,884、21,092、32.90 等），无缺节缺表。
- 21 页逐页目检完成，未见整段正文塞入表格、图件缺失、表头错位、文字裁切、公式溢出、页眉页脚异常或空白页。
- 对主稿与 Appendix 复跑 gate_text 此前记录均为 FAIL 0 / WARN 0，本轮稿件与附录未改动，哈希一致。

结论：门 A 渲染目检对当前英文稿 v2 与 Appendix 判 PASS（21 页已看）。第 14 页数据可用性 URL 占位符为已知待办，须在公开仓库创建后回填并重新渲染复检，回填前不得进入投稿环节。
