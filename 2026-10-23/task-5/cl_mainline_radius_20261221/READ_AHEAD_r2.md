# 三个 WOMD 模型的读前描述性比较

Tier 1 - 错认比较对象会改变解释，可由原登记和同支持汇总复核。
Action: none

依据 cl635_skills_release_active。research-core 2C40CE9E8DF2A7F6EA437966BB872462DB6B0BCCA6A79527168D98C9852230E2，research-analysis C1A08D440BC3A196D2A8FC91361377F59E5AF593EF616A17E4979A174955681F。[C35]

2026-12-21 08:53:30 +08:00｜Codex 主线总表｜承接 08:46 条，三个新架构的读前描述性比较 [C424][C431][C432][C384]

- 在看到 DenseTNT、MTR、NDPNet 的 WOMD 正式结果前，分别指定 S−M1 和 S−CG(F0)。两项都报。M1 沿用 N6 的出手窗与步长，换方向。CG 用自己的折内拟合与门。两者是预选的参照，不能统称为最强修正。AutoBot 已看过结果，保留探索性质。 [C47][C344][C405][C415][C416][C417]
- 方向统一为三秒首选 ADE 的额外改善，正值有利 S。逐颗和原合并口径均按同窗、同折、同校准、同支持计算。原配对带可用才报。缺项待核，不用 N6 顶替。W2、原阈值和原判读不变。沿用 08:46 条的两项预测，不改原文。 [C170][C344][C59][C60]
- 三模型主读后先查获准的既有汇总。将菜单半径 R_disp [C347][C410][C411] 按 L 分层和同窗子菜单曲线纳入无标签分析计划。计数对照限 L≥32，同一对象的全部合法换出位随列保留。固定原生输出、原 L 特征和动作口径。先看 AutoBot WOMD 的现成产物，不新增前向、不重拟合、不触碰留出。此条只记研究意图，不修改登记、首读或访问权限。 [C170][C347][C348][C410][C411]

这次记录只约束主线后续解释。记录时我掌握的最新本机凭据仍为 DenseTNT 正控和 MTR 无标签工序，NDPNet 仅核到已交接准备。未见这三个模型的正式读数。原文先于本条存在，原概率不改。适用范围限原有许可，计算先后不改变。[C384][C423][C424][C430][C431][C432][C433]

```claims
C35 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C47 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C59 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C170 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C344 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C347 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C348 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C384 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\s5_adapter.py | d734646ce605329b689bb598e2eedde6e835b8aea85d824c8f0707077425f6a4
C405 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C410 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C411 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C415 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707
C416 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C417 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C423 | sha | T5\cl1330_keyan10\mt\primary30\CURRENT.md | 20859d2fb5947ba4545fe583706679d5997c11c4857f65f7b5041e395ad663c6
C424 | sha | T5\cl1330_keyan10\t1\HANDOFF_r4.md | b9c116e2ac5e58658474dfa1f9d00d3685a88f19517add75ff6f300b7a864f61
C430 | sha | T5\cl_mainline_menu_target_20261221\REPORT_r2.md | 09a8f5926ec2f1dedd5ab5f85fe8c2820f570485703937f04831f0b997bd7e43
C431 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10303_10.4.42.241\stdout.txt | ea3f0a88e1e81094d6386dd897308c9a1a8630bd61f5cc78e68174228f5b8b0a
C432 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10304_10.4.42.241\stdout.txt | 436a13ee4ba06fb6108eb88aaa331c75e30a0ed03846636781782f83a7796ec4
C433 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10304_10.4.42.241\request.txt | e1e42119269897f5a9f4a8ec3bdeb4802e28dcc63a833f7fe297cd9998c2878b
```
