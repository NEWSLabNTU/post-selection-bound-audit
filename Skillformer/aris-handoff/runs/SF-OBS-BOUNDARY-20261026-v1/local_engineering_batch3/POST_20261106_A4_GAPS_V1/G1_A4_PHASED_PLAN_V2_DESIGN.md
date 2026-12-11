# G1 A4 两阶段 plan v2 设计

状态 **候选设计，待 Claude 复审及用户决定采纳**。门禁语义变更按第 3 级处理。

| 阶段 | 内容 | 进入下一步的证据 |
|---|---|---|
| 1 / `codec-1` | 单独一项 codec-1，seed 1、完整 400 epochs。全 D0/V0 四份清单、K 冻结、实际预注册 SHA、provisional U 规则和本任务墙钟及产物上限在本阶段绑定。 | 生产 supervisor 接受的 `completion.json`、真实 checkpoint 与 provenance。completion 固定已批准的 producer request SHA，producer request 固定本阶段 plan SHA。 |
| 2 / `native` | 顺序为 raw、output_only。两项分别有独立限额和授权。plan 固定阶段一原 plan、producer request、completion、checkpoint 的 SHA。两项引用同一已验收 codec。 | 校验阶段一真实原字节及链路；completion 必须 `ACCEPTED_BY_PARENT_SUPERVISOR`、`SUCCESS`、child exit 整数 0。G3 另外要求 codec-1 动作已 close 并记录 PASS；output_only 还要求同 plan 的 raw PASS。 |

`formal_a4_calibration_plan_gate_v2.py` 对照两阶段的 `data_scope`、`k_freeze`、`u_rule` 和 `preregistration_sha256` 全字段相等。阶段一不允许出现 native 项。阶段二不能用替换的阶段一 plan 自证：即使重新计算 file pin 与阶段二的引用，仍须和 completion 固定的 producer request 内的 plan SHA 一致。`a4_remote_stage_v3.py` 认证实际 prereg bytes、角色控制、工具、请求与时限，复用旧 `calibration_gate` 的 FROZEN K 验证，要求五条复用证据。两个 native 任务还检查实际 codec 文件的 SHA、来源代码和数据，并验证 stage-2 数字上限覆盖共享 H。preflight 可复验这些证据，真实任务依然逐项批准。

provisional U 的数值 H 必须在 codec-1 启动前由用户确定。阶段一 plan 是两阶段共同的预先承诺，后续根据其 SHA 原样继承。这样无法在阶段一完成后才补填或改选 H。H 约束 native 两臂的校准期限和 OneCycleLR 调度，codec-1 自身仍按完整 400 epochs 运行。两臂使用同一 H，H ≥20 且能被 20 整除，验证间隔 H/20，共 20 次。阶段二独立批准数字预算，H 仍是 provisional。预注册的最终 U 选取规则、1% 和最后 25% 判据保持适用。OneCycleLR 的退火本身可能使末段改善变小，解读实测时应连同 H 与完整曲线一起记录。

本次变更解决阶段一必须提前提供未来 checkpoint SHA 的依赖。v1 gate 和 v1/v2 远端入口作为历史保留。v2 计划和 v3 入口必须在本次交付复审后经用户采纳。两份 DRAFT 留空实际四清单 SHA、预注册 SHA、H 和用户限额。codec-2、正式 S6 解锁与 A4 复用判定继续走原批准流程。
