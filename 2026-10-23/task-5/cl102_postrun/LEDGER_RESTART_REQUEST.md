# 执行申请：账本服务恢复（CL105，一次 SSH）

2026-11-06 本地起草，未连接服务器。本文件不构成批准。依据 `PROMPT_CL105_ledger_restart_local.md`（`8d8e2e0d…`）；用户 2026-11-06 11:57 裁定第③点（`plan_2026-10-31_first_training/RULINGS_2026-11-06_1157_repack.md`）。P＝`/mnt/disk1/thsxw/unitraj_av2_v1`，L＝`P/runtime/cross_stage_scheduler_v1`。

## 1. 批准行与绑定
- 批准行：`批准 CL105：账本服务恢复（一次 SSH）`
- stdin＝`cl102_postrun/ledger_restart.py` 原样字节（10,769 B，223 行，LF，ASCII）。stdin SHA-256：`c725847a3ffff8c4d7597ec8392d96663993cd34f8e782a187d69b07580896c1`
- 测试 `cl102_postrun/tests/test_ledger_restart.py`：`85d55081c56655984127c794ee1a6bd0edd76b9cfeb517edc2d8152917079d7d`
- 脚本 223 行，比 CL102 副本读（130 行）长。

## 2. 一次 SSH 的命令
发送前在本机新建 `cl102_postrun\evidence\ledger_restart\attempt_01\`，重算 stdin SHA，与上面一致才发。在 PowerShell 里用 `cmd` 转发，保证 stdin 字节不被改写：
```
cmd /d /s /c "ssh -i C:\Users\12254\.ssh\id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts -o HostKeyAlgorithms=ssh-ed25519 -o ConnectTimeout=15 thsxw@10.4.42.243 /usr/bin/python3 -B -I -S - < D:\Codex\2026-10-23\task-5\cl102_postrun\ledger_restart.py 1> D:\Codex\2026-10-23\task-5\cl102_postrun\evidence\ledger_restart\attempt_01\stdout.jsonl 2> D:\Codex\2026-10-23\task-5\cl102_postrun\evidence\ledger_restart\attempt_01\stderr.txt"
```
只发一次：不重试、不重连、不发信号、不清理。无论退出码是什么，都不在同一批准下再发。

## 3. 退出码
| 码 | 含义 | 服务器状态 |
|---|---|---|
| 0 | 全部做完，第 6、7 步核对全部相等 | 新服务在运行 |
| 3 | 改名之前按规则停下（原因在 stdout 倒数第二行 `stop`） | 什么都没改 |
| 4 | 服务已应答 status，但第 6 或第 7 步有不等（看 `checks` 行） | 新服务在运行，不停 |
| 5 | 改名之后、得到 status 之前停下（含 60 s 内无应答、进程先退出） | socket 已改名；`cl105_restart/` 已建；进程可能已起或已退出，看 `started`／`no_status` 行 |
| 1 | 未预期错误（看 stderr 的 traceback） | 看 stdout 最后一行停在哪一步；若已有 `started` 行，服务可能在运行 |
| 255 | SSH 未连上 | 什么都没改 |

## 4. 远端步骤（顺序固定，与 PROMPT 第 1 节对应）
1. `nvidia-smi`（返回码非 0 即停）；`/proc/sys/kernel/random/boot_id`、`uptime -s`、uid；另记录 `production_entry.py`、`cross_stage_ledger.py`、`production.json` 三个文件的 SHA-256（只记录、不判定；D0 时为 f5da443d／0ac22a28／123d9714，见 `LEDGER_SERVICE_RESTART_FACTS.md` §1）。
2. 前提（只读，任一不符即停，退出码 3）：
   - 扫 `/proc`：本账号（uid 相同）的进程里，argv 含 `serve` 且某参数 basename 为 `production_entry.py` 的，一个都不能有；
   - `L/scheduler.sock` 必须存在且 lstat 为 socket；
   - `ss -xlH` 没有任何一行以该路径为字段（`ss` 返回码非 0 也停）；
   - 原库、`-wal`、`-shm` 必须是普通文件，大小与 SHA-256 等于副本读值：109,772,800 B `fb1f776a…dbf9`；4,124,152 B `6383b28f…ef55`；32,768 B `3cf4bd40…8d4bd`（`LEDGER_COPY_READ_REPORT_attempt_02.md` §3）；
   - `L/cl105_restart` 不能已存在（PROMPT 第 4 步要求它是新的；提前到改名前检查，免得改名后才停）。
3. 改名：目标 `L/scheduler.sock.stale-<UTC %Y%m%dT%H%M%SZ>`，已存在即停；`os.rename`，不删除。时间戳取服务器时钟（比本机慢约 236 s）。
4. `mkdir L/cl105_restart`；`O_EXCL` 新建 `scheduler.stdout`、`scheduler.stderr`；一次 `Popen(['/usr/bin/python3','-B','P/code/task_CL98_ledger_autobot_training/production_entry.py','--config','P/configs/task_CL98_ledger_autobot_training/production.json','serve'], stdin=DEVNULL, start_new_session=True, close_fds=True, cwd=L/cl105_restart)`。argv 与 D0 逐字相同（`cl98_server_test_d0_tools/d0_rev3/evidence/d0r2_execute/attempt_01/PAYLOAD.json:208-215`）。
5. 每 0.5 s 看一次 socket，出现后发 `{"op": "status"}`；上限 60 s；进程先退出也停（退出码 5，附两份日志末 4,000 字符）。不启动第二次。记录全部阶段的 cap／fixed_overhead／committed／reserved、全部 HELD 行、正式运行一行、free／inflight／reserve。
6. 核对：`autobot_training` committed 1,881,268,224、reserved 0；正式运行一行 COMMITTED、actual_written_bytes 196,386,816；HELD 只有 `973eb53b534e4845af2ae608751484f2` 一行。
7. 对原库 `file:…?mode=ro` + `PRAGMA query_only=ON`（WAL 由 SQLite 读入）算 canonical SHA 与各表行数，算法同 `held_exception.py`（8ad80b12）:13-35,87-88；须等于 `6fba1ac2…55cd` 与 2068／4／264719／2／2065。
8. 输出新服务 PID、是否仍在、start_ticks、socket lstat；输出 `checks` 行与 `done`。

status 只读：`status()` 只做 SELECT 与 df（`cross_stage_ledger.py` 81af7620 :579-588）；L1 补丁 0ac22a28 只在 :218 加了一行预算常量，status 不变（补丁本体可从 D0 PAYLOAD 的 `payload_fields.patched_ledger` 解出，本次已解出并核对 SHA＝0ac22a28，`diff` 只有这一行）。已有库启动时 `_initialize` 只核 schema 与 config 身份，不插入 events（:313-318；`ledger_initialized` 事件只在新建库分支 :312）。

## 5. 读写清单
| 对象 | 动作 |
|---|---|
| `nvidia-smi`、`uptime -s`、`ss -xlH` | 运行，只读 |
| `/proc/sys/kernel/random/boot_id`、`/proc/*/cmdline`（本账号）、`/proc/<新PID>/stat` | 读 |
| 三个代码／配置文件 | 读字节算 SHA |
| `L/cross_stage_ledger.sqlite3`、`-wal`、`-shm` | 第 2 步读字节算 SHA；第 7 步 SQLite `mode=ro` 读（只读连接，不 checkpoint）。服务本身打开库后会改写 `-shm`，可能追加 WAL（由服务进程，不是本脚本） |
| `L/scheduler.sock` | lstat；**改名**为 `scheduler.sock.stale-<UTC>`；不删除 |
| `L/scheduler.sock`（新） | 由新服务创建；本脚本只连接一次发 `status`（第 5 步可能在 socket 未就绪时多次尝试连接） |
| `L/cl105_restart/`（新建） | 写：`scheduler.stdout`、`scheduler.stderr`（由服务写入）；也是新服务 cwd |
| 新服务进程 | 启动一次；不发信号、不停止 |
| 他人进程、训练作业 | 不碰 |
| 本机 `cl102_postrun/evidence/ledger_restart/attempt_01/` | 写：stdout.jsonl、stderr.txt |

## 6. 需要知道的
- **cwd 与 D0 不同**：D0 用旧守护进程 cwd `L/launch_v1_2_held_recovery_retry1_20261024_121342`；PROMPT 只规定 argv，本脚本用新建的 `L/cl105_restart`。配置里路径全是绝对路径（`D0_EXECUTE_BINDING_v2.json` 的 `new_config_b64` 解码），所以[推断] cwd 不影响行为。若要与 D0 一致，需改脚本并重算 SHA。
- **存活**：新进程在独立会话里，但仍在本次 SSH 的 session scope 内，账号无 linger（D0 同样情况，事后服务一直在到服务器重启）。SSH 结束后是否存活，本次读不到；下次服务器操作前需再看。
- 改名用「先查目标不存在、再 `os.rename`」，两步之间有极小的竞争窗口（Linux `rename` 会覆盖已存在的目标）。
- 第 2 步原文件读完到第 3 步改名之间，若有人改动库文件，本脚本发现不了；第 7 步的 canonical SHA 会反映结果。
- 第 7 步与服务并发读：服务在本次期间不应有写入（只调 status、无其他客户端），但若有训练或 H5 作业此时连接账本写入，canonical SHA 会不等（退出码 4）。
- 第 1 步三个代码／配置文件缺失会抛 FileNotFoundError（退出码 1，什么都没改）。

## 7. 本地测试（正好 3 条，合成夹具）
WSL `python3` 3.10.12（与服务器 3.10 同主版本），`tests\` 下 `python3 -B -W ignore -m unittest -v test_ledger_restart`，3 条均通过（`Ran 3 tests … OK`）。Windows Python 3.9 无 `AF_UNIX`，夹具建不出 socket 文件，不能在 Windows 跑。夹具：临时目录里的三份合成字节文件，一个 bind 后关闭、无人监听的真实 Unix socket 文件；进程扫描与 `ss` 换成替身；`Popen` 是 mock，三条都断言它没被调用、socket 仍在原名、没有新的 `.stale-` 名、`cl105_restart` 没建。
1. `test_1_precondition_not_met_stops_without_rename_or_start`：两个子例——已有 serve 进程；`ss` 有监听行 → 停。
2. `test_2_original_sha_differs_from_copy_read_stops`：`-wal` 改一个字节（大小不变）→ 停。
3. `test_3_rename_target_exists_stops`：预先放好同名目标 → 停，目标内容未被覆盖。

没测到：第 1 步与第 4–8 步（真实启动、status 应答、canonical 读、`/proc` 扫描与 `ss` 的真实输出解析）。

## 8. 另列：恢复后新数据额度的待定项（只列，不申请）
- **计入哪个阶段**：重排数据约 480 GB（PROMPT 所给数），计入现有 `autobot_h5` 还是新阶段——待定。新阶段需要改配置；而已有库绑定配置身份（`_initialize` :313-318，config 不同即拒绝启动），D0 当时是用迁移事务加阶段的，即又一次停服、迁移、重启。
- **上限与已提交能否容纳**：D0 配置里 `autobot_h5` cap 1,100,000,000,000 B、fixed_overhead 4,294,967,296 B（`D0_EXECUTE_BINDING_v2.json` `new_config_b64` 解码；当前配置 123d9714 本体本地未核）。准入条件是 committed＋reserved＋fixed＋本次 ≤ cap（:370-378）。`autobot_h5` 当前 committed／reserved 本地没有读数（副本读只输出了 `autobot_training`），以第 5 步 status 读数为准；其中 HELD 行 `973eb53b…` 的 1,073,741,824 B 仍计在 `autobot_h5` 的 reserved 里。
- **4 TB 空间底线**：`reserve_free_bytes` 4,000,000,000,000（同一配置）；准入条件是 free − inflight_unwritten − 本次 ≥ 4 TB（:380-391），free 由服务按 `shutil.disk_usage(P)` 现读。参考读数：11-06 `df -h` 对 `/mnt/disk1` 为 15T 总、7.8T 已用、6.6T 可用（`IO_DIAG_FETCH_REPORT_02.md:79`，`-h` 取整）。是否保留旧 H5 与新 H5 并存（并存期间要多占约 480 GB）——待定；核算以第 5 步 status 的 `current_free_bytes`、`inflight_unwritten_bytes` 为准。
- 预占请求按 `allocation_quantum_bytes` 4096 与每产物 margin 65,536 B（同一配置）计——单次预占大小怎么分批，待定。
