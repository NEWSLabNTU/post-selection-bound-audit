# 设计 V2：脱离式 launch 与只读 readback

日期：2026-11-06（晚）
作者：Claude Opus 5.5，Anthropic；会话不是 fresh。
本版取代 V1（`53ea523f…`，原件保留），回应 `FRESH_CODEX_DETACHED_LAUNCH_DESIGN_REVIEW_V1.md`（`baa4d1fe…`，BLOCK B1–B5）。

用户原文（V1 已收录）：“…另一主线那边都是直接把进程launch到服务器上面，然后过一段时间再批准读取状态…”；“现在马上安排，别明天了”。

## 1. 远端进程结构（回应 B2、B5）

launch 动作通过一次 SSH 执行：远端先完成现有的前置校验，即包和 task 文件的 SHA、根目录、cutoff，与 remote v7 相同；然后执行

`setsid /usr/bin/timeout -k 5 <remote_hard> <REMOTE_PYTHON> -I -B <bundle>/a4_detached_supervisor_v1.py <task_root> <config_sha> <origin>`

- **setsid** 创建新会话。`timeout` 是会话内这个进程组的组长。按 GNU timeout 的默认行为，超时时它对整个进程组发送 TERM，5 秒后发送 KILL，作用范围覆盖监督进程、stage 进程和 stage 派生出的 spawn worker。这是**独立的外层看门狗**，与 SSH 无关。
- **监督进程**（新文件）以普通子进程方式运行 stage v6，**不另建 session**，所以 stage 留在 timeout 的进程组内。监督进程自己负责 child_hard：到时对 stage 进程执行 kill 并回收。各层时限严格递增：stage 内层 deadline（origin+T）< 监督进程 child_hard < timeout 的 remote_hard。三层的取值沿用 wire v3 的 `timeouts()`，origin 是 launch 时 bootstrap 取得的同一个单调时钟值。
- **startup GPU 检查只由 stage v6 执行**（`gpu_checks/startup.json` 也由它写入）。launch 和监督进程都不预先创建 `gpu_checks`。
- **状态文件** `state.json`：只由监督进程写入，每次都先写临时文件再 rename，并带上 `seq`（单调递增）和 `written_at_utc`。状态取值：`STARTING` → `RUNNING`（在 startup.json 判定 PASS 之后）→ 终态（`COMPLETE` / `FAILED` / `GPU_INSUFFICIENT` / `CHILD_HARD_KILLED`）。写终态之前，先原子写入 `result.json`；终态记录中带有 result 的 SHA。逐步日志（如 progress）只用于临时观察，不作为证据。

## 2. launch 握手（回应 B5）

- launch 在 SSH 会话内等待以下三种情况之一，最多等 `handshake_seconds`（本次取 300 s，计入批准窗口）：
  1. `state.json` 变为 RUNNING，且 startup.json 判定为 PASS；
  2. 已经到达终态（例如 exit 3 显存不足，或启动阶段就失败）；
  3. 握手超时。
- 对应的本地登记：
  1. → `LAUNCHED`
  2. → 直接登记该终态。GPU 不足时与现有 exit 3 语义相同，观测文件回传。
  3. → `LAUNCH_UNKNOWN`
- 如果 SSH 回包丢失，本地同样登记为 `LAUNCH_UNKNOWN`。不能把缺失或过期的 state 当作“确定在运行”。

## 3. 在途互斥（回应 B3）

- gate 新增一个**远端占用**字段 `remote_occupancy`，取值为 `LAUNCHED` / `LAUNCH_UNKNOWN` / `RUNNING_BY_READBACK` / `RELEASED`，与传输层的 open/close 状态分开管理。launch 动作 close 之后，传输层上锁；只要 `remote_occupancy ≠ RELEASED`，**该条目就算作冲突**：common 的 conflict 检查必须把它计入，不能 open 任何新的 task 或 launch（MAX_PARALLEL=1）。
- **唯一的例外**是针对该条目的只读 readback。
- 只有当 readback 认证到终态，并且认证到“远端已无本任务进程”（见第 5 节）时，`remote_occupancy` 才改为 `RELEASED`。

## 4. readback 的身份与证据（回应 B4）

- readback 是**独立条目**：有自己的 entry、plan、approval、传输记录和 summary，并通过 `target_entry` 和 `target_plan_sha256` 引用目标 task。readback 只要成功读回，本身就记为 exit 0 / `READBACK_PASS`，与目标任务的成败无关。
- 读到的结果写进目标条目新增的 `terminal_by_readback` 段：内容包括 readback summary 的 SHA、认证得到的终态，以及取回的证据 SHA。目标条目原有的 runner 记录和 summary **一字不改**。原来已登记的 `FAILED_NO_RETRY` 也永久保留。
- 证据格式分两种：
  - **成功**（终态 COMPLETE）：使用现有的成功封套语义，包括三件产物、completion 链和 E2 v7 白名单。
  - **失败**：使用独立的 `skillformer_a4_failure_evidence_v1` 结构，原样保存 stderr 字节、长度和 SHA，以及已有的观测文件和 task 文件，不套用成功白名单。
- readback 的回传上限 = 三件产物的原始上限 × 4/3（base64 膨胀）+ 封套余量；时限按批准的传输量计算。两者在 plan 里显式给出。

## 5. 终止认证与旧任务收养（回应 B1）

- readback 用只读方式扫描 `/proc/*/cmdline`，只查看本账号进程，只匹配命令行中包含 **本 task 根路径** 的进程，并记录这些进程的 pid 和 etime。这一步不发送信号，也不读取其他文件。
- 认证终态时**必须同时满足**两条：(a) 存在终态证据；(b) 没有任何进程匹配本 task 根。如果仍有进程匹配，结果为 `RUNNING_BY_READBACK`，占用状态保持不变。
- **脱离式任务：** 终态证据就是 `state.json` 中的终态，加上 SHA 能对上的 `result.json`。
- **旧的同步任务（今晚的 raw）：** 没有 state 和 result 文件。只能依据以下内容认证：
  - 不存在 `training/completion.json`；
  - stderr 的最后一行是 bounded_call 的失败文本；
  - 没有进程匹配本 task 根。
  
  这三条同时成立时，登记为 `FAILED_CONFIRMED_BY_READBACK`。child exit 码、父子进程的起止时间、当时的包核验记录都无法取得，**明确记为 unknown**。如果哪一条不成立，就记为 `UNRESOLVED`，不改动任何状态。
- 旧任务收养时读取的文件和逐文件上限：
  - `stderr.bin`、`stdout.bin`：各 1 MiB；
  - `gpu_checks/startup.json`、`gpu_checks/post_load.json`：各 16 KiB；
  - `task_spec.json`、`task_policy.json`、`training_request.json`：各 64 KiB；
  - `training/`：检查是否存在；如果存在，按成功验收路径处理。

## 6. 不变的约束

每个任务只 launch 一次；不轮询、不抢占；共卡规则 R1–R6 不变。用户的静默担保要覆盖从 launch 开始到 remote_hard 结束的整段时间。每次 launch、每次 readback 都需要用户单独批准，readback 不能自动重复。远端只写本线自己的 task 根目录。诊断版训练（B）通过新的 REVIEWED 闭包接入 stage：新建 stage v7，只更换 training run 的版本；只有用户批准后才用于这次诊断重跑。

## 7. 测试（在 V1 的基础上补充）

- WSL 上的真实测试：用 `setsid` 和 `timeout` 跑一个合成的慢 stage，验证三件事：launch 返回后断开不影响任务；remote_hard 到时整个进程组都被回收；child_hard 先于 remote_hard 触发。
- 握手的三条路径都要测：RUNNING、快速终态、超时。另外测回包丢失，结果应为 LAUNCH_UNKNOWN。
- 互斥：任务处于 LAUNCHED 或 LAUNCH_UNKNOWN 时，open 新 task 应被拒绝；readback 应被允许；只有认证终态加“无进程”后才释放。
- 旧任务收养：用今晚 raw 的现场结构做合成测试，结果应为 FAILED_CONFIRMED，unknown 字段如实写出；如果还有残留进程，结果应为 UNRESOLVED。
- readback 的成功和失败两种证据结构都要测；篡改证据时应被拒绝。
