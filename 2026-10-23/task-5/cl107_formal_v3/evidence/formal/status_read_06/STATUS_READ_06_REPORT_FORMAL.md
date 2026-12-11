# CL107 正式运行 v3：第 6 次状态读取报告（CL150，2026-11-13）

本报告分两部分：**A. 重试 1（完整读取，以此为准）**；**B. 第一次尝试（attempt_01，连接重置，原报告内容保留）**。

# A. 重试 1（`status_read_06\retry_01\attempt_01\`）

- 用户 13:3x 回复 "Approve retry"（我此前给出的选项：`--retry 1`，批准行与 stdin 不变）。runner `840e4710…`（已含 `--retry`，此前追认）、远端 `b714c7f6…`，发送前现算 stdin 仍为 `d89f6ee6c128782219719efede90d84a6efd247d70a69530f43ebae70066af1e`。`--confirmed` 记为「Approve retry（批准 CL107：正式运行 v3 第 6 次状态读取，重试 1）」。
- 本机列示干净，扫描文件 `evidence\local_scan\formal_scan_20261113T053443.780285.json`（`40970dc6f97d3edf95563cac9a62a0b297469ef3933de902115e00c25cb9e509`）。
- 一次 SSH，本机 13:34:48 → 13:43:18（+08:00，8.5 分钟，比以往慢），exit 0，190 行，最后一行 done，mismatch 0，stderr 空。
- rows.jsonl、timing、step_log、exposure 超过 16 MiB，只读回尾部。

## A1. epoch / step 与吞吐

job 3510470（lstart 同启动记录）与训练进程 3510478 在运行，无 terminal.json。当前 epoch 66：timing 最后一行第 3,022 步，结束于 11-13 13:38:39；step_log 最后一行第 2,921 步，global_step 361,397。65 个 epoch 已完成。

本次 timing 只读回 epoch 43 第 4,930 步起；第 5 次读回止于 epoch 39 第 3,584 步。**epoch 39–43 的结束时刻与耗时没读到**（epoch 39–43 的结束时刻可从 checkpoint 链得知其存在，但耗时无法计算）。

| epoch | 结束 (CST) | 耗时 s | samples/s | step 中位 s | 等待中位 s | 等待 p95 s |
|---|---|---|---|---|---|---|
| 39–43 | 没读到 | — | — | — | — | — |
| 44 | 11-11 23:57:46 | 8,472 | 83.3 | 0.465 | 0.241 | 4.008 |
| 45 | 11-12 02:16:45 | 8,339 | 84.6 | 0.463 | 0.238 | 3.840 |
| 46 | 03:53:48 | 5,823 | 121.2 | 0.359 | 0.174 | 2.556 |
| 47 | 05:25:16 | 5,488 | 128.6 | 0.381 | 0.165 | 2.290 |
| 48 | 06:39:52 | 4,476 | 157.7 | 0.386 | 0.161 | 1.478 |
| 49 | 08:03:59 | 5,047 | 139.9 | 0.401 | 0.175 | 1.906 |
| 50 | 09:55:45 | 6,706 | 105.2 | 0.421 | 0.198 | 3.007 |
| 51 | 11:47:50 | 6,725 | 105.0 | 0.435 | 0.208 | 3.008 |
| 52 | 13:37:59 | 6,609 | 106.8 | 0.413 | 0.207 | 2.843 |
| 53 | 15:25:50 | 6,471 | 109.1 | 0.408 | 0.202 | 2.835 |
| 54 | 17:13:28 | 6,458 | 109.3 | 0.414 | 0.208 | 2.710 |
| 55 | 18:58:23 | 6,295 | 112.1 | 0.412 | 0.209 | 2.624 |
| 56 | 20:48:08 | 6,585 | 107.2 | 0.418 | 0.208 | 2.892 |
| 57 | 22:30:45 | 6,157 | 114.6 | 0.423 | 0.216 | 2.604 |
| 58 | 11-13 00:16:26 | 6,340 | 111.3 | 0.406 | 0.202 | 2.762 |
| 59 | 02:01:35 | 6,309 | 111.9 | 0.399 | 0.192 | 2.770 |
| 60 | 03:49:49 | 6,494 | 108.7 | 0.415 | 0.208 | 2.793 |
| 61 | 05:37:10 | 6,442 | 109.6 | 0.440 | 0.207 | 2.638 |
| 62 | 07:19:44 | 6,154 | 114.7 | 0.451 | 0.204 | 2.546 |
| 63 | 09:06:20 | 6,396 | 110.4 | 0.488 | 0.199 | 2.657 |
| 64 | 10:47:46 | 6,086 | 116.0 | 0.543 | 0.209 | 2.152 |
| 65 | 12:38:01 | 6,616 | 106.7 | 0.489 | 0.210 | 2.689 |
| 66（进行中） | — | — | — | 0.520 | 0.206 | 2.543 |

最近 30 分钟（13:08:39–13:38:39）：1,525 步，**108.4 samples/s**；按 5 分钟：86.2 / 85.8 / 123.3 / 112.6 / 118.2 / 124.6。

## A2. 学习率（只报读到的值）

- 本次读回 step_log 范围：epoch 59 第 5,431 步 → epoch 66 第 2,921 步。范围内全部 36,096 行 lr 都是 `0x1.89374bc6a7efap-16` = **2.34375e-05**；最后一行调度器 `_step_count 66 / last_epoch 65`。
- 范围内没有相邻两步的 lr 变化。第 5 次读回止于 epoch 39 第 3,583 步（9.375e-05），中间没读到，9.375e-05 之后的变化位置没读到。

## A3. checkpoint 与预算

65 个 checkpoint，epoch 1–65 各一个，均为 18,228,455 B、普通文件，路径与 RUN_LINEAGE 一一对应。RUN_LINEAGE：1 行 run_start + 65 行 checkpoint_complete，prev 链连续，global_step = 5,515 × epoch，`sha_readback` 全为 true。

本次读回的 RUN_LINEAGE.jsonl：SHA-256 `a6ec32a7232fc71d4b0f0df4fa1c1c36aef960a833667b35e0b7da4c23fa4277`，43,493 B，66 行（整份读回）。

epoch 39 起新增：

| epoch | checkpoint SHA |
|---|---|
| 39 | `5386dcd8e3f66e7697be01433403ec5d86d711583ec75316c7be361176ca34be` |
| 40 | `786a01c9fe96e952073965fe284cc85637fc8d11aa3565024f11e125fd278bb1` |
| 41 | `fbdaf285da7c12c0d9c45bc7af8fae2d2b82549eaf0628259f241c4a06a64a8f` |
| 42 | `b92d0b962bc06c1d66d451ccf65404fb711ccd8136dbd3ea928d7b1fdb418bfb` |
| 43 | `c3e88f0d0aefc7f79a68d459be4a1a62194f9008a811071ead960b1c7ff31a7d` |
| 44 | `388cd14899ee8fbd093af4684a6cf6691ea4428462da5b8c01c9cafa73b31e6b` |
| 45 | `e2522debfb01d131bd3b9e72306d479dcdb569dd1421f7cab59e0ff4097fee4c` |
| 46 | `f0e801b7136d2f574ea3a4b7ea5bf81f2835748a509b49a46f6f0a51b8e286e1` |
| 47 | `db9ccdcabc0061a70397a98854169f77a8bb62ba888d4e80363069305d1e68c8` |
| 48 | `55c387e62d5607dbeab203934a9e82846c75a4d6b78dc9f680441963c7f9c83d` |
| 49 | `f81aadb2c01f880e1d09a876a560f5bf08ce2986aef163b6b637ef604377a8d3` |
| 50 | `9930e120f175e4bd25fd47e84bed258cf30d28c1a893fb5770a57d6827f69596` |
| 51 | `57185015d1f71e2d35e4d824805f70dc035acb4b42404f829fc94eedd90865a0` |
| 52 | `bc0f35bb6fa296a4be35d31948bb29da96311001fa82bc86dd5d42fcb6bb2252` |
| 53 | `a374ab061a803061196090ed705e50f7538ae360dd9653cdaff8a6ed1bb5e378` |
| 54 | `c30e5cba3d055edcc1b36503f8d61303904070abc201e84ab21b83b3a1b676f9` |
| 55 | `cbec1fb110271fee6b81b3eabd1c8198b413a87fb7d712f8ebd6278b7208b1b4` |
| 56 | `d13b91080b88dea63df2ee6673eb621b379d726158e31736704eda98de363829` |
| 57 | `ca1aac9f26dc03679ee0343ddfe35fde8da2130ad9e3e2a0f78caa3049afc120` |
| 58 | `34a4fafec99a33c060b5089fa3ccd40ff1880555371a4fa7021c46ccb10471cc` |
| 59 | `f97613d3e388063d02e980ee6198cd6b1ec8b255378394b9bcc00d1f54760dcb` |
| 60 | `df4cd3fa8c211a9057b6267c22f16a4274ed3b84dbac21def673b4e6bb7ab7b1` |
| 61 | `abc668c3cdff42d841f80616b04014e7c8da42bc96bf7b4f7cdc5af715719d27` |
| 62 | `1d43725ee316e0a14a34d4b0f3664cf3b1f92bf7f78af6bef5ba7ba2f55ac781` |
| 63 | `b4ba57db29df6c2200d731370ff356d1046036537bd32c5f424dce0b00516011` |
| 64 | `1945cd55ff3409539de23a662949f068d9d8a1741af82b52f5a4091255e33a05` |
| 65 | `869b211d1986fa5c2f4643dfea61c2bde7893ad53435dd0d3925b965b0385c69` |

budget_log：before_save / after_save / post_complete 各 65 条，全部 passed，无超出预占、无超硬上限、reasons 为空。epoch 65 后已用 1,882,046,464 B，剩余预占 1,567,855,154 B，全局剩余 6,663,236,059,136 B。

## A4. loss（float32 小端解码）

| epoch | 读到的步数范围 | 均值 | 末步 |
|---|---|---|---|
| 39 | 0–3,583（第 5 次读回） | −14,488.30 | — |
| 40–58 | 没读到 | — | — |
| 59 | 5,431–5,514 | −14,632.66 | −14,954.66 |
| 60 | 0–5,514 | −14,589.13 | −14,822.05 |
| 61 | 0–5,514 | −14,590.78 | −15,079.59 |
| 62 | 0–5,514 | −14,591.49 | −15,003.86 |
| 63 | 0–5,514 | −14,592.30 | −14,841.11 |
| 64 | 0–5,514 | −14,594.00 | −14,865.27 |
| 65 | 0–5,514 | −14,594.17 | −14,831.45 |
| 66 | 0–2,921 | −14,577.63 | −14,590.16（当前） |

## A5. stderr

行数 49 → 76，前 49 行不变。新增 27 行全部是 `weights_only` 警告（epoch 39–65 各一次）。没有 error 或 Traceback。

## A6. /proc 两次采样（间隔 30.029 s）

| 项 | 第 2 次 | 第 3 次 | 第 4 次 | 第 5 次 | 第 6 次（重试 1） |
|---|---|---|---|---|---|
| 整机 iowait | 12.07 % | 9.33 % | 14.09 % | 2.76 % | **9.14 %** |
| 整机 user / nice / system | 2.27 / 0.00 / 0.29 | 1.81 / 1.62 / 2.41 | 2.24 / 4.98 / 0.83 | 48.41 / 6.58 / 26.70 | **8.20 / 11.65 / 6.10** |
| 整机 idle | 85.36 % | 84.82 % | 77.85 % | 15.49 % | **64.89 %** |
| 训练进程 3510478 | D，32.2 % | S，19.6 % | S，37.3 % | S→D，40.5 % | **D→R，41.4 %** |
| 4 个 worker | 9.5–10.5 % | 7.8–8.9 % | 5.7–7.5 % | 16.1–17.7 % | **11.3–13.2 %，全 D→D** |
| job 3510470 | 0 % | 0 % | 0 % | 0 % | 0 % |

（第一次尝试 13:22 的采样见 B 部分：iowait 7.85 %、训练进程 65.0 %。worker 1666296–1666299 于 11-13 12:38:08 随 epoch 66 新起。）

## A7. exposure

文件 342,095,279 B，只读回尾部 17,681 行：epoch 63 第 1,652 行 → epoch 66 第 2,787 行。每行 indices 都是 batch_idx×128 起的连续 128 个数（0 行不符）。

## A8. thsxw 账号在 GPU 上的进程

候选 PID 342 个，320 个属其他账号（只计数）。相对第 5 次新出现或状态变化的本账号进程（与 B 部分相同）：150523 由在运行变为已退出（看到 11-11 09:02:06 – 14:43:55）；新出现且已退出的 1455020（`python`，11-11 15:11:29 – 15:23:27）、1101245（11-11 17:34:26 – 20:24:20）、1110757（11-11 17:45:24 – 20:09:05）、1195259（11-11 20:19:18 – 11-12 02:09:34）、1207145（11-11 20:30:56 – 11-12 02:30:29），后四个记录的可执行文件均为 `…/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python`。本账号当前在卡上的只有本训练 3510478。

**读取时刻 nvidia-smi：** 已用 30,050 / 32,607 MiB；GPU-Util 96%；功率 385 W / 600 W，63°C。计算进程：thsxw 本训练 3510478 10,228 MiB；其他账号 3 个进程，合计 19,692 MiB（5,868 / 7,808 / 6,016 MiB）。

账本守护进程 2830719 在运行。服务器上 `sample_manifest.jsonl` 的 sha256 仍为 `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e`（142,838,099 B，未回传）。

## A9. 证据（`evidence\formal\status_read_06\retry_01\attempt_01\`）

| 文件 | SHA-256 |
|---|---|
| stdout.jsonl | `78359334fc0137b513b6c25c1f98eb78a4756f261b44852922d1dbb54eb96b90` |
| stderr.txt（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| stdin.sha256 | `ca9bcb430a6ae20728761ce3e2963435ab834efc43f642e943b8d45edeb00f16` |
| PAYLOAD.json | `216ce81621e84d5885b2ccd1f814df0896c46c0a2ec04e8bf522a8f98690add0` |
| attempt.json | `5c977d7541f0db8f5f2484354958c483839a87919f60e4a9bd10d3e0ccbcd624` |
| SSH_EXIT.json | `33da3c24bbcc1978c470d690659a52f72eecb61f375c32d00655269dab6d1e5b` |
| FORMAL_JUDGEMENT.json | `e61910bfd3c39c19907743369be406cd1f5987849a6b4bce426c08b9ad2460c6` |
| files/FILE_NAME_MAP.json | `83c7054db53ebb6981ecc372a50b3c568691230b10a64c7a4814ca1c88266f65` |
| files/…job.json | `7454882df03262754813780c3d3b0f76c4dd804dc675bcd2af136419e83ce1d3` |
| files/…job_started.json | `66a756228d491f7dbf19be6feebd39995616c42881bb2df994035e6e31b8970f` |
| files/…rows.jsonl（尾部） | `6a2cacf257245b7255589cc2531b0018987a7df450e65959f7392ef552c01204` |
| files/…formal-s20261006-v3.json | `bbbec2defc9eb5fc98851074b2cf41d2f731335c3c10eb368a34fa44e8253b63` |
| files/…formal-s20261006-v3.stdout | `d77d04c65a4a3b91b8295a6eabcebaf85a077c5065b463a5bd4caf9eccff7c7a` |
| files/…formal-s20261006-v3.stderr | `cac5fecfff7a0761da9121bc504a3d70bf480ef9a64ef0aa5b115582456cc8d7` |
| files/…RUN_LINEAGE.jsonl | `a6ec32a7232fc71d4b0f0df4fa1c1c36aef960a833667b35e0b7da4c23fa4277` |
| files/…reservation.json | `e2fb385b62e7267fec4bd1573309123f4ab095a0001b3e951d1e48537805a724` |
| files/…budget_log.jsonl | `986408e1f83d79921050e0d7cc1cc494f4c85bbbc8276b27f08d5a38679adf8c` |
| files/…run_record.json | `18e1998ff25bff9ed7b8553ff600fe905a92b00c9b668c7af9efed0387002c8b` |
| files/…run_events.jsonl | `e89e04807901e8b0aa7035fafda538947834de840e48dfac3082d42c6de60caa` |
| files/…step_log_rank0.jsonl（尾部） | `0cc842c129c383b2b3f6d042a79c12c724d5f7e5046fb3159daa6f641d12356b` |
| files/…timing_rank0.jsonl（尾部） | `d4599222b53ca8172ae04e13ee73490d41ec0b391f2060aada3b6740d81c1e4b` |
| files/…exposure_rank0.jsonl（尾部） | `4a24a8dc70748e81c3e16eb7d6f5ae6a3d8ef2426dadbbde52839bb9335bee44` |

# B. 第一次尝试（attempt_01）

## 结果：SSH 中途断开，读取不完整，未重试

- 派发文本 `cl150_seed1_status_read_06\PROMPT_CL150_seed1_status_read_06.md` `53bcd1d1…`，核对相符；第 1 节五项 SHA 全部相符。
- stdin `d89f6ee6c128782219719efede90d84a6efd247d70a69530f43ebae70066af1e`；payload 与第 5 次逐字段比较仅 `read_no` 5 → 6。发送前再算，仍相同。
- 本机列示：11:43 与 11:47、11:51、11:52 四次因另一会话的 241 监控进程（及其 ssh）不干净；13:23:38 列示干净（`problems: []`）。
- 用户回复「批准 CL107：正式运行 v3 第 6 次状态读取 ／ Correct, send read 6」（原文，含全角斜杠），以此原文作为 `--confirmed`。
- 一次 SSH，本机 13:24:08 → 13:26:36（+08:00），**exit 255**，stderr：`client_loop: send disconnect: Connection reset`。stdout 收到 103,253 B：38 行可解析，1 行不完整（65,536 B 的半行），最后一行不是 done，`remote_completion_unknown: true`，mismatch 1（rows.jsonl 只收到一部分）。
- 按派发文本第 3.3 节：**不重试**，已有输出保存，停下报告。重试需另批。

断开发生在远端开始回传 `job/rows.jsonl`（68,419,691 B，按上限回传尾部 16 MiB）的时候。在此之前远端已送出：身份与时钟、ps、两次 /proc 采样、nvidia-smi、本账号 GPU 进程表、job.json、job_started.json。之后的 job 文件、配置、日志、运行根记录（step_log、timing、RUN_LINEAGE、budget_log、exposure、manifest 哈希、checkpoint 列表）**都没有收到**。

## 1. epoch / step 与吞吐

- job 3510470 在运行（lstart Sun Nov 8 13:54:23，同启动记录，已运行 430,033 s）；训练进程 3510478 在运行（S→R）。无法确认 terminal.json（job 文件只收到前两个）。
- 训练进程会话里的 4 个 worker（1666296–1666299）启动于 11-13 12:38:08。
- 当前 epoch、global_step、各 epoch 耗时与吞吐：**没读到**（timing 与 step_log 未收到）。

## 2. 学习率

没读到。

## 3. checkpoint 与预算

没读到（RUN_LINEAGE、budget_log、checkpoint 列表都未收到）。

## 4. loss

没读到。

## 5. stderr

没读到（训练日志未收到）。本次 SSH 的本机 stderr 见上。

## 6. /proc 两次采样（间隔 30.029 s）

| 项 | 第 2 次 | 第 3 次 | 第 4 次 | 第 5 次 | 第 6 次 |
|---|---|---|---|---|---|
| 整机 iowait | 12.07 % | 9.33 % | 14.09 % | 2.76 % | **7.85 %** |
| 整机 user / nice / system | 2.27 / 0.00 / 0.29 | 1.81 / 1.62 / 2.41 | 2.24 / 4.98 / 0.83 | 48.41 / 6.58 / 26.70 | **12.19 / 8.86 / 9.80** |
| 整机 idle | 85.36 % | 84.82 % | 77.85 % | 15.49 % | **61.27 %** |
| 训练进程 3510478 | D，32.2 % | S，19.6 % | S，37.3 % | S→D，40.5 % | **S→R，65.0 %** |
| 4 个 worker | 9.5–10.5 % | 7.8–8.9 % | 5.7–7.5 % | 16.1–17.7 % | **14.9–18.9 %**，R→R、S→D ×3 |
| job 3510470 | 0 % | 0 % | 0 % | 0 % | 0 % |

## 7. exposure

没读到。

## 8. thsxw 账号在 GPU 上的进程

候选 PID 341 个，其中 319 个属其他账号（只计数）。相对第 5 次新出现或状态变化的本账号进程：

| PID | 变化 | 看到的时间 (CST) | 记录的可执行文件 |
|---|---|---|---|
| 150523 | 第 5 次在运行、在卡上 → 现已退出 | 11-11 09:02:06 – 14:43:55 | `…/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python` |
| 1455020 | 新，已退出 | 11-11 15:11:29 – 15:23:27 | `python` |
| 1101245 | 新，已退出 | 11-11 17:34:26 – 20:24:20 | `…/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python` |
| 1110757 | 新，已退出 | 11-11 17:45:24 – 20:09:05 | 同上 |
| 1195259 | 新，已退出 | 11-11 20:19:18 – 11-12 02:09:34 | 同上 |
| 1207145 | 新，已退出 | 11-11 20:30:56 – 11-12 02:30:29 | 同上 |

已退出的进程 /proc 不存在，命令行参数与启动时间取不到。本账号当前在卡上的只有本训练 3510478。

**读取时刻 nvidia-smi（13:22:07 CST）：** 已用 29,727 / 32,607 MiB；GPU-Util 查询值 95%，表格值 95%；功率 346 W / 600 W，61°C。计算进程：
- thsxw：本训练 3510478 10,228 MiB；
- 其他账号：3 个进程，合计 19,369 MiB（5,702 / 7,808 / 5,859 MiB）。

账本守护进程 2830719 在运行。服务器时钟 13:21:37 CST。

## 9. 证据

`evidence\formal\status_read_06\attempt_01\`：

| 文件 | SHA-256 |
|---|---|
| stdout.jsonl（不完整，103,253 B） | `f96546be7008329418cc26360312c11e8502df29bde388fdfc0fa49048d60016` |
| stderr.txt | `122fe5b07412700f17cc10f788d008f45925ff06641c2bb79e4b02ef9c48a49e` |
| stdin.sha256 | `ca9bcb430a6ae20728761ce3e2963435ab834efc43f642e943b8d45edeb00f16` |
| PAYLOAD.json | `14182e5031ce2991a1eb61f5634e7fad2aae8888455759ec170b4c4bb5811884` |
| attempt.json | `f90dece899e37243dc408cf8fb257cf923ddbb7294f6dc07035665b0d62840fd` |
| SSH_EXIT.json | `185c965328e3de62f99af68b3f59859070c8546c4da591c9e2ea00b38bd06ef1` |
| FORMAL_JUDGEMENT.json | `ceeeef34c906d77debd0e31982a4d1ccc841d1b72b4d3b82b8edaa279d93c260` |
| files/FILE_NAME_MAP.json | `37758e283209f44b423ecf34a5225034d9e867978f26e0134c71afc80ece3c46` |
| files/…job.json | `7454882df03262754813780c3d3b0f76c4dd804dc675bcd2af136419e83ce1d3` |
| files/…job_started.json | `66a756228d491f7dbf19be6feebd39995616c42881bb2df994035e6e31b8970f` |

本机扫描文件（第 0 节允许）：`evidence\local_scan\` 下本次共写了 `formal_scan_20261113T034316.748877.json`、`formal_scan_20261113T034700.282110.json`、`formal_scan_20261113T035121.393821.json`、`formal_scan_20261113T035202.399252.json`、`formal_scan_20261113T052333.275909.json`，以及发送时的一份（SHA 见交付消息）。

本报告自身的 SHA-256 见交付消息。
