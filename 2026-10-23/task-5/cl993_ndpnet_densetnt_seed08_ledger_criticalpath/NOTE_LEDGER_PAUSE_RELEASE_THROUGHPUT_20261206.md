# NDPNet / DenseTNT 全量预测账本：暂停原因、其余各颗的放行条件、首个实测吞吐与总时长

Tier 1 - 若放行条件或吞吐推算写错，负责人会按错误前提排卡、或在第三颗与噪声范围上做错决定；恢复途径是本文件不触发任何执行，放行另写派发（附 WALK/EVIDENCE）并过闸，总时长按稳定读数重算。
Action: none

写于 2026-12-06 15:07，「NDPNet 和 DenseTNT 训练准备（2）」统筹会话，skills 发布 `T5\cl635_skills_release_active` [C01]。只写现状、条件与方案，不派发、不启动、不轮询。

本文件服务的论文句子：两个新模型在 WOMD 上有登记读数（W4、W2 与噪声读法），这需要每颗的全量账本、噪声输出与 C-train 表 [C02][C03]。

## 1 现状（执行方读数）

- DenseTNT 20261006 的四动作终态样例在 133 上于 14:56 通过 [C04]。我核了读回：
  - 四个动作的出入对象与登记动作一致（D:1 去掉 1584，R:1:0 换入 1691，O:1 把 1584 移到队尾）；
  - 每行六个分数，首个最大值索引为 0；
  - 权重摘要与完训回执一致，适配器摘要与部署件一致 [C05][C06]。
  - 路径为有限值一项，依据是执行方读回脚本判为 PASS，我未逐值复算。
- DenseTNT 20261006 全量无标签账本于 14:58:52 在 133 启动 [C07]。所用入口 `run_ledger_133.sh` 的摘要在已验收的 133 准备清单里 [C08][C09]。
- 本线目录与 14:50 台账快照里没有这次全量启动的放行文件；进度是负责人转来的。
- 15:00:37 执行方读数：已提交 9/5,858 窗、1,549 条，进程存活 [C10]。初速约 14.76 条/秒，含模型加载；执行方自称样本少、不稳。
- 同卡另一用户的进程占 26,206 MiB，卡上余 5,883 MiB（14:58:16 读数）[C11]。这一速率是同卡有他人负载时测的。

## 2 为什么曾暂停，哪些仍未放行

**曾暂停的原因**（按记录）：
- 派发要求全量生产前先过一次终态权重样例，并经统筹审核 [C12]；
- 118 两卡在训练，133 准备阶段零前向 [C13]；
- 12-05 的样例派发写明全量账本在两台主机都暂停 [C14]；
- 样例第一次因缺 numpy._core 失败 [C15]，重试又因同卡余量不明推迟 [C16]；
- 负责人接手时原话：“全量预测账本和评估真值读取继续等待单独放行” [C17]。

现在 DenseTNT 06 已在跑。仍未放行的是：
- NDPNet 的全部账本：还没有终态权重，06 按外推约今晚 23:27 训完 [C18]（推断）；终态样例需另写派发 [C19]。
- DenseTNT 07、08：未训完。
- 两模型的 K31 噪声：本线目录 `ndpnet_densetnt_prep` 下四层内按文件名（noise、perturb、retest）没有找到生产代码；r2 写明要先绑定扰动输出与 K31 规程 [C03]。
- C-train：r2 记为待定，规模本线记录里没有 [C02]。

## 3 其余各颗主账本的放行条件（我的决定与方法）

每个“模型 × 种子”的账本，以下五条都满足即可放行：
1. 该颗完训回执已核。
2. 该模型在生产所用的主机与卡型上，有一次终态权重样例读回通过。DenseTNT 在 133 上已过（第 1 节）。NDPNet 尚无。若在 118 的 4090 上生产，第 4 节的交卡实测可同时满足这一条。
3. 有一张卡，入口用已审的那一份：118 用 r4 入口 [C20]，133 用 prep133 入口 [C21]。DenseTNT 06 是在与他人同卡的条件下启动的。其余各颗是否也接受同卡，请负责人一并定：同卡省等待，但速率和显存余量都受他人负载左右。
4. 本地盘能放下活动 SQLite，约 40.54 GB/颗（估计）[C22]。133 的 `/mnt/p5plus` 在 14:58 余 91,250,331,648 字节 [C23]，约够两颗，不够六颗。收尾发布到项目 NAS，需另行授权。
5. 统筹写放行文件（Tier 2，附 WALK/EVIDENCE），负责人签。

## 4 吞吐与总时长

### 4.1 按 15:00 的初速推算（DenseTNT，推断）

每颗前向数〔计数〕[C24]：主账本 3,299,254；噪声读法子集 12,591,428；噪声其余幅度 17,978,760。

按 14.76 条/秒，由 `tools\ledger_total_r2.py` 算出 [C25][C26]：

| DenseTNT 三颗 | 卡时 | 一张卡 | 三张卡 |
|---|---:|---:|---:|
| 主账本 | 186.3 | 7.8 天 | 2.6 天 |
| 主账本 + 噪声读法子集 | 897.2 | 37.4 天 | 12.5 天 |
| 主账本 + 全部噪声 | 1,912.2 | 79.7 天 | 26.6 天 |

〔推断〕今天到 2027-01-04 还有 29 天，这个门槛是我按截止日倒推的。照这个初速：
- 两模型三颗的主账本做得完；
- 噪声读法子集在一两张卡上做不完，NDPNet 还没算进去。

这个初速有三点不稳：
- 只有 9 个窗；前 9 窗平均每窗 172 次前向〔计数：1,549/9〕，全集平均 563 次〔计数：3,299,254/5,858〕。若每窗有固定开销，大窗的速率会更高。
- 同卡有他人负载。
- 含模型加载时间。

### 4.2 我的决定：两处取稳定读数，再定范围

1. **133 生产读数。** 请执行方在 DenseTNT 06 启动后约 1 小时和约 6 小时各报一次已提交窗数、条数与墙钟，之后按需。这是生产自带的计时，不另测。
2. **交卡实测（118 GPU1，空卡）。** DenseTNT 07 完训后、NDPNet 08 开训前，对 NDPNet 06 与 DenseTNT 06 各跑 20 分钟生产分支（r4 入口），输出放一次性目录，然后 NDPNet 08 开训。
   - 这一步给出 NDPNet 的第一个速率，并显示同卡负载对 DenseTNT 速率压了多少。
   - 依据：在不低于 10 条/秒的速率下，20 分钟覆盖至少 12,000 次前向、几十个整窗。
   - 代价约 1 小时（两段 20 分钟加两次加载，估计），排法 B 的完成时间相应推后约 1 小时。
   - 由第三颗的 NDPNet 等待器顺带执行，失败只记录、不挡训练；要不要做，请负责人在第三颗放行里勾选。
3. **两个速率都有之后，用同一脚本重算**，按“先各颗主账本，噪声先读法子集、后其余幅度”的次序排卡。

### 4.3 主要风险与改主意的条件

- 稳定速率若仍表明“三颗 × 两模型 ×（主账本 + 噪声读法子集）”在可用卡上 2027-01-04 前做不完，请负责人在看到任何读数之前，从下面选：
  - 加卡（看只读摸查的结果）；
  - 两新模型的噪声读法记“不适用”，论文写明，W4、W2 照常；
  - 只做读法子集，删 0.3/1.0/3.0 m 三条曲线。
- 第三颗的理由之一是噪声读法要三颗。噪声若做不完，第三颗还剩两条理由：一颗过不了门时仍有读数；联合读取器不用改写。第三颗的放行要在 12-07 19:30 前签。届时 DenseTNT 06 已跑约 28 小时，会有稳定速率，我会把它和第三颗的决定放在同一页上。
- 同卡运行的显存风险：推理峰值没有实测 [C04]。他人进程若增长，可能显存不足退出；退出码由启动脚本记下 [C27]。

## 5 读了什么

- 全文读过：
  - 首颗账本派发、133 准备派发、133 样例派发、样例重试补充；
  - 样例失败与 CPU 通过两份交付、样例成功交付及其读回 `readback.txt`；
  - 放置报告 r2；
  - `full_preflight`、`full_launch`、`full_progress` 的脚本与输出；
  - `status_once_20261206.txt`、三份 133 容量读数、`survey139.txt`。
  - 以上读的是正文，声明块未逐行读。
- 按行读过：r2 第 39、87–92 行；台账快照中本文引用的各行。
- 未读：`predict_ledger_r4.py`、`predict_ledger_133.py`、`run_ledger_133.sh` 的源码；133 上的入口摘要已核对到已验收清单。交卡实测的实现归执行方，交付时我按 WALK 读。

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 88 | contains "Pending same-seed SDC errors/cuts"
C03 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 92 | contains "Bind repeated/perturbed outputs and their K31 protocol"
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\DELIVERY_SAMPLE_R2_SUCCESS.md | 2b082851a6b0c396064fb442a5758776afce0ddb0433f20cbf48676939f31f29
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\readback.txt | 2 | contains "PASS"
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\readback.txt | 21 | contains "68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109"
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.txt | 1 | contains "2026-12-06T14:58:52"
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_preflight.txt | 8 | contains "e4d54efac8f44dd1635cab9797c748378e2a72763104f040a54e99b58346d00b"
C09 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\manifest.txt | 1 | contains "e4d54efac8f44dd1635cab9797c748378e2a72763104f040a54e99b58346d00b"
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_progress_02.txt | 1 | contains "committed_rows": 1549, "committed_windows": 9"
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_preflight.txt | 5 | contains "3643790, 26206 MiB"
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_FIRST_COMPLETED_SEED_LABEL_FREE_LEDGER.md | 18 | contains "This is the one final-weight example in the existing plan"
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_133_NATIVE_INPUT_AND_INFERENCE_ENTRY_PREP.md | 6 | contains "it authorizes zero model forwards"
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_DENSE_06_TERMINAL_FOUR_ACTION_SAMPLE_133.md | 6 | contains "The full ledger remains paused on both hosts"
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\DELIVERY_DENSE06_SAMPLE_FAILURE.md | 25 | contains "No module named 'numpy._core'"
C16 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\DELIVERY_CPU_PASS_GPU_DEFERRED.md | 10 | contains "occupies 26,204 MiB"
C17 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7032 | contains "全量预测账本和评估真值读取继续等待单独放行"
C18 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^NDPNet 06 end ~12-06 23:27; NDPNet 07 end ~12-11 00:06$ | exactly 1
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7037 | contains "NDPNet 06 完成后的终态传输与 133 样例需另写派发"
C20 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\run_ledger_recovery_r4.sh | 1c5c85e5dd1bdbd1d9c63c727f4e62bbff11413d06b8f0f4342d6e611e875378
C21 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
C22 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_133_NATIVE_INPUT_AND_INFERENCE_ENTRY_PREP.md | 12 | contains "40.54 GB per seed"
C23 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_preflight.txt | 3 | contains "91250331648"
C24 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^S0 5858 D 148468 R 2996460 O 148468 total 3299254$ | exactly 1
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\tools\ledger_total_r2.py | 5f00e6a035a7319b4821a09a706002c29b7f9c317ade6a1f95f796f119d5ce0d
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\LEDGER_TOTAL_DENSETNT_1500.txt | regex ^DenseTNT 3 seeds, main \+ noise reading subset: 897.2 card-hours; 1 card\(s\) 897.2 h = 37.4 d; 2 card\(s\) 448.6 h = 18.7 d; 3 card\(s\) 299.1 h = 12.5 d$ | exactly 1
C27 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.sh | 15 | contains "exit_code.txt"
```
