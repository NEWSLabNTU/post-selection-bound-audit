# CL107 正式运行 v3：第 5 次状态读取报告（CL130，2026-11-11）

- 派发文本 `cl130_seed1_status_read_05\PROMPT_CL130_seed1_status_read_05.md` `61bd03a1…`，核对相符。第 1 节五项 SHA 全部相符（runner `840e4710…`，远端 `b714c7f6…`，`runner_common_cl98.py` `651a0137…`，`FINAL_SHA_CL107.txt` `901eaa65…`，第 4 次 PAYLOAD.json `f21ad05b…`）。
- 第 2.1 步按用户接受的做法，用 runner 内部的 `prepare` 计算 stdin（不联网、不写文件），没有运行不带 `--confirmed` 的 runner。stdin `f5fe4906347d81a32f2cf2c4b91c1b2256d9f77c6c558d0ee923963601a40411`；payload 与第 4 次逐字段比较仅 `read_no` 4 → 5。
- 用户回复确认原文「批准 CL107：正式运行 v3 第 5 次状态读取 / Correct, send read 5」，并补充允许 runner 在 `evidence\local_scan\` 写本机扫描文件。发送前再算 stdin，仍为 `f5fe4906…`。
- 一次 SSH，本机 13:08:44 → 13:09:59（+08:00），exit 0，158 行，最后一行 done，mismatch 0，stderr 空。服务器 nvidia-smi 时刻 13:06:45 CST。
- rows.jsonl、timing、step_log、exposure 超过 16 MiB，只读回尾部。

## 1. epoch / step 与吞吐

job 3510470（lstart 11-08 13:54:23，同启动记录）与训练进程 3510478 在运行，无 terminal.json。当前 epoch 39：timing 最后一行为第 3,584 步，结束于 11-11 13:07:12；step_log 最后一行为第 3,583 步，global_step 213,154。38 个 epoch 已完成。

| epoch | 结束 (CST) | 耗时 s | samples/s | step 中位 s | 等待中位 s | 等待 p95 s |
|---|---|---|---|---|---|---|
| 28 | 11-10 14:46:01 | 8,181 | 86.3 | 0.557 | 0.260 | 3.331 |
| 29 | 17:09:08 | 8,588 | 82.2 | 0.607 | 0.255 | 3.629 |
| 30 | 19:08:54 | 7,186 | 98.2 | 0.471 | 0.229 | 2.952 |
| 31 | 20:53:52 | 6,298 | 112.1 | 0.454 | 0.201 | 2.508 |
| 32 | 22:39:26 | 6,334 | 111.4 | 0.500 | 0.201 | 2.471 |
| 33 | 11-11 00:28:32 | 6,546 | 107.8 | 0.576 | 0.228 | 2.270 |
| 34 | 02:45:48 | 8,236 | 85.7 | 0.525 | 0.259 | 3.583 |
| 35 | 04:59:04 | 7,996 | 88.3 | 0.508 | 0.258 | 3.346 |
| 36 | 07:04:02 | 7,498 | 94.1 | 0.712 | 0.268 | 2.522 |
| 37 | 09:08:02 | 7,440 | 94.9 | 0.487 | 0.248 | 3.160 |
| 38 | 11:36:25 | 8,903 | 79.3 | 0.525 | 0.274 | 4.075 |
| 39（进行中） | — | 5,447 至今 | 84.2 | 0.627 | 0.271 | 3.383 |

最近 30 分钟（12:37:12–13:07:12）：1,264 步，**89.9 samples/s**；按 5 分钟：82.8 / 95.6 / 93.9 / 99.8 / 72.5 / 94.7。

## 2. 学习率（只报读到的值）

- 本次读回的 step_log 范围：epoch 33 第 579 步 → epoch 39 第 3,583 步。范围内所有行的 lr 都是 `0x1.89374bc6a7efap-14` = **9.375e-05**；最后一行调度器状态 `_step_count 39 / last_epoch 38`。
- 本次读回范围内没有相邻两步的 lr 变化。第 4 次读回止于 epoch 28 第 3,913 步（lr `0x1.89374bc6a7efap-13` = 0.0001875），两次之间（epoch 28 第 3,914 步 → epoch 33 第 578 步）没读到，0.0001875 → 9.375e-05 的变化位置没读到。

## 3. checkpoint 与预算

38 个 checkpoint，epoch 1–38 各一个，均为 18,228,455 B、普通文件，路径与 RUN_LINEAGE 一一对应。RUN_LINEAGE：1 行 run_start + 38 行 checkpoint_complete，prev 链连续，global_step = 5,515 × epoch，`sha_readback` 全为 true。

本次读回的 RUN_LINEAGE.jsonl：SHA-256 `ec1688d8276d6d6aee6871371b974ce25c4fd32e541c1c060af4ab969d9f1f95`，25,565 B，39 行（整份读回）。

epoch 28 起新增：

| epoch | checkpoint SHA |
|---|---|
| 28 | `fcbc3360aeaeeb944ef14314ad633edf8858f2afdac54a2a01062f6b308c8d2a` |
| 29 | `118c510d09f7066ce47bfce2fd0e1dc0083de070d8fce624b1e282816658bf23` |
| 30 | `f72aea8635b84dbbf140da7c2e1235bdd16a7880ff1f95a717d49924b9666efd` |
| 31 | `6f148464c20a0a13f281e1812b7d6ab19176e3f584aa174d706f5f4a641d37bb` |
| 32 | `850aa8e53cc5da298b44337e5a360f063c5c0397427e0cd87fa4e71323870ab4` |
| 33 | `647c3a3d5aab17d6f4c3b48da27507bfaa1159caba1bf63ea3f15a947931ddf7` |
| 34 | `0c65dc96ecc09ea61029be60225d6cbeb977cf443bc5c1b602aeb1cdd61a0727` |
| 35 | `2745a486dfd1a1a6ab60c92d60aceacd68d0f2fac7d010c633c4641a896f696a` |
| 36 | `e1040894a735efaf79b7685665e502adfad710fe92b38f9134c6426e5ea741a3` |
| 37 | `3ac8cef3425dd7374e2963e91071a7f3aa3b8aba953f32fd54545667463b66a0` |
| 38 | `ed42b0d90bdc3ec758b5a0aceb02619a90a6030166809dee00e2d5a5fa1d9db0` |

budget_log：before_save / after_save / post_complete 各 38 条，全部 passed，无超出预占、无超硬上限、reasons 为空。epoch 38 后已用 1,159,454,720 B，剩余预占 2,060,108,385 B，全局剩余 6,665,082,486,784 B。

## 4. loss（float32 小端解码）

| epoch | 读到的步数范围 | 均值 | 末步 |
|---|---|---|---|
| 28 | 0–3,913（第 4 次读回） | −14,377.05 | — |
| 29–32 | 没读到 | — | — |
| 33 | 579–5,514 | −14,465.95 | −14,886.41 |
| 34 | 0–5,514 | −14,475.93 | −14,973.79 |
| 35 | 0–5,514 | −14,482.08 | −14,865.13 |
| 36 | 0–5,514 | −14,484.90 | −14,878.69 |
| 37 | 0–5,514 | −14,489.31 | −14,890.93 |
| 38 | 0–5,514 | −14,489.63 | −14,860.11 |
| 39 | 0–3,583 | −14,488.30 | −14,310.16（当前） |

## 5. stderr

行数 38 → 49，前 38 行不变。新增 11 行全部是 `weights_only` 警告（epoch 28–38 各一次）。没有 error 或 Traceback。

## 6. /proc 两次采样

| 项 | 第 2 次 | 第 3 次 | 第 4 次 | 第 5 次 |
|---|---|---|---|---|
| 间隔 s | 30.004 | 30.03 | 30.016 | 30.004 |
| 整机 iowait | 12.07 % | 9.33 % | 14.09 % | **2.76 %** |
| 整机 user / nice / system | 2.27 / 0.00 / 0.29 | 1.81 / 1.62 / 2.41 | 2.24 / 4.98 / 0.83 | **48.41 / 6.58 / 26.70** |
| 整机 idle | 85.36 % | 84.82 % | 77.85 % | **15.49 %** |
| 训练进程 3510478 | D，32.2 % | S，19.6 % | S，37.3 % | S→D，40.5 % |
| 4 个 worker | 9.5–10.5 % | 7.8–8.9 % | 5.7–7.5 %，全 D | 16.1–17.7 %，D/D/D、R→D |
| job 3510470 | 0 % | 0 % | 0 % | 0 %（S） |

（CPU 百分比按一个核计。本次 worker PID 3181982 / 3181987 / 3181995 / 3181996，11-11 11:36:29 随 epoch 39 新起。）

## 7. exposure

文件 201,768,467 B，只读回尾部 17,681 行：epoch 36 第 2,444 行 → epoch 39 第 3,579 行。每行 indices 都是 batch_idx×128 起的连续 128 个数（0 行不符）。

## 8. thsxw 账号在 GPU 上的进程

候选 PID 共 199 个（nvidia-smi 当前 + job 整个运行期的记录），182 个属其他账号，只计数。本账号在第 4 次之后新出现或状态变化的：

| PID | 变化 | 时间 (CST) | 命令行 / 记录 |
|---|---|---|---|
| 541316 | 第 4 次在运行、在卡上 → 现已退出 | 看到 11-10 12:08:58 – 17:53:47 | （已退出，/proc 不存在）记录的可执行文件 `…/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python` |
| 3355632 | 新，已退出 | 看到 11-10 20:01:02 – 21:19:29 | 同上可执行文件 |
| 3145299 | 新，已退出 | 看到 11-11 01:09:37 – 06:45:37 | 同上可执行文件 |
| 150523 | 新，在运行、在卡上（6,918 MiB），状态 DNl，父进程 112474 | 启动 11-11 08:44:15；看到 09:02:06 – 13:06:58 | `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python -B -I -c "from multiprocessing.spawn import spawn_main; spawn_main(tracker_fd=6, pipe_handle=8)" --multiprocessing-fork` |

本训练 3510478 状态未变（在运行、在卡上）。

**读取时刻 nvidia-smi（13:06:45）：** 已用 30,559 / 32,607 MiB；GPU-Util 查询值 97%，表格值 84%；功率 203 W / 600 W。计算进程：
- thsxw：本训练 3510478 10,228 MiB；skillformer 150523 6,918 MiB；
- 其他账号：2 个进程，合计 13,280 MiB（6,808 MiB、6,472 MiB）。

账本守护进程 2830719 在运行。服务器上 `sample_manifest.jsonl` 的 sha256 仍为 `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e`（142,838,099 B，未回传）。

## 9. 证据

`evidence\formal\status_read_05\attempt_01\`：

| 文件 | SHA-256 |
|---|---|
| stdout.jsonl | `76673ae4618222ec9e6e85fbea0fa86c9bc8820a7dd80eca61ab95fc7df96e76` |
| stderr.txt（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| stdin.sha256 | `4f588f16274266ca613b8f9a531774350b4780071ec90e0708416f8fb4375893` |
| PAYLOAD.json | `9e01fe5babf804f2c8403b9067e7fc90a17d97f93ae2242e41f26f20eabf4981` |
| attempt.json | `9f366bd84f7d0a1e9091a8beeccba096029cb564dfb6894e8a9b4efeede620cf` |
| SSH_EXIT.json | `f3565faf842ef8f9c0109459954301b68e717ab0f96d3f830413611882ce7d1c` |
| FORMAL_JUDGEMENT.json | `a10b41a2897d8e69a810706c526b9ad1457c0beefbddfe944e2a22fdfd0b77cd` |
| files/FILE_NAME_MAP.json | `1a4d6f638078539882a8c9c800a6ca18a7040884eb696a33632437cbe70d8303` |
| files/…job.json | `7454882df03262754813780c3d3b0f76c4dd804dc675bcd2af136419e83ce1d3` |
| files/…job_started.json | `66a756228d491f7dbf19be6feebd39995616c42881bb2df994035e6e31b8970f` |
| files/…rows.jsonl（尾部） | `eee1bcb5aad9307d13a5639b9454d2bc3d977c267af9f050d04ddb293bb72acf` |
| files/…formal-s20261006-v3.json | `bbbec2defc9eb5fc98851074b2cf41d2f731335c3c10eb368a34fa44e8253b63` |
| files/…formal-s20261006-v3.stdout | `d77d04c65a4a3b91b8295a6eabcebaf85a077c5065b463a5bd4caf9eccff7c7a` |
| files/…formal-s20261006-v3.stderr | `63b643c9310710e1cc84cc8aa3780bfecbd7d23cc04bf19e692f390e8d925283` |
| files/…RUN_LINEAGE.jsonl | `ec1688d8276d6d6aee6871371b974ce25c4fd32e541c1c060af4ab969d9f1f95` |
| files/…reservation.json | `e2fb385b62e7267fec4bd1573309123f4ab095a0001b3e951d1e48537805a724` |
| files/…budget_log.jsonl | `a1d01293daa6821922947eac8b729fd328dc237b1dad4ebaa5513870fa2ac04e` |
| files/…run_record.json | `18e1998ff25bff9ed7b8553ff600fe905a92b00c9b668c7af9efed0387002c8b` |
| files/…run_events.jsonl | `e89e04807901e8b0aa7035fafda538947834de840e48dfac3082d42c6de60caa` |
| files/…step_log_rank0.jsonl（尾部） | `538bfdf849c56d5f2dcccf49644660d7e4d2a257b10b63ba4b317bc322df7c63` |
| files/…timing_rank0.jsonl（尾部） | `0772493e6fa65ad32e0abe2e6bd5cc8bab91e03e933721703c20851785d1c241` |
| files/…exposure_rank0.jsonl（尾部） | `0eeac629fb2c8f18acabe9952fc1e56c36916c80c0b4953479517018f977e86a` |

本机扫描文件（用户补充允许）：`evidence\local_scan\formal_scan_20261111T050838.110836.json`，SHA-256 `bbe2fb19b11034957aca2dc113e9442d8ab6610068ba2246057d749247fe0556`。

本报告自身的 SHA-256 见交付消息（文件不能包含自己的哈希）。
