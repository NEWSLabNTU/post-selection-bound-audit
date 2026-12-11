# 脱离式 launch 与 readback V2 · 独立设计复审

**VERDICT: BLOCK。** 按派发停止实现和测试，交 Claude 修订设计。

审查者为 fresh OpenAI Codex 子智能体 `/root/raw_detached_design_v2_review`，无继承会话。派发参数为 GPT-6-Astra / high，实际 served-model 标识未获独立核验。相对设计作者 Claude Opus 5.5（Anthropic）为 cross-family，相对 Codex 执行者为 same-family provisional。以下由执行会话整理归档。

- 设计 V2 SHA-256 为 `2c964a088d8d217296097b01bbf9d6fd17344dcaf31c47213993ee15077ad83b`。
- V1 BLOCK 审查记录 SHA-256 为 `baa4d1fe234179082e43512df39d52d6fcfa9c2f7e4a8a14e56e21cb11694ce9`。
- Claude 的 B 模块复审 SHA-256 为 `523a65284f9065007496cb54029a4a13c75275db45b97798c6c6daa111781526`。审查者为 Claude Opus 5.5（Anthropic，cross-family，非 fresh），结论 PASS，范围为诊断版训练模块。执行链接入是本次另行审查的设计范围。

下文的 `S/` 指本批次的 `POST_20261106_SHARED_GPU_V1/`，`B/` 指 `POST_20261106_RAW_DIVERGENCE_V1/`。

## B1–B5 逐项对照

| 前审项 | V2 结论 | 依据 |
|---|---|---|
| B1 · 终止认证与旧任务收养 | **仍 BLOCK** | V2 第 49–57 行通过 cmdline 中的 task 根判断是否仍有进程。真实 worker 由 `formal_data_supervisor_v3.py:30` 的 multiprocessing spawn 启动。Python 3.9 的 `Lib/multiprocessing/spawn.py:86` 用 `-c ...spawn_main(...) --multiprocessing-fork` 启动子进程，通过 IPC 传入 task scope，cmdline 无 task 根。stage 消失后仍活着的 worker 会漏检。保留旧失败记录和将无法取得的历史字段记为 unknown 已写清。 |
| B2 · startup GPU 重复检查 | **设计层 PASS** | V2 第 17 行指定 stage 为唯一创建者，与 `S/a4_remote_stage_v6.py:180` 的独占目录创建和 startup 检查相容。后续验收仍需覆盖 post_load、cap、exit 3 和 child 时间区间。 |
| B3 · 在途互斥 | **部分关闭，释放条件仍 BLOCK** | V2 第 34–36 行将传输锁与远端占用分离，LAUNCHED 和 UNKNOWN 都能阻止新任务。释放仍依赖 B1 的进程缺席判断。快速终态、监督进程未写 state 就失败时，也须定义占用登记，避免仅凭 launch 握手释放。 |
| B4 · readback 身份与失败证据 | **设计层 PASS** | V2 第 40–45 行分离传输结果、目标终态和失败封套，保留原记录。实现须让独立 readback 合法引用目标 root，并保持成功封套的严格验收。现有 root 唯一性检查见 `S/a4_action_gate_v7.py:56`。 |
| B5 · watchdog、握手与回收 | **仍 BLOCK** | 有界三分支握手和回包丢失登记 UNKNOWN 已写清。实际 hard deadline 和整个进程树的回收仍有缺口。 |

## B5 的具体阻断

1. **外层 watchdog 晚于原批准时限。** V2 第 13 行是 `timeout -k 5 <remote_hard>`。TERM 到相对 `remote_hard` 才发送，KILL 再晚 5 秒。origin 在前置检查前取得，timeout 却在检查后才启动，因此上界还要加上检查耗时。现有 `S/a4_action_wire_v3.py:29` 区分 `remote_term = remote_hard - 5`，`S/a4_action_runner_v7.py:84` 用的是 term 时限。设计须从同一个 origin 算剩余预算，并把 TERM、KILL 和回收都计入硬上限。
2. **child_hard 只杀 stage PID。** V2 第 16 行没有保证回收 spawn worker。强杀 stage 会跳过 `bounded_call` 的 finally，监督进程写 `CHILD_HARD_KILLED` 后退出也不能保证外层 timeout 继续追踪孤儿。反过来，外层硬杀监督进程时可能来不及写终态和 result，设计尚缺 readback 的收敛路径。需覆盖完整任务进程树并认证存活状态，特别是「stage 已死、spawn worker 仍活」的场景。

## 新阻断 · stage v7 接入 B

V2 第 66 行的「只更换 training run 的版本」无法沿现有入口接通诊断版：

- `S/a4_remote_stage_v6.py:131` 从 calibration v4 导入 worker，`S/formal_calibration_run_v4.py:18` 仍绑定 v5。
- `S/formal_training_boundary_v5.py:18` 和第 62 行要求训练代码键集合精确等于旧 `TRAINING_FILES`。B 的 `formal_training_run_v6.py:28` 要求认证 v6、s6 v3、v5 和 s6 v2 四个文件。B worker 在第 14 行复用 v5 loader 和 acceptance，不能移除 v5，也不能改写 scope/request 来绕过数据授权。
- `S/a4_remote_stage_v6.py:108` 要求当前 request、已验收 codec producer 和 codec provenance 的训练代码集合完全相等。即使 dispatch 和 boundary 修好，增加诊断模块仍会触发前驱拒绝。

设计需说明最小的版本化改动，分别覆盖 worker dispatch、代码授权集合及 codec producer/consumer 的兼容核验，继续保留真实 loader、supervisor 和 A4 gate。

## Non-blocking

- V2 第 49 行应明确 etime 和账号归属的数据来源，以及如何排除带 task 根参数的 readback 自身。
- V2 第 62 行应区分 training 目录存在、三件产物完整和成功验收。部分产物不能触发成功推断。

本次只做本地只读复审及本记录归档。真实 policy SHA-256 为 `3906a2b9139df5087bcfedb8b5f81a04d422ea17edede6e4d21a3e05c9364bf7`。hold 保持有效，U 未冻结。
