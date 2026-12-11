# VERIFY_LOG：主代理抽查核实记录

日期：2026-11-10。执行：主代理。

## 1. 做法

- 抽样：`tools\sample_cards.py`。去重后共 99 张卡片（S1-19 并入 S2-17，S5-07 并入 S3-01，S6-06 并入 S4-14）；用 `random.Random(20261110).sample` 抽 ⌈99/3⌉ = 33 张，再并上全部 23 张 A 级卡片（S1–S6），合计 50 张。
- 抽中的 33 张：S1-18 S2-02 S2-03 S2-05 S2-06 S2-09 S2-11 S2-12 S3-03 S3-05 S3-06 S3-10 S3-12 S3-16 S4-01 S4-04 S4-07 S4-12 S4-13 S4-14 S4-15 S4-16 S5-03 S5-10 S5-11 S6-01 S6-02 S6-04 S6-10 S6-11 S6-14 S6-S1 S6-S2。
- 另加的 A 级 17 张：S1-01 S1-02 S1-04 S1-05 S1-16 S2-01 S2-08 S2-16 S2-17 S2-18 S3-01 S3-02 S3-04 S4-02 S4-03 S4-05 S5-06。
- 取页：`tools\verify_fetch.py` 用 `urllib` 直接打开每张卡片所列页面（arXiv 摘要页、arXiv HTML 或 ar5iv 正文、出版方页面），去掉 HTML 标签后对卡片上的关键数字和书目做**正则字面匹配**，并由主代理看命中处的上下文。这与子代理的做法不同：子代理读的是 WebFetch 小模型的转述，这里匹配的是页面原文。
- 共取 92 个页面，全部 HTTP 200，没有触发重试。没有打开或保存任何 PDF。
- 局限：①字面命中只说明该字符串出现在页面上；凡是数字，主代理都看了上下文，下表“主代理判断”写的是看过上下文后的结论；②图里的数值读不到；③每张卡只核了表中列出的几项，没列的项仍是子代理的 [核实] 等级；④S7 的 13 张卡片由主代理自己做，A 级 3 张（S7-01、S7-02、S7-03）另开了正文做匹配，记录在 `cards\S7.md` 各卡的“核实状态”里，不在下表。

## 2. 汇总

- 50 张中：关键项与卡片一致 34 张；部分核到、部分仍未核 13 张；发现需要更正 3 张。
- 需要更正的三处：
  1. **S4-05（Molchanov 2017）**：卡片把 Taylor 准则对 oracle 的逐层 Spearman 写成 0.73–0.81、跨层未归一化写成 0.14–0.37，只覆盖了五个网络/数据集组合中的三个。按表 1 全部五组：逐层 0.58–0.81，跨层未归一化 0.02–0.37，加逐层 ℓ2 归一化 0.55–0.78。报告与 `PAPER_CARDS.md` 采用更正后的数字。
  2. **S1-01（PPI）**的引文、**S3-10** 的引文在所开页面上没有命中，作废。
- 由 [记忆] 升为 [核实] 的书目：ContextCite = NeurIPS 2024（论文集页）；Everest（S2-18）= SIGMOD ’21（正文页眉）；Zhang & Nanda（S4-15）= ICLR 2024（arXiv comments）；PKL（S6-10）= CVPR 2020（arXiv comments）；Extreme bandits = NeurIPS 2014（arXiv comments）。
- 仍为 [记忆] 的会议/期刊：PPI=Science、Active Statistical Inference=ICML 2024、Stratified PPI=NeurIPS 2024、S2-01=AISTATS 2016、LIPO=ICML 2017、IG=ICML 2017、Wayformer=ICRA 2023、KING=ECCV 2022、S6-11=IV 2022、Nanda 博客的年份。这些都不影响报告结论。
- 对初版报告四个 [记忆] 点的核实结果：
  - ContextCite 的会议：NeurIPS 2024，主代理核实（论文集页）。
  - Koh & Liang 的表述：主代理核实正文——对一个测试点、影响最大的 500 个训练点逐个移除并重训，预测与实际变化 “matched closely”；非凸 CNN 上 Pearson R=0.86。
  - Zhang et al. CVPR 2022 的优化手段：主代理核实正文——白盒 PGD，黑盒 PSO（10 个粒子，最多 100 次迭代）。
  - TracIn 的具体形式：S4-10 **没有被抽中**，主代理没有复核；采用子代理的 [核实]（TracInCP 为各 checkpoint 上学习率加权的梯度内积之和，§3.3 式 1）。

## 3. 逐卡记录

| 卡片 | 抽中方式 | 打开的页面数 | 字面命中/检查项 | 未命中的检查项 | 结论 | 主代理判断 |
|---|---|---:|---:|---|---|---|
| S1-01 | A 级 | 2 | 8/9 | quote | 有更正 | Table 2 的 316/799、5569/6653 在 HTML v4 字面命中；附录 B（finite population）与 Corollary B.1 命中。卡片的引文 “no assumptions on the machine-learning algorithm” 在摘要页和 HTML 里都没有命中，**该引文作废**，报告不用。“Science”的命中来自页面上的 ScienceCast 链接，不是期刊信息，期刊仍为 [记忆]。 |
| S1-02 | A 级 | 2 | 4/4 | — | 一致 | 题目、作者、“power tuning”、引文命中。卡片写明正文无数值表，本次未另核。发表处仍未找到。 |
| S1-04 | A 级 | 2 | 6/7 | ICML in comments | 部分核到 | §8 的四个数（>85%、>70%、约 25%、>80%）命中，上下文与卡片一致。arXiv comments 里没有 ICML，会议仍为 [记忆]。 |
| S1-05 | A 级 | 2 | 6/7 | NeurIPS in comments | 部分核到 | “300 个人工评分约等于经典方法 600 个”命中（上下文：StratPPI Heur.，2 倍）。卡片里“区间宽度缩减提高约 10 个百分点”的写法没有核。arXiv comments 里没有 NeurIPS，会议仍为 [记忆]。 |
| S1-16 | A 级 | 2 | 7/7 | — | 一致 | ACL 2020（comments）、Theorem 1、“negatively biased”、“biased under weak conditions”、n=20 时覆盖率降到 0.7、1,000,000 次蒙特卡洛，全部命中。卡片引文的逗号位置与原文略有出入（原文无逗号），报告引用时按原文。 |
| S1-18 | 抽样 | 1 | 3/3 | — | 一致 | NeurIPS 2020 论文集页：题目、两位作者命中。 |
| S2-01 | A 级 | 2 | 4/5 | 2n+1 | 部分核到 | 题目、作者命中；正文 “we can never verify that an arm is the best arm” 一句命中，支持卡片的论述。“2n+1 次观测”没有命中（可能是公式排版），未核。AISTATS 2016 仍为 [记忆]。 |
| S2-02 | 抽样 | 2 | 5/5 | — | 一致 | JMLR 18 (2018) 1–52、5×–30×、70× 命中。 |
| S2-03 | 抽样 | 1 | 4/4 | — | 一致 | PMLR 28(3):1238–1246、题目、“doubly-logarithmic” 命中。 |
| S2-05 | 抽样 | 1 | 3/3 | — | 一致 | COLT 2016（comments）、题目、“tight lower bound” 命中。Theorem 1 的公式未核。 |
| S2-06 | 抽样 | 1 | 3/3 | — | 一致 | NIPS 2011 论文集页：题目、作者、“locally smooth” 命中。 |
| S2-08 | A 级 | 2 | 5/5 | — | 一致 | 题目、作者、LIPO/AdaLIPO、引文 “covering the whole input space” 命中。Lemma 9、Proposition 5/6 的内容未逐条核。ICML 2017 仍为 [记忆]。 |
| S2-09 | 抽样 | 1 | 3/3 | — | 一致 | arXiv 2604.24545 的 comments 写明 NeurIPS 2014；题目、作者命中。 |
| S2-11 | 抽样 | 2 | 4/4 | — | 一致 | NeurIPS 2019（comments）；Table 1 的 21.28 与 21.37 命中。 |
| S2-12 | 抽样 | 2 | 4/5 | 1130 | 一致 | ICML 2021（comments）；Table 1 的 1130±80 s 对 3330±50 s 命中（1130 在页面里是粗体数学字符，首轮正则没匹配到，人工看上下文确认）；250 次查询命中。 |
| S2-16 | A 级 | 2 | 9/9 | — | 一致 | DOI 10.1039/d0sc06805e 命中；97.7%、87.9%（top-50000，评估 2.4%）、94.8%、51.6%、66.8%、94.9% 全部命中，上下文与卡片一致。期刊卷期仍未核。 |
| S2-17 | A 级 | 2 | 6/6 | — | 一致 | PVLDB 2020（journal ref）；“up to 30x”、“fail as much as 75% of the time”、importance sampling、“catastrophically fail” 命中。与 S1-19 是同一篇，已合并。 |
| S2-18 | A 级 | 2 | 6/6 | — | 部分核到 | 摘要 14.3×–20.6× 命中；正文页眉写明 SIGMOD ’21（卡片原标 [记忆]，现已核实）；0.16%–0.76% 的帧被 oracle 处理命中；“precision over 0.9” 命中。“分数误差 <0.1”未核。 |
| S3-01 | A 级 | 3 | 8/8 | — | 一致 | NeurIPS 论文集页写明 Advances in Neural Information Processing Systems 37 (NeurIPS 2024) Main Conference Track——**初版标 [记忆] 的会议已由主代理核实**。正文：32 次消融、“Leave-one-out is an oracle for the top-k log-probability drop metric”、引文命中。与 S5-07 是同一篇，已合并。 |
| S3-02 | A 级 | 3 | 8/8 | — | 一致 | arXiv 与 PMLR 两个题目都命中（确实不同，见 UNVERIFIED）；PMLR 162:9525–9587；Spearman ρ=0.98 与 0.94、300,000 与 1,500,000 个模型命中。 |
| S3-03 | 抽样+A | 2 | 4/4 | — | 部分核到 | 题目、PMLR 267:28878–28903、摘要 “up to 20%” 命中。卡片已说明 R² 数值未读到，本次也没有核。 |
| S3-04 | A 级 | 2 | 4/5 | 10x | 一致 | 摘要：比边际归因方法高 20%、比 SPEX 少 10× 推理，命中（首轮正则因 LaTeX 写法没匹配，人工确认）；NeurIPS 2025 页面写 “Spotlight Poster”。 |
| S3-05 | 抽样+A | 2 | 6/7 | exhaustive/brute | 一致 | NeurIPS 2024（comments）；Theorem 3.5、amplification、cancellation、adaptive greedy 命中；正文称枚举全部子集是指数复杂度。全文没有出现 “exhaustive” 或 “brute-force”，与卡片“未见与穷举最优对比”相容（卡片已说明附录 C 未读）。 |
| S3-06 | 抽样 | 1 | 3/3 | — | 一致 | ICML 2024（comments）；摘要 “no better than random selection” 命中。正文仍未读。 |
| S3-10 | 抽样 | 2 | 3/4 | quote | 有更正 | JMLR 23(43):1–46、题目、作者命中。卡片的引文 “providing a factor of two improvement over the naive approach” 在 arXiv 摘要页没有命中，**该引文作废**。 |
| S3-12 | 抽样 | 2 | 5/5 | — | 一致 | PMLR 151:8780–8802；表 1 平均值行的 0.458、0.411、0.178 命中。 |
| S3-16 | 抽样 | 3 | 7/7 | — | 一致 | NeurIPS 2024 页面题目命中；“unbiased”、0.81 对 0.58、512 个 KernelSHAP 样本与 1M 样本真值命中。 |
| S4-01 | 抽样 | 1 | 4/4 | — | 部分核到 | 博客题目、引文、LayerNorm 一节命中。页面里出现的 “Feb-March 2022” 指作者在 Anthropic 做该项目的时间，**不是发帖年份**；发帖年份仍为 [记忆]。 |
| S4-02 | A 级 | 2 | 8/8 | — | 一致 | 题目、作者、GradDrop、“two classes of failure modes”、attention saturation、cancellation、Welch t 检验、“Cost of verified recall” 命中。arXiv 摘要页没有 comments 字段，会议未列。卡片已说明定量结果只在图里，本次也没有读图。 |
| S4-03 | A 级 | 2 | 5/5 | — | 一致 | NeurIPS 2023 ATTRIB Workshop（comments）；R²=0.27、最佳拟合线斜率 0.531、引文命中。 |
| S4-04 | 抽样+A | 2 | 7/7 | — | 一致 | COLM 2024（comments）；“Pearson correlation … consistently high (above 0.8)”命中；精确 patching 回路 faithfulness 超过 0.8 而 EAP/EAP-IG 停在较低水平命中；m=5、51% 命中。 |
| S4-05 | A 级 | 2 | 13/13 | — | 有更正 | ICLR 2017（comments）。主代理把 ar5iv 上的表 1 整段取出按列重排，Taylor 列为：逐层 0.77（AlexNet/Flowers）、0.73（VGG-16/Birds）、0.81（AlexNet/Birds）、0.60（VGG-16/Flowers）、0.58（AlexNet/ImageNet）；跨全部层不归一化 0.37、0.14、0.37、0.02、0.11；加逐层 ℓ2 归一化 0.75、0.73、0.78、0.70、0.55。**卡片只列了前三个数据集，范围写窄了**。更正为：逐层 0.58–0.81，跨层未归一化 0.02–0.37，归一化后 0.55–0.78（与初版报告的三个区间一致）。 |
| S4-07 | 抽样 | 2 | 8/8 | — | 一致 | PMLR 70:1885–1894；“the predicted and actual changes matched closely”、500 个训练点、Pearson R=0.86、SmoothHinge t=0.001 时 R=0.95 命中。初版标 [记忆] 的表述现在可以写成：只对一个测试点、影响最大的 500 个训练点做了 LOO 重训对比。 |
| S4-12 | 抽样 | 2 | 4/5 | ICML | 部分核到 | 题目、三位作者（Sundararajan、Taly、Yan）、引文 “20 and 300 steps” 命中。arXiv 摘要页没有 ICML，会议仍为 [记忆]。 |
| S4-13 | 抽样+A | 2 | 8/8 | — | 一致 | 题目、作者、top-k 256 与 batch 512、one-hot 梯度、88% 与 57%、引文命中。会议未核。 |
| S4-14 | 抽样 | 2 | 8/8 | — | 一致 | CVPR 2022（comments）、“more than 150%”、白盒 PGD、黑盒 PSO、粒子数 10、最大迭代 100、ADE/FDE 平均上升 167%/150% 命中。**初版标 [记忆] 的优化手段已由主代理核实**。与 S6-06 是同一篇，已合并。 |
| S4-15 | 抽样 | 2 | 5/5 | — | 一致 | ICLR 2024（comments；卡片原标 [记忆]，现已核实）；4.33×、1.22×、引文命中。 |
| S4-16 | 抽样 | 2 | 5/5 | — | 一致 | 题目；56.94 / 62.47 / 80.08、232.5 s 命中。 |
| S5-03 | 抽样 | 1 | 2/2 | — | 一致 | 题目、12.1X（median）命中。会议仍未核。 |
| S5-06 | A 级 | 2 | 9/10 | venue ICLR? | 部分核到 | 题目、作者、>300×、Pearson 0.94 与 0.88、R=0.97、85% recall、KV 缓存约 1.6×、“half of the FLOPs”、“ignoring … numerical error … lossless”与实际有小数值差命中。发表处在页面上没有找到，仍未核。 |
| S5-10 | 抽样 | 1 | 2/3 | ICRA | 部分核到 | 题目、early fusion 命中。arXiv 摘要页没有 ICRA，会议仍为 [记忆]。 |
| S5-11 | 抽样 | 1 | 2/2 | — | 一致 | 题目、ECCV 2024（comments）命中。 |
| S6-01 | 抽样+A | 3 | 13/14 | swap/replace? | 部分核到 | NeurIPS 2026 poster 页题目为 “Right Results, Wrong Reasons: Auditing Behavioral Reliance in Motion Forecasting”，LOO 的表述命中。项目页：Spearman ρ∈[0.003, 0.033]、LOO top-1 与 Monte Carlo Shapley top-1 一致 49.4%（AV2）/48.9%（Waymo）、chance≈4%、按距离或注意力排序约 0.20、Δ_i 用 minADE6 定义，命中。数据卡：2,685,450 行与 5,573,080 行命中；卡片写的“跨模型 ρ 0.026”在数据卡里只匹配到一个数据值（−0.026645），**没有核到**，项目页写的是 ρ≈0.02。项目页全文没有出现 swap / replace 字样。**论文正文仍未读**（OpenReview 未打开）。 |
| S6-02 | 抽样 | 2 | 5/5 | — | 一致 | 题目、作者、81 帧、4016 个 query、引文命中。 |
| S6-04 | 抽样 | 2 | 5/6 | ECCV | 部分核到 | Table 2 的 82.50、66.67、68.33 与 180 秒预算命中。arXiv 摘要页没有 ECCV，会议仍为 [记忆]。 |
| S6-10 | 抽样 | 2 | 3/3 | — | 一致 | CVPR 2020 poster（comments；卡片原据检索结果，现已核实）；引文命中。 |
| S6-11 | 抽样 | 2 | 4/5 | IV 2022 | 部分核到 | 0.627、0.90、0.21 命中。arXiv 摘要页没有 IV 2022，会议未核。 |
| S6-14 | 抽样 | 2 | 3/3 | — | 一致 | 题目、作者、引文命中。 |
| S6-S1 | 抽样+A | 1 | 7/9 | DOI ...552；swap/replace? | 部分核到 | Zenodo 记录页：题目、946 scenes per seed、“Exhaustive subset analysis”、1.844 m、16,832 参数、Embargoed 命中。页面显示的 DOI 是 10.5281/zenodo.23266553；10.5281/zenodo.23266552 在页面上没有出现。记录描述全文没有出现 swap / replace 字样。全文、代码仍不可读。 |
| S6-S2 | 抽样 | 1 | 4/4 | — | 一致 | 题目、ApproShapley、“scenes with at most 24 agents, for compute reasons”（Table III 标题）、引文命中。 |

## 4. 打开的页面清单

| 卡片 | URL | HTTP | 页面文本字符数 |
|---|---|---|---:|
| S1-01 | https://arxiv.org/abs/2301.09633 | 200 | 4,477 |
| S1-01 | https://arxiv.org/html/2301.09633v4 | 200 | 122,021 |
| S1-02 | https://arxiv.org/abs/2311.01453 | 200 | 4,149 |
| S1-02 | https://arxiv.org/html/2311.01453v2 | 200 | 71,623 |
| S1-04 | https://arxiv.org/abs/2403.03208 | 200 | 4,554 |
| S1-04 | https://arxiv.org/html/2403.03208v3 | 200 | 82,327 |
| S1-05 | https://arxiv.org/abs/2406.04291 | 200 | 4,974 |
| S1-05 | https://arxiv.org/html/2406.04291v2 | 200 | 69,519 |
| S1-16 | https://arxiv.org/abs/2004.13705 | 200 | 4,249 |
| S1-16 | https://ar5iv.labs.arxiv.org/html/2004.13705 | 200 | 27,132 |
| S1-18 | https://proceedings.neurips.cc/paper/2020/hash/e96c7de8f6390b1e6c71556e4e0a4959-Abstract.html | 200 | 1,756 |
| S2-01 | https://arxiv.org/abs/1502.07943 | 200 | 4,529 |
| S2-01 | https://ar5iv.labs.arxiv.org/html/1502.07943 | 200 | 49,743 |
| S2-02 | https://arxiv.org/abs/1603.06560 | 200 | 4,947 |
| S2-02 | https://ar5iv.labs.arxiv.org/html/1603.06560 | 200 | 136,303 |
| S2-03 | https://proceedings.mlr.press/v28/karnin13.html | 200 | 5,716 |
| S2-05 | https://arxiv.org/abs/1602.04589 | 200 | 4,005 |
| S2-06 | https://proceedings.neurips.cc/paper/2011/hash/7e889fb76e0e07c11733550f2a6c7a5a-Abstract.html | 200 | 1,565 |
| S2-08 | https://arxiv.org/abs/1703.02628 | 200 | 4,362 |
| S2-08 | https://ar5iv.labs.arxiv.org/html/1703.02628 | 200 | 96,263 |
| S2-09 | https://arxiv.org/abs/2604.24545 | 200 | 4,050 |
| S2-11 | https://arxiv.org/abs/1902.00448 | 200 | 5,153 |
| S2-11 | https://ar5iv.labs.arxiv.org/html/1902.00448 | 200 | 68,993 |
| S2-12 | https://arxiv.org/abs/2102.07188 | 200 | 4,533 |
| S2-12 | https://ar5iv.labs.arxiv.org/html/2102.07188 | 200 | 118,362 |
| S2-16 | https://arxiv.org/abs/2012.07127 | 200 | 4,830 |
| S2-16 | https://ar5iv.labs.arxiv.org/html/2012.07127 | 200 | 87,854 |
| S2-17 | https://arxiv.org/abs/2004.00827 | 200 | 4,796 |
| S2-17 | https://ar5iv.labs.arxiv.org/html/2004.00827 | 200 | 80,626 |
| S2-18 | https://arxiv.org/abs/2003.00773 | 200 | 4,473 |
| S2-18 | https://ar5iv.labs.arxiv.org/html/2003.00773 | 200 | 81,716 |
| S3-01 | https://arxiv.org/abs/2409.00729 | 200 | 4,294 |
| S3-01 | https://proceedings.neurips.cc/paper_files/paper/2024/hash/adbea136219b64db96a9941e4249a857-Abstract-Conference.html | 200 | 1,662 |
| S3-01 | https://arxiv.org/html/2409.00729v2 | 200 | 108,158 |
| S3-02 | https://arxiv.org/abs/2202.00622 | 200 | 4,610 |
| S3-02 | https://proceedings.mlr.press/v162/ilyas22a.html | 200 | 5,421 |
| S3-02 | https://ar5iv.labs.arxiv.org/html/2202.00622 | 200 | 183,383 |
| S3-03 | https://arxiv.org/abs/2502.13870 | 200 | 4,914 |
| S3-03 | https://proceedings.mlr.press/v267/kang25a.html | 200 | 6,582 |
| S3-04 | https://arxiv.org/abs/2505.17495 | 200 | 5,516 |
| S3-04 | https://neurips.cc/virtual/2025/poster/118659 | 200 | 3,305 |
| S3-05 | https://arxiv.org/abs/2409.18153 | 200 | 5,237 |
| S3-05 | https://arxiv.org/html/2409.18153v2 | 200 | 110,834 |
| S3-06 | https://arxiv.org/abs/2405.03875 | 200 | 4,470 |
| S3-10 | https://www.jmlr.org/papers/v23/21-0439.html | 200 | 1,866 |
| S3-10 | https://arxiv.org/abs/2104.12199 | 200 | 4,919 |
| S3-12 | https://proceedings.mlr.press/v151/kwon22a.html | 200 | 5,130 |
| S3-12 | https://ar5iv.labs.arxiv.org/html/2110.14049 | 200 | 71,918 |
| S3-16 | https://arxiv.org/abs/2401.15866 | 200 | 4,417 |
| S3-16 | https://neurips.cc/virtual/2024/poster/94625 | 200 | 2,382 |
| S3-16 | https://arxiv.org/html/2401.15866v2 | 200 | 149,906 |
| S4-01 | https://www.neelnanda.io/mechanistic-interpretability/attribution-patching | 200 | 103,548 |
| S4-02 | https://arxiv.org/abs/2403.00745 | 200 | 4,523 |
| S4-02 | https://arxiv.org/html/2403.00745 | 200 | 118,421 |
| S4-03 | https://arxiv.org/abs/2310.10348 | 200 | 4,450 |
| S4-03 | https://arxiv.org/html/2310.10348 | 200 | 19,080 |
| S4-04 | https://arxiv.org/abs/2403.17806 | 200 | 4,963 |
| S4-04 | https://arxiv.org/html/2403.17806 | 200 | 74,072 |
| S4-05 | https://arxiv.org/abs/1611.06440 | 200 | 4,865 |
| S4-05 | https://ar5iv.labs.arxiv.org/html/1611.06440 | 200 | 53,043 |
| S4-07 | https://proceedings.mlr.press/v70/koh17a.html | 200 | 4,671 |
| S4-07 | https://ar5iv.labs.arxiv.org/html/1703.04730 | 200 | 54,229 |
| S4-12 | https://arxiv.org/abs/1703.01365 | 200 | 4,361 |
| S4-12 | https://ar5iv.labs.arxiv.org/html/1703.01365 | 200 | 48,587 |
| S4-13 | https://arxiv.org/abs/2307.15043 | 200 | 5,610 |
| S4-13 | https://arxiv.org/html/2307.15043 | 200 | 83,345 |
| S4-14 | https://arxiv.org/abs/2201.05057 | 200 | 4,736 |
| S4-14 | https://ar5iv.labs.arxiv.org/html/2201.05057 | 200 | 59,192 |
| S4-15 | https://arxiv.org/abs/2309.16042 | 200 | 4,585 |
| S4-15 | https://arxiv.org/html/2309.16042v2 | 200 | 79,940 |
| S4-16 | https://arxiv.org/abs/2502.06852 | 200 | 4,982 |
| S4-16 | https://arxiv.org/html/2502.06852 | 200 | 56,803 |
| S5-03 | https://arxiv.org/abs/2307.14988 | 200 | 4,756 |
| S5-06 | https://arxiv.org/abs/2411.15102 | 200 | 5,059 |
| S5-06 | https://arxiv.org/html/2411.15102 | 200 | 83,774 |
| S5-10 | https://arxiv.org/abs/2207.05844 | 200 | 4,930 |
| S5-11 | https://arxiv.org/abs/2403.15098 | 200 | 4,651 |
| S6-01 | https://neurips.cc/virtual/2026/poster/139732 | 200 | 3,627 |
| S6-01 | https://beyond-accuracy.github.io | 200 | 9,659 |
| S6-01 | https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores | 200 | 15,873 |
| S6-02 | https://arxiv.org/abs/2606.14438 | 200 | 4,471 |
| S6-02 | https://arxiv.org/html/2606.14438v2 | 200 | 66,358 |
| S6-04 | https://arxiv.org/abs/2204.13683 | 200 | 4,815 |
| S6-04 | https://ar5iv.labs.arxiv.org/html/2204.13683 | 200 | 56,694 |
| S6-10 | https://arxiv.org/abs/2004.08745 | 200 | 4,831 |
| S6-10 | https://ar5iv.labs.arxiv.org/html/2004.08745 | 200 | 38,367 |
| S6-11 | https://arxiv.org/abs/2110.03270 | 200 | 4,852 |
| S6-11 | https://ar5iv.labs.arxiv.org/html/2110.03270 | 200 | 43,619 |
| S6-14 | https://arxiv.org/abs/2502.05677 | 200 | 4,687 |
| S6-14 | https://arxiv.org/html/2502.05677v1 | 200 | 51,752 |
| S6-S1 | https://zenodo.org/records/23266552 | 200 | 4,541 |
| S6-S2 | https://arxiv.org/html/2604.03463v2 | 200 | 47,282 |

## 5. 主代理另外核对的本地事实

- `..\cl121_trainspeed_241\REPORT_CL121.md` 第 88 行：`compute_mean_s` 0.1218、`samples_per_s_excl_first3` 848.7、torch 2.11.0+cu128；`PROMPT_CL121_trainspeed_241.md` 第 4、23 行：batch 128、4 个 worker。主代理亲自读过。
- `..\readonly_consumer_binding_20261026\originals\project\unitraj\models\autobot\autobot.py` 第 280–290 行：`social_attn_fn` 把 agent 嵌入直接送入编码层，没有槽位位置编码；第 276 行的 `pos_encoder` 只在时间注意力里用。主代理亲自读过，与 S5 的判断一致。Wayformer 的源码主代理没有复核，采用 S5 的 [核实·源码]。
- 同目录 `unitraj\train.py` 第 4 行：`torch.set_float32_matmul_precision('medium')`。主代理亲自读过。评估脚本是否带同一设置没有核对。
- 这份本机源码副本与服务器上实际使用的版本是否一致，没有核对。

## 6. S7 的 A 级卡片（主代理自己做的）

- S7-01（arXiv 2408.09008）：摘要页全文读过；HTML v3 取回 82,974 字符，目录里 §3 的三类近似与 §4 的四种失效情形命中；数值表没有读。
- S7-02（arXiv 2601.20251）：摘要页全文读过；HTML 取回 98,332 字符，“finite-population” 6 处命中。
- S7-03（arXiv 2607.05046）：摘要页全文读过；HTML 取回 87,264 字符，“control variate” 14 处、“up to 30%” 一句命中。

## 7. 措辞检查（PROMPT 第 7 节的“升级词”）

对主代理写的文件（`REPORT_LIT_JERRY_V2.md`、`cards\S7.md`、`search_logs\S7.md`、本文件、`UNVERIFIED.md` 第 0 节、`cost_table.py`）用正则 `一直|即可|意味着|就是|完整|复现|首次|证明` 查了一遍。
- 首轮命中 4 处，已改写 3 处（报告里的“就是 9,464 万次”“借用即可”，S7-03 的“就是一张矩阵”）。
- 保留 1 处：S7-05 的“摘要称作者给出了证明”，转述的是该文摘要里的 “We prove that …”，主代理读过摘要。
- 本节与 `tools\build_logs.py` 里出现这些词，是因为要列出被检查的词本身。
- 子代理写的 `cards\S1.md` … `S6.md` 里共命中 24 处，主代理逐处看过：“证明”都是转述论文的定理或说明“未证明”；“完整”指完整数据/完整样本或流程齐全；“就是”“即可”出现在标了 [推断] 的句子里或对论文设定的直接描述里（如“本文就是无噪声设定”）；“复现”出自 PyTorch 文档关于可复现性的转述。没有发现超出证据的断言，原文未改。
