# 设计 V1：服务器任务改为“脱离式 launch + 只读 readback”

日期：2026-11-06
设计者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic；会话不是 fresh。

## 用户原文

> 我发现我们做这个服务器动作的时候总是需要保持SSH连接，这样子太依赖网络状态了。另一主线那边都是直接把进程launch到服务器上面，然后过一段时间再批准读取状态，这样子就不要求电脑一直保持VPN开启等条件。

背景：raw 任务 `a4_raw_task_20261106_v1`（ATTEMPT1）19:20:32 open 之后，用户 22:00 前必须离开，路上网络必然中断。现在的链路在整个任务期间都要保持一个 SSH 连接，连接一断，runner 就判为失败，即使远端训练还在继续，回传封套也会丢失。

## 目标

本地只在两次短动作的几秒内需要联网；训练本身和本地网络状态完全无关。所有门禁、证据和验收标准保持现有强度不变。

## 动作

**A. task-launch（取代现有 task 的“同步等待”部分）**

1. 前置检查与现在的 task 完全相同：前驱、静态包 PASS、R1、静默窗口、时钟、cap、限额、批准，全部照现有规则检查。
2. 远端在 task 根目录写入 task 文件；做 startup GPU 检查（写入 `gpu_checks/startup.json`）；检查不通过就直接退出，返回 exit 3，与现在一样。
3. 检查通过后，用 `setsid` 启动一个**脱离式监督进程**，stdin/stdout/stderr 都重定向到 task 根目录下的文件，不再经过 SSH。这个进程负责：
   - 运行现有的 `a4_remote_stage_v6`，计时起点、GNU timeout 硬上限、进程组 killpg 的规则都与 remote v6 的 run_task 一致；
   - 子进程结束后，按 remote v6 现有的逻辑生成结果封套（白名单 stderr、产物 SHA、GPU 观测），先写入 `result.json.tmp`，再 rename 成 `result.json`，保证写入是原子的；
   - 维护 `state.json`，内容为 `LAUNCHED`、`RUNNING`，或终态 `COMPLETE` / `FAILED` / `GPU_INSUFFICIENT`，并记录 pgid、启动和结束时间、各自的 exit 码。
4. launch 动作在脱离式进程启动、`state.json` 变为 `RUNNING` 之后立刻返回。回传内容包括 pgid、启动时间、startup 观测、state 的 SHA。本地登记为 `LAUNCHED`，到这一步不算 PASS。

**B. task-readback（新增，只读，可以多次，每次都要用户批准）**

1. 只读取该 task 根目录下的白名单文件：`state.json`、`result.json`、`gpu_checks/*.json`、`stdout.bin`、`stderr.bin`，以及 `training/` 下的三件产物。不写任何文件，不发信号，不修改任何东西。
2. 状态未到终态：返回 `RUNNING` 和当前 state，本地不改变条目结果。
3. 已到终态：回传 result 和产物。本地使用现有 runner 的 `validate_result` 和 record-result 逻辑验收，标准与同步模式**完全相同**：completion 状态、SHA 链、stderr 白名单、cap 一致性、两侧时间。条目结果登记为对应的终态。
4. readback 有自己的回传上限和时限；任务产物的上限沿用该 task plan 中的 `return_bytes`。

**C. 收养已断线的同步任务（用于今晚的 raw）**

如果一个同步 task 条目的 runner 是因为 SSH 失败（exit 255 或传输错误）而返回，并且已被登记为 `FAILED_NO_RETRY`，就允许新建一个 readback 条目来收养它：
- 只读这个 task 根目录。没有 `result.json` 时，在本地按 remote v6 的规则，用回读到的 `stdout.bin`、`stderr.bin`、`gpu_checks` 和三件产物重新构建验收材料；验收标准不变。
- 验收通过后，登记为 `RECOVERED_BY_READBACK`，记录中保留原来的失败条目和原因。
- 远端子进程如果仍在运行，就返回 `RUNNING`，不做任何干预。

## 不变的约束

- 每个 task 条目只 launch 一次；不轮询，不抢占；共卡规则（R1–R6）不变。
- 用户的静默担保要覆盖从 launch 开始到远端硬上限为止的整段时间，因为在这段时间里，本账号确实有进程占着 GPU。
- 每一次 launch、每一次 readback，都要用户单独批准；不能自动连续 readback。
- 远端只写本线工作根目录下自己的 task 根，不碰另一主线的任何东西。

## 审查与测试要求

- 设计先交 fresh Codex 审查；实现属于第 2 级，交 Claude 复审，并在 policy 副本上走通真实入口。
- 在 WSL 上做真实 `setsid` 测试：launch 返回之后，父 SSH（用模拟的方式）断开，训练子进程（合成）仍继续运行；`result.json` 原子写入；超时会触发 killpg；readback 依次看到 `RUNNING`、再看到终态。
- 收养路径的测试：用合成方式构造“runner 已失败、远端产物完整”的现场，readback 验收结果必须与同步模式逐项一致；如果篡改任何一项产物，必须拒绝。
