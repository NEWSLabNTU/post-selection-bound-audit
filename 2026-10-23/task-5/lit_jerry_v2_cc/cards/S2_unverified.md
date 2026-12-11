# S2 未核实或书目矛盾条目

日期：2026-11-10。

## 1. 书目信息矛盾

| 条目 | 矛盾内容 | 处理 |
|---|---|---|
| S2-B1 Audibert, Bubeck, Munos, *Best Arm Identification in Multi-Armed Bandits*, COLT 2010 | mlanthology 页面（已打开）列三位作者；搜索结果摘要称 HAL 记录 hal-00654404 只列 Audibert 与 Bubeck。HAL 页面被反爬拦截，无法确认。 | 卡片按 mlanthology 写三位作者；主代理复核时请对照 COLT 2010 原始 PDF。 |
| S2-B2 Kalyanakrishnan et al., LUCB, ICML 2012 | 页码：作者主页条目（已打开）为 655–662；搜索结果称 typeset.io 列 227–234。出版地：BibTeX 写 Edinburgh，出版社地址写 New York。 | 卡片采用 655–662。 |
| S2-09 Carpentier & Valko, *Extreme bandits* | arXiv 记录 2604.24545 的提交日期是 2026-04-27，但 comments 写 NeurIPS 2014；属于后补上传，引用年份应写 2014。页码 1089–1097 只来自搜索结果（DBLP/researchr 未打开）。 | 卡片注明；页码未核实。 |
| S2-11 COMBO | 论文内部：pest control 正文写 21 个站点，补充材料写 25 个变量（经 WebFetch 抽取发现，未人工复核）。 | 卡片未采用该数字作结论。 |
| S2-12 CASMOPOLITAN | 论文内部：墙钟加速在 Table 1 约 3×，正文写 "2-3 times"，附录写 "22-33 times"（经抽取发现）。 | 卡片只引用 Table 1 的数值。 |
| S2-17 SUPG | 论文内部：朴素方法失败率 Section 6.2/Figure 5 为"up to 75%"，Section 5.1 为"up to 80%"（经抽取发现）。 | 卡片采用 Figure 5 的 75%，并注明。 |

## 2. 未能核实（标 [记忆]，不得当作已核实引用）

| 条目 | 状态 |
|---|---|
| David H. Wolpert, William G. Macready, *No free lunch theorems for optimization*, IEEE Transactions on Evolutionary Computation 1(1):67–82, 1997, DOI 10.1109/4235.585893 | 书目与 DOI 只来自搜索结果；IEEE Xplore 页面抓取为空。内容为 [记忆]：对所有目标函数取平均时任意两个黑箱搜索算法表现相同。未做卡片。 |
| S2-03 Karnin et al. 的 Sequential Halving 固定预算误差界（[记忆] 形如 3·log₂n·exp(−T/(8·H₂·log₂n))） | 只打开了 PMLR 摘要页，公式未见，未写入卡片正文。 |
| S2-01 的会议（[记忆] AISTATS 2016）、S2-04 的会议（[记忆] ICML 2013）、S2-08 的会议（[记忆] ICML 2017）、S2-18 的会议（[记忆] SIGMOD 2021）、S2-B3 的会议（[记忆] COLT 2014） | arXiv 页面均未列出会议信息。 |
| S2-16 Graff et al. 的期刊版本（[记忆] Chemical Science 2021） | arXiv 页面只给出 DOI 10.1039/d0sc06805e；RSC 页面 HTTP 403。卷期页码未核实。Table S1–S8 的数字经 ar5iv 页面抽取，其中标 * 的富集因子是抽取模型自行相除得到的，卡片未采用。 |
| S2-06 Munos 2011 的页码 783–791 | 只来自搜索结果。正文（DOO/SOO 的速率、近优维数定义）未读。 |
| S2-07 de Freitas et al. 的具体正则性假设 | 只读了摘要；ar5iv 无 HTML。 |
| S2-14 中 ICML 2017 论文的页码（PMLR 70:1714–1723）与作者表（六人） | 只来自搜索结果；打开的是 arXiv 1811.08871（四位作者的综述版）。 |
| S2-15 的 JMLR 卷号 | JMLR 页面出现在搜索结果里但未打开；arXiv HTML 页眉含 "21 2020"。 |
| Roman Garnett et al., *Bayesian Optimal Active Search and Surveying*, ICML 2012（arXiv 1206.6406） | 未打开，只经 S2-14 与搜索结果转述。未做卡片。 |
| Cicirello & Smith 2005；Streeter & Smith 2006（max-k-armed bandit） | 未打开，只经 S2-09 转述。未做卡片。 |
| Land & Doig 1960；Lawler & Wood 1966（分支定界） | 未打开。未做卡片。 |

## 3. 核实方式的局限

- 所有 [核实] 都通过 WebFetch 的页面抽取完成；抽取由小模型执行，可能有转述误差。带"前 100,000 字符"标注的卡片没有读到页面尾部（通常是附录与参考文献）。
- 卡片中的英文引句来自抽取结果，其中 S2-06、S2-13、S2-17、S2-03、S2-04 的引句是句子片段；S2-14 的引句超过 15 词，引用前需截短并对照原文。
- 两个 arXiv PDF（1502.07943、2012.07127）被工具自动保存到会话的 tool-results 临时目录（不在交付目录内），未能读取，也未使用。
