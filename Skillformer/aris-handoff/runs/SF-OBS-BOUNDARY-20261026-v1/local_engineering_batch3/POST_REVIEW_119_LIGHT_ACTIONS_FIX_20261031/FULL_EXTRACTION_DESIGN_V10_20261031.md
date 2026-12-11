# D0/V0 与 A 输入全量提取设计 v10（复审 119 后，不可执行）

状态：`DOCUMENT_ONLY / NOT_AN_EXECUTION_REQUEST / PENDING_CROSS_FAMILY_REVIEW`。

本稿只改设计 v9 中受复审 119 影响的部分。v9 其余内容（截止线、启动授权、冷却、远端进程结束、校准顺序）不变，也继续继承 v8。

## 1. 工具版本（替代 v9 第 1 节）

| 用途 | 版本 |
|---|---|
| 本机 driver | `formal_scaleout_driver_v11.py`（未改） |
| 远端 worker | `formal_scaleout_remote_worker_v11.py` |
| 进程监督 | `proc_io_supervisor_v7.py`（未改） |
| 新父日志回执 | `formal_parent_receipt_v3.py`（未改） |
| 首个 D0 导入 | `formal_parent_receipt_v2.py`，不重跑提取 |
| 批次生成 | `formal_scaleout_batch_builder_v2.py` |
| 时钟测量 | `server_clock_measure_v2.py`（未改） |
| 轻量动作 | `update_execution_policy_gate_v7.py`、`scaleout_light_runner_v2.py`、`scaleout_handshake_probe_v2.py` |

driver 没有 import worker，只按 plan 里的路径和 SHA 引用，所以 worker 升级不需要改 driver。

## 2. 批次目录

批次的文件结构是 `WORK/runs/<batch_id>/<parent>`。上传清单只放 `WORK/requests/<batch_id>/<parent>/` 下的三个控制文件，不创建 `runs/<batch_id>`。

这个目录由 worker 创建：门禁和磁盘检查通过之后，创建 attempt 之前。第一个父日志创建它（mode 700，不递归），后面的父日志复用它。它是符号链接或非目录时拒绝，此时不创建 attempt。`WORK/runs` 必须已存在，服务器上已有地图复查留下的这个目录。

## 3. 轻量动作

记录目录只有一个常量，gate 和 runner 使用同一目录，不再有 `--record-root` 参数。

上传动作共用一个 780 秒的单调预算，每步的超时取“本步上限”和“剩余预算”中的较小者；剩余不足 30 秒就不再发起连接。

20 分钟窗口的算法：

| 项 | 秒 |
|---|---:|
| 本机最坏：预算 780 + 传输层两次杀进程等待 60 | 840 |
| 远端最坏：预算内最晚启动 750 + 远端脚本 `timeout -k 5 180` 的 185 | 935 |
| 窗口 | 1200 |
| 留给用户确认到 runner 启动的时间 | 不少于 265 |

scp 被杀后，远端 scp 没有单独的 `timeout`，靠连接断开退出。这一点没有实测。

## 4. 控制 policy 的含义

builder 生成的 `control_policy.json` 保留模板的 `formal_data_extraction.authorized`，真实提取入口不检查 `candidate_status`。这是可执行的控制语义，标签只是标注。真正挡住未批准执行的是 driver 的批次门禁和用户批准。后续批次请求必须把它们当作拟批准材料，只在批准后上传。

## 5. 隔离核对的范围

- 本轮复审包加入了脱敏后的 transport 和 `formal_data_supervisor_v3.py`。
- 另一主线的 launch 工具不在本项目内，仍未提供，判定规则未核对。
- SSH 登录 shell 的启动文件（同账号的 `~/.bashrc` 等）未核对。这三个轻量动作的命令文本不含另一主线路径，但这不能证明启动文件和子进程都不引用它。这些动作都很短。批量提取本来就要打开另一主线树下的 DB，所以需要用户确认窗口。
