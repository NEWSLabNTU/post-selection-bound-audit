# CL105：账本服务恢复（本地准备，服务器一次 SSH 另批）

依据：用户 2026-11-06 11:57 裁定（`plan_2026-10-31_first_training\RULINGS_2026-11-06_1157_repack.md`，第③点）；`cl102_postrun\LEDGER_SERVICE_RESTART_FACTS.md`；`cl102_postrun\LEDGER_COPY_READ_REPORT_attempt_02.md`（副本读：canonical SHA `6fba1ac259d1b7dd0eb2baa06d8e0add291661c0c8c7da42269263af72bf55cd`，各表行数 artifacts 2068、budgets 4、events 264719、metadata 2、reservations 2065；原库 `fb1f776a…`、`-wal` `6383b28f…`）。

## 0. 工作要求
1. 只建第 3 节列出的文件；不改任何已有文件。
2. 代码短而直接；出错就抛出并写清原因。不确定就停，写出证据（文件＋行号）。
3. 不连接服务器。交付后停止。

## 1. 远端脚本 `ledger_restart.py` 的行为（按顺序，任一步不符即停并输出原因）
1. `nvidia-smi`；记录 boot_id、`uptime -s`。
2. 前提核对（全部满足才继续）：本账号没有任何 `production_entry.py … serve` 进程；`L/scheduler.sock` 存在且为 socket、无进程监听（`ss -xlH` 无该路径）；原库、`-wal`、`-shm` 的大小与 SHA 等于副本读时的值（库 `fb1f776a…`、wal `6383b28f…`）——不等即停，说明有人动过。
3. 残留 socket：用 `os.rename` 改名为同目录 `scheduler.sock.stale-<UTC 时间戳>`（目标已存在即停）；不删除。
4. 启动：与 D0 完全相同的 argv（`/usr/bin/python3 -B …/production_entry.py --config …/production.json serve`），`Popen(start_new_session=True)`，stdin `/dev/null`，stdout/stderr 写入新的 `L/cl105_restart/`（已存在即停）。
5. 等待 socket 出现（上限 60 s），然后只调用 `status`：记录全部阶段的上限、已提交、已预占、固定开销，全部 HELD 行，`autobot_training:formal-s20261006-main` 一行。
6. 核对：`autobot_training` 已提交＝1,881,268,224、已预占＝0；正式运行一行 COMMITTED、written 196,386,816；HELD 只有 token `973eb53b…` 一行。不等就报告（服务已起来，不停服务）。
7. canonical SHA：服务起来后，按 v0.13 方法用 `mode=ro` 对原库（含 WAL）算一次 canonical SHA 与各表行数，须等于副本读的值；不等就报告。
8. 输出新服务的 PID、start_ticks，以及 socket 的 lstat。
- 不写账本业务记录（只调 status），不 checkpoint，不删除任何文件，不发信号，不碰他人进程。

## 2. 测试（只写这 3 条，夹具合成）
1. 前提不满足（已有 serve 进程或 socket 有监听）→ 停止，不改名、不启动。
2. 原库 SHA 与副本读值不同 → 停止。
3. 改名目标已存在 → 停止。

## 3. 交付文件，目录 `cl102_postrun\`
`ledger_restart.py`、`tests\test_ledger_restart.py`、`LEDGER_RESTART_REQUEST.md`（批准行、stdin SHA、一次 SSH 的读写清单、退出码含义）、`FINAL_SHA_CL105.txt`。
报告另列：恢复后**新数据额度**的待定项——重排数据约 480 GB 计入哪个阶段（`autobot_h5` 或新阶段）、该阶段上限与已提交是否容纳得下（以第 5 步 status 读数为准）、4 TB 空间底线核算。只列，不申请。
