# 执行申请：CL106r2 重排其余 19 根，一次 SSH 脱离启动

依据同 `REPACK_PILOT_REQUEST.md`。只应在试点终态为 `pilot_completed`（不是 `pilot_inconclusive`）且用户裁定继续之后申请。本版为 CL106r3，绑定 CL104r4（`FINAL_SHA_CL104r2.txt` `9834d109…`，`repack_h5.py` `36560d15…`，`verify_repack.py` `9a38222f…`）。r3 的各项改动（进程锁、reserve 前再查截止时间、对账时先写身份文件、失败证据、零样本处理）与试点申请 §4 相同。

试点之后有一处本地小改（CL106r2）：检查时限 129,600 s → 172,800 s，启动 stdin 随之改变，各作业代码 SHA 不变。见 `REPORT_CL106r2.md`、`FINAL_SHA_CL106r2.txt`。

## 1. 批准行（B4：须写明上一阶段终态已核）
- 启动：`批准 CL106r2：重排其余 19 根作业脱离启动（上一阶段终态已核）`。用户批准前，须核过试点 `job/terminal.json` 的终态，并在批准原文中写明。
- 状态读取（每次一批）：`批准 CL106r2：重排其余作业状态读取`。

## 2. 命令与 stdin
- 启动：`python run_repack_start.py "批准 CL106r2：重排其余 19 根作业脱离启动（上一阶段终态已核）" --confirmed "<批准原文>"`。
- **启动 stdin SHA-256**：`d917febb53c49503cbbf1a6e2df18457530df9e9f4b12f36609554b769a753cc`（207,355 B；CL106r2 本地改动：检查时限 129,600 s → 172,800 s，只改了 job.json 的 `deadline_s` 一项。此前的 b0e23b32、b3facb3f、f37a7c71、4f3cd80f、d1f1a390 都作废）；job.json 为 `e18d24c4…b2ff`（原为 `dc02b892…1d09`）。
- **状态读取 stdin SHA-256**：`a054957eba4714dfae1dac6f4a7a6c21cdc3251dac641ee4d0a79602f21f135c`（不变）。
- 部署目录 `P/code/task_CL106_repack_rest_s01`；锁 `write_domain/repack.lock.rest_s01`。

## 3. 作业做什么
- **锁**：先对 `repack.process.lock` 取 flock 进程锁（试点作业若仍在运行就取不到，即 `stopped_locked`）。创建 `repack.lock.rest_s01` 之前，`repack.lock.pilot_s01` 所指的试点作业必须已经有 `terminal.json`，否则 `stopped_locked`；本锁已存在也是 `stopped_locked`。将来本阶段若要重启，用新的部署目录与新的锁名（如 `rest_s02`），须另行批准。
- **预检**：同试点。已有目录的根如果记录齐全（done 记录、核对通过、根表与清单 SHA 等于当前绑定值、账本 COMMITTED）就跳过，否则停。
- **每根**：
  - 走一遍 2.2，同一时刻只有一个预占。**每次预占之前**都检查截止时间（包括第一根）：已过即 `deadline_before_<根>`，不预占。
  - 每根做完之后再检查一次：到时而后面还有根，即 `deadline_after_<根>`。检查时限是从作业启动算起的 172,800 s（48 h；CL106r2 由 129,600 s 改来，仍只是检查时限）。
  - 预占身份文件、空根目录 hold、失败处理均同试点。
- 全部完成：`completed_verified`。仍需用户签冻结等价登记，才算接受。

## 4. 读写清单
| 类别 | 内容 |
|---|---|
| 读 | 同试点，但不读 rev10、不做驱逐；每根的原 `0.h5` 读三次：预检 SHA、重写、核对 |
| 写（账本内计量） | 19 个 `P/data/h5_trainorder/<根>/`（失败且什么都没写成时，是空目录） |
| 写（账本外，小文件） | 部署目录及其 `job/`；`write_domain/{done,verify,reservations}/` 下每根各几个文件；`repack.lock.rest_s01` |
| 账本写操作 | 每根一次 `reserve`、一次 `authorize_write`，之后要么一次 `commit`，要么一次 `hold` |
| 不做 | 同试点 |

## 5. 退出码与终态
同试点，但没有 `pilot_*`，另有 `completed_verified`、`deadline_after_<根>`。

## 6. 预计时长（推断）
按试点（根 0007，原 `0.h5` 26,045,494,934 B）实测：
- 预检约 0.6 h（试点为 2,232.7 s）。
- 每根约 2.1 h（7,586 s）：
  - 重排 5,565 s，其中复制 3,335 s，未分项约 2,125 s（flush、close、fsync 等都在其中，没有单独计时）；
  - 核对 1,928 s；
  - 测量 93 s。
- 其余 19 根的原 `0.h5` 共 456,922,733,916 B，约为试点根的 17.54 倍。按字节比例，约 37 h；加预检，共约 37.6 h。
- 检查时限 172,800 s（48 h），到时按 `deadline_before_`／`deadline_after_` 停。

这是推断：按字节线性外推，未计入磁盘竞争和其他用户的负载。

服务器上的 HDF5 是 2.0.0（试点核对输出 `hdf5_version`），本机测试用的是 1.10.7（WSL，h5py 3.6.0）。

## 7. 额度（推断，只列算术）
同上一版：`autobot_h5` 余量 520,994,465,792 B（CL105）；20 根原数据约 483 GB；如果新根占用与原根相近，全部完成后余量约 38 GB。上限余量见 `REPORT_CL106r1.md` §3：上一版按 CL104r2 算出，最小为 1.299%（0001，大小为估值）。CL104r3 的 `group_bound` 对每个 dataset 多计 4 KiB（每个样本 22 个 dataset，即 90,112 B），变长元素按实际读取的长度计（字符串原本就按每个 256 B 计入）。因此每根余量减少约 90,112 B：0001 降为 140,209,420 B（约 1.298%），其余各根仍在 1.59%–1.70% 之间（推断，算法同 §3）。初始化检查要求 C＋1 MiB ≤ 上限，各根上限都在 10 GB 以上，满足。
