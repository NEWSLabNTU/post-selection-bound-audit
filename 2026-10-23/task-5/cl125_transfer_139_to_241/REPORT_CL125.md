# REPORT CL125：训练数据 139 → 241 NVMe（/mnt/evo）＋ 241 正式启动工具（只准备）

- PROMPT `PROMPT_CL125_transfer_139_to_241.md` SHA256 实测 `ab21656b13f07d407fc02f624212514d47cca697af69199d60ad5dcd744cf89c`，与用户消息一致。
- **结论**：A 部分 **DONE**——根 0002–0020 共 19 项拷到 241 `/mnt/evo`，241 上 `sha256sum -c` **40/40 OK**（含 CL116 的根 0001），`h5_stat_241.txt` 40 行已写。第 6 步：B1 已测；**B2 跳过**（GPU1 被他人占用，按规定不等待）。B 部分 `formal_241\` 已准备、本地测试 21/21 OK，**没有运行**。本任务没有启动训练，没有连接 243，没有改动任何密钥。
- 时间均为 +08:00；241 时钟与本机一致（差 1–2 s）。所有远程操作只经 `tool\run_cl125.py`（一次调用一次 SSH，evidence 目录一次性）：launch 1 次、status 6 次、bench 1 次，共 8 次 SSH 到 241；139 只被 241 上的 job 以 `id_pull139` 连接（预检 2 次只读 + 19 次 rsync 发送端）。
- 自动执行中的选择见 `DECISIONS.md`（D01–D17）。

## 1. 输入核对

| 输入 | 结果 |
|---|---|
| PROMPT SHA | 一致 |
| CL118 `tool\expected_h5.sha256` `5c3b7347…`、`launch_139.sh` `8287a525…`、`status_139.sh` `d09d273f…`、`run_cl118.py` `c4881d38…` | 4/4 一致；已复制到 `tool\orig_cl118\`，241 版与原件的差异见 `tool\DIFF_tool_from_cl118.diff` |
| CL118 在 139 已 DONE、verify 40/40 OK（`..\cl123_seed2_139_prep\evidence\verify_139.txt`） | 本地文件 40 行 OK；launch 时又经 241→139 的钥匙只读复核（见第 2 节） |
| 根 0002–0020 合计（按 `h5_stat_139.txt`） | 470,598,864,951 B，与 PROMPT 一致 |
| CL123 `DELIVERY_MANIFEST_CL123.sha256`（`e90002b7…`） | **任务开始时已存在**（无需等待），`sha256sum -c` **594/594 OK** |
| CL123 `tools\bench_139.py` `24f257fc…`、`tools\speed_139.py` `740fb1e7…` | 与清单一致；复制到 `tool\bench_src\orig_cl123\` |
| 种子 2 顺序 manifest（CL123 报告第 4 节 S4，`evidence\order_diag\s4_order\sample_manifest.jsonl`） | `5728b4bcf89553da706a7f347364e90daa7b579e0b4911299d5ec61d00296d96`，与清单一致 |
| CL123 `formal_139\` 9 个文件 | 与清单一致 |
| CL116 报告第 607 行（0002 为截断文件 20,720,058,368 B） | 一致；launch 时 241 上实况相同（见下） |

## 2. 预检原文（`evidence\launch\stdout.txt`，runner rc=0，有结束标记）

```
=== gpu (checked first)
（nvidia-smi 完整表：两张 RTX 5090，驱动 610.57.04）
0, 00000000:02:00.0, 20 MiB, 32607 MiB, 0 %
1, 00000000:04:00.0, 19 MiB, 32607 MiB, 0 %
gpu_uuid, pid, process_name, used_gpu_memory [MiB]
=== host
newslab-server-241
2026-11-10T12:05:22+08:00
=== precheck
--- key test: ssh -n -o BatchMode=yes -o StrictHostKeyChecking=yes -i ~/.ssh/id_pull139 thsxw@10.4.42.139 hostname
rc=0 out=newslab-server139
--- 139 cl118_transfer STATUS and verify.txt (read-only, same key)
DONE
===VERIFY
（40 行 …: OK）
rc=0
status139=DONE verify_lines=40 verify_ok=40
/dev/nvme1n1p1 1967846068224 1222909337600 724915978240  63% /mnt/evo
avail=724915978240 need=570598864951
--- existing roots on 241
drwxr-xr-x 2 thsxw users 4096 Nov  6 23:22 train-s02-batch-0001-autobot-full
drwxr-xr-x 2 thsxw users 4096 Nov 10 00:22 train-s02-batch-0002-autobot-full
-rw-r--r-- 1 thsxw users 20720058368 Jan  1  1970 0.h5        （0002 中唯一的文件，即 CL116 截断件）
roots 0003-0020 absent: yes
```
- 注：`/mnt/evo/thsxw/cl125_transfer` 不存在（否则会先 STOP）。可用空间比 CL123 #87（11:31，744,048,922,624 B）少约 19 GB，是他人写入。

## 3. 启动原文

```
=== write job files
5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db  /mnt/evo/thsxw/cl125_transfer/expected_h5.sha256
c56673448e99e3dfd51859271ab3dbf5585c0d4bf39161948d7ebe5c8d3b7541  /mnt/evo/thsxw/cl125_transfer/job.sh
=== launch
launched_pid=93285
2026-11-10T12:05:22+08:00
=== after 10 s
2026-11-10T12:05:32+08:00
  93285   93285   93285       00:10 Ss   bash /mnt/evo/thsxw/cl125_transfer/job.sh
  93295   93285   93285       00:10 SN   rsync -a --partial --stats -e ssh -i /home/thsxw/.ssh/id_pull139 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 thsxw@10.4.42.139:/mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full/ /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full/
  93296   93285   93285       00:10 SN   ssh -i /home/thsxw/.ssh/id_pull139 … -l thsxw 10.4.42.139 rsync --server --sender -logDtpre.iLsfxCIvu . /mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full/
  93344   93285   93285       00:09 SN   rsync -a --partial --stats -e ssh … （rsync 接收端子进程）
RUNNING
2026-11-10T12:05:22+08:00 START pid=93285
2026-11-10T12:05:22+08:00 BEGIN data/h5_trainorder/train-s02-batch-0002-autobot-full size=25432605639 avail=724915953664
=== end
```
- job：`nohup setsid bash job.sh < /dev/null`；rsync 前 `nice -n 19 ionice -c3`（ps 中 NI=19，状态 `SN`）；每个子命令 `< /dev/null`。

## 4. 每次轮询摘录（`evidence\status_0K\`，每次 rc=0、有结束标记）

| # | 241 时间 | STATUS | 已完成项（END rc=0） | 进程 | /mnt/evo 可用 B | io some avg10/60/300 | 备注 |
|---|---|---|---|---|---|---|---|
| 1 | 12:26:46 | RUNNING | 0002–0006（5 项） | job.sh + rsync 0007 | 609,054,797,824 | 6.56 / 10.27 / 13.85 | 每项约 3.3–4.7 分钟，rsync 日志约 101.5 MB/s |
| 2 | 12:46:56 | RUNNING | 至 0012（11 项） | job.sh + rsync 0013 | 474,049,318,912 | 16.16 / 19.05 / 21.59 | |
| 3 | 13:07:05 | RUNNING | 至 0017（16 项） | job.sh + rsync 0018 | 337,066,020,864 | 19.39 / 32.83 / 21.55 | |
| 4 | 13:27:29 | RUNNING | 19/19（0020 于 13:16:32 结束），`VERIFY begin` 13:16:32 | job.sh（校验子 shell） | 268,890,640,384 | 10.77 / 10.05 / 14.53 | verify.txt 已有 22 行 OK |
| 5 | 13:47:50 | **DONE** | 19/19 | 无 | 258,218,639,360 | 6.82 / 6.39 / 6.15 | `VERIFY end rc=0 ok=40`、`DONE`、`STAT rc=0 lines=40`（均 13:38:03） |
| 6 | 13:51:39 | DONE | — | 无 | 233,622,487,040 | 0.36 / 0.64 / 3.41 | 第 6 步之后的最终只读状态 |

- 停止轮询的条件为 DONE（第 5 次）。传输 71 分 10 秒（12:05:22–13:16:32），校验 21 分 31 秒，全程 1 小时 33 分，未出现 FAILED、无进程的 RUNNING 或超时。
- 每项开始前的空间检查全部通过（最紧的一项为 0020 开始时：可用 293,597,712,384 B，需求 121,454,836,401 B）。各项 rsync 统计为 `Matched data: 0`（整文件传输）。

## 5. verify 结果

- 241 `/mnt/evo/thsxw/cl125_transfer/verify.txt`：**40/40 OK**（20 个根目录的 `0.h5` 与 `file_list.pkl`，含 CL116 的根 0001）。本地副本 `evidence\verify_241.txt`（`a0723170…`），与 139 的 `verify_139.txt` 逐字节相同。
- `h5_stat_241.txt`（40 行 `size mtime name`）本地副本 `evidence\h5_stat_241.txt`（`a70434ec…`），与 `..\cl123_seed2_139_prep\evidence\h5_stat_139.txt` **逐字节相同**（大小与 mtime 都相同：rsync -a 保留了 139 的 mtime；根 0001 由 CL116 从 243 拷来，mtime 也与 139 相同）。
- 0002 原截断文件已被 rsync 以临时文件写完后替换：现为 25,413,617,154 B，SHA OK。

## 6. 241 上写入的路径与大小（status_06 的 `du -sb`）

| 路径 | 大小 B |
|---|---|
| `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/` 下 19 个根目录 0002–0020（各 0.h5 + file_list.pkl + 目录项） | 合计 470,598,942,775（逐项见 `evidence\status_06\stdout.txt` 的 dest_sizes） |
| 其中 0002 原有截断件 20,720,058,368 B 被替换，所以 /mnt/evo 净增约 449.9 GB | — |
| `/mnt/evo/thsxw/cl125_transfer/`：expected_h5.sha256、job.sh、STATUS、events.log、rsync.log、job.out、verify.txt、h5_stat_241.txt | 小文件（KB 级，未单独 du） |
| `/mnt/evo/thsxw/cl125_transfer/bench/`：bench_241.py、speed_241.py、两个 manifest、inputs.sha256/expected、b1.out、b1.err | 6,371,704 |

- 没有写其他位置：没动 241 上的环境、代码、根 0001、CL117 沙盒；139 上只是 rsync 发送端与两次只读 `cat`；`/home` 没有写入。无残留进程（status_05、status_06 的 job_procs 为空；bench 结束时 `no bench/speed process left`）。
- 241 上 /mnt/evo 可用空间在本任务期间从 724.9 GB 降到 233.6 GB（其中约 450 GB 是本任务；其余为他人写入，第 6 步后 4 分钟内又少了约 24 GB）。仍高于 100 GB。

## 7. 第 6 步：D2 代价实测（`evidence\bench\`，runner rc=0，13:48:05–13:51:01）

工具：`tool\bench_241.sh`（`ef102af5…`，由 `tool\make_bench_241.py` 从 `tool\bench_src\bench_241.sh.in` 生成）；`bench_241.py`、`speed_241.py` 与 CL123 原件只差头部注释（`tool\bench_src\DIFF_bench_speed_from_cl123.diff`；路径与 GPU 都由调用方给出）。上传的 4 个输入在 241 上 `sha256sum -c` 全部 OK（种子 2 manifest `5728b4bc…`，seed-1 manifest `1c2aa9eb…`）。

### 7.1 B1（只用 CPU，根 0001，N=4096，每种模式前 evict，fincore 均为 0 页）

测前 `/proc/pressure/io`：some avg10=3.75 avg60=5.77 avg300=6.03；full avg10=0.00 avg60=0.63 avg300=3.17；loadavg 57.82 / 36.61 / 31.41。他人进程：aeon 的多个 rustc、tracg135 的十余个 python（各 60–80% CPU，也在两张 GPU 上）。
测后：some avg10=0.78 avg60=1.06 avg300=3.87；full avg10=0.00 avg60=0.02 avg300=1.73；loadavg 61.80 / 47.82 / 36.61。

| 模式 | 样本 | 秒 | 样本/秒 | MB/秒 |
|---|---|---|---|---|
| **seq_4proc**（文件顺序，4 进程按批轮流） | 4,096 | 11.109 | **368.7** | 249.0 |
| **rand_4proc**（种子 2 顺序 = S4 manifest 前 4,096 个） | 4,096 | 13.136 | **311.8** | 210.6 |
| seq_1proc（脚本原有，附列） | 4,096 | 39.154 | 104.6 | 70.7 |
| rand_1proc（附列） | 4,096 | 62.158 | 65.9 | 44.5 |
| raw_seq_2GiB（附列） | — | 3.239 | — | 663.0 |

- rand_4proc / seq_4proc = 0.846。元数据遍历 40.4 s。种子 2 前 4,096 个样本在文件中的位置 16–15,766，相邻跳跃中位数 4,565 组，跳 1 的只有 1 次（与 CL123 在 139 上一致）。文件物理顺序与 seed-1 manifest 15,699/15,772 个位置相同。
- 对照：CL119 在 241 NVMe 冷缓存下 4 进程 1,507.5 样本/s、原始顺序 2,648.7 MB/s；本次 seq_4proc 只有其约 1/4，raw 约 1/4。本次测试时 loadavg 约 58–62、他人 CPU 负载重，**以上为该负载下的实测值**。

### 7.2 B2（GPU）：跳过

```
=== B2 (GPU1 only if idle; ABBA file/seed2/seed2/file, 124 steps each)
gpu1 bus=00000000:04:00.0 uuid=GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581 used_mib=14976 compute_apps=8
SKIP B2: GPU1 not idle (no waiting)
```
- bench 开始时（13:48）GPU1 15,448 MiB、99%，8 个 `/home/user/hw4-work/.venv/bin/python` 进程；GPU0 也被同一路径的 8 个进程占用 10,179 MiB。launch 时（12:05）两张卡都空闲，之后被他人占用。没有产生任何 B2 数据，没有用 GPU。

### 7.3 【估计】换算（每步 128 样本、每 epoch 5,515 步；只计 B1 的纯读盘时间，未计计算、也未计读盘与计算的重叠；测于上述负载）

| 来源 | 每步秒 | 每 epoch 小时 | 100 epoch 小时 | 100 epoch 天 |
|---|---|---|---|---|
| 241 B1 seq_4proc（A 共用顺序）【估计】 | 0.3472 | 0.532 | 53.2 | 2.22 |
| 241 B1 rand_4proc（B 各自顺序）【估计】 | 0.4105 | 0.629 | 62.9 | 2.62 |
| 参考：CL121 在 241 实测（文件顺序，等数据 0.0291 + 计算 0.1218，当时空载） | 0.1509 | 0.23 | 23.1 | 0.96 |

- 换算只是 4 个 loader 进程的读盘上限；真实训练每步时间取决于读盘与 GPU 计算的重叠，B2 没有数据，无法给出种子 2 顺序的训练吞吐实测。

## 8. B 部分：241 正式启动工具（只准备，未运行）

- 位置 `formal_241\`；改动说明 `formal_241\CHANGES_formal_139_to_241.md`；逐文件差异 `formal_241\DIFF_formal_139_to_241.diff`。`job_formal_local.py` 未改。
- 要点：
  - 主机 10.4.42.241；数据根 `/mnt/evo/thsxw/unitraj_av2_v1`。
  - 输出：部署目录 `/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007`、写域 `/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007`（/home = sdb1 机械盘；路径段无 dev/val/validation，生成器强制检查）。
  - 配额 4,294,967,296 B（= seed 1 预占；CL123 估计 100 epoch 写入约 2.8 GB）；下限 150,000,000,000 B（= CL118/CL123 在共享数据盘上的下限），作用于 `/home`（`df /home/thsxw`，入口本地预算 `statvfs(write_domain)` 同盘）。/home 可用约 5.57 TB（CL123 #87）。
  - GPU：`--gpu-bus` 给出允许的卡与顺序（GPU1 `00000000:04:00.0` 在前，可加 GPU0 `00000000:02:00.0`）；每张卡一份 payload；启动时取第一张空闲卡（< 1000 MiB 且无计算进程）部署其 payload；都不空闲 STOP；bus 与 index 不符 STOP。
  - H5：启动时核对 241 `verify.txt` 40/40 OK 与 40 个文件的 size+mtime = `evidence\h5_stat_241.txt`（不重算 SHA）；file_list.pkl SHA、冻结 manifest 源 SHA（`b7f960c4…`，CL116 拷来的 CL107 部署）照旧核对。生成器另查 h5_stat_241 的 40 行顺序与大小 = 139。
  - 三项裁定 `--data-order-seed`、`--cpu-numerics-env`、`--gpu-bus` 必填，缺一项拒绝；种子固定 20261007；`--first-seed-lineage-sha256` 照 CL123 formal_139 必填、不代填（出处：rev11 `entry_config.check_seed` 第 402–408 行，CL123 DECISIONS D04/D13、REPORT 7.5）。
  - `run_formal_241.py` 的 `EXPECTED_START_SHA = None`，批准前拒绝；`run_formal_status_241.py` 写死 `status_241.sh` SHA `8a52c724…`。
- 测试 `test_results\formal_241_tests_run3.txt`：**21 项 OK**——假 ssh 读空 stdin 到结束标记并启动（假）job；反向对照（去掉一处 `< /dev/null` → 无结束标记、无 job）；三项裁定与 lineage 缺任一项拒绝、11 种不合法值拒绝（含 GPU 顺序反、重复、非 241 的卡）；目标目录已存在、两张卡都忙（显存 / 计算进程）、bus 不符、空间低于下限 / 减配额后低于下限、verify 非 40/40、H5 size 变化都在任何写入前 STOP；GPU1 忙时落到 GPU0 并部署 GPU0 的 payload；h5_stat_241 缺失 / 顺序错 / 大小与 139 不符拒绝；runner 未写 SHA 或 SHA 不符时拒绝、evidence 不可复用；job 的 D2 核对与 numpy 状态计算（照 CL123）。前两轮失败原因：生成器在 Windows GBK 下解码失败、测试误用 `Git\bin\bash.exe`（D13），已处理。
- 另做了一次试生成（真实 `h5_stat_241.txt`、测试用 lineage `abab…`，输出只写到 scratchpad，不是交付物）：成功，`start_241.sh` 语法检查通过，`MADE.json` 中 h5_stat SHA = `a70434ec…`。

## 9. A 部分工具与测试

- `tool\launch_241.sh`（`98475f68…`）、`tool\status_241.sh`（`59a79cce…`）、`tool\bench_241.sh`（`ef102af5…`）、`tool\run_cl125.py`（SHA 写死）、`tool\expected_h5.sha256`（`5c3b7347…`）。
- `test_results\tool_a_tests_run1.txt`：17 项 OK（读空 stdin 的假 ssh/nvidia-smi/df/rsync 等跑到结束标记并完成假 job 至 DONE、19 次 rsync 参数逐项核对、0001 不在其中；反向对照 launch 与 status 各一处；STOP：目录已存在、钥匙缺失、hostname 不符、139 非 DONE、verify 39 行、空间差 1 B、根 0005 已存在；空间恰好等于需求时通过；job 中 rsync 失败不重试即停、空间不足即停、校验失败不写 DONE 与 stat；runner SHA 不符/未写拒绝、evidence 不可复用）。
- `test_results\bench_241_tests_run2.txt`：10 项 OK（GPU1 空闲时 B1 + ABBA 四次、参数与 UUID；GPU1 显存或计算进程占用时跳过 B2；反向对照；STOP：非 DONE、verify 非 40、bench 已存在、0001 大小不符、空间不足；生成的脚本与模板一致）。

## 10. 待裁定事项

1. **241 上 GPU 当前都被他人占用**：13:48–13:51 两张卡都有 `/home/user/hw4-work/.venv/bin/python` 的 8 个进程（GPU0 10–15 GB，GPU1 约 15 GB、98–99%）。按 B 部分规则，此时正式启动会 STOP。B2（种子 2 顺序的训练吞吐）也因此没测；是否要在卡空闲时补测 B2，需要裁定。
2. **D2（data_order_seed）**：241 上 B1 实测（重负载下）：各自顺序的 4 进程读取为共用顺序的 0.846 倍（311.8 对 368.7 样本/s）；按纯读盘【估计】100 epoch 约 2.6 天对 2.2 天。B1 在 241 的绝对值比 CL119 空载时低约 4 倍，所以真实差距取决于开跑时的负载。
3. **三项裁定与 lineage**：`--data-order-seed`、`--cpu-numerics-env`（CL123 7.2：241 上任何设置都得不到 243 的初始权重，差在 `pos_encoder.pe`）、`--gpu-bus`（只用 GPU1，还是允许落到 GPU0），以及 `--first-seed-lineage-sha256` 取 seed 1 哪个时点的 RUN_LINEAGE（seed 1 仍在 243 运行）。
4. **/home 上的配额与下限**：本工具用 4 GiB / 150 GB（依据见第 8 节）。/home 是多人共用的机械盘，是否要更高的下限请定。
5. **/mnt/evo 不保证长期留存**（Jerry）：数据、解释器（`/mnt/evo/.../env`）与冻结 manifest 源都在 evo 上；若训练期间被清理，训练会中断，但 /home 上的 checkpoint 与日志保留。程式文件应另存 GitHub（Jerry 原话），本任务没有处理 GitHub。
6. **/mnt/evo 剩余空间在下降**：本任务结束时可用 233.6 GB，且他人仍在写入（几分钟内少了约 24 GB）。若低于 100 GB，其他用户会受影响；我们的数据约 481 GB（根 0001–0020），是否保留 139 上那份作为备份、以及何时清理 241 上的 `cl125_transfer/`（小文件）需要裁定。
7. 0002 的截断件已被替换，CL116 报告中"0002 不可用"的说明已不再适用于 241 当前状态。
