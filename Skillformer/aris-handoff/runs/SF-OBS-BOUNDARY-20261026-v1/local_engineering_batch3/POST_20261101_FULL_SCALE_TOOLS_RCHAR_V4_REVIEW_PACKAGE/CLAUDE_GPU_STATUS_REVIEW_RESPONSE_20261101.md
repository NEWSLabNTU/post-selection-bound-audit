总判定：PASS

范围只限 calib08 只读 GPU 状态请求：`gpu_status_readonly_v1.sh`（`f9870102…ab1d`）、`calib08_gpu_status_runner_v1.py`（`d1181d70…ed57`）、`update_calib08_gpu_status_gate_v1.py`（`99d392c1…7a7b`）和请求（`74dd11be…fc2d`）。SHA 都已核对，相符。这是本轮全量工具复审的辅助项，单独成文，因为全量工具那份判定是 BLOCK，而两者互不依赖。

这个 PASS 不批准查询。动作仍要用户单独批准，也不批准 calib08 的上传和提取。

## Blocking：0

## 核对结果

| 要求 | 结论 |
|---|---|
| 只返回汇总 | 成立。唯一的查询是 `--query-gpu=index,name,memory.total,memory.used,memory.free,utilization.gpu,utilization.memory,temperature.gpu,power.draw`。没有 `--query-compute-apps`、`pmon`、`ps`、`lsof`，也不碰 `/proc/<pid>` |
| 不写服务器 | 成立。脚本只有读取和 `printf`，没有重定向到文件；经 stdin 送入，服务器上不留脚本 |
| 四项预检 | 成立。load1、MemAvailable、I/O some、I/O full 的门槛与现有硬门槛相同，`set -eu` 下不满足就在 `nvidia-smi` 之前退出 |
| 独立受控 | 成立。gate 只改 `calib08_gpu_status` 条目，三个开关，一次机会；runner 要求开关恰好打开、批准记录齐全、证据目录是新的 |
| 单次执行 | 成立。一条 SSH，`shell=False`，远端 60 秒、本机 90 秒超时，不重试 |
| 真实 policy 未动 | 成立。真实 policy 里还没有这个条目；测试只用副本 |

## Non-blocking

- **N1：是否在占用窗口内，代码不检查。** runner 不看 calib08 是否已释放，这靠用户批准时确认。请求写明了，可以接受。
- **N2：`SUMMARY` 的 PASS 只看退出码和 stderr。** 输出格式由执行者按请求第 4 节核对，不能只看 `GPU_STATUS_READ_PASS`。
- **N3：请求里的命令没有 `-I -B`。** 项目其他命令都带。runner 自己加路径，不影响运行，只是会在本机写 `__pycache__`。建议统一。
- **N4：GPU 状态只是一个时刻的读数。** 它不证明“没有其他计算进程”，因为按设计不读进程明细。正式 GPU 任务前的空闲条件要求“无其他计算进程”，这个请求回答不了，到时要另外处理。这一点要告诉用户。

## 实际运行和读取了什么

只读审查，运行过的只有和全量工具复审相同的本地测试，没有运行 GPU 查询和这个 runner。没有连接服务器，没有读真实数据。

## 审查者身份

模型 Claude Opus 5.5（`claude-opus-5-5`），提供方 Anthropic。代码作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个查询是这个会话建议的。
