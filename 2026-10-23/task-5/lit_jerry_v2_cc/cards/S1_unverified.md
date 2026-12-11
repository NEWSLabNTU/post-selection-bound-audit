# S1 未能核实或书目存疑的条目

日期：2026-11-10。

## 一、未打开原文的经典文献（全部 [记忆]，不得在报告中标 [核实]）
1. D. G. Horvitz, D. J. Thompson. A Generalization of Sampling Without Replacement from a Finite Universe. JASA 47(260):663–685, 1952. DOI 10.1080/01621459.1952.10483446。DOI 解析到 tandfonline，返回 HTTP 403；只确认了该 DOI 存在并跳转到 tandfonline，题目、卷期页码均为 [记忆]。
2. J. Neyman. On the Two Different Aspects of the Representative Method: The Method of Stratified Sampling and the Method of Purposive Selection. JRSS 97(4):558–625, 1934（Neyman 分配）。未打开，[记忆]。
3. J. Neyman. Contribution to the Theory of Sampling Human Populations. JASA 33:101–116, 1938（两阶段/双重抽样）。未打开，[记忆]。
4. C.-E. Särndal, B. Swensson, J. Wretman. Model Assisted Survey Sampling. Springer, 1992（差分估计量、GREG）。未打开，[记忆]。
5. W. G. Cochran. Sampling Techniques, 3rd ed. Wiley, 1977（双重抽样的回归估计量、分层）。未打开，[记忆]。
6. Y. Chen, H. Chen. A unified approach to regression analysis under double-sampling designs. JRSS-B 62(3):449–460, 2000。只在 arXiv 2411.19908v7 的参考文献列表中见到这条书目，原文未打开。

## 二、已成卡但出版信息未核实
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

## 三、数字需复核
- S1-05：§5.2 中相对 PPI++ 的增益写法（"0.10→0.20" 等）含义有歧义；"300 vs 600 个标注"较明确。主代理复核时请直接看 Figure 2 附近的正文。
- S1-12：由 7–13% 反推 ρ≈0.26–0.36 是本流自行按 1−ρ² 换算的，不是论文数字。
- 所有引号内短语都来自 WebFetch 的抽取结果，非本代理逐字比对原页。

## 四、凭记忆写入、未找到可核实出处的陈述
- "均匀抽 n 个点，至少一个落入最好的 q 比例的概率为 1−(1−q)^n"（常归于 Bergstra & Bengio 2012 的讨论）：JMLR 摘要页没有这句话。
- "带噪声时最大样本均值正偏"（van Hasselt）：摘要页未写偏差方向。
- 极值理论中分布端点估计的文献（Hall 1982、de Haan & Ferreira 2006 等）：本次未检索。

## 五、检索范围内未见（不是"不存在"）
- 对有限集合上确定性函数的最大值，用代理校正并给出有效上界或双侧区间的方法。
- 专门针对"每单元最大值再取总体均值"（mean of per-unit maxima）的 PPI 或调查抽样估计量。
