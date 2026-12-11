# REPORT CL129：种子 3（20261008）在 241 GPU0 上正式启动

- PROMPT `PROMPT_CL129_seed3_launch_241.md` SHA256 实测 `60e110a05f39773010a9a9bbed2244b0dfe6c5104ae9331cfcbdaafc27695272`，与用户消息一致。
- **结论**：训练已于 **2026-11-11 10:30:41** 在 241 **GPU0（00000000:02:00.0）** 上启动，job PID **1086080**，状态 **running**（没有等卡）。
- **11:00:57 第 1 次状态读取**时已有 **3,389 步**，满足报告条件 (a)，跟踪到此结束。job 和训练都在继续运行，我没有动它们。
- 种子 2（job PID 1466080）在启动前、启动后以及状态读取时都在运行。11:00:57 时它在 epoch 41，global_step 225,709。
- 远程操作共 3 次 SSH：
  - 243：只读 1 次；
  - 241：正式启动 1 次、状态读取 1 次；
  - 139 没有连接。
- 时间均为 +08:00。自动执行中的选择见 `DECISIONS.md`（D01–D13）。

## 0. 依据核对

| 输入 | 结果 |
|---|---|
| CL128 `SHA256SUMS_CL128.txt` `bf5eeb3b…6e81` | 一致；`sha256sum -c` **46/46 OK**，包括 `formal_241_corun\` 全部 20 个文件 |
| `RULINGS_2026-11-10_1144_seed2_launch_values.md` `b520a596…` | 一致 |
| `RULINGS_2026-11-10_1401_corun.md` `c4ffd585…` | 一致 |
| `RULINGS_2026-11-10_1532_seed1_stays_seed3.md` `3389ca5f…c545` | 一致 |
| CL125 `verify_241.txt`、`h5_stat_241.txt` | 用法与 CL128 相同：h5_stat 由生成器按 `a70434ec…` 绑定；verify 40/40 由启动脚本在 241 上检查 |

## 1. 第 1 步：种子 3 版工具（`formal_241_seed3\`）

- 由 CL128 `formal_241_corun\` 复制后修改。
  - 改动说明：`CHANGES.md`。
  - 逐文件差异：`DIFF_corun_to_seed3.diff`。改动的有 5 个文件：生成器、两个 runner、`status_241.sh`、测试。
  - `job_formal_local.py` 与 CL128 **逐字节相同**。
  - CL125 和 CL128 的说明与 diff 文件逐字节未改，其中 CL128 的 `CHANGES.md` 改名为 `CHANGES_corun_CL128.md`。
- **种子与运行名**：`SEED = 20261008`，`RUN_ID = 'formal-s20261008-v1'`。
- **目录名**：
  - 部署目录 `/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008`；
  - 写域 `/home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008`；
  - 说明文字已同步修改。
- **数据顺序**：`--data-order-seed` 允许 {20261006, 20261008}（D04）。
- **选卡**：`--gpu-bus` 只接受 `00000000:02:00.0`，其他写法都返回 REFUSED。
  - 启动脚本的候选只有 GPU0：剩余 ≥ 16384 MiB 且没有 MPS 时开训；否则绑定 GPU0，交给 job 等待。
  - 等待上限 86,400 s，间隔 1,800 s，沿用 CL128。
  - GPU1 不是候选，所以不会被选中（D05）。
- **job 对"本账号进程"的判定**：已核对代码，没有改。
  - `card_check` 只取 `index == gpu_target.index` 的那张卡。
  - 计算进程只统计 `uuid == 绑定卡 uuid` 的；表格行只统计 `gpu == 绑定卡 index` 的。
  - `own_process` 只在这些进程中判定。`Sampler` 也只看绑定卡的 uuid。
  - 结论：GPU1 上的种子 2 不会让绑定在 GPU0 的 job 进入结束状态；GPU0 上出现本账号进程时，仍按原规则结束。
  - 测试 `JobGateGpu0Tests` 验证了这两点，所以没有触发"停下报告"的条件。
- **种子 2 只读检查**：
  - 启动脚本在检查前、启动后各加一行 `ps -p 1466080`（D06）；
  - `status_241.sh` 加一段只读的种子 2 摘要（D07）。
- **测试**：最终结果是 `test_results\formal_241_seed3_tests_run2.txt` **38/38 OK**。写入启动 SHA 之后重跑 run3，也是 **38/38 OK**。
  - CL128 的 31 项全部保留，改写为 GPU0 版。
  - 新增 3 项指定测试：
    1. GPU1 有本账号进程、GPU0 剩余 20 GiB → 选 GPU0 并启动。启动脚本层是 `test_cl129_1_…`，job 层是 `JobGateGpu0Tests.test_cl129_1_…`。
    2. GPU0 剩余 10 GiB、GPU1 空闲 → 绑定 GPU0 等待，不改选。启动脚本层是 `test_cl129_2_…`，job 层是 `…waits_when_gpu0_is_short`，一直等到上限后为 `never_started`。
    3. 种子、运行名、目录名都对应 20261008，`data_order_seed` 为 20261008：`test_cl129_3_…`。
  - 另加 4 项：
    - GPU0 上有本账号进程时仍为 `own_process`；
    - 种子 2 的 ps 行；
    - 状态脚本的路径；
    - 状态脚本种子 2 段只读。
  - 读空 stdin 的测试（`test_reaches_the_end_and_starts_the_job_on_gpu0`）及其反向对照（`test_control_a_child_reading_the_stream_loses_the_tail`）保留并通过。
  - run1 为 37/38，失败的是测试自身的断言，见 D09。
  - 用户中途建议把测试放到 241 上跑，这次没有采纳，原因见 D02；后续怎么做请定，见待裁定第 1 条。

## 2. 第 2 步：seed 1 lineage 新快照（243 只读一次）

- 路径沿用 CL128：`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/RUN_LINEAGE.jsonl`。
- 经包装器副本执行，SHA 为 `08732c4b…`，与 CL123 一致。记录 #1，rc=0，日志在 `evidence\lineage_243\`。
- 请求字节与 CL128 完全相同（request SHA `edf12ad1…`）。
- 原文：

```
index, memory.used [MiB]
0, 29730 MiB
6088403270102ef312a106440d2ee18a5c090ff43f741fecc329e716d2642606  /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/RUN_LINEAGE.jsonl
24901 1794359285 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/RUN_LINEAGE.jsonl
38
```

| 项 | CL128 快照 | 本次（CL129） |
|---|---|---|
| SHA | `2f8657ae…9337` | **`6088403270102ef312a106440d2ee18a5c090ff43f741fecc329e716d2642606`**（= 种子 3 的 `first_seed_lineage_sha256`） |
| 大小 | 18,261 B | 24,901 B（+6,640 B） |
| mtime | 2026-11-10 12:29:44 | 1794359285 = **2026-11-11 09:08:05** |
| 行数 | 28 | **38（增加 10 行）** |
| 读取时间 | 2026-11-10 14:46 | 2026-11-11 10:29:41–10:29:42 |

- 243 的 GPU0 显存为 29,730 MiB，是 seed 1 仍在运行的迹象。
- 没有读文件内容，也没有碰任何进程。

## 3. 第 3 步：payload 核对（`evidence\payload_check.txt`：**ALL_OK**）

生成命令：`--data-order-seed 20261008 --cpu-numerics-env null --entry-revision rev11 --gpu-bus 00000000:02:00.0 --first-seed-lineage-sha256 60884032…2606`。生成器输出见 `evidence\make_payload_stdout.txt`。

| 项 | 要求 | 实际 |
|---|---|---|
| `seed` | 20261008 | common.seed 20261008；formal_application runs[0].seed 20261008 |
| `PYTHONHASHSEED` | 20261008 | "20261008" |
| `data_order_seed` | 20261008 | common 20261008；rulings 20261008 |
| `run_wait_s` | 1,814,400 | 1,814,400 |
| `others_on_card_policy` | continue_disclose | continue_disclose |
| 配额 | 4,294,967,296 B | local_budget.quota_bytes、runs[0].reservation、启动脚本 QUOTA 三处均为 4,294,967,296 |
| /home 剩余下限 | 150 GB | 150,000,000,000 B，local_budget 与启动脚本 FLOOR 一致；df 读 `/home/thsxw` |
| 输出目录 | 在 `/home/thsxw/unitraj_formal/` 下，没有 dev/val/validation 段，且与种子 2 的目录不同 | 部署目录 `…/code/task_CL129_formal_s20261008`，写域 `…/runtime/task_CL129_formal_s20261008`，输出 `…/formal-s20261008-v1`；种子 2 的目录是 `task_CL125_formal_s20261007` |
| 数据根 | `/mnt/evo/thsxw/unitraj_av2_v1` | 启动脚本 P、cache_path、20 个 root 的 h5_dir 均为此路径 |
| 另核 | — | 运行名 formal-s20261008-v1；GPU0（index 0，CUDA_VISIBLE_DEVICES "0"，允许列表只有 GPU0）；rev11，没有 cpu_numerics_env；lineage SHA 如上；corun 16384 / [GPU0] / 落空时绑定 GPU0；wait 86,400 / 1,800；job.json 绑定 payload；启动脚本只有一个候选，两行种子 2 ps；第一条命令是 nvidia-smi（第 14 行，见 D13） |

主要文件 SHA：

| 文件 | SHA |
|---|---|
| `start_241.sh` | `2f178d28…bfab` |
| payload | `2a9fb6be…44ce` |
| job.json | `fb921b04…40d` |

## 4. 第 4 步：正式启动（一次；`evidence\start\`）

- rc=0，有结束标记，没有 STOP 行。
- 10:30:40 发起，10:30:54 结束。

**远端第一条命令是 nvidia-smi。10:30:41 两张卡的状态：**

```
|   0  NVIDIA GeForce RTX 5090        Off |   00000000:02:00.0 Off |                  N/A |
|  0%   31C    P8              7W /  600W |      20MiB /  32607MiB |      0%      Default |
|   1  NVIDIA GeForce RTX 5090        Off |   00000000:04:00.0 Off |                  N/A |
| 30%   43C    P1            167W /  600W |   10285MiB /  32607MiB |     10%      Default |
|    0   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
|    1   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
|    1   N/A  N/A         1467417      C   ...envs/unitraj_cu128/bin/python      10258MiB |
```

GPU1 上的 1467417 是种子 2 的 train_entry。

**种子 2（启动前）：**

```
=== seed 2 before (CL129, read only: ps of its job pid 1466080)
    PID     ELAPSED STAT CMD
1466080    19:43:15 Ss   /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S /home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/job_formal_local.py …
```

**预检与选卡：**

```
=== 1 target directories
=== 2 the card (CL128 co-run): allowed cards in order, the first with memory.total - memory.used >= 16384 MiB and no MPS; none -> bind 00000000:02:00.0 and the job waits
gpu0 bus=00000000:02:00.0 used_mib=20 total_mib=32607 free_mib=32587 compute_apps=0 mps_apps=0 mps_rows=0
gpu0 qualifies
picked_bus=00000000:02:00.0 reason=qualified
=== 3 space on the output disk
/dev/sdb1      7937302376448 2327935471616 5529334509568  30% /home
avail=5529334509568 floor=150000000000 quota=4294967296
=== 4 H5: CL125 verify.txt 40/40 OK, and size + mtime of the 40 files as recorded in h5_stat_241.txt (no SHA of 481 GB at start)
verify ok=40 lines=40
h5 stat: 40 files as recorded
=== 5 file_list.pkl SHA-256 (20 roots)
file_list.pkl: 20/20 as bound
=== 6 the frozen H manifest source (CL107 deploy copied by CL116)
frozen_src=b7f960c464738ae31cb6e056e40384ed58268460a2c4a4ba26c4a1897e41ba51
=== 7 deploy (first write)
deployed: 18 files + job pair as bound; card 00000000:02:00.0; payload 2a9fb6bedcdbdc093475e48be9de8ffe5b932b85ad8911b8df42ea39d71244ce; job fb921b043b6be8a0f01363d586e0d61267d7fc2e3b9719e1549a5c90fe6cb40d
```

**PID：** `job_pid=1086080`

**10 秒后的进程列表**（截断到命令开头；列出了本账号的全部 job/entry 进程，种子 2 也在其中）：

```
1080310 1467417 1467417       00:18 Rl   …/python -B …/task_CL125_formal_s20261007/train_entry.py …   (种子 2 DataLoader worker)
1080350 1467417 1467417       00:18 Rl   …                                                            (同上)
1080389 1467417 1467417       00:18 Rl   …                                                            (同上)
1080443 1467417 1467417       00:18 Sl   …                                                            (同上)
1086080 1086080 1086080       00:10 Ss   …/python -B -I -S …/task_CL129_formal_s20261008/job_formal_local.py …/job/job_payload.json 2a9fb6be… …
1086229 1086229 1086229       00:10 Rsl  …/python -B …/task_CL129_formal_s20261008/train_entry.py --mode train --config …/configs/formal-s20261008-v1.json --config-sha256 27b0ff96ce106289c77d9bd3433bc6f5c7142ae6538a5293e74cecc1c73d8791
1466080 1466080 1466080    19:43:28 Ss   …/task_CL125_formal_s20261007/job_formal_local.py …          (种子 2 job)
1467417 1467417 1467417    19:43:28 Dsl  …/task_CL125_formal_s20261007/train_entry.py …               (种子 2 entry)
```

**job 状态：running。**
- job.out 显示 `gpu_gate` 为 path A，card 是 GPU0：free_mib 32587，others_on_card 0，min_free_mib 16384。
- 之后依次出现 `local_budget_read`（problems=[]，free_bytes 5,529,191,157,760）、entry 的 argv 行、`gpu_sample`（pid 1086229）。
- job.err 为空，`terminal.json` 不存在。

**种子 2（启动后）：**

```
=== seed 2 after (CL129, read only: ps of its job pid 1466080)
1466080    19:43:28 Ss   …/task_CL125_formal_s20261007/job_formal_local.py …
```

## 5. 第 5 步：状态跟踪（`evidence\status_01\`，11:00:57，rc=0，有结束标记）

本次读取满足报告条件 **(a)**：已开训，步记录 **3,389 行**（epoch 1，global_step 3389）。步记录路径：`runs/64f61b32…/step_log_rank0.jsonl`。

- **前 500 步的 loss 全部有限**：500/500 有限，没有 NaN、Inf 或无法解码的行。
  - 第 1 步 4973.61，第 500 步 −11513.68；
  - 前 500 步最小 −11964.50，最大 21158.92。
  - 负值来自 NLL 型损失，与种子 2 的情况相同。这里只报告事实，不做对比。
- **每步时间**（`timing_rank0.jsonl` 前 500 行，单位秒）：

| 量 | Q1 | 中位数 | Q3 | 均值 | 最小 / 最大 |
|---|---|---|---|---|---|
| 每步（等数据＋计算） | 0.3297 | **0.3874** | 0.5167 | 0.4738 | 0.2517 / 3.5422 |
| 等数据 `before_batch_s` | 0.0772 | **0.1079** | 0.1592 | 0.1592 | 0.0529 / 2.6560 |
| 计算 `batch_s` | 0.2420 | **0.2808** | 0.3484 | 0.3145 | 0.1872 / 2.1281 |
| 每步，去掉前 20 行 | 0.3277 | 0.3818 | 0.5019 | 0.4573 | 0.2517 / 3.0905 |

  - 参考：CL128 中种子 2 单独运行时，前 500 步的中位数为每步 0.2727、等数据 0.0617、计算 0.2087。本次两项都更慢，且波动更大（Q3 与最大值都更高）。
  - 当时 241 的 loadavg 为 28.85 / 27.85 / 33.23。两个种子同时在跑，各有 4 个 DataLoader worker，数据都在 evo 上。
- **本进程显存峰值**：job 采样 255 次，观察到的峰值为 **10,254 MiB**。这是 nvidia-smi 报告的本进程用量，含 CUDA 上下文，是采样峰值，不是绝对峰值。
- **运行期间卡上的他人进程**：GPU0 上 **0 个**。
  - job.out 中没有 `gpu_other` 记录，`gpu_gate` 只有 1 次 `free_enough`。
  - 11:00:57 时 GPU0 上只有本进程 1086229（10,254 MiB，利用率 68%）；GPU1 上只有种子 2 的 1467417。
- **【估计】100 个 epoch 总时长**：只用前 500 步的每步中位数 0.3874 s 换算，没有计入 checkpoint、epoch 切换和启动时间。
  - 每 epoch：5,515 × 0.3874 ≈ 2,136 s ≈ **35.6 分钟**；
  - 100 epoch ≈ **59.3 小时 ≈ 2.5 天**；
  - 按均值 0.4738 s 算约 72.6 小时（3.0 天）。
  - 实际时长随 241 的负载而变。种子 2 结束后，CPU 和 evo 的读取压力会下降，速度可能变快。
  - 旁证：entry 的 DataLoader worker 在 11:00:57 时 elapsed 21:28，说明大约 10:39:29 开训（启动后约 8.8 分钟，用于加载数据）。21.5 分钟内完成 3,389 步，平均 0.38 s/步，与中位数一致。
- **其他**：
  - 本运行的 RUN_LINEAGE 有 1 行，SHA `afce3f8c…e1a7`；
  - `/home` 可用 5,529,016,053,760 B；
  - `/mnt/evo` 可用 192,221,405,184 B（91%）。
- **种子 2（只读）**：仍在运行。
  - job 1466080 elapsed 20:13:32，entry 1467417 状态 Rsl；
  - 步记录 **225,709 行**，最后一行是 epoch 41、batch_idx 5108、global_step 225709；
  - `terminal.json` 不存在。

## 6. 241 上写入的位置

- 部署目录 `/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008/`：18 个文件、job 对、`job/start_gpu.txt`、job 与 entry 日志、configs。
- 写域 `/home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008/`：运行输出。
- 除此之外没有写入 241 的任何位置，`/mnt/evo` 上的数据和环境都没有改动。
- 种子 2 只用 ps 和读文件查看过，没有对它的进程或文件做任何操作。
- 没有 kill 或修改任何进程，没有使用 sudo。

## 7. 待裁定事项

1. **测试是否在 241 上跑**：执行中途你建议把测试放到 241 上跑。本次仍在本机跑，原因见 D02：
   - 测试全部依赖假程序和本机参考文件，放到 241 上并不会更接近真实情况；
   - PROMPT 规定 241 上只写种子 3 的两个目录、启动只发一次 SSH。
   如果以后要在 241 上跑，需要在 PROMPT 里写明：允许写入的临时目录、允许的 SSH 次数、测试结束后是否清理。另外，有一部分测试要改写成不依赖本机参考文件。请定。
2. **共卡后速度下降**：种子 3 每步中位数 0.387 s，种子 2 单独运行时是 0.273 s，大约慢 1.4 倍。
   - 等数据从 0.062 s 增加到 0.108 s，计算从 0.209 s 增加到 0.281 s。
   - 两个种子在同一台主机上争用 CPU 和 evo 的读取，同时主机上还有他人的负载（loadavg 约 28）。
   - 种子 3 估计约 2.5–3 天。种子 2 自身是否也变慢了，这次没有测量（只读了步数）。
   是否需要测量，请定。
3. **种子 3 绑定的 lineage 快照是 2026-11-11 09:08 的状态**（38 行），种子 2 绑定的是 2026-11-10 12:29 的状态（28 行）。两个种子绑定的快照不同，这在论文与审计中如何表述，请定。
4. **`exp_name` 前缀仍是 `cl125-formal-s20261008-v1`**：PROMPT 只允许改列出的几处，所以没有改（D08）。
5. **`/mnt/evo` 可用空间回升到 192.2 GB（91%）**。CL128 时是 90.3 GB。CL128 待裁定第 1 条提到的风险还在：如果有人清理 evo，训练会中断。
6. **跟踪已停止**：报告条件 (a) 已满足，之后的状态读取需要另行安排。
   - 工具是 `formal_241_seed3\run_formal_status_241.py K`（K 从 2 开始），只读，每次还会顺带读取种子 2 的状态。
   - 按 11:00 时种子 2 的进度（epoch 41/100），它大约还需要 1 天多。
