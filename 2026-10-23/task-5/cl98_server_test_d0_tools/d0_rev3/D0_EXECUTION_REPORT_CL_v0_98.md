# CL v0.98 D0 第 2 步执行报告

结论：**完成，`completed=true`，runner 退出 0。账本已有新阶段 `autobot_training`，新守护进程在工具结束时存活。** 只用了一次 SSH，只发了一次 SIGINT，没有重试。已停。

**这不说明新守护进程在 SSH 结束后仍然活着。** 存活只核到脚本结束前那一刻；SSH 断开后没有任何读数，也不在批准内再读。下一次服务器操作要先看它还在不在。

依据：`APPROVAL_NOTE_CL_v0_98_D0R3_exec_Tpack_rev.md`（e297b6a3…）。工具：`d0_rev3\`。

## 1. 执行

| 项 | 读数 |
|---|---|
| stdin | `7a66391aedb291918c476645975099f16353b5c95e1af6d59007978cca76719f`，与批准相符 |
| 本机时间 | 23:46:06.5–23:46:20.0（约 13.5 s，上限 1,800 s） |
| SSH 退出码 | 0，stderr 0 B |
| stdout | 73 行，44,949 B，无不可解析行，末行 `done` |
| `remote_completion_unknown` | false |

## 2. 过程

| 步骤 | 结果 |
|---|---|
| 第一遍重读（写文件前） | `boot_id`、守护进程 893054 / 629264735、配置 `1fea061f…`、代码 9 个文件、socket inode、status 全部与绑定相同，`differs` 为空。**20:24 的绑定没有过时** |
| 写新文件 | 代码 9 个，其中账本 `0ac22a28…`（L1 补丁）；配置 `123d9714…` |
| 加载核对 | 旧、新两组代码和配置都加载到绑定身份 |
| 最后一遍重读 | 全部相同，无 ACTIVE |
| SIGINT | 一次，发给 893054 / 629264735；约 1 s 内进程和 socket 都消失 |
| 停服后视图 | `-wal`、`-shm`、`-journal` 都不存在，视图 `confirmed` |
| 全库基线 | `7e63b713…`：预占 2,033，产物 2,036，事件 264,473，预算 3，元数据 2；主库 109,670,400 B |
| 与最后 status 比对 | 无问题 |
| 备份 | `d0_cl98/cross_stage_ledger.sqlite3.before_d0`，字节 SHA `7f672314…`，逻辑快照等于基线 |
| 迁移 | 提交；迁移后逻辑快照 `4beac645…` |
| 回读 | 无问题 |
| 重启 | 只启动一次，PID 2553001，start_ticks 693863649 |

**预检时那 36 行差异现已对上：** 停服后完整视图的预占正好 2,033 行，等于 status。预检的 1,997 是当时缺 WAL 的旧视图。

## 3. `completed=true` 的条件逐项

| 条件 | 证据 |
|---|---|
| 精确守护进程已退出，socket 消失 | `interrupt_result`：`daemon_state=gone`，`socket_state=confirmed_absent` |
| 完整基线与绑定的业务视图相符 | `after_stop`：`view=confirmed`，`problems=[]`，`baseline=true` |
| 备份成立 | `logical_equal=true` |
| 迁移只改批准的两处 | 新增 `budgets` 中 `autobot_training`（cap 17,179,869,184，fixed 0）；改 `metadata.config_json` 的值；无删除，schema 未变。其余预占、产物和事件都不变 |
| 旧 HELD 不变 | `973eb53b…` 逐字段相同：autobot_h5，预占 1,073,741,824 B，实写 0，仍计费 |
| 其他记录不变 | `reservations_sha256` 仍是 `7ea6d258…`，状态计数 CLOSED_RESIDUAL 444、COMMITTED 1,588、HELD 1 |
| 新服务用新代码和配置 | argv 只换了这两个路径；status 出现新阶段，cap、fixed 正确，committed 和 reserved 都为 0。这是间接证据，进程内存未读 |
| 身份和存活核验 | 6 项全部为 true：子进程未退出、PID 在、非僵尸、已取得首次身份、start_ticks 一致、socket 在 |
| 其他阶段不变 | `other_stages_unchanged=true`，在途不变，无 ACTIVE |

## 4. 新守护进程

| 项 | 读数 |
|---|---|
| 身份 | PID 2553001，start_ticks 693863649，`new_daemon` 等于首次取得的身份 |
| argv | `/usr/bin/python3 -B P/code/task_CL98_ledger_autobot_training/production_entry.py --config P/configs/task_CL98_ledger_autobot_training/production.json serve` |
| 信号掩码 | SigCgt 含 SIGINT，未忽略，未阻塞。这不证明它能完成清理 |
| socket | 路径不变，inode 显示 474367863，权限 0o140600 |
| 父进程 | 启动时是本次远端脚本（2552946）；SSH 结束后的父进程未读 |

## 5. 没有证明的

- **SSH 结束后的存活。** 新进程在独立会话里，但在本次 SSH 的 session scope 内，账号无 linger。旧守护进程在类似条件下活过约一周，那只是先例。
- **进程内存里实际加载的代码。** 只核了文件 SHA 和 argv。
- **经 socket 连接的客户端、其他账号的进程：** 扫描看不到。
- **本会话 sshd 缺口：** 三次扫描工具原始判定都是未知（`driver_rule=None`），都按窄结构例外接受，身份是这次连接的 2552944，没有沿用旧 PID。未知项保留，这是风险接受，不是消除。

## 6. 现在的状态

旧文件都保留：旧代码目录、旧配置、`d0\`、`d0_rev2\`。服务器上新增的路径是 `code/task_CL98_ledger_autobot_training/`、`configs/task_CL98_ledger_autobot_training/`、`runtime/cross_stage_scheduler_v1/d0_cl98/`。

**绑定旧账本 `81af7620…` 的配置都要重核。** 这次批准不含 T2–T6 或正式训练。

## 7. 证据

目录：`d0_rev3\evidence\d0r2_execute\attempt_01\`。服务器上另有 `d0_cl98/execute.jsonl`，这次没有取回。确认前的列示：`evidence\local_scan\d0r2_execute_scan_20261031T154508.249129.json`。

| 文件 | SHA-256 |
|---|---|
| `stdout.jsonl` | `eeb20bb0c4c18579196e7476a255f795785ac54798920f34f861ed4790327b90` |
| `SSH_EXIT.json` | `3553e08b5598c7976108d109aafaa0d76dffa6fbd931429f4cb75e472f4ebd36` |
| `D0R2_EXECUTE_JUDGEMENT.json` | `a1dd224a8fe44d0e31cd88e31218d0f883e53f1853d8af28cd47da7ab963dd7b` |
| `PAYLOAD.json` | `6591f4bd4db322aee191522a3d6f0cf204bd21c35679744f294653951895c996` |
| `attempt.json` | `ac5f1cbfeac55e649a056a6043638b54f57e0f76d7daee8cffd786369db95204` |
