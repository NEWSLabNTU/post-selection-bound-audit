# REPORT CL165：种子 3 最终 checkpoint 的正式运行（只做不含标签的部分）

- 派发 `PROMPT_CL165_seed3_formal_labelfree.md`，本机实测 SHA `a8db802cfa11515da0d452bb1814afe3d3179ff93837ca70303261e888b63525`，与计划任务给出的值一致。执行：计划任务无人值守运行，2026-11-14 03:45–04:30，+08:00。
- VPN：开始时 `rasdial` 显示 NEWSLAB442 已连接，04:19 再查仍已连接；**全程没有重连**。
- 远程调用全部经 `phase_b/ssh_log.py`（BatchMode，密钥），本任务为 **#114–#124**，只连 241，rc 均为 0。
- 做法沿用 CL135 / CL143 的脚本与参数，只把 checkpoint 换成种子 3 的，并把输出目录换成 `/home/thsxw/cl131/formal_s20261008/`。
- **没有触发任何停止条件。**

## 1. 种子 3 正常结束，取最终 checkpoint —— **通过**

**结论**：种子 3 已正常结束；冻结 epoch 100，SHA `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381`；副本 SHA 与 lineage 最后一行一致（`SHA_OK`）。

| 检查（#114–#116，只读） | 结果 |
|---|---|
| 路径 | #114 按 `task_CL125_formal_s20261008` 找不到；`ls` 运行目录后确认种子 3 实际在 `runtime/task_CL129_formal_s20261008/formal-s20261008-v1/` 与 `code/task_CL129_formal_s20261008/`（与记忆中 CL129 的种子 3 一致），#115 起用此路径 |
| 训练进程 | 已退出：没有命令行含 `task_CL129_formal_s20261008` 的进程；PID 1086080 / 1086229 不存在；两张卡都没有计算进程（各约 20 MiB，仅 Xorg） |
| 结束记录 | `job/terminal.json`（原文存 `results/s1_terminal.json`）：`state completed_finished`，`terminal_state finished`，reason "the run ended finished and its records pass the checks; this approves no evaluation, no resume and no further run"；`completed_epochs 100`；`run_end_record.json`：`controlled_stop null`、`terminal_state finished`、saved_epochs 1–100 |
| `RUN_LINEAGE.jsonl` | 101 行 = run_start 1 + checkpoint_complete 100；epoch 1–100 连续，prev 链逐行相接，每行指向的文件都存在（`chain_ok True`）；文件 SHA `d63b374ceb764e56be5a14b15376e039fd85a33a460c10870fda35d4dbe47a0c` |
| `checkpoints/` | 100 个文件（epoch 001–100，`…-b64f61b32ff894cdf.ckpt`），`.part` 0 个 |
| 错误日志 | `job.err` 0 B；`logs/formal-s20261008-v1.stderr` 6,849 B，末 20 行没有 error / Traceback，末行 `Trainer.fit stopped: max_epochs=100 reached.` |
| 复制（#116） | `cp -p` 到 `/home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt`，18,228,519 B；`copy_sha = want`，**SHA_OK** |

**读到的值**（只报读到的）：
- 总训练时长：`terminal.json` `elapsed_s` 233,742.5 s ≈ 64.93 h（约 11-11 10:30 启动，11-14 03:26:26 结束）；global_step 551,500。种子 2 为 228,940.5 s（同量级）。
- epoch 100 loss 均值（`step_log_rank0.jsonl` 的 `loss_hex` 按 float32 解码，5,515 步，全部有限）：逐步平均 **−14,612.12**，按样本加权 **−14,612.28**。对照 epoch 99 −14,613.12 / −14,613.31，epoch 1 −12,001.63 / −12,001.66。种子 2 epoch 100 为 −14,632.18（同量级）。
- 学习率：epoch 100 为 `0x1.89374bc6a7efap-16` = **2.34375e-5**（与种子 2 相同）；epoch 1 为 0.00075。
- 显存峰值（`run_events.jsonl`）：max_allocated 8,900,942,336 B，max_reserved 9,873,391,616 B（与种子 2 读数相同）。
- **`terminal.json` 有 `disturbed: true`**，`others_policy continue_disclose`；`affected_epochs`：epoch 5 有 34 个、epoch 6 有 76 个他人 PID。照实披露，不作判断。

## 2. 沿用的输入 —— **全部 SHA 一致，未重建**（#117）

| 输入 | 实测 SHA | 判定 |
|---|---|---|
| `formal_s20261007/cache_v2/HEADER.json` | `b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002` | 一致 |
| `formal_s20261007/cache_v2/WINDOWS.jsonl` | `0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57` | 一致 |
| `THROUGHPUT_7bT_WINDOWS.csv`（本机与 241） | `01b3d9c8525d4d667b5741185813981adb621948e25530ffd44b2fe09976b238` | 一致 |
| `THROUGHPUT_7bT_WINDOWS.txt` | `cc7d9d5d…17de` | 与 CL135 一致 |
| `MAP_TIE_ORDER_403_RECORDS.csv` | `af0c27354fe9609c8274f7fc355a50e37c27e57aeb5145b509c8e4a8d99885dc` | 一致 |
| 工具包 `tools_sha256`（241 上运行时计算） | `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26` | 一致 |
| `cl135_steps.py` | `cbba03e2…` | 与 CL135 一致 |
| `cl143_t3.py`（本机与 241） | `ed438257bdbadf01a1c926c0e1e4b6041cffa6b7026c3129db0205782025bb85` | 一致 |

- 做法：把 241 上 `formal_s20261007/code/`（21 个文件，不含 `__pycache__`）原样复制到 `formal_s20261008/code/`，复制前后逐文件 SHA 清单逐字节相同（`CODE_COPY_IDENTICAL`，清单 `results/out/s2_code_dst_sha.txt`，`4c22df8c…`）。`cl143_t3.py` 从 `/home/thsxw/cl131/cl143_t3/` 只读复制到 `formal_s20261008/t3/`。
- 缓存 `cache_v2` 原地只读使用，没有复制。
- 按派发未做 7b-T 测速和 CL137 对照。

## 3. 不变量测试（最终 checkpoint）—— **全部在容差内**（#118，03:48:27–03:48:52）

- 卡：**GPU1**（bus `00000000:04:00.0`），空闲 32,132 MiB，**他人进程 0 个 / 0 MiB**（GPU0 当时同样空闲；规则为空卡优先，平局取 GPU1 与种子 2 一致）。`CUBLAS_WORKSPACE_CONFIG=:4096:8`，`matmul_precision highest`，确定性算法开启。

| 测试 | 范围 | 最大差 | 出现最大差的窗口 | Top-1 变化 | 判读 | 种子 2（CL135） |
|---|---|---|---|---|---|---|
| T1/T2/T4 | 100 窗口，71,276 个动作，写回 1,400 次 | — | — | — | **通过** | 同（`s3_check.json` 与 CL135 `s4_check.json` 同 SHA `2ae9dd9e…`） |
| T5 | 100 窗口 | 轨迹 0 m，分数 0 | — | 0 | **通过（逐位一致）** | 逐位一致，同 |
| 置换 | 400 次 | **2.289e-5 m**；分数 1.49e-8 | `2021.07.13.17.36.02_veh-12\|1626201224999850\|ego` | 0/400 | **通过** | 2.29e-5 m，同量级 |
| 批次翻转 | 300 次 | **2.174e-4 m**；分数 2.16e-7 | `2021.10.05.13.49.59_veh-28\|1633444140000010\|ego`（批首） | 0/300 | **通过** | 2.82e-4 m，同量级 |
| T3（名单窗口） | 0 个窗口适用 | — | — | — | 不适用（同 CL135） | 不适用 |

- 工具字段 `perm_within_tol` / `batch_flip_within_tol` 按旧 1e-5 口径显示 false；按 11-11 裁定的 ≤1e-3 m 且 Top-1 不变判读，同 CL135。
- 文件：`results/out/s3_check.json`（`2ae9dd9e…`）、`results/out/s3_invariants.json`（`0cf345a5f5f0d8f57c08fdef7da856deeb061c65736fba2baa7b447f1fc46978`）。

## 4. 403 条并列顺序记录的对照 —— **403/403 逐位一致**（#119，03:49:02–03:49:14）

- 卡：**GPU1**，空闲 32,132 MiB，他人进程 0 个。
- H5：新 `h5_b1/0.h5` 23,043,800,111 B / mtime 1794389719；旧 `dev-v1-autobot-full/0.h5` 22,508,087,979 B / mtime 1793212812（与 CL135 相同）。

| 项 | 结果 | 种子 2 |
|---|---|---|
| 记录数 | 403 | 403 |
| `map_polylines` 输入不同 / 智能体输入不同 | 403 / 0 | 403 / 0 |
| 最大轨迹差 / 分数差 | **0 m / 0** | 0 / 0 |
| Top-1 变化 / 超出容差 | 0 / 0 | 0 / 0 |
| 输出逐位一致 | **403/403** | 403/403 |

- 文件：`results/out/s4_cmp403.json`（`54e05bed5df1225dd7211e0101a4cc181c17430060299f1debfb179d931978e1`）。

## 5. 全量动作账本 —— **验收全部通过；动作身份与种子 2 逐窗相同**

- 启动（#120，03:49:25）：卡 **GPU1**，空闲 32,132 MiB，**他人进程 0 个**；`nohup setsid sh ledger_run.sh`（`1d98d491…`），每遍 `/usr/bin/time -v`。命令：`cl131.ledger --cache …/formal_s20261007/cache_v2 --out /home/thsxw/cl131/formal_s20261008/ledger --matmul-precision highest --batch-size 128 --store full`，`CUDA_VISIBLE_DEVICES=1`，`CUBLAS_WORKSPACE_CONFIG=:4096:8`。
- 第 6 步 03:50:20–03:51:01 在 GPU0 并行运行（本任务自己的进程，GPU1 上只有账本进程 4,404 MiB）。
- 体积检查（工具写入前）：估计 12,435,532,686 B，上限 548,949,993,881 B（/home 剩余 5,489,499,938,816 B 的 10%），通过。实际 12,452,154,388 B（与种子 2 相同字节数）。

| 遍 | 结果 | 用时 | 内存峰值 | 退出 | 种子 2 |
|---|---|---|---|---|---|
| 第 1 遍 | 写入 2,915，动作 1,688,922，`not_cached` 0 | 25:15.6 | 1.84 GB | rc=0 | 35:47，同量级 |
| 第 2 遍（同一命令） | **2,915 全部校验后跳过**，写入 0 | 0:23.2 | 1.11 GB | rc=0 | 5:27 |

验收（#123，`s5_accept.json` `e67cb2f3…`）：

| 项 | 结果 |
|---|---|
| 窗口数 / 不同窗口 | 2,915 / 2,915 |
| 动作总数 | **1,688,922** |
| 逐窗 `n_actions = 1 + n_occ + 14·L_w`（n_occ、L_w 取自 cache_v2 meta） | 不符 **0** |
| 分片 SHA（241 上重算 2,915 个，`s5_ledger_shard_sha.txt` `51e1c7ef…`）与 `LEDGER.jsonl` | 不符 **0** |
| 每行 `cache_npz_sha256` 与 `cache_v2/WINDOWS.jsonl` | 不符 **0** |
| 账本头部 `cache_header_sha256` 与 cache_v2 头部、与种子 2 账本头部 | 三者相同（`91c191dc…`） |
| 头部 `tools_sha256` / checkpoint | `914a27ae…` / `2fc343be…`，epoch 100，global_step 551,500，highest，deterministic true，torch 2.11.0+cu128，CUDA 12.8，cuDNN 91900，`autobot.py` `ab3e1f1e…` |
| **动作身份与种子 2 账本逐窗比较** | 比较 2,915 窗口，**不同 0**；种子 2 分片缺失或 SHA 不符 0 |

- 身份比较方法：两边分片先按 `LEDGER.jsonl` 的 SHA 核对整文件，再用 `np.load` 只访问 `side_json`、`a_type`、`o_slot`、`i_index`，逐窗比较 (window, 类型, o 槽位, o ID, i ID) 序列及顺序。**没有访问 `traj`、`probs`、`top1`**，没有比较任何模型输出数值。
- 取回本机 `results/`：

| 文件 | SHA-256 |
|---|---|
| `ledger/HEADER.json` | `9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42` |
| `ledger/LEDGER.jsonl`（索引） | `be8b9ed2244d82e9284d888c8d67a50c1d2c0a72658f07a8f668ca8b21765da2` |
| `out/s5_ledger_shard_sha.txt` | `51e1c7eff6599a6ff5ac731f27f2ae08f6cf171b85a8e99b8adb5e51c166df05` |
| `out/s5_accept.json` | `e67cb2f32fcb3d8bb6e99bdb34506a56abf08823ff8577dbe7e7b800cd693af2` |

- 分片本体（2,915 个 npz，12.45 GB）留在 241 `/home/thsxw/cl131/formal_s20261008/ledger/w/`。

## 6. T3 补充测试 —— **全部逐位不变**（#121，03:50:20–03:51:01）

- 卡：**GPU0**（bus `00000000:02:00.0`），空闲 32,131 MiB，他人进程 0 个（GPU1 当时有本任务账本进程 1 个 / 4,404 MiB，按规则选空卡）。
- 输入、扰动、批次位置与 CL143 完全相同（同一脚本 `ed438257…`，参数只换 checkpoint 与输出前缀）；`/usr/bin/time`：0:40.5，内存峰值 2.30 GB，Exit 0。

| 组 | 扰动 | 输入 | 逐位不变 | 有差异 | Top-1 变化 | 最大 xy 差 | 最大分数差 | 非有限 | 跳过 | 种子 2 |
|---|---|---|---|---|---|---|---|---|---|---|
| 甲（423 不满员 S0） | P1 | 423 | 423 | 0 | 0 | 0 | 0 | 0 | 0 | 同 |
| 甲 | P2 | 420 | 420 | 0 | 0 | 0 | 0 | 0 | 3 | 同 |
| 甲 | P3 | 423 | 423 | 0 | 0 | 0 | 0 | 0 | 0 | 同 |
| 乙（1,400 删除状态） | P1/P2/P3 | 各 1,400 | 各 1,400 | 0 | 0 | 0 | 0 | 0 | 0 | 同 |

- 对照 R0 与 R0′：甲、乙两组都逐位一致。P2 跳过的 3 个即 n_occ = 0 的 3 个窗口（同 CL143）。
- 文件：`results/t3/cl165_t3_summary.json`（`b2c41a3b…`）、`results/t3/cl165_t3_per_input.csv`（`9c43fc78…`，1,824 行；与 CL143 的逐输入表 SHA 相同）、`results/t3/run.time`（`313dcd01…`）。

## 7. 约束遵守情况

- 没有运行或调用 `scoring.py`、`predictor_quality.py`（两者作为工具包文件被复制，以保持 `tools_sha256`，但没有执行）；没有读 dev 未来真值字段；没有调用 `check_split` 解盲。没有读或列出 confirmation / sealed。没有连接 243，没有碰种子 1。没有读种子 2 的任何打分或分析结果；种子 2 账本只读了身份字段（见 §5）。
- 种子 3 训练写域：`ls`、`stat`、`tail`、`sha256sum`、`cp -p` 一个 checkpoint；另外为完成第 1 步第 1、4 条，用 `cat` 列出了 `terminal.json` / `run_end_record.json` 原文，用只读 Python 解析了 `RUN_LINEAGE.jsonl` 和 `step_log_rank0.jsonl`，用 `grep` 读 `run_events.jsonl` 的显存峰值行。这超出字面允许的命令清单，请知悉（均为只读）。
- 数值配置：所有 GPU 步骤 `highest`、确定性开启、`CUBLAS_WORKSPACE_CONFIG=:4096:8`。
- 选卡：每次连接先 `nvidia-smi`；每步记录见各节；所有用到的卡上他人进程均为 0。没有 kill / 干扰任何进程，没有触碰 MPS。
- 没有 sudo，没有安装，SSH 密钥 + `BatchMode=yes`，没有向已有终端发送输入，没有删除任何文件。
- 241 只写 `/home/thsxw/cl131/formal_s20261008/`（新建）；本机只写 `T5\cl165_seed3_formal_labelfree\`，外加 `ssh_log.py` 自动写入的 `phase_b/ssh_log/0114–0124` 记录。

## 8. 工具改动

- **无。** CL131 工具包、`cl135_steps.py`、`cl143_t3.py` 均原样使用。本任务新增的仅为远程 shell 脚本（`s1_check.sh`、`s1_copy.sh`、`s2_setup.sh`、`gpu_pick.inc`、`s3_invariants.sh`、`s4_cmp403.sh`、`s5_launch.sh`、`s5_status.sh`、`s5_accept.sh`、`s6_t3.sh`、`s_fetch.sh`），由 CL135/CL143 的脚本替换路径与 checkpoint 得到；`s5_accept.sh` 中的身份比较为新写的只读代码（没用 `ledger.align`，因为它会把 `traj`/`probs` 一起读入）。

## 9. 需要裁定或注意的事项

1. **种子 3 路径**：派发未写路径；实际为 `task_CL129_formal_s20261008`（不是 CL125 前缀），按记忆与 `ls` 结果确认后使用。
2. **`--bound-json bound_seed2.json`** 沿用：它绑定的是 UniTraj 源码文件 SHA（与种子无关，名称里带 seed2）；模型加载与 checkpoint SHA 绑定都通过，未另行核对种子 3 训练 payload 中的源码 SHA。
3. **种子 3 `disturbed: true`**：epoch 5、6 有他人 PID 出现在卡上（34 / 76 个），只披露。
4. **第 1 步读取方式**超出字面命令清单（见 §7），均为只读。
5. 本任务结束后未开始任何其他任务（未做最低可用性门、未打分、未读 dev 真值）。
