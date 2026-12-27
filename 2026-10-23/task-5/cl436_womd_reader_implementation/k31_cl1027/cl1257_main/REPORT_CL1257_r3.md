# CL1257｜DenseTNT 与 NDPNet 首读输入交付

Tier 1 - 输入错配会改变主终点的配对。证据只到输入和合成接线，保留所有回执，尚无评估结果。[C01][C02][C58][N01]
Action: none
Kind: disclosure

**请分别审定两份 E-9 决策单。** 241 的输入作业在台北时间 2026-12-15 12:35:40 结束，两个模型各三颗、六次退出码均为 0，末尾 ALL_PASS 和 FINAL_RC 0。[C37] 现有工作支持进入正对照判据审查。全菜单植入、真实拟合、评分、首读和联合均未运行，不能据此判断 W4 或 W2 的方向。[C01][C08][C24][C37][N01]

|模型|本轮确认|逐颗身份及下一步|
|---|---|---|
|DenseTNT S6|沿用 CL1157 的 A-1 至 A-5。部署前仅复核字节身份，接线只取 S0。三颗合计约 37 CPU 秒、80 秒墙时。[C13][C14][C34][C36][C38]|配置 C41，决策单 C43 和文档回执 C44。[C41][C43][C44]|
|NDPNet S5|从 CL1169 到货标记、清单和三份 R9 主件完成读取侧 A-1 至 A-5 及 S0/F0。三颗合计约 86 CPU 秒、258 秒墙时。[C15][C16][C37][C39]|配置 C42，决策单 C45 和文档回执 C46。[C42][C45][C46]|

计时取各子进程 run 内的 process_time 和 perf_counter，逐颗秒数及 CPU 小时见 C38、C39。不含部署前散列、导入和调度。整套植入、独立复算及打断的拟合成本缺实测，不能由输入耗时外推。[C27][C38][C39][C40][N01]

## 可复查的输入证据

- 两线以原窗口键连 CL1137 的历史、raw20 位姿和缓存序号，逐窗核槽、外部候选、速度、18 列上下文及折。每颗 5858 窗，3247 有替换，2611 无替换，均在未来有效性过滤之前。五折依次 1158、1261、1121、1154、1164。六颗次序、折摘要各自相同，逐颗 S0 与 F0 联合摘要另列。九个排除窗沿用 CL1177。[C05][C10][C19][C26][C27][C37][C41][C42]
- A-1 核到货标记、三份清单、大小和整件 SHA256。A-2 每颗 3299254 行，每行 2933 字节，共 9676711982 字节。A-3 逐窗核连续序号、起点、行数、字节片和重建键摘要。保留 NDPNet 的序号、模型、种子、权重前缀，按物理槽与候选序号构造动作，未按字符串重排。[C11][C16][C22][C26][C27][C34][C37]
- A-4 核六模态轨迹和分数有限、原生首最大，NDPNet 的 sigmoid 在闭区间零到一且总和正，不检单位和。A-5 核模型、种子、权重、原索引、原库生成回执与回读摘要、适配器和动作代码身份。依据是清单中封存的来源记录，本轮未回源重算 SQLite。[C15][C16][C27][C37]
- R9 保留双精度的 raw21–50 六条世界轨迹，转 raw20 自车系。主 F0-29 保留赢家几何。F0-36-weight6 敏感性只在各自 S0 内加入六权重和头两名差。DenseTNT 对数分数用稳定 softmax，NDPNet 用原分数除以总和。两者均不恢复概率类解释。每颗 S0 全 5858 窗，两视图各计 3247 个有资格窗。[C05][C11][C12][C26][C27][C37]
- C-train 沿用 CL1194 签收。train_refs.json 以本机签收记录绑定两模型六颗的表、元数据、记录共 18 个摘要及标记。没有打开训练表内容。W3 和训练侧分层量仍需实际训练接口与对应输入，缺表不替零，不阻塞 W4、W2 或合同 E9。[C05][C17][C18][C21][C24][C28][C56]

## 入口与冻结条文

PC 在 CL1114 的 main_r3 上继续，当前只用 main_candidate_r2.py。PC 计划第二版让合成与后续入口共用 bind，K7 沿用 policies.paired，移除重复路径。两次合成回执摘要相同。既有 run03 每模型三颗各 20 窗，共 7500 行，execute 经 bind、stage、prepare 到提供结果之前。原合成 SQLite 与 R9 的键、轨迹、分数、首最大、S0 和两视图逐字节或逐项相同。NDPNet 07 单改清单摘要、长度、行序、首最大、种子身份分别被拒。[C09][C22][C23][C24][C25][C26][C27][C29][C57]

以冻结 r3 与 R1 为准。E-8 文字仍是候选，合同 E8 的双种子后备未选用。下表分开列明本轮证据与尚待实证的行为，继承路径仅有 CL1114 合成证据。[C05][C06][C07][C09][C21][N01]

|条文|当前接线与缺口|
|---|---|
|R1-1|K31 的 S0、n 个删除、31L 个替换及 n 个次序对照按原名单贯穿。候选所列 60 帧由上游约束，本次 R9 只能验证前 30 帧。逐模态 ADE、整条 minADE、D 和 U 系列待评分，N1b 的 31 角和 K2 同抽归后续阶段。[C05][C06][C07][C09][C11][C24][C26][C37]|
|R1-2|沿用 item 12 实际供体摘要与 projected.seed 的 S5、S6 钩子，尚无本版真实供体或投影行。[C06][C07][C09][C24]|
|R1-3|三颗路径绑定回执、主件和折。T1 不等噪声、曲线或 BASELINE。真实读前仍须模型级 K6、代码与来源签发、隔离运行时。未来须按 30 帧有效性过滤，保留获准的带键标量、赢家、弃权、U32、各臂及比值分量，禁存真值和逐帧误差。[C01][C05][C06][C07][C24][C41][C42]|
|R1-4|T3、T4 各自核本颗和模型级条件，独立入口和放行。本轮未启用，均非 T1 前置。[C05][C06][C07][C24]|
|R1-5|三颗主产物齐备后才做主联合。模型减 CV 的配对 ADE 区间上端须严格小于零。至少两颗过门才按场景先平均过门种子再成对重抽，逐处标过门数。一颗只报该颗，无 W 状态，零颗仅门与归档。双向对、第 11 项、原 T 与投影按依赖取值。合同 E9 的分子用有定义子集、分母用全部最终窗，先逐颗求比再平均。[C05][C06][C07][C09][C24]|
|R1-6|候选只留签发、占用、签收接口。正式各模型各种子各类独立记账，未授权不建条目。此次未写访问日志或生产封存。[C01][C06][C07][C24][C51][N01]|
|R1-7|20261006、20261007、20261008 顺序固定，sidx 为 0、1、2。未过滤字典序号独立于物理次序。沿用 item 12 供体流和共用场景重抽前 2000 加后 18000 行，未重跑联合。[C05][C06][C07][C09][C24][C37]|

W4 主量是 N6 减 C-eval 的收益差，W2 关键次量是 S 减 N6。两者都按全部最终场景配对。校正和先验按授权拟合侧与折隔离，两个视图各自拟合。无资格时两臂回到 C-eval，增量为 0，单臂弃权只把该臂增量置为 0。[C05][C07][C24]W2 比较两种完整策略，不能隔离纯执行器效应。[C05][C07][C09][C24]

## 交接与逐机核对

1. CL1257A 补齐最初缺的两个只读索引，取 prep_inputs 第 43、47 行身份。首版预检草稿未启用，采用去重后的 r2 清单。PC 端本会话按归档及新计划核对，C30 共 68 项相符，含合成运行回执。另两项 CL162 库仅沿用历史配置的标识，未访问或部署，后续启用策略前须核。[C03][C04][C22][C23][C30][C31][C32][C59]
2. 241 只部署输入适配。台北时间 12:22:01 至 12:28:50 核 27 份在位依赖。解释器基线取现场 #9359。#9368 确认新增两脚本原缺，#9369 启动前和 #9375 结束时摘要一致。29 项相符，启用时缺失、冲突、未核各零。逐项见 BY_HOST.tsv。核对人为本读取会话，结论仅适用于输入准备。[C20][C26][C27][C31][C32][C33][C34][C35][C37]
3. 独占目录 /home/thsxw/womd_recv_v1/reader_check/cl1257_main，预检后用 tmux、nice 19、空闲 I/O、单线程 CPU 串行。包装器查询卡号，未运行 GPU 计算。回传限行政回执。命令快照及 13 次 SSH 的请求与输出摘要核对见 C49–C51，13 次 SSH 退出码均为 0。[C51]快照止于导出，未覆盖之后的本机审计及成文，也不等同系统调用追踪。[C34][C35][C37][C47][C48][C49][C50][C51][C52][C53][C54][C55]
4. 两份 REVIEW 配置只供审查。plant、scientific_approval、source、clearance、positive_control 尚空。请逐模型锁定植入、幅度、微扰与打断种子、可辨增量、恢复率、空效应、CV 门预期和独立判据。正对照的签发应绑定获批方案，T1 才引用已通过的正对照结果。最终部署、独立复算、故障和全链证据留待授权。全规模正对照 E-9 与合同真值安慰剂 E9 分开记录。[C05][C08][C24][C40][C41][C42][C43][C45][N01]

SUPERSEDED-OK PLAN.txt 是执行前的服务器核验计划，PLAN_PC_r2.txt 只替换本机部分。[C22][C23]

SUPERSEDED-OK pc.txt 仅对照两次合成回执身份，现行证据为 pc_r2.txt。[C29][C57]

```claims
C01 | sha | T5\cl1257_womd_first_read_inputs\DISPATCH_CL1257_DENSE_NDPNET_FIRST_READ_PREP_r2.md | bdf1120f0a1ae37e36361fc1df1c5c77eeb59080d11b597201e9bbedf2a0050e
C02 | sha | T5\cl1257_womd_first_read_inputs\CLAIMS_DISPATCH_CL1257_DENSE_NDPNET_FIRST_READ_PREP_r2.txt | 0c1b2c3c44700f188bf24f8a45f8706cd78cccd900f9c297b702faec65c36bcd
C03 | sha | T5\cl1257_womd_first_read_inputs\SUPPLEMENT_CL1257A_TWO_INDICES_r2.md | 33d60b69cb0a7d9dea076d1156d35b37b87752ed8bcfcc4976bd7931db2bdfea
C04 | sha | T5\cl1257_womd_first_read_inputs\CLAIMS_SUPPLEMENT_CL1257A_TWO_INDICES_r2.txt | c9c9ce6817ea1ec0bb939a0d07de901933be58a9c549df2a109826074816f49d
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CANDIDATE_READER_AMENDMENT_K31_r2.md | 31044b773d41c0195765802e5b9b39fcf3b517f753d654223e69e0ff0ea15096
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | c61d6a42658ef94e04cfd8fcd8542807189ca9869632d22877347c8506d8b9e1
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_K31_r3.md | 4be1fbf447294accd41d72796abff99412e7fd74530157ea64fa8c6c7b97d266
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\ERRATUM_CL1152_R9_DENSE_SCORES.md | 7abf6f9cf7c07a1e4d7131c5962858ffa4da28ac191f391ef80aa593ee987fb7
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\REPORT_CL1157_r2.md | 6695066d91b873a535f7210133ee09c7b0877014ffa626a10e61ba041337902d
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\CLAIMS_REPORT_CL1157_r2.txt | f3c1dcad998ad556f07febf395e7214f907a97f610b48ba430a37fd7cb9f7fd5
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md | c1e5a89059c07c86f26923a18c92eb8d27461552defc9b004f4993d9e39da786
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\LANDED_CL1169.json | 72656ee18b4c838f659a2503f18e63404c3bb43438dbd284002e74d8d19f83a7
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\INPUTS_TRAIN_CL1194_r3.md | fde20764bbc627d63b91b5f3103d26d6399508d6ae219927220ad1e90f174b6a
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\CLAIMS_INPUTS_TRAIN_CL1194_r3.txt | 5afb42f11a6997f65ddc26d2563c7ad128b7ff844651b2dc6e1253f869d20790
C19 | sha | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md | 083105e4efa7d1b8d1fa8dffb6ab6456938434a443ad49cda77a799d0750c932
C20 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C21 | sha | T5\cl1090_gate_cl1084_reader_stage_e_return\GATE_CL1090_CL1084_READER_STAGE_E_RETURN.md | d5f897b5d613bac0726da2edd57c7651698ba98cd7e3f1180ccbb9e8fc6b1e8e
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\PLAN.txt | 7c91cf75a8c32833aa22218e6c3f67a02d63217c16b432671fa770b6c4da65f9
C23 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\PLAN_PC_r2.txt | 9f4fa4f24db0cd856a520fc3404f7f84013b5df70018edd8382e31adb9e0f3d0
C24 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_r2.py | d2c54015b28dd03f6670c0a2b09a3f5e4252e1d58626c69e2314b170be37a613
C25 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\check_pc_r2.py | 016ac19e61b42d453c81eeeb2485e005ffc14149d56681579a3dc5996dd84898
C26 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb
C27 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1
C28 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\train_refs.json | 6bded4adb96276c17adfe82783b4007253efda4cb0ecec0df2b25c3ce51ed706
C29 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\pc_r2.txt | fa043f8cf2495e1a6baccf4f0aea7fa62b547b3323c64db22fd30d63037d7d0e
C30 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\PC_inventory.txt | e3cac5bd3f74a65320bd85ebee781da983cf093eff23e508eb92f798a41f6f2f
C31 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\inventory_r2.tsv | c24b7548e709fb9fbee776de21c19178d992fff368625c1148c69f76fe8b49ed
C32 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\BY_HOST.tsv | d7c404346cc0ae7f7e9cfef8e9d3ceefe7efe1500203377de2be91ff45707386
C33 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9359_10.4.42.241\stdout.txt | 029e950f3111c3e353ecc6e65c289847ee40c555847a121104c62e259e8720f5
C34 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9368_10.4.42.241\stdout.txt | ee0e598f2148ac7719c9e7ff7df65932f1453fa997141f509ff8ef26cc821eae
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9369_10.4.42.241\stdout.txt | 91ad7980fedbf839f79150e458e43e0544a6ec6be60faa9891acc51a3d390d6f
C36 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9370_10.4.42.241\stdout.txt | 4db818aec250af1576e40d3044ef79eee896f486c484f92cf6b2ae3defbf53cc
C37 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9375_10.4.42.241\stdout.txt | 38e1b1d8ffcd00e4ae464cbd43b3add11ea6322a7333721dc753eb087dae4739
C38 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\dense_hours.txt | d864767c0ec27845a0ee1e30cf680e60d3999c561032062862a58d4acbd34ba8
C39 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\nd_hours.txt | 9ae8d846905812d0ca569df5eab4f04bf8de6e5401736b8cf422b869f18f7491
C40 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\review_inputs.py | d5425ad8b3ff12673f53eb706bb0d5ce96c3db75408fc9c5de3240643fd8890d
C41 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DenseTNT_E9_REVIEW.json | a46c184cd3f683a15f4ba78bdeb041b8e31aa3809b6d6ee74da2cad2f92711c9
C42 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\NDPNet_E9_REVIEW.json | 59c2c623672813821629b598a6f37b75b2f764a9a90b7a0c19b796b727bc753a
C43 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C44 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_DECISION_DenseTNT_r2.txt | afd3110b0edada15c9b17de3fd802f33b23dbe4e16693b6bfaa7b0d7d655a911
C45 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_NDPNet.md | 5f607f5bd441d3f48d5ef5e8cb2a177acc27b2715009a9a470c98d4ddcfca24e
C46 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_DECISION_NDPNet.txt | 1e2f721fc186d9494b5c16846b76ffc9ab71f558a589c73554fdd4bcbd84b249
C47 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\pre_r2.sh | 02ad51eecfaa48b5d8b0bc10b7e986ddd45fe32ccdec158d6d15422f024cb01b
C48 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\start.sh | 50d5c4616ead7a96c75072e1d3ce131ccffe0c1b626ccc94954b0e2ea266904a
C49 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\access.jsonl | a40e8cbb820aa965e42d4fd91628e1e163af6df66e3c7d02a2ac8ece00c8b88e
C50 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\audit.py | adaedfad2ee6ebd7c74e61da9e4826acc77403b33aecd60be6c25f99b7f21a48
C51 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\audit_result.txt | 0427b25089d8008d6877e35a0389c265e4df6391a6a7872586ae1d51f9d943ee
C52 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\probe.sh | 14355afde7b6ef58f66a34e811aa8bde29fd252c989dff607d04d88471825b5a
C53 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\observe.sh | 1054258903102dad3d937a86a3bea4cc7087e3e947a1a5925877eb1b14803024
C54 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\ready.sh | e6155154f28519e001bbec8001d37896a0fdfd50f31b63f7259c027a15d4f6cb
C55 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\progress.sh | 52cd34a9ed269ebf959f7f0b4b76be481e0b854207f4669df25b7eeea8e74628
C56 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\records\verify_241.txt | 3f1bfd1a7375640c02853c581df53f2426407cff4254ccf5084fd86c56e07e46
C57 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\pc.txt | fa043f8cf2495e1a6baccf4f0aea7fa62b547b3323c64db22fd30d63037d7d0e
C58 | sha | T5\cl1257_womd_first_read_inputs\OWNER_CL1257_READER.txt | e4a51f63a6fcadf013575dc17fdcd64ca08dc4ea2cfefcdc83004c29d050334a
C59 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\prep_inputs.py | c77bf69552b77f778b060db739318de25ea8bc4cf35ad5fc3a51ae4698a393c1
N01 | nocode | 候选参数与验收建议、未运行部分及判断边界，待逐模型裁定。
```
