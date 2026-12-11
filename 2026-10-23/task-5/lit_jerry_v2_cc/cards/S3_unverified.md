# S3 未能核实或书目信息矛盾的条目

日期：2026-11-10。以下条目供主代理并入 `UNVERIFIED.md`。

## 一、书目信息不一致
1. **Datamodels（S3-02）题目不一致。** arXiv 2202.00622 v1 题目为 "Datamodels: Predicting Predictions from Training Data"；PMLR v162 页面题目为 "Datamodels: Understanding Predictions with Data and Data with Predictions"。作者相同。引用时需决定用哪个版本的题目（建议正式引用用 PMLR 题目，并注明 arXiv 题目）。
2. **Shapley-Taylor（S3-18）作者顺序不一致。** arXiv 1902.05622 页：Dhamdhere, Agarwal, Sundararajan；PMLR v119 页：Sundararajan, Dhamdhere, Agarwal。
3. **SPEX（S3-03）作者顺序不一致。** arXiv 页把 Kannan Ramchandran 排在 Bin Yu 之前；PMLR v267 页把 Bin Yu 排在 Ramchandran 之前。另：搜索结果显示同名条目也出现在 ICLR 2025 的某个 workshop 列表中，未打开核实。
4. **Leverage SHAP（S3-09）版本日期。** arXiv abs 页显示当前版本 v3 提交于 2026-10-08（v1 2024-10-02，v2 2025-03-10）。本次读的是 v3 HTML；表 1 数字是否与 ICLR 2025 camera-ready 完全一致未核对。

## 二、会议/期刊未在出版方页面核实（只依据 arXiv comments 字段）
5. **FastSHAP（S3-15）**：ICLR 2022，依据 arXiv comments "ICLR 2022 Camera Ready"。OpenReview 页面返回浏览器验证页，未绕过。
6. **Leverage SHAP（S3-09）**：ICLR 2025，依据 arXiv comments。
7. **Improving KernelSHAP（S3-08）**：AISTATS 2021，依据 arXiv comments；PMLR 卷号页码未查。
8. **KernelSHAP（S3-07）**：NIPS 2017，依据 arXiv comments "To appear in NIPS 2017"；proceedings 页未打开。
9. **MISS（S3-05）**：NeurIPS 2024，依据 arXiv comments；proceedings 页未打开。
10. **Rethinking Data Shapley（S3-06）**：ICML 2024，依据 arXiv comments；只读了摘要，正文与 PMLR 页均未打开，卡片中的方法描述仅来自摘要。
11. **Kernel Banzhaf（S3-14）**：发表会议未能确认。arXiv HTML 关键词行有 "ICML" 字样，但页面没有录用声明；abs 页未单独打开。按预印本引用。

## 三、数值未能取得（在图中，或页面被截断）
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

## 四、读取方式带来的总体限制
23. 全部正文都是经 WebFetch 的小模型转述读取的，不是直接逐字阅读 PDF。卡片里的数字均来自转述给出的表号/节号，主代理按 PROMPT 第 4 节复核 A 级卡片时，请直接对照原文表格。带引号的原文引用同理，标注了"未逐字对照 PDF"的需要复核。
24. 多篇论文只读了前 100000 字符（见 search_logs/S3.md 的 B 表），附录中的内容没有覆盖。
