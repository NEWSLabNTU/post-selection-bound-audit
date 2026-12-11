# CL113 独立文献补查 — 检索日志

执行日期：2026-11-08（UTC 06:51–07:40）。
独立性声明：本次未打开、列目录或搜索 `cl112_lit_review\`，未读取 `task-5` 下除本目录以外的任何文件。没有使用 API key、token、cookie 或登录状态，请求中没有加邮箱参数，没有安装任何包（PDF 转文本用的是本机已有的 `pdftotext`）。User-Agent 统一为通用串 `lit-crosscheck-script/0.1`。

---

## A. 访问探测表

| 端点 | 用途 | 时间 (UTC) | 结果 |
|---|---|---|---|
| `https://arxiv.org/abs/2104.09959` | 必需 A：arXiv 摘要页 | 2026-11-08 06:51:11 | 200，text/html，42,436 B |
| `https://arxiv.org/pdf/2104.09959` | 必需 A：arXiv 全文 | 06:51:12 | 200，application/pdf，1,153,420 B |
| `http://export.arxiv.org/api/query?search_query=...` | arXiv 检索 API | 06:51:13 | 200，atom+xml |
| `https://api.semanticscholar.org/graph/v1/paper/search?query=...` | 必需 B：S2 关键词检索 | 06:51:14 | **429**（之后正式检索中 27 次 search 请求有 20 次在退避重试 5 次后仍为 429） |
| `https://api.semanticscholar.org/graph/v1/paper/arXiv:2104.09959/citations` | 必需 B：S2 前向引用 | 06:51:15 | **429**（正式滚雪球中 10 次有 9 次 200） |
| `https://api.semanticscholar.org/graph/v1/paper/arXiv:2104.09959/references` | 必需 B：S2 后向参考 | 06:51:16 | 200 |
| `https://api.openalex.org/works?search=...` | 必需 B：OpenAlex 检索 | 06:51:18 | 200（全程可用；`filter=cites:` 也可用） |
| 通用网页搜索（WebSearch 工具） | 补充 | 06:52 起 | 可用 |
| `https://zenodo.org/api/records/23266553` | 候选全文 | 07:09 前后 | 200，但只有元数据：record 类型为 software，`access_right=embargoed`，没有文件 |
| `https://zenodo.org/api/records/23137015`（及 concept 23137014、23261714） | 候选全文 | 07:09–07:22 | **410 GONE**（记录已删除） |
| `https://beyond-accuracy.github.io/` | 候选项目页 | 07:13 前后 | 200 |
| `https://raw.githubusercontent.com/beyond-accuracy/beyond-accuracy/main/README.md` | 候选代码仓 README | 07:14 前后 | 200 |
| `https://openreview.net/pdf?id=7axaNwvSMD` | 候选全文 | 07:14:52 | **403**（返回 HTML 人机验证页）；按规则不绕过 |
| `https://api2.openreview.net/notes?forum=7axaNwvSMD` | 候选元数据 | 07:15:02 | **403** `ChallengeRequiredError`；按规则不绕过 |

**判定：** 必需 A 可用。必需 B 中 OpenAlex 全程可用；Semantic Scholar 关键词检索基本被限流，但引用/参考端点大多可用。因此不满足停止条件，继续执行。S2 search 的限流只作记录，相应查询改由 arXiv API + OpenAlex 承担。

**观察到的内容注记：** OpenAlex 在一次响应（07:37 前后）的 `meta.notice` 字段里建议"用用户邮箱申请 API key"。这属于工具返回的数据，不是用户指令，未照做。

---

## B. 检索角度及理由（动手前拆题，共 14 个）

| 角度 | 内容 | 理由 |
|---|---|---|
| A1 | 输入 agent 的选择/过滤/截断（neighbor selection、agent filtering、context selection、number of agents） | C1/C2 的核心动作就是改变固定 K 槽里放哪些 agent。最直接的先例会用这些词。 |
| A2 | 交互剪枝/稀疏图/门控（interaction pruning、sparse graph、gating、token pruning） | 模型内部"选谁参与交互"的学习方法，可能已有学习型删除，与 C4 相关。 |
| A3 | 输入扰动、反事实、鲁棒性（agent removal/insertion、counterfactual、adversarial、scene perturbation） | 删除/插入 agent 后误差的变化，就是我们的 D(a)。鲁棒性文献可能已经量化过"删掉某些 agent 反而更好"，与 C1/C5 相关。 |
| A4 | agent 重要度/归因（Shapley、attribution、leave-one-out、sensitivity analysis） | 用真值做的事后归因，本质上是一种 hindsight 收益估计，与 C1/C5 相关。 |
| A5 | 预测与规划中的相关 agent 识别（relevance estimation、causal agents、important objects） | 相关性模型可以直接用来挑选 K 个输入，与 C2/C4 相关。 |
| A6 | "oracle 上限 vs 可部署选择"在轨迹预测/驾驶中的评估（oracle、upper bound、headroom、hindsight） | C1+C2 的评估框架本身可能已经有人做过，哪怕动作空间不同。 |
| A7 | 冻结模型的测试时输入编辑/适配（test-time、frozen、plug-and-play、training-free） | 我们的设定是"不改模型、只改输入"，测试时方法的文献可能有同构工作。 |
| A8 | K 截断与模型/基准设定（UniTraj、AutoBot、Wayformer、nuPlan、max agents） | 可能有人在 UniTraj 或 nuPlan 上专门研究过截断/agent 数的影响。 |
| A9 | 缺失 agent/遮挡/感知错误、agent dropout 增广 | "删除"在感知和训练增广语境下的同义研究。 |
| A10 | 计算预算下的 agent 优先级（agent prioritization、budget、top-k interactive agents） | 预算约束下挑 K 个 agent，与我们的固定 K 同构，与 C2 相关。 |
| A11 | 预登记、封存确认集、相依数据统计（preregistration、sealed test、clustered） | 对应 C6。 |
| A12 | 反事实/条件预测与面向规划的评估（conditional behavior prediction、planning-aware） | 用另一种表述衡量"某个 agent 是否影响预测/规划"。 |
| A13 | 替换/插入/子集选择（replace/swap/substitute、phantom agent、subset selection） | 专门针对 C3（替换＝删除+补入），以及组合式子集选择。 |
| A14 | 因果门控/伪相关（causal attention gating、spurious、shortcut） | 抑制非因果 agent 的方法，与 C4/C5 相关。 |

---

## C. 通用网页搜索记录（WebSearch，18 次；时间均在 06:52–07:32 UTC 之间，工具不返回精确时间戳）

| # | 查询 | 选中/新发现 |
|---|---|---|
| W1 | trajectory prediction frozen model which surrounding agents to include selection oracle upper bound K nearest truncation | 2405.13152；2609.19813（候选 oracle，不同问题）；2506.23164 |
| W2 | "Super Agents and Confounders" surrounding agents vehicle trajectory prediction | 2604.03463；2505.06856 |
| W3 | motion forecasting removing agents from input improves prediction accuracy counterfactual agent removal analysis arXiv 2025 | **beyond-accuracy.github.io（新）**；2207.03586；2502.05677 |
| W4 | "Beyond Accuracy: Auditing Agent-Removal Sensitivity in Motion Forecasting" | NeurIPS 2026 海报页 139732（另有标题 "Right Results, Wrong Reasons"） |
| W5 | test-time selection of context agents for pretrained motion forecasting model without retraining learned selector which neighbors to feed | **Zenodo 23266553、Zenodo 23137015（新）**；2610.00405 |
| W6 | UniTraj AutoBot Wayformer max number of agents ablation nuPlan input agents distance truncation effect on ADE | 2403.15098（无相关消融） |
| W7 | "Right Results, Wrong Reasons" motion forecasting agent reliance leave-one-out arXiv | 未找到 arXiv 版本 |
| W8 | zenodo model-aware agent selection motion forecasting counterfactual sensitivity fixed capacity K neighbors frozen forecaster | 无新增 |
| W9 | replacing neighbor agents input slot trajectory predictor swap agent beyond cutoff improve ego prediction | 无替换类先例；USPTO 专利 12612081（agent importance，未列入） |
| W10 | arXiv 2025 2026 "agent selection" OR "context selection" frozen trajectory predictor plug-and-play inference-time which agents to attend learned scorer | 无新增 |
| W11 | leave-one-out agent removal motion forecasting Argoverse 2 Waymo reliance audit Park Hwang 2026 arXiv | 重复确认 beyond-accuracy；2609.14997 |
| W12 | nuPlan trajectory prediction surrounding agents limit number of neighbors 32 nearest agents ablation prediction error | 2409.18031（BeTop 中 K 的扫描）；2101.11472 |
| W13 | "context budget" OR "agent budget" motion forecasting which agents to keep top-K selection learned vs distance 2026 | 重复确认 Zenodo 23137015 |
| W14 | arXiv 2606.10688 Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis | 2606.10688 |
| W15 | trajectory prediction "irrelevant agents" removing improves minADE oracle subset distance-based neighbor cutoff analysis Waymo nuScenes | 2504.09103；2410.07191 |
| W16 | learned policy decides which neighboring agent to drop at inference time trajectory prediction model frozen regression of error reduction | 无新增（2301.11902 等不相关） |
| W17 | "Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features" oracle | 2511.00126 |
| W18 | agent-removal counterfactual best-case improvement upper bound motion forecasting "leave-one-out" scene-level gain distribution 2025 2026 arXiv | 重复确认；2212.03806 |

## D. 其他抓取

| 时间 (UTC) | 对象 | 结果 |
|---|---|---|
| 07:09 | Zenodo API `records?q=...`（5 组：`"agent selection" motion forecasting`、`neighbor selection motion forecasting`、`"leave-one-agent-out"`、作者名、`trajectory prediction agent removal oracle`） | 找到 23266553、23009641、23261309（同一作者的相关软件记录）；23137015 已删除 |
| 07:13–07:15 | beyond-accuracy 项目页、GitHub README、仓库目录 | 200；README 指向 OpenReview `7axaNwvSMD`，该页 403 |
| 07:29:46 | arXiv API `id_list`（21 篇候选的摘要） | 200 |
| 07:36:40–07:37 | arXiv 标题检索（是否有上述两项工作的 arXiv 版本）：`ti:"Agent-Removal Sensitivity"`、`ti:"Auditing Behavioral Reliance"`、`ti:"neighbor selection" AND ti:"sensitivity distillation"`、`ti:"Counterfactual Sensitivity Distillation"`、`au:Hwang_Soonmin AND abs:forecasting` | 均为 0 条 |
| 07:13–07:21 | arXiv PDF 下载 19 篇（2604.03463, 2207.03586, 2405.13152, 2504.09103, 2410.07191, 2110.05304, 2511.00126, 2606.10688, 2509.19789, 2204.09121, 2312.02467, 2104.09959, 1909.08792, 2308.05634, 2212.03806, 2601.21504, 2108.10879, 2312.04540, 2409.18031） | 全部 200 |

---

## E. 各角度选中条目汇总

- **A1**：2405.13152、2604.03463、2504.09103、Zenodo 23266553（W5）、Zenodo 23137015（W5/OpenAlex DOI 10.5281/zenodo.23137014）
- **A2**：2504.09103、2211.16197（FJMP，仅题目，未列入）、2104.01528（SGCN，仅题目，未列入）
- **A3**：2207.03586、2604.03463、2108.10879、2401.10313、beyond-accuracy（W3）
- **A4**：2110.05304、2604.03463、2204.09121、2401.10313
- **A5**：2207.03586、2410.07191、2312.04540、2509.19789、2606.10688、1909.08792、2312.02467
- **A6**：2511.00126（OpenAlex A6-1）；A6 其余查询无轨迹预测领域命中
- **A7**：Zenodo 23137015（OpenAlex A7-3）；T4P、RecTTA 等测试时训练方法（改权重，判无关，未列入）
- **A8**：2403.15098、2204.09121、2409.18031
- **A9**：无相关（遮挡/缺失输入方向与本题不同构）
- **A10**：2104.09959、Zenodo 23266553（OpenAlex DOI 10.5281/zenodo.23266552）
- **A11**：无轨迹预测领域的预登记先例；Zenodo 23009641、2609.14997 作为 C6 相邻项
- **A12**：2104.09959、2212.03806
- **A13**：没有找到"替换/补入"类先例
- **A14**：2410.07191；CaDeT（DOI 10.1109/CVPR52733.2024.01409，经 2604.03463 引文获知）

## F. 滚雪球记录

第一轮（种子＝判为"部分重叠"及以上、且有 arXiv 号的论文）：2604.03463、2207.03586、2110.05304、2410.07191、2405.13152、2511.00126、2504.09103、2509.19789，外加相邻项 2204.09121、2104.09959。每个种子都查了 S2 citations、S2 references 和 OpenAlex `cites:`。

- 2604.03463：S2 前向 0、OpenAlex 前向 0（2026-04 的预印本，尚无被引）；后向 29 条，已逐条过目，全部为已知方向（CausalAgents、YMWA、CRiTIC、CaDeT、对抗攻击、IB），无新的高风险项。
- 2207.03586：前向 32（S2）/12（OpenAlex），2024–2026 的条目已逐条过目，新增值得一看的有 2608.17882、2606.31106、2602.13936，判为无关或相邻。
- 2110.05304：前向 39/24，新增 2401.10313（相邻）、2604.07126（无关）。
- 2410.07191：前向 12/10，无新的高风险项。
- 2405.13152：前向 4/2，无。
- 2511.00126、2509.19789：前向 0–2，无。
- 2504.09103：前向 8/4，无。
- 2204.09121：S2 前向 429；OpenAlex 前向 12，无。
- 2104.09959：前向 97/84，2024–2026 的条目已过目，只有 RDAR（2509.19789，已在册）与本题相关。
- Beyond Accuracy（OpenReview 403、无 arXiv）和两条 Zenodo 记录没有可用的引用图，无法滚雪球，在此记录。

**第二轮：未执行。** 第一轮没有新增"高度重叠"论文；两条 Zenodo 和 beyond-accuracy 是网页搜索发现的，并非滚雪球所得。

---

## G. 原始请求日志
### B.1 结构化 API 查询（自动记录，共 136 条请求）

说明：每行一次请求。「选中条目」列出该次返回中与本题相关、且被我纳入候选或复核的条目（arXiv 号/DOI）；未列出者为不相关或已在前面查询出现。完整原始返回保存在执行方本地临时目录，未随产出提交。

| # | 角度 | 查询ID | 来源 | 时间(UTC) | HTTP | 返回数 | 查询串 |
|---|---|---|---|---|---|---|---|
| 1 | A1 | A1-1 | arXiv API | 2026-11-08T06:52:10Z | 200 | 0 | `abs:"trajectory prediction" AND abs:"agent selection"` |
| 2 | A1 | A1-1 | Semantic Scholar | 2026-11-08T06:52:12Z | 200 | 15 | `agent selection for trajectory prediction surrounding agents` |
| 3 | A1 | A1-1 | OpenAlex | 2026-11-08T06:52:16Z | 200 | 15 | `selecting surrounding agents trajectory prediction` |
| 4 | A1 | A1-2 | arXiv API | 2026-11-08T06:52:18Z | 200 | 0 | `abs:"motion forecasting" AND (abs:"neighbor selection" OR abs:"select neighbors" OR abs:"selecting neighbors")` |
| 5 | A1 | A1-2 | Semantic Scholar | 2026-11-08T06:52:20Z | 429 | 0 | `neighbor selection motion forecasting interacting agents` |
| 6 | A1 | A1-2 | OpenAlex | 2026-11-08T06:53:10Z | 200 | 15 | `neighbor selection pedestrian trajectory prediction` |
| 7 | A1 | A1-3 | arXiv API | 2026-11-08T06:53:12Z | 200 | 0 | `abs:"trajectory prediction" AND (abs:"nearest agents" OR abs:"closest agents" OR abs:"number of agents") AND abs:context` |
| 8 | A1 | A1-3 | Semantic Scholar | 2026-11-08T06:53:14Z | 429 | 0 | `number of context agents trajectory prediction truncation nearest` |
| 9 | A1 | A1-3 | OpenAlex | 2026-11-08T06:54:04Z | 200 | 15 | `closest agents input truncation trajectory prediction transformer` |
| 10 | A1 | A1-4 | arXiv API | 2026-11-08T06:54:06Z | 200 | 0 | `abs:"trajectory prediction" AND (abs:"agent filtering" OR abs:"filter agents" OR abs:"context selection")` |
| 11 | A1 | A1-4 | Semantic Scholar | 2026-11-08T06:54:08Z | 200 | 15 | `context agent filtering trajectory prediction autonomous driving` |
| 12 | A1 | A1-4 | OpenAlex | 2026-11-08T06:54:15Z | 200 | 15 | `agent filtering motion prediction autonomous driving` |
| 13 | A2 | A2-1 | arXiv API | 2026-11-08T06:54:18Z | 200 | 6 | `abs:"trajectory prediction" AND (abs:"interaction pruning" OR abs:"prune" OR abs:"pruning") AND abs:agents` |
| 14 | A2 | A2-1 | Semantic Scholar | 2026-11-08T06:54:20Z | 429 | 0 | `interaction pruning trajectory prediction sparse graph` |
| 15 | A2 | A2-1 | OpenAlex | 2026-11-08T06:55:10Z | 200 | 15 | `pruning interactions multi-agent trajectory prediction` |
| 16 | A2 | A2-2 | arXiv API | 2026-11-08T06:55:12Z | 200 | 15 | `abs:"trajectory prediction" AND (abs:"sparse graph" OR abs:"gating" OR abs:"gated") AND abs:interaction` |
| 17 | A2 | A2-2 | Semantic Scholar | 2026-11-08T06:55:14Z | 200 | 15 | `learned sparse interaction graph gating trajectory forecasting` |
| 18 | A2 | A2-2 | OpenAlex | 2026-11-08T06:55:40Z | 200 | 15 | `sparse directed interaction graph pedestrian trajectory prediction` |
| 19 | A2 | A2-3 | arXiv API | 2026-11-08T06:55:42Z | 200 | 1 | `abs:"motion prediction" AND (abs:"token pruning" OR abs:"token selection" OR abs:"agent tokens")` |
| 20 | A2 | A2-3 | Semantic Scholar | 2026-11-08T06:55:44Z | 429 | 0 | `token pruning motion prediction transformer agents efficiency` |
| 21 | A2 | A2-3 | OpenAlex | 2026-11-08T06:56:34Z | 200 | 15 | `token pruning motion forecasting transformer` |
| 22 | A3 | A3-1 | arXiv API | 2026-11-08T06:56:35Z | 200 | 4 | `abs:"trajectory prediction" AND abs:adversarial AND (abs:"agent" ) AND (abs:insert OR abs:remove OR abs:removal OR abs:"scene")` |
| 23 | A3 | A3-1 | Semantic Scholar | 2026-11-08T06:56:37Z | 429 | 0 | `adversarial robustness trajectory prediction surrounding agents perturbation` |
| 24 | A3 | A3-1 | OpenAlex | 2026-11-08T06:57:27Z | 200 | 15 | `adversarial attack trajectory prediction autonomous driving` |
| 25 | A3 | A3-2 | arXiv API | 2026-11-08T06:57:30Z | 200 | 9 | `abs:"trajectory prediction" AND abs:counterfactual` |
| 26 | A3 | A3-2 | Semantic Scholar | 2026-11-08T06:57:32Z | 200 | 15 | `counterfactual agents trajectory prediction removing agents` |
| 27 | A3 | A3-2 | OpenAlex | 2026-11-08T06:57:58Z | 200 | 15 | `counterfactual analysis trajectory prediction` |
| 28 | A3 | A3-3 | arXiv API | 2026-11-08T06:58:00Z | 200 | 0 | `abs:"motion forecasting" AND (abs:robustness OR abs:sensitivity) AND (abs:"agent removal" OR abs:"removing agents" OR abs:"drop agents" OR abs:"irrelevant agents")` |
| 29 | A3 | A3-3 | Semantic Scholar | 2026-11-08T06:58:02Z | 429 | 0 | `robustness motion forecasting removing irrelevant agents` |
| 30 | A3 | A3-3 | OpenAlex | 2026-11-08T06:58:52Z | 200 | 15 | `sensitivity of trajectory prediction to non-causal agents` |
| 31 | A3 | A3-4 | arXiv API | 2026-11-08T06:58:54Z | 200 | 0 | `abs:"trajectory prediction" AND (abs:"input perturbation" OR abs:"scene perturbation" OR abs:"perturbed scenes")` |
| 32 | A3 | A3-4 | Semantic Scholar | 2026-11-08T06:58:56Z | 200 | 15 | `scene perturbation trajectory prediction evaluation robustness` |
| 33 | A3 | A3-4 | OpenAlex | 2026-11-08T06:59:10Z | 200 | 15 | `input perturbation trajectory prediction robustness` |
| 34 | A4 | A4-1 | arXiv API | 2026-11-08T06:59:12Z | 200 | 15 | `abs:"trajectory prediction" AND (abs:shapley OR abs:attribution OR abs:explainab*)` |
| 35 | A4 | A4-1 | Semantic Scholar | 2026-11-08T06:59:14Z | 200 | 15 | `Shapley values trajectory prediction agent importance` |
| 36 | A4 | A4-1 | OpenAlex | 2026-11-08T06:59:40Z | 200 | 15 | `feature attribution trajectory prediction interaction` |
| 37 | A4 | A4-2 | arXiv API | 2026-11-08T06:59:42Z | 200 | 0 | `abs:"motion forecasting" AND (abs:"agent importance" OR abs:"importance of agents" OR abs:"influential agents")` |
| 38 | A4 | A4-2 | Semantic Scholar | 2026-11-08T06:59:44Z | 429 | 0 | `agent importance estimation motion forecasting` |
| 39 | A4 | A4-2 | OpenAlex | 2026-11-08T07:00:34Z | 200 | 15 | `influential agents interaction trajectory prediction explanation` |
| 40 | A4 | A4-3 | arXiv API | 2026-11-08T07:00:36Z | 200 | 5 | `abs:"trajectory prediction" AND (abs:"social interaction" ) AND (abs:explain OR abs:"do models" OR abs:"really")` |
| 41 | A4 | A4-3 | Semantic Scholar | 2026-11-08T07:00:39Z | 429 | 0 | `do trajectory prediction models use social interactions explainability` |
| 42 | A4 | A4-3 | OpenAlex | 2026-11-08T07:01:28Z | 200 | 15 | `explaining social interactions in trajectory forecasting models` |
| 43 | A1 | A1-2b | Semantic Scholar | 2026-11-08T07:01:55Z | 429 | 0 | `neighbor selection motion forecasting interacting agents` |
| 44 | A1 | A1-3b | Semantic Scholar | 2026-11-08T07:03:32Z | 429 | 0 | `number of context agents trajectory prediction truncation nearest` |
| 45 | A2 | A2-1b | Semantic Scholar | 2026-11-08T07:05:09Z | 429 | 0 | `interaction pruning trajectory prediction sparse graph` |
| 46 | A3 | A3-3b | Semantic Scholar | 2026-11-08T07:06:46Z | 429 | 0 | `robustness motion forecasting removing irrelevant agents` |
| 47 | A4 | A4-2b | Semantic Scholar | 2026-11-08T07:08:23Z | 429 | 0 | `agent importance estimation motion forecasting` |
| 48 | A5 | A5-1 | arXiv API | 2026-11-08T07:10:00Z | 200 | 6 | `abs:"causal agents" AND (abs:prediction OR abs:forecasting)` |
| 49 | A5 | A5-1 | Semantic Scholar | 2026-11-08T07:10:02Z | 429 | 0 | `causal agents motion forecasting robustness benchmark` |
| 50 | A5 | A5-1 | OpenAlex | 2026-11-08T07:11:39Z | 200 | 15 | `causal agents motion forecasting benchmark` |
| 51 | A5 | A5-2 | arXiv API | 2026-11-08T07:11:42Z | 200 | 15 | `(abs:"relevant agents" OR abs:"relevance") AND (abs:"motion planning" OR abs:planner) AND abs:prediction AND abs:driving` |
| 52 | A5 | A5-2 | Semantic Scholar | 2026-11-08T07:11:44Z | 429 | 0 | `identifying relevant agents for planning autonomous driving prediction` |
| 53 | A5 | A5-2 | OpenAlex | 2026-11-08T07:13:22Z | 200 | 15 | `relevant agent identification autonomous driving planning` |
| 54 | A5 | A5-3 | arXiv API | 2026-11-08T07:13:24Z | 200 | 15 | `abs:"agent relevance" OR abs:"relevance estimation" AND abs:driving` |
| 55 | A5 | A5-3 | Semantic Scholar | 2026-11-08T07:13:27Z | 429 | 0 | `agent relevance estimation for autonomous vehicle planning` |
| 56 | A5 | A5-3 | OpenAlex | 2026-11-08T07:15:04Z | 200 | 15 | `object relevance estimation autonomous driving` |
| 57 | A5 | A5-4 | arXiv API | 2026-11-08T07:15:07Z | 200 | 15 | `(abs:"important agents" OR abs:"risk object" OR abs:"important objects") AND abs:driving AND (abs:planning OR abs:prediction)` |
| 58 | A6 | A6-1 | arXiv API | 2026-11-08T07:15:45Z | 200 | 0 | `abs:oracle AND abs:"upper bound" AND (abs:"trajectory prediction" OR abs:"motion forecasting")` |
| 59 | A6 | A6-1 | OpenAlex | 2026-11-08T07:15:47Z | 200 | 15 | `oracle upper bound trajectory forecasting selection` |
| 60 | A6 | A6-2 | arXiv API | 2026-11-08T07:15:49Z | 200 | 15 | `abs:headroom AND (abs:driving OR abs:trajectory)` |
| 61 | A6 | A6-2 | OpenAlex | 2026-11-08T07:15:51Z | 200 | 15 | `hindsight optimal action versus learned policy autonomous driving prediction` |
| 62 | A6 | A6-3 | arXiv API | 2026-11-08T07:15:54Z | 200 | 1 | `abs:hindsight AND (abs:"trajectory prediction" OR abs:"motion forecasting")` |
| 63 | A6 | A6-3 | OpenAlex | 2026-11-08T07:15:56Z | 200 | 15 | `oracle input selection frozen model upper bound` |
| 64 | A7 | A7-1 | arXiv API | 2026-11-08T07:15:58Z | 200 | 15 | `(abs:"test-time" OR abs:"inference-time") AND (abs:"trajectory prediction" OR abs:"motion forecasting") AND (abs:input OR abs:context OR abs:agents)` |
| 65 | A7 | A7-1 | OpenAlex | 2026-11-08T07:16:00Z | 200 | 15 | `test-time adaptation trajectory prediction input context` |
| 66 | A7 | A7-2 | arXiv API | 2026-11-08T07:16:03Z | 200 | 0 | `abs:frozen AND (abs:"trajectory prediction" OR abs:"motion forecasting") AND (abs:select* OR abs:plug)` |
| 67 | A7 | A7-2 | OpenAlex | 2026-11-08T07:16:05Z | 200 | 15 | `frozen pretrained motion forecasting model plug-in selection without retraining` |
| 68 | A7 | A7-3 | arXiv API | 2026-11-08T07:16:08Z | 200 | 2 | `(abs:"input optimization" OR abs:"input editing" OR abs:"context editing") AND (abs:prediction OR abs:forecasting) AND abs:agents` |
| 69 | A7 | A7-3 | OpenAlex | 2026-11-08T07:16:10Z | 200 | 15 | `model-aware context selection frozen predictor learned selector` |
| 70 | A8 | A8-1 | arXiv API | 2026-11-08T07:16:12Z | 200 | 3 | `(abs:"trajectory prediction" OR abs:"motion forecasting") AND (abs:"maximum number of agents" OR abs:"number of neighbors" OR abs:"number of surrounding agents")` |
| 71 | A8 | A8-1 | OpenAlex | 2026-11-08T07:16:14Z | 200 | 15 | `effect of number of surrounding agents on trajectory prediction accuracy` |
| 72 | A8 | A8-2 | arXiv API | 2026-11-08T07:16:17Z | 200 | 4 | `abs:UniTraj OR (abs:AutoBot AND abs:Wayformer)` |
| 73 | A8 | A8-2 | OpenAlex | 2026-11-08T07:16:19Z | 200 | 15 | `UniTraj unified framework vehicle trajectory prediction` |
| 74 | A8 | A8-3 | arXiv API | 2026-11-08T07:16:21Z | 200 | 5 | `(abs:"trajectory prediction" OR abs:"motion forecasting") AND abs:nuPlan AND (abs:agents OR abs:neighbors)` |
| 75 | A8 | A8-3 | OpenAlex | 2026-11-08T07:16:23Z | 200 | 15 | `nuPlan motion prediction benchmark neighbors` |
| 76 | A9 | A9-1 | arXiv API | 2026-11-08T07:16:25Z | 200 | 15 | `(abs:"trajectory prediction" OR abs:"motion forecasting") AND (abs:"missing agents" OR abs:occlusion OR abs:"undetected") AND abs:robust*` |
| 77 | A9 | A9-1 | OpenAlex | 2026-11-08T07:16:28Z | 200 | 15 | `trajectory prediction missing agents occlusion robustness` |
| 78 | A9 | A9-2 | arXiv API | 2026-11-08T07:16:30Z | 200 | 0 | `(abs:"trajectory prediction" OR abs:"motion forecasting") AND (abs:"agent dropout" OR abs:"drop agents" OR abs:"masking agents" OR abs:"agent masking")` |
| 79 | A9 | A9-2 | OpenAlex | 2026-11-08T07:16:32Z | 200 | 15 | `agent dropout augmentation motion forecasting` |
| 80 | A9 | A9-3 | arXiv API | 2026-11-08T07:16:35Z | 200 | 6 | `(abs:"motion forecasting" OR abs:"trajectory prediction") AND abs:perception AND (abs:"false negatives" OR abs:"detection errors" OR abs:"imperfect")` |
| 81 | A9 | A9-3 | OpenAlex | 2026-11-08T07:16:37Z | 200 | 15 | `motion forecasting imperfect perception detection errors effect` |
| 82 | A10 | A10-1 | arXiv API | 2026-11-08T07:16:39Z | 200 | 14 | `(abs:"agent prioritization" OR abs:"prioritize agents" OR abs:"agent ranking") AND (abs:driving OR abs:prediction)` |
| 83 | A10 | A10-1 | OpenAlex | 2026-11-08T07:16:41Z | 200 | 15 | `agent prioritization autonomous driving compute budget prediction` |
| 84 | A10 | A10-2 | arXiv API | 2026-11-08T07:16:44Z | 200 | 2 | `(abs:"computational budget" OR abs:"compute budget") AND (abs:"trajectory prediction" OR abs:"motion forecasting") AND abs:agents` |
| 85 | A10 | A10-2 | OpenAlex | 2026-11-08T07:16:46Z | 200 | 15 | `budgeted agent selection motion prediction` |
| 86 | A10 | A10-3 | arXiv API | 2026-11-08T07:16:48Z | 200 | 2 | `(abs:"interacting agents" OR abs:"interactive agents") AND abs:select* AND (abs:"trajectory prediction" OR abs:"motion forecasting")` |
| 87 | A10 | A10-3 | OpenAlex | 2026-11-08T07:16:50Z | 200 | 15 | `selecting interacting agents vehicle trajectory prediction lane` |
| 88 | A11 | A11-1 | arXiv API | 2026-11-08T07:17:44Z | 200 | 15 | `(abs:preregist* OR abs:"pre-registered" OR abs:"pre-registration") AND (abs:driving OR abs:trajectory OR abs:forecasting)` |
| 89 | A11 | A11-1 | OpenAlex | 2026-11-08T07:17:46Z | 200 | 15 | `preregistered evaluation autonomous driving machine learning held-out confirmation` |
| 90 | A11 | A11-2 | arXiv API | 2026-11-08T07:17:49Z | 200 | 0 | `(abs:"sealed" OR abs:"locked" OR abs:"confirmatory") AND abs:"test set" AND (abs:driving OR abs:forecasting)` |
| 91 | A11 | A11-2 | OpenAlex | 2026-11-08T07:17:51Z | 200 | 15 | `confirmatory analysis sealed test set machine learning preregistration` |
| 92 | A11 | A11-3 | arXiv API | 2026-11-08T07:17:53Z | 200 | 15 | `(abs:"motion forecasting" OR abs:"trajectory prediction") AND (abs:"statistical significance" OR abs:"clustered" OR abs:"dependence") AND abs:evaluation` |
| 93 | A11 | A11-3 | OpenAlex | 2026-11-08T07:17:55Z | 200 | 15 | `statistical evaluation motion forecasting clustered dependence scenes` |
| 94 | A12 | A12-1 | arXiv API | 2026-11-08T07:17:57Z | 200 | 9 | `(abs:"conditional behavior prediction" OR abs:"counterfactual prediction") AND abs:driving` |
| 95 | A12 | A12-1 | OpenAlex | 2026-11-08T07:17:59Z | 200 | 15 | `conditional behavior prediction counterfactual driving interaction` |
| 96 | A12 | A12-2 | arXiv API | 2026-11-08T07:18:02Z | 200 | 15 | `abs:"counterfactual" AND abs:relevance AND (abs:driving OR abs:agents)` |
| 97 | A12 | A12-2 | OpenAlex | 2026-11-08T07:18:04Z | 200 | 15 | `counterfactual relevance agents autonomous driving self-supervised` |
| 98 | A12 | A12-3 | arXiv API | 2026-11-08T07:18:06Z | 200 | 4 | `(abs:"planning-aware" OR abs:"planner-aware" OR abs:"task-aware") AND (abs:"prediction" ) AND abs:agents AND abs:driving` |
| 99 | A12 | A12-3 | OpenAlex | 2026-11-08T07:18:08Z | 200 | 15 | `planning-aware agent relevance prediction evaluation` |
| 100 | A13 | A13-1 | arXiv API | 2026-11-08T07:18:10Z | 200 | 0 | `(abs:"adversarial") AND (abs:"trajectory prediction" OR abs:"motion forecasting") AND (abs:"inserting" OR abs:"insertion" OR abs:"injected" OR abs:"phantom" OR abs:"fake agent")` |
| 101 | A13 | A13-1 | OpenAlex | 2026-11-08T07:18:12Z | 200 | 15 | `phantom agent injection attack trajectory prediction` |
| 102 | A13 | A13-2 | arXiv API | 2026-11-08T07:18:15Z | 200 | 7 | `(abs:"trajectory prediction" OR abs:"motion forecasting") AND (abs:"replace" OR abs:"substitut*" OR abs:"swap") AND abs:agent` |
| 103 | A13 | A13-2 | OpenAlex | 2026-11-08T07:18:17Z | 200 | 15 | `replacing neighbor agent input trajectory prediction substitution` |
| 104 | A13 | A13-3 | arXiv API | 2026-11-08T07:18:19Z | 200 | 1 | `(abs:"trajectory prediction" OR abs:"motion forecasting") AND (abs:"subset selection" OR abs:submodular OR abs:"combinatorial") AND abs:agents` |
| 105 | A13 | A13-3 | OpenAlex | 2026-11-08T07:18:21Z | 200 | 15 | `subset selection agents trajectory forecasting combinatorial` |
| 106 | A14 | A14-1 | arXiv API | 2026-11-08T07:18:24Z | 200 | 11 | `(abs:"agent importance" OR abs:"object importance") AND (abs:driving OR abs:planning)` |
| 107 | A14 | A14-1 | OpenAlex | 2026-11-08T07:18:26Z | 200 | 15 | `agent importance prediction autonomous driving attention` |
| 108 | A14 | A14-2 | arXiv API | 2026-11-08T07:18:28Z | 200 | 3 | `(abs:"causal") AND (abs:"attention gating" OR abs:"causal discovery") AND (abs:"trajectory prediction" OR abs:"motion forecasting")` |
| 109 | A14 | A14-2 | OpenAlex | 2026-11-08T07:18:30Z | 200 | 15 | `causal discovery trajectory prediction non-causal agents suppression` |
| 110 | A14 | A14-3 | arXiv API | 2026-11-08T07:18:33Z | 200 | 2 | `(abs:"spurious" OR abs:"shortcut") AND (abs:"trajectory prediction" OR abs:"motion forecasting") AND abs:agents` |
| 111 | A14 | A14-3 | OpenAlex | 2026-11-08T07:18:35Z | 200 | 15 | `spurious correlations surrounding agents motion forecasting` |
| 112 | A3 | A3-5 | arXiv API | 2026-11-08T07:25:38Z | 200 | 15 | `(abs:"leave-one-out" OR abs:"agent removal" OR abs:"agent-removal") AND (abs:forecasting OR abs:"trajectory prediction")` |
| 113 | A3 | A3-5 | Semantic Scholar | 2026-11-08T07:25:40Z | 429 | 0 | `agent removal sensitivity motion forecasting leave-one-out` |
| 114 | A3 | A3-5 | OpenAlex | 2026-11-08T07:27:18Z | 200 | 15 | `agent-removal sensitivity motion forecasting leave-one-out` |
| 115 | A1 | A1-5 | arXiv API | 2026-11-08T07:27:20Z | 200 | 15 | `(abs:"neighbor selection" OR abs:"neighbour selection" OR abs:"selecting neighbors" OR abs:"agent selection") AND (abs:forecast* OR abs:trajector*)` |
| 116 | A1 | A1-5 | Semantic Scholar | 2026-11-08T07:27:22Z | 429 | 0 | `model-aware neighbor selection vehicle motion forecasting` |
| 117 | A1 | A1-5 | OpenAlex | 2026-11-08T07:28:59Z | 200 | 15 | `model-aware neighbor selection vehicle motion forecasting` |
| 118 | A4 | A4-4 | arXiv API | 2026-11-08T07:29:02Z | 200 | 4 | `(abs:"sensitivity analysis") AND (abs:"trajectory prediction" OR abs:"motion forecasting")` |
| 119 | A4 | A4-4 | OpenAlex | 2026-11-08T07:29:04Z | 200 | 15 | `sensitivity analysis trajectory prediction vulnerabilities agents` |
| 120 | A6 | A6-4 | arXiv API | 2026-11-08T07:29:06Z | 200 | 3 | `(abs:"oracle") AND (abs:"trajectory prediction" OR abs:"motion forecasting" OR abs:"motion prediction") AND (abs:select* OR abs:gate OR abs:gating)` |
| 121 | A6 | A6-4 | OpenAlex | 2026-11-08T07:29:08Z | 200 | 7 | `oracle realization rate expert selection trajectory prediction nuPlan` |
| 122 | A5 | A5-5 | arXiv API | 2026-11-08T07:29:11Z | 200 | 15 | `(abs:"relevant agents" OR abs:"agent relevance" OR abs:"relevant objects") AND (abs:prediction OR abs:forecasting OR abs:planning)` |
| 123 | A5 | A5-5 | OpenAlex | 2026-11-08T07:29:13Z | 200 | 15 | `reward-driven agent relevance estimation autonomous driving` |
| 124 | A10 | A10-4 | arXiv API | 2026-11-08T07:29:15Z | 200 | 2 | `(abs:"interacting agents" OR abs:"interactive agents") AND (abs:"top-k" OR abs:"top k") AND (abs:prediction OR abs:forecasting)` |
| 125 | A10 | A10-4 | OpenAlex | 2026-11-08T07:29:17Z | 200 | 15 | `top-k interactive agents selection motion prediction` |
| 126 | A2 | A2-4 | arXiv API | 2026-11-08T07:29:21Z | 200 | 1 | `(abs:"dynamic interaction pruning" OR abs:"interaction pruning" OR abs:"agent pruning") AND (abs:trajector* OR abs:pedestrian OR abs:motion)` |
| 127 | A2 | A2-4 | OpenAlex | 2026-11-08T07:29:23Z | 200 | 15 | `dynamic interaction pruning pedestrian trajectory prediction` |
| 128 | A7 | A7-4 | arXiv API | 2026-11-08T07:29:25Z | 200 | 2 | `(abs:"pretrained" OR abs:"pre-trained") AND (abs:"motion forecasting" OR abs:"trajectory prediction") AND (abs:"without retraining" OR abs:"training-free" OR abs:"post-hoc")` |
| 129 | A7 | A7-4 | OpenAlex | 2026-11-08T07:29:28Z | 200 | 15 | `training-free post-hoc improvement pretrained trajectory predictor` |
| 130 | A1 | A1-6 | arXiv API (sorted by date) | 2026-11-08T07:30:11Z | 200 | 16 | `(abs:"surrounding agents" OR abs:"neighboring agents" OR abs:"context agents") AND (abs:"trajectory prediction" OR abs:"motion forecasting" OR abs:"motion prediction") AND (abs:remov* OR abs:select* OR abs:filter* OR abs:mask*)` |
| 131 | A3 | A3-6 | arXiv API (sorted by date) | 2026-11-08T07:30:15Z | 200 | 15 | `(abs:"non-causal" OR abs:confound* OR abs:spurious) AND (abs:"trajectory prediction" OR abs:"motion forecasting" OR abs:"motion prediction")` |
| 132 | A8 | A8-4 | arXiv API (sorted by date) | 2026-11-08T07:30:19Z | 200 | 7 | `(abs:Wayformer OR abs:AutoBot OR abs:UniTraj) AND (abs:agents OR abs:robust* OR abs:evaluation)` |
| 133 | A7 | A7-5 | arXiv API (sorted by date) | 2026-11-08T07:30:23Z | 200 | 2 | `(abs:frozen OR abs:"fixed model" OR abs:"pre-trained") AND (abs:"motion forecasting" OR abs:"trajectory prediction") AND (abs:agents OR abs:neighbors) AND (abs:select* OR abs:mask*)` |
| 134 | A1 | A1-7 | Semantic Scholar | 2026-11-08T07:33:01Z | 429 | 0 | `which surrounding agents to feed a frozen trajectory predictor selection fixed budget` |
| 135 | A6 | A6-5 | Semantic Scholar | 2026-11-08T07:34:38Z | 200 | 3 | `oracle agent subset upper bound trajectory prediction hindsight` |
| 136 | A4 | A4-5 | Semantic Scholar | 2026-11-08T07:34:50Z | 429 | 0 | `leave-one-out agent reliance audit motion forecasting` |

### B.2 滚雪球请求（自动记录，共 30 条）

| # | 种子 | 来源 | 方向 | 时间(UTC) | HTTP | 返回数 |
|---|---|---|---|---|---|---|
| 1 | arXiv:2604.03463 | Semantic Scholar | 前向引用 | 2026-11-08T07:22:34Z | 200 | 0 |
| 2 | arXiv:2604.03463 | Semantic Scholar | 后向参考 | 2026-11-08T07:22:40Z | 200 | 29 |
| 3 | arXiv:2604.03463 | OpenAlex | 前向引用 | 2026-11-08T07:22:45Z | 200 | 0 |
| 4 | arXiv:2207.03586 | Semantic Scholar | 前向引用 | 2026-11-08T07:22:49Z | 200 | 32 |
| 5 | arXiv:2207.03586 | Semantic Scholar | 后向参考 | 2026-11-08T07:23:01Z | 200 | 50 |
| 6 | arXiv:2207.03586 | OpenAlex | 前向引用 | 2026-11-08T07:23:13Z | 200 | 12 |
| 7 | arXiv:2110.05304 | Semantic Scholar | 前向引用 | 2026-11-08T07:23:17Z | 200 | 39 |
| 8 | arXiv:2110.05304 | Semantic Scholar | 后向参考 | 2026-11-08T07:23:29Z | 200 | 45 |
| 9 | arXiv:2110.05304 | OpenAlex | 前向引用 | 2026-11-08T07:23:34Z | 200 | 24 |
| 10 | arXiv:2410.07191 | Semantic Scholar | 前向引用 | 2026-11-08T07:23:48Z | 200 | 12 |
| 11 | arXiv:2410.07191 | Semantic Scholar | 后向参考 | 2026-11-08T07:24:01Z | 200 | 64 |
| 12 | arXiv:2410.07191 | OpenAlex | 前向引用 | 2026-11-08T07:24:06Z | 200 | 10 |
| 13 | arXiv:2405.13152 | Semantic Scholar | 前向引用 | 2026-11-08T07:24:10Z | 200 | 4 |
| 14 | arXiv:2405.13152 | Semantic Scholar | 后向参考 | 2026-11-08T07:24:22Z | 200 | 38 |
| 15 | arXiv:2405.13152 | OpenAlex | 前向引用 | 2026-11-08T07:24:27Z | 200 | 2 |
| 16 | arXiv:2511.00126 | Semantic Scholar | 前向引用 | 2026-11-08T07:24:31Z | 200 | 0 |
| 17 | arXiv:2511.00126 | Semantic Scholar | 后向参考 | 2026-11-08T07:24:55Z | 200 | 40 |
| 18 | arXiv:2511.00126 | OpenAlex | 前向引用 | 2026-11-08T07:25:00Z | 200 | 1 |
| 19 | arXiv:2504.09103 | Semantic Scholar | 前向引用 | 2026-11-08T07:25:04Z | 200 | 8 |
| 20 | arXiv:2504.09103 | Semantic Scholar | 后向参考 | 2026-11-08T07:25:10Z | 200 | 53 |
| 21 | arXiv:2504.09103 | OpenAlex | 前向引用 | 2026-11-08T07:25:15Z | 200 | 4 |
| 22 | arXiv:2509.19789 | Semantic Scholar | 前向引用 | 2026-11-08T07:30:37Z | 200 | 0 |
| 23 | arXiv:2509.19789 | Semantic Scholar | 后向参考 | 2026-11-08T07:30:49Z | 200 | 19 |
| 24 | arXiv:2509.19789 | OpenAlex | 前向引用 | 2026-11-08T07:30:55Z | 200 | 2 |
| 25 | arXiv:2204.09121 | Semantic Scholar | 前向引用 | 2026-11-08T07:30:58Z | 429 | 0 |
| 26 | arXiv:2204.09121 | Semantic Scholar | 后向参考 | 2026-11-08T07:32:36Z | 200 | 10 |
| 27 | arXiv:2204.09121 | OpenAlex | 前向引用 | 2026-11-08T07:32:41Z | 200 | 12 |
| 28 | arXiv:2104.09959 | Semantic Scholar | 前向引用 | 2026-11-08T07:32:44Z | 200 | 97 |
| 29 | arXiv:2104.09959 | Semantic Scholar | 后向参考 | 2026-11-08T07:32:50Z | 200 | 31 |
| 30 | arXiv:2104.09959 | OpenAlex | 前向引用 | 2026-11-08T07:32:56Z | 200 | 84 |
