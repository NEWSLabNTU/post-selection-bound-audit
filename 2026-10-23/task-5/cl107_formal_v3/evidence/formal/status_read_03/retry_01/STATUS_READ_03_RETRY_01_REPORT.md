# CL107 正式运行 v3：第 3 次状态读取（重试 1）报告（2026-11-09）

第 3 次读取的第一次尝试（`status_read_03\attempt_01`，11:29）连接超时，见 `status_read_03\STATUS_READ_03_REPORT_FORMAL.md`（含对第 2 次报告预告值的勘误）。用户 2026-11-09 说明是服务器超时，要求重试。runner 加了 `--retry K`（`run_formal_v3_status.py` `00f54b8c…` → `8210f417…`，只改目录选择，批准行、payload、stdin 不变），证据写在 `status_read_03\retry_01\attempt_01\`，第一次尝试的证据未动。

- 一次 SSH，本机 11:32:29 → 11:33:23（+08:00），exit 0，105 行，最后一行 done，mismatch 0。
- stdin `712f71424641fa21f252ab69ea25439bf002527afacfe9e7174f5a63fed3d386`（发前现算，与批准值相同）；payload 与第 2 次逐字段比较只有 `read_no`（2 → 3）。payload 原文同 `STATUS_READ_03_REPORT_FORMAL.md`。
- `--confirmed` 记录的是用户原话「刚才是服务器超时了，不是本机的问题，请你重试一遍read3」。

## 1. epoch / step 与吞吐

job 3510470 与训练进程 3510478 在运行（lstart 同启动记录），无 terminal.json。当前 epoch 15，第 5,148 步（global_step 82,359），最后一步结束于 11-09 11:30:38 CST。

| epoch | 结束 (CST) | 耗时 s | samples/s | step 中位 s | 取数等待中位 s | 等待 p95 s | 卡上有他人的采样比例 |
|---|---|---|---|---|---|---|---|
| 1 | 11-08 15:55:47 | 5,424 | 130.1 | 0.361 | 0.165 | 2.310 | 0% |
| 2 | 17:10:22 | 4,475 | 157.7 | 0.372 | 0.171 | 1.539 | 0% |
| 3 | 18:24:44 | 4,462 | 158.2 | 0.401 | 0.174 | 1.261 | 60% |
| 4 | 19:40:00 | 4,516 | 156.3 | 0.416 | 0.174 | 1.302 | 99% |
| 5 | 20:50:04 | 4,204 | 167.9 | 0.416 | 0.170 | 1.084 | 100% |
| 6 | 22:00:48 | 4,244 | 166.3 | 0.415 | 0.172 | 1.046 | 92% |
| 7 | 23:10:52 | 4,204 | 167.9 | 0.426 | 0.175 | 0.979 | 100% |
| 8 | 11-09 00:33:50 | 4,978 | 141.8 | 0.443 | 0.185 | 1.572 | 99% |
| 9 | 02:20:37 | 6,407 | 110.2 | 0.433 | 0.206 | 2.678 | 99% |
| 10 | 03:51:25 | 5,448 | 129.5 | 0.405 | 0.183 | 2.127 | 94% |
| 11 | 05:06:08 | 4,483 | 157.5 | 0.412 | 0.167 | 1.394 | 100% |
| 12 | 06:28:33 | 4,945 | 142.7 | 0.422 | 0.178 | 1.731 | 100% |
| 13 | 08:09:43 | 6,070 | 116.3 | 0.544 | 0.196 | 2.212 | 100% |
| 14 | 09:50:04 | 6,021 | 117.2 | 0.430 | 0.191 | 2.391 | 100% |
| 15（进行中） | — | 6,034 至今 | 109.2 | 0.422 | 0.213 | 2.659 | 100% |

耗时自上一 epoch 最后一步起算（epoch 1 自第 1 步起）。最近 30 分钟（11:00:38–11:30:38）：1,389 步，**98.8 samples/s**；按 5 分钟：96.9 / 97.7 / 99.4 / 106.7 / 96.9 / 95.1。

## 2. 学习率（只报读到的值）

| 位置 | global_step | lr_hex | lr | 调度器 _step_count / last_epoch |
|---|---|---|---|---|
| 第 1 步 | 1 | `0x1.89374bc6a7efap-11` | 0.00075 | — |
| epoch 9 第 5,514 步（倒数第 2） | 49,634 | `0x1.89374bc6a7efap-11` | 0.00075 | 9 / 8 |
| epoch 9 最后一步 | 49,635 | `0x1.89374bc6a7efap-11` | 0.00075 | 10 / 9 |
| epoch 10 第一步 | 49,636 | `0x1.89374bc6a7efap-11` | 0.00075 | 10 / 9 |
| **epoch 10 最后一步** | 55,150 | `0x1.89374bc6a7efap-12` | **0.000375** | 11 / 10 |
| **epoch 11 第一步** | 55,151 | `0x1.89374bc6a7efap-12` | **0.000375** | 11 / 10 |
| 当前（epoch 15） | 82,359 | `0x1.89374bc6a7efap-12` | 0.000375 | 15 / 14 |

- step_log 中 lr 唯一的一次变化发生在 epoch 10 第 5,513 行（0.00075）与第 5,514 行（最后一步，0.000375）之间。epoch 10 最后一步那一行记录的调度器状态已是 `_step_count 11 / last_epoch 10`。
- epoch 11 第一步 lr = 0.000375 = 0.00075 × 0.5（gamma `0x1.0p-1`，milestones 10/20/30/40/50）。
- 还没到 epoch 20，20→21 未核。

## 3. checkpoint 与预算

14 个 checkpoint，epoch 1–14 各一个，每个 18,228,455 B，文件路径与 RUN_LINEAGE 一一对应。RUN_LINEAGE：1 行 run_start + 14 行 checkpoint_complete，每行 `prev_same_branch` 指向上一行的 SHA，global_step = 5,515 × epoch，`sha_readback: true`，链连续。

| epoch | checkpoint SHA |
|---|---|
| 1 | `b97dd8fa0e26cea3…` |
| 2 | `e555f37965853044…` |
| 3 | `ba3f0a1bf3a4ffd0…` |
| 4 | `c08bd1db27cff055…` |
| 5 | `265200999a248cd3…` |
| 6 | `dd697bb8c17d5b22…` |
| 7 | `4f86ea1e3aafdcec…` |
| 8 | `e35d44f8e3bdad16…` |
| 9 | `c9d63991e6b5bae3…` |
| 10 | `7fdd4288e7b615e9…` |
| 11 | `6a081c1f7453c35f…` |
| 12 | `d9e32191597931da…` |
| 13 | `a3305eb3a8d31ece…` |
| 14 | `ea2b73cbbfb4d8636e138ed06fe984730111ff899b9556781eaa20c0a9ad691f` |

budget_log：before_save / after_save / post_complete 各 14 条，`over_reservation` 与 `over_hard_limit` 全为 false，全部 passed，reasons 为空。epoch 14 后已用 517,206,016 B，剩余预占 2,497,678,857 B，全局剩余 6,714,916,175,872 B（底线 4 TB）。

## 4. loss（loss_hex 按 float32 小端解码；train_entry.py:503 写的是 `numpy().tobytes().hex()`）

step_log 超过 16 MiB，本次只读回尾部（epoch 9 第 2,033 步起）。epoch 1–3 取自第 2 次读取的 step_log。epoch 3（后段）–8 两次都没读到。

| epoch | 读到的步数 | 均值 | 末步 |
|---|---|---|---|
| 1 | 5,515（全） | −12,101.10 | −13,888.81 |
| 2 | 5,515（全） | −13,171.32 | −14,024.28 |
| 3 | 961（0–960） | −13,349.07 | — |
| 4–8 | 无 | — | — |
| 9 | 3,482（2,033–5,514） | −13,858.58 | −14,264.17 |
| 10 | 5,515（全） | −13,879.57 | −14,254.70 |
| 11 | 5,515（全） | −14,069.59 | −14,432.66 |
| 12 | 5,515（全） | −14,108.11 | −14,577.75 |
| 13 | 5,515（全） | −14,133.05 | −14,449.20 |
| 14 | 5,515（全） | −14,146.55 | −14,368.34 |
| 15 | 5,149（0–5,148） | −14,162.33 | −14,161.37（当前） |

## 5. stderr

没有 error 或 Traceback。行数 13 → 25，前 13 行与第 2 次相同。新增 12 行，全部是 `` `weights_only` was not set, defaulting to `False`. ``（epoch 3–14 每个 checkpoint 一次）。其余 warning 同前（nested tensor ×2、无 val_dataloader 跳过验证、`_pytree` 弃用）。job 自己的 stderr.txt 为空。

## 6. /proc 两次采样（间隔 30.03 s）与第 2 次对比

| 项 | 第 2 次（11-08 17:22） | 第 3 次（11-09 11:32） |
|---|---|---|
| 整机 user / nice / system | 2.27 / 0.00 / 0.29 % | 1.81 / 1.62 / 2.41 % |
| 整机 iowait | 12.07 % | 9.33 % |
| 整机 idle | 85.36 % | 84.82 % |
| job 3510470 | S，0 % | S，0 % |
| 训练进程 3510478 | D→D，32.2 %（一个核） | S→S，19.6 % |
| 4 个 worker | 9.5–10.5 %，第二次全 D | 7.8–8.9 %，D/D/D、D→R |

（本次 worker PID 7857–7860，09:50:05 随 epoch 15 新起。）

## 7. exposure

文件 77,883,649 B，按 16 MiB 上限只读回尾部：17,699 行，从 epoch 12 第 3,990 行到 epoch 15 第 5,143 行；其中每行的 indices 都等于 batch_idx×128 起的 128 个连续数。未做完整比对。

## 其他

- **显卡共用：** 自 11-08 17:40:09（epoch 3 中段）起，job 的卡采样持续看到其他进程，主要是 uid 1000072（teacup1117：minddrive python、CarlaUE4），最高约 9.9 GiB；另有 uid 1000090（本账号 thsxw）的 `skillformer_obs_boundary_v1` 进程间歇出现。读取时刻 nvidia-smi：卡已用 17,009 MiB，本训练 10,228 MiB，另一进程 3958937（teacup1117 minddrive）6,744 MiB。按 `others_on_card_policy: continue_disclose`，运行继续，此处披露。
- run_events 未变（`e89e0480…`）；服务器上 `sample_manifest.jsonl` 的 sha256 仍为 `3ffda6be…`（142,838,099 B，未回传）。
- 账本守护进程 2830719 在运行。

## 证据（`evidence\formal\status_read_03\retry_01\attempt_01\`）

| 文件 | SHA-256 |
|---|---|
| stdout.jsonl | `534d9253f644cf69a3c3579a1733d941a9d31fe49edbd225e27ff2a9482a82ed` |
| stderr.txt（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| stdin.sha256 | `997cc14f722a10017f6cb9710a1d9e94b4fef751e7f12949968082b8a2d89e82` |
| PAYLOAD.json | `b3204f999de709d6c950d2f33ca401da454090b6bcb76964eeb5663404576b48` |
| attempt.json | `718f7d589497bc947b18a0e6c9ca4af549994454b39172d84e38ba9f82e9b0e1` |
| SSH_EXIT.json | `49d201ab6de93b9420627170f36945f19fb17f6e7c6f37feda16f666eae27928` |
| FORMAL_JUDGEMENT.json | `3b5c32b28c7b2bcaaa5dc8a86339487e33eb5ef9f7df4960326c8d9c3821c618` |
| files/FILE_NAME_MAP.json | `d6b0204173b06a0bc004a7b33b5f689793af84404000a2a037bf2ab422e0df5f` |
| files/…job.json | `7454882df03262754813780c3d3b0f76c4dd804dc675bcd2af136419e83ce1d3` |
| files/…job_started.json | `66a756228d491f7dbf19be6feebd39995616c42881bb2df994035e6e31b8970f` |
| files/…rows.jsonl | `8682284c4606904c1ee1024173008e465506b827216faa4d7223bd3ddfef18c2` |
| files/…formal-s20261006-v3.json | `bbbec2defc9eb5fc98851074b2cf41d2f731335c3c10eb368a34fa44e8253b63` |
| files/…formal-s20261006-v3.stdout | `d77d04c65a4a3b91b8295a6eabcebaf85a077c5065b463a5bd4caf9eccff7c7a` |
| files/…formal-s20261006-v3.stderr | `bee822878120ddd3db7a1df339a5dddfd897b7334a9ada0ed5ab729ba7f82d3c` |
| files/…RUN_LINEAGE.jsonl | `96e7cf301112eeffa1911de2b52170b7767463460cdac81633e2c5243951d5bb` |
| files/…reservation.json | `e2fb385b62e7267fec4bd1573309123f4ab095a0001b3e951d1e48537805a724` |
| files/…budget_log.jsonl | `b410a959d24d824d751db17e9279068388021fb551ec34bf594a00c6d58ac0b4` |
| files/…run_record.json | `18e1998ff25bff9ed7b8553ff600fe905a92b00c9b668c7af9efed0387002c8b` |
| files/…run_events.jsonl | `e89e04807901e8b0aa7035fafda538947834de840e48dfac3082d42c6de60caa` |
| files/…step_log_rank0.jsonl（尾部 16 MiB） | `6faa6078394209342ad142fb54c30b7e9cfc59046adad7672d5d785746d34de4` |
| files/…timing_rank0.jsonl | `154c3bb4c8d658932cb96d7b95d250b0f56de85a756a2a23d7835b7f48703866` |
| files/…exposure_rank0.jsonl（尾部 16 MiB） | `e6909aad5755fa1f80ba9f9556d37676b1c340110b05b97b8accc818b2f38334` |
