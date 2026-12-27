# CL1284 | MTR WOMD 06 事前判定、正式批启动与单行接续 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 17:46 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 已核进展和边界 [C01][C42]

241 GPU0 于 12/15 17:15:42 台北时间进入 06 最高精度正式批 F。#9445 第 5904–5905 行前置比对 40 项和 5,858 个输入，Python 3.10.22、Torch 2.11.0+cu128、CUDA 12.8、cuDNN 91900、NumPy 2.2.6。#9446 第 3–14 行两次空闲 32,131 MiB，物理 UUID GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f。原 GPU0、原输入、原终态和原构建核对见 C03、C05、C06、C11、C14–17，保留原 S4b，改最高精度时两个 TF32 均关，确保确定性开启、benchmark 关闭 [C01][C02][C03][C04][C05][C06][C11][C13][C14][C15][C16][C17][C21][C22][C23][C24][C25]。

首点 #9448 第 7–8 行，17:16:05 为 1/5,858 窗、931/3,150,786 动作。#9454 第 6 行的 17:43 点为 1,100 窗、650,712 动作。首点后约 402 动作/秒，按余量线性推约 19:27 写完，再做原回读。样本 F 每动作 2.552292 ms，乘全量约 2.23 卡时，回读和竞争另计。上述均为推算，不作终态 [C18][C20][C25][C26][C27][C28][C49]。

## 32 窗按事前规则判定 [C11][C19][C20]

C11 第 5 行 16:48，先于 C20 第 4 行 16:53:55 启动，17:07:19 结束，退出 0。06 中 F 与旧 C 同出 241 的前 718 窗是抽样框，固定种子 2026121506 抽 32 窗，共 21,357 动作。每窗一票。只有 medium 有事件 32，只有 highest 有事件 0，W 下降，五个计数均未增加。按原规则选 B，符号尾 2 的负 32 次方仅在假设方向等概率且独立时作概率解释。抽样支持测得的摆放稳定性改善，不判预测准确度，也不覆盖原 C 的 133 部分 [C01][C07][C11][C19][C20][C48][C50][C52][C53]。

**1,244 和 7,352 都是同为 medium，正式批 F 对单行动作 C 的差。** C07:154–177、203–205 与 C19:2–5。计数均按前 30 帧最大单坐标差严格超过 1 mm 的动作数，按各自概率首选、实际六路对应位置、全部 64 路相同编号分别比较 [C07][C19][C20][C50][C51][C52]。

|比较|首选|六路按位|64 路|首选编号变|六路次序向量变|六路集合变|同窗最大首选帧均移动的窗均值 mm|据|
|---|---:|---:|---:|---:|---:|---:|---:|---|
|medium F 与 C|1,244|7,352|21,357|6|88|31|16.772206|[C19]|
|highest F 与 C|0|0|4|0|0|0|0.002434|[C19]|
|F 改精度|11,646|21,348|21,357|11|609|185|18.899949|[C19]|
|C 改精度|11,248|21,347|21,357|5|592|174|17.177295|[C19]|

两种精度 F 与 C 的首选帧均欧氏距离，动作等权依次为 0.250626 与 0.001012 mm。不能拿动作均值代替上表窗均值。效应尚无获准读数 [C01][C07][C19][C42][C52]。

### 四个超线动作的信息分辨率 [C07][C19][C48]

|零基窗|超线数|全 64 峰值 mm|首选峰值 mm|六路按位峰值 mm|原回执行|
|---:|---:|---:|---:|---:|---|
|214|1|1.653671|0.020981|0.024796|59 [C48]|
|326|1|70.343018|0.045776|0.068665|124 [C48]|
|654|2|2.498150|0.007153|0.060558|69 [C48]|

原输出只记每窗最大值与超线数，未记这四个动作的键，654 的另一峰也不能反解。最高精度两个摆放的首选与六路序列逐动作相同，故四个超 1 mm 的位置均在二者之外，首选与保留六路连 0.1 mm 都未超。此事实不消除登记的 64 路超线。全量 C 同步记录零基动作序号、动作三元组、查询、帧、轴及偏移，与原 32 窗的完整汇总逐项核对，若不一致就分开报，不倒填旧记录 [C01][C07][C19][C41][C42][C48][C52][C60]。

## C 的用途与条件 [C09][C42][C43][C44]

签署 B 第 8 行指向 C09 版本 291d9d0d…，附录 W 第 263、266–267 行把独立单动作账 C 纳入论文敏感性读数。主账为 F。后续获准时同次读数先 F 后 C，各留回执，C 沿用 F 的支持集和选择，不重拟合，不给噪声与非自车另账套双读数。存储、全 64 坐标和调查规定见 C41:293–298。当前仅算无标签预测，不申请 T1，不纳入暂缓的 1,358 窗，CL1245 继续暂停 [C01][C09][C11][C41][C42][C43][C44]。

单行定义为同窗原序，每个动作单独一次，不拼行。C55:78–93 的下游调用 C54 的 stream，#9450 只读原 06 证书第一片通过，931 动作，实际批长集合为 1。NPZ 含一维 uint8 的 side_json 及 C56:137–146 全部 11 列。新片读者 C59 与 C54 摘要相同，第一窗先过同一 read_shard 及字段、键、身份检查才推进。完整账按原格式保留，另做原 readback [C03][C09][C41][C42][C44][C45][C46][C54][C55][C56][C57][C58][C59][C60]。

17:35:10 #9452 独占挂入，五文件逐一通过。#9453、#9454 均为 WAIT_F。仅 F 原回读、退出 0、身份和四摘要全部相符，复核部署依赖及同卡空闲后才接 C。C 以窗为提交点，单写锁内子进程信号中断由服务器自动接续，复核已提交窗且不重做前向，未提交窗从该窗起算。校验异常停，整机掉电或等待器本身消失不等同于子进程中断。按本机样本 33.056584 ms × 3,150,786 约 28.93 卡时，另加校验、输入输出和等待。若 12/15 20:00 起，仅按计算量约 12/17 00:56 完成。届时以 5,858 窗实测三组计数同上表并列 [C20][C42][C44][C45][C46][C47][C49][C60][C61][C62][C63][N01]。

## 07、08 仅交计划，不排执行 [C01][C42]

两颗原正式账均用 139 GPU0，原脚本 C29:8–15、C30:17–30，身份见 C32–33。原机快照 17:18:05，RTX 5090，UUID GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6，驱动 580.105.08，余 32,109 MiB，未见计算进程。两账各约 55 GB，原根余约 80.46 GB，不足同时新放两套。若获批，拟用 139 的 /mnt/wd/thsxw 新根，所在卷余约 1.81 TB，不覆盖。真实最早时刻为负责人另批、依赖与同构建复核完成且 GPU0 仍空闲时 [C01][C29][C30][C32][C33][C35][C36][C37][C38][C39][C40][C42][N01]。

C31 第 10–11、22–23、34–35 行，耗时为最高精度各自 34 窗的每动作毫秒 × 3,150,786 ÷ 3,600,000。07 F 4.4643 ms 约 3.91 小时，C 30.7636 ms 约 26.92 小时。08 F 2.8837 ms 约 2.52 小时，C 30.7336 ms 约 26.90 小时。合并样本交叉参照每颗约 3.46 与 26.92 小时。建议先把两颗 F 依次完成，再排 07 C、08 C，逐颗需 F 回读先过。以可启动时刻 t 为零，计算量下限式排程的各项起点为 t、t+3.91、t+6.43、t+33.36 小时，合计约 60.25 卡时，加预核、回读和等待。窗组成差会改变速度，并非承诺 [C01][C31][C34][C42][N01]。

SUPERSEDED-OK womd_production_s06.py 是 C05 C06 的原推理来源，nvme_resume 为另一次续训 [C03][C05][C06]。
SUPERSEDED-OK ssh_log.py 是本轮 241 记录通道，cl447_s15 不适用 [C08][C23][C24]。

```claims
C01 | sha | T5\cl1284_mtr06_highest_full\OWNER_CL1284.txt | f9395f6a659d5db8835dfedf55f2b8eb97d128ea1d0d0e09c06d279c917019bb
C02 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06.py | c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6596_10.4.42.241\request.txt | d8506e2019a29be0f540c096c6fdf1bed4eb0c2b58526e31a07e82af0746574f
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_formal__RUN_IDENTITY.json | 0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27
C07 | sha | T5\cl1282_mtr06_same_device\high82.py | eb5dc08dcd9ee92739d2535d0d4cff33a75982327390295afbf342bd6fd4b311
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C09 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C10 | sha | T5\cl1282_mtr06_same_device\inventory82.sh | 0e5dc67d7f540764b1c386c03f1dfdd840d821126b8d7295892f276b6bed8eec
C11 | sha | T5\cl1282_mtr06_same_device\PLAN_CL1282_MTR06_DECISION_r2.md | 06bf7e5d5002c327b9d724ca5ad72d91cbbb5d9b25de7442a3f61a7872e57c97
C12 | sha | T5\cl1282_mtr06_same_device\site82.sh | 76d5d63ef35383b187879652af7e8ff262ded1f3e67679eb339c1d9830ed7161
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9444_10.4.42.241\stdout.txt | 38d6627eb63a91deb0778ed8a3b2782cfdbfdb3d021beee18ea110fd1707af65
C14 | sha | T5\cl1284_mtr06_highest_full\pre84.sh | 925efd0191fef1e496e63a7f1b8d7177e0f57b9b54f6a6d434ee3d45e9329142
C15 | sha | T5\cl1284_mtr06_highest_full\produce84.py | 8289da8cbabb0eeb109626ecaba59f35ca877e2a3879ee5791d1a0aa0cb085da
C16 | sha | T5\cl1284_mtr06_highest_full\run84.sh | 64194b34e9d601cc7e98f087036b199c23d04bd2b130f451d89bcedb524bd323
C17 | sha | T5\cl1284_mtr06_highest_full\activate84.sh | 21f337fcc57377c8b6930e7d20747f520c0ec26f46016d8a6aace844b82d3fc8
C18 | sha | T5\cl1284_mtr06_highest_full\status84.sh | 70ba7b8a5ae0eb66f7570e69881fca62f4aadde77eb8b6f2df294db908683a27
C19 | sha | T5\cl1282_mtr06_same_device\SUMMARY_CL1282.tsv | c09b978ef8580599cb3d7752071abceca6f53010e2a915407912070ef6481944
C20 | sha | T5\cl1282_mtr06_same_device\DECISION_CL1282.json | 3839a5596ba9cd6020e8dff60bc2a3c65c56fb939d2e1ebd37c08d11b4d7eb99
C21 | sha | T5\cl1284_mtr06_highest_full\RELEASE_CL1284_F06_r3.md | 3fd893bb34ee7d5b2538dd5d57fb53df05e18ce571c867bb524bcfcdfa732b40
C22 | sha | T5\cl1284_mtr06_highest_full\CLAIMS_RELEASE_CL1284_F06_r3.txt | dd48ae0f8b61154f23e6c177cd4e5bfafed9979fe707902ce099f13474017ab1
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9445_10.4.42.241\stdout.txt | 316f8bb0afb79c3fe772866a09c21c6437eb573edd73accd17590c03fc05c446
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9446_10.4.42.241\stdout.txt | 4b5e5e51a0365aa3b7233ae77597411d3b4905020fa2fc2248dfe3ee71282150
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9448_10.4.42.241\stdout.txt | 8058d4cc846ecd44a0da2b277f10d1495be81ca80a6b5fecd98bbb1d2e81c4f4
C26 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9449_10.4.42.241\stdout.txt | 8ffe4a92e822e7b1d0cf5258d15b3bc35b63924752998ecce2374183fa9c4414
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9451_10.4.42.241\stdout.txt | 6d8944d31c51ff12788209a5e5fb5a044e91b53c7f79fb83e7b157150739aa67
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9453_10.4.42.241\stdout.txt | 841f9ac29cf0cbd1d33937f86f4c6b7aec9a8681a2fe4afb3b5cdb16bae4a499
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\run_womd_s07_139_20261210.sh | dd8ca7293206c6c05af1376528203fc2586ac702ef87e1c8eaf6c44e20e6ed13
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\s08_r2\run_s08_139_r2.sh | b7dcb0ff150cd283116244169a3661f4c36ddb4115e4b41f82893be418acae8e
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\times.tsv | 00747f0259ac9e955142ac114e59b2aef7ecca61f53047745bc41022c0080e85
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s07_formal__RUN_IDENTITY.json | d971beb42aef050f7b2029fff3ed42d0ee7f90c430d07ccb2014f419b821d790
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s08_formal__RUN_IDENTITY.json | 4a24b9192c59612ee4cf7cc56785e5f55541ed369bb958694c41ba44c8cc01ce
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\run.sh | 402988846c263fb2b06b38f56b3ec3e98c089432702d3a1bb0c4128a0161667d
C35 | sha | T5\cl1284_mtr06_highest_full\site_139.out | 220fce122b473506260381a8c5b5740dafff0a8273640d855fe108ba1952da6c
C36 | sha | T5\cl1284_mtr06_highest_full\site_139.json | e3bec5470193c1c5dae9f72d3410c4f860c39548249679c90ec1e8f22bc857f5
C37 | sha | T5\cl1284_mtr06_highest_full\sizes_139.out | 4abc13568ffd817573839eeb23a659bb5663ae41abc204b5ffc198a19b3d05b2
C38 | sha | T5\cl1284_mtr06_highest_full\sizes_139.json | 1b36df6d0e1b6edd217e302f3f949de02a20b11dd1a9e4712cfd6c03c6d42a1e
C39 | sha | T5\cl1284_mtr06_highest_full\site139.sh | 4c1b1b40c34ae19f5979fd61040a60eba3ce1a241386bd7d65ba937dc429ff84
C40 | sha | T5\cl1284_mtr06_highest_full\space139.sh | 8535b385142a080ef4d4a600a4b2d9565de5ccc66b6f074dd3cb47686730ea42
C41 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C42 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
C43 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C44 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C45 | sha | T5\cl1286_mtr06_highest_certificate\CLAIMS_RELEASE_CL1286_C06.txt | 82addb7f65e7caee1bfdecb87afb0cb03052ecbd9ab9d80ea0a2f80f7874ff2a
C46 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9450_10.4.42.241\stdout.txt | 8aec25c97b471d8ba4bdcbc23aa82cc7de529ac1d802377b100d7732d6ca799e
C47 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9452_10.4.42.241\stdout.txt | da5f537ebf713b81f0f39ff94bb0ba93209ed065d2decfc55db537fef4c65d27
C48 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9443_10.4.42.241\stdout.txt | a40f83d74b062b250b22181df419ff87aaf7c2bc2a0a2591c0195b7596b2916f
C49 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9454_10.4.42.241\stdout.txt | 8a55322ba2474842c2bfdd894bcdbf2559602e12ab06fc4217541bd79cb75c16
C50 | sha | T5\cl1282_mtr06_same_device\DIAGNOSTIC_CL1282.tsv | 2c04664dd0d337e73e3392701ad130a68d4a5588802f04259a4119505048c50c
C51 | sha | T5\cl1282_mtr06_same_device\TOP2_GAPS_CL1282.tsv | 05c0b428926fb8aefd9486713d3da2dd54c4a67accdd357e0cb850335ec4f069
C52 | sha | T5\cl1282_mtr06_same_device\summarize82.py | 7d4bb5329ae486a8b410efc8ba70125eb34c06bb43cd87829d039fd6d748e0eb
C53 | sha | T5\cl1282_mtr06_same_device\sample82.json | c00ca27faca5b4fa18b989736a1bb7a3ba56a56fcc98894123c83be26fa2fd02
C54 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C55 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\paired_mtr.py | 89a0ae8501b96d78528e67f6e83860e109e06faf9e2a7574dea748c186cd2f6b
C56 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\msrc\verify_mtr06.py | 6d9e66da845ee73a3ae35f88f365de8288d7b5f709ab47f85018b50915fefa0e
C57 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\entry.py | 3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe
C58 | sha | T5\cl1286_mtr06_highest_certificate\proof86.sh | 36ec48c5fc723475b9f36ef824534db60b26c9b11b33b881c79018032e4def2b
C59 | sha | T5\cl1286_mtr06_highest_certificate\downstream.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C60 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C61 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C62 | sha | T5\cl1286_mtr06_highest_certificate\activate86.sh | 088bf684954e6a6ece34935a949a8314086cb602eb8718be22ad57cb01990b6b
C63 | sha | T5\cl1286_mtr06_highest_certificate\status86.sh | 04328fa72cfb9f262239f7e6748558ff9adf7efa6afc9234b822af9888365974
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
