# 账本服务重启事实（CL102 postrun，本地只读）

2026-11-06 整理。只读本地文件，未连接服务器。路径相对 `D:\Codex\2026-10-23\task-5\`，括号内为文件 SHA-256 前 8 位（本次重算）。P＝`/mnt/disk1/thsxw/unitraj_av2_v1`，L＝`P/runtime/cross_stage_scheduler_v1`。本文只写事实，不写恢复方案。

## 1. 现在的服务怎么起来的（D0，2026-10-31 23:46）

- [已核] 启动命令（argv）：`/usr/bin/python3 -B P/code/task_CL98_ledger_autobot_training/production_entry.py --config P/configs/task_CL98_ledger_autobot_training/production.json serve`。见 `cl98_server_test_d0_tools/d0_rev3/evidence/d0r2_execute/attempt_01/PAYLOAD.json:208-215`（6591f4bd）；报告 `cl98_server_test_d0_tools/d0_rev3/D0_EXECUTION_REPORT_CL_v0_98.md:57`（1a002546）。
- [已核] 启动方式：D0 远端脚本中一次 `subprocess.Popen(argv, stdin=DEVNULL, stdout/stderr 写入 L/d0_cl98/scheduler.stdout|stderr, cwd=旧守护进程 cwd, start_new_session=True)`，见 `cl98_server_test_d0_tools/d0_rev3/remote_d0r2_execute.py:350-358`（29326bc6）。cwd＝`L/launch_v1_2_held_recovery_retry1_20261024_121342`，见 `d0_rev3/D0_EXECUTE_BINDING_v2.json:32`（f973d521）。
- [已核] 是手动启动的脱离进程，不是 systemd 单元：新进程在独立会话里，但仍在本次 SSH 的 session scope 内，账号无 linger（`D0_EXECUTION_REPORT_CL_v0_98.md:64`；`d0/D0_EXECUTION_REQUEST_DRAFT.md:63`（7a9bccba））。旧守护进程的 cgroup 是 `/user.slice/user-1000090.slice/session-17825.scope`（`D0_EXECUTE_BINDING_v2.json:31`）。账本的 systemd 单元文件：未找到。
- [已核] 进程身份：PID 2553001，start_ticks 693863649（`D0_EXECUTION_REPORT_CL_v0_98.md:34,56`）。启动时父进程是 D0 远端脚本 2552946；SSH 结束后的父进程未读（同文件 :60）。SSH 结束后是否存活未读（同文件 :5,64）。
- [已核] 用户：账号 thsxw（`PAYLOAD.json:20`），uid 1000090（`D0_EXECUTE_BINDING_v2.json:36-41`，为旧守护进程读数；新进程由同一账号的 SSH 启动）。解释器 exe `/usr/bin/python3.10`（同文件 :33，旧进程读数）。
- [已核] socket：`L/scheduler.sock`（`PAYLOAD.json:27`）；Unix socket，权限 0o600（`D0_EXECUTE_BINDING_v2.json:61-65`；代码 `chmod S_IRUSR|S_IWUSR`，见下 §3）。重启后路径不变（`D0_EXECUTION_REPORT_CL_v0_98.md:59`）。
- [已核] 数据库：`L/cross_stage_ledger.sqlite3`（`PAYLOAD.json:28`）；WAL／SHM 为同目录 `cross_stage_ledger.sqlite3-wal`、`-shm`（`d0/READ_WRITE_LIST_D0.md:36,49`（3907a51f））。备份 `L/d0_cl98/cross_stage_ledger.sqlite3.before_d0`（`PAYLOAD.json:206`；报告 :31）。
- [已核] 服务端代码：账本文件为 L1 补丁 `0ac22a28…`（`d0/FINAL_SHA_D0.txt:10`）；配置 `123d9714…`（`D0_EXECUTE_BINDING_v2.json:45`）。补丁后文件本体在本地：未找到（本地只有补丁前 81af7620，见 §3）。

## 2. 更早的启动（先例）

- [已核] 2026-10-24 12:13（CST）旧守护进程 893054 由 `task_D_v0_11_sync_evidence_recovery/code/launch_scheduler_detached.py`（cf4bfa85）启动：`fork` 后子进程 `setsid`、`chdir(run_dir)`、stdin `/dev/null`、stdout/stderr 写 run_dir、`execv`（:34-60）；回执 `task_D_v0_13_.../server_results/launch_v1_2_held_recovery_retry1_20261024_121342/launch.json:1-18`（d4660764），argv 为 `task_C_cross_stage_ledger_v1_2` 代码＋`task_C_cross_stage_ledger_v1_0` 配置。
- [已核] 该次启动后 PPID=1、无 TTY，是 SQLite、WAL、SHM 与新 socket 的唯一打开者（`task_D_v0_13_.../reports/REPORT.md:23`（59d748c2））。
- 10-24 之前最早一次启动的命令与工具：未找到（本次检索范围为 task-5 下各目录）。

## 3. 代码层面：启动、socket、WAL

依据补丁前账本 `cl98_server_test_d0_tools/d0/evidence/d0_preflight/attempt_01/files/code/cross_stage_ledger.py`（81af7620）与 `production_entry.py`（f5da443d）。L1 补丁对 81af7620「只加一行」（`d0/D0_EXECUTION_REQUEST_DRAFT.md:53`）；补丁后的行号未核。

- [已核] `production_entry.py serve` 直接调用 `serve(LedgerConfig.load(...))`（production_entry.py:217-221）。
- [已核] 打开数据库：`sqlite3.connect(ledger_path)`，随后 `PRAGMA journal_mode=WAL`、`synchronous=FULL`、`foreign_keys=ON`（cross_stage_ledger.py:253-257），再 `_initialize()`（:258）。
- [已核] `_initialize`：库已存在时只核 `schema_version` 与 `metadata.config_json` 是否等于当前配置身份，不符即拒绝（:313-318）；`verify_existing_at_start` 的遗留占用核对只在新建库时执行（:288-302）。
- [已核] socket：路径已存在（含符号链接）即拒绝启动，报 `socket path already exists; inspect the previous scheduler`（:641-642）；绑定后 chmod 0600（:643-644）。只有 `serve_forever` 的 `finally` 会关库并删除 socket（:648-654）。
- [已核] 守护进程没有关闭接口；SIGINT 走 `finally`，SIGTERM 默认处理不走，socket 会残留（`plan_2026-10-31_first_training/D0_APPLICATION_DRAFT_v0.md:37`（929a1962），标注为[推断]）。断电或机器重启时进程的退出方式：未找到。
- 代码对启动时遗留 WAL 的显式处理（checkpoint、截断、校验）：未找到。代码里没有 SQLite checkpoint 语句（检索 `wal` 只有 :255 的 PRAGMA；`checkpoint` 的 3 处 :381、:432、:481 是写入额度的业务用语）。遗留 WAL 在下次打开时由 SQLite 库自身处理，这一点本地文件里没有记录。

## 4. 重启后 WAL 如何处理（已有记录）

- [已核] D0 正常停服（一次 SIGINT）后：约 1 s 内进程与 socket 消失；`-wal`、`-shm`、`-journal` 都不存在，视图 confirmed（`D0_EXECUTION_REPORT_CL_v0_98.md:27,30`）。
- [已核] D0 工具规则：停服后旁路文件（WAL 等）仍在、不可读或在变化，就停下，不 checkpoint、不删文件、不解析 WAL（`d0_rev3/remote_d0r2_execute.py:3,299-302`）；批准原文也不批准 checkpoint、删除 WAL 或额外恢复（`cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_D0R3_exec_Tpack_rev.md:30`（e297b6a3））。修订版申请写明「退出后 WAL 是否清空未知」（`d0_rev2/D0R2_EXECUTION_REQUEST_DRAFT.md:34`（e4254712））。
- [已核] 读库方式：`mode=ro&immutable=1`，另记 `-wal`、`-shm`、`-journal` 大小（`d0/READ_WRITE_LIST_D0.md:36`）。
- [已核] 11-05 19:08 账本专读：socket Errno 111；非空 WAL 4,124,152 B；未采用主库数据，返回 unconfirmed（`plan_2026-10-31_first_training/HANDOFF_TO_REVIEWER_2026-11-06.md:462`（7c02b2a0））。实验室重启时间为转述、未核（同文件 :41）。
- 服务器重启（非正常停服）后 WAL 应如何处理的既定规则：未找到。

## 5. 有没有登记过「重启后核对」

- [已核] D0 计划 L4：脱离方式启动后回读 `status`，核三项：新阶段上限、旧 HELD 仍计费、其余阶段不变（`D0_APPLICATION_DRAFT_v0.md:29`）。执行记录：6 项存活核验全为 true、`other_stages_unchanged=true`（`D0_EXECUTION_REPORT_CL_v0_98.md:46-50`）。重启后等待 `status` 上限 60 s（`d0/READ_WRITE_LIST_D0.md:12`）。
- [已核] 10-24 重启先例：重启前后核对业务记录 canonical SHA 不变（`35919e93…`，8／11／8,815／3／2 行），见 `task_D_v0_13_.../reports/REPORT.md:23`；重启前三项前提（无同 EUID serve 进程、`ss -xlH` 无监听、`connect_ex` 得 111）后把旧 socket 改名、不删除（同文件 :9-21）。前一次（v0.12）因旧 socket 仍在而启动失败（`task_D_v0_12_held_preserving_gate_recovery/REPORT.md:10-12`（883e4bb3））。
- [已核] D0 报告写明下一次服务器操作要先看 2553001 还在不在（`D0_EXECUTION_REPORT_CL_v0_98.md:5`）。
- 针对「服务器重启／断电之后」的核对步骤（boot_id 变化、遗留 socket、遗留 WAL）：未找到。`cl94_ledger_a_entrypoint_rev/LEDGER_ADAPTATION_PLAN_A.md:90`（f4635a89）只写 L4「用新文件与新配置重启，须确认无其他客户端在用」；`task_D_v0_27_production_contract/D_EXTERNAL_APPROVAL_CONTRACT.md:33,63`（8cafaf71）为 `scheduler_restart: false`、「不重启服务」，没有重启后核对条目。
- `boot_id` 只在 D0 预检／绑定中记录（`D0_EXECUTE_BINDING_v2.json:9`，`7658771b-…`），作为重读一致性条件，不是重启后核对步骤。

## 6. 无法从本地判断的

- 当前（重启后）服务器上 `scheduler.sock` 文件是否残留、2553001 是否存在、WAL 是否仍为 4,124,152 B：本地无读数。
- L1 补丁后账本文件的逐行内容：本地未找到文件本体，§3 行号以 81af7620 为准。
