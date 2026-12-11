
## 用户决定（2026-11-03）：A4合格codec-1复用为正式codec-1

决定原件：`runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261103_CODEC1_REUSE_DECISION_V1/CODEC1_A4_REUSE_DECISION_V1.md`，SHA-256 `b7915ce244a7872754465c768404baee73cf8f22eefe0cbbf1fce7bf6249f546`，原文保留，以固定SHA原件为准。提出者Claude Opus5.5（Anthropic、会话非fresh），决定由用户作出。

用户两段原文：

> 这件事情我也不确定，ARIS是怎么讲的？如果ARIS没讲的话，我建议你去看一下这个A4里面训练codec-1的逻辑和数据结果，然后你客观分析一下是否能当作正式实验的codec-1.

> 可以，如果满足能复用的条件，那就复用。

以下五条件全部满足，A4里训练的codec-1直接作为正式实验codec-1，不再另训；任何一条不满足，按原路线在正式实验前另行训练codec-1。另行训练同样需要独立执行批准，不能自动启动。

1. A4 的 codec 训练完全按照登记的 codec-1 规格执行，包括 epoch 上限 400、最佳 epoch 按 V0 重建 ADE 选择、seed=1、所有归一化统计量只用 D0。不得为了节省时间少跑 epoch，也不得改用其他选模指标。
2. A4 使用的训练代码 SHA，以及 D0/V0 inputs/targets manifest 的 SHA，与正式实验使用的完全一致；D0/V0 都是全部提取完成后的最终版本。
3. 完整登记来源账本：checkpoint 哈希、所选 epoch、V0 重建 ADE 曲线、代码和数据的 SHA、资源和起止时间。
4. A4 的 raw 和 output_only 两个 run 只用于校准，**不进入**正式网格。这一点不变。
5. A4 启动之前，本决定已通过 fresh Codex 的跨模型决定文本审查，并登记到 tracker 和 `AMENDMENT_REQUEST.md`。

### 审查结果、身份和边界

fresh native Codex任务 `/root/codec1_reuse_decision_review`（`fork_turns=none`）判PASS，0 blocking、3 non-blocking。请求参数gpt-6-astra / ultra，实际served model及实际effort未由宿主独立返回，均记unknown。回复 `FRESH_CODEX_REVIEW_RESPONSE_V1.md` SHA `221ca80626f25d952ab504c19c5c4298a68ff628ede4981a9e4eb04ca1e3e6b0`；身份及追踪见同目录REVIEW_RECORD_V1.json及`.aris/traces/research-review/2026-11-03_codec1_reuse_v1/`。按139先例，Claude提出的决定文本由fresh Codex审查，记cross-model decision-text review / accepted_for_decision_text_only；相对Codex执行者仍same-family/provisional，不借此替代未来工具的跨模型审查。

审查确认五条件连同原有合同/预注册义务足以支持条件式资产复用，没有发现必须修改三条预注册或codec-2设计的阻塞缺口。预注册A4原句有解释空间，本决定不声称原句已经明确允许复用；两条native校准run仍排除，A4仍不能满足S6正式门禁。合同SHA `7889bf9af8e8760266f991658c8479226a122c2e30ef2feb7cc7ad66bf674354`、预注册SHA `d54aee7dc86a8efb081fa8f60c57b7f171e7d54461545adc7b3c6070a967af04` 未改。

三条non-blocking登记并保留：(1) 决定中的“不会泄漏”“U本来就在这个codec上校准”等是拟定流程的条件式论证，不是已有资产/U或无泄漏的实证验收；同规格同seed也不保证重训逐字节相同。(2) 首次正式使用前的用户批准冻结、选模、预算回退时点、U/规模估计/codec-2去留顺序、失败试验计入预算、逐任务时限、全网格规模确认及逐批批准不变。(3) 139只提供身份与范围记录先例，不提供本决定科学正确性的替代证明。

### 以后A4请求的强制落实

以后准备任何A4执行请求，codec-1训练部分必须逐条写明这五条件，列出对应配置、SHA/账本位置和检查方法，引用原决定与本次审查回复。启动前能确定的先核验；依赖训练结果的先规定验收方法，训练完成后逐项核验，不得提前写成五条件全部PASS。使用同目录 `A4_CODEC1_REUSE_FIVE_CONDITION_CHECKLIST_V1.md`（SHA `2926def6e8ea62dff7e2f0a68148e78d086968f9e8abe9f7877fb44982d764b3`）落实，不以checkpoint存在代替实际正常完成和最终产物验收。

本次只登记用户决定和审查结果；不改合同、预注册、codec-2、正式网格或统计方法，不修改真实policy，不授权A4、训练、服务器或真实数据读取。当前只证明决定文本通过并完成登记，不能把其余训练/数据/产物条件记为已经满足。
