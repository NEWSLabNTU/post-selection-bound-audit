# CL v0.87 只读审查表（SSH 前，按远端脚本最终版逐条列出）

依据：提示 v2 §3.1「只读保证」，以及批准附言第 4 条「实际读取操作和命令清单须在 SSH 前审过，绑定最终 stdin SHA，报告保留审查表」。

## 0. 绑定

| 文件 | SHA-256 |
|---|---|
| `remote_forensics_0003.py`（远端脚本，经 stdin 送入；**= stdin SHA**） | `0e9cfadf111e7fc3d8416e93a9d841254d847b114e2814ac9097835a22c9dcc5` |
| `run_forensics_0003.py`（本地 runner；`EXPECTED_STDIN_SHA` 常量即上一行） | `e80c95b9ae7c9eec4abab7eebd142d1b94e90c5b3551e2b77197f106c9e4efea` |
| `snapshot_old_evidence.py`（旧证据逐文件 SHA 清单，runner 前后各算一次） | `ca3fc0966664c79c7884784f73f2035dbc9e1145f862c14c796ed0f6672418bf` |
| `tests\test_remote_forensics_0003.py` | `0c3ccb2f4b49fd678058577dd6c2244681b5a721b8db92bd1e530c06f8d6c64d` |
| `tests\test_run_forensics_0003.py` | `f7b215ceed3d64d3543ee9e125ae304de6d558d2efc9304d2dcd38b0cfe730e8` |

远端脚本的基本性质：
- 1,004 行，纯 ASCII，LF 行尾。
- 在本机 Python 3.9.13 上 `py_compile` 通过，在 WSL Ubuntu 22.04 的 Python 3.10.12 上实际运行通过（夹具）。服务器解释器版本未知，由 P2 第 2 节 `python` 字段记录。

**runner 禁用 token 扫描**（`token_scan`）：
- 结果：禁用 token 命中 0。
- `subprocess.Popen(`、`socket.socket(`、`.sendall(` 各恰好 1 处。
- 全部 `open(` 调用的模式只有 `'rb'`。
- 唯一的 `s.sendall(STATUS_REQUEST)` 发送常量 `b'{"op": "status"}\n'`。
- 禁用 token 全表见 runner 的 `FORBIDDEN_TOKENS`：写模式字面量、`os.remove/unlink/rename/replace/mkdir/makedirs/chmod/chown/utime/truncate/write/open/kill/system/popen/exec*/spawn*/fork`、`shutil`、`signal.`、`shell=True`、`subprocess.run/call/check_*`、`eval(`、`exec(`、`pathlib`、`write_text`、`write_bytes`、`tempfile`、`ctypes`、`fcntl`、`mmap`、`sudo`、`.kill(`、`.terminate(`、`.send_signal(` 等。
- 该扫描只是辅助防误；真正的审查是下面各表。

## 1. 文件打开（`open()`，共 2 处，均为 `'rb'`）

| 行 | 调用 | 用途 |
|---|---|---|
| 162 | `with open(path, 'rb') as fh:`（`read_capped`） | 全部有上限的文件读取都经此函数：读 ≤ cap 字节；`tail` 时先 `seek` 到 `size − cap` |
| 629 | `with open('%s/%d/status' % (PROC, pid), 'rb') as fh:`（`proc_uid`） | 读 `/proc/<pid>/status`（≤ 64 KiB），只解析 `Uid:` 行判定属主 |

**经 `read_capped` 读取的路径**：P、C、H5 见提示 §3.2；`<uid>` 为 `os.getuid()`。

| 节 | 路径 | 上限 / 方向 |
|---|---|---|
| 2 identity_time | `/etc/timezone`（存在时）、`/proc/sys/kernel/random/boot_id`、`/proc/uptime`、`/etc/os-release`、`/proc/self/cgroup`、`/proc/swaps` | 各 64 KiB，head |
| 4 batch_control_dir | `C/train-s02-batch-0003/run-1793324090858532204/BATCH_RECEIPT.json` | 2 MiB，head，分块 ≤ 64 KiB（base64） |
| 4 | 同目录其余每个常规文件，按 `os.listdir` 实名，不假定文件名 | 64 KiB，tail |
| 5 driver_logs | `C/driver-run-train-s02-batch-0002-1793324090620804401.stdout.log` | 2 MiB，超限取 tail，分块 ≤ 64 KiB |
| 5 | 同名 `.stderr.log` | 64 KiB，tail |
| 5 | `C/progress.jsonl` | 2 MiB，head（输出第 14、15 行与总行数） |
| 6 product_0003 | `H5/train-s02-batch-0003-autobot-full/native.log` | 头 20 行（64 KiB head）与尾 120 行（64 KiB tail） |
| 6 | 同目录 `writer_identity.json` | 64 KiB |
| 6 | 同目录 `provenance.jsonl` | 末 2 行（8 KiB tail） |
| 6 | **`0.h5` 与其余文件** | **不打开**，只 `lstat` |
| 7 own_processes | 仅本账号进程的 `/proc/<pid>/stat`、`/proc/<pid>/cgroup`、`/proc/<pid>/maps`（≤ 16 MiB），以及命中引用或 cgroup 含 UNIT 时的 `/proc/<pid>/cmdline` | 64 KiB / 16 MiB |
| 8 unit_and_manager | `/etc/systemd/oomd.conf`、`/etc/systemd/oomd.conf.d/*`、`/usr/lib/systemd/system/user@.service.d/*.conf`、`/etc/systemd/system/user@.service.d/*.conf`、`/usr/lib/systemd/system/user-.slice.d/*.conf`、`/etc/systemd/system/user-.slice.d/*.conf`（存在者） | 合计 64 KiB |
| 9 cgroup_memory | 三级 cgroup 目录（及仍存在时的 `…/app.slice/h5-train-s02-batch-0003-22dd2d1e.scope/`）下的 `memory.events`、`memory.events.local`、`memory.oom.group`、`memory.max`、`memory.high`、`memory.swap.max`、`memory.swap.events`、`memory.current`、`memory.peak`、`memory.pressure`、`memory.stat`、`pids.max`、`pids.events` | 各 64 KiB |
| 9 | 同上目录的 `cgroup.procs` | 2 MiB，只输出行数，不输出 PID |
| 9 | `/proc/pressure/memory|io|cpu`、`/proc/meminfo`、`/proc/loadavg`、`/proc/sys/vm/overcommit_memory` | 各 64 KiB |
| 12 ledger_status | `C/serial_config_c2_v4_1.json`（只取 `endpoint`，须等于绑定配置 b8515647 的 endpoint，否则本节 skipped） | 8 MiB |

## 2. 只读元数据调用（不打开文件内容）

| 调用 | 行 | 对象 |
|---|---|---|
| `os.lstat` | 218、247、254、279、552、609、611 | 批次控制目录树、产物目录条目、对照目录条目（不跟随符号链接） |
| `os.walk(root, onerror=errors.append)` | 249 | `C/train-s02-batch-0003/` 递归清单（≤ 5,000 条，错误逐条记录） |
| `os.listdir` | 269、276、610、645、667、742 | `C/`、`C/train-s02-batch-0002/`、RUN 目录、产物目录、两个对照产物目录、`/proc`、本账号进程的 `/proc/<pid>/fd`、systemd drop-in 目录 |
| `os.readlink` | 669 | 本账号进程的 `/proc/<pid>/fd/<n>` |
| `os.fstat` | 163 | 已打开（`'rb'`）的文件 |
| `os.path.lexists` / `os.path.isdir` | 445、735、739、800、842 | 存在性判断 |
| `os.getuid` / `os.geteuid` / `os.getpid` / `pwd.getpwuid` / `socket.gethostname` / `time.*` | 第 2 节 | 身份与时间（Python 取得，不调 `whoami`/`hostname`） |

## 3. 子进程命令（共 1 处 `subprocess.Popen`，经 `run_cmd`）

`run_cmd`（第 339–372 行）的执行方式：
- 先过 `allowed()`：`argv[0..k]` 须等于 `WHITELIST` 中某一前缀，任一参数（或其 `=` 之前部分）不得在 `FORBIDDEN_ARGS` 中（`kill`、`start`、`stop`、`restart`、`reset-failed`、`daemon-reload`、`daemon-reexec`、`set-property`、`--rotate`、`--flush`、`--vacuum-*`、`-c`、`-C`、`--clear`、`-n`、`-f` 等）。不通过就抛 `ValueError`，不执行。
- 以参数列表 `Popen(argv, stdin=DEVNULL, stdout=PIPE, stderr=PIPE, close_fds=True)` 运行，不用 shell。
- 子进程环境为原环境加 `LC_ALL=C`、`SYSTEMD_PAGER=`（空）。
- 以 `selectors` 读到 EOF，再 `wait()`。**不设超时**，所以脚本从不向任何进程（包括它自己的子进程）发信号。
- stdout 按行保留至行数或字节上限（head）；给出过滤器时，未命中的行只计数，不保存、不输出。stderr 保留 ≤ 64 KiB。

下表 `B` 为 `--boot=<failure_boot>`，`W` 为 `--since '2026-10-30 10:00:00' --until '2026-10-30 11:40:00'`。

| # | 节 | 行 | argv（逐项） | 代入值 | 上限 / 过滤 |
|---|---|---|---|---|---|
| 1 | 1 | 425 | `nvidia-smi` | — | 64 KiB |
| 2 | 1 | 426 | `nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv` | — | 64 KiB |
| 3 | 2 | 443 | `date +%Y-%m-%dT%H:%M:%S%z %Z` | — | 64 KiB |
| 4 | 2 | 444 | `timedatectl show` | — | 64 KiB |
| 5 | 2 | 461 | `uname -r` | — | 64 KiB |
| 6 | 2 | 463 | `systemctl --version` | — | 64 KiB |
| 7 | 2 | 464 | `unshare --version` | — | 64 KiB |
| 8 | 2 | 465 | `systemd-run --version` | — | 64 KiB |
| 9 | 2 | 473 | `free -b` | — | 64 KiB |
| 10 | 3 | 482 | `journalctl --user --list-boots --no-pager` | — | 400 行 / 256 KiB |
| 11 | 3 | 482 | `journalctl --list-boots --no-pager` | — | 400 行 / 256 KiB |
| 12 | 8 | 761 | `systemctl --user show h5-train-s02-batch-0003-22dd2d1e.scope -p LoadState,ActiveState,SubState,Result,ControlGroup,InvocationID,Slice,MemoryMax,MemoryHigh,MemorySwapMax,MemoryCurrent,MemoryPeak,OOMPolicy,OOMScoreAdjust,ManagedOOMMemoryPressure,ManagedOOMMemoryPressureLimit,ManagedOOMSwap,RuntimeMaxUSec,TimeoutStopUSec,KillMode,KillSignal,FinalKillSignal,SendSIGKILL,TasksMax,CPUQuotaPerSecUSec` | 单元全名（常量） | 64 KiB |
| 13 | 8 | 762 | `systemctl --user list-units --all --no-pager h5-*` | — | 64 KiB |
| 14 | 8 | 763 | `systemctl --user show -p Version,DefaultOOMPolicy,DefaultOOMScoreAdjust,DefaultMemoryPressureThresholdUSec,DefaultMemoryPressureWatch,DefaultTimeoutStopUSec,DefaultTasksMax` | — | 64 KiB |
| 15 | 8 | 777 | `systemctl --user show app.slice -p LoadState,ActiveState,ControlGroup,MemoryMax,MemoryHigh,MemorySwapMax,MemoryCurrent,ManagedOOMMemoryPressure,ManagedOOMMemoryPressureLimit,ManagedOOMSwap,OOMPolicy,TasksMax` | — | 64 KiB |
| 16 | 8 | 782 | `systemctl show user@<uid>.service -p LoadState,ActiveState,SubState,ControlGroup,MemoryMax,MemoryHigh,MemorySwapMax,MemoryCurrent,ManagedOOMMemoryPressure,ManagedOOMMemoryPressureLimit,ManagedOOMSwap,OOMPolicy,OOMScoreAdjust,TasksMax` | uid（整数） | 64 KiB |
| 17 | 8 | 784 | `systemctl show user-<uid>.slice -p LoadState,ActiveState,ControlGroup,MemoryMax,MemoryHigh,MemorySwapMax,ManagedOOMMemoryPressure,ManagedOOMMemoryPressureLimit,ManagedOOMSwap,TasksMax` | uid（整数） | 64 KiB |
| 18 | 8 | 786 | `systemctl show -p Version,DefaultOOMPolicy,DefaultOOMScoreAdjust` | — | 64 KiB |
| 19 | 8 | 787 | `systemctl show systemd-oomd.service -p LoadState,ActiveState,SubState,ExecMainStartTimestamp` | — | 64 KiB |
| 20 | 8 | 701 | `oomctl dump` | — | 内存中至多 4 MiB；**输出只含全局头部与路径含 `user-<uid>.slice` 的分支（≤ 64 KiB），其他分支按标题计数** |
| 21 | 10 | 861 | `journalctl --user B --no-pager -o short-iso-precise W -g 'h5-train-s02-batch-0003-22dd2d1e\|oom\|OOM\|Out of memory\|Killed\|killed\|SIGKILL\|memory pressure'` | boot id | 800 行 / 256 KiB；附言第 3 条：只输出命中行 |
| 22 | 10 | 863 | `journalctl --user B --no-pager -o json --user-unit=h5-train-s02-batch-0003-22dd2d1e.scope W` | boot id | 400 行 / 256 KiB |
| 23 | 10 | 873 | 与 #21 同一查询 | boot id | 400 行 / 256 KiB（提示 v2 第三条；附言第 3 条使第一条与之同模式） |
| 24 | 11 | 923 | `journalctl B --no-pager -k -o short-iso-precise W -g 'oom\|OOM\|Out of memory\|Killed process\|oom_reaper\|h5-train-s02-batch-0003-22dd2d1e'` | boot id | 400 行 / 256 KiB |
| 25 | 11 | 925 | `journalctl B --no-pager -u systemd-oomd -o short-iso-precise W` | boot id | 400 行 / 256 KiB |
| 26 | 11 | 931 | `journalctl B --no-pager _SYSTEMD_UNIT=user@<uid>.service -o short-iso-precise W` | boot id、uid | 400 行 / 256 KiB |
| 27 | 11 | 934 | `journalctl B --no-pager -o short-iso-precise --since '2026-10-30 11:10:00' --until '2026-10-30 11:20:00' -g 'h5-train-s02-batch-0003-22dd2d1e\|oom\|OOM\|Out of memory\|Killed\|SIGKILL\|memory pressure\|user@<uid>'` | boot id、uid | 400 行 / 256 KiB |
| 28 | 11 | 945 | `dmesg -T` | — | **只在故障 boot = 当前 boot 时执行**；脚本内只保留 10:00–11:40 且命中 `oom\|OOM\|Out of memory\|Killed process\|oom_reaper` 的行（≤ 200 行），记录缓冲区最早时间戳；任一行时间戳不可解析即整项 `skipped` |

**`-g` 的回退**（第 375–385 行）：`-g` 查询返回非 0 且 stderr 表明不支持模式匹配（`pattern`、`pcre`、`unrecognized option`、`invalid option`）时，才去掉 `-g` 重跑同一查询，在脚本内用同一正则（区分大小写）过滤整行。未命中行只计数，不保存、不输出；回退原因与首次尝试的 stderr 一并记录。

**故障 boot 未确定时**（附言第 1 条）：#21–#28 一律不执行。第 10、11 节各输出一行 `{"section": ..., "skipped": true, "reason": "failure_boot undetermined"}`；不改用当前 boot、全部 boot 或更宽窗口。

## 4. socket（唯一一次发送）

| 行 | 操作 | 内容 |
|---|---|---|
| 965–967 | `socket.socket(AF_UNIX, SOCK_STREAM)`；`settimeout(60)`；`connect(ENDPOINT['path'])` | 路径为常量 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/scheduler.sock`（= 绑定配置 b8515647 的 `endpoint.path`）；服务器配置的 endpoint 与之不等则不连接 |
| 968 | `s.sendall(STATUS_REQUEST)` | `b'{"op": "status"}\n'`（与 `poll_c2.py` 第 75 行逐字节相同；也等于 `ledger_client.py` 第 34 行对 `status` 的编码） |
| 969 | `s.makefile('rb').readline(64 MiB)` | 只读一行响应。输出只含 `ok`、`inflight_unwritten_bytes`、`stages.autobot_h5`、三个 token 的行、非终态行（`state` ∈ ACTIVE/HELD）按 state 的计数；其余行内容不输出 |

## 5. 代入值与校验（附言第 4 条）

| 值 | 来源 | 校验 | 用在 | 校验不通过 |
|---|---|---|---|---|
| `uid` | `os.getuid()`（整数） | 整数，以 `%d` 格式化 | #16、#17、#26、#27 的单元名；cgroup 模板路径；`oomctl` 输出过滤 | — |
| `boot_id` | `/proc/sys/kernel/random/boot_id` 或 `--list-boots` 输出中的 32 位十六进制 | `BOOT_ID_RE`：32 位十六进制或带连字符的 UUID；去连字符后作为 `--boot=<id>` 一个参数 | #21–#27 | `failure_boot` 记为 `undetermined`，第 10、11 节 skipped |
| `ControlGroup` | #15、#16、#17 的 `systemctl show` 输出 | `check_cgroup`：等于 `/user.slice/user-<uid>.slice` 或以其加 `/` 开头；不含 `..`；不含空白与 shell 元字符（`CG_BAD`） | 只作为 `/sys/fs/cgroup` 下的读取路径，不进入任何命令 | 该级 cgroup 输出 `skipped` 并记录原值 |

任何远端文本都不作为命令或参数执行。命令中出现的其他值都是脚本常量。

## 6. 执行方的实现取舍（照实列出，供审）

1. **日志字节上限**：v2 只给日志行数上限（800/400/200）；执行方另设每条命令 stdout 256 KiB 的字节上限（`LOG_BYTES`）。一般小节文本仍为 64 KiB。超限一律 `cap_hit: true`、`head`。
2. **`/user.slice/user-<uid>.slice` 本级的 ControlGroup**：附言写「须以 `/user.slice/user-<uid>.slice/` 开头」，而该 slice 自身的 ControlGroup 没有后续路径段。执行方把「等于 `/user.slice/user-<uid>.slice`」视为满足前缀；其余两级必须以其加 `/` 开头。
3. **ControlGroup 取不到**（命令失败或输出无该属性）：按 uid 模板路径读，标 `path_source: template_uid`。取到但校验不过：该级 skipped，记录原值。
4. **故障 boot = 当前 boot 的判定**：在 v2 条件（当前 boot 起始早于 10:54:18，且 list-boots 无更晚的 boot）之外，还要求当前 boot 出现在至少一份可读的 list-boots 输出中，用来确认解析有效。否则记 `undetermined`。
5. **dmesg 时间戳可靠性**：任一行无可解析时间戳，或缓冲区第一行无时间戳，即整项 `skipped` 并说明。输出附注：dmesg 墙钟时间不作精确时间证明，最早时间戳不单独证明窗口完整。
6. **进程属主判定**：按 v2 §3.2 第 7 节原文，读每个 `/proc/<pid>/status` 的 `Uid` 行（第一个值，即实际 uid）。非本账号进程只计数（`other_users: "out_of_scope"`），不再读它的任何文件。
7. **账本 endpoint**：与 `poll_c2.py` 第 72–74 行相同，从服务器上的 `serial_config_c2_v4_1.json` 读取，但必须与绑定配置 b8515647 的 endpoint 相等，否则不连接。
8. **非终态**：ACTIVE、HELD，与 `d_parent.py` 第 171 行、`serial_driver.py` 第 843 行、`poll_c2.py` 第 79 行一致。
9. **超限方向**：`BATCH_RECEIPT.json` 超 2 MiB 取首部；驱动 stdout 日志超 2 MiB 取尾部，因为第 3 批的行在末尾。
10. **`timedatectl show`** 在白名单内。读取属性时，systemd 可能经 D-Bus 按需激活 `systemd-timedated`，这是 systemd 的行为，不改任何设置。
11. **证据文件名**：提示 v2 写 `stderr.txt`，`cl83_4` 的同义文件名是 `stderr.raw`；按提示用 `stderr.txt`，内容为原始字节。
12. **runner 在第 3 步额外停止的条件**（只收紧）：带 `--confirmed` 时，若本机只读列表显示以下任一情况，退出 5，不建 attempt 目录：
    - VPN `NEWSLAB442` 未 Connected；
    - 到 10.4.42.243 的路由不经 `NEWSLAB442`；
    - 有 ssh、plink、putty 等客户端进程；
    - 有命令行含 `10.4.42.243` 或 `thsxw@` 的进程；
    - 有到服务器的 TCP 连接；
    - `ssh` 不解析为 `C:\Windows\System32\OpenSSH\ssh.exe`（Git Bash 的 ssh 会被拒）。
13. **会前确认的落实**：runner 不能读会话。
    - 第一次运行不带 `--confirmed`：列出并保存清单后退出 5。
    - 用户在本会话确认后，执行方把确认原话逐字作为 `--confirmed` 参数再运行一次；runner 重做第 1–3 步，原话写入 `PAYLOAD.json`。

## 7. 本地夹具测试（SSH 前；四类结果）

- 位置：`evidence\local_tests\`。远端：`remote_fixture_tests.summary.json`（4e3da477…）与控制台输出。runner：`runner_tests.summary.json`（520ae8fe…）。
- 远端脚本，WSL Ubuntu 22.04、Python 3.10.12、非 root 用户：**51/51 通过**。三个场景如下。
  - **A**：故障 boot = 当前 boot，`-g` 可用。
    - 成功：`writer_identity.json` `complete: true`、`cap_hit: false`。
    - 缺失：驱动 `.stderr.log` 与 `dev-v1-autobot-full` 不存在，记 `FileNotFoundError`、errno 2，后续各节照常。
    - 无权限：`chmod 000` 的文件与 cgroup `memory.stat` 记 `PermissionError(13, 'Permission denied')`，逐字记录且继续。
    - 超限：`shell_write.stderr` 100 KiB，取 tail 64 KiB，`complete: false`、`cap_hit: true`、`head_or_tail: tail`。
    - 其他：`native.log` 头 20 行、尾 120 行；dmesg 只留窗口内命中行并记最早时间戳；持有产物文件的进程被识别，并且只对它记 cmdline；oomctl 他人分支只计数；账本只给三行 token 与计数；白名单拒绝 `systemctl --user kill`、`systemctl stop`、`rm`、`journalctl --vacuum-size=1`、`dmesg -C`、`sh -c`、`oomctl`（无子命令）。
  - **B**：boot 未确定，第 10、11 节各一行 `skipped`，`reason` 为 `failure_boot undetermined`；除 list-boots 外无 journalctl 调用，无 dmesg 调用。
    - 超限：`BATCH_RECEIPT.json` 2.25 MiB 取首部 2 MiB，32 块、逐块 SHA 相符、拼接等于原文首部，未声称整文件 SHA。驱动日志取尾部 2 MiB。
  - **C**：故障 boot = 列表中覆盖窗口的较早 boot（非当前 boot）；`-g` 不可用，回退为脚本内过滤，未命中行只计数；dmesg 因非当前 boot 跳过。
  - 每个场景都检查：每行 JSON 可解析、各节顺序与 §3.2 相同、末行为 `done`、夹具目录前后无新增或变化的条目（名、类型、大小、mtime、mode）、账本请求字节为 `{"op": "status"}\n`、哨兵文本未出现在输出中、所有实际调用的命令都在白名单内。
  - 测试过程中修正了两个脚本缺陷：`item()` 的参数名与 `name=` 关键字冲突；`FORBIDDEN_ARGS` 未覆盖 `--opt=value` 形式。修正后重跑全部通过；本表绑定的是修正后的最终版。
- runner，Windows Python 3.9.13，ssh、列表与 `which` 注入，证据根为临时目录：**19/19 通过**。
  - 授权行不符，或 `--confirmed` 缺原话：退出 2。
  - stdin SHA 不等于审查值：退出 3。
  - 未确认：保存列表、退出 5、无 attempt 目录。
  - 已确认但 VPN 断开、有 ssh.exe、有进程指向服务器、有 TCP 连接、或 ssh 解析为 Git ssh：退出 5，不发 SSH。
  - 成功：恰好 `attempt_01` 与 6 个文件；一次 SSH，argv 等于 `poll_c2.py` 第 22–25 行，stdin 为脚本，超时 900 s；`PAYLOAD.json` 记确认原话与 stdin SHA。
  - 已有 attempt 时再运行：退出 4，不发 SSH。
  - 255 无输出：退出 1，记 `note_255`。本地超时：退出 1，记 `note: local timeout`，保留部分 stdout。退出码 0 但无 `done`：退出 1。
  - 植入的违规 token 能被扫描检出；真实脚本扫描干净。
