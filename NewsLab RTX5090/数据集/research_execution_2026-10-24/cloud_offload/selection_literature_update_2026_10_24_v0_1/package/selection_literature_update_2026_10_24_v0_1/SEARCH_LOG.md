# 文献搜索日志

检索与一手来源访问日期为2026-10-24 UTC。以当前实际可见版本为准；不把抓取时间当发表日期，不推断未来论文。此为针对性查新，不是PRISMA式穷尽综述。

## 范围与纳入标准

对象为轨迹/运动预测中的周边agent选择、过滤、剪枝、检索、子集、输入归因、删除/插入/替换与oracle。优先三项点名论文，扩展直接机制先例和近邻反例。纳入机制结论必须打开论文全文或作者官方代码/项目页；搜索snippet仅用于发现。最终矩阵14条机制/背景全文条目，加1条仅作骨干识别的AutoBot元数据条目。

## 执行的查询

以下为三支全文核查及汇总检索的去重查询；同组结果可共享，条目不代表每次结果均逐篇纳入。

1. `"Selective Social" trajectory prediction`
   - Matched arXiv:2506.18291; opened official abstract, HTML, PDF.
2. `"Super Agents" trajectory prediction`
   - Matched arXiv:2604.03463; opened official abstract, v1/v2 HTML and current PDF.
3. `"Selective Social-Interaction" github`
   - No verified official code hit.
4. `"Super Agents and Confounders" github Jost`
   - No verified official code hit.
5. `"Selective Social-Interaction" "freeze"`
   - No clarification beyond paper section 3.3.
6. `"Super Agents and Confounders" "github.com"`
   - No verified official code hit.
7. `"Super Agents and Confounders" Jost Freiburg`
   - arXiv plus secondary indexes; secondary summaries not used as evidence.
8. `"Selective Social-Interaction via Individual Importance" Ukita 2025`
   - Author homepage located; opened page did not expose publication listing, so search snippet not used to substantiate paper claims.
9. `trajectory prediction agent selection counterfactual removal importance agents pruning`
   - Broad discovery; excluded LLM agents, channel pruning, path planning, output-goal filtering. FIMP/importance filtering left to other branches or adjacent, not evidence for exact one-swap.
10. `trajectory forecasting agents deletion attribution oracle selection`
   - Broad discovery; excluded LLM agents, channel pruning, path planning, output-goal filtering. FIMP/importance filtering left to other branches or adjacent, not evidence for exact one-swap.
11. `trajectory prediction agent filtering interaction importance`
   - Broad discovery; excluded LLM agents, channel pruning, path planning, output-goal filtering. FIMP/importance filtering left to other branches or adjacent, not evidence for exact one-swap.
12. `trajectory prediction "Shapley" agents`
   - Found YMWA, CausalAgents, XHGP; opened full primary PDFs/HTML.
13. `trajectory prediction "removing" "agents" explainability`
   - Found YMWA, CausalAgents, XHGP; opened full primary PDFs/HTML.
14. `trajectory prediction "causal" "remove" agents importance`
   - Found YMWA, CausalAgents, XHGP; opened full primary PDFs/HTML.
15. `trajectory forecasting "input" "oracle" agent selection`
   - Found YMWA, CausalAgents, XHGP; opened full primary PDFs/HTML.
16. `CausalAgents A Robustness Benchmark for Motion Forecasting using Causal Relationships 2022 arxiv`
   - Resolved official repositories, versions and publication records.
17. `"Towards explainable motion prediction using heterogeneous graph representations" arxiv`
   - Resolved official repositories, versions and publication records.
18. `"You Mostly Walk Alone" github`
   - Resolved official repositories, versions and publication records.
19. `"trajectory prediction" "agent selection" "oracle"`
   - No exact one-swap candidate found. Streaming forecasting uses oracle tracking/lifecycle rather than input-utility oracle; identity swaps and navigation position swaps are different actions. Edge deployment budgets handled by parent.
20. `"motion forecasting" "agent selection" "oracle"`
   - No exact one-swap candidate found. Streaming forecasting uses oracle tracking/lifecycle rather than input-utility oracle; identity swaps and navigation position swaps are different actions. Edge deployment budgets handled by parent.
21. `"trajectory prediction" "swap" "agents"`
   - No exact one-swap candidate found. Streaming forecasting uses oracle tracking/lifecycle rather than input-utility oracle; identity swaps and navigation position swaps are different actions. Edge deployment budgets handled by parent.
22. `"trajectory prediction" "fixed" "agent budget"`
   - No exact one-swap candidate found. Streaming forecasting uses oracle tracking/lifecycle rather than input-utility oracle; identity swaps and navigation position swaps are different actions. Edge deployment budgets handled by parent.
23. `"trajectory prediction" "neighbor" "replacement"`
   - YMWA strongest random-neighbor overlap. TrajICL retrieves training examples rather than current neighboring-agent inputs; not promoted as direct mechanism match.
24. `"trajectory prediction" "same scene" "random" "agent"`
   - YMWA strongest random-neighbor overlap. TrajICL retrieves training examples rather than current neighboring-agent inputs; not promoted as direct mechanism match.
25. `"motion forecasting" "agent" "subset selection"`
   - YMWA strongest random-neighbor overlap. TrajICL retrieves training examples rather than current neighboring-agent inputs; not promoted as direct mechanism match.
26. `"motion prediction" "one-swap" OR "one swap" OR "input audit"`
   - YMWA strongest random-neighbor overlap. TrajICL retrieves training examples rather than current neighboring-agent inputs; not promoted as direct mechanism match.
27. `WIMP What If Motion Prediction Khandelwal 2020 paper agents counterfactual`
   - Backward citation from XHGP to WIMP; opened arXiv metadata and full PDF, found explicit actor replacement Fig5 and hindsight map-polyline oracle §4.2. Did not confuse map-polyline oracle with agent selection.
28. `"What-If Motion Prediction" "remove"`
   - Backward citation from XHGP to WIMP; opened arXiv metadata and full PDF, found explicit actor replacement Fig5 and hindsight map-polyline oracle §4.2. Did not confuse map-polyline oracle with agent selection.
29. `"Snapshot" "trajectory prediction" agent`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
30. `"Snapshot" "motion prediction" agent selection`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
31. `trajectory prediction agent retrieval selection subset fixed budget`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
32. `"trajectory prediction" "agent selection" retrieval`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
33. `"motion forecasting" "agent selection" subset`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
34. `"trajectory prediction" "retrieval" "agents" selection budget`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
35. `"Snapshot" "agent" "selection" trajectory prediction -LLM -terminal -software`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
36. `"trajectory prediction" "agent retrieval"`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
37. `"motion forecasting" "subset" "agents" "selection"`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
38. `"SmartRefine" github`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
39. `"trajectory prediction" "fixed" "agent selection" -site:researchgate.net`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
40. `"trajectory prediction" "subset selection" -LLM -software`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
41. `"motion prediction" "agent" "one-swap"`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
42. `"trajectory prediction" "agent" "deletion" "insertion"`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
43. `"trajectory prediction" "context retrieval" "selection" oracle`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
44. `"TrajICL" trajectory prediction`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
45. `"trajectory prediction" "neighbor selection" "random"`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
46. `"motion forecasting" "agent pruning"`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
47. `"EdgeVTP" Kim arxiv`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
48. `"EdgeVTP" "github"`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
49. `"M-CTX" "Exact and Scalable"`
   - Snapshot/ASPILin/SmartRefine/TrajICL branch; see screening and source matrix.
50. `trajectory prediction agent selection fixed budget pruning oracle frozen model`
   - Broad initial search contaminated by LLM/GUI agents and model-channel pruning; excluded those domains.
51. `trajectory forecasting input agent selection counterfactual deletion insertion random baseline`
   - Broad initial search contaminated by LLM/GUI agents and model-channel pruning; excluded those domains.
52. `trajectory prediction agent selection oracle`
   - Broad initial search contaminated by LLM/GUI agents and model-channel pruning; excluded those domains.
53. `motion forecasting agent selection`
   - Found native-cap/background and several unrelated patents or general surveys; not treated as complete one-swap evidence.
54. `trajectory prediction agent filtering`
   - Found native-cap/background and several unrelated patents or general surveys; not treated as complete one-swap evidence.
55. `trajectory prediction agent pruning`
   - Found native-cap/background and several unrelated patents or general surveys; not treated as complete one-swap evidence.
56. `Wayformer nearest agents`
   - Found native-cap/background and several unrelated patents or general surveys; not treated as complete one-swap evidence.
57. `trajectory agent selection -language -reinforcement -LLM`
   - Found YMWA, ASPILin, EdgeVTP, ART; assigned overlapping work to research branches and opened primary full text.
58. `motion forecasting subset agents`
   - Found YMWA, ASPILin, EdgeVTP, ART; assigned overlapping work to research branches and opened primary full text.
59. `trajectory prediction neighbor selection`
   - Found YMWA, ASPILin, EdgeVTP, ART; assigned overlapping work to research branches and opened primary full text.
60. `trajectory prediction agents Shapley`
   - Found YMWA, ASPILin, EdgeVTP, ART; assigned overlapping work to research branches and opened primary full text.
61. `EdgeVTP Kim`
   - Resolved primary metadata and official author repositories/pages. ART and EdgeVTP were actually visible 2026 publications, not extrapolated dates.
62. `AutoBot trajectory prediction github`
   - Resolved primary metadata and official author repositories/pages. ART and EdgeVTP were actually visible 2026 publications, not extrapolated dates.
63. `ART Adaptive Relational Transformer 2026`
   - Resolved primary metadata and official author repositories/pages. ART and EdgeVTP were actually visible 2026 publications, not extrapolated dates.
64. `EdgeVTP neighbor training`
   - Resolved primary metadata and official author repositories/pages. ART and EdgeVTP were actually visible 2026 publications, not extrapolated dates.
65. `trajectory prediction one-swap`
   - No exact legal one-swap audit located. Vessel intent replacement, output-mode oracle, identity/topology swaps and generic kNN patents excluded as different actions.
66. `motion forecasting replacement agent oracle`
   - No exact legal one-swap audit located. Vessel intent replacement, output-mode oracle, identity/topology swaps and generic kNN patents excluded as different actions.
67. `trajectory prediction neighbor swap`
   - No exact legal one-swap audit located. Vessel intent replacement, output-mode oracle, identity/topology swaps and generic kNN patents excluded as different actions.
68. `trajectory prediction random replacement agent`
   - No exact legal one-swap audit located. Vessel intent replacement, output-mode oracle, identity/topology swaps and generic kNN patents excluded as different actions.

## 命中与排除

- 精确匹配Snapshot为Uhlemann等arXiv2409.01971；普通snapshot evaluation、Streaming Motion Forecasting语境不替代该题名。
- 纳入的主来源详见SOURCES.json。SSI与Super Agents未定位到可核官方实现，不推断不存在。
- LLM/GUI/coding-agent轨迹、模型通道剪枝、RL动作trace、训练数据子集、路径规划/队形换位、目标轨迹mode选择均不等价于周边输入agent选择。
- ProphNet随机proposal embeddings、TrajICL示例检索、WIMP polyline oracle是不同对象；后两者以邻近而非同构机制列入。
- M-CTX元数据与repo仅作排除线索，maritime spatial retrieval不直接回答预测损失one-swap；Submitted to ICDE2027不是2027已发表。
- 发现的token merging、perception-neighbor模型、专利与泛综述未作系统全文追踪，因此不作不存在断言。
- 尝试的arXiv2103.02023和2403.09655均为题名不匹配的无关论文，明确丢弃；AutoBot正确ID由其官方repo链接解析为2104.00563。

## 访问失败与使用的公开替代来源

- Snapshot CVF PDF/HTML、EdgeVTP CVF PDF/HTML：HTTP403。没有绕过，改读公开arXiv作者全文；会议状态以作者官方repo标识，未独立验证IEEE最终文本逐字一致。
- YMWA OpenReview PDF：验证页。改用作者机构托管的ICLR全文及官方repo；未绕过验证。
- CausalAgents作者PDF：工具大小限制。改用arXiv v2全文，明确旧Pathformer与新Wayformer版本差异。
- XHGP DiVA链接超时。改用Chalmers公开正式版PDF；该PDF含一页封面，印刷页与文件页差一页。
- SSI PDF截图cache miss；PDF文本与HTML可读，页码来自PDF文本映射。Super Agents版本化PDF初次cache miss；当前PDF与v2 HTML及摘要版本史互核。
- Snapshot GitHub config页面只返回导航；公开raw文件独立可读。current main未锁commit，不能当历史实验revision。
- ART初始猜测路径不可用，搜索解析到作者实际发表页；AutoBot项目页click失败后从官方repo解析，未绕过。

## 局限和停止条件

本轮已完成点名三篇精确消歧、原V3四篇复核、直接删除/随机替换先例拓展、近邻检索机制筛查及版本控制，满足本次更新用途后停止。未运行任何模型或全文代码审计；不访问用户PC、服务器、凭据或真实数据。原报告小副本由父任务传入，本轮只读取该副本。
未做全部引文的前向/后向穷尽追踪、专利新颖性法律检索、所有语言/数据库全覆盖或未公开稿件查询。检索未命中、全文未报告、实现未核实须分开；均不等于不存在。Online来源可能更新，包内只保存可核元数据与定位，不保存论文内容hash。
