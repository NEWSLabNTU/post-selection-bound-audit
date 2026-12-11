# 执行申请：CL106r2 重排试点（根 0007），一次 SSH 脱离启动

依据：`PROMPT_CL106r1_repack_job_local.md`（`381eb623…`）；审查方对 `REPORT_CL106r1.md` 第一版的 5 条裁定；`PROMPT_CL104r3_CL106r2_fix_local.md`（`460586f5…`）的 B 部分。协议事实见 `REPORT_CL106r1.md` §1。本申请只申请**试点**；其余 19 根另见 `REPACK_REST_REQUEST.md`。状态读取每次另批。

本版为 CL106r3（`PROMPT_CL104r4_CL106r3_fix_local.md` `4add0797…` 的 B 部分），绑定 CL104r4：`FINAL_SHA_CL104r2.txt` 按 r4 修订版重写，为 `9834d109…`；`repack_h5.py` `36560d15…`，`verify_repack.py` `9a38222f…`。

## 1. 批准行
- 启动：`批准 CL106r2：重排试点作业脱离启动`
- 状态读取（每次一批，各自一个 `read_NN`）：`批准 CL106r2：重排试点作业状态读取`

## 2. 命令与 stdin
- 启动：`python run_repack_start.py "批准 CL106r2：重排试点作业脱离启动" --confirmed "<批准原文>"`，在 PowerShell 中运行（`cl104_repack\`）。
- 远端命令：`P/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -`（P＝`/mnt/disk1/thsxw/unitraj_av2_v1`）。
- **启动 stdin SHA-256**：`65b26eab2256870d870fc097bdff196641b186048031a37c919ea173b3dca6ca`（207,371 B；此前的 414adead、2b076e4f、cf1e57e2、8cbec8d9 都作废）。内嵌远端脚本为 `0af50e29…8541`；payload 带 `job_repack.py` `2b177d61…`、`repack_h5.py` `36560d15…`、`verify_repack.py` `9a38222f…`、根表 `8b6c1a8a…`，以及 job.json `8e7904a9…8551`。
- **状态读取 stdin SHA-256**：`9149e1c2a900e0cc8097f65fb8d147047eafedcdeb5ad86392b6bb598a535f5f`（不变）。远端脚本是 `tpack_t7r1/remote_t7_status.py`（`4d016635…`，T7 审定版），逐字节沿用。
- 本机先做步骤 1–3（核绑定、token 扫描、内存编译、stdin SHA、本机清单）；不带 `--confirmed` 时停在第 3 步，退出码 5。SSH 只用一次，不重试，超时 300 s。

## 3. 远端启动做什么（一次 SSH，几秒）
1. 核账号、主机名，以及解释器是否存在。部署目录 `P/code/task_CL106_repack_pilot_s01` 与本次启动锁 `P/runtime/task_CL106_repack/repack.lock.pilot_s01` 都必须不存在。路径不得含符号链接；payload 里各文件的 SHA 须相符。不满足就不写任何东西，`started=false`。
2. 新建部署目录，写入 4 个文件与 `job/job.json`（都是 0444）。写入域与 `P/data/h5_trainorder` 不存在时，各建一个空目录。
3. 用 `start_new_session` 脱离启动 `job_repack.py`，写 `job_started.json`，5 s 后看进程是否仍在。远端不连接账本、不读 H5、不发信号、不删除。

## 4. 作业做什么（脱离后）
- **进程锁**（第一步，r3）：对共同文件 `write_domain/repack.process.lock` 加 `flock(LOCK_EX|LOCK_NB)`，作业进程存续期间一直持有；取不到即 `stopped_locked`。该文件只打开，不截断，不删除。
- **锁记录**（第二步）：用 `O_CREAT|O_EXCL` 创建 `write_domain/repack.lock.pilot_s01`，写入作业身份（阶段、job 目录、部署目录、pid），作业结束也不删除。创建前先看其他 `repack.lock.*`：每个锁所指的作业都必须已经有 `terminal.json`。本锁已存在、别的锁读不出来、或别的锁的作业还没有终态 → `stopped_locked`。
- **预检**（只读）：`nvidia-smi`；客户端 SHA `b048aabe` 与 status；根表、清单 SHA；20 个原根的占用与 SHA；`--order-only`；已有的输出目录必须有 done 记录，记录中的根表与清单 SHA 等于当前绑定值，且账本为 COMMITTED（B6）。
- **根 0007**：
  - 预占之前检查截止时间（B3），已过即 `deadline_before_<根>`，不预占。
  - 读 status，核两道门，**紧接着再查一次截止时间**（r3）→ `reserve`（回复丢失时对账接管：先写身份文件，再写 `reserve_reconciled` 日志）→ **先以排他方式写 `write_domain/reservations/reservation_<根>.json`（task_id、token、R、output_root）并 fsync（B1）**；这一步失败即 `stopped_reservation_record_failed`，附 token。
  - 之后才是 `authorize_write(0, R)` → `repack_h5`（`--max-allocated-bytes R−256 MiB`）→ 两次快照 → `commit` → `verify --root`。
  - CL104r3 的 `ProfileStop`（源形态不合，发生在写任何东西之前）以及建目录之前的 `OverrunStop`（C＋1 MiB > 上限）都按「没有写入的失败」处理，走下面的空目录加 hold；带 `final_over_limit` 的 `OverrunStop` 是在写完之后抛的，文件保留，先量占用再决定是否 hold。
  - 失败证据（r3）：`repack_h5` 出错时，它的 stdout、stderr 留在 `job/repack_<根>.out`；失败记录写入 `OverrunStop.result`：写 file_list 之前的停止，以及 `final_over_limit` 的停止，都在其中带有关闭前后的占用。进度、完成、失败三类记录都带关闭前后的占用（`u_before_close`、`u_after_close`）。
  - 预占之后的任何失败（包括日志写不进去）：先关闭 HDF5。输出根目录不存在时，先建一个空目录（B2），建不成即 `stopped_zero_output_unsettled`。然后量占用：≤R 就 hold，否则 `stopped_overrun_unbillable`。预占之后的每个终态都带上预占身份。
- **吞吐对比**：每轮之前驱逐缓存（读其他根 ≥ 90 GiB），并记录 mincore。
  - **计时开始前一刻再量一次目标文件的 mincore**；≥ 10% 则该轮无效（B5a）。
  - 读的样本数必须恰好是 20,000，且顺序与请求一致，否则无效（B5b）。一个样本都没读到时，速率与百分位记为 null，判为无效，不抛错（r3）。
  - 任一无效 → `pilot_inconclusive`（数据照常写出）；全部有效才是 `pilot_completed`（B5c）。
  - 主指标是每秒样本数；MB/s 只作参考，按各自文件的平均样本字节估算（B5d）。
  - 另报告 0.h5 的关闭增量（B5e）＝`u_after_close − u_before_close`（repack_h5 的输出：0.h5 仍打开、最后一次 flush 之后的 U，与关闭并 fsync 之后的 U），作为 64 MiB 收尾余量的实测依据。file_list 的占用另报：它的 `st_blocks×512`、文件大小，以及 `final_used − u_after_close`。

## 5. 读写清单
| 类别 | 内容 |
|---|---|
| 读 | 账本 `status`；`ledger_client.py`；20 个原根的 `0.h5`、`file_list.pkl`；清单；rev10 代码与配置（`280d7e40…`，沿用已审定版本，SHA 绑定）；驱逐时读其他根约 90 GiB，共两次 |
| 写（账本内计量） | `P/data/h5_trainorder/train-s02-batch-0007-autobot-full/`（失败且什么都没写成时，是一个空目录） |
| 写（账本外，小文件） | 部署目录及其 `job/`（失败时还有 `repack_<根>.out`）；`P/runtime/task_CL106_repack/{done,verify,pilot,reservations}/`；`repack.lock.pilot_s01`；`repack.process.lock`（空文件，首次使用时创建）；`P/data/h5_trainorder/` 空目录 |
| 运行足迹（登记） | DataLoader workers 用到的 `/dev/shm` 与临时目录；全量清单读入内存时的峰值，以试点实测为准 |
| 账本写操作 | 一次 `reserve`、一次 `authorize_write`，之后要么一次 `commit`，要么一次 `hold`；不调用 `close_held`、`extend` |
| 不做 | 不用 GPU，不发信号，不删除、不改名任何文件（锁也不删），不碰原根 |

## 6. 退出码与终态
runner：0 作业已脱离运行；6 未启动；1 SSH 结果不清楚；2 argv；3 本机核对；4 attempt 已存在；5 停在本机清单。作业终态：`pilot_completed`、`pilot_inconclusive`、`stopped_locked`、`stopped_precheck`、`deadline_before_<根>`、`stopped_budget_gate`、`stopped_reservation_busy`、`stopped_reserve_unconfirmed`、`stopped_reserve_mismatch`、`stopped_reservation_record_failed`、`held`、`stopped_hold_unconfirmed`、`stopped_zero_output_unsettled`、`stopped_overrun_unbillable`、`stopped_commit_unconfirmed`、`stopped_commit_state_unexpected`、`verify_failed`、`error`。

## 7. 预计时长（推断）
预检约 33–43 min；0007 约 1–1.5 h，每个 group 之前的 flush 耗时没有测过；吞吐对比约 0.5 h。**合计约 2.2–3 h 或更长（推断）**。

## 8. 只登记、不改（按 PROMPT）
- 收尾元数据 64 MiB、pickle 与目录的分配舍入：以试点 B5e 实测为依据。
- 全量清单内存与 `/dev/shm`、临时目录用量：以试点实测为依据，属正常运行足迹。
- 训练入口（rev10）与状态读取脚本（T7 版 `remote_t7_status.py` 4d016635）：沿用已审定版本，SHA 绑定。
- 账本守护进程 2830719 是否还在：未读；不在时作业停为 `stopped_precheck`。
