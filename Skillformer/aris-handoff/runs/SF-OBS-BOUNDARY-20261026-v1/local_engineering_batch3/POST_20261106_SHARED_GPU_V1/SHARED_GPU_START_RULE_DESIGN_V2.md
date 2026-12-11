# 共卡启动规则设计 V2

日期：2026-11-06
合同：`SF-OBS-BOUNDARY-20261026-v1`；预注册：`d9d617a7…`
设计者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic；会话不是 fresh。
本版取代 V1（`e0f35923…`），V1 保留不删。本版回应 `FRESH_CODEX_SHARED_GPU_DESIGN_REVIEW_V1.md`（`5c8e472c…`，BLOCK：B1、B2）。

## 授权来源（区分设计意向与本轮执行授权）

用户原文按时间顺序如下：

1. codec-1 ATTEMPT1 因 GPU 忙而停止之后：“实际上，因为是实验室公用的GPU，所以不太可能出现空卡的情况的，我们要等GPU空闲的话几乎不可能等到，要么就是共卡训练。”
2. 问到是否改为共卡时，用户选择：“Yes, design it”。这是**设计意向**。
3. “我可以保证我们这边在训练的时候另一主线不会有任何动作，所以我们共卡可以尽可能的占用多一些资源”。
4. 用户转交派发时附言：“请按派发执行（只做本地）”。这是**本轮的执行授权**：只限本地工作，以及派发第 2 步中，在 fresh 复审 PASS 之后修改真实 policy 里唯一的 `lab_resources.startup_idle_gate` 字段。

2026-10-28 用户决定 A8 第 2 项（显存 < 1024 MiB 且没有其他计算进程）在登记之前继续有效。登记时须写明它由上面第 1–4 条取代，并保存快照。预注册中 `formal_compute_job_time_storage_retry_limits` 目前仍是 PLANNED，没有冻结。

**关于第 3 条“尽可能占用多一些资源”：** 我仍把上限定在“需要量加余量”，理由有两条。第一，batch 大小已在预注册中固定，显存给得再多也不会更快。第二，上限越大，启动所需的空闲显存门槛就越高，反而更难上卡。真正能让工期变短的，是网格阶段并行跑多个任务；这需要修改 MAX_PARALLEL_RUNS，留到 A4 有实测数据之后再由用户决定。

## 科学影响（按审查非阻断意见 5 修正）

如果任务完整跑完，共卡不改变数据、目标、seed、更新步数和选择规则，也就是说结论的计算内容不变。但在固定的墙钟预算下，资源争用可能导致超时，或者校准没有跑完。出现这种情况时，保留失败记录，并停止相应的选择，不能把不完整的曲线当作完整证据。吞吐和全网格天数都要注明是“共卡条件下测得”。

## 规则（R1–R6 的语义与 V1 相同；以下补充实现落点）

- **R1：** 批准 JSON 中的 `other_mainline_gpu_job_or_waiter_running_user_confirmed` 必须是 JSON 布尔值 `false`。缺失、`null`、字符串或 `true` 一律拒绝。原有的 quiet 时长和授权时长检查照旧执行。这个字段记录的是用户对整个窗口的承诺，不是测量出来的事实。
- **R2：** 判断条件为 `free = total − used ≥ cap + 2048 MiB`，只允许单卡；任何一项未知都按“不满足”处理；不轮询，也不抢占。
- **R3：** 上限设为 cap / total。codec-1 的 cap 为 4096 MiB，这是工程上限，不是实测值。
- **R4：** 数据载入后，用同一条规则再查一次。
- **R5：** OOM 记为 `FAILED_NO_RETRY`，不生成可被接受的 completion，也不自动重试。
- **R6：** native 两臂的 cap 在第二阶段由用户确认。

## B1：调用链与 cap 的传递（具体落点）

**现有调用链：** `a4_remote_stage_v4` → `formal_calibration_run_v3`（从 `formal_training_run_v4` 导入 `training_worker`）→ `bounded_call`；`formal_training_boundary_v4.TRAINING_FILES` 固定为 v4。

**新调用链：** 新建以下版本，旧文件全部保留；每个新文件都附上与上一版的逐行 diff，除下面列出的改动外，其余逐字节相同。

| 新文件 | 唯一改动 |
|---|---|
| `formal_training_run_v5.py` | 删去 `gpu_idle_check`，新增 `gpu_capacity_check(cap_mib, phase)`，见 B2。`training_worker` 中原来调用空闲检查的位置（数据载入之后）改为 `gpu_capacity_check(cap, "post_load")`；检查通过后，立即执行 `torch.cuda.set_per_process_memory_fraction(cap/total, 0)`，然后才允许 `torch.device` 上发生任何 CUDA 分配（`train_codec` 或 `train_s6` 首次 `.to(device)` 之前）。provenance 新增 `gpu_checks`、`gpu_memory_cap_mib`、`peak_allocated_bytes`、`peak_reserved_bytes` 四个字段，原有的 `gpu_startup` 字段改为 `gpu_checks.post_load`。 |
| `formal_training_boundary_v5.py` | `TRAINING_FILES` 改为 v5 两个文件，其余三个文件不变。新增校验：device 为 `cuda:0` 时，`request.limits` 的字段必须恰好是 `{seconds, output_bytes, gpu_memory_cap_mib}`；cap 为 int 且满足 256 ≤ cap ≤ 32768；`auth.limits` 也须包含相同的 cap。device 为 cpu 时，不允许出现 cap 字段。 |
| `formal_calibration_run_v4.py` | 改为导入 boundary v5 和 run v5；`CALIBRATION_FILE` 相应更新；gate 逻辑不变。 |
| `formal_a4_calibration_plan_gate_v3.py` | 使用自己的 `_stage_limits`：每个 stage 的 limits 必须恰好是 `{seconds, output_bytes, gpu_memory_cap_mib}`，codec-1 的 cap 必须等于 4096。EXECUTION 常量改为 `gpu_start_rule="shared_capacity_v1"`、`gpu_free_margin_mib=2048`，删去原有的 idle 两项。`check_request` 中 request limits 必须与 stage limits 完全相等（包含 cap）。其余校验逐项沿用 v2。 |
| `a4_remote_stage_v5.py` | REVIEWED 闭包换成上述新文件；导入 calibration v4 和 plan gate v3；启动检查调用 `gpu_capacity_check(cap, "startup")`，cap 取自已验证的 request limits；返回格式见 B2。 |
| A4 动作链 v3（common、gate、runner、remote、wire 如有改动也要升版） | common：request 和投影授权的 limits 必须包含 cap，且与 plan 一致；gate：执行 R1 的严格布尔检查；remote 和 runner：按 B2 接受扩展后的终态 schema。 |

**cap 必须在以下五处保持一致：** plan stage limits → training request limits → 投影授权 limits → stage v5 启动检查 → worker（`scope["request"]["limits"]`）。任何一层缺失、类型错误或数值不一致，都要拒绝。

## B2：GPU 证据贯穿成功和拒绝两条路径

**观测记录**（`gpu_capacity_check` 的返回值和异常载荷共用一个固定 schema `skillformer_gpu_capacity_observation_v1`）：
`phase`（`startup` 或 `post_load`）、`checked_at_utc`、`gpu_count`、`memory_used_mib`、`memory_total_mib`、`utilization_gpu_pct`、`compute_process_count`、`free_mib`、`cap_mib`、`required_free_mib`、`decision`（`PASS`、`INSUFFICIENT` 或 `UNKNOWN`）、`reason`、`unknown_fields`（列表）。查询失败的量记为 null，并在 `reason` 中写明原因，不得填 0。

**落盘位置：**
- startup：stage v5 在调用 worker 之前，把观测记录独占写入任务根目录 `gpu_checks/startup.json`。
- post_load：worker 把观测记录独占写入 `gpu_checks/post_load.json`；只要做过检查就写，无论结果是 PASS 还是拒绝。
- 这两个文件都写在 `training/` 目录之外。`training/` 仍只在成功时创建，这样不会破坏原有“提交物最后写入”的语义。

**终态：**

| 情况 | stage 退出码 / stdout | 远端信封状态 | 回传内容 |
|---|---|---|---|
| startup 显存不足或检查结果未知 | 3，`{"status":"INSUFFICIENT_GPU_MEMORY_DO_NOT_START","phase":"startup","retry":false,"observation":{...}}` | `GPU_INSUFFICIENT_DO_NOT_START` | startup 观测记录 |
| post_load 显存不足或检查结果未知 | 3，结构同上，`phase` 为 `post_load` | `GPU_INSUFFICIENT_DO_NOT_START` | 两份观测记录 |
| OOM 或其他训练失败 | 2 | `FAILED_NO_RETRY` | 已存在的观测记录；不生成 completion |
| 成功 | 0 | `TASK_COMPLETE` | 三件产物；provenance 内含两份观测记录、cap 和峰值 |

remote v3 和 runner v3 对上面每种 stdout 和信封都做**精确的字段集合**校验，并逐项核对回传观测文件的 SHA。worker 与 stage 之间沿用 `bounded_call` 原有的通道：worker 在 post_load 拒绝时抛出 `GpuCapacityError`，stage 以 `gpu_checks/post_load.json` 的内容为准，不解析异常文本。

## 测试（全部在本地完成，无需服务器和真实 GPU）

1. 用**真实的新入口**加合成依赖（假 torch 和假 nvidia-smi 放在合成依赖根目录中，spawn 出来的子进程也会用到它们），从 stage v5 走到 bounded child，执行完整的 codec-1 worker 路径，并证明：
   - 实际调用的是 run v5；
   - `set_per_process_memory_fraction(4096/total)` 在第一次 CUDA 分配之前被调用（记录调用顺序）；
   - R4 已执行；
   - provenance 中包含两份观测记录和峰值。
2. 以下情况在各自那一层被拒绝：cap 缺失、类型错误，以及 plan、request、auth 三处数值不一致。
3. startup 不足、startup 查询异常、post_load 不足：返回规定的终态，观测文件已落盘并被回传，未知项为 null 且附带原因。
4. 假 torch 抛出 OOM：结果为 `FAILED_NO_RETRY`，没有 completion，也没有重试。
5. R1 字段为 `true`、缺失或 `"false"`（字符串）时，gate 拒绝 open。
6. 原有测试套件全部回归通过；在 policy 副本上，upload 和 task 都能走到注入的 SSH Popen；真实 policy 保持不变（第 2 步改动的那一项除外）。

## 登记

本设计先交 fresh Codex 复审，PASS 之后再做以下几件事：登记 AMENDMENT 和 tracker；修改真实 policy 中 `lab_resources.startup_idle_gate` 那一项（附快照和上面第 1–4 条原文，并做机械 diff）；然后开始实现。工具实现交 Claude 做交付复审。服务器动作需要用户逐项批准。
