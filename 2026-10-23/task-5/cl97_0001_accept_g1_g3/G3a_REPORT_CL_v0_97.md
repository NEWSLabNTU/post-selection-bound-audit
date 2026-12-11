# CL v0.97 G3a 启动报告

结论：**启动尝试已发生，且只有这一次。工具退出 0，只表示取得了启动回执。** 回执状态是 `stable_identity_no_exit_record_yet`：观察窗结束时驱动还在运行，没有退出记录。**验收结果未知，这不是验收成功。** 工具已停，不得再次启动；G3b、G4、D0 都未批准。

## 1. 依据与执行

- 批准附言 `APPROVAL_NOTE_CL_v0_97_G3a_execution.md` acc270d7f00e9c8400e84aa5f89c75a5df3a9457dfe536906ab67941ccc6178f。执行前核对：绑定的申请、runner、公共部分、wrapper、stdin、读写清单、G1 报告、本地配置件，全部相符；交付清单 32/32。
- 用户现场确认原文（逐字，已记入 `PAYLOAD.json`）：「确认，VPN已经连接，闲置会话、后台任务已经处理。」
- 带确认时本地再列示一次，问题列表为空。
- **SSH 恰好一次：** 本机 2026-10-31 16:31:08–16:33:11，rc 0，stderr 0 B，stdout 166 行，全部可解析，末行是 `done`，`remote_completion_unknown` = false。等待上限 7,200 s，实际约 123 s。
- stdin f50b32615e3ec7644ac221f4ac4a08f729d82511f4f6b9ee59b83b815f1fdb16；载荷 070cee9111ad597764f7222f6f9d3df69e5622d7d91367e74a278f7d787f3d20；远端脚本 b48ee37a6fc7460ba2703ee394752ca85df50220c5209944ff29c62bc20a3b9a。
- 服务器时钟 16:27:09 +0800，比本机慢约 4 分钟。账号 `thsxw`，主机 `newslab-server243`，boot_id `7658771b-7493-4a22-b3c4-0ed353b1a808`。

## 2. 启动判定（三栏）

| 栏 | 内容 |
|---|---|
| 工具原判定 | `UNKNOWN_PRESENT`；false 为空；unknown 6 项：`process_scan_driver_rule`、`process_scan_final_driver_rule`、`isolation_read_view_confirmed`、`gate_realtime`、`gate_completion`、`four_gates_passed` |
| 按点名风险例外的评估 | 后 4 项属 external 视图缺口；前 2 项属本会话 sshd 缺口。未覆盖的未知为空 |
| 是否允许继续 | 允许。**这不是四闸通过，原始未知值保留** |

其余 39 项判据都是 True，包括：已部署配置 SHA / 0444 / 大小，基底配置，回执与 `checker_plan`，树值前后都是 25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0，产物清单，`0.h5` 与 `provenance.jsonl` 大小（只 stat），账本行，TOKEN 目录和记录不存在，代码绑定，绑定输入，本进程不持有产物引用。

### 磁盘与账本读数（启动前快照，不沿用 G1）

| 项 | 值 |
|---|---|
| free | 7,360,439,545,856 B |
| 生产账本 inflight | 1,073,741,824 B（token 973eb53b… 的 HELD 行，不是本 token） |
| **部分余量** free − inflight | **7,359,365,804,032 B ≥ 4,000,000,000,000 B**。这是未扣除未知 external 的部分余量检查，不是磁盘闸 |
| 两道阶段闸 | 均 True |
| 各阶段 committed / reserved / fixed / cap | 完整，与 ACTIVE / HELD 行一致 |
| 账本行 | CLOSED_RESIDUAL，actual 10,810,093,568 B，task 与 root 相符 |
| 隔离账本 | 66 个全部读取，问题 0；20 个有非空侧文件，视图未确认，所以 external 总量未知。SQLite 3.54.0 |

已读视图的合计 40,333,881,345 B 只是这些视图的读数，不是总量，也不是上下界。

### 本会话 sshd 缺口（风险接受登记）

两次扫描各独立判定一次，结构条件全部成立。判据保持 unknown，不宣布该进程确实没有引用产物。

| 项 | 实测 |
|---|---|
| PID / start_ticks | 1577093 / 691252644（不是 G2 的 1510837，也不是 G1 的 1568290） |
| 四项 UID | 全部 1000090 |
| PPID / sid | 1577053 / 1577053 |
| cgroup | `/user.slice/user-1000090.slice/session-21077.scope` |
| 祖先链 | 1577095（python）→ 1577094（sh）→ 1577093（sshd），链止于 1577053（sshd，有效 UID 0） |
| 不可读项 | cwd、exe、fd、root，均为 denied |
| 其他覆盖缺口 / 可读引用 | 全部为 0 / 空；项目进程 0；`h5-*` scope 0 |
| 范围外 | 其他账号 1,039 个进程未读 |

## 3. 实际进程与回执状态

| 项 | 值 |
|---|---|
| launcher 目录 | `CTRL/acceptance/675f6a5dba724b13a7c382cb01884083/run-launcher-1793457600000000000` |
| wrapper | PID 1577108，start_ticks 691252844，自成 session |
| 驱动 | PID 1577109，start_ticks 691252845，自成 session，PPID 为 wrapper |
| 驱动 argv | 计划 §4.1 模板，无 `--ruling` |
| 观察 | 25 个样本，约 120 s；从 `started.json` 出现到结束，驱动身份一直不变且存活 |
| 退出记录 | 观察窗内不存在 |
| `driver.stdout.log` 开头（468 B） | ACCEPT_EXPECT 外壳已启动，unit `h5-train-s02-batch-0001-088b306b`，`wall_seconds` 21600；supervisor 报 `worker_started`，landlock ABI 4 |
| `driver.stderr.log`、`wrapper.log` | 0 B |

**这说明驱动通过了启动阶段，走到了第一个外壳。** 由此可推断它过了早期的层 a、b 检查，因为源码只在没有问题时才进入外壳；但报告文件还没读，这是推断。

## 4. 写入范围

- 观察前 `acceptance` 下只有 0008 的记录和目录，TOKEN 目录与记录都不存在。
- 启动时写入：TOKEN 目录、launcher 目录、`launch_spec.json`、`wait_wrapper.py`、`wrapper.log`、两个驱动日志、`started.json`。**读写清单之外的写入，本次工具没有产生。**
- **驱动 run 目录的实际内容没有读**，G3a 不读 TOKEN 目录清单。写入范围比对和字节合计由 G3b 完成。
- 控制目录没有运行中聚合硬上限，这一限制不变。

### 与附言的一处不符（如实登记）

附言第 3 条写「清单列明的 /tmp、/dev/shm 既有受限临时输出」，但 `READ_WRITE_LIST_CL97.md` 和 G3a 申请都没有列这两项。计划 v3 §1 第 39 行记载它们是外壳私有挂载（tmpfs 2 GiB、shm 64 MiB），随外壳消失。工具本身不写这两处。清单的 SHA 已绑定，所以我没有改它。

## 5. 新读到的风险：本账号没有 linger

只登记的两行：

- `/var/lib/systemd/linger/thsxw`：**确认不存在**。
- `/etc/systemd/logind.conf` 的 Kill 行：全部被注释（`#KillUserProcesses=no` 等），即未改默认值。drop-in 目录没有读，所以这不是完整的策略结论。

**为什么要提：** 外壳在 `user@` 下（`systemd-run --user`）。没有 linger 时，账号的最后一个会话结束后，`user@` 可能停止，外壳也就会被杀。

**[推断] 目前不太可能发生：** 账本 daemon 留在 `session-17825.scope`，wrapper 和驱动留在 `session-21077.scope`，这些会话有进程在就不会被回收；G2 也显示 `user@` 自 10-13 起一直 active。但服务器上没有实证。

你已接受「断连存活未在服务器上证明」的披露，所以我没有做任何处置。只是这项此前只是未读，现在读到了 linger 确实不存在。

## 6. 这份报告不能说明的

- **SSH 结束后驱动是否还活着：** 最后一个样本在 SSH 结束前。之后的状态只有 G3b 能读。
- **验收结果：** 外壳才刚开始。没有 EXPECT、VERIFY、报告或 ACCEPTANCE 的任何内容。
- **完成时间：** 不预测。两个外壳各有 22,200 s 的外层上限；B-3 的 814 s 只是先例。
- **WRITE 的 -9 原因：** 仍未定，外壳参数相同，风险照旧。
- **其他账号的进程引用：** 没有读。驱动已跑过自己的扫描，结果要看报告。

## 7. 停止状态

本机没有向远端发信号、重连、清理或重试，也没有再连接服务器。`evidence\g3a\attempt_01` 已存在，再跑退出 4；TOKEN 目录已存在，远端也会拒绝。

## 8. 证据

`evidence\g3a\attempt_01\`：

| 文件 | SHA-256 |
|---|---|
| `stdout.jsonl` | feecb4081a433b8403235693e9362e0f5f61a404de1fcd28ccc966454c953047 |
| `G3A_JUDGEMENT.json` | fd7dce7e2f4899e56a7facd723fabd582a712e91d1ade27648c0eb1c7f4f2d45 |
| `SSH_EXIT.json` | 35a2710cfa76530e25194056957951cc01d489ebbf93f5f74d93b683ddab6d91 |
| `attempt.json` | 078172006e5bfafc0752a1d6242fe22ba98cd19e464e363f1d768159abda80d1 |
| `PAYLOAD.json` | 22ac4cf999f4758ea033409eefcf2202bc1759ba73330dd9de6b909273405f64 |
| `stdin.sha256` | 6dbd9df8802912fb070c8c94c9e938747a8ba3cd44f9a026a5c53331d85d7f29 |
| `stderr.txt` | 空 |

确认前的列示：`evidence\local_scan\g3a_scan_20261031T083004.065819.json` 7b550add69cc5f0880fd4f88e93050f196164e9b0ea0af41a1deeb38f2f81496。
