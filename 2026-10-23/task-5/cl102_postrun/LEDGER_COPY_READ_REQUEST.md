# 执行申请：账本副本只读读取（CL102，一次 SSH）

2026-11-06 本地起草，未连接服务器。本文件不构成批准。P＝`/mnt/disk1/thsxw/unitraj_av2_v1`，L＝`P/runtime/cross_stage_scheduler_v1`。

## 1. 批准行与绑定
- 批准行：`批准 CL102：账本副本只读读取（一次 SSH）`
- stdin＝`cl102_postrun/ledger_copy_read.py` 原样字节（5,972 B，LF，ASCII）。stdin SHA-256：`7e37cb1d85642ac6cee5e3376817c7735d2d81b0b44ea4d92ec24df1001f463c`
- 测试文件 `cl102_postrun/tests/test_ledger_copy_read.py`：`2a22bbb2e481bef8e1cd595fdc5c613efacb5033d69f4d1323bf50820e1de03a`
- 脚本 130 行，超出「约 100 行」的目标。

## 2. 一次 SSH 的命令
在 PowerShell 里用 `cmd` 转发，保证 stdin 字节不被改写（PowerShell 5.1 管道会改编码和换行）：
```
cmd /d /s /c "ssh -i C:\Users\12254\.ssh\id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts -o HostKeyAlgorithms=ssh-ed25519 -o ConnectTimeout=15 thsxw@10.4.42.243 /usr/bin/python3 -B -I -S - < D:\Codex\2026-10-23\task-5\cl102_postrun\ledger_copy_read.py 1> D:\Codex\2026-10-23\task-5\cl102_postrun\evidence\ledger_copy_read\attempt_01\stdout.jsonl 2> D:\Codex\2026-10-23\task-5\cl102_postrun\evidence\ledger_copy_read\attempt_01\stderr.txt"
```
发送前本机重算 stdin SHA，与上面一致才发。证据目录需事先在本机新建。只发一次：不重试、不重连、不发信号、不清理。退出码：0 完成；3 按规则停下（原因在 stdout 最后一行）；1 未预期错误（看 stderr）；255 SSH 未连上。

## 3. 远端步骤（顺序固定）
1. `nvidia-smi`，返回码非 0 即停。
2. 读 `/proc/sys/kernel/random/boot_id`，运行 `uptime -s`。
3. 读 `/proc/2553001/stat`：是否存在，存在时记 start_ticks（D0 登记为 693863649）。
4. `lstat L/scheduler.sock`：是否存在、类型（是否 socket）、大小。**不连接。**
5. 原件 `L/cross_stage_ledger.sqlite3`、`-wal`、`-shm`：各记 inode、大小、mtime，计算 SHA-256。主库不存在或不是普通文件即停；`-wal`、`-shm` 不存在时记为 absent，不复制。
6. `mkdir P/runtime/task_CL102_ledger_copy_read`，已存在即停（此时尚未复制任何文件）。
7. 逐个复制到该目录（`xb` 独占新建、fsync）。复制时边读边算 SHA，复制后回读副本 SHA；三者（复制前、复制中、副本）不全相同即停。三份都复制完后，再核原件 inode／大小／mtime 与第 5 步相同，不同即停。
8. 只打开副本：`file:…?mode=ro`、`PRAGMA query_only=ON`、`PRAGMA integrity_check`，读出全部表（`sqlite_%` 除外）。输出：
   - `autobot_training` 的 budgets 行（上限、固定开销）；已提交＝该阶段 artifacts 的 `actual_allocated_bytes` 之和；已预占＝该阶段 ACTIVE／HELD 预占的 `reserved_bytes` 之和（与账本 `_budget_usage` 的定义一致，`d0/evidence/d0_preflight/attempt_01/files/code/cross_stage_ledger.py:347-359`，81af7620）；
   - task_id `autobot_training:formal-s20261006-main` 的预占行全字段（task_id 规则见 `cl99_formal/rev10/src/entry_ledger.py:115`）；
   - 全部 HELD 行；
   - 各表行数与业务记录 canonical SHA，算法同 task D v0.12/v0.13 `held_exception.py:13-35,87-88`（8ad80b12）。
9. 读完后再算一次副本 SHA（`copies_after_read`）。

## 4. 读写清单
| 对象 | 动作 |
|---|---|
| `nvidia-smi`、`uptime -s` | 运行，只读 |
| `/proc/sys/kernel/random/boot_id`、`/proc/2553001/stat` | 读 |
| `L/scheduler.sock` | 只 `lstat`；不连接、不删、不改名 |
| `L/cross_stage_ledger.sqlite3`、`-wal`、`-shm`（原件） | `stat` 与只读打开读字节；不用 sqlite 打开，不 checkpoint，不删，不改名 |
| `P/runtime/task_CL102_ledger_copy_read/`（新建） | 写：三份副本。sqlite 只读打开副本时可能改写或新建副本的 `-shm`（必要时 `-wal`），只在这个目录内；读完后的 SHA 另记 |
| 本机 `cl102_postrun/evidence/ledger_copy_read/attempt_01/` | 写：stdout.jsonl、stderr.txt |
| 账本服务、训练作业、其他进程 | 不碰：不启动、不停止、不发信号 |

## 5. 需要知道的
- 新目录写入约等于原件大小之和：D0 时主库 109,670,400 B（`cl98_server_test_d0_tools/d0_rev3/D0_EXECUTION_REPORT_CL_v0_98.md:29`），11-05 的 WAL 4,124,152 B（`HANDOFF_TO_REVIEWER_2026-11-06.md:462`），当前大小未知。这部分写入**不在账本预占内**（服务不在，也无法预占），是否接受请一并裁定。
- PID 2553001 存在或 socket 是活的 socket，脚本**只记录、不停下**；若服务实际在写，第 7 步的原件一致性核对会让它停下。
- `integrity_check` 不是 `ok` 时只记录，不停下，结果照常输出，由审查方判断。
- 副本里的 WAL 由 SQLite 在打开时读入；WAL 末尾不完整的帧会被 SQLite 忽略（[推断]，SQLite 自身行为，未在本地文件里找到记录）。所以读出的是「最后一次完整提交」的状态。
- 结果只反映复制那一刻的磁盘状态，不说明服务能否重启，也不处理原件。

## 6. 本地测试（2 条，在 `tests\` 下 `python -B -W ignore -m unittest -v test_ledger_copy_read`，Windows Python 3.9.13 的真实 sqlite3，合成数据，均通过）
- `test_reads_the_commits_in_a_nonempty_wal`：合成库先 checkpoint，再提交两行，这两行只在 WAL 里（不读 WAL 的 `immutable=1` 读原件主文件看不到）。副本读出了这两行：正式预占为 COMMITTED、4,294,967,296／169,660,416，HELD 行、阶段上限、已提交、已预占都对。
- `test_stops_when_a_copy_does_not_match_its_original`：把副本回读 SHA 换成全 0，脚本停下，副本读取没有执行。
- 没测到：`main()` 里服务器专有的部分（nvidia-smi、`/proc`、`uptime`、真实路径），以及 Linux 上的 Python 3.10。
