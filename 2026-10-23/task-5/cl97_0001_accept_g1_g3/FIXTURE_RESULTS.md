# CL v0.97 关键分支测试结果

全部在合成目录、桩 SSH（`sh -c` + stdin 上的 python）、桩驱动上运行。WSL 跑在私有 tmpfs 和私有 PID 命名空间里（`tests/wsl_private_tmpfs.sh`）。**没有连接服务器。**

| 套件 | 文件 | 结果 |
|---|---|---|
| 远端夹具（WSL，python 3.10） | `test_results/remote_fixture_tests.json` | 232 项，0 失败 |
| runner（Windows，桩 SSH） | `test_results/runner_tests.json` | 71 项，0 失败 |
| 变异检查 | `test_results/mutation_results.json` + 两份 rerun | 71 条：67 条拦住，4 条判为等价，见下 |
| 真实本地列表空跑 | `evidence/local_scan/` | G1 退出 5，无 attempt 目录，stdin SHA 相符；G3a、G3b 因前置证据不存在退出 3 |

## 附言点名的四个关键分支

| 分支 | 夹具做法 | 结果 |
|---|---|---|
| **启动** | 桩驱动睡 6 s，观察 1.5 s | SSH 侧先返回，驱动仍在运行；回执为 `stable_identity_no_exit_record_yet`。wrapper 和驱动各自是 session leader；fd 0 是 `/dev/null`，没有管道或 socket；cwd = `CTRL`。**真实 `_processes_referencing` 由驱动进程调用，结果为空**。驱动 argv 等于模板 |
| **早退** | 桩驱动 `SystemExit` | 记录真实 rc 1，日志头带出错误信息；runner 仍只说「取得回执」。另测：SIGKILL 记 `term_signal` 9，rc 为空；驱动启动失败记 `spawn_failed` |
| **断连后继续运行** | 观察中杀掉远端脚本并关闭其 stdout / stderr 管道 | wrapper 和驱动继续运行，退出记录出现，真实 rc 3，身份不变。另测：启动后 stdout 断开，运行继续；**启动前 stdout 断开，不启动** |
| **退出记录缺失** | 测试用 SIGKILL 杀 wrapper | 驱动继续运行时 G3b 报 `RUNNING`；两者都没了报 `UNKNOWN / exit_record_missing_both_gone`，不碰产物根 |

## 其他覆盖

- **G1：** 写前每项不符即不写（目标存在、基底配置、代码 SHA / mode / 清单、TOKEN 目录、记录、运行中驱动、cwd 在产物内、账号、载荷字节）；排他冲突不覆盖；写入中失败留下部分文件和 0600；写后 SHA / 大小 / mode 不符；`load_config` 失败。**真实 `serial_driver.py` 与 `v4_rules.py` 加载真实采纳配置字节，返回 0**（numpy 是空替身）。
- **sshd 缺口：** 服务器形状的数据上适用，判据保持 None 并登记身份。26 种不适用情形：其他缺口各类、可读引用、链不符、不在链顶、uid、父进程、名称、cgroup、旧 G2 身份、两个缺口等。端到端：两次扫描各登记一次后启动；多一个缺口即不启动。
- **G3a 启动判定：** 全部可算时 `ALL_CRITERIA_TRUE`；external 视图缺口时工具栏保持 `UNKNOWN_PRESENT`、只有四项未知，并按例外放行；部分余量不足、阶段闸 False、磁盘闸 False、账本读不到、status 不一致、隔离枚举不全、free 读取失败都不启动；配置、mode、树、`0.h5` 大小、账本行、回执、TOKEN 目录、记录、代码、运行中驱动、产物引用不符都不启动；第一次扫描后才出现的引用被第二次扫描拦下；`0.h5` 和 `provenance.jsonl` 设为 mode 000 时预检不受影响，说明没有打开它们；第二次运行不启动，也不改动任何文件。
- **G3b：** 运行中不读 run 目录、记录和产物；服务器上文件 mtime 不变；身份、配置、outcome 矛盾和残缺记录判 UNKNOWN；另一个 boot；没有 spec；两个 run 目录时不选；超限；读取中变化；缺分片或 SHA 不符时本地不接受；§4.3 各字段逐一改动都能查出；未取得不会算相符。
- **runner：** 启动行、两步 `--confirmed`、已有 attempt、stdin SHA、VPN / 其他连接 / ssh 路径、恰好一次 SSH、超时和 255 记 `remote_completion_unknown`、G3a 需 G1 证据、G3b 需 G3a 证据、再读按序、结果不明算已尝试。

## 提示 §4 列项的对应调整

- 「等待上限到达」已不是 G3 的一个分支。现在对应两点：观察到时只交回执；SSH 超时记 `remote_completion_unknown`（桩测）。
- 「驱动异常」用桩驱动的 `SystemExit` 和 SIGKILL 代表，没有逐条走真实驱动的异常路径（计划 §4.2 B）。
- 第一份附言把必测范围定为四个关键分支，其余覆盖是我按提示 §4 保留的。

## 变异检查没有拦住的 4 条（判为等价或冗余，不是测试缺口）

| 变异 | 为什么没被拦住 |
|---|---|
| G1 写后不比大小 | SHA 比对已覆盖：大小不同 SHA 必不同。大小比对是冗余防线 |
| 例外不要求「视图是唯一原因」 | 其他 `missing_inputs` 各有独立判据拦截（配置 SHA、部分余量、阶段闸），冗余防线 |
| 例外集合加入两道阶段闸 | 例外本身要求阶段闸为 True，这两项进不了未知，行为不变 |
| 启动后 emit 失败不再吞掉 | 脚本提前结束，但 wrapper 独立继续运行，退出记录照常出现。这条变异反而佐证了独立性 |

第一轮还漏了「没有第二个样本也声称身份稳定」，这是真缺口。已补 `t_receipt_kinds`，重跑后拦住（`mutation_results_start_rerun.json`）。这次只加测试，stdin 没变。`run_g3b_read.py` 之后补了写入范围比对和回执证据核对，也不影响 stdin，runner 组已重跑（`mutation_results_runner_rerun.json`）。

## 未复现项

见 `TOOL_NOTES.md` §5。
