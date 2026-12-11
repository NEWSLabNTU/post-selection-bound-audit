# CL107 正式运行 v3：第 7 次状态读取报告（CL184，2026-11-14）

- 派发文本 `cl184_seed1_status_read_07\PROMPT_CL184_seed1_status_read_07.md` `b772ecefe5326492d8bea224ec77c5ca35f15ed068eea18f7f76941d3979993c`，核对相符；第 1 节五项 SHA 全部相符。
- stdin `b7f21f69bf2bb0c98e12c14e1414292226d20e2fbff6247a84ebed6b28ce5470`；payload 与第 6 次（attempt_01）逐字段比较仅 `read_no` 6 → 7。发送前再算，仍相同。
- 第 2.1 步列示干净（`formal_scan_20261114T074455.597888.json`）。用户回复确认原文「批准 CL107：正式运行 v3 第 7 次状态读取 / Correct, send read 7」。
- 一次 SSH，本机 15:46:32 → 15:47:20（+08:00），exit 0，204 行，最后一行 done，mismatch 0，stderr 空。服务器 nvidia-smi 时刻 15:44:15 CST。
- rows.jsonl、timing、step_log、exposure 超过 16 MiB，只读回尾部。

## 1. epoch / step 与吞吐

job 3510470（lstart 11-08 13:54:23，同启动记录）与训练进程 3510478 在运行，无 terminal.json。当前 epoch 80：timing 与 step_log 最后一行都是第 5,201 步（global_step 440,887），结束于 11-14 15:44:27。79 个 epoch 已完成。worker 547268–547271 启动于 11-14 13:34:29（随 epoch 80）。

| epoch | 结束 (CST) | 耗时 s | samples/s | step 中位 s | 等待中位 s | 等待 p95 s |
|---|---|---|---|---|---|---|
| 64 | 11-13 10:47:46 | 6,086 | 116.0 | 0.543 | 0.209 | 2.152 |
| 65 | 12:38:01 | 6,616 | 106.7 | 0.489 | 0.210 | 2.689 |
| 66 | 14:25:33 | 6,452 | 109.4 | 0.470 | 0.202 | 2.600 |
| 67 | 16:18:04 | 6,751 | 104.5 | 0.425 | 0.204 | 2.964 |
| 68 | 17:59:48 | 6,104 | 115.6 | 0.407 | 0.204 | 2.518 |
| 69 | 19:41:12 | 6,084 | 116.0 | 0.401 | 0.193 | 2.608 |
| 70 | 21:25:59 | 6,287 | 112.3 | 0.421 | 0.200 | 2.619 |
| 71 | 23:14:31 | 6,512 | 108.4 | 0.412 | 0.201 | 2.769 |
| 72 | 11-14 00:59:55 | 6,324 | 111.6 | 0.407 | 0.202 | 2.725 |
| 73 | 02:47:07 | 6,431 | 109.8 | 0.413 | 0.201 | 2.868 |
| 74 | 04:30:00 | 6,173 | 114.3 | 0.412 | 0.198 | 2.573 |
| 75 | 06:15:33 | 6,333 | 111.4 | 0.410 | 0.197 | 2.741 |
| 76 | 07:57:35 | 6,122 | 115.3 | 0.409 | 0.192 | 2.627 |
| 77 | 09:42:39 | 6,304 | 112.0 | 0.410 | 0.203 | 2.657 |
| 78 | 11:27:25 | 6,286 | 112.3 | 0.412 | 0.197 | 2.735 |
| 79 | 13:34:28 | 7,623 | 92.6 | 0.446 | 0.210 | 3.611 |
| 80（进行中，0–5,201） | — | — | — | 0.445 | 0.179 | 4.921 |

最近 30 分钟（15:14:27–15:44:27）：1,061 步，**75.4 samples/s**；按 5 分钟：79.4 / 71.7 / 75.9 / 71.3 / 78.9 / 75.5。

## 2. 学习率（只报读到的值）

- 本次读回 step_log 范围：epoch 74 第 2,198 步 → epoch 80 第 5,201 步。范围内全部 36,094 行 lr 都是 `0x1.89374bc6a7efap-16` = **2.34375e-05**；最后一行调度器 `_step_count 80 / last_epoch 79`。
- 范围内没有相邻两步的 lr 变化。

## 3. checkpoint 与预算

79 个 checkpoint，epoch 1–79 各一个，均为 18,228,455 B、普通文件，路径与 RUN_LINEAGE 一一对应。RUN_LINEAGE：1 行 run_start + 79 行 checkpoint_complete，prev 链连续，global_step = 5,515 × epoch，`sha_readback` 全为 true。

本次读回的 RUN_LINEAGE.jsonl：SHA-256 `f4e0be7489b861383eb1dacb7e440dc784aeff5b1bcf91545b74c5200eb88c41`，52,789 B，80 行（整份读回）。

epoch 66 起新增：

| epoch | checkpoint SHA |
|---|---|
| 66 | `a307eb09c119d8873a31cd2ffaacff33cd12ad060b2db410f8f9e5e93dd9db45` |
| 67 | `2b4a005ab1e930181e8d4a74783341c3ddc5b71a250d40135854fb27f82b9d8f` |
| 68 | `8573b655eee6d2bf2d61ccd910aff8d7fb025597d568f166fbd547287b5b2fc4` |
| 69 | `45152f666463ea289aed10e1657094b090719862111d69aa9f922374ef5d6789` |
| 70 | `071bf6e70629600cb861724ba84a4d4192a89447d43e2699904c98b0193633e8` |
| 71 | `c4a38bb21b9fd47545904803820559d47966aeddcce078cbc932bbb7e20179fe` |
| 72 | `112fca436a102f3d706d082e1e809e011f1573bee2c35ecccab5a221761412eb` |
| 73 | `1d31d1a34aa1e0590c82db56277ea468d114323a26e508b059054a7108ecc0dd` |
| 74 | `8ffebb9954f7a707b1ab9f889af484ccea5cd051b4f7227ce3d78ba9b3d95695` |
| 75 | `6764ba4e6cfb26325b43b9118ebfdb4f7dee506dfe1f186528c94a2e8a8d280d` |
| 76 | `f20daddc0279ec26f1f6dcb4882d6472287ffca179af558d049645f9a7f5cd34` |
| 77 | `5d5ce6f4b83623ee26b8c257c2b8efca25ef014abd3c468609a0f3487c67382b` |
| 78 | `abf89ca9b0b77c00d4376047fa8c3bfe49c7a43c14d39eaad1fc14268731b348` |
| 79 | `4ae572fae9b1ce874efe03ca1fbdb2550d70fb5b71edd6a2f89836725007efa0` |

budget_log：before_save / after_save / post_complete 各 79 条，全部 passed，无超出预占、无超硬上限、reasons 为空。epoch 79 后已用 2,256,748,544 B，剩余预占 1,312,591,060 B，全局剩余 6,662,068,404,224 B。

## 4. loss（float32 小端解码）

| epoch | 读到的步数范围 | 均值 | 末步 |
|---|---|---|---|
| 66 | 0–2,921（第 6 次读回） | −14,577.63 | — |
| 67–73 | 没读到 | — | — |
| 74 | 2,198–5,514 | −14,612.00 | −14,874.42 |
| 75 | 0–5,514 | −14,605.52 | −14,983.52 |
| 76 | 0–5,514 | −14,607.60 | −15,058.20 |
| 77 | 0–5,514 | −14,608.09 | −14,905.59 |
| 78 | 0–5,514 | −14,609.46 | −15,022.15 |
| 79 | 0–5,514 | −14,609.35 | −15,026.74 |
| 80 | 0–5,201 | −14,611.21 | −14,541.13（当前） |

## 5. stderr

行数 76 → 90，前 76 行不变。新增 14 行全部是 `weights_only` 警告（epoch 66–79 各一次）。没有 error 或 Traceback。

## 6. /proc 两次采样（间隔 30.03 s）

| 项 | 第 2 次 | 第 3 次 | 第 4 次 | 第 5 次 | 第 6 次（重试 1） | 第 7 次 |
|---|---|---|---|---|---|---|
| 整机 iowait | 12.07 % | 9.33 % | 14.09 % | 2.76 % | 9.14 % | **14.71 %** |
| 整机 user / nice / system | 2.27 / 0.00 / 0.29 | 1.81 / 1.62 / 2.41 | 2.24 / 4.98 / 0.83 | 48.41 / 6.58 / 26.70 | 8.20 / 11.65 / 6.10 | **26.32 / 0.56 / 6.60** |
| 整机 idle | 85.36 % | 84.82 % | 77.85 % | 15.49 % | 64.89 % | **51.80 %** |
| 训练进程 3510478 | D，32.2 % | S，19.6 % | S，37.3 % | S→D，40.5 % | D→R，41.4 % | **S→S，18.8 %** |
| 4 个 worker | 9.5–10.5 % | 7.8–8.9 % | 5.7–7.5 % | 16.1–17.7 % | 11.3–13.2 % | **29.6–50.5 %**，R→R、R→D、R→D、S→D |
| job 3510470 | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % |

（CPU 百分比按一个核计。）

## 7. exposure

文件 417,589,671 B，只读回尾部 17,681 行：epoch 77 第 4,064 行 → epoch 80 第 5,199 行。每行 indices 都是 batch_idx×128 起的连续 128 个数（0 行不符）。

## 8. thsxw 账号在 GPU 上的进程

候选 PID 390 个，368 个属其他账号（只计数）。**第 6 次之后本账号没有新出现或状态变化的进程**；本账号当前在卡上的只有本训练 3510478。

**读取时刻 nvidia-smi（15:44:15 CST）：** 已用 28,704 / 32,607 MiB；GPU-Util 1%（瞬时值，查询与表格一致）；功率 178 W / 600 W，51°C。计算进程：thsxw 本训练 3510478 10,228 MiB；其他账号 3 个进程，合计 18,318 MiB（4,488 / 5,552 / 8,278 MiB）。

账本守护进程 2830719 在运行。服务器上 `sample_manifest.jsonl` 的 sha256 仍为 `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e`（142,838,099 B，未回传）。

## 完成时间：按近期耗时机械外推（不是预测）

- 最后一个已完成 epoch：79，结束于 11-14 13:34:28（+08:00）。剩余 epoch 数：100 − 79 = 21（含进行中的 epoch 80）。
- 最近 5 个已完成 epoch（75–79）的耗时：6,333 / 6,122 / 6,304 / 6,286 / 7,623 s。中位数 6,304 s，最短 6,122 s，最长 7,623 s。
- 21 × 耗时，从 11-14 13:34:28 起算：

| 依据 | 每 epoch 耗时 | 外推的结束时刻（+08:00） |
|---|---|---|
| 最短 | 6,122 s | 2026-11-16 01:17 |
| 中位数 | 6,304 s | 2026-11-16 02:20 |
| 最长 | 7,623 s | 2026-11-16 10:02 |

这是把最近 5 个 epoch 的耗时直接乘上剩余 epoch 数，不考虑吞吐变化。

## 9. 证据（`evidence\formal\status_read_07\attempt_01\`）

| 文件 | SHA-256 |
|---|---|
| stdout.jsonl | `917f9480eadf84cc7875da3c8f72cfcc1ed5172cc3675248da52c64e2beda4d8` |
| stderr.txt（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| stdin.sha256 | `5cf7d3a2cf74321fd0c0817bed406f40cb5aedf623f48e5b5fb4098fa097b9ba` |
| PAYLOAD.json | `37b1d3f390a069667a0d6b0a1fe8facbcd25d0e539695fcfce300fdbbbf832f4` |
| attempt.json | `d571ae69a211b3d9b759bd265b0c48ee78adf3431ef947bef3c59d4654014e57` |
| SSH_EXIT.json | `013999e1c121b1b77b97397c09604393dba50cd7ab481554e7415706ddcf9247` |
| FORMAL_JUDGEMENT.json | `7bc941a1280c71bf79d0e10f1153ff4ab9f88bc1cd219ffe5a7daafe1d3f46d3` |
| files/FILE_NAME_MAP.json | `81f0d4769646d15a404724bd567a3324f819498d4d14dbaf3a5e7ae975f52b6a` |
| files/…job.json | `7454882df03262754813780c3d3b0f76c4dd804dc675bcd2af136419e83ce1d3` |
| files/…job_started.json | `66a756228d491f7dbf19be6feebd39995616c42881bb2df994035e6e31b8970f` |
| files/…rows.jsonl（尾部） | `95d9abc4d00d4165b4eca541d2ee837eab75404ac951aeb8002abcfcde755413` |
| files/…formal-s20261006-v3.json | `bbbec2defc9eb5fc98851074b2cf41d2f731335c3c10eb368a34fa44e8253b63` |
| files/…formal-s20261006-v3.stdout | `d77d04c65a4a3b91b8295a6eabcebaf85a077c5065b463a5bd4caf9eccff7c7a` |
| files/…formal-s20261006-v3.stderr | `aa22008e10f46a2172ba867ed30354e9792f4d41bb616da6d5f950e32c07a99f` |
| files/…RUN_LINEAGE.jsonl | `f4e0be7489b861383eb1dacb7e440dc784aeff5b1bcf91545b74c5200eb88c41` |
| files/…reservation.json | `e2fb385b62e7267fec4bd1573309123f4ab095a0001b3e951d1e48537805a724` |
| files/…budget_log.jsonl | `2d7cd1bd1f921466733ec7b48419f9887dfa375f7d9fe9fb88d6aeaaf0707b84` |
| files/…run_record.json | `18e1998ff25bff9ed7b8553ff600fe905a92b00c9b668c7af9efed0387002c8b` |
| files/…run_events.jsonl | `e89e04807901e8b0aa7035fafda538947834de840e48dfac3082d42c6de60caa` |
| files/…step_log_rank0.jsonl（尾部） | `921c07e14d190e041a7f2945b24dc8413ff057a39ef07d2c69b3f70ad56dcbf5` |
| files/…timing_rank0.jsonl（尾部） | `a5a6e3fb040a13645b1168c42bdb9b64b3a0959b7c099e1a0581f09dd4a3f3d9` |
| files/…exposure_rank0.jsonl（尾部） | `0fbe630cdbf74ad1c9265f3309dede3ba50b4a70a08f88d7732e2ea23d101e75` |

本机扫描文件（第 0 节允许）：`evidence\local_scan\formal_scan_20261114T074455.597888.json`（第 2.1 步，`a1690c31bcffee102463cd6dcf5667a53bef1582b0245d2290bfa2bbd4b4d9f8`）；`evidence\local_scan\formal_scan_20261114T074626.613872.json`（发送时，`be80b7f5ae9e4eaaf849ca137726448d8b8e8a5a49ae52d5ea23f11d56617ac4`）。

本报告自身的 SHA-256 见交付消息。
