# 中途状态（不是交付件；正式报告和检索日志还没有生成）

## 初步答案（第二轮候选没有核完，可能变动）
1. 轨迹预测领域：到目前没找到“冻结预测器上选邻车/对象，对同信息输出修正”的比较。还不能写成“确认没有”。
2. 其他领域有 A 级先例。已核 28 张 A 卡；已读到正文的最早一篇是 Phipps 等，arXiv 2020-09-29（风电概率预测）。
3. 只读过搜索摘要的更早线索：Bouveresse 等 1996，Analytical Chemistry 68(6) 982-990，doi 10.1021/ac9510595。摘要说比较“修正预测值”与“修正光谱”，并给出判断前者能否代替后者的工具。正文闭源，不能定级；读到正文后可能成为最早的 A。
4. D 级：Verkade 2015 博士论文讨论部分、2611.23886 命题 5、2606 之后的审计类文章等，见 c6_D.txt 与 c7_round2.txt。
5. 十三篇点名论文：11 篇读过正文，都没有这种比较；ARNet、Who are my neighbors? 未能访问。

## 没做完
- 第二轮工作流 wf_e9f85919-573：8 个子代理返回 5 个，其余 3 个（g4_llm、g5_vision、g8_ab_cites）没有返回。续跑用 resumeFromRunId，已返回的走缓存。
- 已看过对照原文、还没写卡：mcal、ranjbar2021rfl、pane2019tud、x2026beyondactres、auer2025cosmic、li2026backtostructure、x2025timeindexed、x2026cover、cumani2023datanorm、lignin2022nir、pls2019subspace、zhao2019ctai、biores2022wang（都按 B 记）。
- 还没核对：`python -I tools/newcand.py` 列出的约 25 篇。先看 sandwich2026residuals（子代理称最接近 A）、fastplast2026、saadatnejad2022deposit、a260809541、wang2026coopuq。
- bahari2021injecting：子代理记 B，我先前读后记“没有输入选择”，要回原文对一次。
- C 级已满 15 张。
- 四个手写章节里只写了 sec2_note.md；其中的 A 级说明要补 AdaPTS（c5 取自结论句）。
- 检索日志 JSON、分范围分母（tools/denoms.py）、整体校验脚本、两份文件的 SHA-256。
- 日志里要补：我自己做的 WebSearch 共 13 次（先前 4 次，本段 9 次：轨迹 2、同信息对照 1、近红外 6；其中 1 次 extended）。
