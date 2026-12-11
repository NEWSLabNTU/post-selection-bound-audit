# 诊断批次部署链设计 V1（2026-11-08 夜，Claude Opus 5.5）

## 依据

- **修订条目：** `AMENDMENT_REQUEST.md` 2026-11-08 条目，第 3 节，以及用户随后的决定：
  - 18 条合成一批：B/L/Q × raw 与 output_only × 种子 1001、1002、1003；
  - 最多 3 条并行，与 CL107 共卡，绝不打断它；
  - 选中候选的 seed 1001 两条运行事先登记为 A4 校准运行。
- **已通过复审的模块：** native v4、trainer v6、recorder v1，见 Codex 第三次复审 PASS（`POST_20261108_RAW_STAB_DIAG_V1/CODEX_REVIEW_ATTEMPT3`）。
- **服务器实测的显存峰值**（RTX 5090，full q，带诊断，已分配/已保留）：
  - B：5,771 / 6,578 MiB；
  - L：5,855 / 6,650 MiB；
  - Q：6,439 / 7,186 MiB。

  Codex 指出诊断中间张量随有效 token 数变化，所以上限要留余量。
- **用户原话：**
  - "现在测的显存只剩11GB不代表到时候是11，到时候可能会更空闲，我们主要是要快点推进"
  - "不能为了赶进度偷工减料"

## 目标与原则

- **一次 launch、一次 readback 跑完 18 条。** 由服务器上的调度器动态决定并发：每次启动新一条之前查一次空闲显存，够就启动，同时最多 3 条；不够就等，等待不算重试。
- **单条运行的路径不变。** 每条运行都走已复审的单任务路径：calibration 闸门 → `training_worker`（`bounded_call`）→ `accept_candidate`。只把训练器换成 v6，加上记录器和诊断变体。
- **链的语义不变。** 一个批次就是一个占用，沿用 hold、K 互斥和单次执行。所有门禁保留：执行前探针、VPN 证据、时钟、复审、审批原文、失败留痕、不重试、不清理、不自动重连。
- **为正式网格留通路。** 这套批次通路设计成也能承载正式网格，届时只需更换 calibration 闸门和计划，不必再改调度与验收。

## 模块改动清单

| 层 | 现有版本 | 新版本 | 改动 |
|---|---|---|---|
| 训练运行 | `formal_training_run_v14` | **v15** | 改用 trainer v6 和 native v4；请求中有 `diagnostic` 块时，创建 `DiagnosticRecorder(output/diagnostics, cap)`，并把变体、`diagnostic_observation=True` 和记录器传进 `train_s6`；`d0` 用装载器对象（自带 `record_ids`）。前缀、失败记录和验收逻辑都不变 |
| 诊断闸门 | `formal_calibration_run_v13` | **`formal_diag_calibration_run_v1`** | 用途为 `A4_stabilization_diagnostic_batch`；只接受第 3.2 节的 B/L/Q（lr 与注意力绑定）、q=full、种子 {1001,1002,1003}、两个主臂、updates=19200、`diagnostic_observation=True`；seed 1001 的运行标记 `a4_designated=True`；K 冻结检查照旧 |
| 计划闸门 | `formal_a4_calibration_plan_gate_v6` | **v7** | 批次计划：恰好 18 条，组合与 run_id 一一对应；共享 bundle 和预注册；每条的显存上限、时间上限，以及整批的并发上限 3 |
| 远端 stage | `a4_remote_stage_v16` | **v17** | 新增 stage `diag_batch`。`batch` 模式是调度器：校验整批规格；每条启动前做 `observe_gpu(cap, "startup")`，空闲不足就每 60 s 再查一次，直到批次截止；以独立进程组启动 `run-one <index>`，最多 3 条并发；进度原子写入 `batch_state.json`，结束写 `batch_result.json`。`run-one` 模式就是现有单条路径，只改闸门、训练运行和记录器 |
| supervisor | `a4_detached_supervisor_v13` | **v14** | 命令改为 stage v17 `diag_batch`；`finish_stage` 改为逐条处理，见下一节 |
| 远端动作 | `a4_action_remote_v7` | **v8** | 识别 `diag_batch` 的 task 与 readback 入口名，回传上限加大 |
| 验收 | `a4_detached_accept_v13`、`training_accept_v8` | **v14 / v9** | 逐条核对回传的证据：完成条目核对 provenance、曲线和日志；失败条目核对失败记录、前缀和诊断；从未启动的条目核对等待或拒绝的证据。整批结论只在全部 18 条都有已认证的终态时才成立 |
| 本地链 | `a4_action_common_v20` / gate / runner | **v23** | 新的 stage 与入口；批次的 `action_seconds`、`output_bytes` 和 `return_bytes` 放宽到批次所需的量；其余规则不变（审批原文、PROC/UNKNOWN/LOG 范围、占用与 reconcile） |
| 执行驱动 | `execute_delegated_action_v12` | **v13** | 绑定新计划；探针放行 CL107（沿用允许名单和用户担保）；其余执行流程不变 |

## supervisor v14 的逐条终态

| 条目情况 | 终态 | 回传内容（不含 checkpoint 和快照） |
|---|---|---|
| 训练完成 | `COMPLETE` | `provenance.json`、`completion.json`、`prefix/prefix_curve.json`、重缩放日志、`diagnostics/steps.jsonl`、`diagnostics/diagnostics.jsonl`、`TRUNCATED.json`（如有） |
| 训练失败（非有限值等） | `FAILED` | `prefix/failure_record.json`、`prefix/prefix_curve.json`（如有）、重缩放日志、诊断文件 |
| 显存始终不足或批次截止，未启动 | `NOT_STARTED_GPU` / `NOT_STARTED_DEADLINE` | 每次显存观测记录 |
| 子进程异常退出，没有已认证的产物 | `UNKNOWN` | stderr 尾部 |

checkpoint（每个约 31 MB）和快照（每个约 90 MB）都留在服务器上，需要时另行批准取回。

## 资源参数（计划中写定，复审核对）

- **每条显存上限：** `gpu_memory_cap_mib` = 8,192。它比 Q 的保留峰值高约 1 GB，用来吸收诊断中间张量的变化。启动条件是空闲不少于上限加原有余量。
- **每条时间上限：** 3 h（v5 实测约 0.17 s/步，19,200 步约 55 min；共卡会变慢，诊断另有开销）。这在预注册 stage-1 规划的 4 h 每任务上限之内。
- **整批时间上限：** 按最坏的串行情况 18 × 3 h 计，再加等待余量，定为 40 h。实际耗时由并发决定。
- **输出：** 每条约 330 MB（checkpoint 31 MB，两个快照约 180 MB，诊断文件约 15 MB，前缀等），整批约 6 GB，在预注册 stage-1 规划的 50 GB 存储之内。
- **回传：** 每条约 12 MB，整批约 220 MB，回传上限定为 320 MiB。
- **线程：** 每条 `OMP_NUM_THREADS=4`，进程优先级 `nice 10`，为 CL107 的数据 worker 留出 CPU。

## A4 复用的登记

开跑之前，计划里写明：

- 选中候选的 seed 1001 raw 与 seed 1001 output_only 作为 A4 校准运行；
- 候选只按修订第 3.4 节的门槛与选择规则选出，不看 head 差值；
- U 按已登记的规则，从这两条的完整前缀确定。

## 测试计划

- **扩展现有 worker 到 acceptance 的测试**（`test_worker_to_acceptance_wsl_v5.py` 的模式）：
  - 调度器在显存不足时等待，不算重试；
  - 并发上限；
  - 单条失败不影响其他条目；
  - 子进程被杀时记为 `UNKNOWN`；
  - 批次截止时未启动的条目记为 `NOT_STARTED_DEADLINE`；
  - 逐条终态与回传上限；
  - 验收要求全部 18 条都有已认证的终态。
- **用真实入口走一遍：** 在策略副本上，用真实 gate、runner、stage 和 supervisor 走到 SSH 边界为止，用小规模合成任务模拟。
- **服务器 sanity：** 正式开跑之前，用同一条链在服务器上跑一个只含 3 条、每条 40 步的小批次（B/L/Q 各一条）。
