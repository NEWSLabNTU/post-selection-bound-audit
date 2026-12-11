# CL1001 交付 · 种子 20261007（P1–P5）
Tier 1 - 本交付只含合成排练和未签文件，不开任何开发目标；错在这里，只影响审查与签字所依据的材料 [C01][C46]。
Action: none

## 0 结论

07 的 P1–P4 全部按计划通过，P5 未签文件 r2 已过 v6 gate，状态 UNSIGNED / HOLD，先交审查 [C46][C47][C26]。
本交付没有开真实开发目标，没有签字，没有日志预留，也没有跑真实锁定 [C01][C26]。
08 的链于 19:30:34 启动，08 另行交付 [C08]。

## 1 计划与 step 1

验收计划 A 与 B、补遗 01–04 都在对应检查首次运行前写好并记下摘要 [C03][C04][C05][C06][C07][C08]。
step 1 在 142 上读到 07 的 DELIVERY 各件摘要一致，两本账各 5,833 个文件 [C09]。
241 的 step 1 读数（df、挂载、06 根目录模块）见 #6229 [C10]。

## 2 P1 种子绑定的模块集

07 模块集只改种子常数：根路径、解锁种子、绑定种子、formal 摘要、检查点摘要和生产报错文字，以及 verify_pair 的错种子值 [C11][C12]。
静态检查 PASS，两个单字段应失败用例都被抓到 [C12]。
运行时应失败用例：07 模块集在生产 A1 运行中拿 06 的 formal 账本，被拒，报"production requires the registered 20261007 formal ledger and checkpoint" [C29]。
build_seed_bundle r1 因我自己的成员数断言写错而停，改 r2 后重建，原输出保留 [C14][C13]。
部署经直连管道（部署脚本超过 1 MB），35 个成员在 241 逐个核对 [C15][C02]。

## 3 P2 成对输入中转

formal、certificate、回执三部分从 142 经 PC 内存流到 241，PC 上只留清单和批次回执，接收端逐文件核对 [C16][C17][C18][C19][C20][C21][C27]。
relay_seed r1 漏了 compare/DIFFERENCES.jsonl，r2 补上，差异文件见 [C23]。
disposition 三件（decision、investigation、owner）按裁定原样复制到种子根，复制前后都核 SHA；relay_disposition r1、r2 是我自己的路径和目录缺陷，241 上未写入任何东西，r3 才完成 [C22][C24][C25][C02]。
应失败用例：06 的 RANK 配 07 的 formal 账本，被拒，日志不变，无输出 [C30][C31]。
cache、组图、F3 来源、匹配窗口来源和登记沿用 06 的绑定，因其生产者没有种子输入；逐项对照在对照附件 [C48]。

## 4 P3 生产 A1

07 的生产 A1 在 241 上由 07 的 formal 账本算出，没有打开任何 H5；A1 文件摘要与 06 生产 A1 相同，匹配身份摘要也相同 [C45][C28]。
原因：窗口集合相同，A1 内容不含种子相关字段 [C45][C48]。

## 5 P4 全对合成排练

链（CPU，nice 15 / ionice -c2 -n7，一次一个进程）：15:56:58 开始，16:32:26 结束，五步返回码都为 0 [C41][C75]。
打分在 bwrap 私有视图中运行：16:37:03 开始，19:27:34 结束，19:29:54 SCORE_DONE [C39][C40][C76]。
bwrap 版本 0.6.1，完整命令行见 #6313 的 BWRAP_CMD 段 [C37][C38]。
视图只把三件 disposition 副本只读映射到原 /tmp3 路径，其余顶层目录按原路径绑定；跑前跑后主机上 /tmp3 都不存在 [C38][C36]。
写入顺序、读数（2,915 窗口）、两本账的覆盖、分数与半径回执、主备一致全部 PASS [C44][C33][C34][C35][C42][C43][C32]。
三个应失败用例（06 的 RANK 配本 formal、passed=false 的 F3、06 的 certificate INDEX）都被拒，日志不变，无输出 [C30][C31]。
合成 F3 通过，主备一致 [C32]。

## 6 P5 未签文件

文件：`p5_s07/UNSIGNED_CL1001_S07_F3_AND_SCORING_r2.md`，回执在旁，PASS [C46][C47]。
内容：两节（F3、打分）、静态绑定表、对照附件、留空的释放字段、06 第 70 行一次性规则原文、三条打分条件、两份解锁草稿和两份请求草稿 [C46][C48][C52][C53][C54][C55][C56]。
请求草稿与 06 的已接受草稿相比只改种子相关引用、留空释放字段，并加 decision 引用 [C56]。
r1 被 gate 拒（两条旗标，都是我生成器的问题：nonvalue 声明在无 Kind 的文件里不认；句末标签落在句号之后）；改生成器 r2 后重生成，r1 及其回执保留 [C49][C50][C51]。

## 7 补充 01（主线不受影响）

P7 移植比对在 PC 与 241 都 PASS [C61]。
06 的 P8 合成排练：拒收用例正确，anchor 通过，2,915 窗口，NA 0 [C62][C63][C64]。
07、08 的 P8 尚未跑，主线优先 [C65][C66]。

## 8 披露

1. 状态读取间隔两次低于 15 分钟：14:13 一次（补遗 03 已记），16:21:19 一次，距上次 7 分 40 秒，均为只读 [C07][C58][C78][C79]。
2. 判断点：S03_INPUTS.json 里 06 的 formal_sha256 字段保留（无模块读取）；06 的 run_cl807.py 和四窗口成对夹具原样保留；verify_pair 的错种子值在 07 模块集里由 20261007 改为 20261006 [C11][C12]。
3. EXPECT（1.93 MB）和部署脚本都走直连管道，未进 ssh_log 请求日志 [C57][C15]。
4. bwrap 方案按裁定执行，探针见 #6239 [C60][C02]。
5. 新派单 `DISPATCH_DELTA_WF_LOCK_REAL_RUN_20261207.md` 已在任务文件夹出现，脚本摘要与它引用的一致；我未据此行动，等负责人在对话中交给我 [C69][C70]。

```claims
C01 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 9149c9212462bd5504e3aed684e3346a774948622ba016214efcc2cebc6bc36d
C02 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_RULINGS_IN_CHAT_20261207.txt | 8ca333b718d6d82b4758dc58fca72b71f3e589b38d0a736c59c4debac9481d4e
C03 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/ACCEPTANCE_PLAN_CL1001_PART_A_r1.md | 3dd467406c3196f98b8d665482a9e1c78c8235bca3537d595cecdaf590a98939
C04 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/ACCEPTANCE_PLAN_CL1001_PART_B_r1.md | 8d749d91d90846687cd66a07289e914b8bd57a1da52a1603a911d42bf4273c3e
C05 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/PLAN_PART_B_ADDENDUM_01.md | ab51e5137a54cedbdb41e4e08dae05a594d726431573d54b78e21d766fac006d
C06 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/PLAN_PART_B_ADDENDUM_02.md | ba199d3a49d2697998fb2ff5fa9e631d238589c38a75b2276012509f81b44a6f
C07 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/PLAN_PART_B_ADDENDUM_03.md | 6010b30204ab4e44c0517306862d9ffcc05f2227ba90e44597ae6494e2790178
C08 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/PLAN_PART_B_ADDENDUM_04.md | 9437eb7c1353859881907cf853e990ced294139f3c1c8a7fe22b49215e64b613
C09 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/STEP1_142_RAW.txt | 04a8a49d476cd519e5ac00c955c24a74a284590416b1cad9d2d13a7447d9953a
C10 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6229_10.4.42.241/stdout.txt | 1197a02fcfd7009ec6de0553f65490fa25046814d6c1d5a8bdcf136838c3d961
C11 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s07/P1_DIFF_vs_06.diff | 6b48643f503149a816418f05c8f718b2032cb42a03efb8f0ecd803ec078f2509
C12 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/P1_STATIC_s07_OUTPUT.txt | 94ebf2520cf750302d8504de968ddf954f827781c0472b28770b6b7b7514ca36
C13 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/BUILD_BUNDLE_20261007_OUTPUT.txt | 5b9d0e8e5b61649a05ca589212b5b765dd0aa579b878bc9e15540c9c25bec0b6
C14 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/BUILD_BUNDLE_20261007_OUTPUT_r1_FAILED.txt | 1b971b45a9af5602c910bc6be86cc5f558e449c9fbe8e521c724653a5e2a8f68
C15 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/SEND_deploy_s07_01.json | 6f1514a3862b71c8db5803842ec7094353fbc74b5feb5c9344425a78f911d494
C16 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s07_formal_MANIFEST.txt | 769e46574545175362ca05407eed2e79648659f2b52edeea1a1329fbf19e343a
C17 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s07_certificate_MANIFEST.txt | 979d40bd718599ea2363f58cecf6f9ef21f42edd5e1877d50c7043f0decb69ac
C18 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s07_receipts_MANIFEST.txt | 04a44deb47909bbce85311266c8b2b33cebed3649698dd4345b6614e4e0c0d5a
C19 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s07_formal_STDOUT_01.txt | ddecba398d861175475bb1f459c92b8dc7e5055c86ca656b146fd035fc1f0abc
C20 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s07_certificate_STDOUT_01.txt | 0112db602413924970fcdfc9c1b66dc00bde58c793b92e2d96d94b2b699528f6
C21 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s07_receipts_STDOUT_01.txt | 9d91b0dffc75edc74c867e45c5e6cb7055a4a5d8a32f07c14066a65989d5a70b
C22 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s07_disposition_r3.txt | 7b05afba5f35b247121c21e09d1d27c4975761cf1367040a05b0514a67362460
C23 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_SEED_r1_to_r2.diff | f9149303396507cfa2810ad2f0a5cac3c32d04fab3e6901aec2a1d4bd4c28591
C24 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_DISPOSITION_r1_to_r2.diff | ac2614835b099798ebe362538b8072682c99b0df7bf2c025d7e87c057be49df6
C25 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_DISPOSITION_r2_to_r3.diff | e7cfa9e8c85c23080af3f33e3fd6b32fb6e6b70e99bc2b1bfcdb2a09edb46c11
C26 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | ae9a69110e0ed9dfb705f562180683679ca23deb717e95bebda6868937780cfc
C27 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex RESULT inputs PASS | exactly 1
C28 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex PRODUCTION_A1 5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9 identities e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35 | exactly 1
C29 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex P1_RUNTIME_REFUSAL caught ValueError: production requires the registered 20261007 formal ledger and checkpoint | exactly 1
C30 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex REFUSAL .* log unchanged and no output | exactly 3
C31 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex CHECK mustfail_.*_refused .* PASS | exactly 4
C32 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex RESULT rehearsal PASS | exactly 1
C33 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex CHECK read_counts observed=\[2915, 2915\] .* PASS | exactly 1
C34 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex window_coverage observed=\[2915, 2915, true\] .* PASS | exactly 2
C35 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex primary_equals_backup observed=\[true, true, true\] .* PASS | exactly 2
C36 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex CHECK host_tmp3_absent observed=false expected=false PASS | exactly 2
C37 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex BWRAP_VERSION bubblewrap 0.6.1 | exactly 1
C38 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex ^bwrap --tmpfs / .*--ro-bind /home/thsxw/cl812_s07_rehearsal_01/pair_01/disposition/decision.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01/decision.json | exactly 1
C39 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex END score_bwrap rc=0 2026-12-07 19:27:34 | exactly 1
C40 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex SCORE_DONE 2026-12-07 19:29:54 | exactly 1
C41 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex CHAIN_DONE 2026-12-07 16:32:26 | exactly 1
C42 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex INFO formal receipt sha256 bd0e6612cf0f3943cf5b4cd53fb0801ad56d921c2e153d7aec2978719960d1bb radii receipt sha256 af8d5ec2d148268f48c7f6605813b8abda9336218e5543be91dc11d9bf4e95ff | exactly 1
C43 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex INFO certificate receipt sha256 33de99ee57eea7d91a9c3f65a632a5e17842daac32447d0db037c36a13071a2d radii receipt sha256 afdad53e09b5b9dcff8808c424edc2c9de914fbf91a688be72263074e5670304 | exactly 1
C44 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex CHECK order .* PASS | exactly 1
C45 | output | cl131_post_seed2_tools/phase_b/ssh_log/6313_10.4.42.241/stdout.txt | regex INFO production A1 sha256 5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9 06 production A1 5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9 equal | exactly 1
C46 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/UNSIGNED_CL1001_S07_F3_AND_SCORING_r2.md | 0881bd55aaec6fb78b61e0977a3377268b7877745e7338c7a94dca52fd9a9ee4
C47 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/CLAIMS_UNSIGNED_CL1001_S07_F3_AND_SCORING_r2.txt | 5acb6a26ec7c4b560596021a35eade78abc55d31f94429fd478c3a11a326938d
C48 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/RECONCILIATION_CL1001_S07_r2.md | 8c4a3ee0f08e0700459c77cc67f1dfcbae8e686b803cb06170259b5d5919e07c
C49 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/UNSIGNED_CL1001_S07_F3_AND_SCORING_r1.md | 03916b8820506a576e415fb566044dfad60679df7846a8196e249c59352eea88
C50 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/CLAIMS_UNSIGNED_CL1001_S07_F3_AND_SCORING_r1.txt | 61c298f0f2ce01d0ca694edfd9ea672665de9e6e065b6b75ad5cd61e68226ff7
C51 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/MAKE_P5_DOC_r1_to_r2.diff | 39573392864cc59380f0a35ad3318754a85970d0cf0dadeed719916bc4f84d85
C52 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/F3_REQUEST_DRAFT.json | ee98f3f1d1eefc0e98696b0dc84de011541c529037869841c7c93e17dbca7f90
C53 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/SCORING_REQUEST_DRAFT.json | ed973303af3bb3ba02e1418ead9fa3f316dee2a5ae474eec972faa61a63d73a6
C54 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/minimum_usability_gate.unlock.DRAFT.json | a63ed592712e639b0109a5320f5e011fc566c1a79cee4ec579ebce80e2273928
C55 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/scoring.unlock.DRAFT.json | 074d38d605c6f89ec95cb78542cd0c50778fccac3374c8a091bda4b2e3656735
C56 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/P5_REQUESTS_DIFF_vs_06.txt | b6ced858d458ca8b307fbc1aa91777b2e5480d590f64fc194490f44c7549acb7
C57 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/SEND_upload_pipe_s07_c.json | 196f5577bf8b5a156b8b5af83e863e7590b4099aa937043b02eba7182552a3fe
C58 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/STATUS_INTERVAL_SLIP_02.txt | 9da928cff7f8529007f43cb1c44c16ecaed958254a149c7c7b120f979245bb36
C60 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6239_10.4.42.241/stdout.txt | b80b03c4642474f35ec9f9f4e7adfb2234963bd882ba06dceb4034145b3e46fe
C61 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/P7_PORT_TEST_PC_01_OUTPUT.txt | 64caf6155d9c8f880c2dbceb4f9d8d181fe84add22b7a7a7b0602199e74aa3db
C62 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6269_10.4.42.241/stdout.txt | 600d3b393aab3f28593cd9bb4dddf972ad8c1f285869376279e8e92e7eb0eba7
C63 | output | cl131_post_seed2_tools/phase_b/ssh_log/6269_10.4.42.241/stdout.txt | regex ANCHOR passed: windows 2915 NA 0 | exactly 1
C64 | output | cl131_post_seed2_tools/phase_b/ssh_log/6269_10.4.42.241/stdout.txt | regex ^REFUSAL ok$ | exactly 1
C65 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/PLAN_SUPP01_PART_1_r1.md | 5d3400f955cff196c5efa578940ecef8a3bc9e883686b0c58aa7d7929cbc49b3
C66 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/PLAN_SUPP01_PART_2_r1.md | 6f6eade828e3af52858b207c3c6754da75c756024c63a6fac91adf59a5d61aa4
C69 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_DELTA_WF_LOCK_REAL_RUN_20261207.md | f0ad147007a7a32167adedb6b429aefad141ab82c11d958f534feb30454af7b2
C70 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/delta_wf_lock.py | 0f2ec47ce3b2768c03f7ff23df55b637e3ab1c0b1929e815c4cacb0472184e4e
C75 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/chain_s07_c1.sh | 9245586184d73895f3f76846328c2bf183c6a2c9fcd3ca94e9a2a896b235c186
C76 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/score_run_s07_s1.sh | 90cab95f9c0393e53cc69198a498201e9ccd4e189fe38e8e254b6d5ca41f20bf
C78 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6274_10.4.42.241/meta.json | ff2ed1df86522cbed695b61a77e7a54383d4beebb1c1e5d1a8170549abd38154
C79 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6276_10.4.42.241/meta.json | 339a15494a727287e2c42b70285699e41234b83fadd831a9062bbaf4b13321f3
```
