# CL v0.90 P2 完整读取清单与只读审查表（fix2）

绑定：最终 stdin SHA `607087f1483259261265a16f218738fa5db30866bfe0c8ca2cea9d9bea39c40b`（`remote_c2r_0001_readonly_fix2.py`）。本清单只描述这一版脚本，取代 `READ_LIST_CL90_fix1.md`（原样保留）。P2 尚未批准，这些读取都没有执行。

路径约定：`P = /mnt/disk1/thsxw/unitraj_av2_v1`，`C = P/runtime/task_CL75_h5_serial`，`H5 = P/data/h5`，`RUN = C/train-s02-batch-0001/run-1793357096154027779`，`PROD = H5/train-s02-batch-0001-autobot-full`，`W = --since '2026-10-30 23:45:00' --until '2026-10-31 00:10:00'`（服务器时区），`<uid>` = `os.getuid()`。

**相对 fix1 的变化：** 取数项没有增减。变的是全文 SHA 的读取方式、未完成原因和汇总（§5、§6）。

## 1. 上限的含义（附言）

| 上限 | 只管什么 | 不是什么 |
|---|---|---|
| **256 MiB**（`SHA_TOTAL_CAP`） | **产品点名文件哈希组**的实际读取量 | **不是整份脚本的总预算**。回执、plan、stderr、配置、日志等按各自上限，不计入 |
| 32 个文件（`HASH_FILES_CAP`） | 同一哈希组 | 同上 |
| **5,000 项**（`LISTING_LIMIT`） | **清单输出 / 记录的条目数** | **不表示全过程只枚举了 5,000 个名字**。每个目录最多取 5,001 个名字；递归清单跨目录时，枚举过的名字可能超过 5,000；系统调用层面可能读过更多目录项 |
| 64 MiB（`SHA_CAP`） | 单个文件的全文 SHA | — |

## 2. 按节读取（顺序即输出顺序）

| 节 | 项 | 读取 | 上限 / 处理 |
|---|---|---|---|
| `nvidia_smi` | 标准规则第一步（继承 CL87 §0） | `nvidia-smi`；`nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv` | 64 KiB，原样 |
| `binding` | 身份常量自查 | 不读文件；`IDENTITY_SHA256` = 9147d9ac… | 不符则下表标 ✱ 的节全部拒绝 |
| `identity_time` | uid、用户、主机名 | Python 调用，不跑命令 | — |
| | 时间、时区 | `date '+%Y-%m-%dT%H:%M:%S%z %Z'`；`/etc/timezone` | 64 KiB；时区文件三态记录 |
| | boot、运行时长、内核 | `/proc/sys/kernel/random/boot_id`；`/proc/uptime`；`uname -r` | 64 KiB |
| | 本进程 cgroup | `/proc/self/cgroup` | 64 KiB |
| `comparability` | 挂载选项 | `/proc/self/mountinfo`：只返回 fstype 为 cgroup2 的行，其他行只计数；标注「当前观测」 | 2 MiB 读取上限 |
| | 生命周期（三级分别记录） | `systemctl show user-<uid>.slice -p ControlGroup,InvocationID,ActiveEnterTimestamp,ActiveEnterTimestampMonotonic,ActiveState`；`systemctl show user@<uid>.service -p …`（同属性）；`systemctl --user show app.slice -p …`（同属性） | 空字段原样记录并列入 `blank_fields`；行内注明 `ActiveEnterTimestamp` 只是辅助证据 |
| `boot_binding` | 失败 boot | `journalctl --user --list-boots --no-pager`；`journalctl --list-boots --no-pager` | 判定窗口 2026-10-30 23:52:21 – 2026-10-31 00:01:32；不明则记 `undetermined` |
| `cgroup_counts` | 三级计数 | 对已校验的三级路径各读 `memory.events`、`memory.events.local`、`memory.swap.events` | 保留全部字段；每个文件三态记录；校验不过则该级 `not_checked` 并记原值 |
| `batch_control_dir` ✱ | 清单 | `RUN` 递归 `lstat`（名、大小、mtime），只进入真实目录，不跟随链接 | 记录 ≤ 5,000 项；超出记 `entries_unexamined: unknown` |
| | 回执 | `RUN/BATCH_RECEIPT.json` | ≤ 2 MiB，每块 ≤ 64 KiB；核 SHA = c8a2e2e0…；读取中变动则不算完整、不给全文 SHA |
| | plan | `RUN/plan_write.json`：只算 SHA，核 = f3734edf… | 单文件 SHA 上限 64 MiB；不计入哈希组 |
| | stderr | `RUN/shell_write.stderr`：尾部 + 全文 SHA | 文本 64 KiB（标 tail）；单文件 SHA 上限 64 MiB；不计入哈希组 |
| | 回执引用表 | 对回执里每个绝对路径字符串只做文本分类，**不做任何文件系统调用** | 300 行；类别见 §4 |
| `driver_logs` ✱ | 驱动 stdout | `C/driver-run-train-s02-batch-0003-1793357095920211722.stdout.log`：只返回 `batch_id` 等于本批的行，其他行只计数 | 读尾部 ≤ 2 MiB；返回 ≤ 400 行且 ≤ 256 KiB；超限时未读的头部记 `unknown` |
| | 驱动 stderr | 同名 `.stderr.log` | 尾部 64 KiB。**范围：本次运行所有批次共享的日志尾部，不是 0001 独有日志；行内 `scope` 字段写明** |
| `unit_state` ✱ | 单元当前状态 | `systemctl --user show h5-train-s02-batch-0001-202935bb.scope -p LoadState,ActiveState,SubState,Result,ControlGroup,InvocationID,Slice,MemoryMax,MemoryHigh,MemorySwapMax,MemoryCurrent,MemoryPeak,OOMPolicy,OOMScoreAdjust,ManagedOOMMemoryPressure,ManagedOOMMemoryPressureLimit,ManagedOOMSwap,RuntimeMaxUSec,TimeoutStopUSec,KillMode,KillSignal,FinalKillSignal,SendSIGKILL,TasksMax,CPUQuotaPerSecUSec` | 属性不存在则原样记录 |
| `product_0001` ✱ | stat 清单 | `PROD` 顶层列名 + 每项 `lstat`（不读内容，不进入子目录） | 记录 ≤ 5,000 项；超出记 `entries_unexamined: unknown`，整目录合计给 `null` |
| | `checker_plan.json` | 内容 + 全文 SHA | 64 KiB；超限或读取中变动都不给全文 SHA；不计入哈希组 |
| | **点名文件哈希组** | `supervisor_receipt*.json`、`checker.*`、`gate_report.json`、`expected_set.json`、`verification.json`：记状态；存在时只算 SHA，不返回内容 | 名字输出 ≤ 32 个；≤ 32 个文件；**实际读取合计 ≤ 256 MiB**；单文件 ≤ 64 MiB。规则见 §5、§6 |
| `journal_user` ✱ | 单元或关键词 | `journalctl --user --boot=<id> --no-pager -o short-iso-precise W -g '<U>|oom|OOM|Out of memory|Killed|killed|SIGKILL|memory pressure'` | ≤ 800 行；boot 不明则整节 `not_checked` |
| | 单元 JSON | `journalctl --user --boot=<id> --no-pager -o json --user-unit=h5-train-s02-batch-0001-202935bb.scope W` | ≤ 400 行 |
| `journal_system` ✱ | 内核关键词 | `journalctl --boot=<id> --no-pager -k -o short-iso-precise W -g 'oom|OOM|Out of memory|Killed process|oom_reaper|<U>'` | ≤ 400 行；无权则记错误原文 |
| | oomd | `journalctl --boot=<id> --no-pager -u systemd-oomd -o short-iso-precise W -g '<用户关键词>'` | ≤ 400 行 |
| | 用户管理器 | `journalctl --boot=<id> --no-pager _SYSTEMD_UNIT=user@<uid>.service -o short-iso-precise W -g '<用户关键词>'` | ≤ 400 行 |
| | 窗口关键词 | `journalctl --boot=<id> --no-pager -o short-iso-precise W -g '<用户关键词>|user@<uid>'` | ≤ 400 行 |
| | dmesg | `dmesg -T`：只在失败 boot 等于当前 boot 时执行；只保留窗口内且命中 `oom|OOM|Out of memory|Killed process|oom_reaper` 的行 | ≤ 200 行；时间戳不可靠则跳过；不作精确时间证明 |
| `ledger_status` ✱ | 配置核对 | `C/serial_config_c2r_v4_1.json`：核 SHA = 0dc9a652…、`endpoint` = 绑定值；不符或读取中变动则跳过 | 8 MiB |
| | 账本 | UNIX socket `P/runtime/cross_stage_scheduler_v1/scheduler.sock`：路径组件逐级校验后才连接 | 只返回 token 675f6a5d… 的行（带三态 `token_row_state`）与 `stages.autobot_h5` |
| `done` | 末行 | — | — |

`<U>` = `h5-train-s02-batch-0001-202935bb\.scope`。`<用户关键词>` = `<U>|oom|OOM|Out of memory|Killed|killed|SIGKILL|memory pressure`。若 `-g` 不可用，脚本内做同样过滤，未命中的行只计数。

## 3. 不读

- `0.h5`、`file_list.pkl`、`provenance.jsonl`：不读、不哈希、不反序列化。
- `native.log`、`writer_identity.json`、`full_sample.json`、`identities.json`：只有 stat。
- `RUN` 里不在清单上的文件：只进清单。
- 其他批次（含旧 0003、0003-r2、0004、0005）、本批的其他 run、`…-autobot-sample-gate`、其他 `driver-run-*`、`progress.jsonl`、其他配置。
- 回执引用的上游场景和其他路径。
- 进程扫描、`oomctl`、oomd 配置、`timedatectl`、其他用户的任何东西、系统日志全文。

## 4. 白名单与拒绝规则（与 fix1 相同）

`guard` 先按文本判断名字，再校验路径；不解析链接去比较。

| 位置（文本精确相等） | 可打开的文件 |
|---|---|
| `RUN/` | `BATCH_RECEIPT.json`、`plan_write.json`、`shell_write.stderr` |
| `PROD/` | `checker_plan.json`；匹配 `supervisor_receipt*.json`、`checker.*`、`gate_report.json`、`expected_set.json`、`verification.json` 的文件 |
| `C/` | 上述驱动日志两个文件名；`serial_config_c2r_v4_1.json` |

可列目录只有 `RUN` 和 `PROD`。

- 路径必须是规范绝对路径，不含 `..`。
- `check_components` 从 `/` 起逐级 `lstat`，任何一级是符号链接都拒绝该项；不现场放宽，不重连补查。账本 socket 路径也走这一步。
- 最后一级必须是常规文件（目录清单要求目录，账本要求 socket）；FIFO 等在打开前拒绝。
- 打开后用 `fstat` 核对设备号和 inode。
- 身份常量与 `IDENTITY_SHA256` 不符时，一切批次读取都拒绝。

cgroup 文件不走 `guard`：路径来自校验过的 `ControlGroup`，最后一级用 `lstat` 判断。`/etc/timezone` 和 `/proc`、`/sys` 下的固定路径也不走 `guard`，其中 `/etc/timezone` 若是链接会被跟随。

回执引用表的类别：`on_read_list`、`in_scope_not_on_read_list`、`never_read`、`scope_root`、`out_of_bounds_not_followed`；都只做文本分类。

状态：`present` / `confirmed_absent` / `read_failed` / `not_checked`（含义同 fix1）。

## 5. 全文 SHA 的读取规则（`safe_sha`，第 355 行）

1. 打开前 `lstat` 取大小。超过上限：只 stat，不打开，`bytes_read` 为 0。
2. 无缓冲打开（`buffering=0`），所以 `bytes_read` 就是实际读到的字节。
3. 读取循环（第 370 行）**最多读到打开前的大小**，文件在同一 inode 上增长也不会多读。
4. 读完再 `fstat`（第 380 行）。大小变了、mtime 变了、读到的字节数不等于原大小，都**不发布 SHA**。
5. 读取失败：不发布 SHA，保留已读字节数。

适用于哈希组和 `plan_write.json`、`shell_write.stderr`。回执、`checker_plan.json`、配置经 `read_capped`（第 311 行）读取，同样在读后复核；有变动则 `complete: false`、`changed_during_read: true`，不给全文 SHA。

**限制：** 第 4 步之后的变动查不出来；mtime 精度以内的同大小改写也可能查不出。

## 6. 哈希组的单项与汇总（第 909、993 行）

每个 `named_sha` 行带 `sha_state`（`complete` / `not_checked` / `read_failed`）、`incomplete_reason`、`bytes_read`。

| `incomplete_reason` | 含义 | `sha_state` |
|---|---|---|
| `over_remaining_budget` | 大小超过哈希组剩余额度；只 stat，未打开 | `not_checked` |
| `over_file_cap` | 大小超过单文件 64 MiB；只 stat，未打开 | `not_checked` |
| `refused` | 被 `guard` 拒绝（链接、非常规文件等） | `not_checked` |
| `read_failed` | 打开或读取失败（含校验路径时失败），错误原文同行记录 | `read_failed` |
| `changed_during_read` | 增长、截断或改写 | `read_failed` |

`named_hash_summary` 字段：`files_attempted`、`bytes_read`（实际读取，含没取得 SHA 的那些）、`bytes_hashed`（只算完整 SHA）、`matched_not_hashed`、`incomplete`（名字 + 原因，≤ 32 行）、`incomplete_reason_counts`（全部计数，另含 `hash_group_limit_reached`）、`listing_problem`、`bytes_cap`、`bytes_cap_scope`。

**`complete` 为 true 的条件：** 没有任何未完成项，且清单完整（或产物根确认不存在，此时没有应检查项）。

- 预算按 `bytes_read` 扣减。读到一半失败或变动的字节也算。
- `checker_plan.json` 不在哈希组内，它有自己的 `complete`。

## 7. 只读审查表（`token_scan` 对最终脚本的结果）

| 项 | 结果 |
|---|---|
| `open()` | 2 处，都是只读：第 312 行 `open(path, 'rb')`（`read_capped`）；第 368 行 `open(path, 'rb', buffering=0)`（`safe_sha`） |
| `subprocess.Popen(` | 1 处（第 525 行），参数列表，无 shell；只能经 `run_cmd`，先过白名单 |
| 命令白名单 | `nvidia-smi`、`date`、`uname -r`、`systemctl show`、`systemctl --user show`、`journalctl`、`dmesg -T` |
| 代入命令的值 | 整数 uid；符合 `BOOT_ID_RE` 的 boot id。`ControlGroup` 只作 cgroup 文件路径，且先过 `check_cgroup` |
| `socket.socket(` / `.sendall(` | 各 1 处；第 1108 行 `s.sendall(STATUS_REQUEST)`，内容 `{"op": "status"}\n` |
| 禁用 token 命中 | 0。新增 `iter(lambda`（无字节上限的读取循环）；fix1 脚本过不了这个扫描 |
| CL87 旧标识命中 | 0 |
| 身份常量对 `poll_011` | 8 项常量、4 项派生全部相等 |

审计日志见 `evidence\local_tests_fix2\remote_fixture_*.audit.json`。

## 8. 本地 runner（SSH 之前的步骤，未执行真实路径）

`run_c2r_0001_readonly_fix2.py` 的顺序与 fix1 相同：

1. `evidence\check\attempt_*` 已存在则退出 4。
2. 全 SHA 绑定（29 项，新增 fix2 附言）、身份对 `poll_011`、token 与旧标识扫描、`py_compile`、stdin SHA = 607087f1…；任一不符退出 3。
3. 只读列出本机连接相关进程和 VPN；没有 `--confirmed` 就退出 5，不建 attempt。
4. 建唯一的 `attempt_01`。
5. 一次 SSH，超时 900 s（前台上限 600 s，需后台运行）；从 PowerShell 运行。失败或不明都不重试、不清目录。

批准行常量仍取提示第 3 行；用户给的 P2 批准行如用词不同，只改 runner，stdin SHA 不变。
