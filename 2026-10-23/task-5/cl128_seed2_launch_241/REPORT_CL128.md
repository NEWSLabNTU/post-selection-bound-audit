# REPORT CL128：种子 2（20261007）在 241 上正式启动（共卡版）

- PROMPT `PROMPT_CL128_seed2_launch_241.md` SHA256 实测 `59c0e81e71a757597d26818f19dfd42188ad4a5ab6a54a395a8de0e08e3a3ab3`，与用户消息一致。
- **结论**：训练已于 **2026-11-10 14:47:22** 在 241 **GPU1（00000000:04:00.0）** 上启动，job 状态 **running**（没有等卡）。**15:17:46 第 1 次状态读取时已有 4,990 步，满足报告条件 (a)**，跟踪到此结束。job 和训练都在继续运行，我没有动它们。
- 远程操作共 3 次 SSH：
  - 243：经 CL123 包装器（副本）只读 1 次；
  - 241：正式启动 1 次、状态读取 1 次；
  - 139 没有连接。
- 时间均为 +08:00。自动执行中的选择见 `DECISIONS.md`（D01–D14）。

## 0. 依据核对

| 输入 | 结果 |
|---|---|
| CL125 `SHA256SUMS_CL125.txt` `97fc14b1…` | 一致；`sha256sum -c` **67/67 OK**（含 `formal_241\` 全部文件、`evidence\verify_241.txt`、`evidence\h5_stat_241.txt`） |
| `RULINGS_2026-11-10_1144_seed2_launch_values.md` `b520a596…` | 一致 |
| `RULINGS_2026-11-10_1401_corun.md` `c4ffd585…` | 一致 |
| CL123 `DELIVERY_MANIFEST_CL123.sha256` `e90002b7…bc8d` | 一致；`sandbox_tool\sandbox_ssh.py` `08732c4b…` 在清单内且一致 |

## 1. 第 1 步：共卡版启动工具

- `formal_241_corun\` 由 CL125 `formal_241\` 复制后修改。
  - 改动说明：`formal_241_corun\CHANGES.md`。
  - 逐文件差异：`formal_241_corun\DIFF_formal_241_to_corun.diff`。共 6 个文件有改动，CL125 的 4 个说明或 diff 文件逐字节未改。
- **选卡（启动脚本）**：
  - 依次检查 GPU1（`00000000:04:00.0`）、GPU0（`00000000:02:00.0`）。合格条件是同时满足：`memory.total − memory.used ≥ 16384 MiB`、卡上没有 MPS（沿用 job 的判定）、bus 与裁定一致。取第一张合格的卡。
  - 两张都不合格时**不 STOP**：绑定 GPU1，照常部署并启动 job，由 job 等卡。
  - 其他 STOP 全部保留。
  - 两张卡都会查询并记录，所以 GPU0 的 bus 不符也会 STOP（D04）。
- **等卡（`job_formal_local.py`）**：开训判定改为 `free_enough`，即绑定卡 `total − used ≥ 16384`，且不处于结束状态。不足时为 `free_short_wait`，继续等待。
  - 结束状态及其含义保持原样：`query_unknown / card_mismatch / mps / compute_mode / own_process / owner_unknown`。
  - 卡上有他人进程不再是等待理由。
  - **实际取值**（沿用模板中 seed 1 的值）：
    - 等待上限 `wait.limit` = **86,400 s**；
    - 轮询间隔 `wait.interval` = **1,800 s**；
    - 运行中采样间隔 5 s；
    - `others_on_card_policy` = **continue_disclose**；
    - `run_wait_s` = 1,814,400。
- **记录**：
  - payload 新增 `corun`：门槛 16384、卡的顺序、无卡合格时绑定的卡、裁定文件 SHA。
  - 启动时的卡状态写入 `job/start_gpu.txt`，包括选中的卡与原因、两张卡的 used/total/free、计算进程数、MPS 计数。
  - job 在 `job_start` 行里带出上述内容，`gpu_gate` 行带 `min_free_mib` 与 `others_on_card`。
  - 运行时才知道的数值不能写进按 SHA 绑定的 payload 和 job.json，原因见 D05。
- **测试**：`test_results\formal_241_corun_tests_run3.txt`，**31/31 OK**。
  - CL125 原有 21 项全部保留。其中两项按新裁定改了期望：GPU1 剩余不足或有 MPS 时落到 GPU0；"GPU not idle"不再 STOP，bus 不符仍然 STOP。
  - 指定的 5 项：
    1. GPU1 剩余 17 GiB 且有他人进程 → 选 GPU1 并启动；
    2. GPU1 剩余 10 GiB、GPU0 剩余 20 GiB → 选 GPU0；
    3. 两张卡都不足 → 绑定 GPU1，启动 job，job 进入 `free_short_wait`；
    4. job 等待 3 轮（间隔 1,800 s）后剩余升到 ≥ 16 GiB → 开训；一直不足时到 86,400 s 结束为 `never_started`；
    5. 卡上有 MPS（M 类型行，或进程名为 MPS 服务）→ 结束状态 `stopped_card / mps`。
  - 另加：真实的 CL125 h5_stat 文件按 SHA 绑定；门槛边界（恰好 16384 时开训，少 1 MiB 时等待）；结束状态保持原含义；状态摘要脚本。
  - "会读空 stdin 的假 ssh 能跑到 `=== end`"测试及其反向对照（去掉一处 `< /dev/null` 后没有结束标记）均保留并通过。
  - run1 28/31、run2 30/31，失败都是测试代码自身的问题，见 D08。

## 2. 第 2 步：seed 1 lineage 快照（243 只读一次）

- **路径来源**：本地 CL107 证据中 `status_read_01…04` 的 `stdout.jsonl` 与 `FILE_NAME_MAP.json` 都给出同一路径：`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/RUN_LINEAGE.jsonl`。这是运行目录根下的主链文件。
- **命令**：经包装器（D09 副本）执行，记录 #1，rc=0，日志在 `evidence\lineage_243\`。原文：

```
index, memory.used [MiB]
0, 28304 MiB
2f8657aec1e959f6984f796f2942dd343f009938dfcf4ce1ffa52afe2bb99337  /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/RUN_LINEAGE.jsonl
18261 1794284984 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/RUN_LINEAGE.jsonl
28
```

| 项 | 值 |
|---|---|
| SHA（= `first_seed_lineage_sha256`） | `2f8657aec1e959f6984f796f2942dd343f009938dfcf4ce1ffa52afe2bb99337` |
| 大小 | 18,261 B |
| mtime | 1794284984 = 2026-11-10 12:29:44 |
| 行数 | 28 |
| 读取时间 | 14:46:34–14:46:36（本机） |

- 与 CL107 status_read_04（14:06 读取）的 SHA 和大小完全相同：12:29 以后 seed 1 还没有写新的 lineage 行。
- 没有读文件内容，没有碰任何进程。

## 3. 第 3 步：payload 核对（`evidence\payload_check.txt`，两张卡的 payload 都已核对，ALL_OK）

| 项 | 要求 | 实际 |
|---|---|---|
| `seed` | 20261007 | 20261007 |
| `PYTHONHASHSEED` | 20261007 | "20261007" |
| `run_wait_s` | 1,814,400 | 1,814,400 |
| `others_on_card_policy` | continue_disclose | continue_disclose |
| 配额 | 4,294,967,296 B | local_budget.quota_bytes、runs[0].reservation、启动脚本 QUOTA 三处均为 4,294,967,296 |
| /home 剩余下限 | 150 GB | 150,000,000,000 B（local_budget 与启动脚本 FLOOR；df 读 `/home/thsxw`） |
| 输出目录 | 在 241 `/home/thsxw/...` 下，无 dev/val/validation 段 | 部署目录 `/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007`，写域 `/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007`（无禁用段） |
| 数据根 | `/mnt/evo/thsxw/unitraj_av2_v1` | 同 |
| 另核 | — | data_order_seed 20261007；rev11，无 cpu_numerics_env；lineage SHA 如上；corun.min_free_mib 16384；wait 86,400 / 1,800 |

- 生成器输出见 `evidence\make_payload_stdout.txt`。
- 主要文件 SHA：
  - `start_241.sh`：`8fb3b4c4…d45d3`；
  - GPU1 payload：`56daae53…693e`；
  - GPU1 job.json：`c9576797…2540`。

## 4. 第 4 步：正式启动（一次；`evidence\start\`，rc=0，有结束标记，无 STOP 行）

**远端第一条命令是 nvidia-smi。14:47:22 两张卡的状态：**

```
|   0  NVIDIA GeForce RTX 5090        Off |   00000000:02:00.0 Off |                  N/A |
|  0%   38C    P8              8W /  600W |      20MiB /  32607MiB |      0%      Default |
|   1  NVIDIA GeForce RTX 5090        Off |   00000000:04:00.0 Off |                  N/A |
|  0%   30C    P8             14W /  600W |      19MiB /  32607MiB |      0%      Default |
|    0   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
|    1   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
```

**选卡：**

```
gpu1 bus=00000000:04:00.0 used_mib=19 total_mib=32607 free_mib=32588 compute_apps=0 mps_apps=0 mps_rows=0
gpu1 qualifies
gpu0 bus=00000000:02:00.0 used_mib=20 total_mib=32607 free_mib=32587 compute_apps=0 mps_apps=0 mps_rows=0
picked_bus=00000000:04:00.0 reason=qualified
```

两张卡上的他人计算进程数都是 0。

**预检：**

```
=== 1 target directories
=== 3 space on the output disk
/dev/sdb1      7937302376448 2291850407936 5565419573248  30% /home
avail=5565419573248 floor=150000000000 quota=4294967296
=== 4 H5 ...
verify ok=40 lines=40
h5 stat: 40 files as recorded
=== 5 file_list.pkl SHA-256 (20 roots)
file_list.pkl: 20/20 as bound
=== 6 the frozen H manifest source (CL107 deploy copied by CL116)
frozen_src=b7f960c464738ae31cb6e056e40384ed58268460a2c4a4ba26c4a1897e41ba51
=== 7 deploy (first write)
deployed: 18 files + job pair as bound; card 00000000:04:00.0; payload 56daae5355d35f654032bd525fec45e1247ad3375f4d8d443ca917303945693e; job c9576797120dd706b84bd03de031fad301ad902939376a1ef12ef7c7a01b2540
```

**PID：** `job_pid=1466080`

**10 秒后的进程列表：**

```
1466080 1466080 1466080       00:10 Ss   …/unitraj_cu128/bin/python -B -I -S …/task_CL125_formal_s20261007/job_formal_local.py …/job/job_payload.json 56daae53… …/job/job.json c9576797…
1467417 1467417 1467417       00:10 Rsl  …/unitraj_cu128/bin/python -B …/task_CL125_formal_s20261007/train_entry.py --mode train --config …/configs/formal-s20261007-v1.json --config-sha256 4e2cc2363f3483132830b1ac4e94c13fe574d757d9beec197b04af2106160a3f
```

**job 状态：running。** job.out 显示 `gpu_gate` 为 `free_enough`（path A，free_mib 32588，others_on_card 0），然后依次出现 `local_budget_read`（problems=[]）、`step_start`、`gpu_sample`。job.err 为空，`terminal.json` 不存在。

## 5. 第 5 步：状态跟踪（`evidence\status_01\`，15:17:46，rc=0，有结束标记）

本次读取满足报告条件 **(a)**：已开训，步记录 **4,990 行**（epoch 1，global_step 4990）。

- **前 500 步的 loss 全部有限**：500/500 有限，没有 NaN、Inf 或无法解码的行。
  - 第 1 步 3629.49，第 500 步 −10698.81；
  - 前 500 步最小 −12514.96，最大 28779.50。
  - 负值出现在 AutoBot 的 NLL 型损失中，这里只报告事实，没有和 seed 1 对比。
- **每步时间**（timing 文件 `timing_rank0.jsonl` 前 500 行，单位秒）：

| 量 | Q1 | 中位数 | Q3 | 均值 | 最小 / 最大 |
|---|---|---|---|---|---|
| 每步（等数据＋计算） | 0.2618 | **0.2727** | 0.2838 | 0.2800 | 0.2283 / 1.8854 |
| 等数据 `before_batch_s` | 0.0552 | **0.0617** | 0.0676 | 0.0655 | 0.0484 / 0.9088 |
| 计算 `batch_s` | 0.2006 | **0.2087** | 0.2189 | 0.2144 | 0.1679 / 0.9766 |
| 每步，去掉前 20 行 | 0.2618 | 0.2727 | 0.2838 | 0.2774 | 0.2283 / 0.6655 |

  - 参考：CL121 在 241 空载时实测为等数据 0.0291、计算 0.1218。本次两项都更慢。
  - 当时 241 的 loadavg 约 23–26；GPU0 被他人（`/mnt/evo/waynecheng191/env/WC/bin/python`）占用，98%。本卡瞬时利用率 32%。
- **本进程显存峰值**：job 采样 301 次，观察到的峰值为 **10,254 MiB**。这是 nvidia-smi 报告的本进程用量，含 CUDA 上下文，是采样峰值，不是绝对峰值。主机内存 VmHWM 3,563,624 KiB。
- **运行期间卡上的他人进程**：GPU1 上 **0 个**。`gpu_other` 没有任何记录；15:17 时 GPU1 只有本进程 1467417。GPU0 上的他人进程不在本卡，不计入。
- **【估计】100 个 epoch 总时长**：只用前 500 步的每步中位数 0.2727 s 换算，没有计入 checkpoint、epoch 切换和启动时间。
  - 每 epoch 5,515 × 0.2727 ≈ 1,504 s ≈ **25.1 分钟**；
  - 100 epoch ≈ **41.8 小时 ≈ 1.74 天**；
  - 按均值 0.280 s 算约 42.9 小时。
  - 实际时长随 241 的负载而变。
  - 旁证：14:47:22 启动，到 15:17:46 共 4,990 步。按 0.2727 s/步，4,990 步约需 22.7 分钟，与数据加载约 7 分钟后开训相符。
- **其他**：
  - 本运行的 RUN_LINEAGE 有 1 行（run_start），SHA `65414059…7e6c`；
  - `/home` 可用 5,565,121,597,440 B。

## 6. 241 上写入的位置

- 部署目录 `/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/`：18 个文件、job 对、`job/start_gpu.txt`、job 与 entry 日志、configs。
- 写域 `/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/`：运行输出。
- 除此之外没有写入 241 的任何位置，`/mnt/evo` 上的数据和环境都没有改动。没有 kill 或修改任何进程，没有使用 sudo。

## 7. 待裁定事项

1. **/mnt/evo 剩余空间 90.3 GB（96%）**，已低于 CL125 提到的 100 GB 线。
   - 15:17 时可用 90,281,635,840 B；CL125 结束时是 233.6 GB，下降来自他人写入。
   - 我们的训练读取的数据、解释器、冻结 manifest 源都在 evo 上。evo 写满不影响只读的数据读取，但如果有人清理 evo，训练会中断；输出在 /home，不受影响。
   - 是否需要和 241 的其他用户协调，或为数据与环境另做留存，请定。
2. **训练比 CL121 空载时慢约 1.8 倍**（0.273 对 0.151 s/步），等数据和计算两项都变慢，按估计 100 epoch 约 1.7–1.8 天。目前没有证据显示其中多少来自 D2（各自顺序）、多少来自主机负载，因为 GPU0 和 CPU 同时有他人重负载。是否需要专门测量，请定。
3. **seed 1 lineage 快照取的是 12:29 的状态**（28 行）。之后 seed 1 每完成一个 epoch 都会增加 lineage 行。本次运行绑定的是这个快照，这一点在论文与审计中如何表述，请定。
4. **输出目录名仍是 `task_CL125_formal_s20261007`**：这是 CL125 工具定下的名字，本任务按 PROMPT 没有改（D13）。
5. **跟踪已停止**：报告条件 (a) 已满足，之后的状态读取需要另行安排。工具是 `formal_241_corun\run_formal_status_241.py K`（K 从 2 开始），只读。
