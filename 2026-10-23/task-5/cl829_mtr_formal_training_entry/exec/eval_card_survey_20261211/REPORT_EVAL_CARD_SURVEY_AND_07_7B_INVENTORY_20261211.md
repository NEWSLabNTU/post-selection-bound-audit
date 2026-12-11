# MTR nuPlan：评估卡型三问（只读）与 07 的 7b 准备清点

Tier 1 - 若读错，负责人可能按不成立的前提改评估卡型，或把未备齐的 7b 件当成已备；恢复途径：本件只读，没有改动任何服务器或配置，各项都附原始输出，可以重读。
Action: none

写于 2026-12-11 14:13，CL829 MTR nuPlan 执行会话。收件：科研（6）。依据是科研（6）12-11 交来的第 2、3 条。

本件只读，不运行任何作业：
- 142 调用 #2595、#2598；
- 133、139、241 各一次只读探针，原始输出在 records/ [C01][C02][C03][C04][C05]；
- 没有打开标签、留出输入或混合场景文件，只取文件名、大小和摘要。

## 0 结论

1. **(a) 133、139、241 跑 nuPlan K=31 评估入口还缺四样：**
   - nuPlan 评估入口本身；
   - MetaDrive 与 ScenarioNet 两个源码包；
   - 开发集输入；
   - 一次在 5090 上按正式精度做的评估核对（highest，确定性）。

   **已经相同的：**
   - 三台 MTR 环境的 torch、CUDA、cuDNN 版本与 142 一致：torch 2.11.0+cu128、CUDA 12.8、cuDNN 9.19 [C06][C07][C08][C09]。
   - MTR 模型源码 MTR.py 的摘要四处相同 [C10][C11][C12][C13]。

   **不同的：**
   - 142 是 aarch64，三台是 x86_64；
   - 算子二进制不同（三台是 sm_120 构建）；
   - Python 小版本不同：3.10.22 对 3.10.12 [C41][C42]。
2. **(b) 142 上没有现成的开发集 MTR 输入。**
   - /tmp3/thsxw_mtr_formal 下只有 20 批训练输入 [C14]。
   - 开发集场景库在 241 上：2,915 个场景、11,124,978,405 B，约 11.12 GB [C15]。
   - 检查点每颗约 784 MB，在 NAS 上，三台都已挂载 NAS [C16][C17]。
   - 241 本机已有场景库，不用搬。搬到 133、139 或 142 若走 PC 中转，按 CL1004 记的速率约 12–46 分钟 [C18]。
   - 只是参考：全量开发集正式账本该读场景库，还是读 cl858 单窗路线用的原始 DB 加地图，还没有定。原始 DB 和地图的体量本次没查。
3. **(c) 两个证书速度都在 142 GPU0 的 MIG 7g.40gb 上测，不是 GPU1 整卡**，测时 GPU1 正跑着 Wayformer 正式训练 [C19][C20]。
   - MTR 模式的矩阵乘精度取自配置，缺省 medium，也没开确定性算法 [C21][C22]。
   - 正式评估按负责人 12-07 定的是 highest [C23]。所以我在链长报告（80b1ef6b）里借用的每颗前向卡时，可能偏乐观。今晚的实测按 highest 跑，会直接给出这个差。
   - 正式证书入口一次读一份输入清单、写一份账本，没有分片参数 [C24]。
   - 按窗口拆清单、多进程跑，在 WOMD 证书上已有先例：133 上此刻正并行跑 middle 与 tail 两段 [C25]。nuPlan 用不用，需要放行。
4. **07 的 7b 准备**以 cl858 清单（742c6ca1）为底清点，见第 4 节 [C26]。07 还没开训，NAS 上没有 20261007 目录 [C27]。

## 1 (a) 三台 5090 与 142 的评估栈

| 项 | 142（现行评估卡） | 133 GPU0 | 139 GPU0 | 241 |
|---|---|---|---|---|
| 架构 | aarch64 | x86_64 | x86_64 | x86_64 |
| torch / CUDA / cuDNN | 2.11.0+cu128 / 12.8 / 9.19 [C09] | 同 [C06] | 同 [C07] | 同 [C08] |
| MTR 源码 MTR.py | 9860bcbb… [C13] | 同 [C10] | 同 [C11] | 同 [C12] |
| MetaDrive、ScenarioNet | 有 [C28] | 环境里没有 [C29] | 没有 [C30] | 没有 [C31] |
| nuPlan 评估入口 | 有（训练入口加 label_free_entry） | 没有（CL1004 已读） | 没有 | 没有 [C32] |
| 卡现况 | GPU1 训 WF WOMD 06 | 跑 MTR WOMD 06 证书（middle、tail 两段）[C25] | 跑 MTR WOMD 07 证书 [C33] | GPU1 训 MTR WOMD 08，GPU0 有他人任务 [C34] |
| 可用盘 | /tmp3 1.41 TB [C35] | /home 25.9 GB（100%），/ 438 GB [C36] | / 219 GB，/mnt/wd 2.43 TB [C37] | /home 1.95 TB，/ 709 GB [C38] |

“同一卡型”若改为 5090，三颗种子都要在 5090 上评估。要补的是：
- 入口与两个源码包的部署；
- 输入；
- 在 5090 上按 highest 与确定性做一次评估核对。

这些都没做过。

## 2 (b) 开发集输入与搬运

| 件 | 位置 | 大小 | 搬运 |
|---|---|---|---|
| 开发集场景库（2,915 个 pkl） | 241 /mnt/evo/…/task_D_dev_anchors_2026-10-23_v1；同机另有一个别名目录 [C15] | 11,124,978,405 B | 241 本机不用搬；其他机按 CL1004 记的 PC 中转速率约 12–46 分钟 [C18] |
| 06 第 40 轮检查点 | NAS /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006 [C16] | 783,998,365 B | 三台都挂着 NAS，可直接读 [C17] |
| 07、08 检查点 | 尚无 [C27] | 同上量级 | 同上 |

注意：场景库是混合场景，含未来帧。cl858 的单窗路线因此改由原始 DB 与地图构建历史。全量开发集走哪条路线，要等评估入口定稿；在那之前，上表只说明场景库的体量。

## 3 (c) CL722 两个证书速度

- 测量位置：142 GPU0 的 MIG 7g.40gb [C19][C20]。
- 负载：未训练权重，样本预先放在内存里循环读取。
- 精度：MTR 配置值，缺省 medium [C21]。CL1004 记的 MTR 训练配置是 medium [C22]。
- 结果：单进程 10.75 个/秒，8 进程 25.92 个/秒 [C39]。
- 测时 GPU1 被 Wayformer 正式训练占着，共用 CPU [C19]。

这些都不是正式评估的设定：正式评估是 highest、确定性、读真实输入。

## 4 07 的 7b 准备：以 cl858 清单逐行清点

| cl858 清单行 | 现在已有 | 现在缺 | 下一步与归属 |
|---|---|---|---|
| 科学依据与结果层级 | 已签计划 v2（291d9d0d）第 4、5、8.6、9 节，签字 A [C26] | MTR 自己的留出登记与放行字节 | 统筹、审查起草；执行方不动 |
| 07 检查点身份 | 归档目标 /home/thsxw/labdrive_home/mtr_formal/nuplan/20261007（目录尚不存在）[C27] | 指定尝试号、第 40 轮检查点与摘要、开训与终态回执、归档回执 | 07 开训时由执行方记启动回执；终态后按 06 的同一套核对 |
| 评估与 D2 输入 | 本地无标签入口 entry.py（3ac8dca5，只有 CPU 替身证据）[C24]；r4 吞吐包已在 142 部署 | 真实权重的入口运行回执、全量开发集输入路线、正式账本速度与证书速度 | 今晚 CL1008 实测给速度；输入路线待评估入口定稿 |
| 盲终拟合与 OOS 接入 | 只有 AutoBot 的版式可参考 [C26] | MTR 自己的拟合实现、D2 裁定、封存 | 等三颗开发集打分 |
| 留出物理路径 | 计划写明留出证书范围在 7b 里定 [C40] | 留出资格、MTR 留出输入构建、动作数（链长报告里的 4,765,240 是推断）| 统筹与负责人定证书范围；执行方可先备无标签构建脚本的位置与回执格式，不碰留出输入 |

cl858 清单的时长模型照旧适用。今天新增的两点：
- **证书速度：** 链长报告的 E 值可能偏乐观，因为借用的是 medium 精度、MIG 上的读数。
- **输入：** 开发集输入不在 142 上，要搬或者改在 241 上评估，计入 S4 前的准备时间。

```claims
C01 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2595_10.2.15.142\stdout.txt | 6f258d35739f1fe508f64d8bc6c27e320bf1c0e1b2a13e09e7d0e0a75c13d861
C02 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2598_10.2.15.142\stdout.txt | ee2714001fe5aaa6c8d2f080c537660e4d81851e7014505efdf2bada6f38b2ef
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_133_01.txt | 85b1962bce9568ffa7cc32e16e34b313c1fe703760dde56f65115fbca7cebd9b
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_139_01.txt | 0994143616ee585e5e4876546102d3571a7e8e224d32d1552ef04b385f3da72c
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_241_01.txt | 19f3dc7b2d6dcc45015788c20ccdb6e1ccb35934b689a245dc8ab0817c82771d
C06 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_133_01.txt | 28 | contains "torch 2.11.0+cu128 cuda 12.8 cudnn 91900"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_139_01.txt | 26 | contains "torch 2.11.0+cu128 cuda 12.8 cudnn 91900"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_241_01.txt | 32 | contains "torch 2.11.0+cu128 cuda 12.8 cudnn 91900"
C09 | line | T5\cl471_wayformer_training\remote\ssh142_log\2595_10.2.15.142\stdout.txt | 69 | contains "torch 2.11.0+cu128 cuda 12.8 cudnn 91900"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_133_01.txt | 20 | contains "9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b  unitraj/models/mtr/MTR.py"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_139_01.txt | 18 | contains "9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b  unitraj/models/mtr/MTR.py"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_241_01.txt | 24 | contains "9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b  unitraj/models/mtr/MTR.py"
C13 | line | T5\cl471_wayformer_training\remote\ssh142_log\2598_10.2.15.142\stdout.txt | 30 | contains "9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b  MTR.py"
C14 | output | T5\cl471_wayformer_training\remote\ssh142_log\2595_10.2.15.142\stdout.txt | regex ^(drwxr-xr-x  2 thsxw users 4096 Dec  2 23:10 train-s02-batch-00[0-2][0-9]\|/tmp3/thsxw_mtr_formal/throughput06_20261206/dry_02/EVAL_CONFIG_DRY\.json)$ | exactly 21
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_241_01.txt | regex ^(11124978405\t/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1\|2915)$ | exactly 3
C16 | line | T5\cl471_wayformer_training\remote\ssh142_log\2595_10.2.15.142\stdout.txt | 82 | contains "783998365 Dec  8 05:07 epoch=040-bbb2dada56e554676.ckpt.replica"
C17 | output | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_139_01.txt | regex ^-rwxrwxrwx 1 thsxw users 783998365 Dec  8 05:07 /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006/epoch=040 | exactly 1
C18 | line | T5\cl1004_mtr_nuplan07_card_feasibility\REPORT_CL1004.md | 30 | contains "15.08 MB/s 的理想纯搬运约 5.65 h；12/01 实际剩余 185.85 GB 用 9.2–12.8 h 估"
C19 | line | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_C_20261129.md | 6 | contains "found the formal Wayformer at PID 1040823 on GPU 1 and the GPU 0 MIG idle"
C20 | line | T5\cl722_mtr_trial_dispatch\phase_c_run.py | 195 | contains "CUDA_VISIBLE_DEVICES=plan['mig_uuid']"
C21 | line | T5\cl722_mtr_trial_dispatch\phase_c_run.py | 205 | contains "torch.set_float32_matmul_precision(cfg.get('float32_matmul_precision', 'medium'))"
C22 | line | T5\cl1004_mtr_nuplan07_card_feasibility\REPORT_CL1004.md | 24 | contains "matmul medium"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\OWNER_RULING_20261207_R3.txt | 3 | contains "MTR 正式评估精度应为 FP32 matmul highest"
C24 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\entry.py | 238 | contains "predict.add_argument('--packing', choices=('formal', 'certificate'), required=True)"
C25 | output | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_133_01.txt | regex ^[0-9]+ .*(mtr_womd06_certificate_middle_20261210/run_middle\.py\|mtr_womd06_certificate_tail_5109_5858_20261210/segment\.py) | exactly 2
C26 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\MTR_NUPLAN07_7B_PREP_AND_CHAIN_20261211.md | 742c6ca107b82cd8256268fe9f8dfb93e283d925fa493bf2a2612f4f0feb3767
C27 | output | T5\cl471_wayformer_training\remote\ssh142_log\2595_10.2.15.142\stdout.txt | regex ^du: cannot access '/home/thsxw/labdrive_home/mtr_formal/nuplan/2026100[78]': No such file or directory$ | exactly 2
C28 | output | T5\cl471_wayformer_training\remote\ssh142_log\2595_10.2.15.142\stdout.txt | regex ^spec (metadrive /home/thsxw/cl464/src/MetaDrive\|scenarionet /home/thsxw/cl464/src/ScenarioNet) | exactly 2
C29 | output | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_133_01.txt | regex ^spec (metadrive\|scenarionet) None$ | exactly 4
C30 | output | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_139_01.txt | regex ^spec (metadrive\|scenarionet) None$ | exactly 2
C31 | output | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_241_01.txt | regex ^spec (metadrive\|scenarionet) None$ | exactly 4
C32 | line | T5\cl1004_mtr_nuplan07_card_feasibility\records\241_binding_stdout.txt | 16 | contains "CPU_IMPORT_NOT_RUN_NUPLAN_ENTRY_ABSENT"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_139_01.txt | 13 | contains "production_s07.py certificate full_inputs production"
C34 | output | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_241_01.txt | regex ^(2231996 .*train_entry\.py --mode resume\|0, NVIDIA GeForce RTX 5090, .*, 10851 MiB, 32607 MiB, 100 %) | exactly 2
C35 | output | T5\cl471_wayformer_training\remote\ssh142_log\2587_10.2.15.142\stdout.txt | regex ^/dev/sdc +5952694763520 4483301457920 1409364779008  77% /tmp3$ | exactly 1
C36 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_133_01.txt | 45 | contains "25946714112 100% /home"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_139_01.txt | 37 | contains "2432758726656  59% /mnt/wd"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_241_01.txt | 55 | contains "1947080032256  76% /home"
C39 | output | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_C_20261129.md | regex ^. MTR . (1\|8) . complete . 23\.9999 . (258\|622) . (10\.75\|25\.92) . | exactly 2
C40 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 366 | contains "Held-out certificate scope decided there."
C41 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\records\probe_x86_133_01.txt | 27 | contains "python 3.10.22"
C42 | line | T5\cl471_wayformer_training\remote\ssh142_log\2595_10.2.15.142\stdout.txt | 68 | contains "python 3.10.12 /home/thsxw/cl464/venv310/bin/python"
```
