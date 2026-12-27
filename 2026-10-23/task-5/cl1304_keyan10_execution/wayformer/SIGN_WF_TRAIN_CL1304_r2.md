# CL1304 · Wayformer WOMD 第一项可办决定与冻结修订底稿 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 01:19 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C004]


## 先办训练侧，保留评估隔离 [C001][C005][C006][C007]

**供签 WF-T 范围**　同意由原 Wayformer WOMD 执行方在 142 的原训练域，针对登记的 100 根和 20261006、07、08 末轮 epoch 150，准备三颗训练自车 S0 一次前向及逐记录误差、位移的私封；同意以此范围接收独审后的具体生产申请。尚无程序及隔离端精确绑定，本签只确定送验边界、是否同意沿用 CL268 私封模式及返回上限，不准访问、试跑或用卡。若原端出示同范围合格旧件，先认旧件并撤掉新算申请。依据 WW27:27–28、42、49–50，WW02:13–16、44–48，D06:555、565–567、599–600。[C005][C008][C007][C001][C009]

**正式操作签位，留空**　须列唯一新根与私封责任人、三颗源与配置及模型摘要、H5 和身份根、代码闭包与同次实载环境、精度、装批、独审记录、盘量、物理设备和准入时点，三颗顺排，拒绝重复及覆盖。只拟请批训练自车的历史、地图、训练自己的有效位与未来 30 帧、三颗权重及训练输入，私封后仅计数、v₀ 分布及文件 SHA 离域。禁止评估和留出、校正表或偏差表生成、打印数值、复开、二次尝试及任何同步读数。该操作尚不可签发。[C001][C006][C007][C005][C010][C011]

- 执行方先比实际三根清单、目标重数、中心实体和 raw_identity 的 SDC，按根和原 H5 稳定序展开。每场景允许 0 或 1，重复停，分别计历史 19/20、未来 30、有交叠及 CV 无效。历史先于未来，仅合格再读训练坐标，身份源跨机缺失先补相同来源的授权，禁按近似计数配对。WW48:26–33 是复用规格，模型改为 WW54 三个不同权重，不继承 AutoBot 的 epoch 或缓存。[C010][C009][C005]
- 可复用 WW56:155–244、348 起的核身份和私写模式，WW57:128–152 的历史和首选、混合误差定义，WW52 的六模式适配。替换加载、目标链接、实际输入及密封接口。e=首选−训练未来、e_mix=混合−训练未来、u=训练未来−CV，三者仅前30帧，ADE 毫米。按 WW48:62–68，数组私有、固定错误码、无敏感栈或原始轨迹回传，未核封存或中断即停。[C012][C013][C014][C010]
- 142 GPU0 MIG 7g.40gb 在 01:19:34 未见计算进程，GPU1 仍有 07。需另签独占与磁盘不冲突。WW11:114 只测过 07 一轮训练 1,665 秒，乘三为 4,995 秒即 1.39 卡时的全轮量级代理，训练自车仅子集，反传、装批和 I/O 不同，不能作上限。程序适配估 1–2 人日，实速、主机争用、私封验收及审批另计。[C015][C016][C005][C001]

## 下一版科学模块的修订提议，无冻结效力 [C008][C006]

当前最直接的缺件是可核的训练数组私封。WW00:32 的计划日期已过。WW02 是 CL1034 后版，WW04:38 继承 CL1036 缺口，WW11:114–115 的执行方检索与 WW40:86–87 把两项交还协调端。WW36–38 的本机后续检索及登记路径中查到训练 v1.0 和 nuPlan 的近名版本，未定位 WOMD 科学 v0.5 确切签字、三颗私封回执、O 生产或 #6 豁免。未覆盖未移交的他端记录，不把未检出等同于从未做过。[C017][C008][C018][C016][C019][C020][C021][C022][C005]

|拟替换 v0.4 行|建议写入的操作与判读|
|---|---|
|5、7、11–14、141|无条件实施，训练逐字采用签字包 §1.3 第 65–68 行。先训练登记、再训练及 P7，AutoBot 已读；如实记录分析冻结时可见信息，不倒签。训练数组先私封，逐项定稿、独立复审、批字节、登记时间戳后方能从原封生成 #12b 和 C-train，最终代码锁表。[C008][C023][C005][C007]|
|31 的 #6|**建议保留**。每个已占非自车槽原对象移出、余项压紧再放末槽，动作身份含原槽，空槽不造样本；原已在末位也保留。与 D/R 分列，并绑定同窗 S0。三颗每颗 148,468，共 445,404。按三次 F 耗时等行率外推共 0.182 卡时，仅算术代理。短批多、初始化、回读或同摆放要求会增时。须先裁定文本和独立生产合同，未写 O，不补零。如明确另签剔除，只撤相应顺序比较并披露信息损失，不能充作零效应。[C006][C018][C024][C019][C009]|
|32–34、44–46、47–55|#7 双向迁移与秩只在成对过门时按原包装，#10 方案 C 双幅保留原赢家，错绑停；#11 保留两 E、L 条件化和分格，不另加 v₀。#12a 按全集 UTF-8 序号，异场景同层近邻池、缩放、反号和旋转分报；#13 逐颗训练十档与场景五折评估分开。[C006][C007]|
|68–71、82–96|主 W4=N6−C-eval，关键 W2=S(F0)−N6，W1 同支持相加，W3=C-train−S0。按场景等权先同场平均过门种子，边际 95%。Δ_W 取通过种子场景均值的均值×1%，m_mm 只作三档计数，07 优先否则最小过门号，边界进中档。两颗披露，一颗不合并，零颗不判；按原状态与辅助句，禁从噪声改主结果。[C006][C007]|
|预测表及辅助句|25 行逐行保留 AutoBot 原方向作为对照，建议只把冻结时仍未见结果且预先明定的项目列为 Wayformer 预测，已见资料明列，不能反向挑选。投影与符号、FDE、S 的行号需明列适用性，minADE6、首选 FDE、minFDE6 按签字包属未登记描述。两句英文及全表逐字稿须在独审前入冻结件。[C008][C006][C024][C005]|
|142–147|主读只含无噪声各项，保留策略修正臂。建议后两次分别 N1/N1b 0.1 与 N2 0.01/0.1，及 N1/N1b 0.3/1/3，三颗共30套。每次用到的 P/T/U/K、R/V、构造与封存核齐，各次独立授权。三段方法、句子和必要跨次最小留存先锁，首次结果不得改后两段。CL1018 只解开先后，具体分组待写入本模型。[C025][C008][C024][C006][C026]|

## 读者接入 [C024][C006]

主账按 WW05:13–17 的窗及物理键顺序，绑定 36 列、S0、原生六路、训练表、支持与折、两套序号。批预测只用于决策时合法列。按 WW06:143–147 修订 CL306/308，原读者线接正式适配、替身端到端、正对照、独立算法复算与错误停止。未找到本模型整链验收。三颗回执、代码冻结与授权齐后，同颗进程内先判资格再算读数，跨颗只出许可标量，失败停报。实施估计模块与 O 方案 2–3 人日，读者 3–5 人日可并行，独审及签前对账 1–2 人日，理想关键路径 4–7 个工作日，另加生产、等待、CPU 与验收，无法承诺日历日。[C024][C006][C008][C001]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

AA00 [C001]　H91 [C002]　H92 [C003]　AA05 [C004]　WW27 [C005]　WW06 [C006]　D06 [C007]　WW02 [C008]　WW54 [C009]　WW48 [C010]　WW47 [C011]　WW56 [C012]　WW57 [C013]　WW52 [C014]　SS27 [C015]　WW11 [C016]　WW00 [C017]　WW04 [C018]　WW40 [C019]　WW36 [C020]　WW37 [C021]　WW38 [C022]　WW28 [C023]　WW05 [C024]　WW29 [C025]　D03 [C026]

```claims
C001 | sha | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | c1f7ee07c66cd4b597ce2235e91a1acd01cb8334a6d58d97e2baf4511af026c3
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1304_keyan10_execution\REGISTER_CL1304.tsv | f7d6950ccdedc9b3584db2d0e480900b40c46009444c94921f68a35daa687795
C005 | sha | T5\cl141_timestamp_repo\repo\push_cl992_2026-12-08_wayformer_womd_v1_0\registration\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a
C006 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e
C007 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C008 | sha | T5\cl1034_wfwomd_module_v0_4_freeze_start\FREEZE_START_CL1034_WFWOMD_MODULE_V0_4_r2.md | 3cd7d7d712387b7e7ff312cbbb50936670dba086d4ed40106610afae7168ca79
C009 | sha | T5\cl1304_keyan10_execution\wayformer\PAIRS.tsv | f215498d8da33034b4658d10564ba3f257506b4bb18d8135e258242d9da1ba82
C010 | sha | T5\cl268_womd_training_ego_bias\SPEC_CL268_v1_1.md | c887c1f8ce6ae3a358327af82cf5fadf2a7a887e1ac3a6bc3948ad8d28c7f3cc
C011 | sha | T5\cl1278_cross_environment_review\GATE_CL1278_ENVIRONMENT.md | 922df640e674c1495c1906afcea2d6a386b5b3ea741b9618229b1ebb4aadaac0
C012 | sha | T5\cl268_womd_training_ego_bias\code\cl268_train_womd.py | 4056a9fd642b21e859f50723cd73364068d36a92720f36e451c4dd2116ada6b7
C013 | sha | T5\cl254_training_split_bias\code\cl254_core.py | e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0
C014 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C015 | sha | T5\cl1304_keyan10_execution\work\obs142full.txt | f8388f96d2f116588010635ab1c9474c24ab91cfb1b5e61bbc9caab144a27e78
C016 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 73fb0ab30c216f1d025804b34d926dad26f71957841383b7a23187623ff441cd
C017 | sha | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 35d7e357d0a7239689e0838ee5ecfb80b34691f780f26e99bd196fe51e07ea0e
C018 | sha | T5\cl1036_gate_cl1027_k31_reader_pc\GATE_CL1036_CL1027_READER_AND_SUPPLEMENT_01_r3.md | 69614c1a5fb013d940930a4ec4fccf0eade32a41277cda345dd4767dfbfe113f
C019 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\RELEASE_CL1058_WFWOMD_S07_MAIN_FIRST_r4.md | 50c609c990be52eeecd36658c183a951d1a4cb37b72e0d02ddf9a7d941229485
C020 | sha | T5\cl1304_keyan10_execution\work\trace4.py | 89cea9e6c0f03ccdead56a11af064fa72ccc021ac4175ed63f1a38eb70f2dd63
C021 | sha | T5\cl1304_keyan10_execution\work\TRACE.tsv | b28a44714a3b37c82a7b5ef28daeea7f049922c7c9ae270df5cfc340107631da
C022 | sha | T5\cl1304_keyan10_execution\work\registered.txt | a32de2d872be97bde6903f893395e75a65fbdadeb20c866ee035f9ecf2f1e7a7
C023 | sha | T5\cl141_timestamp_repo\repo\push_cl992_2026-12-08_wayformer_womd_v1_0\signed\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 1ade79da6afde119f66dad306c8e112977e8009f6744ff08813df966c4714d69
C024 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C025 | sha | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4
C026 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
```
