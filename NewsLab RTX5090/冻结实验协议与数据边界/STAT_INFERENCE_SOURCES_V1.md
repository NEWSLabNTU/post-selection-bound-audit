# STAT-INFERENCE 决策稿来源摘录与访问记录

状态：本地审阅证据；不是统计有效性证书。日期2026-10-21，Asia/Shanghai。
以下均匿名访问公开论文/出版页，未使用凭据。S1–S4公开摘要本轮复核请求的本机起始时间为2026-10-21T10:24:49.857+08:00（时间戳为请求批次记录，不是网站更新时间）。S5/S6在本轮此前批次访问，时间记录点为2026-10-21T10:23:11.462+08:00。全文阅读范围另列；本文件保存关键短摘录/字段，不是完整网页镜像。

## S1 — CV估计对象和嵌套CV

- 作者：Stephen Bates, Trevor Hastie, Robert Tibshirani。
- 标题：Cross-validation: what does it estimate and how well does it do it?
- 来源类型：作者arXiv论文、期刊出版页。
- URL：https://arxiv.org/abs/2104.00673v4
- 期刊URL：https://doi.org/10.1080/01621459.2023.2197686
- 日期字段：arXiv v4为2022-07-18；期刊卷119、2024、1434–1445，online publication 2023-05-15，不能混为2024首次预印本。
- 阅读范围：摘要、出版页公开说明、作者PDF可解析的引言。
- 短摘录：“the standard confidence intervals for prediction error derived from cross-validation may have coverage far below the desired level.”
- 支撑：估计某次模型与估计学习过程平均性能不同；共享训练会影响普通区间；有嵌套CV等改进路径。
- 不支持：本项目神经选择器已满足任何定理，或CV完全没有泛化解释。本稿没有实现其嵌套CV算法。

## S2 — 稳定性条件下的CV推断

- 作者：Pierre Bayle, Alexandre Bayle, Lucas Janson, Lester Mackey。
- 标题：Cross-validation Confidence Intervals for Test Error。
- 来源类型：NeurIPS 2020原论文/arXiv。
- URL：https://arxiv.org/abs/2007.12671v2
- 全文URL：https://arxiv.org/html/2007.12671
- 日期字段：v2为2020-10-31；NeurIPS 2020。
- 阅读范围：摘要、引言、渐近线性/独立同分布与稳定性条件所在第2–4节的可解析条款。
- 短摘录：“under weak stability conditions on the learning algorithm”
- 支撑：有效CV推断存在，但有条件，不能不检查条件直接套用。
- 不支持：从40天数据或若干种子表现平稳就证明本项目的渐近稳定性。

## S3 — 比较稳定不等于单模型稳定

- 作者：Alexandre Bayle, Lucas Janson, Lester Mackey。
- 标题：The Relative Instability of Model Comparison with Cross-validation。
- 来源类型：作者arXiv论文。
- URL：https://arxiv.org/abs/2508.04409v3
- 全文URL：https://arxiv.org/html/2508.04409v3
- 日期字段：首次2025-08-06；v3修订2026-06-04。
- 阅读范围：摘要、主要反例、第4节及第6节的限制与替代区间构造。
- 短摘录：“even simple, individually stable models can generate relatively unstable comparisons”
- 支撑：比较的稳定性需要单独对待，不可由每个模型分别稳定自动推出。
- 限制：正文反例针对Lasso/soft-thresholding；不能说论文已经证明signed-response MLP不稳定。论文也讨论有条件的替代保守区间，并未宣称所有CV比较都无效。

## S4 — 无分布通用无偏方差估计的限制

- 作者：Yoshua Bengio, Yves Grandvalet。
- 标题：No Unbiased Estimator of the Variance of K-Fold Cross-Validation。
- 来源类型：JMLR官方论文页。
- URL：https://jmlr.org/papers/v5/grandvalet04a.html
- 日期字段：5(Sep):1089–1105，2004。
- 阅读范围：官方摘要。
- 短摘录：“no universal (valid under all distributions) unbiased estimator”
- 支撑：不能默认存在不加假设的通用方差修补。
- 不支持：不存在任何有偏但一致估计、保守区间或条件有效方法。此次不是全文精读，不借它证明本项目无法做正式推断。

## S5 — bootstrap方法出处（有限可访问）

- 作者：A. C. Davison, D. V. Hinkley。
- 书名及章节：Bootstrap Methods and their Application，Chapter 5, Confidence Intervals。
- 来源类型：Cambridge University Press公开章节出版页。
- URL：https://www.cambridge.org/core/books/abs/bootstrap-methods-and-their-application/confidence-intervals/499FDF2036D956E7B7E7FB7F25D08B13
- DOI：https://doi.org/10.1017/CBO9780511802843.006
- 日期字段：print 1997；online 2013-06-05；页191–255。
- 访问结果：仅出版信息与预览说明，未登录/付费获取全文。
- 证据字段：章节名“Confidence Intervals”，作者及页码。
- 使用边界：仅标记bootstrap区间是既有方法；不把此页当作本稿分层比率studentized公式或真实覆盖率已经验证的证据。公式需独立实现及合成检查。

## S6 — 旧Holm方案的来源核对（不是本稿推荐的新增方法）

- 作者：Sture Holm。
- 标题：A Simple Sequentially Rejective Multiple Test Procedure。
- 来源类型：期刊目录/出版社托管档案元数据。
- URL：https://www.jstor.org/stable/4615733
- 目录URL：https://www.jstor.org/stable/i412579
- 日期字段：Scandinavian Journal of Statistics 6(2), 65–70，1979。
- 访问结果：目录能核对题名、页码；文章页本轮未返回可解析全文。不尝试认证。
- 使用边界：本稿建议统一同时区间，不把文献元数据当作对当前OOF输入p值有效性的保证。

## 访问失败与非证据材料

- https://arxiv.org/html/2104.00673v5 返回404；不能把不存在的v5作为来源，改用已核实的v4摘要/出版页。
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11412612/ 返回验证码提示，未绕过；结论不依赖该页面。
- 搜索结果中的论坛、百科、二手摘要没有用于技术论证。
- 本轮不是重新做全面论文查新；只核查统计设计相关论断，不能据此声称新的轨迹方法没有先例。

## 本地既有证据

1. EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_1.md：研究问题、数据边界、未完成统计门。
2. split_registration_v2.json：139/40/243/20天及城市数；只读登记JSON，不读取对应DB或ZIP。
3. Q2_core_lock.md：原OOF参考区间的限制、三种子分别评估、1%门槛的历史口径。
4. REVIEW_MANIFEST_V1_1.json：父稿与既有来源的文件身份。

本地源文件及本稿SHA256记录在STAT_INFERENCE_PROPOSAL_MANIFEST_V1.json；旧文件未覆盖。

