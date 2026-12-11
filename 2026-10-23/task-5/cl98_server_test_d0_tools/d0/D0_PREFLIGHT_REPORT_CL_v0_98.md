# CL v0.98 D0 第 1 步只读预检报告

**判定：快照未知，候选绑定不可用于迁移批准。** runner 返回 0 不等于迁移条件成立。

依据：`APPROVAL_NOTE_CL_v0_98_routeA_D0pre.md`（dc8fa0db…）第二部分。一次 SSH，`attempt_01`，没有重试，没有扩读，没有发信号，脚本没有写服务器文件。D0 第 2 步未批准。

## 1. 执行

| 项 | 读数 |
|---|---|
| runner 退出码 | 0 |
| SSH 退出码 | 0 |
| stdin SHA | `e6bcd4f1388d04632548e8aa4e9c8f372c52d96157e2f2d1354a23b5afa7bfcf`（与批准一致） |
| 本机开始 / 结束 | 20:28:24.6 / 20:28:28.1（约 3.5 s，上限 1,800 s） |
| 服务器时钟 | 20:24:25 CST（比本机慢约 4 分钟，与此前读数同向） |
| stdout | 40 行，150,644 B，无不可解析行，末行 `done`，`item_errors` 为空 |
| stderr | 0 B |
| `remote_completion_unknown` | false |
| 工具判定 | `UNKNOWN_PRESENT`：无 false；唯一 unknown 是 `no_other_process_refers_to_the_ledger_directory`，来自本会话 sshd 结构缺口 |

## 2. 快照为什么未知

| 项 | 读数 |
|---|---|
| `snapshot.view` | `unconfirmed_side_data` |
| `-wal` 前 / 后 | 4,148,872 B / 4,148,872 B |
| `-shm` 前 / 后 | 32,768 B / 32,768 B |
| `-journal` | 前后都不存在 |
| 主库 | 109,600,768 B，mtime 2026-10-26 09:11:26 CST（服务器钟） |
| 快照 SHA | `5eb8b814d1804fd29763f30d004784a8e848e24296774a11150e28c43cd4e07d`，**只代表主库文件的 immutable 视图** |
| 快照内容 | 133,475,633 B，超过 64 MiB，按上限只留 SHA 和计数，没有取回 |

**这不只是形式上的未确认，两边读数确实不同：**

| 来源 | 预占行数 |
|---|---|
| RPC `status`（运行中的守护进程） | 2,033 |
| immutable 快照（`reservations` 表） | 1,997 |

相差 36 行。immutable 视图没有读 WAL，所以这份快照比账本当前状态旧。按批准不另做 WAL 研究，这 36 行是什么未查。

**受影响的判据：** `snapshot_no_active`、`stage_not_yet_in_budgets` 的快照部分、`snapshot_held_fits_status` 都读旧视图；其中 `snapshot_held_fits_status` 在视图未确认时工具直接放行，它的 true 没有证明力。这三项不能当作数据库已核。

**读数前后相同，只说明这几秒内大小未变，不说明视图已确认。**

## 3. 候选绑定

`D0_EXECUTE_BINDING.json`：`3b9de3d03d39188a706c4345e4ad87a92ddbca0936bdeb18930d6645a122aec1`。

**不可用于迁移批准。** 工具在视图未确认时仍生成了它，文件内记 `view: unconfirmed_side_data`。

已读源码的一处事实：`remote_d0_execute.py` 只在绑定的视图为 confirmed 时才比对快照 SHA（第 243 行）。用这份绑定跑第 2 步时，停服后的数据库不会和第 1 步的快照比对，只比状态和 HELD 等其他项。按批准本轮不返工工具，这点留到第 2 步申请时一起审。

## 4. 其他读数（RPC 和进程，不依赖快照视图）

| 项 | 读数 |
|---|---|
| 账号 / 主机 / `boot_id` | thsxw / newslab-server243 / `7658771b-7493-4a22-b3c4-0ed353b1a808` |
| 守护进程 | 恰好一个：PID 893054，start_ticks 629264735，PPID 1，cgroup session-17825，exe `/usr/bin/python3.10`，argv 与预期一致 |
| 配置 | `1fea061f…`，3,005 B |
| 代码目录 | 9 个文件，扁平，已全部取回；`cross_stage_ledger.py` 文件 SHA `81af7620…`（进程内存未读） |
| 状态计数 | CLOSED_RESIDUAL 444，COMMITTED 1,588，HELD 1，ACTIVE 无 |
| HELD | 只有 `973eb53b…`（autobot_h5，预占 1,073,741,824 B，实写 0）；未处置 |
| 在途未写 | 1,073,741,824 B |
| `reservations_sha256`（status） | `7ea6d25811e2496a9b995ad3f275613315d828a000059e06e61b322a967911d8` |
| 阶段 | autobot_h5、scenes、wayformer_h5；`autobot_training` 不存在 |
| 可用空间 | 7,360,391,061,504 B |
| 第 2 步要新建的路径 | 5 个都确认不存在 |
| 项目相关进程 / H5 范围进程 | 无 |
| GPU 上的进程 | 只有其他账号的两个进程（teacup1117），只列示，未触碰 |

**信号掩码：** `SigCgt` = 2（SIGINT 被捕获），`SigIgn` = 16781312（0x1001000：SIGPIPE、SIGXFSZ），`SigBlk` = 0。SIGINT 没有被忽略或阻塞。**这只证明当前的忽略／阻塞／捕获状态，不证明 SIGINT 必然完成清理。** 预检没有发信号，清理行为未验证。

**本会话 sshd 缺口：** PID 2427693（`sshd: thsxw@notty`），cwd、exe、fd、root 读取被拒，结构条件全部满足，工具接受。D0 申请里这条规则标为「需要你确认」，20:24 附言没有单独裁定它，所以 `UNKNOWN_PRESENT` 仍算未决。

**客户端扫描的限制：** 只看本账号，只看路径；经 socket 连接的客户端看不到，其他账号（1,034 个进程）不读。

## 5. 没有证明的

- 账本数据库的当前逻辑状态、36 行差异的内容、迁移条件是否成立。
- 守护进程内存里实际加载的代码。
- 服务器零写入来自脚本设计，以及主库和侧文件大小前后不变；没有另外的服务器端写入审计。

## 6. 证据

目录：`d0\evidence\d0_preflight\attempt_01\`。本地列示：`d0\evidence\local_scan\d0_preflight_scan_20261031T122630.651690.json`（87dbbcf4…）。

| 文件 | SHA-256 |
|---|---|
| `stdout.jsonl` | `8cb34777b45a7ba1010c9afcf9cd8c8be316cd1e42f5334246babadb59ccf44c` |
| `SSH_EXIT.json` | `52c8bf24828d5ed85ee09a880d7497bdb9f7a27403af25f0b50aeefd4110e06d` |
| `D0_PREFLIGHT_JUDGEMENT.json` | `57cbfa86a10ac8148fc1c062bf4aae2e4f0fc0f3535469339533259cea6cb863` |
| `D0_EXECUTE_BINDING.json` | `3b9de3d03d39188a706c4345e4ad87a92ddbca0936bdeb18930d6645a122aec1` |
| `PAYLOAD.json` | `4cdabe948edd5f79288f317e601ebb9411b2661ec0a0630357c1311e87031b5d` |
| `attempt.json` | `add51bcdea15881b153d5ea7c0d8019b8c5826fb7eefa8ef0cd96930291cf705` |
| `files\production.json` | `1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3` |

代码文件的 SHA 见 `stdout.jsonl` 的 `code` 行和 `files\code\`。
