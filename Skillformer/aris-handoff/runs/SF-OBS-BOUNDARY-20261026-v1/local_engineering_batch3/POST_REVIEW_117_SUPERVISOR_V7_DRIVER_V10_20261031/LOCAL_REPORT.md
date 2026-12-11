# supervisor v7 和 driver v10：复审 117 修复报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。复审 117（OpenAI gpt-6-astra xhigh，ARIS Phase 2.5）判 driver v9 和 worker v9 BLOCK，2 项 BLOCKING。worker v9 和时钟工具 v2 没有改。旧文件原样保留。本轮没有连接服务器，没有打开 DB、地图、数组或标签，没有改真实 policy。

## 1. 修复

**B1：supervisor 不再向可能被复用的组号发信号。**

- 提取组 leader 退出后保持僵尸状态，不收割，直到最后一次组信号发完才 `wait4`。僵尸占着 PID 和进程组号，所以这期间组号不可能被复用。
- `reap_ready_children` 改为扫描直接子进程，逐个 `waitid`，跳过 leader。不能再用 `waitid(P_ALL)`，否则它总是先返回那个僵尸。
- 收割 leader 之后，正常路径和异常路径都不再调用 `killpg`（异常路径用 `leader_reaped` 判断）。
- 如果 leader 一直没退出，它仍然活着，也仍占着组号。

**B2：每个批次的第一个父日志也先冷却 60 秒。** driver 在批次开始时把冷却起点设为当前单调时间。冷却触及截止点就不启动。

## 2. 修复时发现的新问题

把 leader 留到最后之后，真实超时链路测试失败了：`group_clear` 变成 false。

**原因（已用临时调试确认）：** GNU `timeout` 在重新发信号给自己之前会把自己设成不可转储，这时读取它僵尸状态的 `/proc/PID/io` 会被拒绝（EACCES）。v6 时 leader 很早就被收割，采样碰不到它。

**处理：** 采样时如果读取被拒绝，且进程已是僵尸，就跳过。僵尸不会再产生 I/O，采样也只用于提前停止。对活着的进程，读取被拒绝仍然失败。最终计量规则没有放宽：这种情况下 leader 的最终记录读不到，仍是 `leader final measurement failed` 和 `supervisor_error`。这只发生在 `timeout` 被信号结束时，那本来就是失败。

## 3. 没做的

复审 117 的非阻塞项：失败门禁样本和 `cleanup_error` 详情未保留（N1）；真实回执工具的离线合成测试（N2）；设计文档更新和 transport、launch 规则的离线核对（N3）。留到复审通过后、Phase 3 之前。

## 4. 测试

| 测试 | 环境 | 结果 |
|---|---|---|
| `test_formal_scaleout_driver_v10` | Windows Python 3.9 | 56 项通过 |
| `test_formal_scaleout_v10_real_reports` | Windows Python 3.9 | 3 项通过 |
| `test_server_clock_measure_v4` | Windows Python 3.9 | 6 项通过 |
| `test_proc_io_supervisor_v7` 和 `..._stale_live` | WSL，Python 3.9 | 19 项通过，含信号与收割顺序的新测试；旧的 supervisor 回归测试全部沿用 |
| `test_formal_scaleout_remote_worker_v9` | WSL | 51 项通过 |
| `test_formal_scaleout_worker_v9_real_chain_supervisor_v7` | WSL | 3 项通过：真实 supervisor v7 和包装链，含外层超时；提取器和回执工具是替身 |

**变异检查：** 64 个。

- 第一次运行中，7 个 supervisor 变异**没有真正测试**：我的脚本把测试模块名写错了，它们和基线都因导入错误失败。我比较基线时发现了这一点。`MUTATION_RESULTS.json` 里这 7 行不算数，也别把那一行的 baseline_chain 当真。
- 修好后单独重跑这 7 个，见 `MUTATION_SUPERVISOR_RERUN.json`。基线有 1 项失败：`test_complete_wrapper_runs_real_formal_v5_entry_and_spawn`，它需要临时副本里没有的文件；正常运行时通过。7 个变异都比基线多出至少 1 项失败。
- 其余 57 个来自第一次运行，driver 和 worker 的基线都是退出码 0，全部抓到。

## 5. 仍然成立的保证和前提

与上一版相同：`实际启动 < 本机截止点 + 10 秒`，前提是本机时钟准确；30 秒漂移预算和 24 小时期限是我定的参数；`D` 状态等杀不掉的进程没有上限；我没有读过另一主线的 launch 工具。

## 6. 未覆盖

- 没有在服务器上运行。真实 `ssh.exe`、sshd、远端 shell 和握手的组合未验证。
- 真实提取器和真实回执工具没有走过这条链。
- 生成真实 plan 和 worker request 的工具、时钟工具的 policy 条目都还没有。
