# A4 参数代理决定 V1：采纳 G1 v2；H = 19,020；stage-2 上限 = H；每个任务 4 h

日期：2026-11-06
合同：`SF-OBS-BOUNDARY-20261026-v1`；预注册 `d9d617a7…`
决定者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic；按用户委托代为决定；会话不是 fresh。

## 授权

用户原文：

> 这些我建议由你来决定，你作为科研合作者，独立思考并做出细致负责的决定

委托范围：是否采纳 G1 分阶段门禁 v2；试跑期限 H；stage-2 预算上限；codec-1 的时限和产物上限。不包括任何服务器动作。各动作仍需用户逐项批准。

## 依据（原文均来自预注册 `d9d617a7…`）

- **U 规则**（`training_updates_optimizer_scheduler_precision`）：“the smallest U at which both A4 calibration runs improve V0 ADE by less than 1% over the last 25% of updates, capped by the stage-2 budget”；V0 每 U/20 次 updates 评估一次；batch 32；采用 OneCycleLR。
- **禁止缩减**（`search_grid_each_head_and_equal_budget.budget_fallback_order`）：“never reduce seeds or cut U below convergence”。用户已于 2026-11-03 决定不启用预算回退，网格全量保留。
- **单任务时限**（`formal_compute_job_time_storage_retry_limits.stage_1_envelope`）：`per_job_wall_hours: 4`，作为提案保留；每个任务都必须设定实际时限；不设总 GPU 小时上限；`retry_limit` 只允许 1 次，且仅限基础设施故障。
- **A4 定义**（`execution_plan.A4_calibration_pilot`）：先训练 codec-1，再跑 raw 和 output_only 各一个（full q，seed 1001，lr 3e-4），只用 D0/V0；结果仅用于校准，不进入确认性网格。
- **原版训练规模**：已获批捕获的原 Skillformer 配置 `wayformer.1.json` 为 `max_epochs: 70`、batch 16。

## 决定一：采纳 G1 分阶段门禁 v2

在 v1 下，raw 和 output_only 在 codec-1 启动之前就必须填好 codec-1 产物的 SHA，这在结构上做不到，codec-1 永远无法启动。v2 完整保留了 v1 的全部校验，并且对第二阶段要求更严：必须提供已验收的 completion 字节、相同的 checkpoint，数据、K、U 规则和预注册都必须相同。复审结论为 PASS（`50179285…`、`d4126158…`）。v2 只把登记的顺序 codec-1 → raw → output_only 落到可执行的形式，不改变任何科学规则。**采纳。**

## 决定二：H = 19,020（约 10 遍 D0）

D0 共 60,830 条，batch 32，约 1,901 updates 为一遍。19,020 能被 20 整除，验证间隔为 951 updates，约半遍评估一次。

理由：

1. **H 实际上就是 U 的上限。** U 只能在这两条长度为 H 的曲线上的 20 个评估点中选，所以 U ≤ H。H 过短的风险是“把 U 截在收敛之前”，而这正是预注册明令禁止的。Codex 给出的候选为 1、2、4 遍；原版训练是 70 个 epoch。4 遍以内大概率尚未收敛，规则要么找不到点，要么因为 OneCycle 退火把未收敛的曲线误判为平台。两种情况都会白跑一轮校准，还可能削弱结论。
2. **不能超出登记的单任务 4 h。** 吞吐没有实测，我按悲观情形估算：2 updates/s，V0 每秒 500 条，每次评估要过 78,437 条，共评估 20 次。单个分支约为 19,020/2 ≈ 2.6 h，加上评估约 0.9 h，合计约 3.5 h，仍在 4 h 以内。按 Codex 的乐观端（20 updates/s，V0 每秒 2,000 条）估算，约 0.5 h。如果选 20 遍，在悲观情形下会超过 4 h。
3. **对网格的影响由后续环节把关。** 若 U ≈ H，网格共 72 个 run（codec-1：3 个 q × 7 个分支学习率 × 3 个 seed = 63；codec-2：9），在上述吞吐假设下约需 1.5–10 天。按 `stage_2_rule`，pilot 结束后要用实测数据报告全网格天数，并由用户确认，所以 H 不会悄悄扩大网格。
4. **如果在 H 内仍不满足规则：** 按登记流程如实报告曲线，不自动加预算，由用户决定。

需要公开说明的局限：调度器长度跟 H 绑定，正式 run 会在自己的 U 上重新执行 OneCycle，因此校准曲线不是“短 U”的独立复现。这一点写进 A4 报告。

## 决定三：stage-2 上限 `stage2_update_budget_cap = 19,020`（等于 H）

U 只能在已经观测到的点里选，上限设得比 H 大没有意义；设得比 H 小，则可能在收敛之前截断，违反禁止条款。所以上限取 H。

## 决定四：codec-1 资源上限

- `action_seconds = 14,400`（4 h），与登记的单任务提案一致。Codex 的 8 h 方案是用本地 CPU 单线程估算的，而且超出了登记的 4 h。codec 只是一个 hidden 128 的 MLP，190,400 个训练批；即便按 CPU 单线程、并计入 Jacobian 和反向传播来推算，也约为 2.1 h。所以 4 h 有余量，同时又能限制共享 GPU 被异常任务长时间占用。若超时，按原门禁 fail-closed，保留现场，不重试，交用户决定。
- `output_bytes = 16,777,216`（16 MiB）。合成数据下的全规模估算为 9.14 MiB。
- `return_bytes = 25,165,824`（24 MiB），覆盖 16 MiB 产物经 base64 膨胀后的约 21.4 MiB，再加上封套。R 约为 96 s。
- native 两个分支同样采用每个 4 h。它们的 `output_bytes` 在准备第二阶段时，按模型参数量这一确定量计算，与训练结果无关。

## 不在本决定范围内

- 不冻结 U。U 要在 A4 完成后按登记规则计算，并由用户冻结。
- 不改合同和预注册，不改 codec-2 的设计，不缩减网格。
- 不授权任何服务器动作、GPU 查询或启动。

本决定先交 fresh Codex 做决定文本审查；PASS 之后，再登记到 tracker 和 AMENDMENT。
