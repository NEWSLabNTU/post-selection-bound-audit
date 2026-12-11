# 四分片合成测试第 2 次运行记录

- 时间：2026-10-30 21:35–21:36（北京时间）
- 状态：`ASSERTION_LOG_PASS_4_OF_4 / EXIT_CODE_EVIDENCE_INVALID / RELOCKED / NO_RETRY`
- 测试文件：`aris-handoff/tools/test_formal_four_shard_v5.py`
- 测试文件 SHA-256：`52a0a069b972a4693c4356bddc7e724cac36eddc0c94695b4dc5142a08c05320`
- 第 1 次解释器（披露）：`/home/thsxw/miniconda3/envs/wayformer/bin/python`
- 第 2 次解释器：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`
- 本次只启动一次测试，没有重试。

## 落盘证据

唯一证据目录：`FOUR_SHARD_SYNTHETIC_V5_ATTEMPT2_20261030_213418/`

| 文件 | 字节 | SHA-256 | 内容结论 |
|---|---:|---|---|
| `stdout.log` | 102 | `2669cdfd8fa658c55c56c818a0e160bd9fb3ab41edb174a7e3e028f6b8e3a1b6` | 披露实际范围：真实 `NuPlanInputs.timeline` 与真实 v5 extract/store/load；numeric/map/target 为合成适配器 |
| `stderr.log` | 550 | `c262a042d279df67ce442abd6525b286c0767ecef0b78d91d0dd43a4147acd0a` | 4 个测试均为 `ok`，末尾为 `Ran 4 tests in 10.406s` 和 `OK` |
| `exit_code.txt` | 1 | `01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b` | 只有换行，没有数值；不满足批准要求 |

外层 WSL 返回码为 `2`，同时输出：`/bin/bash: line 1: exit: : numeric argument required`。这表明最终 `printf/exit` 步骤看到的退出码变量为空。具体的主机到 WSL 参数序列化/引号原因尚未独立验证；本记录不把推测写成事实。

## 判定

`stderr.log` 是明确的 unittest 断言通过证据：跨分片窗口、相同重复项合并、冲突拒绝和乱序不变性共 4 项均通过。不过，获批方案要求退出码也落盘，而 `exit_code.txt` 无有效数值，且外层 shell 返回 `2`。因此：

- 可以陈述“测试断言日志为 4/4 PASS”；
- 不能把整个执行封套登记为符合要求的 PASS；
- 不重跑，不修改测试或实现，等待用户决定；
- 不启动自审；Claude 复审尚未启动。

## 边界与锁定

本次未连接服务器，未读取真实数据或 mini，未安装依赖，未使用 GPU。测试文件和五个受保护实现文件的 SHA 均未改变。读取落盘证据后，`local_WSL_synthetic_test_authorized` 已恢复为 `false`；全部服务器、数据、安装、GPU、stat、地图和正式提取开关均保持 `false`。
