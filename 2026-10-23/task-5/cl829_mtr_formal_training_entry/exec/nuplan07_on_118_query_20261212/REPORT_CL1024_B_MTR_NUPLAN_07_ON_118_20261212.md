# 回报 CL1024-B：MTR nuPlan 07 能否改在 118 的 4090 上训 [C01]

Tier 0 - 答错的代价是统筹把 07 排到训不了的卡上、白等一轮；恢复途径：本件只读，142 上的原排法和已挂的链都没动 [N01]。
Action: none

写于 2026-12-12 18:54，「MTR nuPlan 执行会话」（CL829），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：统筹「科研（8）」，问询件 CL1024-B [C01]。

## 0 结论

- 你事先定的两条“就不做”都没有触发：按 06 整颗训练的实测，一张 4090 放得下，但最紧时只剩约 0.5 GiB，没有在 4090 上整颗验证过；数据从 142 直接写到 lab drive，推断 1.4–3.2 小时 [C02][C03][N01]。
- 真正挡住的是卡型条款：07 写明在 142 GPU1 整卡上训，要改须负责人另行裁定 [C04]。
- 我的建议是维持 142 [N01]。搬过去最多让第三颗早约 1.5–2 天，因为 08 要到 12-17 22:10 至 12-18 12:19 才训完，07 再早也得等它；而不搬，按 118 两张 4090 评估的估计，接标签在 12-22 至 12-26，仍在 12/29 之前 [C05][C06][N01]。

## 1 显存

| 量 | 数值 | 出处 |
|---|---|---|
| 06 正式训练整颗，张量实际占用峰值 | 20,377,240,576 B，18.98 GiB | 06 a0002 的 `run_events.jsonl`，今天 18:50 在 142 读到 [C07][C08] |
| 同一次，分配器保留峰值 | 24,203,231,232 B，22.54 GiB | 同上 [C07][C09] |
| 同一次，整卡读数 | 23,689 MiB | 12-07 14:03 的 nvidia-smi [C10] |
| 4090 可用总量 | 25,336,807,424 B，23.60 GiB | CL823 在 118 上的实测 [C11] |

- 余量按保留峰值算是 474 MiB，约 2% [C02]。
- 余量按张量实际占用算是 4.03 GiB；保留里多出来的部分是缓存，显存不够时 PyTorch 会先释放再重试，所以我判断放得下 [C12][N01]。
- 4090 上已有的实测只有 24 步：保留 21,179,138,048 B，当时的判读是“放得下，余量约 4 GiB” [C13][C14]。
- 短测会低估：142 上 16 个微批的短测保留 20.43 GiB，整颗训完涨了 2.11 GiB [C15]。
- CL1004 当时写“未取得正式全程的 peak”，这次补上了 [C16]。

## 2 训练缓存

- **大小与位置：** 306,890,286,088 B（约 307 GB），20 个批次目录，在 142 的 `/tmp3/thsxw_mtr_formal/nuplan_142_inputs` [C17]。
- **118 上有没有：** 没找到。我看了本线在 118 本地和 lab drive 上的任务目录，都没有这份缓存；CL1004 也记“二十根绑定路径均缺” [C18][C19]。其他目录没有查 [N01]。
- **放哪里：** 118 系统盘只剩 151 GB，放不下；lab drive 剩 17,446 GB，只能放那里、训练时直接读 [C20][C21]。

| 路线 | 速率 | 估计用时 |
|---|---|---|
| 142 直接写 lab drive（两台都挂着同一个盘） | 27.0–60.3 MB/s，由 06 的 8 份检查点副本的时间差算出 | 1.4–3.2 小时 [C22][C03] |
| 142 经 PC 中转 | 发送 4.21–11.15 MB/s，校验 12.57 MB/s | 14.4–27.0 小时，不含断线 [C23] |

- 直写那一行是推断：样本是单个 784 MB 的文件，没有连续写过 307 GB；写完还要整份读回核摘要，这段时间没算在内 [N01]。
- 训练速度（推断）：4090 计算约 1.13 小时一轮，从 lab drive 供数 1.21–1.72 小时一轮，40 轮约 48.5–69.0 小时 [C24][C25]；142 GPU1 上按 06 实测是 116.4 小时 [C26]。

## 3 绑定机器或卡型的条款

| 文件与行 | 内容 |
|---|---|
| `AMEND_CL824_CL829_NUPLAN_08_MIG.md` 第 10 行（负责人裁定） | “07 仍在 GPU1” [C04] |
| 同件第 17、20 行 | 07 用 142 GPU1 整卡 A100；08 上 MIG 是单列的例外，“不是任意迁卡许可” [C27][C28] |
| `DECISION_CL824_…_r2.md` 第 42 行 | 同一数据集内不允许混卡型 [C29] |
| `DISPATCH_CL829_…_r2.md` 第 50 行 | nuPlan 在 142 的 GPU 1 整卡 A100 [C30] |
| `RELEASE_CL1017_20_MTR0708_TRAINING.md` 第 19、24 行 | 07 放行的是这一份配置和启动器，条件是 GPU1 空出 [C31][C32] |
| 07 配置第 132、145、285、359 行 | 绑定 aarch64 的两个算子、GPU1 的总线号与卡号 [C33][C34][C35][C36] |
| 07 启动器第 55 行 | 卡名不是 `NVIDIA A100-PCIE-40GB` 就不启动 [C37] |

## 4 在 118 上训还缺什么

1. **裁定：** 负责人改卡型条款；改了以后三颗分别在整卡 A100、MIG、4090 上训，论文附录要照写 [C04][C38][N01]。
2. **验收：** 4090 上要重做确定性验收（S6、S1、S2、S3），并补一次比 24 步长的显存测试 [C39][N01]。
3. **环境：** 118 有 x86_64 的两个算子，但 118 的环境例外只批给 WOMD，nuPlan 要另批 [C40][C41]。
4. **训练包：** 配置、启动器要按 118 重新绑定，再走查、放行 [N01]。
5. **数据：** 307 GB 写到 lab drive 并整份核摘要 [N01]。
6. **自动续训：** 现有的只认 142；118 的 lab drive 是密码挂载，断线不会自动重连，要另做 [C42][N01]。
7. **防重复开训：** 142 上已挂的 07 训练链和续训看守要先撤下 [N01]。
8. **评估：** 不冲突，三颗的评估本来就定在 118 的 4090 上；但训练会占掉一张，08 训完后的评估只剩一张卡 [C43][N01]。

## 5 读取范围说明

- 这次在 142 和 118 各跑了一支只读脚本，都是今天新写的，不在“已放行的状态脚本”里，我跑之前没有先告诉你 [C08][C44]。读的目录都在本线已有的范围内 [C45][C46][C47]。
- 没有启动训练，没有拷数据，没有动已挂的链和 06 的评估 [N01]。

```claims
C01 | sha | T5\cl1024_wfwomd_seg1_alloc_and_118_readonly_check\QUESTION_CL1024_B_MTR_NUPLAN_07_TRAINING_ON_118.md | d150b9acb50919e40e21803abc0feb57262e67d0c3e724a1f15e1a8d1c9f35e5
C02 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | regex ^MEM margin with the same reserved amount 474 MiB \(2\.0 percent\)$ | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | regex ^COPY direct 1\.4 to 3\.2 h$ | exactly 1
C04 | line | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | 10 | contains "07 仍在 GPU1；三颗的评估前向仍在同一卡型、同一软件栈上做；论文附录逐颗写训练卡型（含分区）"
C05 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_05_out.txt | regex ^  fast: MTR08 trained 12-17 22:10, MTR07 trained 12-19 22:18 .*label join 12-22 10:34 | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_05_out.txt | regex ^  slow: MTR08 trained 12-18 12:19, MTR07 trained 12-20 00:11 .*label join 12-26 16:09 | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\read_142_peak_and_inputs_out.txt | regex ^\{"device":0,"kind":"gpu_memory_peak","max_memory_allocated":20377240576,"max_memory_reserved":24203231232\}$ | exactly 1
C08 | exec | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\remote\read_142_peak_and_inputs.sh | 1ba847dc946bb1dc4db911fec39bc1026e7c8c4ea63c0eb3a255eff77163c4aa
C09 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | regex ^MEM (allocated 19433\.3 MiB 18\.98 GiB\|reserved 23082\.0 MiB 22\.54 GiB)$ | exactly 2
C10 | line | T5\cl471_wayformer_training\remote\ssh142_log\2282_10.2.15.142\stdout.txt | 2 | contains "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 23689 MiB"
C11 | line | T5\cl823_118_mtr_short_test\exec\DELIVERY_CL823_118_MTR_STEP_TIME_20261201.md | 48 | contains "CUDA reported 25,336,807,424 B (23.597 GiB) of device memory"
C12 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | regex ^MEM margin by tensors only 4\.03 GiB$ | exactly 1
C13 | line | T5\cl823_118_mtr_short_test\exec\DELIVERY_CL823_118_MTR_STEP_TIME_20261201.md | 53 | contains "21,179,138,048"
C14 | line | T5\cl823_118_mtr_short_test\GATE_CL823_118_MTR_STEP_TIME_r2.md | 11 | contains "放得下，余量约 4 GiB"
C15 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | regex ^MEM reserved in the 16-batch short run 20\.43 GiB, growth over 40 epochs 2\.11 GiB$ | exactly 1
C16 | line | T5\cl1004_mtr_nuplan07_card_feasibility\REPORT_CL1004.md | 22 | contains "未取得正式全程的 peak reserved/allocated"
C17 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\read_142_peak_and_inputs_out.txt | regex ^306890286088\s+/tmp3/thsxw_mtr_formal/nuplan_142_inputs$ | exactly 1
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\nuplan07_query_read_118_01.txt | f648b04c7be1b3cad093d2e18731f128548d855dd0e732ff2c13492046aa331b
C19 | line | T5\cl1004_mtr_nuplan07_card_feasibility\REPORT_CL1004.md | 15 | contains "二十根绑定路径均缺"
C20 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\nuplan07_query_read_118_01.txt | regex ^\s+151 /$ | exactly 1
C21 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\nuplan07_query_read_118_01.txt | regex ^17446 /home/thsxw/labdrive_home$ | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | regex ^COPY 142 to lab drive, from 8 replicas .*: 27\.0 to 60\.3 MB/s$ | exactly 1
C23 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | regex ^RELAY over the PC: send 4\.21 to 11\.15 MB/s, check 12\.57 MB/s: 14\.4 to 27\.0 h without stops$ | exactly 1
C24 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | regex ^EPOCH compute only on the 4090 1\.13 h, 40 epochs 45\.1 h$ | exactly 1
C25 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | regex ^EPOCH supply from the lab drive 1\.21 to 1\.72 h, 40 epochs 48\.5 to 69\.0 h$ | exactly 1
C26 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_20261211\SERVER_TODO_BEFORE_1229_MTR_NUPLAN_20261211.md | 23 | contains "推断：116.4 h，用 06 最近三轮均值 2.911118 h × 40"
C27 | line | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | 17 | contains "142 GPU1整卡A100"
C28 | line | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | 20 | contains "不是任意迁卡许可"
C29 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 42 | contains "同一数据集内混卡型"
C30 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 50 | contains "142 的 GPU 1 整卡 A100（非 MIG）"
C31 | line | T5\cl1017_ndp08_243_and_118_reuse\RELEASE_CL1017_20_MTR0708_TRAINING.md | 19 | contains "种子 20261007，配置摘要"
C32 | line | T5\cl1017_ndp08_243_and_118_reuse\RELEASE_CL1017_20_MTR0708_TRAINING.md | 24 | contains "GPU1 空出"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 132 | contains "attention_cuda.cpython-310-aarch64-linux-gnu.so"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 145 | contains "knn_cuda.cpython-310-aarch64-linux-gnu.so"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 285 | contains "gpu_bus_id"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 359 | contains "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_07_a0001.py | 55 | contains "NVIDIA A100-PCIE-40GB"
C38 | line | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | 22 | contains "按颗写训练GPU型号及分区"
C39 | sha | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 499bdc0515d07922206719ae98b7fc9ddd2a4acf32831b0d3f3b5c01f2071d46
C40 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\nuplan07_query_read_118_01.txt | regex (attention\|knn)_cuda\.cpython-310-x86_64-linux-gnu\.so$ | exactly 2
C41 | line | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_05_CL829_R2_ENV118_EXCEPTIONS.md | 22 | contains "只用于 118 上 CL829 的冒煙、验收与三颗 WOMD 正式训练"
C42 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 68 | contains "断线不会自动重连"
C43 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261212_1221_4090_RESUME.md | 4 | contains "要，马上安排"
C44 | exec | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\remote\read_118_inputs_and_env.sh | 106b9797e70064a6f5685491459ff67f08e2db3db24860629e3ed37bdf76d4be
C45 | line | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_RESUME_0708.md | 40 | contains "/tmp3/thsxw_mtr_formal"
C46 | line | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_05_CL829_R2_ENV118_EXCEPTIONS.md | 34 | contains "/home/thsxw/cl820"
C47 | line | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_05_CL829_R2_ENV118_EXCEPTIONS.md | 36 | contains "/home/thsxw/labdrive_home/mtr_formal"
N01 | nocode | 本会话的判断、建议、范围说明与手算的时间差
```
