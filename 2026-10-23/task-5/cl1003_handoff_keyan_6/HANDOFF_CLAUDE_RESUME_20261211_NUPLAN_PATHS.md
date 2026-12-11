# Claude 复工交接 R2 补篇｜两条 nuPlan 关键路径（12/11）

Tier 1 - 漏掉长依赖会错报完工期；用真实进度、原裁定和各线回执重排。以下为状态与建议，未改资源顺序和科学范围。
Action: none

此补篇与 R2 一起使用；R2 中的 7b 完成状态仅指 AutoBot nuPlan/CL999G，不适用于另两个模型。日期均为台北时间。[《假设与推理台账》](https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit) [C06]

## MTR nuPlan｜CL829，训练之后仍是长链

- 06：142 已有终态，接受文件记录 finished、40 轮；06 启动器不能用于 07/08。正式评估产物的验收状态仍由 CL829 原会话按自己的回执核对，不从训练终态推断。[C03]
- 07/08：按 12/06 已签 S2 及同日 16:06 决定，07 用 142 GPU1 整卡；08 用 GPU0 MIG；各等各自设备上最后一颗 WOMD 完成，各自单独放行。08 先作已定 MIG 验收（预排 60–90 分钟，不是实测）；三颗评估前向同卡型，论文附录逐颗列训练设备。CL829 补充 06 给出了 142 本地输入及每轮 NAS 检查点副本绑定，这不是开训放行，也不能原样搬到其他机器。[C01][C02][N01]
- 142 回读：12/11 10:28，Wayformer WOMD 06 在第 122/150 轮（GPU1）；11:15，07 在第 45/150 轮（MIG）；08 尚未有启动回执。按现在 06 先释放 GPU1 且 WOMD 08 仍按 S2 接先空设备推算：07 约 12/14 晚至 12/15 开训，08 约 12/13 下午至晚、MIG 验收后开训。实际以两张卡的终态、设备释放、开训材料为准。[C03][C04][N02]
- 约 116 小时/颗来自 06 整卡实跑的 3 轮均值乘 40，既不是 07 的实测，更不是 08 MIG 的测速。若仅把该速度当同速情景，07 约 12/19–20、08 约 12/18–19 **训完**。MIG 慢于此情景、验收或 08 开训延迟都会推后；未核出完整链 ETA。[N02] [C07]
- 按颗可提前：现在备 07/08 启动与评估绑定；每颗终态一到就接无标签主账本 → 证书 → 对应 F3/登记打分及资格，不等三颗全完；有合规设备时，噪声无标签预测可另排。三颗合格原生读数齐后才锁 Delta_MTR，接自身开发策略与终拟合；如决定做留出，走 **MTR 自己的 7b**、留出资格和无标签构建/预测、标签前封存、单独批准的接标签和读数。不同模型的 7b 不互代。[N03]
- 12/20 不按 MTR 留出交付来排。12/29 仍不能承诺，也不能宣布赶不上；整卡同速情景给末颗后链约 9 天，MIG 若更慢还会缩短。缺决定性数字：MIG 每轮实际耗时、nuPlan 账本/证书实测速率、拟合与留出共享输入复用边界。台账 12/07 12:42 明记「MTR nuPlan 留出后定」，不是已经批准删格，也不是已经放行接标签。[N03]

## Wayformer nuPlan｜第二轮可独立推进

- 这不是 WOMD 训练，也不等 MTR nuPlan。台账 12/08 13:13、13:23 与 CL1001 已核：开发集第一轮三颗 F3/正式打分通过，Delta_WF 已真实锁定。CL807 08 生产在 142 的 20/20 份额与清单已确认，但这只是生产交付，不能代替第二轮的噪声分析、策略读数或留出。[C03][C05][N04]
- 台账已批准 Wayformer 自有 7b 并行准备，原计划不把暴露重训设为 7b 的门。现在让原会话查明第二轮开发策略/噪声分析、盲终拟合、实际 7b 凭据和可复用的留出输入，逐项补原回执；本轮未核到这些后段的完整验收，不能写已结案。先做可并行的无标签材料、入口和绑定；未见其独立放行前，不进行正式留出标签读取。AutoBot CL999G 的正式退出只结清本线计算。[N04]

## 排期建议（未裁定）

1. 保留在跑的作业；现在并行推进 Wayformer 自有 7b、MTR 两颗开训材料和 06 可以先做的下游。加速优先把已批准的 MTR per-seed 后处理配到经核实的设备，不让训练卡等账本；不能把 WOMD 在 5090 的吞吐直接当 nuPlan 读数。
2. 若 12/29 必须同时交付两个模型的留出结论，请现在比较 S2 与另增一份**核实可用且验收通过**的训练/评估资源（数据、软件、盘、实际吞吐、注册与归档同查）。139/133 的 WOMD 经验不是迁移 nuPlan 训练的授权，显存单项不足以估期。备选是保在跑的 WOMD 06/07，改排尚未启动的 WOMD 08 与 MTR 07，但这是用 WOMD 08 的窗口换 nuPlan 时间，须负责人明确改 S2，不自行执行。 [C01]
3. 保 12/20 写作目标时，优先护住已登记主终点与 Wayformer 已有开发结果接续，给 MTR 留出单独复判，不把任何未齐的格记为完成。若实测倒排证实 12/29 也紧，再由负责人决定资源或论文取舍，而不是运行方改样本、种子、批法或单次标签边界。

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 2479fc899a7a381f9a5c05dc2d7612571c7afbccce33b7c6b6b3c9c5c8fe644f
C02 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_06_CL829_NUPLAN_07_08_STORAGE.md | d594969ab61a7a63cc7d16840d2686106334632a85608b7319c589b93ea7e630
C03 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2582_10.2.15.142\stdout.txt | fef94827c6168955faa9570f5822fcacb2062bd5649a964b4c7537c22c557798
C04 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2584_10.2.15.142\stdout.txt | 313e9193896ccf545c096736bb7002f617655c5d0c77d32cde2f4627bd664c61
C05 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DELIVERY_CL1001_DELTA_WF_LOCK_r3.md | f308c6365e7bb822eba09fa673de367a6de80775c03d6e5ab63bb64c284581cb
C06 | sha | T5\cl1003_handoff_keyan_6\HANDOFF_CLAUDE_RESUME_20261211_R2.md | 28aa1367840e945a3321d2dcc155623675a96170540c800317c09e92a09f9da9
C07 | sha | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 35f28d5eff4b49c4fc25a6dc5a1052c56ce95f46f584feca954ad0ff46be31fd
N01 | nocode | Ledger 12-06 16:03, 16:07 and 16:26 owner scheduling decisions.
N02 | nocode | Calendar scenarios and observed run metadata, not new execution claims.
N03 | nocode | Ledger MTR nuPlan critical path and 12-07 12:42 decision; planning only.
N04 | nocode | Ledger Wayformer nuPlan first-round readout and separate second-round scope; no inference of execution.
```
