# CL1248 | 跨机数值核验，133 不放行，139 独立验证 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 10:42 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 裁定范围 [N01]

【负责人要求】“跨机运行的时候要保证数值上没有误差”。本次对同一预测任务的跨机替代，先看身份能否锁定，再看对应数值是否完全一致。首选序号按整数值相等，坐标及分数按对应数组的相同表示逐字节比较。存在已知差异，或不能证明全部所需字段一致，均不放行跨机替代。原检查结果照录，不修改原判据、程序或登记。[C01][C05][C09][C44][C58][N01]

【已核】133、139 的 MTR 队列各自以 NONE_LEFT 收尾，主机钟分别为 04:29:32 与 04:41:56。139 的记录中主机时间落后电脑约三分半。队列无剩余段可接。241 GPU1 的旧队列亦正常退出，GPU0 的原补位已收尾。空卡不构成新的实验授权。[C03][C04][C08][C11][C38][C41][C64][N01]

## NDPNet WOMD 08 · 已核 [C01][C57]

133 上 5,926 项核对一致，于 10:21:22 台北时间在 tmux 启动数值诊断，10:40:18 退出 0。两次 S0 各 5,858 窗。下表的最大差为各窗、六模态、指定帧和两个坐标分量中，单个坐标的最大绝对差，单位毫米。分数差为模型输出分数的最大绝对差。[C13][C14][C15][C17][C23][C24][C25][C26][C56][C57]

| 比较 | 窗 | 首选变化 | 坐标完全相同 | 分数完全相同 | 三项全同 | 前 30 帧最大差 | 60 帧最大差 | 最大分数差 | 依据 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 两窗对 243 | 2 | 0 | 0 | 0 | 0 | 0.003815 | 0.007629 | 8.34465e-7 | [C14][C57] |
| 第一遍对 243 | 5,858 | 0 | 0 | 358 | 0 | 0.019073 | 0.093303 | 1.04308e-5 | [C15][C57] |
| 第二遍对 243 | 5,858 | 0 | 0 | 348 | 0 | 0.022887 | 0.177029 | 9.32813e-6 | [C56][C57] |
| 133 两遍互比 | 5,858 | 0 | 0 | 338 | 0 | 0.027184 | 0.270332 | 4.61936e-6 | [C56][C57] |

【更正】原程序 read1201.py 将 SQLite 的整数转为默认整数数组，243 参考的 top 字段是 i1。直接比字节会使跨机整行相等数失效。保留原始记录，改用独立报告程序只读原 S0 结果，序号按整数比，坐标与分数按小端双精度比。四组最大差、首选变化数和原输出相符。表中相等数来自修正后的复核。未重复前向。[C22][C26][C27][C56][C57][C58][C59]

【已核】两遍与 243 的坐标最大差都小于 CL1201 原有的 1 毫米线，首选一致。原检查退出 0 与精确一致是两个判断。零幅 N1、N2 的两窗检查中，N1 是 589 行与本次 S0 比，N2 的 653 行里仅取两条 S0 与本次 S0 比。两者的坐标均出现非零差，未覆盖 N2 删除、替换行对 243 正式行的逐项相等性。禁止把两份 S0 小件作为全动作一致的证据。[C01][C06][C14][C22][C28][C56][C57][N01]

【推断】133 自身重复就有差异。243 既有记录在 08 同卡两遍、前 30 帧的最大单坐标差为 0.022821 毫米，首选变化 0。两份同卡证据都不支持把跨机差全归因于硬件。也不能从最大差相减推算机器效应，或把同卡波动当作允许误差。CL1073 严格设置只证明 06 一窗在原机上可重复，尚不能保证 08 跨机一致。未据此改变正式计算设置。[C29][C30][C57][C60][C61][N01]

## DenseTNT 和 Wayformer · 已核 [C36][C64]

- DenseTNT 的 118 与 133 三颗汇总已分别核对。每颗 3,299,254 行，首选变化均 0。前 30 帧任一模态单坐标超过 1 毫米的行数和窗数，06 为 5,071 行、1,147 窗，07 为 5,794 行、1,096 窗，08 为 11,416 行、1,395 窗。比例分别 0.15370%、0.17562%、0.34602%。08 触发 CL1202 要求的停报。未写 BASELINE，未拼接两台输出。[C31][C32][C33][C34][C35][C36][C37][C47][C48][C49][C62][C63][N01]
- 替换行中首选路径前 30 帧平均位移超过 1 米的行数为 0、1、18。07 替换行所有模态最大单坐标差为 21.1671 米，08 为 15.1010 米。两个指标口径不同。已核原表、汇总 JSON、清单和七个既有检查的记录。没有从逐行记录重新生成分位数，没有推断对主结果的实际影响。[C31][C32][C33][C47][C48][C49][C50][C51][C52][C53][C54][C55][N01]
- Wayformer WOMD 08 的训练产物转运已核。参考、全动作和噪声固定在 241 GPU1。参考段于 10:33:52 写完，10:33:53 退出 0，全动作段于 10:34:34 自动开始。按 10:37:38 的速度，主段约 11:57 结束。按前一颗后续净运行时长推算，整链约 22:44，未计新增等待与磁盘竞争。两项时间都是估计。[C64][C65][C66][C67][C68][C69][N01]

【处置】133 不派正式任务。139 独立诊断中转按负责人指定走 D 盘。两机分开判，任一非零差异须停报，未签新的科学口径前不作跨机合并。MTR 08 两段 1,358 窗继续暂缓并入，主比较仍不作论文或台账结论。[C01][C09][C38][C44][C45][C46][N01]

```claims
C01 | sha | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139\DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.md | c31cd53e7d7ee0a8bac31462bf9178af3cd333d5ebabc2589a40b6589a1b428e
C02 | sha | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139\CLAIMS_DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.txt | a3791e2ef33cd0146e35026ed41b4a2e92f9095752a81134b4345ee2b0a6211b
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1246_last01 | 906363b1a4e70ffd4e1e954c1763965d192352a2c84713998b593693214b6aee
C04 | sha | T5\cl1246_recovery_queue\last01_139.txt | 801fab23fda0a6d318c4e0208185d0eb5d423bd9f5391793f45a709f20e0f8f5
C05 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\verify243_s0_08.txt | 3a402a51c1fd1009a6100b96bfdb2a9c87ebdcd13052bb4980da250265cacb37
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\ACCEPTANCE_PLAN_CL1180_A_S0.md | 9ed93936454bcb53fcb90744ba71d0cb64248b30990bd3bf8f143015b84ca99f
C08 | sha | T5\cl1246_recovery_queue\snap01_139.txt | 2de7237061f6034e56b52757dd19b1139c01928866d0b82c6e3039841e62f275
C09 | sha | T5\cl1246_recovery_queue\SUPPLEMENT_CL1246_CL1201_FORMAL_S0_r3.md | c87f062c0d726d17254c48ce7263e17e0d15db1b025df3b948938651d32cf872
C10 | sha | T5\cl1246_recovery_queue\CLAIMS_SUPPLEMENT_CL1246_CL1201_FORMAL_S0_r3.txt | 850ce0428da68aeb64c72b045a346a4aa18839e6e1519c7acec841c27e61bee9
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1246_snap01 | f859f8615d7b07a8d9637b297a53a3833fc284382df3924971e801584f2f4abe
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1246_status118 | aeb1dab56b08b6ec24c257f19912f62ac2bbbd460ff952a9fda4c6bc03d15c56
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_start133_15102117 | c35f67c0b9478bd66a668adf1a6eca134004c3dba8e38caea530a2264d00d416
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_status133_15102235 | 653e58357752b7703f56f1c29d8459d1aad3f13cf032c5c58ac1e3cf7ac83718
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_status133_15103051 | 2d5738aac6accbb59b1d1e63ef09f0d41a0d94636f000da56dcef1620f5476c7
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_sizes133_15102520 | 981c14715cd51c77174a7bba5c3b2f417d04b4a82d22a84b9e66e4b01d6e3044
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\CL1220_133.tsv | 4228677ecf64bbba7b66a254523a3daa1029d9181a92f7e8cffd0839ce03e00d
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\CL1220_139.tsv | 2d38dc6c93f16d1c3d4895a5178b1dcfa3ab08de4fa0e8bfe02a5f34cac19975
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\env139_03.txt | 7cae3a69cad21c1493999b08c8babee0e6efe71d7bead10630315e9829bf60bb
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\facts139_01.txt | 70108bdb8b3ac4e5825d0405587c37ed01bbd454ef700a4fd63c2e8b1e530afe
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\cuda139_02.txt | 58f6f63d8f08343960a4cf0fc5a7c0697b278ccb2b7f5064d67ea367b670729f
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\read1201.py | 5cd801a09c54f1cd01394cbea395d49d49b3ad05cbd830042ddfda8f55f76d2f
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\numerical133.sh | f18bf95dbc7afe188014a888c3b012208c9673a9023d92a02d7b9fca307490f6
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\start133.sh | a3112510b8443ecf202dccce6c615ec25e8bb4324dd8cfe9387712294a70b5b8
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\sums133 | 08580bc56ee1c0d0771c32097f3692f64f8079078fe06e1c1ed504ac2d975e4c
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\check_ndp.py | 39850bd5e8406f2dddc1e731b91d02373fd875594ba2f03533701e9b4b51d9c0
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\extract_s0.py | dd92d7d58bb0a472c86733f577dd93e27ce1f919bcab833b01da203c50c6cd35
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | 4760b0710e22c323082309edce3f982721dd90a1f6ec3e58d9900def66fc6b33
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\compare_repeat.py | 13adcdef775c748138f2319d6925a5848891b7bd8b749934b4ec06a87b5fd864
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | 659983f6f193d0ee16ad0c84fc944753670ae2960d53ef280a6ed439bb1dc0e1
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_07.txt | fff5d186d30771637b365f66ce56ca5c6fded456cfc72913746e0d1b983f8ae1
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_08.txt | 1f84d713bf6cd81a2301b0bf4e27b4dc754b23df06e23c7b25d540153e7a4b65
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\DELIVERY_CL1205_DENSE08_118_VS_133.md | e632753f41b40af8062893c4bda93b8628430bf0dbd00e293791e43301c88757
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\CLAIMS_DELIVERY_CL1205_DENSE08_118_VS_133.txt | cebe90b8f294c396b93fbe15ef1ef928dd6561d9d602cabeea45e4e3278afe18
C36 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C37 | sha | T5\cl1202_proposal_dense_noise_baseline_118\GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md | b8a264ec63f331eb5fd539caecc6f646fd3e81df6f0d7aec8882fff19dd05788
C38 | sha | T5\cl1233_241_queue_closeout\REPORT_CL1233_GPU241_CLOSEOUT_r2.md | fc6a1634276bc69c0fc4c78f4b8bc00e45e6ba7feacb9f41176e521792351e31
C39 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3027_10.2.15.142\stdout.txt | 7a3d145c061baa03cd786235a6628e67403d12ed38397c84f0dbe58fae2ffe77
C40 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9317_10.4.42.243\stdout.txt | 93fbb61c627bd672fb902ddbceaf148f81ad1882124667fed74d701ff97d246d
C41 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9322_10.4.42.241\stdout.txt | 21af6818a0e77da0ec9cb00b30fd436c03c5428f01203c7ba18dabacd1d1525b
C42 | sha | T5\cl1246_recovery_queue\cards46.sh | bcdea79017462a6160d4b0081c5319285bda15c2b410e77a230f0d995ba838bf
C43 | sha | T5\cl1246_recovery_queue\last46.sh | c32b67f731ad8733dc9c34c5c30f633aa12799cfd0841dbac87921302cfaee4e
C44 | sha | T5\cl1246_recovery_queue\SUPPLEMENT_CL1246A_NDPNET_139_D_RELAY_r3.md | eb1e98ebe7ceba1788c8e301b002e882e83642221a2f658b043d62177d8a735e
C45 | sha | T5\cl1246_recovery_queue\CLAIMS_SUPPLEMENT_CL1246A_NDPNET_139_D_RELAY_r3.txt | 3528744597e6d20839bd44b2ee7f0f4aa71e7e3e5f5c4e19eb0d24f7365ad63f
C46 | sha | T5\cl1246_recovery_queue\OWNER_CL1246A_D_ONLY.txt | 0586e234d4725f353b28f397a65c1306f21134b095c98f419ea422bfe09131c9
C47 | sha | T5\cl1248_cross_host_numerical_status\check_dense_summaries.py | 4bc31957e174b3d4b9025960bdaaa449d9b8bf83f3a3f5fcac4b6a34f4646389
C48 | sha | T5\cl1248_cross_host_numerical_status\DENSE_COMPARE_SUMMARY.txt | 18f0d323272ca03fc9d61eb39950b1df223140c5ea0ed7a508c1da76554fd2c9
C49 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\code\compare_main_133.py | 6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_06.json | f0af7c35fcb2c22522b9d7aa20995a6d7bfd857cd3889ddb374352d97fe4abc7
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_06.csv | c9cad9aedd4f9ad8313085ace9a708230434ae3a9b4e855f43b4a3c202320d43
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_07.json | 51ad9c2e770cad212e494d19350f177ea48be128d00dd783ea6c35c9bfe64d59
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_07.csv | adc38b2e0d5ca4db70aacc0609f9487f2b160c8bd50938e28eb1af93fd92387e
C54 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_08.json | 74c8208bf18555368ea7ab9887622e4f84d973de9b0138f3cb5ac22e811c3f0e
C55 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_08.csv | cf7a9fec9ba2b1b39c801f7d35a04697043f8291ec7cc4ed5ec31d8fa7ec131b
C56 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_status133_15104022 | 162e9ebf88e095166342591fa2291e340001da06ce96b602ed93504eb5568278
C57 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_exact133_15104048 | b0bf33cb1af2a6ff0ad6f61297456cc16c5a6265875d747f883ac1e89f221975
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\exact_s0.py | fbac5dadddf06c6766f148bd46c0a81f52b5d06534c798b2b2429072f243e537
C59 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\exact133.sh | 44c8e04aaac79523edac6b23a431f0ea89b02eafe9a72ca3932b797676c0bce9
C60 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | f009287085ccecd08a57979d3eaf5610de88a5aed2651179877dafd49027ac08
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\DELIVERY_CL1167_243_NDPNET_REPEAT_20261214.md | b0b9fbea7a857725a33ae3c85f8b802857f0b9b9eb1d169386e774c3054737c7
C62 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\DELIVERY_CL1205_DENSE07_118_VS_133.md | bb27368153589d2f2bda247dab64e5c9ee6deedef0fd2ea8348d0bd8bfb77e55
C63 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\CLAIMS_DELIVERY_CL1205_DENSE07_118_VS_133_2.txt | 6580dc791d83e90c2d702e036024d0d574eef9b9354577525f0ad98ddb92203f
C64 | sha | T5\cl1247_wayformer08_p7_gate\GATE_CL1247_WF08_241_DEPLOYMENT.md | 339fd06cae2808b5df70db39b30a1c34187efea5c1cd75583e57b4b1b9a023ed
C65 | sha | T5\cl1247_wayformer08_p7_gate\CLAIMS_GATE_CL1247_WF08_241_DEPLOYMENT.txt | f3d42ca421616105e80e77c4fb8b600d9194a4e858eac3e860613aec82a53a80
C66 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\DELIVERY_CL1247_SPEED.md | 7d60b586f211952233eb137d04145cd08c5f053b6c7d607483dcfb130a93868b
C67 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\CLAIMS_DELIVERY_CL1247_SPEED.txt | 06b07f855e30ec9dc60b846ab63013e0d15c09594a43e23ad561a85101993e69
C68 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\speed02.txt | 2b02e6d169de5158a5be343df39f599abac0a2558cb2badd03d2008ae366110f
C69 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\rates.txt | b458b6fe6f6ce35de8057ed313ebabea8c55cc3b2f636173268696d859a216f3
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
