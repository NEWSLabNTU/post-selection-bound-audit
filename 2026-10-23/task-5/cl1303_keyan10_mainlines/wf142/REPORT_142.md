# CL1303 · Wayformer 142 · 原生速度来源、全窗套用与送签差距 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-15 23:50 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C004]

## 可以解除的依赖 [C001]

跨架构复核须对齐冻结校准、方向预测和供体分配。开发端有原生锚点速度的完整定义，可在将来获准的同一历史遍历内生成，删除 r3 对外部全量速度列及其另行转运的依赖。没有新增遍历、数据输出或当前访问。外部核签和非速度元数据仍要有合法来源。[C005][C006][C007][C008][C009][C010][C011][C012]

1. 将开发启动脚本第 14、15 行内嵌源字节与 contract.py 和 features_v1.py 完整比对相同。第 35 行用 policy31 入口。开发第 281–287 行由原生窗取 S0，第 341–347 行用自车第 20 个零基帧的速度分量 35 和 36 转双精度后取模，验锚点掩码。历史读取器第 104–125、246–259 行验自车身份、32×21×39、布尔掩码及历史摘要。[C013][C014][C005][C006][C015]
2. 冻结 cl162 模块的 K 同为 31。两模块共 24 个顶层函数名，16 个函数语法树相同。历史差分、有效帧、路径长度、上下文等一致，缓存加载和主程序等有差异。冻结模块不替换；仅借用同一上下文函数，另在独立副本按原生窗公式产生速度。FEATURES.diff 为两模块源码差异，CHANGE.diff 为 r3 到本次 r4 的实际改动。[C016][C017][C018][C019][C005][C020][C021]
3. 见 SPEED。上下文中的末两次有效位置差分仍保留。F0 第 21 列用原生值。C-med 与 N6 取其冻结档，供体匹配向 first_donor 传原值，内部才构造排序键。P_diff 只取前 20 列，保留差分速度，不直接读取原生列。不能声称二者相等。[C022][C023][C024][C025][C026][C021]

桥接第 46 行在正 L 判断之前收全窗速度，用于基线及供体。首颗内存冻结，对 07、08 逐字节核对，仍由既有每颗的历史读取完成。密钥、实际控制、账和回执均未接触。仍需授权的共同键和城市日等元数据，不能把 SPEED_WINDOWS 当全量输入。[C008][C009][C010][C027][C028]

**下一步** 是原执行端将四件差异纳入真实部署树，核验宿主引导、非速度元数据和受限暂存责任，估约 1–2 人日，等待未计。静态对读未代替独审、正式演练或实际签收。101 窗中的零 L 未满原生控制无覆盖，两个演练共 150 卡分钟仍需另签。MTR nuPlan 07 保持原跑，暂停、恢复、留出修订、部署、7b、前向和套用分开。[C001][C012][C029][C030][C031][C032][C033][C034][C035]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

I00 [C001]　H91 [C002]　H92 [C003]　I03 [C004]　I10 [C005]　I11 [C006]　Z08 [C007]　C01 [C008]　C05 [C009]　C11 [C010]　C12 [C011]　C06 [C012]　C07 [C013]　C14 [C014]　F41 [C015]　C10 [C016]　C02 [C017]　C04 [C018]　I12 [C019]　C13 [C020]　C15 [C021]　C03 [C022]　Z15 [C023]　F50 [C024]　A42 [C025]　F06 [C026]　F36 [C027]　Z06 [C028]　G12 [C029]　G13 [C030]　P00 [C031]　R00 [C032]　Q14 [C033]　Z10 [C034]　Z20 [C035]

```claims
C001 | sha | T5\cl1303_keyan10_mainlines\OWNER_CL1303.txt | 066c8986bc2cbfac6aec2be5a727f1693d5fb8b0066495d6a3d60b4b7284aea9
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1303_keyan10_mainlines\RULINGS_CL1303.tsv | 97c9a4a982fff6e320b2a78f1d05097a2682a1f3a7217abc21f5f896dac1920b
C005 | sha | T5\wayformer_posttraining_ports\policy31\features_v1.py | c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3
C006 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\prepare_wf31_features_241.sh | 9fb75f09e086da3fe5bbcdb93bb30c12b18135bd29a0a20b225a24a8d62307b4
C007 | sha | T5\cl1302_keyan10_preparation\wf142\r3\host142\apply_session.py | 220f9423ce8f90d092dcd641b45571dea205394ad20174827ae487656fcfea04
C008 | sha | T5\cl1303_keyan10_mainlines\wf142\speed.py | 3976bbd4228b538e8db5454ed7339604b8fc657cc52a0797cf3944c649198cac
C009 | sha | T5\cl1303_keyan10_mainlines\wf142\apply_session.py | cdf50740723759fa4bfdd0ac91aacb9a4ccaa9b28cc76d7879edc0656a98f46f
C010 | sha | T5\cl1303_keyan10_mainlines\wf142\bridge.py | 94bebd9f4213b53d8970a01659cbf4b2eb57585096da573268a224e676397e14
C011 | sha | T5\cl1303_keyan10_mainlines\wf142\phase.py | 328448bc0e5207b8d452eb0741169d2a391376a1fb2d58241e9dfa55aef7fef2
C012 | sha | T5\cl1303_keyan10_mainlines\wf142\DEPENDENCIES.tsv | d585ff49cb41cec2887b23d2d53550d67c99a6acd8727405b024606863392f32
C013 | sha | T5\cl1303_keyan10_mainlines\wf142\derive.py | a85883d4aa8e0c81b5fb4719259d954d06fa8f77eb81c3698c21df60b0dec2ec
C014 | sha | T5\wayformer_posttraining_ports\policy31\contract.py | f3abcc321cd2749ce61c7ec45a743916cbd60dedbced1aed65f4b84093aaa5b2
C015 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C016 | sha | T5\cl1303_keyan10_mainlines\wf142\STATIC.tsv | 471f14f7bd6d03477705a3662e051bdf204a1a33ae91c381a646f921c8309fab
C017 | sha | T5\cl1303_keyan10_mainlines\wf142\FEATURES.diff | 6a12def63033cadd2f5114cf730d0ca6f203c304f453b8d7be01c776d132747f
C018 | sha | T5\cl1303_keyan10_mainlines\wf142\CHANGE.diff | a03f577a05515b874c3aa6a9ec35a4c468a640f4b975d4d1b638f32b10505607
C019 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl162v12\cl162\features_v1.py | 7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af
C020 | sha | T5\cl1303_keyan10_mainlines\wf142\MODULES.tsv | 0d36c243f556287ea266030e34f3686e0ed5caf43c4c732b8575cb92e320cc54
C021 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C022 | sha | T5\cl1303_keyan10_mainlines\wf142\SPEED.tsv | 2e532bad85d1ab18ad1ec2a0d0be2ca98c87d6ba8b83bff5101910518341e844
C023 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\inputs.py | 9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9
C024 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C025 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C026 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C027 | sha | T5\cl1287_wf142_amend04_draft\r1\code\prechecks_r2.py | 0bc38cc31031cedbf022877aef6c75b86c547c30e037488f3d2e353391b4262e
C028 | sha | T5\cl1302_keyan10_preparation\wf142\r3\host142\forward142.py | d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588
C029 | sha | T5\cl1301_keyan10_mainlines\wf142\ATTEMPTS.tsv | 4203c96e9c35bf73e2527276dc0d196d56707d20d453252033d2079412391b48
C030 | sha | T5\cl1301_keyan10_mainlines\wf142\COVERAGE.tsv | 4aeaca3297fafee1e9150a1662f6a0ef51bd9b87bd9adfbd38298e4a00acf93a
C031 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_PAUSE.md | b734bb71e7025b3d5b179ec40f2e9cbbf717a7adb5993177fcc3bcbc1463139c
C032 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_RESUME.md | 9d7b5a15c17c17dc517f95d71dde35e67e5413c8025c946b02565e6650c20970
C033 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_REHEARSAL.md | e3321b287d53c3947f5c5f30f30908b14d2ae0f146c67c598897dc7beccef69e
C034 | sha | T5\cl1302_keyan10_preparation\wf142\REVIEW_CL1302_142.md | a7740a50a49bfcbbae1083665345f7ebc152c1040d30c7238f9e73e082f75b2a
C035 | sha | T5\cl1302_keyan10_preparation\wf142\BRANCHES.tsv | 6235a8e28bf58b46cf5d54836988a4a07aa07ad6dff01750f49283329d50989e
```
