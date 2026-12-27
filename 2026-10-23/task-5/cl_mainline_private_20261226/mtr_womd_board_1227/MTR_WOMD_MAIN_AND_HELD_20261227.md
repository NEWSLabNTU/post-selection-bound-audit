# MTR WOMD 正式主表与保留项名单 · 负责人内部交付 [C1100][C1110][C1111]

Tier 1 - 错读列或把保留格当成零会改变判断。原件保持全精度，按回执和列名复核 [C1112][C1125]。
Action: none
台北 2026-12-27 09:12。研究规范第 07 版。仅交本人。本件更新此前的取件停报，保留两次超时原证，不改首读结论。速度接口另单 [C27][C910][C1100][C1101][C1102]。

**三颗合并后，S 相对 N6 的 Top-1 ADE 减少了 0.591 mm，原 95% 配对区间为 [0.226, 0.961] mm。** 逐颗点值同向，06、07 的区间全正，08 的区间跨零。合并区间上端仍低于预设的 Δ，不能称达到该阈值 [C1110][C914][C915][C923][C925][C926]。

[全精度主表](../mtr_womd_main_held_1227/handoff02/MTR_F_MAIN_PRIVATE.tsv) · [去重保留项](../mtr_womd_main_held_1227/handoff02/HELD.tsv) · [本机独核输出](records/review_mtr27.txt) [C1110][C1111][C1125]

## 正式分支 F，单位 mm [C1110]

正数表示相对参照误差降低。每颗同一组 5,858 窗，取前 30 帧。表内为点值和原 95% 配对区间，显示到小数点后三位。合并先在同窗平均三颗，再用同一套 20,000 次场景重抽估计区间。逐颗等级和阈值在原表留空。这里的横线表示该项没有原定等级 [C301][C914][C915][C917][C923][C925][C926][C1110]。

| 改善额 | 06 | 07 | 08 | 三颗合并 | 合并等级 | 依据 [C1110] |
|---|---:|---:|---:|---:|:---:|---|
| B · 评估集折外校准相对原生 | 0.417 [0.006, 0.831] | 1.518 [0.845, 2.177] | 4.101 [3.126, 5.060] | 2.012 [1.543, 2.487] | — | [C1110][C914][C926] |
| W3 · 训练表校准相对原生 | 0.707 [0.282, 1.134] | 1.595 [0.785, 2.400] | 4.346 [3.236, 5.455] | 2.216 [1.656, 2.782] | B | [C1110][C914][C926] |
| W4 · N6 相对折外校准 | 0.256 [-0.149, 0.661] | 0.403 [-0.001, 0.805] | 0.282 [-0.182, 0.754] | 0.314 [0.006, 0.613] | C | [C1110][C914][C926] |
| N6_S0 · N6 相对原生 | 0.673 [0.094, 1.253] | 1.921 [1.170, 2.673] | 4.383 [3.294, 5.471] | 2.326 [1.778, 2.886] | — | [C1110][C914][C926] |
| W2 · S 相对 N6 | 0.535 [0.030, 1.035] | 0.645 [0.245, 1.046] | 0.594 [-0.209, 1.396] | 0.591 [0.226, 0.961] | C | [C1110][C914][C926] |
| W1 · S 相对折外校准 | 0.791 [0.244, 1.338] | 1.049 [0.572, 1.524] | 0.876 [-0.018, 1.779] | 0.905 [0.451, 1.366] | C | [C1110][C914][C926] |
| S_S0 · S 相对原生 | 1.208 [0.515, 1.905] | 2.567 [1.775, 3.354] | 4.977 [3.674, 6.279] | 2.917 [2.264, 3.580] | — | [C1110][C914][C926] |
| B_minus_W3 · 两校准之差 | -0.290 [-0.683, 0.107] | -0.077 [-0.452, 0.297] | -0.245 [-0.700, 0.197] | -0.204 [-0.521, 0.108] | — | [C1110][C914][C926] |

原表 Δ = 2.5302630265062342 mm，取三颗原生均值的 1%。m = 2.49146516488423 mm，按 07 原生均值的 1% 计算。W4、W2、W1 的区间下端均大于零，上端均小于 Δ，原等级 C。W3 的下端大于零，点值小于 Δ，区间上端覆盖 Δ，原等级 B。B 这一列的校准量与等级 B 分开读 [C1110][C915][C923][C925][C1125]。

## 保留项 [C1111]

| 原字段 | 原类别 | 含义 [C1111][C342][C1126] |
|---|---|---|
| `profile/12b/C` | `small_cell` | 证书分支的纵向误差分层存在窗数不超过 4 的格，按原规则保留 [C1111][C342][C925][C1126] |
| `profile/12b/F` | `small_cell` | 正式分支的纵向误差分层存在窗数不超过 4 的格，按原规则保留 [C1111][C342][C925][C1126] |

验收码 2 对应的实际名单只有上面两个去重的字段与类别组合。各自可对应多个小格。本次没有取具体种子、层、格数或样本数，不补零。主表八项在逐颗和合并各行均有点与两端，未受上述局部保留影响。原批列明的 07B、08B 披露与 08 C 父进程尾检记录仍保留 [C301][C342][C617][C906][C952][C1110][C1111][C1125]。

## 第零步、验收与前提 [C1103][C1104]

- 原岗核派发及有效回执共 56 项，含执行件三份。连接确认第 12745 号台北 09:10:15 至 09:10:16，取件第 12746 号 09:10:30，均为原口真实退出 0。前者两流空，后者错误流空，原岗在 09:10:41 复核五份独享文件及回执，普通日志没有两条结果流 [C1103][C1104][C1120][C1121][C1122][C1123][C1112][C1113][C1114][C1115][C1116][C1130][C1131][C1132][C1133][C1134][C1135]。
- 站端只读同批联合退出、验收、出口和主表四件。程序依原设计核批次、时间、实际退出和主表摘要。没有站外预先保存的独立主表摘要。本次未读标签、逐窗记录、补表内容或速度，未重跑评分或重抽。首次读取与联合步骤据第 12741 号及已签版本，原计划和替身沿用既有核收 [C92][C116][C301][C920][C952][C1013][C1101][C1103][C1112][C1115][C1125]。
- 统筹在本机核回原始流与主表字节、两列名单、来源和接收凭据。按原容差 1e-7 mm 核四行的五项点值恒等式及八项合并均值，另核 32 组区间顺序和四个原等级。区间直接引自原表，没有用边际区间相减。脚本先定后跑，前后摘要一致 [C92][C914][C915][C1110][C1111][C1112][C1124][C1125]。
- 前提按上述行引，读数以原件为准。统筹从本轮开始至原岗读回凭据，扫描本会话 58 条命令及 3 条文件变更路径，破坏性词命中零。工具内部、脚本体和转交的执行不在该文本扫描内。后续为本机底单、来源复核、文证与登记。会话等待工具曾未返回状态，未据此重发或判断远端状态 [C1140][C1141][C1142][C1115][C1135]。
- 原岗的命令底单、前提与扫描覆盖 17 次调用，33 处词匹配来自已准连接命令及其检查、旧超时字样、扫描器的词表及说明。原口实发两次分别为连接和唯一取件，普通日志仅按编号核，未见额外作业 [C1150][C1151][C1152][C1153][C1120][C1115]。

SUPERSEDED-OK ssh_log.py 此为执行岗指定的原 241 包装器 [C920]。

```claims
C1013 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_after_timeout.py | e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89
C1100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_RETURN_0905.json | b5af63b9c44727bece5a2c3da9621449ed6ca4f646c47443c0211c8689f75581
C1101 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\MTR_WOMD_MAIN_HELD_STATUS_20261227.md | d7a861a5216d0e437ec7b96a6ac5bb5e2aba41147a0dbd2c3f6a61318aa9bdf2
C1102 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\CLAIMS_MTR_WOMD_MAIN_HELD_STATUS_20261227.txt | d919bba3450fe14431358797d68797f9d56aed96fad06e5e1a498cca2b0a8ce9
C1103 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227.md | 05d3dbb169471eb3abbff85e245c2414996c687bf017aafd8eed63d5ec70f35a
C1104 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227.txt | bc2800cf6e430f069de3a15c92a31457be244bfeec94a7c0a7b3c3534c68baab
C1110 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02\MTR_F_MAIN_PRIVATE.tsv | c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b
C1111 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02\HELD.tsv | 3f4ae5e817c2dfd6dce35459b530479a037af5843ca507335256ab65aa657aeb
C1112 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02\proof.json | f60f115cb83bd4f6c0374fe104759a3d288b03ff2ddc6f61de1908e8dac06c2f
C1113 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02\stdout.txt | 001b047a98bd2e2261c0dacbf1cb73839f5243454d69375a535590f4dd14dc68
C1114 | sha | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1115 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12746_10.4.42.241\meta.json | 42f9e408f21f82ec2a34db6d4177a4a0c4c4e157b88f2f5598d233f645eeba99
C1116 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12746_10.4.42.241\request.txt | 11647a1e68e84e39e0ba84df4f4175b3bf2edcfee31007848baa2d32c2d284d3
C1120 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12745_10.4.42.241\meta.json | 71e4ba0da8c3885a230ae6a3a0d1c9aabe4480a85c314bd523347be4ea1c5d2d
C1121 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12745_10.4.42.241\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1122 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12745_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1123 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12745_10.4.42.241\request.txt | c29f92f41afdc924c2b74fe9d16ac889b8f61271575d3cb83079aaef4aa795e6
C1124 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\review_mtr27.py | 1ce2a22ec41569d52c914b4a0e92bcc03252e1ce839bcc20efbe824fc99309e0
C1125 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\records\review_mtr27.txt | 4d6da3179af753354af7f2c0d6f64e8667e2c5e5115f93ddf121124478ff80ac
C1126 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\profile39.py | 48694d42d84f30e17f180f213e25927265b3bcfbb831e341363ff232386db549
C1130 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\before_restore241.py | fdb172666ed1a85c779ca6a044ee2f5e66891a245ae4e270d7e1dc240ba74e27
C1131 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\before_restore241.txt | 4592ee6d6dff70cdc307e63210cb89e9565d7e7fde678ff4cf058f785f32b0c6
C1132 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\link_restore241.py | a57d9642cce287698bc23759d953c0aaef5dae303e3f1d64410691cf939631ba
C1133 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\link_restore241.txt | f7ddb65965d71944219405426d2936a76b79e8d06c18eda9c5234049796288ba
C1134 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\receipt_restore241.py | d4feb43bf6a7b3b47759ed67c84b1d9b574a48653c9e96c3eb897a2d97663112
C1135 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\receipt_restore241.txt | 0940bfa6c43a00576d6f33de71f32591e3a603ecc77ad0b141a8812ed8c9b3fe
C1140 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\records\own_after27.jsonl | fac3dc5b993cab06ca5002a47e9a37af97df3283216c9790ebeb4ce905a0fbea
C1141 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\scan_after27.py | ab987e8e9c3d08d05e5d39f617a7979609217cd4b87449c4ca87881e2fc89835
C1142 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\records\scan_after27.txt | a2c968b9985dba36b7e191f1969cbf8d745652b27af969dea2cd409b8e6b2d2f
C1150 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\scan_restore241.py | 67de50112f155ab509c7199a5a3f171d18a0412252eb5c713ae497d4d1ae4c02
C1151 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\scan_restore241.txt | d03ee625c1774f8c78295d20be8cd8bae7fbaa55e1b236118ad656116371554a
C1152 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\premises_restore241.tsv | 252327bdcb9e992b17ad5f1eb0cfc31cba6ddad0becc0a26b06a7d899cc64ec5
C1153 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\calls_restore241.tsv | 478ee00d12b91a743523e2424e7f18805c4f0af454ef7829c20e8577415ce32a
C116 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C301 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12741_10.4.42.241\stdout.txt | 8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7
C342 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_extra42.py | 9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0
C617 | sha | T5\cl_mainline_coord_resume_20261226\takeover\POSTJOINT_REVIEW_20261227.md | d7c33cd5f6a7491536091bba7ddad08af61aebcd72d150ae5121b677d8a37745
C906 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3
C910 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MAIN_HELD_20261227.json | 83a2eaa53ac094ca50d633d8158d7ae23d3a830ccdeb61818f5a2c828cfb10cb
C914 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C915 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C917 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C92 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\RELEASE.json | c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9
C920 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C923 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\three_r3.py | 2c4fe68a642d48f90eb33d36923db20a8570bb67cb66a217a8c5d50102da8d38
C925 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C926 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\independent.py | df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9
C952 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\request_held.sh | 72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3
```
