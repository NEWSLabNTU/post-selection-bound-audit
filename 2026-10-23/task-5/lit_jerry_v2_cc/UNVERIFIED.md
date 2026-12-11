# UNVERIFIED：未能核实或书目信息矛盾的条目（合并）

日期：2026-11-10。第 0 节由主代理写；其后是各子代理的清单原文（标题降了一级）。

## 0. 主代理汇总：会影响结论或需要用户知道的条目

| # | 条目 | 问题 | 对报告的影响 |
|---|---|---|---|
| M1 | S6-01 Right Results, Wrong Reasons / Beyond Accuracy（NeurIPS 2026） | 论文正文没有读到（OpenReview 返回验证页，没有绕过）。两处题名不同。卡片数字来自项目页与数据卡。它是否报告逐场景 max、是否含替换动作、是否有置信区间，无法从正文确认；项目页全文没有 swap / replace 字样。 | 报告把它当作“删除分量上最接近的已有工作”。新意判断里凡涉及它的句子都限定为“项目页与数据卡所示”。建议用户自己打开 OpenReview 正文核对（第 9 节）。 |
| M2 | S6-S1 Model-aware neighbor selection … LOO sensitivity distillation（Zenodo 软件记录） | 文件禁运到 2027-10-09；只有记录描述。描述里有“每个种子 946 个场景的穷举子集分析”，内容不可读。DOI 在页面上是 …553，cl112 原卡写 …552。 | 作为风险项保留；不能判断它与路线 A 的重叠程度。 |
| M3 | S4-10 TracIn 的具体形式 | 没有被抽中，主代理没有复核；采用子代理的 [核实]。 | 只用于更正初版的一条旁证，不影响结论。 |
| M4 | 没有被抽中的 49 张卡片 | 数字只有子代理（WebFetch 小模型转述）一层核实。 | 报告正文引用的数字尽量取自被抽查的卡片；取自未抽查卡片的数字在报告里标了“未抽查”。 |
| M5 | 纯推理吞吐 | 本机只找到训练步吞吐（`..\cl121_trainspeed_241\REPORT_CL121.md` 第 88 行）。AutoBot 推理、Wayformer 训练与推理都没有实测。 | 算力表用 250 / 1000 / 4000 前向/秒三档【估计】。 |
| M6 | 逐窗 N_w 分布 | 没有登记（`..\cl93_registration_fill\SEVENA_REGISTRATION_v2_DRAFT.md` 第 3 行）；task-5 里没有找到更新的逐窗计数。 | 算力表按 N ∈ {20,30,40,60,80} 做敏感性，不是预测。 |
| M7 | 本机 UniTraj 源码副本与服务器版本是否一致；评估脚本是否带 `set_float32_matmul_precision('medium')`；`remove_outliers` 的取值 | 都没有核对。 | S5 的缓存比例与确定性建议以此为前提，均为【估计】或 [推断]。 |
| M8 | 会议/期刊为 [记忆] 的条目 | PPI=Science；Active Statistical Inference=ICML 2024；Stratified PPI=NeurIPS 2024；Cross-PPI=PNAS；S2-01=AISTATS 2016；LIPO=ICML 2017；IG=ICML 2017；Molchanov 2019=CVPR 2019；Bae et al.=NeurIPS 2022；Wayformer=ICRA 2023；AutoBots=ICLR 2022；KING=ECCV 2022；O'Kelly et al.=NeurIPS 2018；S6-11=IV 2022。PPI++、AutoEval Done Right、AttriBoT、S7-01/02/03 的发表处没有找到。 | 参考文献表里这些条目只写 arXiv，会议名后标 [记忆]。英文 related work 草稿引用它们时只写作者与年份。 |
| M9 | Datamodels 的题目 | arXiv v1 为 “Datamodels: Predicting Predictions from Training Data”，PMLR 为 “Datamodels: Understanding Predictions with Data and Data with Predictions”。两个页面主代理都打开过。 | 参考文献用 PMLR 题目，括注 arXiv 题目。 |
| M10 | S6-03 AdvSim 的 BO 碰撞率 | 子代理报告 Table 6 为 28.5%、Table 2/5/7 为 32.0%，原文内部不一致；主代理没有抽到这张卡。 | 报告不引用这个数字。 |
| M11 | S1-05 的“区间宽度缩减提高约 10 个百分点” | 子代理认为原文记号有歧义；主代理只核了 300 对 600。 | 报告只引用 300 对 600。 |
| M12 | S4-02 AtP* 的定量结果 | 只在图里，子代理和主代理都没有读图。 | 报告只引用它的失效模式与评测协议，不引用数字。 |
| M13 | “无结构的有限集合上找精确最大值必须评估全部元素” | 没有找到把它作为定理陈述的可核实出处（S2 流）。 | 报告把它写成 [推断]（对抗者论证），并引 S2-01 的原句作旁证。 |
| M14 | 没有打开原文的经典文献 | Horvitz & Thompson 1952、Neyman 1934、Särndal et al. 1992、Cochran 1977、Chen & Chen 2000、Cassel–Särndal–Wretman 1976、Wolpert & Macready 1997。 | 不进参考文献表；报告提到时标 [记忆]。 |
| M15 | 滚雪球的覆盖 | GCG 的前向引用只取到前 1,000 条；Everest 的前向引用接口返回 0 条；S6-01、S6-S1 没有 arXiv 号，没有滚雪球。 | “前向引用里没有见到轨迹预测方向的同类工作”这句话的范围相应受限。 |


---

## S1 未能核实或书目存疑的条目

日期：2026-11-10。

### 一、未打开原文的经典文献（全部 [记忆]，不得在报告中标 [核实]）
1. D. G. Horvitz, D. J. Thompson. A Generalization of Sampling Without Replacement from a Finite Universe. JASA 47(260):663–685, 1952. DOI 10.1080/01621459.1952.10483446。DOI 解析到 tandfonline，返回 HTTP 403；只确认了该 DOI 存在并跳转到 tandfonline，题目、卷期页码均为 [记忆]。
2. J. Neyman. On the Two Different Aspects of the Representative Method: The Method of Stratified Sampling and the Method of Purposive Selection. JRSS 97(4):558–625, 1934（Neyman 分配）。未打开，[记忆]。
3. J. Neyman. Contribution to the Theory of Sampling Human Populations. JASA 33:101–116, 1938（两阶段/双重抽样）。未打开，[记忆]。
4. C.-E. Särndal, B. Swensson, J. Wretman. Model Assisted Survey Sampling. Springer, 1992（差分估计量、GREG）。未打开，[记忆]。
5. W. G. Cochran. Sampling Techniques, 3rd ed. Wiley, 1977（双重抽样的回归估计量、分层）。未打开，[记忆]。
6. Y. Chen, H. Chen. A unified approach to regression analysis under double-sampling designs. JRSS-B 62(3):449–460, 2000。只在 arXiv 2411.19908v7 的参考文献列表中见到这条书目，原文未打开。

### 二、已成卡但出版信息未核实
- S1-01 PPI：Science 2023 的卷期与 DOI 未核实（arXiv 页不显示）。
- S1-02 PPI++：正式发表处未找到。
- S1-03 Cross-PPI：PNAS 2024 为 [记忆]。
- S1-04 Active Statistical Inference：ICML 2024 为 [记忆]。
- S1-05 StratPPI：NeurIPS 2024 为 [记忆]。
- S1-11 Dagdoug et al.：arXiv 页只给出相关 DOI 10.1080/01621459.2021.1987250；"JASA"是按 DOI 前缀推断，卷期年份未核实。
- S1-13 Zhou et al.：页面关键词含 "ICML"，是否为 ICML 2025 录用未核实。
- S1-14 AutoEval Done Right：arXiv 页注明 camera-ready，但会议名未显示。
- S1-17 Dodge et al. 2021：Findings of EMNLP 2021 仅来自检索结果中的 Anthology 编号，该页未打开。
- S1-18 Waudby-Smith & Ramdas：arXiv 编号未找到。

### 三、数字需复核
- S1-05：§5.2 中相对 PPI++ 的增益写法（"0.10→0.20" 等）含义有歧义；"300 vs 600 个标注"较明确。主代理复核时请直接看 Figure 2 附近的正文。
- S1-12：由 7–13% 反推 ρ≈0.26–0.36 是本流自行按 1−ρ² 换算的，不是论文数字。
- 所有引号内短语都来自 WebFetch 的抽取结果，非本代理逐字比对原页。

### 四、凭记忆写入、未找到可核实出处的陈述
- "均匀抽 n 个点，至少一个落入最好的 q 比例的概率为 1−(1−q)^n"（常归于 Bergstra & Bengio 2012 的讨论）：JMLR 摘要页没有这句话。
- "带噪声时最大样本均值正偏"（van Hasselt）：摘要页未写偏差方向。
- 极值理论中分布端点估计的文献（Hall 1982、de Haan & Ferreira 2006 等）：本次未检索。

### 五、检索范围内未见（不是"不存在"）
- 对有限集合上确定性函数的最大值，用代理校正并给出有效上界或双侧区间的方法。
- 专门针对"每单元最大值再取总体均值"（mean of per-unit maxima）的 PPI 或调查抽样估计量。


---

## S2 未核实或书目矛盾条目

日期：2026-11-10。

### 1. 书目信息矛盾

| 条目 | 矛盾内容 | 处理 |
|---|---|---|
| S2-B1 Audibert, Bubeck, Munos, *Best Arm Identification in Multi-Armed Bandits*, COLT 2010 | mlanthology 页面（已打开）列三位作者；搜索结果摘要称 HAL 记录 hal-00654404 只列 Audibert 与 Bubeck。HAL 页面被反爬拦截，无法确认。 | 卡片按 mlanthology 写三位作者；主代理复核时请对照 COLT 2010 原始 PDF。 |
| S2-B2 Kalyanakrishnan et al., LUCB, ICML 2012 | 页码：作者主页条目（已打开）为 655–662；搜索结果称 typeset.io 列 227–234。出版地：BibTeX 写 Edinburgh，出版社地址写 New York。 | 卡片采用 655–662。 |
| S2-09 Carpentier & Valko, *Extreme bandits* | arXiv 记录 2604.24545 的提交日期是 2026-04-27，但 comments 写 NeurIPS 2014；属于后补上传，引用年份应写 2014。页码 1089–1097 只来自搜索结果（DBLP/researchr 未打开）。 | 卡片注明；页码未核实。 |
| S2-11 COMBO | 论文内部：pest control 正文写 21 个站点，补充材料写 25 个变量（经 WebFetch 抽取发现，未人工复核）。 | 卡片未采用该数字作结论。 |
| S2-12 CASMOPOLITAN | 论文内部：墙钟加速在 Table 1 约 3×，正文写 "2-3 times"，附录写 "22-33 times"（经抽取发现）。 | 卡片只引用 Table 1 的数值。 |
| S2-17 SUPG | 论文内部：朴素方法失败率 Section 6.2/Figure 5 为"up to 75%"，Section 5.1 为"up to 80%"（经抽取发现）。 | 卡片采用 Figure 5 的 75%，并注明。 |

### 2. 未能核实（标 [记忆]，不得当作已核实引用）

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

### 3. 核实方式的局限

- 所有 [核实] 都通过 WebFetch 的页面抽取完成；抽取由小模型执行，可能有转述误差。带"前 100,000 字符"标注的卡片没有读到页面尾部（通常是附录与参考文献）。
- 卡片中的英文引句来自抽取结果，其中 S2-06、S2-13、S2-17、S2-03、S2-04 的引句是句子片段；S2-14 的引句超过 15 词，引用前需截短并对照原文。
- 两个 arXiv PDF（1502.07943、2012.07127）被工具自动保存到会话的 tool-results 临时目录（不在交付目录内），未能读取，也未使用。


---

## S3 未能核实或书目信息矛盾的条目

日期：2026-11-10。以下条目供主代理并入 `UNVERIFIED.md`。

### 一、书目信息不一致
1. **Datamodels（S3-02）题目不一致。** arXiv 2202.00622 v1 题目为 "Datamodels: Predicting Predictions from Training Data"；PMLR v162 页面题目为 "Datamodels: Understanding Predictions with Data and Data with Predictions"。作者相同。引用时需决定用哪个版本的题目（建议正式引用用 PMLR 题目，并注明 arXiv 题目）。
2. **Shapley-Taylor（S3-18）作者顺序不一致。** arXiv 1902.05622 页：Dhamdhere, Agarwal, Sundararajan；PMLR v119 页：Sundararajan, Dhamdhere, Agarwal。
3. **SPEX（S3-03）作者顺序不一致。** arXiv 页把 Kannan Ramchandran 排在 Bin Yu 之前；PMLR v267 页把 Bin Yu 排在 Ramchandran 之前。另：搜索结果显示同名条目也出现在 ICLR 2025 的某个 workshop 列表中，未打开核实。
4. **Leverage SHAP（S3-09）版本日期。** arXiv abs 页显示当前版本 v3 提交于 2026-10-08（v1 2024-10-02，v2 2025-03-10）。本次读的是 v3 HTML；表 1 数字是否与 ICLR 2025 camera-ready 完全一致未核对。

### 二、会议/期刊未在出版方页面核实（只依据 arXiv comments 字段）
5. **FastSHAP（S3-15）**：ICLR 2022，依据 arXiv comments "ICLR 2022 Camera Ready"。OpenReview 页面返回浏览器验证页，未绕过。
6. **Leverage SHAP（S3-09）**：ICLR 2025，依据 arXiv comments。
7. **Improving KernelSHAP（S3-08）**：AISTATS 2021，依据 arXiv comments；PMLR 卷号页码未查。
8. **KernelSHAP（S3-07）**：NIPS 2017，依据 arXiv comments "To appear in NIPS 2017"；proceedings 页未打开。
9. **MISS（S3-05）**：NeurIPS 2024，依据 arXiv comments；proceedings 页未打开。
10. **Rethinking Data Shapley（S3-06）**：ICML 2024，依据 arXiv comments；只读了摘要，正文与 PMLR 页均未打开，卡片中的方法描述仅来自摘要。
11. **Kernel Banzhaf（S3-14）**：发表会议未能确认。arXiv HTML 关键词行有 "ICML" 字样，但页面没有录用声明；abs 页未单独打开。按预印本引用。

### 三、数值未能取得（在图中，或页面被截断）
12. **ContextCite**：top-k log-probability drop 与 LDS 的数值都只在图 4、图 12–15，文本无数字。附录表 8 上方正文写"91 例中 90 例为 top-1（98.9%）"，表内写 98.8%，两者不完全一致，原因未查明。
13. **SPEX**：faithfulness 的 R² 数值（图 4、附录表 3）、各 n 的样本数（附录表 2）、Rem(r) 的数值（图 6）均未取得。正文 §6.2 关于稀疏度的一处渲染为 "∼10^-100 percent"，疑似渲染错误，须对照 PDF。Rem(r) 的 argmax 在 SPEX 正文里如何求解未见说明（ProxySPEX 附录 A.3 写明用 ILP）。卡片里 n=64 → 27,648、n=1000 → 39,168 是转述模型按论文上界公式代入算的，不是论文报告的数。
14. **ProxySPEX**：各数据集 R² 与特征识别的数值只在图 6、图 7。Discussion 中写 "44 high-dimensional datasets"，疑为 "four" 的笔误。
15. **Datamodels**：引言写"50% 的测试图像少于 200 个点"，§4.1.1 写 "≤250"，两处表述略有出入；未读附录确认。
16. **SHAP-IQ**：实验设置写 d=14，§5.2 图 5 提到 16 个词的实例，不一致；MSE/Precision@10 数值只在图中。
17. **Faith-Shap**：图 4 的误差随样本数曲线无数值；表 4 的数字已取得。卡片中的原文引用来自转述，未逐字对照 PDF。
18. **MISS**：图 4 的"平均实际效应"与"胜率"无数值；附录 C（合成实验、是否含穷举最优对照）未读到。卡片写的是"正文可见部分未见与穷举最优的对比"，不能据此断言全文没有。
19. **Data Shapley**：表 1 附近正文有一处 "50.52" 与表中最大值 0.80 不符，疑为渲染问题。
20. **Explaining by Removing**：§10 实验未读到，精度证据一栏为"未找到"。
21. **Mitchell et al.**：摘要称 RMSE 更低，但 RMSE/MSE 只在图中；卡片引用的表 4 是 discrepancy。
22. **Stochastic Amortization**：分布式估值所用样本数在页面上渲染为 "55"，可能是 "5"；附录 E 的逐估计器评估次数未读到。

### 四、读取方式带来的总体限制
23. 全部正文都是经 WebFetch 的小模型转述读取的，不是直接逐字阅读 PDF。卡片里的数字均来自转述给出的表号/节号，主代理按 PROMPT 第 4 节复核 A 级卡片时，请直接对照原文表格。带引号的原文引用同理，标注了"未逐字对照 PDF"的需要复核。
24. 多篇论文只读了前 100000 字符（见 search_logs/S3.md 的 B 表），附录中的内容没有覆盖。


---

## S4 未能核实 / 书目存疑条目（2026-11-10）

### U-01 When Attribution Patching Lies: Diagnosis and a Second-Order Correction
- 作者（按 NeurIPS 虚拟页）：Luyang Zhang, Jialu Wang
- 出处：NeurIPS 2026 poster（neurips.cc/virtual/2026/poster/154919，本次打开，只有摘要）
- 状态：只核实了虚拟页摘要。OpenReview（forum id 9z06SMMtXu）返回浏览器验证页，未绕过；未找到 arXiv 版本；无任何数字可引。
- 摘要要点（转述）：提出可靠性分数、误差界、以及只需额外一次反向的 Hessian-向量积二阶修正；把主要误差归于下游网络的非线性而不是被 patch 组件处的局部曲率；覆盖 124M–9B 的五个模型族。
- 与我们的关系：题目与"一阶近似何时失效"直接相关，若能读到全文可能升为 A。建议主代理在 S7 滚雪球时再试一次公开来源。

### U-02 Molchanov et al. 2019 的会议信息
- arXiv abs 页（1906.10771）未列会议；CVF open access 页返回 403。"CVPR 2019" 为 [记忆]，本次未核实。

### U-03 HotFlip: White-Box Adversarial Examples for Text Classification（Ebrahimi, Rao, Lowd, Dou；arXiv 1712.06751）
- 本次打开了 ar5iv 正文，但页面未显示会议（[记忆] ACL 2018）。
- 正文没有"一阶估计 vs 逐个精确评估"的精度数字，只有攻击成功率；因此未做卡片，仅在 S4-13 的脉络中提及。

### U-04 MIB: A Mechanistic Interpretability Benchmark（Mueller et al.；arXiv 2504.13151，ICML 2025）
- 只读了 abs 页摘要。摘要称 attribution 与 mask optimization 方法在回路定位上最好，但未给一阶法相对精确 patching 的具体数字；全文未读，未做卡片。

### U-05 需主代理对照 PDF 复核的数字
- S4-05（Molchanov 2017）表 1：抽取工具提示列对齐错乱，AlexNet/ImageNet 行未读出；已录入的 Spearman 值（0.77 / 0.73 / 0.81；跨层 0.37 / 0.14；ℓ2 归一化 0.75 / 0.73 / 0.78）需复核。
- S4-06（Molchanov 2019）表 1：列头有歧义（0.955 / 0.968 / 0.275 对应哪一列）。
- S4-16（EAP-GP）：表 1 与表 4 的 Greater-Than 数字不一致（论文内部）。
- S4-13（GCG）：正文 55% 与表 1 的 57%（LLaMA-2 harmful string）不一致（论文内部）。
- S4-02（AtP*）：定量结果只在图中，本次未读图，无法给出假阴性率或相关系数的数值。

### U-06 部分书目字段为 [记忆]
- S4-01 博客年份（页面只显示 "Feb 4"）。
- S4-09 的 NeurIPS 2022（来自检索结果摘要，论文集页未亲自打开）。
- S4-12 Integrated Gradients 的作者与会议（ar5iv 抽取未返回；abs 页未打开）。
- S4-13 GCG、S4-15 Zhang & Nanda 的正式发表会议。
- S4-14 的 CVPR 2022 仅依据 arXiv 注释（CVF 页 403）。


---

## S5 未能核实的条目（2026-11-10）

### 书目信息未核实或有出入
| 卡片 | 未核实的点 | 现状 |
|---|---|---|
| S5-01 Krypton | SIGMOD 2019 全文（方法细节、实验图表、精确模式在 CPU/GPU 上各自的加速倍数、是否讨论 GPU 批量遮挡） | 两个 PDF 来源（adalabucsd TR、NSF PAR）WebFetch 只取回二进制流；本机没有 PDF 渲染工具，按边界不安装。"最多 5× 精确 / 35× 近似"取自 TODS 扩展版摘要页，不是 SIGMOD 版正文。 |
| S5-03 Sharir & Anandkumar | 发表处 | arXiv 页未列会议。搜索结果里有 icml.cc/virtual/2023/28279，未打开，不知是主会还是研讨会。 |
| S5-06 AttriBoT | 正式发表处；正文末尾约 8,000 字符 | arXiv 页只见预印本信息。 |
| S5-07 ContextCite | 会议 | "NeurIPS 2024" 为 [记忆]；arXiv 页未列。 |
| S5-08 Yuan et al. | 会议；FP32 分歧比例 | 搜索结果里有 neurips.cc 2025 的 poster 与 oral 页面，未打开。摘要工具报告正文"2.2%"与表 9"5.80%"（同一模型、MATH500）说法不一致，未能判定是口径不同还是读取误差；引用前需主代理对照原表。 |
| S5-09 AutoBots | 会议 | "ICLR 2022" 为 [记忆]；arXiv 页未列。 |
| S5-10 Wayformer | 会议 | "ICRA 2023" 为 [记忆]；arXiv 页未列。 |

### 通用限制
- 全部网页是经 WebFetch 的摘要式回答读取的。S5-06、S5-07、S5-08 卡片里的数字（节号、表号、相关系数、倍数）没有逐字对照原文表格，主代理抽查时应重开核对。
- S5-02、03、04、05、09、10、11 只读了 arXiv 摘要页，正文未读。

### 源码与确定性部分未核实的点
- 本机读的 UniTraj 源码副本（`readonly_consumer_binding_20261026\originals\project\unitraj\`）是否与服务器上训练/评估实际使用的版本逐字一致，未核对。
- nuPlan 重训所用的实际配置（max_num_agents、max_num_roads、past_len、`remove_outliers`、`masked_attributes`）未核对；卡片里用的是该副本 `configs\` 下的默认值。
- `torch.set_float32_matmul_precision('medium')` 会启用 TF32：这一对应关系是 [记忆]，本次打开的 Numerical accuracy 页没有提这个函数名（只提了 `torch.backends.cuda.matmul.fp32_precision`）。评估脚本是否带这一设置，未核对。
- `nn.TransformerEncoderLayer` 在 eval 模式下是否走 fast path（会改变内部计算路径）：未核对。训练日志里的警告显示 nested tensor 因 `batch_first` 不为 True 而未启用（`cl121_trainspeed_241\REPORT_CL121.md` 第 125–128 行），fast path 的其余条件未查。
- 可缓存比例（AutoBot 约 30%，Wayformer 约 49%–60%）是按乘加次数手算的【估计】，没有 profiler 实测。
- 没有找到前向推理的实测吞吐；找到的 848.7 样本/秒等是训练吞吐，且测速数据集与评估窗口规模是否一致未核对。Wayformer 没有任何实测吞吐。
- 批量前向与逐个前向在我们模型上的实际差异量级、近平局（Top-1 与 Top-2 模态概率接近）的占比：没有数据。


---

## S6 未能核实或书目信息矛盾的条目

日期：2026-11-10。

| # | 条目 | 问题 | 现状 |
|---|---|---|---|
| U1 | S6-01：NeurIPS 2026 poster 139732 | **题名不一致**：NeurIPS 页为 "Right Results, Wrong Reasons: Auditing Behavioral Reliance in Motion Forecasting"；项目页、GitHub README、HuggingFace 数据卡为 "Beyond Accuracy: Auditing Agent-Removal Sensitivity in Motion Forecasting"。五位作者相同，README 指向同一个 OpenReview forum（id 7axaNwvSMD）。 | 推断为同一论文的投稿名与定稿名 [推断]；哪个是最终题名未核。**论文正文未读到**（OpenReview forum 与 pdf 各一次，均返回浏览器验证页，未绕过）。卡中数字来自项目页与数据卡，不是论文表格；Monte Carlo Shapley 的排列数、"约 0.20"对应的指标名、是否报告逐场景 max/oracle、是否有置信区间，均未能确认。 |
| U2 | S6-S1（原 #47）：Zenodo 记录 | **DOI 不一致**：原卡 10.5281/zenodo.23266552；本次记录页（URL 为 records/23266552）显示 DOI 10.5281/zenodo.23266553。可能是概念 DOI 与版本 DOI 之别 [推断]，未核。资源类型为软件，文件禁运至 2027-10-09；"穷举子集分析（946 场景/种子）"、95% CI 等均为记录描述的自述，经工具转述，无法逐字核对。 | 保留为 A 级风险项，证据等级低。 |
| U3 | S6-02：arXiv 2606.14438 | **题名随版本变化**：检索结果中 PDF 题名 "Physics-Grounded Causal Auditing of End-to-End Driving Planners"；HTML v2 题名 "CADET: Physics-Grounded Causal Auditing and Training-Free Deconfounding of End-to-End Driving Planners"。 | 卡片采用 v2 题名；v1 未打开。 |
| U4 | S6-03：AdvSim | **原文内部数字不一致**：贝叶斯优化在 P3 规划器上的 5 s 碰撞率，Table 6 为 28.5%，Table 2/5/7 的同设定为 32.0%（由 WebFetch 抽取时指出）。 | 两个数都记在卡里；未在出版方 PDF 上复核（CVF 返回 403，arXiv PDF 超过工具大小上限）。 |
| U5 | S6-04：KING | 正式会议（ECCV 2022）为 [记忆]；arXiv 摘要页抽取结果未见 venue 字段。梯度步数原文未明写。 | 未核。 |
| U6 | S6-12：O'Kelly 等 | 正式会议（NeurIPS 2018）为 [记忆]；ar5iv 页只出现 "NeurIPS supplement"。Table 2 标题写 non-vision 而正文描述 vision 策略（抽取时指出，疑为原文笔误）。 | 未核。 |
| U7 | S6-06、S6-07、S6-10、S6-11 的 venue | CVPR 2022 / CoRL 2023 / CVPR 2020 / IV 2022 的出版方页面本次未打开；venue 依据为 arXiv comments（S6-06）或检索结果中的出版方 URL/标题（其余）。 | 书目可信度中等；主代理可在 VERIFY 阶段补开出版方页。 |
| U8 | S6-08：SEAL | 录用期刊名页面未写；只见"2025-06-28 录用"。 | 未核。 |
| U9 | S6-13：Puphal 等 | 正式 venue 与年份页面未写。 | 未核。 |
| U10 | 检索摘要中的 "CRASH"（称为"首个只用过去与当前观测的学习式对抗 agent 选择"，nuScenes/Waymo） | 只出现在 WebSearch 的自动摘要里，未能对应到一个已打开的页面；怀疑对应 arXiv 2508.14527，但打开后该号是 ScenGE（Liu 等，Beihang），内容不符。 | **题名、作者、arXiv 号均未核实**，未做卡，不作为任何结论的依据。若主代理要追，可直接检索该名称。 |
| U11 | DeepMF（arXiv 2412.17487）、RCG（2507.10749）、LLM-attacker（2501.15850） | 只见检索结果标题与摘要片段，未打开。 | 未做卡。 |
| U12 | NADE / Dense-RL（Feng 等，Nature Communications 2021 / Nature 2023） | Nature 页 303 跳转到授权页，未跟随；作者、题名细节为 [记忆]。 | 未做卡。若主代理认为"重要性抽样的无偏事故率估计"与 Jerry 的"统计问题"相关，应另找开放版本核实。 |
| U13 | 全部 [核实] 卡片的通用限制 | 页面由 WebFetch 的小模型抽取，本代理未逐字目视；超过 10 万字符的页面只读了前 10 万（S6-02、S6-05、S6-09 各有尾部未读）。 | 关键数字（尤其 S6-01 的 ρ 与 49% 、S6-03 Table 6、S6-04 Table 2、S6-07 Table 1）建议主代理抽检。 |
