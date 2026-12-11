VERDICT: PASS

**BLOCKING：无。**  
本轮结论仅为 `accepted_for_decision_text_only`，不是 A4、codec-1 训练或任何执行的验收。

已独立计算[决定稿](/D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261103_CODEC1_REUSE_DECISION_V1/CODEC1_A4_REUSE_DECISION_V1.md:1) SHA-256，结果为 `b7915ce244a7872754465c768404baee73cf8f22eefe0cbbf1fce7bf6249f546`，与审查请求一致。

**三条预注册的一致性**

- **A4_calibration_pilot：可以保持一致，但原文确有解释空间。** [预注册第798行](/D:/Codex/Skillformer/aris-handoff/config/preregistration.json:798)把 codec-1 训练和两条 native run 一起列入 A4，随后写“calibration only”；它没有明确规定 codec checkpoint 永久禁止复用。因此，不能声称原文已经明确允许复用，也不能仅凭“不进入正式网格”推出所有产物均须废弃。决定稿第19行公开指出歧义，第25—31行将用户的条件式决定落实为：保留合格 codec 输入，排除两条校准 run。正式网格本身是 `q×head×seed×codec×trial`，见[计划第72行](/D:/Codex/Skillformer/aris-handoff/refine-logs/EXPERIMENT_PLAN.md:72)。这一区分没有把校准 run 升格为正式结果，也没有让 A4 满足 S6 正式门禁。
- **codec_training_and_selection_provenance：一致。** [预注册第279—300行](/D:/Codex/Skillformer/aris-handoff/config/preregistration.json:279)要求 D0 拟合、V0 记录加权米单位重建 ADE 选模、登记架构/loss/优化器和 seed，以及 D0 归一化。决定稿要求完全执行这些规格，没有允许使用旧 VAE、A/B 选模或另换指标。合同允许在 D0/V0 建立可追溯 codec，没有要求合格资产仅因处于校准阶段就重复训练，见[合同第58—63行](/D:/Codex/Skillformer/aris-handoff/idea-stage/docs/research_contract.md:58)。
- **codec_ids_and_replication_design：一致。** [预注册第315—327行](/D:/Codex/Skillformer/aris-handoff/config/preregistration.json:315)规定 codec-1 为主 codec，codec-2 为不同训练 seed 的稳健性复制，并保留预算回退规则。复用没有增加 codec 数量、重复计数训练、挑选更有利 codec，或改变 codec-2 的训练 seed、head/q/seed 范围和学习率选择。

**五条件逐项评估**

| 条件 | 评估与原文依据 |
|---|---|
| 1．完整遵守登记规格 | **足够覆盖训练和选模规则。** 决定稿第27行的“完全按照登记的 codec-1 规格”包括预注册第282—293行的架构、完整 loss、Adam、batch、seed、归一化和选模规则；随后举例不是缩减范围。不得把“最佳 epoch 较早”混同为提前结束整个登记训练过程。 |
| 2．代码及最终 D0/V0 清单一致 | **正确且必要。** 决定稿第28行排除了子集试跑产物直接晋升，以及训练后换数据或换实现仍沿用旧 checkpoint 的情形。它与[合同第54—63行](/D:/Codex/Skillformer/aris-handoff/idea-stage/docs/research_contract.md:54)的角色及来源要求一致。SHA 相同用于绑定对象，不能独自证明角色、排除与数据有效性合规；这些原有义务继续适用。 |
| 3．完整来源账本 | **满足复用决定所需的可追溯性要求。** 决定稿第29行绑定 checkpoint、所选 epoch、V0 曲线、代码/数据 SHA 和资源时间。它落实了合同第63行的资产来源义务。正常完成、退出状态和最终产物验证仍按[合同第159行](/D:/Codex/Skillformer/aris-handoff/idea-stage/docs/research_contract.md:159)执行，不能仅有 checkpoint 和曲线就认定训练成功。 |
| 4．两条校准 run 排除 | **正确。** 决定稿第30行明确不纳入正式网格，保留预注册第798行的排除要求；未复用它们替代正式 trial、扩充 seed 数或影响正式样本计数。 |
| 5．启动前审查并登记 | **时点正确，身份口径符合139先例。** 决定稿第31行把决定固定在 A4 启动前，避免根据校准结果再选择是否复用。139 的[请求第11—13行](/D:/Codex/Skillformer/.aris/traces/experiment-bridge/2026-10-27_run02/139-a-input-decision-cross-model.request.json:11)、[回复第16—18行](/D:/Codex/Skillformer/.aris/traces/experiment-bridge/2026-10-27_run02/139-a-input-decision-cross-model.response.md:16)与 [meta第24—27行](/D:/Codex/Skillformer/.aris/traces/experiment-bridge/2026-10-27_run02/139-a-input-decision-cross-model.meta.json:24)支持这种决定文本审查分类。本轮 PASS 本身不代表 tracker/AMENDMENT 已登记，也不代表其余四条件已满足。 |

五条件连同决定稿第35行保留的合同和预注册义务，对这项**条件式资产复用决定**足够；没有发现必须实质修订合同、预注册或 codec-2 才能成立的缺口。

**NON-BLOCKING**

1. **条件式论证不能登记成实证验收。** 决定稿第21行“不会泄漏信息”“U 本来就是在这个 codec-1 上校准的”，本轮只能按拟定流程理解，不能写成已证明无泄漏、已有 U 或已有合格 codec。相同代码、规格和 seed 也不保证重训逐字节相同；无需重训的理由是复用同一合格固定资产，不是证明两次执行必然相同。

2. **冻结、预算、失败保留和选模义务全部继续有效。** [预注册第643—659行](/D:/Codex/Skillformer/aris-handoff/config/preregistration.json:643)仍要求首次正式使用前完成用户批准的冻结及证据登记；第321、374行的预算回退时点、第362行的失败试验计入预算不变。A4 的 U、规模估计及 codec-2 去留仍须依登记顺序处理。现行资源规则取消的是总 GPU 小时上限，逐任务时限、全网格规模确认及逐批批准仍保留，见[预注册第605—628行](/D:/Codex/Skillformer/aris-handoff/config/preregistration.json:605)和[policy第1698—1715行](/D:/Codex/Skillformer/aris-handoff/config/execution_policy.json:1698)。决定稿第33行的“另行训练”同样不是自动启动许可。

3. **139仅提供身份和范围记录先例。** 它不是本决定科学正确性的证明。[AMENDMENT第398行](/D:/Codex/Skillformer/aris-handoff/AMENDMENT_REQUEST.md:398)还如实记录了139未发现的另一处文字冲突；本轮结论来自上述原件对照，没有因139曾 PASS 而降低审查标准。

检查材料：完整审查请求、决定稿、研究合同、实验计划、完整预注册、ARIS 安全审计；execution_policy 的相关授权/资源/冻结条目；tracker 与 AMENDMENT 的相关 codec/A4/预算/冻结及139记录；139 request、response、meta 原件。只进行本地文本读取和决定稿 SHA 核对；未打开 SCALEOUT 目录或另一主线文件，未连接网络/服务器，未读取真实数据、数组或排除文件，未运行项目代码、测试或训练，未写入文件。

审查身份：fresh native Codex，任务 `/root/codec1_reuse_decision_review`，`fork_turns=none`。请求模型 `gpt-6-astra`、请求 effort `ultra`；宿主未独立提供实际 served model/effort，两者均记 `unknown`。相对 Claude Opus 5.5（Anthropic、非 fresh）提出的决定文本，按139惯例记 **cross-model decision-text review**；相对 Codex 执行者仍为 **same-family/provisional**。决定由用户作出。本轮不批准任何执行。
