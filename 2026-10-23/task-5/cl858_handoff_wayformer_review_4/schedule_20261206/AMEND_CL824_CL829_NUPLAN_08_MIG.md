# CL824 决定二与 CL829 第2节第8条修订：nuPlan 07整卡、08 MIG
Tier 1 - 错排设备会占用 Wayformer 的卡期；错误的短段结论可由保存的输入、状态与比较记录复核。本件不启动正式训练。
Action: approve cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/s1/check_attention_s1_real.py
Kind: supplement

写于 2026-12-06 16:19。收件为 CL829 nuPlan 原执行会话；由负责人转发本件及相邻 PASS 回执。适用 CL635、纪律v4、提交工具v6；research-core 当前摘要见文末。转发即授权本件的配置准备和有人接管的有限 MIG 验收，不授权07/08长训练；其种子启动材料沿用既有最终启动程序。[C01][C02][C06][N01]

## 1 生效条文

负责人裁定：“MTR nuPlan 08 允许在 142 GPU0 的 MIG 7g.40gb 上训练（排在 MIG 上那颗 Wayformer WOMD 训完之后，约 12-13 起），07 仍在 GPU1；三颗的评估前向仍在同一卡型、同一软件栈上做；论文附录逐颗写训练卡型（含分区）。”[C01][N02]

自收到起，本件替代 CL824 r2 决定二及其卡型定义适用方式、CL829 r2 第2节第8条中与下表冲突的 nuPlan 安排。也替代 CL824 WOMD改道记录中“nuPlan三颗全在GPU1”和“同数据集一律不混卡型”的相应部分；WOMD的5090安排不变。旧件保留，不改其原字节。[C03][C04][C05][N01]

| 项目 | 现行替换条文 |
|---|---|
| nuPlan 06 | 保留指定整卡GPU1运行及其尝试谱系，不迁卡、不重训。 |
| nuPlan 07 | 142 GPU1整卡A100；必须等 S2 分配到 GPU1 的最后一颗 Wayformer WOMD 正常结束并交卡。06结束到WOMD可以开始之间的空档，不插入MTR07。 |
| nuPlan 08 | 142 GPU0的MIG 7g.40gb [N02]；必须等S2安排在该MIG上的最后一颗Wayformer WOMD结束并交卡，随后先做本件MIG验收，再进入08自己的正式启动程序。若S2将额外一颗WOMD也分给该实例，同样等该实例上最后一颗，不抢先。 |
| MIG顺序 | Wayformer nuPlan08证书及审计/比较/access_check → CL807 07/08 GPU段 → S2分配给MIG的WOMD工作 → MTR MIG验收 → MTR nuPlan08。不得提前借用前面任何空档做本件验收。 |
| 同数据集训练卡型 | 本次明确允许nuPlan的06/07使用整卡、08使用MIG的指定组合，属于训练硬件条款例外。不是任意迁卡许可；每颗开训后保持该颗设备类别，正式原核、样本、种子、次序、微批64、累积4、40轮与其他科学配方不变。 |
| 评估前向 | nuPlan三颗仍用同一卡型、同一软件栈；不能因为训练08用MIG就各随训练卡评估。首颗吞吐测量用GPU1，后续评估配置据此保持一致，若另定共同评估卡型由既有评估安排明确。 |
| 论文披露 | 按颗写训练GPU型号及分区、运行身份、软件栈与精度。删除“nuPlan三颗完全相同训练硬件”的旧表述；跨种子差异包含这次已披露的分区差别，不能当作纯种子效应的分离估计。 |

S2的种子分配和设备先后规则以其定稿为准；本件不把约12-13写成开训时刻，也不改Wayformer的次序。[C02][N01]

07/08配置从各自LANDED稿和存储补充06接续：142本地二十根训练输入、各自冻结次序/意图点、lab drive逐轮副本保持。07绑定GPU1，08绑定现场实际MIG UUID、父卡及PCI关系，不能把整卡UUID替换成猜测的MIG UUID。分别补齐运行身份、应用/配置摘要和检查点归档字段，提前准备各自WALK/EVIDENCE，长训练不从06单种子放行推导。[C06][N01]

## 2 MIG验收：只复用原有科学项目

目的：把原有参考反向、独立启动和恢复性质落实到实际MIG分区，不追求整卡与MIG训练结果逐位一致。原核仍是正式训练核；参考反向只用于既有比较。旧整卡验收、双精度语义小例、数据与次序核对继续计入其原范围，环境相同的CPU项不重跑。[C07][C08][N01]

复用既有 nuplan_142_short_20261202_a 的工具、比较器及512条固定顺序验收前缀；沿用验收种子20261006，正式08仍使用自己的冻结种子/次序。按以下原有项目完成实际MIG覆盖，不新增压力批、随机形状、故障矩阵或更严阈值。[C07][N01]

1. S6随模型构造核实际注意力v2与既有环境字节；记录实际MIG身份、显存峰值和负载。S1在首个完整微批64上按已定最小判据比较，原双精度小例直接引用；不扩大输入或收紧预算。[C08][C09][N01]
2. S2复用同微批、同状态的五次原核反向归因。记录实际首个分歧；不要求必须复现旧报告的节点号或分歧量，不将“这次未见分歧”误作失败。[C07][N01]
3. 参考A/B各两个短轮，每轮512例、八微批；初态、次序、未舍入损失及两轮checkpoint模型/优化器/调度器/RNG状态逐位比较。C从A第一短轮已发布checkpoint恢复，比较其第二轮八微批和最终状态。只要求MIG内的同环境比较一致，不比较整卡和MIG权重是否逐位一致。[C07][N01]
4. 原核A/B各同样两个短轮，直接从已产端点取S5参数距离；非严格配对臂沿原两短轮配置取计时。S5和速度均为描述，不造数值过线标准。S4留在评估前向，不在训练验收添加评估数据。[C07][N01]

通过性质为原S1预算、参考A/B和C的逐位一致及既有身份/样本顺序一致；实际违反这些性质就保留具体输入和差异，不改判据后称通过。原核差异与S5大小本来就是描述。普通装配/路径错误由执行方在上述范围内修复，保留首次记录；不用新的候选审批轮替代工程修复。[C07][C08][C20][N01]

### 所需时间与窗口

旧整卡八次GPU调用的保存记录合计2637秒，即43分57秒，分别含加载及原轮间回执；由同目录SSH请求中的原1200秒有限调用选出，来源和起止详见 TIMING_BASIS.json。它不是MIG实测。[C10]

预排60–90分钟给本次MIG验收，另可留至两小时的交接弹性；依据是原八调用约44分钟，再计目标分区加载、既有比较和NAS归档。这是资源估计，不是新的验收通过线或超时护栏；沿用原调用预算，实际归档等待与GPU计算分开报告。尚无本次MIG全套实测，不能承诺准确结束时刻。[C10][N01]

具体窗口只能在S2最后一个MIG WOMD交卡后、MTR08之前。验收完成立即交付，审查方据其实际结果接08已有最终启动程序；不借等待报告占着GPU进程。[C02][N01]

## 3 执行与交付

源工具为已交付run.py、S1工具、同目录S2与segment/resume入口；run.py当前含GPU1的准入和旧目标根，不能原样发送。允许在新任务子目录做MIG设备、任务路径、应用/配置摘要及NAS归档的必要适配，先保存实际派生脚本、参数、摘要与差异，再在上述窗口直接完成短段；不更改算子、比较含义或训练配方。无需另交工程候选等待。MIG验收数据与输出不得写进正式08的运行根。[C09][C11][N01]

PC交付根：T5/cl829_mtr_formal_training_entry/exec/nuplan_mig08_acceptance_20261206。142验收根：/tmp3/thsxw_mtr_formal/mig08_acceptance_20261206；NAS副本根：/home/thsxw/labdrive_home/mtr_formal/nuplan/mig08_acceptance_20261206。源码与私有运行时也放验收根；授权该任务自有运行时IPC、CUDA设备正常使用和临时缓存，复用已批准环境，不碰其他任务进程、驱动设置或系统路径。正式训练输入只读。[N01]

第0步核本件相邻PASS及确切摘要、S2和已有记录是否矛盾；首条现场命令为nvidia-smi，按当场交卡记录绑定目标，不能依据日期自行占卡。交付一份合并报告：脚本/config差异与摘要、实际设备/输入/时间、原始比较、峰值显存、计算与归档耗时、07/08正式配置准备及未闭合字段。性质计划使用上节原有项目，预先保存；不要求另写新测试套件。训练启动仍各自放行。[C12][C20][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl824_mtr_4090_determinism_and_hardware
READ | pc | T5\cl992_wayformer_womd_training_package
READ | pc | T5\cl471_wayformer_training\remote
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log
RUN | 142 | T5\cl829_mtr_formal_training_entry\exec\records\nuplan_142_short_20261202_a\s1\check_attention_s1_real.py
READ | 142 | /tmp3/thsxw_mtr_formal
READ | 142 | /home/thsxw/cl464/venv310
READ | 142 | /tmp3/thsxw_cl722_mtr_trial_20261128
WRITE | 142 | /tmp3/thsxw_mtr_formal/mig08_acceptance_20261206
WRITE | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan/mig08_acceptance_20261206
```

系统共享库只读、连接方式沿既有142包装器。阅读闭合：本轮原话、S2、CL824/CL829硬件条款、储存补充、旧短段交付/比较与起止记录、S1最小判据及目标runner。未读取新MIG状态或评估标签。本件不声称MIG验收已经完成。[N01]

```claims
C01 | ruling | cl858_handoff_wayformer_review_4/schedule_20261206/OWNER_MESSAGE.txt | 2 | contains "MTR nuPlan 08 允许在 142 GPU0 的 MIG 7g.40gb 上训练（排在 MIG 上那颗 Wayformer WOMD 训完之后，约 12-13 起），07 仍在 GPU1；三颗的评估前向仍在同一卡型、同一软件栈上做；论文附录逐颗写训练卡型（含分区）。"
C02 | sha | cl992_wayformer_womd_training_package/S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 2479fc899a7a381f9a5c05dc2d7612571c7afbccce33b7c6b6b3c9c5c8fe644f
C03 | sha | cl824_mtr_4090_determinism_and_hardware/DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 499bdc0515d07922206719ae98b7fc9ddd2a4acf32831b0d3f3b5c01f2071d46
C04 | sha | cl829_mtr_formal_training_entry/DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C05 | sha | cl824_mtr_4090_determinism_and_hardware/CHANGE_CL824_WOMD_HOST_241.md | 95350777ec27b4629f8b9daee52dfed077fe9ca8d4f573cf0612241b1b663bc8
C06 | sha | cl829_mtr_formal_training_entry/SUPPLEMENT_06_CL829_NUPLAN_07_08_STORAGE.md | d594969ab61a7a63cc7d16840d2686106334632a85608b7319c589b93ea7e630
C07 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/GATE_CL829_NUPLAN_142_SHORT.md | 236e9a8fd3fdf289e8ceca0201a8b8b01038d0003bf8b0f40b8580f852218685
C08 | sha | cl858_handoff_wayformer_review_4/s1_review/SUPPLEMENT_CL829_S1_MINIMAL_FINAL.md | 1f33e645dd174ebed3a61c1f61c3c52bd299d494a4f3986cfad94e9bf715d04f
C09 | exec | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/s1/check_attention_s1_real.py | 78952aff544537aaaba0534492c6c9cd95a22fa01a246c04634fc84532cbdefc
C10 | sha | cl858_handoff_wayformer_review_4/schedule_20261206/TIMING_BASIS.json | 6e60bf921d872ad1f0b471ae7db83301d88b16eea85cf5a1e16589677f508c49
C11 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/run.py | e5cc654eb4204b5f9c5ef1b70ad819ae00988c5d786df381f6e73f19eeabe392
C12 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C20 | plan | MIG.existing-S1-reference-AB-and-resume-properties
N02 | nonvalue | .40 | MIG设备规格7g.40gb的名称，不是小数测量值。
N01 | nocode | 本件落实已给裁定及验收/准备工作要求，不声称派生脚本已运行或新设备已通过；research-core摘要2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2。
```
