# CL v0.96 读取清单：G2 只读预检（尚未执行）

本清单列出 `remote_g2_preflight.py` 在一次 G2 SSH 中会读的全部项。**本任务没有连接服务器，以下均未读取。** 所有路径都由 stdin 载荷提供，载荷由 runner 从绑定文件生成。远端脚本里没有批次身份常量。

路径简写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`；`CTRL` = `P/runtime/task_CL75_h5_serial`；`CODE` = `P/code/task_CL83_h5_serial_v4_1`；`OUT` = `P/data/h5/train-s02-batch-0001-autobot-full`；`TOKEN` = `675f6a5dba724b13a7c382cb01884083`。

四态：`present` / `confirmed_absent` / `read_failed` / `not_checked`。只有 ENOENT 才记 `confirmed_absent`；被拒绝记 `not_checked`；其他失败记 `read_failed`。判定用 True / False / None，None 表示未知，不算通过。

## 顺序（一次 SSH，无重试）

`python -B -I -S -`（解释器取配置 `python` 字段），stdin 运行，命令行不含 `OUT`。

| # | 段 | 读什么 | 方式与上限 | 四态与缺失处理 |
|---|---|---|---|---|
| 1 | `nvidia_smi` | `nvidia-smi`；`nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv` | 白名单命令，参数列表，无 shell，无 timeout；输出上限 64 KiB | 程序缺失记失败，不推断 |
| 2 | `identity_time` | uid、用户名、主机名；`date`；`/proc/sys/kernel/random/boot_id` | 文本 64 KiB | 无 `timedatectl` |
| 3 | `base_config` | `CTRL/serial_config_c2r_v4_1.json` | guard；上限 16 MiB；全 SHA 须为 0dc9a652…；相等才解析，取 `acceptance`、`external_inflight_bytes`、`endpoint` 等 | SHA 不符时不取其任何值 |
| 3a | `base_config` | `load_config` | **不执行**，登记 `executed: false` | G1 未做 |
| 4 | `history_files` | `CTRL/train-s02-batch-0001/run-1793357096154027779/BATCH_RECEIPT.json` | guard；上限 2 MiB；全 SHA c8a2e2e0…；只输出 `close_held.result`，不输出全文 | SHA 不符时不使用 |
| 5 | `history_files` | `OUT/checker_plan.json` | guard；上限 64 KiB；全 SHA 7e71010c…；取 `batches[0].target_artifact` | 同上 |
| 6 | `tree_before` | `OUT` 整棵树 | 只 lstat / stat，不打开文件；条目上限 5,000；行输出上限 64 | 到上限不出 SHA；符号链接拒绝；目录不可列不出 SHA |
| 7 | `process_scan` | `/proc`，见下节 | 见下节 | 见下节 |
| 8 | `ledger_status` | RPC `status`，配置 `endpoint`（套接字路径逐级 lstat） | 只发 `{"op": "status"}\n` 一行；响应上限 64 MiB；输出全部阶段汇总、in-flight、全部 ACTIVE / HELD 行（上限 2,000）、本 token 行；其他行只计数 | 配置未绑定或 endpoint 不符则不连接；失败、截断、`ok` 非 true 都不写成无此行 |
| 9 | `isolation_ledgers` | 隔离账本，见下节 | 见下节 | 见下节 |
| 10 | `free_bytes` | `statvfs(P)` 的 `f_bavail × f_frsize` | 路径逐级 lstat | 失败则磁盘闸未知 |
| 11 | `acceptance_dirs` | 四条路径分别判，见下节 | 只 lstat，不创建 | 四态 |
| 12 | `code_files` | 下面 16 个文件 + `CODE`、`CODE/ruling` 两层列表 | guard；单文件上限 64 MiB；读后复核 | 读失败或变化不出 SHA |
| 13 | `h5_long_read` | `OUT/0.h5`，单列读取组，见下节 | 见下节 | 见下节 |
| 14 | `tree_after` | 同第 6 项 | 同第 6 项 | 同第 6 项 |

**不读：** H5 内容解析；`file_list.pkl` 与 `provenance.jsonl` 不打开（树只 stat 它们，guard 拒绝）；其他批次产物；其他账号的进程内容；生产账本 SQLite 文件（只走 RPC）；候选配置在服务器上的任何路径。

## 第 12 项：绑定代码文件（`code_files`）

期望 SHA 取自候选配置的 `code_sha256`、`cross_stage_ledger_sha256` 和已绑定的 CL88.1 载荷 `ruling_files`。runner 另把每个值与 INPUT_INVENTORY §E 列出的本机副本比对。

| 路径 | SHA-256 |
|---|---|
| `CODE/base_dataset_provenance.py` | 8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6 |
| `CODE/d_parent.py` | 1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03 |
| `CODE/dev_filter_confirm.py` | c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0 |
| `CODE/expected_set.py` | 99d29000aa949bea1eeae9c390687d0066cce1cbe7fb19af2a8e2484a08f0568 |
| `CODE/ledger_client.py` | b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805 |
| `CODE/run_full_autobot_h5.py` | e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f |
| `CODE/serial_driver.py` | 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70 |
| `CODE/shared_budget.py` | 69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4 |
| `CODE/supervisor.py` | 4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f |
| `CODE/v4_rules.py` | a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b |
| `CODE/verify_full_h5.py` | a379a0df8cab35e55349d0c0a9ea12d9e2db5384afd5122731984a881d4ee3dd |
| `CODE/ruling/APPROVAL_NOTE_CL_v0_83.md` | 6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8 |
| `CODE/ruling/PROMPT_CL_v0_83_driver_v4_1_local.md` | de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152 |
| `CODE/ruling/RESUME_EXCEPTION_RULING_dev-v1.json` | 790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87 |
| `P/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py` | f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a |
| `P/code/task_C_cross_stage_ledger_v1_2/cross_stage_ledger.py` | 81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f |

## 第 13 项：`0.h5` 读取组（附言第 3 点）

| 项 | 规则 |
|---|---|
| 上限 | 10,791,865,942 B，本次专用，等于绑定历史长度。CL90 证据 `stdout.jsonl`（344a3ccf…）的 stat 行由 runner 自动比对。**不适用** CL90 的 64 MiB 单文件 / 256 MiB 点名哈希组限制 |
| 附言优先 | 提示 §2.5 写「实际大小加余量」；附言定为按绑定长度设上限，所以没有余量 |
| 预读大小不符 | 不打开，只报告，不现场扩容 |
| 读取 | 无缓冲，每块 1 MiB；循环最多读打开时的长度；逐次累计实际字节 |
| 不发布完整 SHA 的情形 | 增长、截断、读取失败；打开前 / 打开时 / 读后 / 最后 lstat 四个视图的 dev、ino、size、mtime 任一不符；读到的字节数不等于上限 |
| 回传 | 只有摘要、字节数和 stat；约每 1 GiB 一行进度（只有字节数）。不回传内容 |
| 计量含义 | 磁盘读取量，**不是**空间账本计费 |
| 前置条件 | 第 5、6 项须完整且等于绑定值，否则不读（`stop_condition_before_read`）；其他项不符不阻止这次读取，由 runner 判停 |
| 证据层级 | 相等只说明字节与 writer 当时算到的相同，不是独立内容验收 |

## 第 7 项：`/proc`（附言第 4 点）

| 范围 | 允许读取 | 用途 |
|---|---|---|
| 每个 pid | `/proc`（目录列表）、`/proc/<pid>/stat`、`/proc/<pid>/status`（只取 Uid 行） | 分类 |
| 本账号（euid 相同） | `cmdline`（上限 256 KiB）、`cgroup`（上限 64 KiB）、`exe`、`cwd`、`root`、`fd/`（列表，上限 65,536）、`fd/N` | 引用检查 |
| `(sd-pam)` 的父进程 | 同上，再加 `stat` 跟随 `/proc/<pid>/exe` | 已审 D-k 规则 |
| 其他账号 | 只有 `stat` + `status`，然后计数 | 范围外，不读内容 |

readlink 全脚本只有一处（`proc_link`），名字限 `exe | cwd | root | fd/N`，不用于普通文件链接。

分别记录、不静默跳过：`unreadable_same_account`（同账号不可读）、`exited_during_scan`（PID 消失）、`status_unreadable`、`cgroup_unreadable`、`other_accounts_out_of_scope_count`（范围外）、`real_uid_own_but_privileged`、`zombies_same_account`。其中不可读或消失任一存在，「无引用」判据记 None，不记 True。

## 第 9 项：隔离账本（附言第 1 点）

全部提取自 `cl88_1_c2r_tools/remote_c2r_v4_1.py`（fa71d0e8…）和 `evidence/preflight/attempt_01/PAYLOAD.json`（e6655c33…）。

| 项 | 值 | 来源 |
|---|---|---|
| 根 | `/mnt/disk1/thsxw/unitraj_av2_v1/isolation` | PAYLOAD `isolation_root` |
| 枚举边界 | 不进 `scenarios`；深度 < 6 的目录才下探；文件名以 `.sqlite3` 或 `.sqlite` 结尾；不跟随链接 | L760–764 |
| 打开前提 | 进程扫描 `ok`，且没有进程引用该文件或其 `-wal` / `-shm` / `-journal` | L766–775 |
| 只读方式 | `file:<db>?mode=ro&immutable=1`，三条固定 SELECT | L129–148 |
| 读数 | `active_held_reserved_sum`（完整预占）进入外部口径；`active_held_unwritten_sum` 只报告不使用 | L138–142、L998 |
| 前后复核 | 主文件和 3 个旁文件读前读后 stat 须相同 | L999–1001 |

相对先例的收紧：符号链接或非常规文件用账本名、目录不可列、旁文件是链接或不可 stat、条目超 2,000,000、库文件超 1,024、路径含 `?#%`，都记未完成，外部口径未知。先例的遍历会静默跳过其中一部分。

## 第 11 项：验收目录（附言第 4 点）

依据 `serial_driver.py` L1480、L1484–1487、L1596。四条分别判，互不代替。

| 角色 | 路径 | 通过条件 | 说明 |
|---|---|---|---|
| `control_root` | `CTRL` | present，目录 | |
| `acceptance_root` | `CTRL/acceptance` | present，目录 | 第 0008 批已建。存在**不等于**本批已验收 |
| `token_dir` | `CTRL/acceptance/TOKEN` | confirmed_absent | |
| `acceptance_record` | `CTRL/acceptance/ACCEPTANCE_TOKEN.json` | confirmed_absent | |

## 读取边界的继承（对照 `remote_c2r_0001_readonly_fix2.py`）

| 规则 | 实现 |
|---|---|
| 白名单先按文本比对 | `guard`：路径须在 `exact_files()`，规范化后比较 |
| 逐级 lstat，任一级链接即拒绝 | `check_components`，未改 |
| 打开后核 inode | `same_file` |
| 以打开前大小为界，按实际读取量计 | `read_capped`、`safe_sha`、`h5_full_sha` |
| 读后复核 | size、mtime；0.h5 另核 dev、ino 和最后 lstat |
| 四态、未知不写成不存在 | `state_of`，未改 |
| 有界输出 | 各项 `cap_bytes` / `cap_hit` / `complete` |
| 无 timedatectl、先 nvidia-smi | 白名单只有 `nvidia-smi`、`date`；`nvidia_smi` 是第一段 |
| 不发信号 | 命令无 timeout；禁止词表含 kill 等 |

相对 fix2 放开的：`sqlite3`（只为隔离账本，且只能出现一次 `connect`）、`pathlib`（只为树算法）、读 `0.h5`（只经 `h5_full_sha`）。删除的：journal、dmesg、cgroup 计数、systemctl、日志读取、生命周期段，这些属于 CL90 的失败核查，G2 不需要。

## 本地读取（runner，不上传）

`run_g2_preflight.py` 的 `BINDINGS` 列出的 30 个文件 + `task-4/task_C_v1_2/code/cross_stage_ledger.py`，全部核完整 SHA。候选配置只在内存中核验。上传的只有 stdin。
