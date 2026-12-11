# 共卡启动规则设计 V1（替代“GPU 完全空闲”启动门槛）

日期：2026-11-06
合同：`SF-OBS-BOUNDARY-20261026-v1`；预注册 `d9d617a7…`
设计者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic；会话不是 fresh。

## 用户决定（原文）

在 codec-1 第一次任务因 GPU 忙而停止（`a4_codec1_task_20261106_v1` ATTEMPT1，`GPU_BUSY_DO_NOT_START`，没有产物）之后，用户说：

> 实际上，因为是实验室公用的GPU，所以不太可能出现空卡的情况的，我们要等GPU空闲的话几乎不可能等到，要么就是共卡训练。

随后，对“是否改为共卡训练”这个问题，用户选择：

> Yes, design it

该决定取代 2026-10-28 用户决定 A8 第 2 项（`lab_resources.startup_idle_gate`：显存 < 1024 MiB，且没有其他计算进程）。预注册 `formal_compute_job_time_storage_retry_limits` 仍为 `PLANNED_PENDING_USER_AUTHORIZATION`，其 pending 中仍包含“user confirmation of proposed idle-memory threshold”。因此，本次改动没有触碰任何已冻结的条目。

## 对科学结论的影响

共卡只影响运行速度，不改变计算内容：数据、模型、优化器、seed、fp32 和选择规则都不变。U 按“更新步数–V0 ADE”的规则选取，不涉及墙钟时间。受影响的只有吞吐测量和全网格天数估计，这两项须注明“在共卡条件下测得”；`shared_resource_timing=true` 已有登记。

## 规则

**R1 底线（每个动作都由用户确认）。** 在本线进程占用 GPU 的整个窗口内，另一主线既不能有 GPU 任务在运行，也不能有等卡后自动启动的等待器在挂起（如 T7、T8 那类）。原因是：另一主线的工具一旦发现同账号有进程在用 GPU，就会让它的整组任务停止。批准 JSON 新增字段 `other_mainline_gpu_job_or_waiter_running_user_confirmed`，取值必须为 false，否则 gate 拒绝 open。这一条不能用显存数值来推断。

**R2 启动时的容量检查（取代空闲检查）。**
- 只读查询 `nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu --format=csv,noheader,nounits` 和 `--query-compute-apps=pid`。后者只统计进程个数，不查询进程的命令行、路径或属主。
- 必须恰好 1 张 GPU。
- 满足 `memory.total − memory.used ≥ cap + 2048 MiB` 才能启动。其中 cap 是本任务的显存上限，2048 MiB 用来容纳 CUDA context 和其他用户显存的小幅波动。
- 不满足时：退出码 3，状态 `INSUFFICIENT_GPU_MEMORY_DO_NOT_START`。不轮询，不重试。
- 启动时查到的 used、total、utilization 和进程个数，原样写入 provenance，作为披露信息。
- 查询失败、输出格式异常或数值未知，一律按不满足处理。

**R3 本进程显存上限。** worker 初始化 CUDA 之后、分配任何张量之前，调用 `torch.cuda.set_per_process_memory_fraction(cap / total, 0)`。训练结束时，把 `torch.cuda.max_memory_allocated` 和 `max_memory_reserved` 写入 provenance。

**R4 载入数据后复查。** 原 worker 在载入数据后会做一次空闲复查，现在改为用同一条 R2 规则复查。

**R5 OOM 和其他失败。** 一律 fail-closed，记为 `FAILED_NO_RETRY`，保留现场。按 `running_resource_rule`，不能只凭 OOM 就断定是资源争用。预注册允许基础设施故障重试 1 次，但重试需要用户单独批准。不驱逐别人的进程，不抢占（`do_not_evict_others`）。

**R6 显存上限的取值。**
- codec-1：`cap = 4096 MiB`。codec 是 hidden 128 的 MLP，batch 128，输出 30×2，预计峰值远低于 1 GiB。4 GiB 已经留足余量，同时不会占用太多别人的显存。
- raw 和 output_only：到第二阶段准备时再定。依据是 codec-1 实测的峰值、native 模型的参数量和 batch 32，并由用户确认。

## 版本化（旧文件全部保留）

1. `formal_training_run_v5.py`：用容量检查加显存上限，替换 v4 的 `gpu_idle_check`（启动前检查和载入后复查都替换），其余逐字节不变，附 diff。
2. `a4_remote_stage_v5.py`：更新 REVIEWED 闭包；退出码 3 对应 `INSUFFICIENT_GPU_MEMORY_DO_NOT_START`；cap 从 plan 中读取。
3. `formal_a4_calibration_plan_gate_v3.py`：将 EXECUTION 常量改为 `gpu_start_rule="shared_capacity_v1"`、`gpu_free_margin_mib=2048`；每个 stage 的 limits 增加 `gpu_memory_cap_mib`，codec-1 为 4096；其余校验与 v2 相同。
4. A4 动作链 v3：gate 校验 R1 新字段；remote 和 runner 识别新的 BUSY 状态；task 的前驱改为新的上传包。
5. G1 第一阶段 plan 重新生成。四个 SHA、K、U 规则、H 和限额都不变，只按新 schema 增加 cap。随后重新生成 request、spec 和上传包（新条目 `a4_codec1_bundle_20261106_v4`；包内所有路径一律使用 `_v4`，并用全文检索确认）。

## 登记与审查

- 本设计文本：先由 fresh Codex 做决定文本审查，再登记到 AMENDMENT 和 tracker。真实 policy 中的 `lab_resources.startup_idle_gate` 改动，要附上用户原文和快照，在登记时一并完成。
- 工具：属于第 2 级，由 Claude 做交付复审，并在 policy 副本上用真实入口走到 SSH Popen。
- 上传和任务：属于第 3 级，用户分别批准，每次都要确认 R1。
