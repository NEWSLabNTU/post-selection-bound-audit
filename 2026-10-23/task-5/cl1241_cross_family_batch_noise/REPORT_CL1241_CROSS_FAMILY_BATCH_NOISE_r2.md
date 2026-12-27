# CL1241 | WOMD 四模型装批和零幅检查 · 既有记录核对 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 01:57 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]。

## 核对范围与判读 [N01]

已核。下文仅依据 WOMD 既有生产源码、交付和检查回执，未重算或查询机器现况。V 核零幅 N2 与正式同键动作是否逐位一致。R 核零幅 N1 与该窗原始 S0 的六模态前 30 帧坐标，最大绝对差不超过 1 毫米且首选相同。严格大于 0.1 毫米须查明。单位换算为米乘 1000。见登记第 527–528 行及核验逻辑 [C03][C30][C32]。

## 正式候选如何送入模型 [N01]

已核。这里的行指独立候选动作，不指一张图里的车辆数，也不指训练批长 [C01][C10][C19][C20][C21]。

- Wayformer。每窗从头连续切片，正式最多 128 行，证书每批 1 行。按动作列表的零起偏移，行号为偏移除以 128 的余数。同一满批内长度不变，末批取实际余数，跨批时行号重新从零开始。见 ledger.py 第 11–18、42–54 行和 action_ledger.py 第 1、116 行 [C01][C02]。
- AutoBot。两个生产入口第 23、162 行将上限 128 交给 run_window。它在每个窗口内按动作连续切块，行号及尾批长度同上。单窗不足 128 个动作时，全窗共用一个短批。见 CL131 的 ledger.py 第 77–89 行 [C08][C09][C10]。
- DenseTNT。逐动作调用 model([item], …)，每次只有一行，行号固定为零。见正式入口第 79–106 行 [C19][C20]。
- NDPNet。每个动作只组一张目标图，传入 Batch.from_data_list 的列表长度为一，行号为零。零幅入口亦按动作逐次预测。配置里的训练批长 16 不代表正式候选前向。见第 79–84 行和 n0_ledger_r8.py 第 4、177、342–344 行 [C19][C20][C21]。

## 零幅证据 [N01]

**Wayformer，已核。** 06、07 的 V 均过，每颗 5,858 窗、3,150,786 行。R 各 3,247 个有行窗、2,996,460 行，首选均无变化，最大差依次 0.015259、0.011444 毫米，均过。取 06 启动链记录第 55–71 行及 07 终态记录第 29 行的 30 帧字段。08 当前所据材料只到启动包预审，未据此认定零幅结局 [C03][C04][C05][C06][C07]。

**AutoBot，已核。** 06、07、08 三份 V 和三份 R 都通过。R 首选变化均为零，最大差分别为 0.293970、0.114441、0.129700 毫米。三颗均触发查明，查明记录见首轮报告第 59–67 行和后续报告第 138–148 行。数值来自各自 R 回执的 max_abs_traj_xy30_m [C11][C12][C13][C14][C15][C16][C17][C18]。

**DenseTNT，已核到的范围。** 118 上 06、07、08 的零幅 N1 各 2,996,460 行，对 118 同机 S0 全部逐位相同。对 133 原账本，R 各有 3,348、8,742、12,958 行不过，分布在 3、7、13 窗，首选变化均为零。06、07 的主账本跨机表另计，不能充作 V。零幅 N2 包有处理器两窗 86 行正例，未据此认定三颗全量 V，继续按负责人条件区分两个基准 [C22][C23][C24][C25][C26][C33]。

**NDPNet，已核到的范围。** 118 上 06 的 95 窗试验中，R 的 53,723 行和 V 的 56,287 行首选均未变，最大差均为 0.0191 毫米。R 在该子集内满足数值与首选条件，V 逐位相同行数为零，按原要求不过。另有 243、118 三颗 S0 重复和跨机配对，最大差合计上限 0.0549 毫米，不能代替全动作 V。没有把改判建议、待运行包当全量回执 [C27][C28][C29][C30][C31]。

## 解释边界 [N01]

推断。前两条线有动作落在不同位置和不同长度批次的可能，现有 V/R 只能说明各自检查涵盖的部分。后两条线排除了同一批混入多个候选动作这一具体情况，仍不能由单行推出跨机或同机逐位复现。四条线的零幅结果都不能代替 MTR 的策略稳定性检查 [C01][C10][C19][C21][C22][C27][C28][N01]

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\action_ledger.py | d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | edd9342d11dbbcc335491b520d87e647d46713632e531e13faae54ed57fe87e8
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_S07_LATER_CHAIN_COMPLETE_20261214.md | afd8294d5bd70f1f886bf1b2e1fd3cf5650de4f2d6be9db940260ae3215e4a36
C07 | sha | T5\cl1236_wayformer08_p7_preparation\GATE_CL1236_P7_PREVIEW.md | 038a5a46ce6108ddb16f3c35c2150e71c707d5b5327748401faa2d7a4a1c385e
C08 | sha | T5\cl250_womd_eval_ledger_forward\forward_cl250_r3.py | c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21
C09 | sha | T5\cl250_womd_eval_ledger_forward\forward_cl250_s3.py | 1ba435b13441ab0a93792f1731942d6863289211609dcecbd564e5f48dc53b07
C10 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C11 | sha | T5\cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1_RESUME4.md | 6a7b7282c7ebf6da90b87b6c0acd42d0d3f303ce9e9e690ae010cfe2f517ec8f
C12 | sha | T5\cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE2.md | ff5e03c03c1843c5eee03e46501cb6f0466597238713fb66d8ce896d241859e6
C13 | sha | T5\cl308_womd_noise_controls_presealing\wave1\fetched\final\gates\GATE_R_20261006.json | ef62b5069c2cea759eb5796aa505025d748a67bb627206bbf1a674742fd774e1
C14 | sha | T5\cl308_womd_noise_controls_presealing\wave1\fetched\final\gates\GATE_R_20261007.json | 9128af7907a66a906b1242f37a5c7d9308d2047cfd9b44043ecdbe090d0fb8be
C15 | sha | T5\cl308_womd_noise_controls_presealing\wave1\fetched\final\gates\GATE_V_20261006.json | e7e710f0d9b55e9ae8e29eb0fc34165cf599f92c61d5874296ca06d478fe3b11
C16 | sha | T5\cl308_womd_noise_controls_presealing\wave1\fetched\final\gates\GATE_V_20261007.json | 118c61a3bf8a47e0acc25062c6a435e376a95fb15807885ac5ae506975b0f537
C17 | sha | T5\cl308_womd_noise_controls_presealing\wave2\records\review_r_20261008\GATE_R_20261008.json | cef43b2885fafcfc15f5f7a28316934663c1617a6b8cbc16d25cd0fd073a85dc
C18 | sha | T5\cl308_womd_noise_controls_presealing\wave2\records\review_w2a_close\GATE_V_20261008.json | 5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e
C20 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_r8_ndp\code\n0_ledger_r8.py | 29380a548a4afcb63d8ce16b4a5236594b84ea5ee3ea687acac70b38f29291ac
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\DELIVERY_CL1077_DENSE_N1ZERO_118_20261214.md | adb621f07dc843387e2d134e288a4e2058181a56ce9288383f4139e4cfb82914
C23 | sha | T5\cl1202_proposal_dense_noise_baseline_118\GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md | b8a264ec63f331eb5fd539caecc6f646fd3e81df6f0d7aec8882fff19dd05788
C24 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | 659983f6f193d0ee16ad0c84fc944753670ae2960d53ef280a6ed439bb1dc0e1
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_07.txt | fff5d186d30771637b365f66ce56ca5c6fded456cfc72913746e0d1b983f8ae1
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | 38cdb41802502d61b043396c0c585e417d9af367d699ba05b94198764fbff023
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\DELIVERY_CL1167_243_NDPNET_REPEAT_20261214.md | b0b9fbea7a857725a33ae3c85f8b802857f0b9b9eb1d169386e774c3054737c7
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\DELIVERY_CL1187_243_N2_06_PACKAGE_20261214.md | 40cafa0a0a2020952246c2366873d124a3f0a18a5733fbb99b86e2f7dc3fb7dd
C30 | sha | T5\cl1197_proposal_ndpnet_zero_arm_criterion\PROPOSAL_CL1197_NDPNET_ZERO_ARM_CRITERION_v0_1.md | 260af089792d12328a1ada0a4a0e89034393e60ca7444b592054fd3099b20bab
C31 | sha | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | c292af9d38b1234315be4a5c7eaa0dfcd7f24f2a36541f5bc44145ed3b8fb2eb
C32 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\DELIVERY_CL1187_118_ZERO_N2_PACKAGE_20261214.md | 73c59e958e759e50903931c350653aa10f0fd2f0f236f0fc0e79e17c1b1ccad9
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
