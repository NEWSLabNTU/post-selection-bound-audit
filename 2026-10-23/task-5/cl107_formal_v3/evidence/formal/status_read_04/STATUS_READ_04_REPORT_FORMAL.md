# CL107 正式运行 v3：第 4 次状态读取报告（2026-11-10）

- 工具 r3（用户批准）：runner `run_formal_v3_status.py` `840e4710…`，远端 `remote_formal_v3_status.py` `b714c7f6…`，公共 runner `651a0137…`。
- stdin `dcf2d352468a0901c8cb8e51d97d281d2f143138e44da2c211c823fc02995035`：批准前现算并交用户核对（用户确认），发前再算一次相同。
- payload 与第 3 次逐字段比较：`read_no` 3 → 4；`remote_script_sha256` `25b2a729…` → `b714c7f6…`。payload 原文见 `attempt_01\PAYLOAD.json` 的 `payload_fields`。
- 一次 SSH，本机 14:07:46 → 14:08:55（+08:00），exit 0，144 行，最后一行 done，mismatch 0。服务器读取时刻约 14:05:49 CST。
- rows.jsonl、timing、step_log、exposure 都超过 16 MiB，只读回尾部；本账号 GPU 进程表是远端在服务器上读整份 rows.jsonl 得出的。

## 1. epoch / step 与吞吐

job 3510470、训练进程 3510478 在运行（lstart 同启动记录），无 terminal.json。当前 epoch 28 第 3,913 步（global_step 152,819），最后一步结束于 11-10 14:06:04。27 个 epoch 已完成。

epoch 1–15 见第 3 次报告。epoch 16 起：

| epoch | 结束 (CST) | 耗时 s | samples/s | step 中位 s | 等待中位 s | 等待 p95 s |
|---|---|---|---|---|---|---|
| 16 | 11-09 13:20:45 | 6,193 | 114.0 | 0.462 | 0.197 | 2.385 |
| 17 | 15:05:24 | 6,279 | 112.4 | 0.512 | 0.211 | 2.383 |
| 18 | 16:46:30 | 6,066 | 116.4 | 0.513 | 0.214 | 2.191 |
| 19 | 18:45:08 | 7,118 | 99.2 | 0.475 | 0.233 | 2.963 |
| 20 | 21:08:57 | 8,630 | 81.8 | 0.551 | 0.271 | 3.756 |
| 21 | 23:33:55 | 8,698 | 81.2 | 0.537 | 0.265 | 3.678 |
| 22 | 11-10 01:51:00 | 8,225 | 85.8 | 0.513 | 0.256 | 3.404 |
| 23 | 04:31:40 | 9,640 | 73.2 | 0.561 | 0.297 | 3.803 |
| 24 | 06:53:48 | 8,528 | 82.8 | 0.538 | 0.275 | 3.621 |
| 25 | 08:55:12 | 7,284 | 96.9 | 0.462 | 0.238 | 3.229 |
| 26 | 10:35:21 | 6,009 | 117.5 | 0.400 | 0.192 | 2.463 |
| 27 | 12:29:40 | 6,859 | 102.9 | 0.416 | 0.215 | 2.699 |
| 28（进行中） | — | 5,784 至今 | 86.6 | 0.561 | 0.259 | 3.298 |

最近 30 分钟（13:36–14:06）：1,241 步，**88.2 samples/s**；按 5 分钟：71.3 / 85.8 / 86.6 / 97.7 / 92.6 / 95.6。

## 2. 学习率（只报读到的值）

- epoch 20 最后一步、epoch 21 第一步：**本次没有读到**。step_log 只读回尾部，从 epoch 22 第 910 步开始；第 3 次读取到 epoch 15 为止。
- 读到的当前值（epoch 28，global_step 152,819）：`0x1.89374bc6a7efap-13` = **0.0001875**。
- 三次读取合起来，step_log 里只看到一次相邻两步之间的 lr 变化：epoch 10 第 5,513 → 5,514 步（0.00075 → 0.000375）。0.000375 → 0.0001875 的那一步不在读到的范围内。

## 3. checkpoint 与预算

27 个 checkpoint，epoch 1–27 各一个，均为 18,228,455 B，文件路径与 RUN_LINEAGE 一一对应。RUN_LINEAGE：1 行 run_start + 27 行 checkpoint_complete，prev 链连续，global_step = 5,515 × epoch，`sha_readback: true`。

| epoch | checkpoint SHA |
|---|---|
| 15 | `2d7d13cf8ad70756360a6832e6e70b50e24f2136697bc5513a6da398d6910279` |
| 16 | `9ebf9c93b5230f4f0a184ae86437d17671ce85ff622e5e30012712e9fca5cb93` |
| 17 | `b5e2b9bc1257028053de2c7aa36a3ecfff7129c701d8d1d1b09d670976ae1de0` |
| 18 | `865a86aae15fe68147612aa49d9d9be969654c6fc12dc460dd327fab348e6a07` |
| 19 | `39f8fb016bd2858160708d201cd26d47862d0d0901a6bcda2bfb3a1dc05ff7fe` |
| 20 | `068ca1de951a611a1a220e0a8c54ab24a7b56b8b6878ea55d6da8e04c64d9e0e` |
| 21 | `f719f5c06a9ded3a3da1005d587e471403889e1c9cce5eb78b074a9aac87a926` |
| 22 | `f693ac0437b751696e2ad431d64a78598512f73614e7a2f1ba3b9f2398b48ec2` |
| 23 | `8d55f91ed69d1ce0cb689278a47e765189f3d0134dcb8831fb82e26c64b44050` |
| 24 | `6fea16b6c78edbb073a465945c62bea897db84bc77ee4463813a060dba301270` |
| 25 | `5edde05b62152ccadb4b41dacdafef609a59c34db63592e254c9a016ca603540` |
| 26 | `5a5b37f424c742f76c9e6f8dbd6336123a1f2f5fed459343c1cfc190f0ea2554` |
| 27 | `5963d560393f3669724ccd8c9d16db6d69e211deb087f1fa72d10cd0ffeb2835` |

（epoch 1–14 同第 3 次报告，未变。）budget_log 三类事件各 27 条，全部 passed，无超出预占、无超硬上限。epoch 27 后已用 865,075,200 B，剩余预占 2,260,658,459 B，全局剩余 6,675,070,218,240 B。

## 4. loss（float32 小端解码，各次读回的 step_log 合并）

| epoch | 读到的步数 | 均值 | 末步 |
|---|---|---|---|
| 1 | 全 | −12,101.10 | −13,888.81 |
| 2 | 全 | −13,171.32 | −14,024.28 |
| 10 | 全 | −13,879.57 | −14,254.70 |
| 14 | 全 | −14,146.55 | −14,368.34 |
| 15 | 0–5,148 | −14,162.33 | — |
| 16–21 | 无 | — | — |
| 22 | 910–5,514 | −14,338.29 | −14,799.54 |
| 23 | 全 | −14,351.89 | −14,860.03 |
| 24 | 全 | −14,358.58 | −14,725.34 |
| 25 | 全 | −14,366.68 | −14,841.66 |
| 26 | 全 | −14,373.68 | −14,755.96 |
| 27 | 全 | −14,380.36 | −14,804.00 |
| 28 | 0–3,913 | −14,377.05 | −14,880.28（当前） |

（epoch 3–9、11–13 的值见第 3 次报告。）

## 5. stderr

没有 error 或 Traceback。行数 25 → 38，前 25 行不变。新增 13 行全部是 `` `weights_only` was not set, defaulting to `False`. ``（epoch 15–27 各一次）。

## 6. /proc 两次采样（间隔 30.02 s）

| 项 | 第 2 次 | 第 3 次 | 第 4 次 |
|---|---|---|---|
| 整机 iowait | 12.07 % | 9.33 % | **14.09 %** |
| 整机 user / nice / system | 2.27 / 0.00 / 0.29 | 1.81 / 1.62 / 2.41 | 2.24 / 4.98 / 0.83 |
| 整机 idle | 85.36 % | 84.82 % | 77.85 % |
| 训练进程 | D，32.2 % | S，19.6 % | S，37.3 % |
| 4 个 worker | 9.5–10.5 % | 7.8–8.9 % | 5.7–7.5 %，四个都 D→D |

## 7. exposure

文件 144,605,383 B，只读回尾部 17,681 行（epoch 25 第 2,774 行 → epoch 28 第 3,909 行），每行 indices 都是 batch_idx×128 起的连续 128 个数。未做完整比对。

## 8. thsxw 账号在 GPU 上出现过的进程（新增项）

来源：读取时刻的 nvidia-smi，加上 job 在整个运行期间 rows.jsonl 里记下的 PID。共 80 个候选 PID，其中 66 个属于其他账号，只计数不描述。本账号 14 个：

| PID | 状态 | 启动 / 首次–末次看到 (CST) | 命令行 |
|---|---|---|---|
| 3510478 | 在运行，在卡上 | 启动 11-08 13:54:24；看到 11-08 13:54 – 11-10 14:05 | 本训练：`…/unitraj_cu128/bin/python -B …/task_CL107_formal_v3/train_entry.py --mode train --config …/formal-s20261006-v3.json --config-sha256 bbbec2de…` |
| 541316 | 在运行，在卡上（6,916 MiB），状态 DNl | 启动 11-10 11:54:09（start_ticks 41,168,815）；看到 11-10 12:08 – 14:05 | `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python -B -I -c "from multiprocessing.spawn import spawn_main; spawn_main(tracker_fd=6, pipe_handle=8)" --multiprocessing-fork`（父进程 540981） |
| 3799039 | 已退出 | 看到 11-08 22:27 – 22:32 | 记录的可执行文件：`…/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python` |
| 3892017 | 已退出 | 11-09 01:03 – 01:25 | 同上 |
| 3898202 | 已退出 | 11-09 01:30 – 02:07 | 同上 |
| 3911340 | 已退出 | 11-09 01:31 | 同上 |
| 3911948 | 已退出 | 11-09 01:32 – 02:23 | 同上 |
| 4057586 | 已退出 | 11-09 06:03 – 08:36 | 同上 |
| 67238 | 已退出 | 11-09 11:44 – 12:24 | 同上 |
| 97677 | 已退出 | 11-09 12:30 – 13:14 | 同上 |
| 183373 | 已退出 | 11-09 15:07 – 16:13 | 同上 |
| 229780 | 已退出 | 11-09 16:28 – 17:27 | 同上 |
| 304276 | 已退出 | 11-09 18:31 – 23:27 | 同上 |
| 1204264 | 已退出 | 11-10 02:16 – 07:38 | 同上 |

已退出的进程 /proc 中已不存在，只能给出 job 记录的可执行文件路径和看到的时间段，取不到命令行参数和启动时间。

**读取时刻 nvidia-smi（14:05:49）：** 卡已用 28,425 / 32,607 MiB，GPU-Util 77%，207 W。计算进程：本训练 3510478 10,228 MiB；thsxw 的 skillformer 541316 6,916 MiB；teacup1117（uid 1000072）的 minddrive 3108402 5,182 MiB 和 CarlaUE4 3216427 5,969 MiB。epoch 15–28 期间卡上每个采样都有他人进程；epoch 28 另出现过 uid 1000085。按 `continue_disclose`，运行继续。

## 证据（`evidence\formal\status_read_04\attempt_01\`）

| 文件 | SHA-256 |
|---|---|
| stdout.jsonl | `0c3c8f346eaad6a12a174cd8e7003336ff5018681e8d1fc739075e4d8ed23c45` |
| stderr.txt（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| stdin.sha256 | `20141a6b6071313b92e96ce7b6eaefd41cf4f8acaee887bec2d4bd29e070041f` |
| PAYLOAD.json | `f21ad05b59fe0783670c6748dfd5e79ddb7ac72cb1a07d07e7368d43f773833d` |
| attempt.json | `9522792b332c4928e6be4edfa1be82ccdb2c3b9cdd54564605b170d5e5ec7804` |
| SSH_EXIT.json | `2cff60359067486ac8357a9f5795727d385d44148428c341bd7b401fd82e27cc` |
| FORMAL_JUDGEMENT.json | `d6a6fcf01ae34780668dde025e6d40cb30eb7b6a385b876ebc6eeecf43933361` |
| files/FILE_NAME_MAP.json | `2ded450722c07d0b21f26b574f5784336c2dae33eddaa2cd396092b109156ff7` |
| files/…job.json | `7454882df03262754813780c3d3b0f76c4dd804dc675bcd2af136419e83ce1d3` |
| files/…job_started.json | `66a756228d491f7dbf19be6feebd39995616c42881bb2df994035e6e31b8970f` |
| files/…rows.jsonl（尾部） | `8bb57c47d4a9a1c725add906f20fd06c2fe4f1b1f92262bd8e95803b92174468` |
| files/…formal-s20261006-v3.json | `bbbec2defc9eb5fc98851074b2cf41d2f731335c3c10eb368a34fa44e8253b63` |
| files/…formal-s20261006-v3.stdout | `d77d04c65a4a3b91b8295a6eabcebaf85a077c5065b463a5bd4caf9eccff7c7a` |
| files/…formal-s20261006-v3.stderr | `42368d1f846e1186a99cc96f6db3b2102cf92b26c4a964f438489e2780d32fd1` |
| files/…RUN_LINEAGE.jsonl | `2f8657aec1e959f6984f796f2942dd343f009938dfcf4ce1ffa52afe2bb99337` |
| files/…reservation.json | `e2fb385b62e7267fec4bd1573309123f4ab095a0001b3e951d1e48537805a724` |
| files/…budget_log.jsonl | `a1ef68964a9b9bb15fd762ccc3942cdd68d12de94855214ff3324a89202cb874` |
| files/…run_record.json | `18e1998ff25bff9ed7b8553ff600fe905a92b00c9b668c7af9efed0387002c8b` |
| files/…run_events.jsonl | `e89e04807901e8b0aa7035fafda538947834de840e48dfac3082d42c6de60caa` |
| files/…step_log_rank0.jsonl（尾部） | `66331d012749c0a3a0e3461ed2dba31abbf874da8458544d3f3f73ac2bc86735` |
| files/…timing_rank0.jsonl（尾部） | `f4b387f805db383a70c9aa69e7b96cb9cb9e3bd23ae8db664a5c2f9b0d14be02` |
| files/…exposure_rank0.jsonl（尾部） | `82980d24b109a66cb429a173b878fe8d923d97965ebd0bc615d3e3563711ca46` |

服务器上 `sample_manifest.jsonl` 的 sha256 仍为 `3ffda6be…`（142,838,099 B，未回传）。账本守护进程 2830719 在运行。
