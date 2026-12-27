# CL1292 | DenseTNT 118 · 原成功尝试的只读核对 [N01]
Tier 1 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: read-only

科研（9） · 2026-12-15 18:32 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

第六项只做 CL1280 第 47 行的身份勾连。36 个路径取自 3 份 INVENTORY 第 2–13 行，核原会话 20261214T123809 的 06、07、08 各 s00–s11 首次成功项。保持 CL1205，不切换、不导出、不签发，原等待器不动 [C01][C02][C03][C09][C10][C11][C12][C13][C14][C15][C16][C17]。

通过 118 原记录工具 n0_118.py 的只读调用向原主账目录传入固定查询 identity118_92_r2.sh，以系统 Python 隔离方式读脚本身份、job.log、done、36 份生成及检查回执、原运行日志和成功库 metadata 表。按原库只读且 immutable 打开。仅检查本尝试目录是否附有运行身份记录。禁止读预测行、输入、标签和评估源，不导入工程代码，不调用显卡，不创建服务端文件。仅在本机保留原输出和汇总。见查询第 1–83 行，主命令第 36–42 行、账头第 417–429 行及原检查程序第 29–58 行 [C01][C04][C05][C06][C07][C08][C20][C22][C27]。

逐片要求成功目录、原库摘要记录、代码、权重、动作表、时序与两次退出一致。身份冲突即停。分别报告启动脚本指定的解释器、UUID、日志中的卡和可直接观察的实际加载库、PID、设备及精度。静态或旁系记录只作旁证。C-train 只查已有本机行政件，禁止打开训练内容。零幅程序和当前环境不代替原进程证据 [C01][C02][C04][C05][C06][C15][C18][C19][C21][C23][C24][C25][C26][C27]。

```claims
C01 | sha | T5\cl1287_wf142_amend04_draft\REQUEST_CL1287.txt | c413d335aeda7a32c95e55d7c5dbca6e7ec15313927f34c7de51e489fcd25c7d
C02 | sha | T5\cl1280_environment_evidence\DRAFT_CL1280_DENSE_SINGLE_SOURCE.md | e8f25cca140755471e40cfad37deca394a517eb94b5e30b2fb9814d81654dba5
C03 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\check_main.py | 3ac3820c3f8d94136c2b8984cb02696235d619e4a619b190c863e7784a4e2463
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\scripts\arm118_main_03.sh | 83cd370299138542890c71e04d4efdafe15709463d7eba2101102ec709167c42
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ref_s7\entry\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_06.csv | c9cad9aedd4f9ad8313085ace9a708230434ae3a9b4e855f43b4a3c202320d43
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_07.csv | adc38b2e0d5ca4db70aacc0609f9487f2b160c8bd50938e28eb1af93fd92387e
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_08.csv | cf7a9fec9ba2b1b39c801f7d35a04697043f8291ec7cc4ed5ec31d8fa7ec131b
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv06_20261214212612 | 058ec3d2cf69be84e5111c2b6f94f33724d39b4f6537a994c09731ae6f5e628c
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv07_20261214222512 | 844f5a4b69c3df7481157889a8ea1b700047bf07b249194a032f8d25ba22015a
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv08_20261215024120 | 2cb84590c8f8af44c966eaa1f7c89f79d813bffdc942943b39d09a25d04b7563
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_armed_main_03 | 0bc3a09ccc7f8d7fa756e628c3cecfea07b1e3053ae18c8b14e848df8c3d7b02
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\codex118_20261215024109 | 0c39f51bd149314962a2d4192df424db2c04c92a07844aa2f6a0da68da079b28
C17 | sha | T5\cl1280_environment_evidence\DENSE_CL1280_SHARDS.tsv | 4b9ff5eef15784f62e342de5e2afc97d74fe551b0b137e1644fb29c3602ca6cf
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | 49dd181c491c4b709a654acc26ff48d87d4c486ac94d6293b6e05d966e5f4db7
C19 | sha | T5\cl1194_gate_cl1192_ctrain_landed_on_241\GATE_CL1194_CTRAIN_LANDED_ON_241.md | 1450e79ce2fdc189d709e1dbbf244dcafc3b5511703cd6e3d2f440dc6c2a0f99
C20 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C21 | sha | T5\cl1278_cross_environment_review\ENV_CL1278_r2.tsv | 867c95cadd2bc6a0aa2bcd18828f80c8f69425bba8e5daa9161cfe2eb87b00d2
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | f20d38c3846d5eb7c5b3a27b1f4f9f5c422d9228380288d723290e6a34a88d58
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_FINAL_20261214.md | aa03e25d9a3b8f090ea8ad05862e4cac6bf74053d33194aa7abdabc561f379cf
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | fe3095a87c84708de70ff88c52092cf266e15825c79c22b3f25a3a39384174a2
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_07\full_job.sh | 6ca64401d9fb117364a20cff4a09dc8696800901f77fa4bc8f743aacf2ca45cc
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\forward_train.py | 87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810
C27 | sha | T5\cl1292_dense118_identity\identity118_92_r2.sh | e0d5f36f426f00f16f0d2b231e3b63c9312a043689ba1f2c14c5673a49479d89
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
