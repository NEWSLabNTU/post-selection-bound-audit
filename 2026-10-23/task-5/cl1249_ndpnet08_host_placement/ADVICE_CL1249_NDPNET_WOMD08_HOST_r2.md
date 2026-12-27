# CL1249 | NDPNet WOMD 08 正式噪声作业的机位建议（未放行） [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 11:23 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**建议保留 243 GPU0 作原账本路线的首选。当前没有一台机器已经证明 08 能按原登记完成逐动作核对。** 不把 133、139、118 的预测接进 243 的 08 正式账本，不重复挂任务。先收 243 已批的 06 零幅核对证据，08 仍须用自己的证据。本文仅解释依据和排程代价，不签发作业，不改登记。[C02][C03][C04][C07][C10][C13][C27][C29][C31][N01]

## 已核 · 机位和判据 [N01]

- 08 正式生产和原库读回在 243，覆盖 5,858 窗，原库 28,961,202,176 字节。243 可在本机按动作键核对。现有配置指定 cuda:0 和同一 GPU UUID，现场复核了五份程序与配置的摘要。[C02][C03][C04][C05][C06][C07][C08][C23]
- CL275 补充 01 第 19–20 行与 CL428 补充 04 第 207、211、280 行规定，WOMD 的 R 查 N1 零幅六模态前 30 帧，最大单坐标差不超过 1 毫米且首选相同。V 查 N2 零幅全账本，所存动作字段逐位相同，前提不满足须停止判读。CL1201 的两遍 S0 及两窗小测无法代替 V。CL1197 仍是提案。程序退出 0 不能单独充当 R 或 V 的通过凭据。[C06][C10][C12][C13][C14][C19][C35]
- 133 两遍 S0 与 243 的首选均未变，坐标均有差异。139 初检两窗对 243 的首选均未变，两窗坐标都不同，60 帧最大单坐标差 0.007630 毫米。已足以排除跨机零差异。两遍全窗的结果另报。[C27][C28][C29][C33][C34][C36]
- 243 自己的 08 两遍 S0 在前 30 帧也有非零差，最大 0.022821 毫米。早先 243 的 06 两窗 126 行核验用的是 CPU 输出，不能据此宣告 GPU 正式 V 已失败。CL1073 只证明 06 一窗的严格设置重算两次相同，899 行对旧 S0 的坐标与分数仍全有差异，未证明 08 或任何完整 N2 达标。[C17][C18][C30][C31][C32]
- 检查器第 63 行的 bitwise_equal 用 60 帧最大差为零、分数差为零、首选相同计数。判 V 须核准登记覆盖的字段和实际字节。前 30 帧或分数有非零差即可否定对应字段相同。只在后 30 帧出现差异时应分开记录。数值为零的计数也不能排除符号零的字节差异。[C06][C13][C14][N01]

## 已核和估计 · 243 只有一张卡 [C02]

- 台北电脑 12 月 15 日 11:21 收到的快照显示 06 零幅 N1 已完成 30/48 片，下一片在跑，已有服务器端切换程序等 06 N2。N1 配置列 06、07、08，06 N2 结束后按原条件回到 N1，后续正幅另需放行。另在 118，11:19 的 07 N1 等待程序仍等 DenseTNT N2 完成，已核 26/36 片。这是既有授权的单独计算。若两机都产生 07，保留各自来源，不能择优或拼接。本次未动任何等待程序。[C01][C02][C04][C05][C07][C08][C10][C11][C15][C16][C19][C20][C21][C23][C26][N01]
- 粗估按 243 从首片开始的 70,790 秒除以 30 片，含等待与未完片已用时间。余 18 片约需 11.8 小时，06 N1 约 12 月 15 日 23:09 完成。按原表追加 25.9–30.8 小时，06 N2 约 12 月 17 日 01:03–05:57 完成。若 06 正幅获准且立即接上，追加 100.9–120.2 小时，约 12 月 21 日 05:57 至 22 日 06:09 完成。均按电脑台北时间，未计新增等待。初版估时脚本未识别时区格式，用 r2 解析同一份记录。第一稿门禁因同时引用旧脚本和旧输出而拒绝，均留档，现仅以 r2 结果为据。[C02][C09][C21][C22][C23][C25][C26]
- **推断** 延续 06 优先并按上述速度，243 不能同时保证 08 整套在 12 月 20 日前结束。优先守原账本和原判据。若 06 出现登记字段差异，立即报告，不能把原机当作充分条件。若另选 133 做整颗独立基准、零幅和正幅，须先解决同机重复性、基准更换和原主结果的关系，另经科学审阅和负责人签署。换机器或单改噪声端的确定性开关都不能保证复原旧账本。本件不启动这一备选方案。[C03][C10][C11][C12][C13][C23][C27][C30][C35][N01]

```claims
C01 | sha | T5\cl1249_ndpnet08_host_placement\queue243.sh | 3284a68e505cc96eb4ad2857c7745ea72bb6af7be6946c908eb66508da5d2804
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9351_10.4.42.243\stdout.txt | e6c44483ea8510dd4e88c0f5efb0e87a175a7e65b84aabef85d8c81d745ed55a
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\DELIVERY_NDP08_LEDGER_FINAL_20261214.md | a18dd274a46bc9da80f60e302699f41bea53b295731ae6efcd4789388b61a50c
C04 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\config_N1_02.json | 17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\config_N2_06.json | 90931def7626e7acc7b8e16e4da51a538d27f113c6f231b22058b61ee76edc74
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | c9eee9ec911438119868dfe3567a9922a98f8402a8e1738e632000c74a21ced3
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\ESTIMATE_N2_06.txt | e1bc8cb9758fcb152f01cc4a74d7ecb45e659bd4768d87a8b4d8befb011ed8bd
C10 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\APPROVAL_CL1199_NDPNET_07_N1_118_AND_06_N2_243_BY_SHA.md | 76376b921e11dd163f0321f88a66b793a8fbac9c0c29cc2c14aba7fc0dba5a2c
C11 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C12 | sha | T5\cl1197_proposal_ndpnet_zero_arm_criterion\PROPOSAL_CL1197_NDPNET_ZERO_ARM_CRITERION_v0_1.md | 260af089792d12328a1ada0a4a0e89034393e60ca7444b592054fd3099b20bab
C13 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C14 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1248_queue118 | 8fcc59b02d76ad5a93ca1ceb74084ed2a80782cf1bfed0a6c0d75d2ee95a68e3
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | cd06588900edd0b2d9904ba9b43f02a839a8256a887b60304e20902971fba897
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | b4ac1e190e9caa521e3442e3a982ff8a1e242fc99d46738758ac21f20ee99755
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\test243_switch_02.sh | fd9377ae7fe6beb3069c1d1e4c31c86d08b2b508d7e69617bb61d5dfbb56e7e4
C19 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\APPROVAL_CL1185_243_N1ZERO_FRAMES_118_PLAN.md | 2eb0dfa94d14e238ab708921ce382a5f2214094a434a450436d8db27daa3bde6
C20 | sha | T5\cl1203_keyan9_scheduling_and_receipts\round118.sh | 8dc2f96cede2e94aa09049c459b14ab603fbf811992bb3312c64b35799455d01
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9351_10.4.42.243\meta.json | 54d70dae7415e4fb9947e3e6b5f25b5eb83839fcd7328b513fc79f8b3391f89c
C22 | sha | T5\cl1249_ndpnet08_host_placement\queue_estimate_r2.py | 0cdabef5dd3d2232a2f102d1ded4d57b1598f865cd349fbdb928d142484070b3
C23 | sha | T5\cl1249_ndpnet08_host_placement\QUEUE243_ESTIMATE_r2.txt | 5e5ae1c370918f863a1c6e12c60aa5446fe60e8be0cba72fbce67cb9aade04cc
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\watch25.txt | 35cbd7cd1cd227da134a2caaac4879d1d43993270c63651951d3f59cbc7b8193
C25 | sha | T5\cl1249_ndpnet08_host_placement\gate_ADVICE_CL1249_NDPNET_WOMD08_HOST.txt | c6d9bb38aace7c0f8fb853e9916af5a3e08fa99175682f43da7353d66516e963
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\shards\SHARDS.json | c21700d46264847466f0b612b5eda1f698b081d9f0ee08b2e73a0eb465569967
C27 | sha | T5\cl1248_cross_host_numerical_status\GATE_CL1248_CROSS_HOST_NUMERICS.md | 27254c9cf2b9c34df64220fc4664d81c570b154b8a789a2ec61d8c22392c0818
C28 | sha | T5\cl1248_cross_host_numerical_status\CLAIMS_GATE_CL1248_CROSS_HOST_NUMERICS.txt | 0bdc9416c21f622e7a2d6ac2263c33e79fa51498d96260ee3165e1dda6ee0cfd
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\watch5.txt | 7b3da0411b4d6db7a514443170917eb44eff6e3702f49deac09979ef91792e45
C30 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | f009287085ccecd08a57979d3eaf5610de88a5aed2651179877dafd49027ac08
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | 4760b0710e22c323082309edce3f982721dd90a1f6ec3e58d9900def66fc6b33
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\DELIVERY_CL1167_243_NDPNET_REPEAT_20261214.md | b0b9fbea7a857725a33ae3c85f8b802857f0b9b9eb1d169386e774c3054737c7
C33 | sha | T5\cl1246_recovery_queue\SUPPLEMENT_CL1246A_NDPNET_139_D_RELAY_r3.md | eb1e98ebe7ceba1788c8e301b002e882e83642221a2f658b043d62177d8a735e
C34 | sha | T5\cl1246_recovery_queue\CLAIMS_SUPPLEMENT_CL1246A_NDPNET_139_D_RELAY_r3.txt | 3528744597e6d20839bd44b2ee7f0f4aa71e7e3e5f5c4e19eb0d24f7365ad63f
C35 | sha | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139\DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.md | c31cd53e7d7ee0a8bac31462bf9178af3cd333d5ebabc2589a40b6589a1b428e
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\src\read139.py | 96c70c38b4d775f547781a5237a7e3417bbc30e1786e72d54aae39de62076d62
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
