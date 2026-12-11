# 首批 8 个 D0 全量提取：T7 共存执行请求草案 v1

状态：`LOCAL_CONSTRAINT_DRAFT / NOT_A_RUNTIME_BUNDLE / NOT_APPROVED / DO_NOT_EXECUTE`。
本文件固定 T7 共存规则和未来验收项，不是可执行请求。真实时钟、当时最新账本、完整
runtime bundle、上传清单、具体 policy 条目和最终请求尚未生成，Claude PASS 前也不得初始化
新批次条目。

## 1. 规划范围（尚未授权）

当前首批规划只含 8 个 D0，四城各 2 个：

1. `2021.05.14.16.27.17_veh-35`；
2. `2021.05.17.16.59.41_veh-30`；
3. `2021.08.18.18.46.28_veh-40`；
4. `2021.08.18.19.08.11_veh-40`；
5. `2021.08.23.14.02.02_veh-42`；
6. `2021.09.13.21.07.09_veh-45`；
7. `2021.09.24.06.28.45_veh-51`；
8. `2021.09.28.08.23.59_veh-50`。

本地规划值为：物理读 `5,808,724,062 B`、active wall `1,142 s`、每父日志 gate+parent
极端串行上界合计 `23,040 s`。这些是规划值，不是保证。历史首个 D0
`2021.05.14.00.01.18_veh-30` 继续 deferred；calib04 继续锁定。

未来固定 gate 为 `update_execution_policy_gate_v9.py`，SHA
`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae`；runner 仍为已复审的
`scaleout_batch_runner_v2.py`，SHA
`e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f`。v9 仅扩展 approval
的 T7 共存分支，v8 的动作顺序、授权开关、门槛、一次性尝试和结果状态机不变。

## 2. 共存与占用语义

approval JSON 使用 `skillformer_scaleout_batch_user_approval_v2_t7_coexistence`：

- `other_mainline_server_action_running_user_confirmed=false` 时沿用旧规则；两个 T7 共存证据字段
  必须为 `null`；control-upload 的静默窗仍至少 20 分钟，batch-extract 仍至少 60 分钟。
- 该字段为 `true` 时，只允许已经运行的 T7。必须逐字携带用户决定：

  > 我决定接受 SkillFormer 的 CPU 提取和时钟测量与另一主线 T7 重叠，并接受这些代价：T7 运行期的吞吐读数会被污染，内存争用无法排除。

  并绑定另一主线回复 SHA
  `a70a32f1bb99aedfbf26bf891551d74d59b68e9387f410bd078474a507ad0b5c`。

占用表示：用户在释放判断前不给另一主线新的批准行；既有 T7 继续运行且可能自行开始训练。
T7 之外出现任何新的另一主线动作，须重新向用户确认。用户接受 T7 吞吐数据被污染和内存
争用无法排除；物理读、I/O、load、内存、输出、rchar、超时等本线门槛均不因此改变。
不得读取 T7 的 `terminal.json`、`ps` 或 T7 目录中的任何文件。

## 3. 三个 SSH 禁入时刻

control-upload 和每个父日志的 worker SSH 均不得覆盖或跨越下列 Asia/Shanghai 时刻：

- `2026-11-01 20:30:00`；
- `2026-11-01 22:30:00`；
- `2026-11-02 09:00:00`。

当前 driver 没有在这些时刻自动暂停再续跑的逻辑。因此未来可执行请求必须把**整个批准运行窗**
放在相邻禁入时刻之间，并按 `23,040 s` 极端上界证明硬截止早于下一个禁入时刻；不能只靠
`1,142 s` 中央估算。如果做不到，就必须拆批并重新出请求，不能放宽或口头假定会提前结束。
最终报告必须逐项给出 control-upload 及每个父日志 SSH 的开始/结束时间和整批起止时间，由
用户转告另一主线。

## 4. `CUDA_VISIBLE_DEVICES=` 的逐父日志验收

另一主线回复把空 CUDA 可见集列为硬要求。现有两层命令的实际结构必须如实区分：

1. 本机 `worker_argv.json` 是外层 `ssh.exe → formal_scaleout_remote_worker_v12.py` 的 argv，
   它本身**不直接包含** `CUDA_VISIBLE_DEVICES=`；不得虚称包含。
2. `worker_argv.json` 必须逐条绑定 plan 中同一个父日志、attempt、固定路径和 SHA 的
   `worker_request.json`。
3. 该固定 request 的 `extraction_argv` 必须在 `/usr/bin/env -i` 之后、Python/提取器之前
   **恰好包含一次**字符串 token `CUDA_VISIBLE_DEVICES=`；缺失、重复或值非空均验收失败。
4. 固定 SHA 的 `formal_scaleout_remote_worker_v12` 必须先验证 request SHA，并把
   `extraction_argv` 与其固定 `expected_extraction_argv` 逐项相等比较后才允许 Popen。

最终验收应逐父日志输出 `worker_argv → worker_request(path,SHA) → extraction_argv token count/value`
四列结论；任何一条失败即整批不登记 PASS。该绑定链是对用户“逐条核对 worker_argv”要求的
真实实现位置说明，不把内层字段冒充外层文件。

## 5. 失败、释放和后续条件

未来仍按一条用户批准覆盖同批 control-upload 与 batch-extract：上传验收 PASS 后才能直接提取；
上传失败就停止。任何父日志失败、断线、状态不明、门槛超限或时间窗不满足，都不重试、不
清理、不自动连接，并继续占用，等待用户决定。只有既定释放检查通过且用户收到报告后，才由
用户决定恢复另一主线批准行。

本草案不授权服务器连接、上传、提取、时钟测量、GPU、K、A4、calib04 或训练。

