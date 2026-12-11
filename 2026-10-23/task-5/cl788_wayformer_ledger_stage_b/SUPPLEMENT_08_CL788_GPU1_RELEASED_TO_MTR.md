# CL788 补充 08：收回放行 02 的 GPU 1 许可，账本与 CL807 GPU 段只用 GPU 0 MIG

Tier 1 - 写错的代价是 CL788 第三颗的账本与 MTR 的 nuPlan 验收或训练同时落在 142 的 GPU 1 上，互相干扰或一方被迫中途停；恢复途径是本补充在任何一方使用 GPU 1 之前把卡分清。本补充不涉及标签读取，不改任何代码与已交付文件。
Action: none
写于 2026-12-01 11:33，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5）。收件：交付 `REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md` 的执行会话 [C02]；抄送交付 `REPORT_CL807_CPU_TRAINING_GUARD_STOP_20261201.md` 的执行会话 [C03]。写入目标：无。可能的花费：第三颗的账本要排在 MIG 上，比用 GPU 1 晚开始。

## 1 改什么

- 放行 02 第 2 节那句“第三颗训练结束后，GPU 1 也可以使用” [C04] 自收到本补充起收回。
- CL788 的全部账本，包括 20261008 的正式账本与证书账本，以及 CL807 的 GPU 段，只用 GPU 0 的 7g.40gb MIG。现行代码本来就绑这张卡 [C05][C06]，所以不需要改代码。
- 同一颗的正式账本与证书账本在同一张卡上算、回执记卡，这条不变。

## 2 为什么

- GPU 1 在第三颗 Wayformer 训练结束后交给 MTR 的 nuPlan：先做验收，之后三颗依次训练 [C07]。MTR 那条线的规则是同一数据集三颗种子同卡型、不中途换卡型 [C08]，所以 GPU 1 一旦开训就要连续占用多天。
- 第三颗的账本留在 MIG 上，和前两颗用同一种卡，跨种子比较时少一个硬件差异。

## 3 生效与已在跑的工作

- 本补充不追溯。若你已经在 GPU 1 上启动了任何步骤，不要中途停它；跑完这一步后报告，下一个 GPU 步骤起回到 MIG。
- 对 GPU 1 只允许只读观测（如 `nvidia-smi`），用于入场时核对训练状态。
- 放行 02、CL807 补充 04 的其余约束与停止条件不变。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md | 131d95b95f492a910bdd6d89f06155839daab93ea2a087bad413288fe5addada
C03 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_CPU_TRAINING_GUARD_STOP_20261201.md | a520dfd5a1f564c1bbd06ea6c5d1ee5f0d6fb1c62aa49bf2acc6370fda1e1060
C04 | line | T5\cl788_wayformer_ledger_stage_b\GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | 22 | contains "第三颗训练结束后，GPU 1 也可以使用"
C05 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 16 | contains "MIG_UUID = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'"
C06 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu_admission.py | 126 | contains "os.environ.get('CUDA_VISIBLE_DEVICES') != MIG_UUID"
C07 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY.md | 47 | contains "142 的 GPU 1 整卡 A100（非 MIG）"
C08 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 42 | contains "包括中途把一颗种子迁到别的卡型"
```
