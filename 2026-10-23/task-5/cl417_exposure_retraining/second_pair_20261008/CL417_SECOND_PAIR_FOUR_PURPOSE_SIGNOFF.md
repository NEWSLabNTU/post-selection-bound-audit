# CL417 第二对四项用途合并签认

Tier 3 - 四项签认各对应一次真实开发集用途，访问处置沿用原规则。
Action: none

待签认。本件一次呈交四项用途及其确切现场版本，四项用途均处于未启用状态。[C01][C02]

## 候选与证据

种子为 20261008。两臂均使用预留身份和 epoch 100 末轮件，保留事前原件，并披露共卡标记 disturbed=true 及 continue_disclose 处置。[C01][C03][C07]

首对已封存公开结果为 append=true。冻结窗口、分块、T1、历史三种子 B3、生产实现与现场环境沿用已接受来源。[C01][C04][C07]

| 训练臂 | 原生运行身份 | B128 账本 | 身份与 P6 |
|---|---|---:|---|
| M_X | `3e908c693ae948b6b310fc196bff63c7` | 2,915 窗、1,688,922 动作 | 正式身份通过、只读挂载见证 [C01] |
| M_Y | `00312e3fde604977ae0dbd7329139721` | 2,915 窗、1,688,922 动作 | 正式身份通过、只读挂载见证 [C01] |

两臂的模型前向、CL143、403 条输入对照、置换和批次翻转均通过原判据。M_Y 全程暴露审计覆盖 100 轮。两臂 B128 与身份阶段的挂载见证记载真实标签容器未挂载。[C01][C05][C06][C08][C09]

## 四项待签用途

| 训练臂 | 对应用途 | 操作 ID | 访问范围 |
|---|---|---|---|
| M_X | F3 联合 A1/A2 | `cl417-second-m_x-f3-20261008` | 40 条固定匹配录制、795 窗。A1 读登记范围的原始场景 pickle，原件含未来数据。A2 为两项 H5 自车真值字段。 [C01] |
| M_Y | F3 联合 A1/A2 | `cl417-second-m_y-f3-20261008` | 40 条固定匹配录制、795 窗。A1 读登记范围的原始场景 pickle，原件含未来数据。A2 为两项 H5 自车真值字段。 [C01] |
| M_X | 正式评分 | `cl417-second-m_x-scoring-20261008` | H5 自车真值字段 center_gt_trajs 与 center_gt_trajs_mask。 [C01] |
| M_Y | 正式评分 | `cl417-second-m_y-scoring-20261008` | H5 自车真值字段 center_gt_trajs 与 center_gt_trajs_mask。 [C01] |

既定登记根为 `/home/thsxw/cl131/cl770_first_pair_20261007/purpose_registry`。第二对专用操作及产物落在 `/home/thsxw/cl131/cl770_first_pair_20261007/formal_output` 下。四组独立用途键、来源和输出位置、实际输入摘要、登记与操作的当前和待签摘要、签认目标及 P6 见证均随原件绑定。[C01]

## 签认后的执行顺序

1. 先完成第二对 M_X 和 M_Y 的 F3 联合 A1/A2。两臂均通过后进入评分。[C01]
2. 逐臂复用 B128 账本，执行正式评分、持久化、T6、同臂对账和封存。[C01]
3. 相关写入者关闭后执行既定 P6 复核。失败沿用原处置，保留已消费用途与原始回执。[C01]

## 原件与证据索引

- 241 合并原件 `/home/thsxw/cl131/cl770_first_pair_20261007/compute_input/CL417_SECOND_PAIR_FOUR_PURPOSE_SIGNOFF_20261008.json`，SHA-256 `2e4263a36dd39f5eac44562d830c0a016120a6c488501dbd36332582add49c15`。[C01][C02]
- 241 合并原件，含候选、输入、登记、操作、账本、P6 及签认目标摘要。`cl417_exposure_retraining/second_pair_20261008/CL417_SECOND_PAIR_SIGNING_INPUTS_241.json` [C01]
- 241 原件逐字节读回和四项关闭状态。`cl131_post_seed2_tools/phase_b/ssh_log/5714_10.4.42.241/stdout.txt` [C02]
- 第二对训练末轮及终态。`cl131_post_seed2_tools/phase_b/ssh_log/5664_10.4.42.241/stdout.txt` [C03]
- 首对公开追加位与封存回执。`cl131_post_seed2_tools/phase_b/ssh_log/5431_10.4.42.241/stdout.txt` [C04]
- M_Y 全程暴露。`cl131_post_seed2_tools/phase_b/ssh_log/5674_10.4.42.241/stdout.txt` [C05]
- 模型自身的 CUDA、CL143 和 403 对照。`cl131_post_seed2_tools/phase_b/ssh_log/5677_10.4.42.241/stdout.txt` [C06]
- 首对生产交付索引与事前预留。`cl770_cl417_eval_implementation/cl770_production_binding_fix_01/FORMAL_BINDINGS_RECOVERY_DRAFT.json` [C07]
- 原隔离 P4 入口实际启动回执。`cl131_post_seed2_tools/phase_b/ssh_log/5679_10.4.42.241/stdout.txt` [C08]
- 正式身份接入启动回执。`cl131_post_seed2_tools/phase_b/ssh_log/5680_10.4.42.241/stdout.txt` [C09]

```claims
C01 | sha | cl417_exposure_retraining/second_pair_20261008/CL417_SECOND_PAIR_SIGNING_INPUTS_241.json | 2e4263a36dd39f5eac44562d830c0a016120a6c488501dbd36332582add49c15
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5714_10.4.42.241/stdout.txt | 66358d5922d6e31e550e9f88d0a57e7987cfce71114a84ea0a4604323435217c
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5664_10.4.42.241/stdout.txt | fab347553b856c2c9004755f55283a0abed81da1697fcbba3198981f5ed2ba4b
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5431_10.4.42.241/stdout.txt | 1b079e81ddc756aae0dd2dd9b7f9c8dc02f738531829730a158dae2aeb9fec38
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5674_10.4.42.241/stdout.txt | a650df69250f4cc9286a247118d32f2c60ae5c8156c1116185da3b6282fef830
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5677_10.4.42.241/stdout.txt | 4b56d319fb827a75b4a4eeefbd8dd0139542fc80242e184dce4f057bc969c55f
C07 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/FORMAL_BINDINGS_RECOVERY_DRAFT.json | 8ef6b02f38d6e6cfc4f0cb4b78e3df629f8c08fe1ad7b6e684e9de027a94de95
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5679_10.4.42.241/stdout.txt | dbda968e3f3745bacf29210c09298e9fddb09f4b068b3f853d5367f510abc37d
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5680_10.4.42.241/stdout.txt | e058d04ff202dfba0f718bc15a5a1c4873f3ec87629e04a0aad0fa6959e545a0
```
