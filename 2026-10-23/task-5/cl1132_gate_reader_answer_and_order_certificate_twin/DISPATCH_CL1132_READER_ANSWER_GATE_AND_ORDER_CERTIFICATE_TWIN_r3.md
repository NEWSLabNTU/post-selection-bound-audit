# 把关并派发 CL1132：读取线的合并答复接受；顺序对照的证书孪生账本三颗都先算出来（不读标签），归不归双算由负责人在读取放行件上签

Tier 1 - 判错的代价：证书孪生白算几个卡时，或者相反，读完标签才发现该有而没有，那时只能少报或另开一次没有登记的访问；恢复途径：本件的运行不读标签，可重算，算了不用也不损失读数 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-13 23:17，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
两个收件会话 [N01]：
- 甲节：做 CL1124 甲节的会话（MTR WOMD 执行）[C01]。
- 乙节：交付本件所把关答复的会话（读取线）[C02]。

本件是 r3，取代同目录不带后缀的那一份和 r2（两份都被提交门拒绝，都是标注问题：验收计划那一句缺计划标签，r2 的这句说明自己又用了门不认的措辞）。只补标签和改这句说明，内容未变，两份被拒的回执留着 [N01]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C03]

转发即可执行，发出即为对甲节运行的批准 [N01]。本件不含读真值、打分、往 241 传输、停别人进程的授权 [N01]。

## 0 把关结果

读取线的合并答复过了提交门，摘要与回执相符 [C02][C04]。它的结论是三选一里的“原文没有写到” [C02]。我对照三份原文逐处核了它引的行，都对得上 [N01]：

| 它说的 | 原文 | 我核的结果 |
|---|---|---|
| 顺序对照每颗必须报，在签字 B 的范围里 | 附录 W [C05][C06][C07] | 成立 |
| 双算范围按主自车账本的读数列举，噪声与非自车的单独账本在外 | 附录 W [C08] | 成立 |
| 装批条款连同 5A 节的范围带到 WOMD，没有新增对顺序对照的归类 | MTR 设计页第 10 节 [C09][C10] | 成立 |
| 5A 节正面写“由主自车账本的分数算出的登记读数”，反面点名两类单独账本，没有第三类 | 修订 03 [C11][C12] | 成立 |

所以“原文没有写到”是对的：顺序对照要自己的前向，现有主分片里没有它，原文既没把它列进双算，也没把它列进豁免 [C02][C11][N01]。读取线收回“直接补证书”的先前建议并交我判断，做法得当 [C02]。

答复里另外三问（CL1123 乙节）我照收 [C02][N01]：适配件可以只读主分片，但还不能单独完成一次正式主读取；同时支持合并与分读，估一到四人日，未实测；访问记录合并是每颗一条、分读是每颗两条，方式写进放行件由负责人签。更新后的输入清单与 K31 进度说明也收到，都是 PC 合成阶段，不当作真实输入阶段的结果 [C13][C14][N01]。

## 1 我的决定，和要负责人签的那一条

**现在就把三颗的顺序对照证书孪生算出来** [N01]。理由在次序上：证书的分数要在按颗的那一次访问里、紧跟正式分数之后算 [C15]；读完再想补，就要为证书另开标签访问，原文写明那需要负责人裁定 [C16]。前向不读标签，卡是 MTR 这条线本来占着的；先算出来，两种归类都还走得通，不算就只剩一种 [N01]。

**归不归双算，我不替负责人定**：这是已签登记的范围问题 [N01]。它不挡现在的运行，随 MTR WOMD 读取放行件一起签 [N01]。我给负责人的建议如下 [N01]：

1. 我的决定与做法：顺序对照按双算处理。正式账本的值是登记读数，证书的值是同一支持上的配对敏感性，选择与支持固定取自正式一侧，不重拟合 [C17][C18]。论文与披露里写明“登记没有给它归类，我们按主账本的标准做了双算” [N01]。
2. 理由：它的目标是自车，用的是同一个模型与同一套打分，和点名豁免的两类（扰动输入的噪声臂、目标与动作全不同的非自车）不是一回事 [C12][N01]；附录 W 的覆盖清单里有 descriptive 一类，顺序对照是描述性读数 [C08][N01]。这是我的理解，不是原文 [N01]。
3. 风险与什么会改变我的看法：多一本账，读取线多接一个键；证书一侧失败不影响正式结果 [C19]。如果负责人认为它属于“单独账本”，那就照豁免处理，证书孪生留着不读，披露里写明没有双算 [N01]。
4. 不选的另一种：现在就比照“单独账本不在双算内”而不算证书。它省几个卡时，但读完标签后无法补救，所以不选 [C16][N01]。

## 2 甲节（MTR WOMD）：三颗顺序对照的证书孪生，不读标签

允许用子代理和工作流；代理的结论要由保存下来的脚本重新推出才能写进交付，交付附代理工具调用的范围记录 [N01]。

| 性质 | 保护什么 | 必须失败的情形 [C20] |
|---|---|---|
| Q-1 动作的键（窗口、槽位、原对象）与该颗按 CL1124 做的顺序对照正式账本逐一相同，无缺无重 [C01] | 配对比较比的是同一批动作 [C17] | 少一个键 [N01]；多一个键 [N01] |
| Q-2 每次模型调用只含一个动作，不与别的动作同批 [C09] | 证书账本的含义 [C09] | 两个动作进了同一批 [N01] |
| Q-3 检查点、代码、配置、输入名单与该颗已有的主证书账本相同 [N01] | 与主证书、与正式顺序账本可比 [N01] | 换了检查点 [N01]；换了输入名单 [N01] |
| Q-4 存储的字段与主证书分片相同：64 条原始查询的轨迹与概率、实际保留的六个编号与次序 [C21] | 读取线用同一套取数 [N01] | 少存一个字段 [N01] |
| Q-5 该颗的正式顺序账本先算完并读回通过，再算它的证书孪生；两本各有自己的回执 [C15] | 正式先于证书的次序 [C15] | 证书孪生没有回执 [N01]；正式顺序账本未读回就开算 [N01] |

- 末槽动作算不算、有多少，证书孪生与你在 CL1124 验收计划里为正式顺序账本定下的做法相同，不另定 [C01][N01]。
- 你写验收计划：每条性质一行，检查脚本的路径与 SHA-256、判据及其出处、一个必须通过和一个必须失败的例子 [C20]；计划的摘要在第一次运行之前记下 [N01]。
- **先后：** 排在正幅噪声队列之后，每颗排在自己的正式顺序账本之后；与 CL1123 零幅各臂之间的次序你定；不打断现有队列 [C22][N01]。
- **开算前报一个用时估计**，按你已有证书运行实测的单动作速度推，写明依据；每颗的前向数是你自己数过的那个数 [C23]。报完接着做，不用等我回 [N01]。
- **写之前先看磁盘**，不够就停下报我，不删东西腾地方 [N01]。落点见访问块，目录名是我指定的新名字，已有同名目录就停下报我 [N01]。算完照主证书的做法读回，并在 NAS 留一份核对回执 [N01]。
- 你那边读到的登记原文与上表有出入时，以原文为准，停下把出处报我 [N01]。

**停下来报的** [N01]：性质检查不过；要碰访问块之外的路径、标签或真值。连接、路径、工具、脚本、调度的毛病是工程问题，自己修了接着做，逐次列出 [N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪些地方。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C24]。

**交付：** 每颗的动作数、位置、大小、四件摘要与读回结果，验收计划，claims 块，过 commit_gate；可以与 CL1124 甲节的交付合成一份 [N01]。交付后停下 [N01]。

## 3 乙节（读取线）

1. 合并答复接受，见第 0 节 [C02]。
2. 输入清单里顺序对照那一项请加上证书孪生：与正式顺序账本同键，接法照主证书（正式先签收，选择与支持取自正式一侧，不重拟合）[C13][C17][N01]。现在只改清单，不动代码；代码随真实输入阶段的派发一起做 [N01]。
3. 证书孪生读不读进那一次访问，以负责人在放行件上的签字为准；程序两种都要走得通：有签字就读，没有就跳过并在回执里写明未读 [N01]。
4. K31 进度说明收到 [C14]。真实解码与 241 CPU 用时留到真实输入阶段，那一份派发我还欠着 [N01]。

## 4 我读了什么，没读什么

- 读了：合并答复全文与回执末段；附录 W 被引各处；MTR 设计页第 10 节全文；修订 03 的 5A 节全文；修订 03 的两份裁定记录（其中没有对顺序对照的归类）；更新后的输入清单与 K31 进度说明的正文 [C02][C04][C13][C14][C25][N01]。
- 没读：答复所引的适配程序与检查程序；CL1018 裁定记录本轮没有重开；读取线的工具底单 [N01]。所以答复里关于程序行为的各句我照收而未核，它们不进入本件的决定 [N01]。
- 用时没有估：我手里没有实测的单动作速度，所以请执行方按实测报 [N01]。

```access
READ   | pc  | T5\cl1132_gate_reader_answer_and_order_certificate_twin
READ   | pc  | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch
READ   | pc  | T5\cl1123_dispatch_mtr_womd_zero_arms_v_r_k
READ   | pc  | T5\cl829_mtr_formal_training_entry
READ   | pc  | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep
READ   | pc  | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md
READ   | pc  | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\cl1132_ordercert\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206
READ   | 139 | /var/tmp/thsxw_mtr_womd07_139_20261210
READ   | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212
READ   | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_order_20261214
READ   | 139 | /mnt/wd/thsxw/thsxw_mtr_womd07_139_order_20261214
READ   | 139 | /mnt/wd/thsxw/thsxw_mtr_womd08_139_order_20261214
READ   | 133 | /var/tmp/thsxw_mtr_womd08_133_20261212
READ   | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_ordercert_20261214/*
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_ordercert_20261214/*
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_ordercert_20261214/*
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_ordercert_20261214/*
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd07_139_ordercert_20261214/*
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd08_139_ordercert_20261214/*
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h
WRITE  | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1132_answer\*
FORBID | 142 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md | e62b1c882cf96021f816c4b3c93c1b052aef2b381f952457f1502e730800ff6c
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\ANSWER_CL1123_CL1124_B_CL1131.md | 70ea1954163190c212cb1d63ad68cd589e6bdef915d7ddc3e8fde2574c7e21d4
C03 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\CLAIMS_ANSWER_CL1123_CL1124_B_CL1131.txt | 87335f37ba3e1d527d739d3dfc7e512599a9c467f6604a8d33b51b843d488a88
C05 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 265 | contains "This is the WOMD order comparison"
C06 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 279 | contains "order controls"
C07 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 399 | contains "own order comparison"
C08 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 266 | contains "Noise and non-ego separate ledgers remain outside dual scoring"
C09 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 283 | contains "single-sample certificate ledger"
C10 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 302 | contains "these clauses carry over when that registration is written"
C11 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 60 | contains "computed from the scores of the main development ego ledger"
C12 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 60 | contains "It does not cover readings that rest on separate ledgers"
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\M6_MTR_INPUTS_r2.md | 51f80c8395c69ecf45265ece64b395e8c85946b85572bf1ab42c20bc45427243
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\PROGRESS_CL1125_K31_PC.md | b5a1f940f27b731846f2418ffaf14b4d0d8b57ed8cec52b8054a1e1e72cece8c
C15 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "formal primitives precede certificate primitives with separate receipts in the same later-released per-seed process/access"
C16 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "no further label access is made for the certificate ledger without the owner's ruling"
C17 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 61 | contains "The result is a paired sensitivity of the registered reading on the formal support"
C18 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 64 | contains "The formal ledger remains the registered reading in every analysis and in every selection"
C19 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "A certificate-side failure never blocks the formal receipt."
C20 | plan | CL1132.Q-1:Q-5
C21 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 263 | contains "Store 64 raw-query trajectories/probabilities and the actual six NMS-returned IDs/order per forward"
C22 | sha | T5\cl1123_dispatch_mtr_womd_zero_arms_v_r_k\DISPATCH_CL1123_MTR_WOMD_ZERO_ARMS_V_R_K_r3.md | adcd14c2fea31f726d7403788d1ac932c4407e510456b43f82394c43b341c04d
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 49 | contains "an order ledger would need 148468 forwards per seed"
C24 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C25 | sha | T5\cl779_wayformer_amendment_03_packing\RULINGS_2026-11-30_0028_amendment03_5A.md | 6ec48473e99657db8c6636fc6c89e35e869fb593d3430d558fa382a2951e7206
N01 | nocode | 统筹的核对结果、决定、建议、要求、范围、约束与阅读说明
```
