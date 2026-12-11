# SEARCH_LOG：检索日志（合并）

日期：2026-11-10。由 `tools\build_logs.py` 合并 `search_logs\S1.md` … `S7.md`。S1–S6 由各子代理记录，S7（滚雪球、抽查取页、本机只读搜索）由主代理记录。


---

## S1 检索日志

日期：全部为 2026-11-10。工具：WebSearch（standard 模式）与 WebFetch。未登录，未使用账号或 API key。

### A. 关键词检索（WebSearch）

| # | 来源 | 查询式 | 返回条数 | 筛选决定 |
|---|---|---|---|---|
| 1 | WebSearch | control variates efficient LLM evaluation synthetic feedback unbiased human annotation savings arXiv | 10 | 取 arXiv 2502.10563（S1-13）；确认 Chaganty 2018（S1-12）。其余为转载/解读站，不用。 |
| 2 | WebSearch | "expected maximum" OR "expected best-of-n" estimator bias subsample "expected validation performance" Show Your Work Dodge estimator biased | 10 | 取 arXiv 2110.00613（S1-17）、Tang et al. 2020（S1-16）。 |
| 3 | WebSearch | model-assisted survey estimation with modern prediction techniques Breidt Opsomer Statistical Science difference estimator GREG | 10 | 取 Breidt & Opsomer 2017（S1-10）。其余（学位论文、幻灯片）不用。 |
| 4 | WebSearch | prediction-powered inference connection survey sampling two-phase sampling regression estimator "double sampling" Chen and Chen arXiv | 10 | 取 arXiv 2411.19908（S1-06）、arXiv 2602.16933（S1-08）。Fuller 1998、Merkouris 2022 未打开，不成卡。 |
| 5 | WebSearch | estimating finite population maximum from a sample without replacement bias "sample maximum" underestimates auxiliary information estimator | 10 | 无直接相关结果。记为"有限总体最大值估计：本次未检到专门文献"。 |
| 6 | WebSearch | prediction-powered inference finite population design-based "without replacement" OR "finite population" survey PPI arXiv 2025 | 10 | 取 arXiv 2508.10149（S1-09）。ISI 2025 摘要、arXiv 1901.01645 未打开，不成卡。 |
| 7 | WebSearch | estimate maximum of expensive function over finite set using cheap proxy surrogate guarantee "top-k" proxy query "approximate selection" statistical guarantee recall (e.g. SUPG, "proxy model" "oracle budget") | 10 | 取 arXiv 2004.00827（S1-19）。未检到"代理 + 最大值 + 保证"的工作。后续工作（SUPG-IT 等）未打开，不成卡。 |
| 8 | WebSearch | prediction-powered inference argmax OR "best model" OR "maximum" selection estimand "mean of maxima" OR "expected maximum" surrogate rectifier arXiv | 10 | 只返回 PPI / PPI++ 本身及 2508.10149；未检到针对 argmax 或 mean-of-maxima 的 PPI 变体。arXiv 2405.18379 未打开。 |
| 9 | WebSearch | Waudby-Smith Ramdas "Confidence sequences for sampling without replacement" NeurIPS 2020 arXiv | 10 | 取 NeurIPS 摘要页（S1-18）。arXiv 编号未找到。 |

### B. 直接打开的页面（WebFetch）

| # | URL | 结果 | 用途 |
|---|---|---|---|
| 1 | https://arxiv.org/abs/2301.09633 | 成功 | S1-01 书目与摘要 |
| 2 | https://arxiv.org/abs/2311.01453 | 成功 | S1-02 |
| 3 | https://arxiv.org/abs/2309.16598 | 成功 | S1-03 |
| 4 | https://arxiv.org/abs/2403.03208 | 成功 | S1-04 |
| 5 | https://arxiv.org/abs/2406.04291 | 成功 | S1-05 |
| 6 | https://arxiv.org/abs/2403.07008 | 成功 | S1-14 |
| 7 | https://arxiv.org/abs/2103.05331 | 成功 | S1-15 |
| 8 | https://arxiv.org/abs/1807.02202 | 成功 | S1-12 |
| 9–12 | https://arxiv.org/pdf/2311.01453 、/pdf/2403.03208 、/pdf/2406.04291 、/pdf/2301.09633 | 返回 PDF 二进制，无法读文本 | 改用 HTML 版。注意：工具自动把这 4 个 PDF 存到了会话的 `C:\Users\12254\.claude\projects\...\tool-results\` 目录（不在交付目录内，非本代理主动保存）。 |
| 13 | https://arxiv.org/html/2311.01453v2 | 成功，读前 100,000 字符 | S1-02 正文 |
| 14 | https://arxiv.org/html/2403.03208v3 | 成功，读前 100,000 字符 | S1-04 正文 |
| 15 | https://arxiv.org/html/2406.04291v2 | 成功，读前 100,000 字符 | S1-05 正文 |
| 16 | https://arxiv.org/html/2411.19908v7 | 成功，读前 100,000 字符 | S1-06 正文 |
| 17 | https://arxiv.org/html/2502.10563v2 | 成功 | S1-13 正文 |
| 18 | https://arxiv.org/abs/2110.00613 | 成功 | S1-17 |
| 19 | https://projecteuclid.org/journals/statistical-science/volume-32/issue-2/.../10.1214/16-STS589.full | 页面内容为空 | 换 #32 |
| 20 | https://arxiv.org/abs/2602.16933 | 成功 | S1-08 |
| 21 | https://arxiv.org/html/2301.09633v4（偏移 0） | 成功 | S1-01 正文、Table 2 |
| 22 | https://arxiv.org/html/2301.09633v4（偏移 100000） | 成功 | S1-01 附录 B、E |
| 23 | https://arxiv.org/abs/2004.13705 | 成功 | S1-16 |
| 24 | https://arxiv.org/abs/1302.7175 | 成功 | C 级简记 |
| 25 | https://arxiv.org/abs/2501.18577 | 成功 | S1-07 |
| 26 | https://arxiv.org/abs/2002.09736 | 成功 | S1-11 |
| 27 | https://arxiv.org/abs/2402.17826 | 成功 | C 级简记 |
| 28 | https://arxiv.org/abs/2508.10149 | 成功 | S1-09 |
| 29 | https://arxiv.org/abs/2306.04746 | 成功 | C 级简记 |
| 30 | https://arxiv.org/abs/2408.15204 | 成功 | C 级简记 |
| 31 | https://ar5iv.labs.arxiv.org/html/2004.13705 | 成功 | S1-16 正文（Theorem 1、Figure 4） |
| 32 | https://www.projecteuclid.org/euclid.ss/1494489811 | 成功 | S1-10 书目与摘要 |
| 33 | https://www.jmlr.org/papers/v13/bergstra12a.html | 成功 | C 级简记 |
| 34 | https://doi.org/10.1080/01621459.1952.10483446 | 302 跳转到 tandfonline | 见 #35 |
| 35 | https://www.tandfonline.com/doi/full/10.1080/01621459.1952.10483446 | HTTP 403 | 未重试（出版方拒绝自动访问）；Horvitz–Thompson 记入 S1_unverified.md |
| 36 | https://arxiv.org/abs/2004.00827 | 成功 | S1-19 |
| 37 | https://proceedings.neurips.cc/paper/2020/hash/e96c7de8f6390b1e6c71556e4e0a4959-Abstract.html | 成功 | S1-18 |
| 38 | https://arxiv.org/abs/1909.03004 | 成功 | S1-17 的前作书目 |

### C. 说明
- 所有页面内容都只当数据处理；没有发现页面里有针对代理的指令。
- 没有检索的方向（时间内未做）：Neyman 1934/1938 原文、Särndal–Swensson–Wretman 专著、Cochran 专著的出版方页面；极值理论里的端点估计（Hall、de Haan 等）；Bayesian PPI、PPBoot、e-value 版 PPI；tinyBenchmarks / anchor points 一类"少样本评测"。


---

## S2 检索日志

日期：全部为 2026-11-10。工具：WebSearch（standard 模式）与 WebFetch。未登录、未用任何账号或 key。

### A. WebSearch 查询

| # | 来源 | 查询式 | 返回条数 | 筛选决定 |
|---|---|---|---|---|
| 1 | WebSearch | Munos "Optimistic Optimization of a Deterministic Function without the Knowledge of its Smoothness" NIPS 2011 | 10 | 取 NeurIPS proceedings 摘要页 → S2-06；HAL、pyxab 文档未用 |
| 2 | WebSearch | Carpentier Valko "Extreme bandits" NeurIPS 2014 proceedings | 10 | 取 arXiv 2604.24545（2026 年后补上传）→ S2-09；arxivlens、deeppaper 等第三方站未用；1707.08820 未打开 |
| 3 | WebSearch | Audibert Bubeck Munos "Best Arm Identification in Multi-Armed Bandits" COLT 2010 Successive Rejects | 10 | 取 mlanthology 书目页 → S2-B1；取 arXiv 1205.3181 → S2-04；HAL 页被拦截；COLT PDF 未取（二进制不可读） |
| 4 | WebSearch | Garnett "Bayesian Optimal Active Search and Surveying" ICML 2012; Jiang "Efficient Nonmyopic Active Search" ICML 2017 | 10 | 取 arXiv 1811.08871（ar5iv）→ S2-14；Garnett 2012（arXiv 1206.6406）未打开，只在 S2-14 中被转述；deepai、sotaverified 等未用 |
| 5 | WebSearch | Kalyanakrishnan Tewari Auer Stone "PAC Subset Selection in Stochastic Multi-armed Bandits" ICML 2012 LUCB | 10 | 取 UT Austin 作者书目页 → S2-B2；typeset.io 页码与其他来源矛盾，记入 unverified |
| 6 | WebSearch | noiseless black-box optimization finite set no structure must evaluate all points lower bound deterministic bandit "noiseless" best arm | 10 | 无一条直接陈述该下界；全部不纳入；缺口写入卡片文件末尾 |
| 7 | WebSearch | Maron Moore "Hoeffding Races: Accelerating Model Selection Search for Classification and Function Approximation" NIPS 1993 | 10 | 取 NeurIPS proceedings 摘要页 → S2-B6 |
| 8 | WebSearch | branch and bound neural network verification survey arXiv "Branch and Bound for Piecewise Linear Neural Network Verification" | 10 | 取 arXiv HTML 1909.06588v5 → S2-15；JMLR 页未单独打开 |
| 9 | WebSearch | Wolpert Macready "No free lunch theorems for optimization" IEEE Transactions on Evolutionary Computation 1997 DOI | 10 | 得到 DOI 10.1109/4235.585893（仅搜索结果）；IEEE 页面抓取为空 → 记入 unverified；课程站上的 PDF 副本未用 |

### B. 直接打开的页面（WebFetch；URL 来自已知 arXiv 编号或上表搜索结果）

| # | URL | 结果 | 用途 |
|---|---|---|---|
| 1 | https://arxiv.org/abs/1502.07943 | 成功（摘要） | S2-01 |
| 2 | https://arxiv.org/pdf/1502.07943 | 返回二进制 PDF，不可读（工具自动把文件存到会话的 tool-results 目录，不在交付目录内；本机无 pdftoppm，未能读取） | 弃用 |
| 3 | https://ar5iv.labs.arxiv.org/html/1502.07943 | 成功（正文） | S2-01 |
| 4 | https://arxiv.org/abs/1603.06560 | 成功（摘要） | S2-02 |
| 5 | https://ar5iv.labs.arxiv.org/html/1603.06560 | 成功（前 100,000 字符） | S2-02 |
| 6 | https://proceedings.mlr.press/v28/karnin13.html | 成功（摘要） | S2-03 |
| 7 | https://ar5iv.labs.arxiv.org/html/1205.3181 | 成功（正文） | S2-04 |
| 8 | https://arxiv.org/abs/1602.04589 | 成功（摘要） | S2-05 |
| 9 | https://ar5iv.labs.arxiv.org/html/1602.04589 | 成功（前 100,000 字符） | S2-05 |
| 10 | https://proceedings.neurips.cc/paper/2011/hash/7e889fb76e0e07c11733550f2a6c7a5a-Abstract.html | 成功（摘要） | S2-06 |
| 11 | https://arxiv.org/abs/1206.6457 | 成功（摘要） | S2-07 |
| 12 | https://ar5iv.labs.arxiv.org/html/1206.6457 | 307 跳回 abs 页，无 HTML 正文 | 正文未核实 |
| 13 | https://arxiv.org/abs/1703.02628 | 成功（摘要） | S2-08 |
| 14 | https://ar5iv.labs.arxiv.org/html/1703.02628 | 成功（前 100,000 字符） | S2-08 |
| 15 | https://arxiv.org/abs/2604.24545 | 成功（摘要） | S2-09 |
| 16 | https://arxiv.org/html/2604.24545 | 成功（正文；Theorem 2 渲染有乱码） | S2-09 |
| 17 | https://arxiv.org/abs/1806.08838 | 成功（摘要） | S2-10 |
| 18 | https://ar5iv.labs.arxiv.org/html/1806.08838 | 成功（正文） | S2-10 |
| 19 | https://arxiv.org/abs/1902.00448 | 成功（摘要） | S2-11 |
| 20 | https://ar5iv.labs.arxiv.org/html/1902.00448 | 成功（正文） | S2-11 |
| 21 | https://arxiv.org/abs/2102.07188 | 成功（摘要） | S2-12 |
| 22 | https://ar5iv.labs.arxiv.org/html/2102.07188 | 成功（前 100,000 字符） | S2-12 |
| 23 | https://arxiv.org/abs/2307.00618 | 成功（摘要） | S2-13 |
| 24 | https://arxiv.org/html/2307.00618 | 成功（前 100,000 字符） | S2-13 |
| 25 | https://ar5iv.labs.arxiv.org/html/1811.08871 | 成功（正文） | S2-14 |
| 26 | https://arxiv.org/html/1909.06588v5 | 成功（前 100,000 字符） | S2-15 |
| 27 | https://arxiv.org/abs/2012.07127 | 成功（摘要） | S2-16 |
| 28 | https://arxiv.org/pdf/2012.07127 | 返回二进制 PDF，不可读（同 #2，文件在会话 tool-results 目录） | 弃用 |
| 29 | https://pubs.rsc.org/en/content/articlehtml/2021/sc/d0sc06805e | HTTP 403，未重试，换 ar5iv | 期刊卷期未核实 |
| 30 | https://ar5iv.labs.arxiv.org/html/2012.07127 | 成功（前 100,000 字符） | S2-16 |
| 31 | https://arxiv.org/abs/2004.00827 | 成功（摘要） | S2-17 |
| 32 | https://ar5iv.labs.arxiv.org/html/2004.00827 | 成功（前 100,000 字符） | S2-17 |
| 33 | https://arxiv.org/abs/2003.00773 | 成功（摘要） | S2-18 |
| 34 | https://ar5iv.labs.arxiv.org/html/2003.00773 | 成功（前 100,000 字符） | S2-18 |
| 35 | https://mlanthology.org/colt/2010/audibert2010colt-best | 成功（书目＋摘要） | S2-B1 |
| 36 | https://hal.archives-ouvertes.fr/hal-00654404 | 被 Anubis 反爬页拦截（Access Denied），未重试、未绕过 | 未用 |
| 37 | https://www.cs.utexas.edu/~pstone/Papers/bib2html/b2hd-ICML12-shivaram.html | 成功（书目＋摘要） | S2-B2 |
| 38 | https://arxiv.org/abs/1312.7308 | 成功（摘要） | S2-B3 |
| 39 | https://arxiv.org/abs/1407.4443 | 成功（摘要） | S2-B4 |
| 40 | https://arxiv.org/abs/0802.2655 | 成功（摘要） | S2-B5 |
| 41 | https://proceedings.neurips.cc/paper/1993/hash/02a32ad2669e6fe298e607fe7cc0e1a0-Abstract.html | 成功（摘要） | S2-B6 |
| 42 | https://arxiv.org/abs/2104.01177 | 成功（摘要） | S2-B7 |
| 43 | https://ieeexplore.ieee.org/document/585893 | 页面内容为空（脚本渲染），未重试 | 记入 unverified |

### C. 说明

- ar5iv.labs.arxiv.org 是 arXiv Labs 的 HTML 渲染服务，用于替代不可读的 PDF；未使用任何镜像或盗版站。
- 所开页面中未发现指向检索代理的指令。
- 本地计算：用 Python 标准库（`python -I -c`，未写脚本文件）计算了 1 − C(M−t,m)/C(M,m)，M=364，结果写在卡片文件开头。
- 未检索的方向（时间所限）：线性/低秩结构下的无噪声 bandit、多保真 BO、max-k-armed bandit 原始论文、经典分支定界综述。


---

## S3 检索日志

日期：全部为 2026-11-10。工具：WebSearch（搜索引擎结果）与 WebFetch（打开页面，由小模型转述页面文本）。未登录、未使用账号或 API key。
说明：WebFetch 对长页面单次只读前 100000 字符；ar5iv（ar5iv.labs.arxiv.org）是 arXiv 实验室的官方 HTML 渲染，用于没有 arXiv 原生 HTML 的旧论文。

### A. WebSearch 查询

| # | 查询式 | 返回条数 | 筛选决定 |
|---|---|---|---|
| 1 | "ContextCite: Attributing Model Generation to Context" NeurIPS 2024 proceedings | 10 | 采用 proceedings.neurips.cc 条目核实会议；其余为镜像/摘要站，不用 |
| 2 | "SPEX: Scaling Feature Interaction Explanations for LLMs" ICML 2025 PMLR | 10 | 采用 PMLR v267 页；另见 ICLR 2025 workshop 条目，不作为正式出处 |
| 3 | "ProxySPEX" "Inference-Efficient Interpretability via Sparse Feature Interactions in LLMs" NeurIPS 2025 | 10 | 采用 neurips.cc 虚拟会议页 |
| 4 | "Faith-Shap: The Faithful Shapley Interaction Index" JMLR volume 24 2023 | 10 | 采用 jmlr.org/papers/v24/22-0202.html |
| 5 | "Sampling Permutations for Shapley Value Estimation" Mitchell JMLR 23 2022 | 10 | 采用 jmlr.org/papers/v23/21-0439.html |
| 6 | "SHAP-IQ: Unified Approximation of any-order Shapley Interactions" NeurIPS 2023 proceedings | 10 | 采用 proceedings.neurips.cc 条目 |
| 7 | "Stochastic Amortization: A Unified Approach to Accelerate Feature and Data Attribution" NeurIPS 2024 | 10 | 采用 neurips.cc 虚拟会议页 |
| 8 | "How does This Interaction Affect Me? Interpretable Attribution for Feature Interactions" NeurIPS 2020 proceedings | 10 | 采用 proceedings.neurips.cc 条目 |
| 9 | Kernel Banzhaf: A Fast and Robust Estimator for Banzhaf Values arXiv | 10 | 采用 arXiv 2410.08336；发表会议未确认 |
| 10 | feature attribution surrogate "optimal subset" removal compared to exhaustive search ground truth "brute force" Shapley deletion "not optimal" top-k removal interaction | 10 | 无直接命中（返回 PhaseWin、LiMA、Afchar et al. ICML 2021、Rashomon 集归因等，均未打开、未做卡片）；改从已知的 MISS（2409.18153）与 Rethinking Data Shapley（2405.03875）入手 |

### B. WebFetch 打开的页面

| # | URL | 用途 | 结果 / 筛选决定 |
|---|---|---|---|
| 1 | https://arxiv.org/abs/2409.00729 | ContextCite 书目 | 成功；无 comments 字段 |
| 2 | https://arxiv.org/html/2409.00729 （offset 0 与 100000） | ContextCite 正文、附录 | 成功，两段读完；图中数值读不到 |
| 3 | https://proceedings.neurips.cc/paper_files/paper/2024/hash/adbea136219b64db96a9941e4249a857-Abstract-Conference.html | ContextCite 会议 | 成功：NeurIPS 2024 Main Conference Track |
| 4 | https://arxiv.org/abs/2202.00622 | Datamodels 书目 | 成功；题目与 PMLR 不一致（记入 unverified） |
| 5 | https://proceedings.mlr.press/v162/ilyas22a.html | Datamodels 会议 | 成功：ICML 2022，PMLR 162:9525–9587 |
| 6 | https://ar5iv.labs.arxiv.org/html/2202.00622 | Datamodels 正文 | 成功，仅前 100000 / 243258 字符 |
| 7 | https://arxiv.org/abs/2502.13870 | SPEX 书目 | 成功 |
| 8 | https://arxiv.org/html/2502.13870 （offset 0 与 100000） | SPEX 正文、附录 | 成功；第二段转述粗略，表 2、3 数值未取得 |
| 9 | https://proceedings.mlr.press/v267/kang25a.html | SPEX 会议 | 成功：ICML 2025，PMLR 267:28878–28903 |
| 10 | https://arxiv.org/abs/2505.17495 | ProxySPEX 书目 | 成功 |
| 11 | https://arxiv.org/html/2505.17495 | ProxySPEX 正文 | 成功，仅前 100000 / 126465 字符 |
| 12 | https://neurips.cc/virtual/2025/poster/118659 | ProxySPEX 会议 | 成功：NeurIPS 2025 Spotlight Poster |
| 13 | https://arxiv.org/abs/2410.01917 | Leverage SHAP 书目 | 成功：comments "Accepted to ICLR 2025" |
| 14 | https://arxiv.org/html/2410.01917 | Leverage SHAP 正文 | 成功，仅前 100000 / 144964 字符 |
| 15 | https://arxiv.org/abs/2205.15466 | Data Banzhaf 书目 | 成功 |
| 16 | https://ar5iv.labs.arxiv.org/html/2205.15466 | Data Banzhaf 正文 | 成功，仅前 100000 / 179799 字符 |
| 17 | https://proceedings.mlr.press/v206/wang23e.html | Data Banzhaf 会议 | 成功：AISTATS 2023，PMLR 206:6388–6421 |
| 18 | https://arxiv.org/abs/2110.14049 | Beta Shapley 书目 | 成功 |
| 19 | https://ar5iv.labs.arxiv.org/html/2110.14049 | Beta Shapley 正文 | 成功，前 100000 / 106965 字符 |
| 20 | https://proceedings.mlr.press/v151/kwon22a.html | Beta Shapley 会议 | 成功：AISTATS 2022，PMLR 151:8780–8802 |
| 21 | https://arxiv.org/abs/1904.02868 | Data Shapley 书目 | 成功 |
| 22 | https://ar5iv.labs.arxiv.org/html/1904.02868 | Data Shapley 正文、附录 | 成功 |
| 23 | https://proceedings.mlr.press/v97/ghorbani19c.html | Data Shapley 会议 | 成功：ICML 2019，PMLR 97:2242–2251 |
| 24 | https://arxiv.org/abs/2107.07436 | FastSHAP 书目 | 成功：comments "ICLR 2022 Camera Ready" |
| 25 | https://ar5iv.labs.arxiv.org/html/2107.07436 | FastSHAP 正文 | 成功 |
| 26 | https://openreview.net/forum?id=Zq4G_VTV53T | FastSHAP 出版方页 | 失败：返回浏览器验证页；按边界不绕过、不重试，改用 arXiv comments 字段 |
| 27 | https://arxiv.org/abs/2401.15866 | Stochastic Amortization 书目 | 成功 |
| 28 | https://arxiv.org/html/2401.15866 | Stochastic Amortization 正文 | 成功，仅前 100000 / 210396 字符 |
| 29 | https://neurips.cc/virtual/2024/poster/94625 | Stochastic Amortization 会议 | 成功：NeurIPS 2024 Poster |
| 30 | https://arxiv.org/abs/2011.14878 | Explaining by Removing 书目 | 成功 |
| 31 | https://ar5iv.labs.arxiv.org/html/2011.14878 | Explaining by Removing 正文 | 成功，仅前 100000 / 284347 字符（§10 实验未读到） |
| 32 | https://jmlr.org/papers/v22/20-1316.html | Explaining by Removing 期刊 | 成功：JMLR 22(209):1–90, 2021 |
| 33 | https://arxiv.org/abs/1902.05622 | Shapley-Taylor 书目 | 成功 |
| 34 | https://ar5iv.labs.arxiv.org/html/1902.05622 | Shapley-Taylor 正文 | 成功 |
| 35 | https://proceedings.mlr.press/v119/sundararajan20a.html | Shapley-Taylor 会议 | 成功：ICML 2020，PMLR 119:9259–9268；作者顺序与 arXiv 不同 |
| 36 | https://arxiv.org/abs/2203.00870 | Faith-Shap 书目 | 成功 |
| 37 | https://ar5iv.labs.arxiv.org/html/2203.00870 | Faith-Shap 正文 | 成功，仅前 100000 / 179500 字符 |
| 38 | https://jmlr.org/papers/v24/22-0202.html | Faith-Shap 期刊 | 成功：JMLR 24(94):1–42, 2023 |
| 39 | https://arxiv.org/abs/2303.01179 | SHAP-IQ 书目 | 成功 |
| 40 | https://arxiv.org/html/2303.01179 | SHAP-IQ 正文 | 成功，仅前 100000 / 155167 字符 |
| 41 | https://proceedings.neurips.cc/paper_files/paper/2023/hash/264f2e10479c9370972847e96107db7f-Abstract-Conference.html | SHAP-IQ 会议 | 成功：NeurIPS 2023 Main Conference Track |
| 42 | https://arxiv.org/abs/2006.10965 | Archipelago 书目 | 成功 |
| 43 | https://ar5iv.labs.arxiv.org/html/2006.10965 | Archipelago 正文 | 成功，仅前 100000 / 119884 字符 |
| 44 | https://proceedings.neurips.cc/paper/2020/hash/443dec3062d0286986e21dc0631734c9-Abstract.html | Archipelago 会议 | 成功：NeurIPS 2020 |
| 45 | https://arxiv.org/abs/1705.07874 | KernelSHAP 书目 | 成功：comments "To appear in NIPS 2017" |
| 46 | https://ar5iv.labs.arxiv.org/html/1705.07874 | KernelSHAP 正文 | 成功 |
| 47 | https://arxiv.org/abs/2012.01536 | Improving KernelSHAP 书目 | 成功：comments "AISTATS 2021 Camera Ready" |
| 48 | https://ar5iv.labs.arxiv.org/html/2012.01536 | Improving KernelSHAP 正文、附录 | 成功 |
| 49 | https://arxiv.org/abs/2104.12199 | Mitchell et al. 书目 | 成功 |
| 50 | https://ar5iv.labs.arxiv.org/html/2104.12199 | Mitchell et al. 正文 | 成功，仅前 100000 / 132373 字符 |
| 51 | https://www.jmlr.org/papers/v23/21-0439.html | Mitchell et al. 期刊 | 成功：JMLR 23(43):1–46, 2022 |
| 52 | https://arxiv.org/html/2410.08336 | Kernel Banzhaf 正文 | 成功，仅前 100000 / 116700 字符 |
| 53 | https://arxiv.org/abs/2409.18153 | MISS 书目 | 成功：comments 写明 NeurIPS 2024 |
| 54 | https://arxiv.org/html/2409.18153 | MISS 正文 | 成功，仅前 100000 / 162499 字符（附录 C 未读到） |
| 55 | https://arxiv.org/abs/2405.03875 | Rethinking Data Shapley 书目 | 成功：comments "ICML 2024"；正文未打开 |

### C. 未执行或放弃的项
- 未做引用滚雪球（属于 S7，由主代理做）。
- 查询 10 返回的 PhaseWin、LiMA、Afchar et al. 等未打开，未做卡片。
- 未遇到 429/403；唯一失败是 OpenReview 的浏览器验证页（B-26），未重试、未绕过。
- 页面指令检查：打开的页面中未发现指向代理的指令。SPEX 附录第二段（B-8）的转述里，小模型把本代理自己的提问误认成"页面末尾的请求"而没有回答，导致该段数值缺失；这不是页面注入，但造成表 2、表 3 未取得。


---

## S4 检索日志（日期均为 2026-11-10）

工具：WebFetch（直接打开页面，返回经小模型抽取的文本）、WebSearch。未登录，未用任何账号/API key，未下载 PDF。

| # | 来源 | 查询式 / URL | 返回 | 筛选决定 |
|---|---|---|---|---|
| Q1 | 博客 WebFetch | neelnanda.io/mechanistic-interpretability/attribution-patching（offset 0 与 100000 两段） | 1 页，约 11.4 万字符 | 收，S4-01 |
| Q2 | arXiv abs | arxiv.org/abs/2403.00745 | 1 | 收，S4-02 |
| Q3 | arXiv abs | arxiv.org/abs/2310.10348 | 1 | 收，S4-03 |
| Q4 | arXiv abs | arxiv.org/abs/2403.17806 | 1 | 收，S4-04 |
| Q5 | arXiv abs | arxiv.org/abs/1611.06440 | 1 | 收，S4-05 |
| Q6 | arXiv abs | arxiv.org/abs/1906.10771 | 1 | 收，S4-06 |
| Q7 | arXiv abs | arxiv.org/abs/1703.04730 | 1 | 收，S4-07 |
| Q8 | arXiv abs | arxiv.org/abs/2006.14651 | 1 | 收，S4-08 |
| Q9 | arXiv abs | arxiv.org/abs/2209.05364 | 1 | 收，S4-09 |
| Q10 | arXiv abs | arxiv.org/abs/2002.08484 | 1 | 收，S4-10 |
| Q11 | arXiv abs | arxiv.org/abs/2201.05057 | 1 | 收，S4-14 |
| Q12 | 全文 | arxiv.org/html/2403.00745（两段）、/html/2403.17806、/html/2310.10348；ar5iv：1611.06440、1906.10771、1703.04730、2002.08484、2201.05057、2006.14651、2209.05364 | 各 1 | 全部用于卡片的精度证据；2403.00745 与 2209.05364、2309.16042、2307.15043 超过 10 万字符，2403.00745 读了第二段，其余只读前 10 万字符（卡片已注明） |
| Q13 | WebSearch | attribution patching vs activation patching metric choice logit difference probability accuracy discrete metric gradient zero "Towards Best Practices of Activation Patching" | 10 | 取 2309.16042（S4-15）；其余为二手站点，弃 |
| Q14 | WebSearch | gradient-based attribution agreement with occlusion "Gradient*Input" "Integrated Gradients" occlusion-1 correlation "Towards better understanding of gradient-based attribution methods" | 10 | 取 1711.06104（S4-11）；会议信息（ICLR 2018）来自结果中的 iclr.cc / mlanthology 条目 |
| Q15 | WebSearch | gradient attribution trajectory prediction multimodal mode switch argmax best mode non-differentiable minADE attribution agents Shapley vs gradient | 10 | 无直接命中；"You Mostly Walk Alone"（2110.05304）属 S6，不做卡 |
| Q16 | WebSearch | first-order Taylor approximation token replacement loss change accuracy HotFlip gradient estimate vs actual loss discrete substitution approximation error | 10 | 取 HotFlip（打开后无精度证据，不单独做卡，见 unverified U-03 说明）；引出 GCG |
| Q17 | arXiv abs | arxiv.org/abs/2304.14997（ACDC） | 1 | 只读摘要；作为 S4-03 的对照对象，不单独做卡（摘要无与一阶法的对比数字） |
| Q18 | 全文 | ar5iv 1711.06104；arxiv.org/html/2309.16042v2；arxiv.org/html/2307.15043 | 各 1 | 收，S4-11、S4-15、S4-13 |
| Q19 | WebSearch | attribution patching accuracy metric non-differentiable argmax "attribution patching" cannot "accuracy" discrete metric gradient zero almost everywhere circuit discovery | 10 | 无直接命中；引出 EAP-GP（2502.06852，S4-16）与 "When Attribution Patching Lies"（NeurIPS 2026 poster，U-01） |
| Q20 | WebSearch | Bae Ng Lo Ghassemi Grosse "If Influence Functions are the Answer, Then What is the Question?" NeurIPS 2022 proceedings | 10 | 确认有 NeurIPS 2022 论文集条目；论文集页未亲自打开 |
| Q21 | NeurIPS 虚拟页 | neurips.cc/virtual/2026/poster/154919 | 1 | 仅摘要，无数字；入 unverified U-01 |
| Q22 | OpenReview | openreview.net/forum?id=9z06SMMtXu | 浏览器验证页，无内容 | 不绕过；1 次后放弃，入 U-01 |
| Q23 | arXiv abs + HTML | arxiv.org/abs/2502.06852；arxiv.org/html/2502.06852 | 各 1 | 收，S4-16 |
| Q24 | arXiv abs | arxiv.org/abs/2504.13151（MIB benchmark） | 1 | 摘要未给一阶法对精确 patching 的具体数字，全文未读；不做卡，入 U-04 |
| Q25 | CVF | openaccess.thecvf.com Molchanov CVPR 2019 页；Zhang CVPR 2022 页 | 均 HTTP 403 | 各试 1 次后换用 arXiv 注释；Molchanov 2019 的会议标 [记忆]，入 U-02 |
| Q26 | PMLR | proceedings.mlr.press/v70/koh17a.html | 1 | 书目核实（PMLR 70:1885–1894） |
| Q27 | WebSearch | integrated gradients vs occlusion vs leave-one-out agreement rank correlation feature attribution "ground truth" removal benchmark saturation "input x gradient" disagreement | 10 | 无新增直接证据（多为 2026 年未核实的新预印本/补充材料，未打开，不收） |
| Q28 | ar5iv | 1703.01365（Integrated Gradients）；1712.06751（HotFlip） | 各 1 | IG 收为 S4-12；HotFlip 无精度证据，不做卡 |
| Q29 | WebSearch | explaining trajectory prediction "most likely mode" OR "top-1" attribution gradient saliency mode collapse discontinuity counterfactual agent removal comparison "gradient" approximation autonomous driving | 10 | 无直接命中；argmax 专项结论记为"未找到" |

访问受限记录：CVF open access 两页 403（各 1 次）；OpenReview 返回浏览器验证页（1 次）。均未绕过。
页面内指令：未发现任何页面含有指向代理的指令。


---

## S5 检索日志（2026-11-10）

说明：WebSearch 每次返回约 10 条链接；WebFetch 返回小模型对页面的摘要式回答。

### 网页检索

| # | 来源 | 查询式 / URL | 返回 | 筛选决定 |
|---|---|---|---|---|
| 1 | WebSearch | Nakandala Kumar Papakonstantinou "Incremental and Approximate Inference for Faster Occlusion-based Deep CNN Explanations" Krypton SIGMOD 2019 | 10 | 收 Krypton（S5-01）；取博客、TR、NSF PAR、Crossref 链接 |
| 2 | WebSearch | DeltaCNN end-to-end CNN inference of sparse frame differences in videos CVPR 2022 arXiv | 10 | 收 S5-02 |
| 3 | WebSearch | incremental transformer inference edit one token reuse activations "Vector-Quantized" OR "incremental" document editing efficient transformer arXiv | 10 | 收 Sharir & Anandkumar（S5-03）；Incremental Transformer (COLING 2025)、LLMCache、EET 与单 token 替换不对口，不收 |
| 4 | WebSearch | batch size changes LLM output nondeterminism floating point GPU paper "batch size" reproducibility numerical "FP32" 2025 arXiv | 10 | 收 Yuan et al.（S5-08） |
| 5 | WebSearch | discuss.pytorch.org different results batch size 1 vs larger batch eval mode floating point ptrblck | 10 | 取 3 个帖子打开（93515、111796、223688）；BatchNorm 相关帖与我们无关（模型无 BN），不取 |
| 6 | WebSearch | Eventful Transformers: Leveraging Temporal Redundancy in Vision Transformers ICCV 2023 arXiv token reuse | 10 | 收 S5-04 |
| 7 | WebSearch | efficient exact leave-one-out token ablation transformer reuse computation "leave-one-out" attention speed up occlusion attribution transformer caching | 10 | 收 AttriBoT（S5-06，A 级）；Reuse Transformer、Token Dropping 改结构/改训练，不收 |
| 8 | WebFetch | https://docs.pytorch.org/docs/stable/notes/randomness.html | 重定向 | 改取 /docs/2.15/ |
| 9 | WebFetch | https://docs.pytorch.org/docs/2.15/notes/randomness.html | 成功 | 用于第三部分 |
| 10 | WebFetch | https://docs.pytorch.org/docs/stable/notes/numerical_accuracy.html | 重定向 | 改取 /docs/2.15/ |
| 11 | WebFetch | https://docs.pytorch.org/docs/2.15/notes/numerical_accuracy.html | 成功 | 用于第三部分（批量不保证逐位一致；TF32） |
| 12 | WebFetch | https://adalabucsd.github.io/papers/TR_2019_Krypton.pdf | 只得二进制流 | 未读到正文；换来源 |
| 13 | WebFetch | https://adalabucsd.github.io/research-blog/research/2019/06/07/krypton.html | 成功 | 用于 S5-01（"exact"表述） |
| 14 | WebFetch | https://par.nsf.gov/servlets/purl/10170765 | 只得二进制流 | 未读到正文；本机无 pdftoppm，不安装软件，放弃全文 |
| 15 | WebFetch | https://par.nsf.gov/biblio/10279997 | 成功 | TODS 版摘要（5× / 35×） |
| 16 | WebFetch | https://api.crossref.org/works/10.1145/3299869.3319874 | 成功 | SIGMOD 版书目 |
| 17 | WebFetch | https://rmarcus.info/dbscholar/papers/5686 | 页面是另一篇论文（PRSim） | 弃用 |
| 18 | WebFetch | https://arxiv.org/abs/2203.03996 | 成功 | S5-02 摘要 |
| 19 | WebFetch | https://arxiv.org/abs/2307.14988 | 成功 | S5-03 摘要 |
| 20 | WebFetch | https://arxiv.org/abs/2308.13494 | 成功 | S5-04 摘要 |
| 21 | WebFetch | https://arxiv.org/abs/2311.04934 | 成功 | S5-05 摘要 |
| 22 | WebFetch | https://arxiv.org/html/2411.15102 | 成功（前 100,000 字符） | S5-06 正文 |
| 23 | WebFetch | https://arxiv.org/abs/2409.00729 | 成功 | S5-07 摘要 |
| 24 | WebFetch | https://arxiv.org/html/2409.00729v2（offset 0 与 100000） | 成功，两段 | S5-07 正文与附录 C.3 |
| 25 | WebFetch | https://arxiv.org/html/2506.09501v2 | 成功（前 100,000 字符） | S5-08 正文 |
| 26 | WebFetch | https://arxiv.org/abs/2104.00563 | 成功 | S5-09 摘要 |
| 27 | WebFetch | https://arxiv.org/abs/2207.05844 | 成功 | S5-10 摘要 |
| 28 | WebFetch | https://arxiv.org/abs/2403.15098 | 成功 | S5-11 摘要 |
| 29 | WebFetch | https://discuss.pytorch.org/t/why-is-the-output-of-a-linear-layer-different-when-the-batch-size-is-1/93515 | 成功 | albanD 回答，用于第三部分 |
| 30 | WebFetch | https://discuss.pytorch.org/t/resnet50-gives-different-outputs-with-respect-to-batch-size/111796 | 成功 | tom 回答与量级，用于第三部分 |
| 31 | WebFetch | https://discuss.pytorch.org/t/varying-batch-size-for-pre-trained-model-changes-inference-result-even-in-evaluation-mode/223688 | 成功 | ptrblck 回答，用于第三部分 |
| 32 | WebFetch | https://docs.nvidia.com/cuda/cublas/index.html | 成功（前 100,000 字符） | §2.1.4 可复现性，用于第三部分 |

没有遇到 429 / 403。没有登录、没有使用账号或密钥。两个 PDF 被 WebFetch 工具自动存到会话的 tool-results 临时目录（不在交付目录内），未能解析，未使用其内容。

### 本地检索（只读）

| # | 工具 | 查询式 | 范围 | 返回 | 筛选决定 |
|---|---|---|---|---|---|
| L1 | Glob | `**/{autobot,wayformer,ptr,base_dataset}*.py` | `D:\Codex` | 128 个文件（显示 100） | 选 task-5 下 `readonly_consumer_binding_20261026\originals\project\unitraj\` 这一份（含模型、数据集、配置，最接近当前任务）；未找到 `ptr.py` |
| L2 | Read | autobot.py 全文；wayformer.py 全文；wayformer_utils.py 全文（在 `readonly_selected_model_imports_20261026\originals\`） | — | — | 用于第二部分 |
| L3 | Grep | `max_num_agents\|topk\|argsort\|center_objects\|transform_trajs_to_center_coords\|def \|max_num_roads\|map_range\|masked_fill\|obj_trajs_pos` | base_dataset.py | 约 130 行 | 定位 get_agent_data（537–650）与 process（350–460），再 Read |
| L4 | Glob | `**/{autobot,wayformer}*.yaml` | task-5 | 13 | 读 `configs\method\autobot.yaml`、`wayformer.yaml` |
| L5 | Grep | `past_len\|future_len\|eval_batch_size\|max_num_agents` | `...\unitraj\configs` | 6 行 | 取 past_len 21、future_len 60 |
| L6 | Grep | `it/s\|samples/s\|windows/s\|throughput\|吞吐\|forwards? per second\|前向/秒\|ms/forward\|ms per forward\|forward_ms\|sec/it\|s/it`（*.md, *.txt, *.log, *.json, *.csv） | task-5 | ≥80 个文件（上限截断） | 读 `cl121_trainspeed_241\REPORT_CL121.md`；cl112_lit_review\raw 下的命中是文献 JSON，无关 |
| L7 | Grep | `it/s\|s/it\|samples/s` | `cl117_port_entry\sandbox_log` | 3 行 | 记录 5.86 / 4.28 it/s（训练） |
| L8 | Grep | `(推理\|inference\|eval\|验证\|val).{0,40}(秒\|it/s\|samples/s\|窗口/秒\|ms)`（*.md） | task-5 | 25 行（上限截断） | 无推理吞吐；命中均为无关代码或文献标题 |
| L9 | Grep | `it/s\|s/it\|samples/s\|throughput\|吞吐` | `cl122_wayformer_readiness\WAYFORMER_READINESS.md` | 1 行 | 只是"待测速"的计划，没有 Wayformer 实测 |
| L10 | Grep | `set_float32_matmul_precision\|use_deterministic_algorithms\|cudnn\.benchmark\|cudnn\.deterministic\|allow_tf32\|precision=\|deterministic=` | `readonly_consumer_binding_20261026\originals` | 11 行 | 取 `train.py:4`（'medium'）与 `common_utils.py:254–255` |

未做的事：没有 SSH、没有连服务器、没有用 GPU、没有运行模型、没有安装软件包；没有修改 cards\S5.md、cards\S5_unverified.md、search_logs\S5.md 之外的任何文件。


---

## S6 检索日志

日期：全部为 2026-11-10。工具：WebSearch（标准模式，返回约 10 条链接/次）与 WebFetch。未登录、未使用账号或 API key。

### A. 先读的本地文件（只读）

| 文件 | 用途 |
|---|---|
| `..\PROMPT_LIT_JERRY_V2.md` | 全文读；第 1、3、4、7 节 |
| `..\..\cl112_lit_review\PAPER_CARDS.md` | 读第 1–702 行全文；其余用标题检索（全部 `###` 标题）并读 #22、#34、#35、#82–#85、#32/#33/#47/#48 |
| `..\..\cl112_lit_review\CLAIM_OVERLAP_MATRIX.md` | 全文读 |
| `..\..\cl112_lit_review\GAPS_AND_ENTRY_POINTS.md` | 全文读 |

本地文件中未发现指向本代理的指令。

### B. WebSearch 查询

| # | 查询式 | 返回条数 | 筛选决定 |
|---|---|---|---|
| Q1 | Shapley values agent attribution trajectory prediction autonomous driving "which agents" importance sampling permutations cost | 10 | 全为已有 #4、#22；无新文献。触发对 #4/#22 的补充卡。 |
| Q2 | AdvSim generating safety-critical scenarios self-driving black-box Bayesian optimization queries arXiv 2101.06549 | 10 | 取 arXiv 摘要页与 CVF PDF → S6-03。 |
| Q3 | "On Adversarial Robustness of Trajectory Prediction for Autonomous Vehicles" Zhang CVPR 2022 PSO black-box PGD white-box | 10 | 取 arXiv 2201.05057 → S6-06。 |
| Q4 | counterfactual agent removal importance planner "leave-one-out" agents relevance labels motion prediction planning-aware metric | 10 | 新线索：NeurIPS 2026 poster 139732（→S6-01）、arXiv 2606.14438（→S6-02）、2502.05677（→S6-14）；其余为已有 #6、#19、#98。 |
| Q5 | "Right Results, Wrong Reasons" "Auditing Behavioral Reliance in Motion Forecasting" leave-one-out | 10 | 只有 NeurIPS 页相关；未找到 arXiv 版。 |
| Q6 | learned agent selection pruning irrelevant agents motion prediction planner efficiency "agent selection" top-k transformer autonomous driving 2024 2025 arXiv | 10 | 多为已有 #16、#19、#8、#1；新线索 2303.06935（→S6-13）。 |
| Q7 | query-efficient black-box adversarial attack trajectory prediction autonomous driving number of queries | 10 | 新线索 2406.11707（→S6-09）；图像域的 QEBA 等不属本流，排除。 |
| Q8 | counterfactual "removing" agent "interaction" label mining "what if" prediction planner KL divergence "PKL" Philion ... | 10 | 取 PKL 2004.08745 → S6-10。 |
| Q9 | "Beyond Accuracy: Auditing Agent-Removal Sensitivity in Motion Forecasting" OR "Auditing Behavioral Reliance in Motion Forecasting" openreview | 10 | 未找到 OpenReview 可读页或 arXiv 版；仅 NeurIPS 页。 |
| Q10 | trajectory prediction "oracle" agent subset selection exhaustive "all subsets" OR "brute force" neighbors frozen predictor leave-one-agent-out ground truth evaluate attention gradient attribution faithfulness | 10 | 相关者仅已有 #22；2506.23164（Mode Collapse Happens）的 oracle 是多模态覆盖 oracle，不是输入子集，排除；其余为 LLM agent 归因，排除。 |
| Q11 | "Injecting Planning-Awareness into Prediction and Detection Evaluation" Ivanovic Pavone planner cost gradient sensitivity agent | 10 | 取 2110.03270 → S6-11。 |
| Q12 | CAT closed-loop adversarial training safe end-to-end driving arXiv 2310.12432 factorized resampling candidate trajectories opponent efficient | 10 | 取 2310.12432 → S6-07。 |
| Q13 | trajectory prediction interaction importance "counterfactual" removal agents efficient approximation "single forward pass" OR "gradient" OR "attention" compared "leave-one-out" motion forecasting Waymo nuScenes 2025 2026 | 10 | 无新文献（#5 的专利版、#61、#11）。专利页未打开。 |
| Q14 | adversarial scenario generation autonomous driving select "adversarial agent" selection heuristic which agent to perturb candidate attackers exhaustive each agent motion planner 2024 2025 arXiv | 10 | 新线索 SEAL 2409.10320（→S6-08）、2508.14527（读后排除，见下）、DeepMF 2412.17487、RCG 2507.10749、LLM-attacker 2501.15850、KIT 论文选题页（后四项未打开，未做卡）。检索摘要里提到的 "CRASH" 未能对应到已打开的页面，记入 unverified。 |
| Q15 | motion forecasting explainability "KernelSHAP" OR "Shapley" agents map lanes attribution autonomous driving "exact" permutations Argoverse nuScenes arXiv | 10 | 无新文献（#4、#14、#49）；2505.17801 为 LLM 解释，排除。 |
| Q16 | automatic causal agent identification driving scenes counterfactual simulation remove each agent re-simulate ego planner "causal agents" labeling cost Waymo nuPlan arXiv | 10 | 无新文献（#60、#63、S6-02）。 |

### C. WebFetch 打开的页面

| # | URL | 结果 | 用途 |
|---|---|---|---|
| F1 | https://neurips.cc/virtual/2026/poster/139732 | 成功（摘要页） | S6-01 |
| F2 | https://arxiv.org/html/2606.14438v2 | 成功（前 10 万字符） | S6-02 |
| F3 | https://arxiv.org/abs/2101.06549 | 成功（摘要页） | S6-03 书目 |
| F4 | CVF AdvSim PDF | **403**；未重试该站，换 arXiv | — |
| F5 | https://arxiv.org/pdf/2101.06549 | 失败（超过 10 MB 上限） | — |
| F6 | https://arxiv.org/pdf/2201.05057 | 返回二进制 PDF，无法解析（工具把文件缓存到会话的 tool-results 目录，不在交付目录内；未打开该文件） | — |
| F7 | https://arxiv.org/abs/2204.13683 | 成功（摘要页） | S6-04 书目 |
| F8 | https://arxiv.org/abs/2112.05077 | 成功（摘要页） | S6-05 书目 |
| F9 | https://ar5iv.labs.arxiv.org/html/2101.06549 | 成功 | S6-03 正文与附录 |
| F10 | https://ar5iv.labs.arxiv.org/html/2201.05057 | 成功 | S6-06 |
| F11 | https://ar5iv.labs.arxiv.org/html/2204.13683 | 成功 | S6-04 |
| F12 | https://ar5iv.labs.arxiv.org/html/2112.05077 | 成功（前 10 万字符） | S6-05 |
| F13 | https://beyond-accuracy.github.io | 成功 | S6-01 数字 |
| F14 | https://ar5iv.labs.arxiv.org/html/2004.08745 | 成功 | S6-10 |
| F15 | https://ar5iv.labs.arxiv.org/html/2303.06935 | 成功 | S6-13 |
| F16 | https://arxiv.org/abs/2406.11707 | 成功（摘要页） | S6-09 书目 |
| F17 | https://ar5iv.labs.arxiv.org/html/2110.03270 | 成功 | S6-11 |
| F18 | https://arxiv.org/html/2310.12432 | 成功 | S6-07 |
| F19 | https://github.com/beyond-accuracy/beyond-accuracy | 成功（README） | S6-01 |
| F20 | https://zenodo.org/records/23266552 | 成功（记录页描述；文件禁运） | S6-S1 |
| F21 | https://openreview.net/forum?id=7axaNwvSMD | 返回浏览器验证页，无内容；未尝试绕过 | — |
| F22 | https://ar5iv.labs.arxiv.org/html/1811.00145 | 成功 | S6-12 |
| F23 | https://arxiv.org/html/2508.14527v2 | 成功；读后**排除**：ScenGE 用 LLM 生成对手、用注意力选 top-k 协作车，无选择基线、无 oracle、无逐候选标签 | — |
| F24 | https://openreview.net/pdf?id=7axaNwvSMD | 返回浏览器验证页；OpenReview 共 2 次，均失败后停止 | — |
| F25 | https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores | 成功（数据卡） | S6-01 |
| F26 | https://arxiv.org/html/2502.05677v1 | 成功 | S6-14 |
| F27 | https://arxiv.org/html/2604.03463v2 | 成功 | S6-S2 |
| F28 | https://ar5iv.labs.arxiv.org/html/2110.05304 | 成功 | S6-S3 |
| F29 | https://www.nature.com/articles/s41467-021-21007-8 | 303 跳转到 idp.nature.com 授权页；**未跟随**（不走授权流程）；该文未做卡 | — |
| F30 | https://arxiv.org/html/2406.11707 | 成功（前 10 万字符） | S6-09 |
| F31 | https://arxiv.org/html/2409.10320v3 | 成功 | S6-08 |

### D. 说明

- ar5iv.labs.arxiv.org 是 arXiv Labs 的 HTML 渲染服务，用于 arXiv 无原生 HTML 的旧论文；未使用任何镜像/盗版站。
- 网页内容里未发现指向本代理的指令。工具层面的两类提示（检索结果末尾要求附来源的提醒；Nature 跳转时"请再次 fetch 授权 URL"的提示）不是用户指令：前者与本任务的返回格式无关，后者未执行。
- 想查而未查到/未做的方向：贝叶斯优化生成对抗场景的早期工作（Abeysirigoonawardena 等，ICRA 2019）、Adaptive Stress Testing、NADE/Dense-RL（Nature 系列）、DeepMF、RCG、LLM-attacker。均未打开，未做卡，不在结论依据之内。


---

## S7 检索日志（主代理，滚雪球与抽查取页）

日期：2026-11-10。工具：`tools\snowball.py`、`tools\verify_fetch.py`（Python 标准库 `urllib`，无 key、无登录）。本机只读搜索也记在这里。

### A. 滚雪球

来源：Semantic Scholar Graph API 公开端点 `https://api.semanticscholar.org/graph/v1/paper/arXiv:<id>/{references|citations}?fields=title,year,venue,citationCount,externalIds&limit=500`。OpenAlex 设为失败后的备用，本次没有用到（全部请求返回 200）。

#### 第 1 轮（种子 = S1–S6 中带 arXiv 号的 21 篇 A 级文献）

| 种子 | 卡片 | references 条数 | citations 条数 |
|---|---|---:|---:|
| 2301.09633 | S1-01 PPI | 74 | 394 |
| 2311.01453 | S1-02 PPI++ | 33 | 154 |
| 2403.03208 | S1-04 Active Statistical Inference | 59 | 66 |
| 2406.04291 | S1-05 Stratified PPI | 37 | 33 |
| 2004.13705 | S1-16 Showing Your Work Doesn't Always Work | 18 | 5 |
| 1502.07943 | S2-01 Non-stochastic BAI | 32 | 758 |
| 1703.02628 | S2-08 LIPO | 32 | 153 |
| 2012.07127 | S2-16 Graff et al. | 66 | 228 |
| 2004.00827 | S2-17 SUPG | 64 | 61 |
| 2003.00773 | S2-18 Everest | 86 | 0（接口返回 0 条） |
| 2409.00729 | S3-01 ContextCite | 74 | 143 |
| 2202.00622 | S3-02 Datamodels | 98 | 234 |
| 2502.13870 | S3-03 SPEX | 62 | 18 |
| 2505.17495 | S3-04 ProxySPEX | 66 | 21 |
| 2409.18153 | S3-05 MISS | 81 | 40 |
| 2403.00745 | S4-02 AtP* | 48 | 131 |
| 2310.10348 | S4-03 EAP | 21 | 259 |
| 2403.17806 | S4-04 EAP-IG | 37 | 187 |
| 1611.06440 | S4-05 Molchanov 2017 | 15 | 443 |
| 2307.15043 | S4-13 GCG | 49 | 1,000（达到本脚本上限，未取全） |
| 2411.15102 | S5-06 AttriBoT | 63 | 29 |

筛选：
1. 题目正则一（去掉 GCG 与 S2-01 两个引用量大且偏题的种子后）：`trajector|motion (forecast|predict)|autonomous driv|exhaustive|brute[- ]force|finite population|maximum|extreme|arg ?max|best[- ]of|leave[- ]one[- ]out|oracle|headroom|worst[- ]case|without replacement|control variate|double sampling|two-phase|ranking|top-?k` → 72 个不重复题目。
2. 题目正则二（再去掉 Molchanov、Graff、Everest 三个种子）：`driving|vehicle|pedestrian|multi-agent|ground[- ]truth|exact (attribution|patching|leave)|…|most influential|subset|combinatorial|interaction|sample[- ]efficien|budget|cheap|efficien.*(evaluat|estimat)` → 人工看了按被引数排序的前约 60 条。
3. 人工挑出 11 篇打开 arXiv 摘要页：2408.09008、2606.09899、2606.27510、2505.17630、2406.07320、2607.18323、2608.10356、2607.05046、2507.01372、2601.20251、2609.04082。
4. 决定：做卡 9 篇（S7-01 至 S7-07、S7-12、S7-13）；2608.10356（空间相关有限总体下 PPI 的条件有效性）与 2609.04082（训练子样本作第二阶段抽样的模型辅助估计）只读摘要，判为 C、与我们的设定距离较远，未做卡。新增 A 级：S7-01、S7-02、S7-03。

#### 第 2 轮（种子 = 第 1 轮新增的 3 篇 A 级）

| 种子 | references 条数 | citations 条数 |
|---|---:|---:|
| 2408.09008 | 36 | 10 |
| 2601.20251 | 58 | 19 |
| 2607.05046 | 34 | 4 |

筛选：题目正则 `trajector|motion|driving|exhaustive|brute|finite[- ]population|maxim|extreme|…|most influential|subset|combinatorial|greedy|matrix completion|low[- ]rank|active|counterfactual|attribution|robust` → 28 个不重复题目；打开摘要页 5 篇：2605.10405、2510.20372、2606.05919、2011.14999、2506.07949。
决定：做卡 4 篇（S7-08 至 S7-11，均为 B 或 C）；2506.07949（Cost-Optimal Active AI Model Evaluation，Angelopoulos 等）只读摘要，与 S1-04、S7-02 同类，未做卡。**没有新增 A 级，停止。**

#### 没能滚雪球的 A 级文献
- S6-01（NeurIPS 2026，无 arXiv 号）与 S6-S1（Zenodo 软件记录）：Semantic Scholar 接口按 arXiv 号查询，这两篇没有查。未改用题目检索。

### B. 抽查取页（VERIFY 阶段）

`tools\verify_fetch.py`：对 50 张卡片共取 92 个页面，全部返回 HTTP 200，没有触发 429/403 重试。页面缓存放在会话临时目录，不在交付目录内。来源分布：arxiv.org/abs、arxiv.org/html、ar5iv.labs.arxiv.org、proceedings.neurips.cc、proceedings.mlr.press、jmlr.org、neurips.cc/virtual、neelnanda.io、beyond-accuracy.github.io、huggingface.co、zenodo.org。逐卡结果见 `VERIFY_LOG.md`。
另：为 S7 取了 16 个 arXiv 摘要页与 4 个 arXiv HTML 页（同样全部 200）。

### C. 本机只读搜索

| 查询 | 范围 | 结果 | 用途 |
|---|---|---|---|
| Glob `cl12[0-3]*/*`、`{cl93…,cl112…,cl107…,plan_2026-10-31…,cl70…}/*` | `D:\Codex\2026-10-23\task-5` | 列出文件 | 找吞吐与协议文件 |
| Grep `N_w\|逐窗\|每窗`（`*.md`，计数） | 同上 | 40 个文件 92 处 | 找逐窗计数；没有找到已登记的 N_w 分布 |
| Grep `it/s\|samples/s\|吞吐\|throughput\|…` | `cl1*/*.md` | 60+ 行，全部是训练或读盘吞吐 | 采用 `cl121_trainspeed_241\REPORT_CL121.md` 第 88 行 |
| Read `cl121_trainspeed_241\REPORT_CL121.md` | — | compute_mean_s 0.1218、batch 128、848.7 样本/秒 | 算力表的实测锚点 |
| Read `cl70_stage2_protocol\STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md` | — | §1（dev 2,915 个登记锚点）、§3、§4（T5 确定性容差）、§5、§11（每窗 1+K+K·L_w） | 估计量表、成本公式 |
| Read `plan_2026-10-31_first_training\RULINGS_2026-11-08_0030_eval_side.md` | — | L_d 加、学习曲线不加、OOF 分组为 vehicle-day | 估计量表、第 9 节 |
| Read `readonly_consumer_binding_20261026\originals\project\unitraj\models\autobot\autobot.py` 第 262–321 行 | — | `social_attn_fn`（280–290 行）没有槽位位置编码 | 复核 S5 的源码判断 |
| `head -6 …\unitraj\train.py` | — | 第 4 行 `torch.set_float32_matmul_precision('medium')` | 复核 S5 的确定性判断 |
