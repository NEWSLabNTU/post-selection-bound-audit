# CL v0.90 P2 完整读取清单与只读审查表（修正版）

绑定：最终 stdin SHA `725c04ea21b27e7647acfea11cad5d8eb1a3be901d61e432cb8f52a3c18f81b4`（`remote_c2r_0001_readonly_fix1.py`）。本清单只描述这一版脚本，取代 `READ_LIST_CL90.md`（旧版原样保留）。P2 尚未批准，这些读取都没有执行。

路径约定：`P = /mnt/disk1/thsxw/unitraj_av2_v1`，`C = P/runtime/task_CL75_h5_serial`，`H5 = P/data/h5`，`RUN = C/train-s02-batch-0001/run-1793357096154027779`，`PROD = H5/train-s02-batch-0001-autobot-full`，`W = --since '2026-10-30 23:45:00' --until '2026-10-31 00:10:00'`（服务器时区），`<uid>` = `os.getuid()`。

**相对旧版的变化：** 没有新增取数项。删除 `timedatectl show`。其他读取项不变，变的是路径校验、上限后的处理和状态记录（§3、§4）。

## 1. 按节读取（顺序即输出顺序）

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
| `batch_control_dir` ✱ | 清单 | `RUN` 递归 `lstat`（名、大小、mtime），只进入真实目录，不跟随链接 | 合计 5,000 项；超出记 `entries_unexamined: unknown` |
| | 回执 | `RUN/BATCH_RECEIPT.json` | ≤ 2 MiB，每块 ≤ 64 KiB；核 SHA = c8a2e2e0… |
| | plan | `RUN/plan_write.json`：只算 SHA，核 = f3734edf… | SHA 上限 64 MiB |
| | stderr | `RUN/shell_write.stderr`：尾部 + 全文 SHA | 文本 64 KiB（标 tail）；SHA 上限 64 MiB |
| | 回执引用表 | 对回执里每个绝对路径字符串只做文本分类，**不做任何文件系统调用** | 300 行；类别见 §3 |
| `driver_logs` ✱ | 驱动 stdout | `C/driver-run-train-s02-batch-0003-1793357095920211722.stdout.log`：只返回 `batch_id` 等于本批的行，其他行只计数 | 读尾部 ≤ 2 MiB；返回 ≤ 400 行且 ≤ 256 KiB；超限时未读的头部记 `unknown` |
| | 驱动 stderr | 同名 `.stderr.log` | 尾部 64 KiB。**范围：本次运行所有批次共享的日志尾部，不是 0001 独有日志；行内 `scope` 字段写明** |
| `unit_state` ✱ | 单元当前状态 | `systemctl --user show h5-train-s02-batch-0001-202935bb.scope -p LoadState,ActiveState,SubState,Result,ControlGroup,InvocationID,Slice,MemoryMax,MemoryHigh,MemorySwapMax,MemoryCurrent,MemoryPeak,OOMPolicy,OOMScoreAdjust,ManagedOOMMemoryPressure,ManagedOOMMemoryPressureLimit,ManagedOOMSwap,RuntimeMaxUSec,TimeoutStopUSec,KillMode,KillSignal,FinalKillSignal,SendSIGKILL,TasksMax,CPUQuotaPerSecUSec` | 属性不存在则原样记录 |
| `product_0001` ✱ | stat 清单 | `PROD` 顶层列名 + 每项 `lstat`（不读内容，不进入子目录） | 5,000 项；超出记 `entries_unexamined: unknown`，整目录合计给 `null` |
| | `checker_plan.json` | 内容 + 全文 SHA | 64 KiB；超限不给全文 SHA |
| | 点名文件 | `supervisor_receipt*.json`、`checker.*`、`gate_report.json`、`expected_set.json`、`verification.json`：记状态；存在时只算 SHA，不返回内容 | 名字输出 ≤ 32 个；哈希 ≤ 32 个文件且合计 ≤ 256 MiB，单文件 ≤ 64 MiB；其余只计数并标 `not_checked` |
| `journal_user` ✱ | 单元或关键词 | `journalctl --user --boot=<id> --no-pager -o short-iso-precise W -g '<U>|oom|OOM|Out of memory|Killed|killed|SIGKILL|memory pressure'` | ≤ 800 行；boot 不明则整节 `not_checked` |
| | 单元 JSON | `journalctl --user --boot=<id> --no-pager -o json --user-unit=h5-train-s02-batch-0001-202935bb.scope W` | ≤ 400 行 |
| `journal_system` ✱ | 内核关键词 | `journalctl --boot=<id> --no-pager -k -o short-iso-precise W -g 'oom|OOM|Out of memory|Killed process|oom_reaper|<U>'` | ≤ 400 行；无权则记错误原文 |
| | oomd | `journalctl --boot=<id> --no-pager -u systemd-oomd -o short-iso-precise W -g '<用户关键词>'` | ≤ 400 行 |
| | 用户管理器 | `journalctl --boot=<id> --no-pager _SYSTEMD_UNIT=user@<uid>.service -o short-iso-precise W -g '<用户关键词>'` | ≤ 400 行 |
| | 窗口关键词 | `journalctl --boot=<id> --no-pager -o short-iso-precise W -g '<用户关键词>|user@<uid>'` | ≤ 400 行 |
| | dmesg | `dmesg -T`：只在失败 boot 等于当前 boot 时执行；只保留窗口内且命中 `oom|OOM|Out of memory|Killed process|oom_reaper` 的行 | ≤ 200 行；时间戳不可靠则跳过；不作精确时间证明 |
| `ledger_status` ✱ | 配置核对 | `C/serial_config_c2r_v4_1.json`：核 SHA = 0dc9a652…、`endpoint` = 绑定值；不符则跳过 | 8 MiB |
| | 账本 | UNIX socket `P/runtime/cross_stage_scheduler_v1/scheduler.sock`：路径组件逐级校验后才连接 | 只返回 token 675f6a5d… 的行（带三态 `token_row_state`）与 `stages.autobot_h5` |
| `done` | 末行 | — | — |

`<U>` = `h5-train-s02-batch-0001-202935bb\.scope`。`<用户关键词>` = `<U>|oom|OOM|Out of memory|Killed|killed|SIGKILL|memory pressure`。若 `-g` 不可用，脚本内做同样过滤，未命中的行只计数。

## 2. 不读

- `0.h5`、`file_list.pkl`、`provenance.jsonl`：不读、不哈希、不反序列化。
- `native.log`、`writer_identity.json`、`full_sample.json`、`identities.json`：只有 stat。
- `RUN` 里不在清单上的文件：只进清单。
- 其他批次（含旧 0003、0003-r2、0004、0005）、本批的其他 run、`…-autobot-sample-gate`、其他 `driver-run-*`、`progress.jsonl`、其他配置。
- 回执引用的上游场景和其他路径。
- 进程扫描、`oomctl`、oomd 配置、`timedatectl`、其他用户的任何东西、系统日志全文。

## 3. 白名单与拒绝规则

`guard` 先按文本判断名字，再校验路径；不再解析链接去比较。

| 位置（文本精确相等） | 可打开的文件 |
|---|---|
| `RUN/` | `BATCH_RECEIPT.json`、`plan_write.json`、`shell_write.stderr` |
| `PROD/` | `checker_plan.json`；匹配 `supervisor_receipt*.json`、`checker.*`、`gate_report.json`、`expected_set.json`、`verification.json` 的文件 |
| `C/` | 上述驱动日志两个文件名；`serial_config_c2r_v4_1.json` |

可列目录只有 `RUN` 和 `PROD`。

- 路径必须是规范绝对路径，不含 `..`。
- **`check_components` 从 `/` 起逐级 `lstat`，任何一级是符号链接都拒绝。** 根目录、中间目录、精确文件本身都一样；链接指向哪里不影响判断。账本 socket 路径也走这一步。
- 最后一级必须是常规文件（目录清单要求目录，账本要求 socket）；FIFO 等在打开前拒绝。
- 打开后再用 `fstat` 核对设备号和 inode 与校验时相同，不同则拒绝。
- 身份常量与 `IDENTITY_SHA256` 不符时，一切批次读取都拒绝。

cgroup 文件不走 `guard`：路径来自校验过的 `ControlGroup`，最后一级用 `lstat` 判断，不是常规文件就不读。`/etc/timezone` 和 `/proc`、`/sys` 下的固定路径也不走 `guard`，其中 `/etc/timezone` 若是链接会被跟随（只读这一个系统文件）。

回执引用表的类别：`on_read_list`（已在上表，由固定读取处理）、`in_scope_not_on_read_list`（只记录）、`never_read`（只记录）、`scope_root`、`out_of_bounds_not_followed`（只记录，不跟随）。

## 4. 四种状态

| `state` | 含义 | 何时出现 |
|---|---|---|
| `present` | 确认存在 | 读到，或完整清单里有这个名字 |
| `confirmed_absent` | 确认不存在 | `ENOENT`，或完整清单里没有这个名字 |
| `read_failed` | 无权或读取失败，存在与否未知 | 其他 `OSError`（如 `EACCES`）；清单列举失败；命令找不到 |
| `not_checked` | 未检查 | 被 `guard` 拒绝；超过上限；前提未满足而跳过 |

`exists` 字段与之对应：`false` 只出现在 `confirmed_absent`；`read_failed`、`not_checked` 时为 `null`。点名文件中，未在已检查条目里出现的名字，当清单被截断时是 `not_checked`，不是 `confirmed_absent`。

## 5. 只读审查表（`token_scan` 对最终脚本的结果）

| 项 | 结果 |
|---|---|
| `open()` | 2 处，都是 `'rb'`：第 307 行（`read_capped`）；第 354 行（`safe_sha`） |
| `subprocess.Popen(` | 1 处（第 498 行），参数列表，无 shell；只能经 `run_cmd`，先过白名单 |
| 命令白名单 | `nvidia-smi`、`date`、`uname -r`、`systemctl show`、`systemctl --user show`、`journalctl`、`dmesg -T` |
| 代入命令的值 | 整数 uid；符合 `BOOT_ID_RE` 的 boot id。`ControlGroup` 只作 cgroup 文件路径，且先过 `check_cgroup` |
| `socket.socket(` / `.sendall(` | 各 1 处；第 1052 行 `s.sendall(STATUS_REQUEST)`，内容 `{"op": "status"}\n` |
| 禁用 token 命中 | 0。新增 `timedatectl`、`realpath`、`lexists`、`os.listdir`、`os.walk`；旧版脚本过不了这个扫描 |
| CL87 旧标识命中 | 0 |
| 身份常量对 `poll_011` | 8 项常量、4 项派生全部相等 |

夹具运行时的审计日志（`sys.addaudithook`）另行确认：实际打开和列出的路径都在白名单内，且没有经过任何链接。见 `evidence\local_tests_fix1\remote_fixture_*.audit.json`。

## 6. 本地 runner（SSH 之前的步骤，未执行真实路径）

`run_c2r_0001_readonly_fix1.py` 的顺序与旧版相同：

1. `evidence\check\attempt_*` 已存在则退出 4。
2. 全 SHA 绑定（28 项，新增修正附言）、身份对 `poll_011`、token 与旧标识扫描、`py_compile`、stdin SHA = 725c04ea…；任一不符退出 3。
3. 只读列出本机连接相关进程和 VPN；没有 `--confirmed` 就退出 5，不建 attempt。
4. 建唯一的 `attempt_01`。
5. 一次 SSH，超时 900 s（需在后台运行，前台上限 600 s）；从 PowerShell 运行。失败或不明都不重试、不清目录。

批准行常量仍取提示第 3 行；用户给的 P2 批准行如用词不同，只改 runner，stdin SHA 不变。
