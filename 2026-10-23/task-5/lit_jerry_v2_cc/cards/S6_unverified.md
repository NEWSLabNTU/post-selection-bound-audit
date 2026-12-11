# S6 未能核实或书目信息矛盾的条目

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
