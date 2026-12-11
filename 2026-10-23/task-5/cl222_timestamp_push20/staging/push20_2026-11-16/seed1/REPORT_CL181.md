# REPORT CL181：种子 1 最终 checkpoint 的正式运行（不含标签的部分）与最低可用性门

- 派发 `PROMPT_CL181_seed1_labelfree_and_gate_v4.md`，本机实测 SHA `564e7c57d7d886c53505f73b2c88e2ceca4739ef43602a064c7c9d479e39d9a2`。由 CL221 无人值守链执行（`PROMPT_CL221_seed1_unattended_chain.md` `a817b9d2…`，补充 01 `9b26e358…`），2026-11-16，+08:00。
- 依据（先核 SHA）：CL165 派发 `a8db802c…` 与 `REPORT_CL165.md` `0969b912…40cc`；CL166 派发 `82d69c4b…` 与 `REPORT_CL166.md` `509871de…03e9`。
- 训练结束的检测：CL221 轮询 2026-11-16 04:02:25 检测到 `terminal.json` 与 lineage epoch 100（见 CL221 `POLL_LOG.jsonl`）。
- VPN：02:11–02:12 断开一次，`rasdial` 重连一次成功（CL221 `VPN_LOG.jsonl`）；CL181 执行期间（04:0x–05:2x）没有断开。
- 远程调用都经 `phase_b/ssh_log.py`（密钥，BatchMode）：243 为 **#179、#180**（只读）；241 为 **#181–#203**（其中 #188–#197 是等待账本期间每 5 分钟一次的只读状态查询，#198 状态，#199 验收，#200、#203 取回）。rc 都为 0。243 上脚本打印的 `date` 比本机时钟慢约 3 分钟（#179 本机 04:03:55，243 打印 04:01:06），本报告的时间都用本机或 241 时钟。checkpoint 的两跳复制用 Windows OpenSSH `scp`（密钥，BatchMode，StrictHostKeyChecking），不经 ssh_log，SHA 核对经 ssh_log #180、#182 与本机 `sha256sum`。
- **没有触发任何停止条件。门的结论：通过。** 按派发到此停下等审查方（CL221 在 3.1 交接条件满足后继续 CL182）。

# 第一部分：CL165 的步骤（种子 1）

## 1. 种子 1 正常结束，取最终 checkpoint —— **通过**

**结论**：种子 1 已正常结束；冻结 epoch 100，SHA `84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70`；三处副本（243 原件、本机、241）SHA 都等于 lineage 最后一行的 `checkpoint_sha256`。

| 检查（243 只读，#179、#180） | 结果 |
|---|---|
| 训练进程已退出 | 由记录判断：`terminal.json` 存在，`state completed_finished`、`result.terminal_state finished`；`run_end_record.json` `terminal_state finished`、`controlled_stop null`、`completed_epochs 100`、target 100。**没有在 243 上运行 `ps`**（第 0 节允许的命令不含 `ps`），所以"进程已退出"是由这两份结束记录判断的，不是由进程表确认的 |
| 结束记录 | `job/terminal.json`（原文 `results/s1_terminal.json`，780 B）：reason "the run ended finished and its records pass the checks; this approves no evaluation, no resume and no further run"；`result.completed_epochs 100`；`last_complete_checkpoint` epoch 100、global_step 551,500、SHA `84e51bcd…`。`run_end_record.json`（`8b1809a8…`，原文 `results/s1_run_end_record.json`）：saved_epochs 1–100，notice "the target epoch was reached; COMMITTED is ledger billing, not training completion" |
| `RUN_LINEAGE.jsonl` | 101 行 = run_start 1 + checkpoint_complete 100；epoch 1–100 连续，prev 链逐行相接（每行 `prev_same_branch` 的 SHA 与 epoch 等于上一行），每行指向的文件都在 `checkpoints/` 列表里（`chain_ok True`）；文件 66,734 B，SHA `5f1e40e252d63e857f8cb73803fea12257a60764ca1466a1a67da7a9968720e8`（本机副本 `results/s1_lineage.jsonl` 同 SHA） |
| `checkpoints/` | 100 个文件（epoch 001–100，`…-b067089d59cd14d7d.ckpt`），`.part` 0 个 |
| 错误日志 | `job/stderr.txt` 0 B；`logs/formal-s20261006-v3.stderr` 6,857 B，末 40 行 error / Traceback 0 处，末行 `` `Trainer.fit` stopped: `max_epochs=100` reached. `` |
| 跳 0：243 原件 | #180 `sha256sum`：`84e51bcd…`，18,228,455 B，**一致** |
| 跳 1：243 → 本机 `ckpt\epoch=100-b067089d59cd14d7d.ckpt` | `scp -p`，本机 `sha256sum` `84e51bcd…`，**一致** |
| 跳 2：本机 → 241 `/home/thsxw/cl131/formal_s20261006/ckpt/` | `scp -p`（241 目录 #181 新建，开工前不存在），#182 `SHA_OK` |

**读到的值**（只报读到的）：
- 总训练时长：`terminal.json` `elapsed_s` 655,147.3 s ≈ 181.99 h；global_step 551,500。
- epoch 100 loss 均值（`step_log_rank0.jsonl` `tail -n 5516` 取得 epoch 100 全部 5,515 步 + epoch 99 末 1 步；`loss_hex` 按小端 float32 解码，5,515 步全部有限）：逐步平均 **−14,630.52**，按样本加权（`indices_count`）**−14,630.49**。种子 3 为 −14,612.12 / −14,612.28，种子 2 为 −14,632.18（同量级）。按派发只读最后一个 epoch，没有 epoch 99、epoch 1 的均值。
- 学习率：epoch 100 为 `0x1.89374bc6a7efap-16` = **2.34375e-5**（与种子 2、3 相同）。
- 显存峰值（`run_events.jsonl`，11 行）：max_memory_allocated 8,900,942,336 B，max_memory_reserved 9,873,391,616 B（与种子 2、3 读数相同）。
- **`terminal.json` 有 `disturbed: true`**，`others_policy continue_disclose`，`gate_counts {"idle": 1}`；`affected_epochs`：epoch 3 有 3 个他人 PID（3627738、3629715、3639994）。照实披露，不作判断。

**243 上实际读取的路径**（全部在第 0 节两个允许目录内；只用 `ls`、`stat`、`tail`、`sha256sum`、`cat`，`ionice -c2 -n7 nice -n 19`；解析都在本机）：
- 部署目录 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/`：`ls` 本目录、`job/`、`logs/`；`job/terminal.json`；`configs/formal-s20261006-v3.json`（`bbbec2de…`）；`job_payload.json`（部署根层，`384d90ef…`）；`job/stderr.txt`（stat + tail 40）；`logs/formal-s20261006-v3.stderr`（stat + tail 40）。
- 运行写域 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/`：`ls` 本目录、`runs/`、`checkpoints/`、`runs/067089d59cd14d7d871774d6019af63a/`；`RUN_LINEAGE.jsonl`（stat、sha、cat）；`runs/067089d59cd14d7d871774d6019af63a/run_end_record.json`（sha、cat）、`run_events.jsonl`（stat、cat，7,746 B）、`step_log_rank0.jsonl`（stat、`tail -n 5516`）；`checkpoints/epoch=100-b067089d59cd14d7d.ckpt`（stat、sha256sum、scp 读取一次）。
- 另：CL221 轮询脚本对 `job/terminal.json` 与 `RUN_LINEAGE.jsonl` 做 `stat`/`cat`/`tail -n 1`（CL221 §1 允许）。

## 2. 沿用的输入 —— **全部 SHA 一致，未重建**（#183）

| 输入 | 实测 SHA | 判定 |
|---|---|---|
| `formal_s20261007/cache_v2/HEADER.json` | `b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002` | 一致 |
| `formal_s20261007/cache_v2/WINDOWS.jsonl` | `0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57` | 一致 |
| `THROUGHPUT_7bT_WINDOWS.csv` | `01b3d9c8…b238` | 一致 |
| `THROUGHPUT_7bT_WINDOWS.txt` | `cc7d9d5d…17de` | 与 CL135/CL165 一致 |
| `MAP_TIE_ORDER_403_RECORDS.csv` | `af0c2735…85dc` | 一致 |
| 工具包 `tools_sha256`（241 上运行时计算） | `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26` | 一致 |
| `cl135_steps.py` | `cbba03e2…` | 一致 |
| `cl143_t3.py`（241 源与副本） | `ed438257…bb85` | 一致 |
| `bound_seed2.json` | `f8ef0dcb…c0b6` | 与 CL131 登记一致 |

- 做法同 CL165：241 上 `formal_s20261007/code/`（21 个文件，不含 `__pycache__`）原样复制到 `formal_s20261006/code/`，复制前后逐文件 SHA 清单逐字节相同（`CODE_COPY_IDENTICAL`；清单 `out/s2_code_dst_sha.txt` `4c22df8c…`，与 CL165 相同）。`cl143_t3.py` 只读复制到 `formal_s20261006/t3/`。缓存原地只读使用。
- 按派发未做 7b-T 测速和 CL137 对照。

## 3. 不变量测试（最终 checkpoint）—— **全部在容差内**（#184，04:06:19–04:07:06）

- 卡：**GPU1**（bus `00000000:04:00.0`），空闲 19,135 MiB，**他人进程 2 个 / 12,980 MiB**（thsxw 账号 WOMD 训练 `womd_training/cl213/restart_v2` 10,258 MiB；waynecheng191 的 `swin-t/run_recov.py` 2,722 MiB）。GPU0 同样 2 个他人进程（13,022 MiB），两张卡都没有空卡，按"空闲不少于 8 GiB、取较多者"选 GPU1。`CUBLAS_WORKSPACE_CONFIG=:4096:8`，`matmul_precision highest`，确定性开启。

| 测试 | 范围 | 最大差 | 出现最大差的窗口 | Top-1 变化 | 判读 | 种子 3（CL165） |
|---|---|---|---|---|---|---|
| T1/T2/T4 | 100 窗口，71,276 个动作，写回 1,400 次 | — | — | — | **通过** | 同（`s3_check.json` 同 SHA `2ae9dd9e…`） |
| T5 | 100 窗口 | 轨迹 0 m，分数 0 | — | 0 | **通过（逐位一致）** | 逐位一致 |
| 置换 | 400 次 | **2.290e-5 m**；分数 1.49e-8 | `2021.06.15.17.10.27_veh-47\|1623795554999956\|ego` | 0/400 | **通过** | 2.289e-5 m，同量级 |
| 批次翻转 | 300 次 | **1.755e-4 m**；分数 2.98e-7 | `2021.07.13.17.36.02_veh-12\|1626202065000376\|ego`（批首） | 0/300 | **通过** | 2.174e-4 m，同量级 |
| T3（名单窗口） | 0 个窗口适用 | — | — | — | 不适用（同 CL135/CL165） | 不适用 |

- 工具字段 `perm_within_tol` / `batch_flip_within_tol` 按旧 1e-5 口径显示 false；按 11-11 裁定的 ≤1e-3 m 且 Top-1 不变判读，同 CL135/CL165。
- 文件：`results/out_241/out/s3_check.json`（`2ae9dd9e…`）、`results/out_241/out/s3_invariants.json`（`6442e6a022a1725a5492f7f26bdeadc8878c55367180b91fd7752c8666eefc8d`）。

## 4. 403 条并列顺序记录的对照 —— **403/403 逐位一致**（#185，04:07:14–04:07:41）

- 卡：**GPU1**，空闲 19,135 MiB，他人进程 2 个 / 12,980 MiB（同上）。
- H5：新 `h5_b1/0.h5` 23,043,800,111 B / mtime 1794389719；旧 `dev-v1-autobot-full/0.h5` 22,508,087,979 B / mtime 1793212812（与 CL135、CL165 相同）。

| 项 | 结果 | 种子 3 |
|---|---|---|
| 记录数 | 403 | 403 |
| `map_polylines` 输入不同 / 智能体输入不同 | 403 / 0 | 403 / 0 |
| 最大轨迹差 / 分数差 | **0 m / 0** | 0 / 0 |
| Top-1 变化 / 超出容差 | 0 / 0 | 0 / 0 |
| 输出逐位一致 | **403/403** | 403/403 |

- 文件：`results/out_241/out/s4_cmp403.json`（`7d4e65559bbdbdd25ba9a0f13cba571f03646b02add91cc7a75fb5fb974d1299`）。

## 5. 全量动作账本 —— **验收全部通过；动作身份与种子 2 逐窗相同**

- 启动（#186，04:07:48–04:08:28）：卡 **GPU1**，空闲 19,135 MiB，他人进程 2 个 / 12,980 MiB；`nohup setsid sh ledger_run.sh`（`1aa870ea…`），每遍 `/usr/bin/time -v`。命令同 CL165：`cl131.ledger --cache …/formal_s20261007/cache_v2 --out /home/thsxw/cl131/formal_s20261006/ledger --matmul-precision highest --batch-size 128 --store full`，`CUDA_VISIBLE_DEVICES=1`，`CUBLAS_WORKSPACE_CONFIG=:4096:8`。启动后 GPU1 上账本进程 4,404 MiB。
- 第 6 步 04:08:41–04:09:32 在 GPU0 并行运行。
- 体积检查（工具写入前）：估计 12,435,532,686 B，上限 593,101,434,060 B（/home 剩余 5,931,014,340,608 B 的 10%），通过。实际 12,452,154,388 B（与种子 2、3 相同字节数）。

| 遍 | 结果 | 用时 | 内存峰值 | 退出 | 种子 3 |
|---|---|---|---|---|---|
| 第 1 遍 | 写入 2,915，动作 1,688,922，`not_cached` 0 | 45:02.7 | 1.83 GB | rc=0 | 25:15.6，同量级 |
| 第 2 遍（同一命令） | **2,915 全部校验后跳过**，写入 0 | 4:02.8 | 1.11 GB | rc=0 | 0:23.2 |

验收（#199，`s5_accept.json` `21723714…`；脚本同 CL165 `s5_accept.sh`，只换路径与 checkpoint）：

| 项 | 结果 |
|---|---|
| 窗口数 / 不同窗口 | 2,915 / 2,915 |
| 动作总数 | **1,688,922** |
| 逐窗 `n_actions = 1 + n_occ + 14·L_w`（n_occ、L_w 取自 cache_v2 meta） | 不符 **0** |
| 分片 SHA（241 上重算 2,915 个，`s5_ledger_shard_sha.txt` `0f630b32…`）与 `LEDGER.jsonl` | 不符 **0** |
| 每行 `cache_npz_sha256` 与 `cache_v2/WINDOWS.jsonl` | 不符 **0** |
| 账本头部 `cache_header_sha256` 与 cache_v2 头部、与种子 2 账本头部 | 相同（`91c191dc…`） |
| 头部 `tools_sha256` / checkpoint | `914a27ae…` / `84e51bcd…`，epoch 100，global_step 551,500，highest，deterministic true，torch 2.11.0+cu128，CUDA 12.8，cuDNN 91900，`autobot.py` `ab3e1f1e…`，run_id `067089d59cd14d7d871774d6019af63a` |
| **动作身份与种子 2 账本逐窗比较** | 比较 2,915 窗口，**不同 0**；种子 2 分片缺失或 SHA 不符 0 |

- 身份比较方法同 CL165：只访问 `side_json`、`a_type`、`o_slot`、`i_index`，**没有访问 `traj`、`probs`、`top1`**。
- 取回本机 `results/out_241/`：

| 文件 | SHA-256 |
|---|---|
| `ledger/HEADER.json` | `7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491` |
| `ledger/LEDGER.jsonl`（索引） | `f7d35ca19767129c46a9214f163b44383daf40dd15b0e0c96e54683130196b14` |
| `out/s5_ledger_shard_sha.txt` | `0f630b32f19181b9e86dfe7de39bdfa2917a7632e32571368015e5e363356054` |
| `out/s5_accept.json` | `217237142a469c52dd314d60a18702b965df7f46a03e3751aa95286a4a83757b` |

- 分片本体（2,915 个 npz，12.45 GB）留在 241 `/home/thsxw/cl131/formal_s20261006/ledger/w/`。

## 6. T3 补充测试 —— **全部逐位不变**（#187，04:08:41–04:09:32）

- 卡：**GPU0**（bus `00000000:02:00.0`），空闲 19,116 MiB，他人进程 2 个 / 13,002 MiB（GPU1 当时 3 个进程含本任务账本，空闲 14,726 MiB，按规则取空闲较多的 GPU0）。
- 输入、扰动、批次位置与 CL143/CL165 完全相同（同一脚本 `ed438257…`，只换 checkpoint 与输出前缀）；`/usr/bin/time`：0:51.1，内存峰值 2.30 GB，Exit 0。

| 组 | 扰动 | 输入 | 逐位不变 | 有差异 | Top-1 变化 | 最大 xy 差 | 最大分数差 | 非有限 | 跳过 | 种子 3 |
|---|---|---|---|---|---|---|---|---|---|---|
| 甲（423 不满员 S0） | P1 | 423 | 423 | 0 | 0 | 0 | 0 | 0 | 0 | 同 |
| 甲 | P2 | 420 | 420 | 0 | 0 | 0 | 0 | 0 | 3 | 同 |
| 甲 | P3 | 423 | 423 | 0 | 0 | 0 | 0 | 0 | 0 | 同 |
| 乙（1,400 删除状态） | P1/P2/P3 | 各 1,400 | 各 1,400 | 0 | 0 | 0 | 0 | 0 | 0 | 同 |

- 对照 R0 与 R0′：甲、乙两组都逐位一致（`control_R0_vs_R0prime_bitwise true`）。
- 文件：`results/out_241/t3/cl181_t3_summary.json`（`5b074819…`）、`results/out_241/t3/cl181_t3_per_input.csv`（`9c43fc78…`，1,824 行；与 CL143/CL165 的逐输入表 SHA 相同）、`results/out_241/t3/run.time`（`0a7c1ce2…`）。

# 第二部分：CL166 的步骤（种子 1）

## 结论

**最低可用性门：通过。** 两项比较都可计算；日均差的均值都 < 0，双侧 95% 区间上界也都 < 0。

| 比较 | vehicle-day 数 | 日均差的均值（mm） | 双侧 95% 区间上界（mm） | 可计算 | 通过 |
|---|---|---|---|---|---|
| Top-1 ADE：模型 − 常速度参照 | 40 | **−360.603** | **−292.462** | 是 | **是** |
| minADE@6：模型 − K=6 参照 | 40 | **−366.216** | **−321.744** | 是 | **是** |

- 全精度：Top-1 均值 −360.60297764283115、上界 −292.4620997091509；minADE@6 均值 −366.21561070967846、上界 −321.7440605677314。
- bootstrap：配对 vehicle-day，不分层，10,000 次，PCG64 种子 20261021，百分位法；上界取下标 9749。由 `ego_scorer.minimum_usability_gate` 计算（`score` 内部调用）。

## 0. 补充核对：训练所用模型源码 SHA 与 `bound_seed2.json` —— **通过**

- 种子 1 训练记录（243 只读，#179）：部署根层 `job_payload.json`，SHA `384d90ef237ee84729d2ea2f7c5faf86c9f1e8ebf4cbd5774e6e93cd7f8e5363`（本机按读到的字节复原为 `results/s1_job_payload.json`，同 SHA）。取 `common.bound_source_sha256`（CL166 已说明 `template.fields.bound_source_sha256` 是字段说明，不是源码清单）。
- `bound_seed2.json`：本机 `cl131_post_seed2_tools/phase_b/bound_seed2.json` 与 241 `formal_s20261006/code/bound_seed2.json` 都是 `f8ef0dcb…c0b6`。
- 比较在本机进行（`results/s0_bound_compare.json`）：16 个文件，文件名集合相同，**16/16 的 SHA 逐项相同**，没有不同的文件。

## 1. 允许输出的各项（CL149 派发 §5）

**覆盖**：评估名单 795 个窗口；H5 有记录 795 个，覆盖缺口 0；不在名单里的记录 0 个。

**共同子集**：795 个窗口，40 个 vehicle-day，40 条 recording；被排除 0 个；两个参照都可用 795 个，原因计数为空；参照速度对的滞后都为 0 帧；零速度窗口 0 个。

**共同子集上的日等权均值**（窗口 → recording → vehicle-day，由 `score` 计算）

| 量 | 值（mm） |
|---|---|
| 模型 Top-1 ADE | 299.76（299.76029135988415） |
| 常速度 ADE | 660.36 |
| 模型 minADE@6 | 118.96（118.96159190594157） |
| K=6 参照 minADE@6 | 485.18 |

**全部已评分窗口**（795 个，与共同子集相同）

| 量 | 值（mm） |
|---|---|
| 模型 Top-1 ADE | 299.76 |
| 模型 minADE@6 | 118.96 |
| 模型 FDE（最后一个有效评分帧） | 779.64 |

- 掩码核对（`mask_checks`）：`checked` 795，`all_equal` True。
- 没有计算、打印或保存任何动作的损失或收益。账本里 S0 以外的行没有用于计算。

## 2. 入口脚本与测试

- 沿用 `T5\cl149_seed2_usability_gate\cl149_gate.py`（`3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8`），**没有改**，只换路径参数（账本目录与账本 `HEADER.json` SHA `7feb17bc…`）。部署包与 CL149 的 `deploy_cl149.tar`（`7b3cb573…`）逐字节相同；解包后 241 上 `cl149_gate.py` `32331495…`、`ego_scorer.py` `2c422b83…`、`reference_predictors.py` `c742eae5…`、`eligibility_v1_0_1.py` `0de57301…`、matched 名单 `fcbe0c2d…`，都与登记一致。
- 4 项合成测试：在本机用未改的 `test_cl149_gate.py`（`a8efd905…`）对同一入口脚本重跑，**4/4 通过**（`Ran 4 tests … OK`），输出 `test_cl149_gate.cl181.out.txt`。在本机跑的理由同 CL166。

## 3. 阶段 A1（不读真值）—— 与 CL149、CL166 的 A1 逐字节相同

- #201，05:17:02–05:20:34；只用 CPU（`CUDA_VISIBLE_DEVICES` 置空），`nice -n 19`；用时 2:39，内存峰值 111 MB，Exit 0。开始前 `nvidia-smi`：两张卡各 2 个他人进程，本步骤没有用 GPU。
- 输入核对：种子 1 账本 `HEADER.json` `7feb17bc…`；cache_v2 `HEADER.json` `b3beef9b…`；窗口名单 `b8437ddb…`；场景映射 `31a32838…`；新 dev H5 全文 `ab698b23…34fa`；`tools_sha256` `914a27ae…`。A2 开始前另核对账本头部含种子 1 的 checkpoint SHA `84e51bcd…`（计数 1）。
- **`A1_REHEARSAL.json` 的 SHA 为 `f0bb7b648ddc3a6c42a2187a68bc16e25db328d931a5b0d24831f11a31ac1181`，与 CL149、CL166 的 A1 文件逐字节相同**：

| 核对项 | 结果 |
|---|---|
| matched 名单的 recording / vehicle-day | 40 / 40；每个 vehicle-day 1 条 recording |
| 评估名单的窗口数 | 795 |
| H5 有记录 / 覆盖缺口 | 795 / 0 |
| 不在 matched 名单而被排除的窗口 | 2,120 |
| 两个参照可用 / 不可用 | 795 / 0，原因计数为空 |
| 资格判定通过 | 795 / 795 |
| 30 个评分时刻全部有效 | 795 / 795 |
| 时间戳 51 个，且第 20 帧等于锚点 | 795 / 795 |
| 模型 S0 输出为有限值 | 795 / 795 |
| 评估身份列表的 SHA | `e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35` |

## 4. 阶段 A2（读真值，算门）

- #202，05:20:43–05:20:56；只用 CPU，`nice -n 19`；用时 0:12.9，内存峰值 112 MB，Exit 0。
- 解锁：冻结稿复制到 241 `formal_s20261006/gate/` 后重算 SHA `9bc95cf8…fd`，一致；只生成一个解锁文件 `unlock_minimum_usability_gate.json`（`8189fe2c…`），`purpose minimum_usability_gate`，口令格式同 CL149；`H5Truth` 在打开 H5 之前调用 `check_split`。
- 入口先核对评估身份列表 SHA 等于 A1 的 `e20e418b…`，然后读 795 个窗口的 `center_gt_trajs`、`center_gt_trajs_mask`（`truth_windows_read 795`），调用 `score`。
- 51 帧时间戳按 11-13 11:37 的裁定用甲（名义网格），与 CL149、CL166 相同；没有新的偏离。
- 结果文件：
  - `results/gate/GATE_RESULT.json`（`71ca28b91305426446da3e74e15ad3f88eb7269794f9ef1d29d633b290da37c3`）：`score` 的完整返回值，只含 S0 各量；
  - `results/gate/GATE_PER_WINDOW_S0.csv`（`398b4c422ecece8b4487cd69cf1acff491d4e890f1bb166941a679a2468cca94`，795 行 + 表头）：由 CL166 的 `make_per_window_csv.py`（`37cfb187…`，原样复制）从 `GATE_RESULT.json` 写出。
- 真值访问已作为**第 19 条（种子 1）**追加到 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`（只追加，追加后文件 SHA `958ccabb…`）。

# 约束遵守情况

- 243：只读，只用 `ls`、`stat`、`tail`、`sha256sum`、`cat`（加 `scp` 读取 epoch 100 checkpoint 一个文件），都在第 0 节两个允许目录内，`ionice -c2 -n7 nice -n 19`；读取的路径见第一部分 §1。没有运行 `ps`、`python` 或任何写操作；没有碰 job、训练进程、账本守护进程或其他账号的进程。
- checkpoint 只经本机中转，没有在 243 与 241 之间直接传。
- 没有运行 `cl131.scoring` 的打分流程或 `cl131.predictor_quality`（门只用了 `scoring.H5Truth`）；只生成 `minimum_usability_gate` 用途的解锁文件。没有读或列出 confirmation / sealed。没有读种子 2、3 的打分或分析结果；种子 2 账本只读了身份字段。
- 数值配置：所有 GPU 步骤 `highest`、确定性开启、`CUBLAS_WORKSPACE_CONFIG=:4096:8`；门的两个阶段只用 CPU。
- 选卡：每次连接先 `nvidia-smi`；两张卡全程各有 2 个他人进程（其中一个是本账号的 WOMD 训练），没有空卡，按"空闲 ≥ 8 GiB、取较多者"选卡（见各节）；没有等待；没有 kill / 干扰任何进程，没有触碰 MPS；没有 OOM。
- 没有 sudo，没有安装，SSH 密钥 + `BatchMode=yes`，没有向已有终端发送输入，没有删除任何文件。
- 241 只写 `/home/thsxw/cl131/formal_s20261006/`（#181 新建）；本机只写 `T5\cl181_seed1_labelfree_and_gate\`，外加 `DEV_TRUTH_ACCESS_LOG.md` 第 19 条与 ssh_log 自动写入的 #179–#203。

# 工具改动

- **无。** CL131 工具包、`cl135_steps.py`、`cl143_t3.py`、`cl149_gate.py`、`make_per_window_csv.py` 均原样使用。远程 shell 脚本由 CL165/CL166 的脚本替换路径、种子目录（`formal_s20261008` → `formal_s20261006`）、checkpoint 名与 SHA、账本头部 SHA 得到（模板在 `tpl\`，填好的在本目录）；新增 `s1_check_243.sh`、`s1b_check_243.sh`（243 只读）、`s1c_mkdir_241.sh`、`s1d_sha_241.sh`。

# 需要裁定或注意的事项

1. **"进程已退出"的判断依据**：243 上不允许 `ps`，所以由 `terminal.json`（`completed_finished` / `finished`）与 `run_end_record.json`（`finished`、`controlled_stop null`、100 epoch）判断，没有用进程表确认。
2. **CL221 轮询脚本的字段读取错误**：04:02:25 那次检查，轮询脚本在 `terminal.json` 顶层找 `terminal_state`、`completed_epochs`（实际在 `result` 下，与种子 3 的 `terminal.json` 结构相同），所以以"不明确"码 20 退出。随后用同一只读命令重读一次，确认字段与种子 3 一致、正常结束后才继续。详见 CL221 记录。
3. **种子 1 `disturbed: true`**：epoch 3 有 3 个他人 PID，只披露。
4. **两张卡都不空**：所有 GPU 步骤都在有他人进程（约 13 GiB）的卡上运行，空闲约 19 GiB，满足共卡规则。
5. **第 0 步的比较在本机进行**：payload 由 243 只读取得（字节与 243 上 SHA 一致），`bound_seed2.json` 用本机副本（与 241 同 SHA），不同于 CL166 在 241 上比较；比较对象与判据相同。
