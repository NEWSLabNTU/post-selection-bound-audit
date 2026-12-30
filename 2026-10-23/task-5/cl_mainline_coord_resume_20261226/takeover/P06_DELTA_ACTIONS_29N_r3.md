# 241 两件原岗发前差异处置 [C5800][C5985][C6026]
Tier 1 - 两件独立，工程差异由统筹裁定，旧请求和失败证据保留。不得把观察当评分 [C13][C27][C1800][C4038][C5806]。
Action: read-only
台北 2026-12-29 13:23。仅 118 原岗，本机原 29n 目录另存。第 07 版两技能和 v4 先第零步，每项发前核本单、各自原单、原版本和回执，原日志权限、原号唯一、无撤回、无在途冲突。前件不改。两件先后共用一个短口，先办额外盘，盘未核也不影响本机修订。仅核定的两个具体请求各一次，接站前后报号与真退和原件。任一异常、歧义或证据不符保留原件、当项停报，不重发。长作业不动。禁开启任何研究数据、实际装载、真值与共用日志。授权不包括正式判定、评分、搬账和实装 [C13][C27][C1800][C3895][C4038][C5525][C5800][C5806][C5840][C5985][C5986]。
1. 额外盘。前检误把授权原文“原 118 岗”抄作“118 原岗”。人、用途、命令和有效期均同一，前检没有发站。批准将原检查程序只在 scope 一行改回原文，appointment 不改，另换程序名、自摘要与输出位置。只补此处，先留差异和原证，在原输入按全部原预期重核一次。核过即按 C5985 唯一命令，仍须台北当日 14 时前，原次数与原限制不动。盘的本机程序不改，原审批摘要及时间不改 [C4038][C5941][C5971][C5974][C5985][C5986][C6031][C6032][C6033]。
2. 07 包内软件。原候选漏登记文件边，路径换件却回零，保留拒绝、诊断、差异。批准把 C5460 第 145 行原字节插入 C6021 原第 127 行前，另存同目录 P07_VERSION_29N_r2.sh，恰为 7004 字节，统筹预置原字节 [C6038]，预定 ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5 。其余字节不变。验收器另名仅改指向、程序摘要、自摘要和新输出，保持原计划与原正反例、预期、先核和回读，再验一次。特别核 changed 应为退出 5 与 path_change。逐文件与旧值比对，核只有一行插入，15 个目标限原 07 软件。全部过后才可执行下一条，不等待 06 判定或评分 [C5460][C5806][C6021][C6022][C6023][C6024][C6025][C6026][C6027][C6028][C6033]。
3. 台北当日 14 时前，确认前一个短口已退、本号仍未占，按 T5 唯一命令 python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P07_VERSION_29N_r2.sh --timeout 90 。首句只取设备帮助，原账户和解释器下仅核 07 既定十五件部署软件字节，拒绝换件与别名，不导入包，也不取其他文件。原口记录本次 07 静态摘要与状态，期望双退出零、空错误，实收后逐件核回。07 载入、独立安装来源与四笔顺序不因此改变。两项交完立即还口，不使未过件影响独立工作 [C3895][C4038][C5833][C6021][C6024][C6026][C6028][C6033]。
SUPERSEDED-OK ssh_log.py 仅用原 241 行政口，原包装器审计范围不变 [C3895][C4201][C4756]。
SUPERSEDED-OK extra01.txt 与 extra01_status.txt 分别为原输出、同次退出旁证。首稿漏标同名前缀，保留拒绝，原命令与范围不变 [C5974][C5975][C6035]。
第二稿仅绑定了计算预期摘要的记录，文证未认预期值；本版已把同一修订字节单独固定，供 118 岗原路径独核。旧版均未签发 [C6037][C6038]。
SUPERSEDED-OK CLAIMS_P06_DELTA_ACTIONS_29N_r2.txt 仅为第二稿拒绝证据 [C6037]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C4756 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AB_WATCH_29K_r2.md | eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801
C5460 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a
C5525 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C5806 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C5833 | sha | T5\cl_mainline_mtr_nuplan_dev_20261226\GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md | c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8
C5840 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2
C5941 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12823_10.4.42.241\stdout.txt | 9fc306f978b9e74a133fce54a2fb3c3d75512c8304f1d550a94a0ff947256c9e
C5971 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\P06_EXTRA_REASON_29N.sh | 60081f7edc50259d5e3d17bc9529cf7fe0b91102771a1d68496ae07912ac22db
C5974 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\records\extra01.txt | f742d0fb1e00070327723ab042ab561017fe2f9c3f09c1c582fe6e14d1315771
C5975 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\records\extra01_status.txt | f403b225e45f73de217cd76c018020ad500fe34865c7ebc9fe6b04fb50919a53
C5985 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_EXTRA_29N_ORDER_r3.md | 539d5f954e8040e9edf8de2e38ad9704754bc423185b68f2497a74382d25f9a9
C5986 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_EXTRA_29N_ORDER_r3.txt | 5c810071668ab54d3d35c98c1867cdb6981c54ec52ad749da70865aa00afe46d
C6021 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P07_VERSION_29N.sh | 725b1c646f38800bbfe41d199abdfd16242dada4f46d911b0b5574c2fea43800
C6022 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\accept_n07.py | eb5a80433d5a1bf74959cf66d5812806b12597c32061a4549f179d1616df8a73
C6023 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_n07.txt | 5ff32752c7f77480f1db3351187a5feafcc1f59ffd9528c9424ac6ce79555398
C6024 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\diag_edges07.txt | fe0c2acf0d31cf4c0e3344cb72d20b4bce0872d1bc919d8048198b2886a76c26
C6025 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\exit07_versions.txt | 7b2bf335190218604e0d76bb46f00a347b831b6360e1130b841447b57469f3bd
C6026 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\PLAN_SOFTWARE_29N.md | ecd4708c8f21624f30028a49b5130d18e51b9d2dea8481acc2ea9d251c2b21da
C6027 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\CLAIMS_PLAN_SOFTWARE_29N.txt | 823b4abf0d1662a60aca1eb6e6e07f887763e2b51dac7534c7d375fc30cbc0d5
C6028 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\origins_n.txt | 8bcb45dca852f4cc8b694b386caddbc88b16280d1cf06dcd691dbfe5c55c8f19
C6031 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\pre_extra_n.py | 8e3e5ee61ce9f619a6c4eaf8aa740a67e188e97122d5627dfa7bbd894ec77e5a
C6032 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\pre_extra_n.txt | abe777aa1a7106510afaa242292a7002bb1a912f687aa5b67f6f89d5dd1f3ec5
C6033 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_extra_and_07.txt | 5ff5c1162906cc01f0de4e64bad69175d02ba8e222c31feb735b45d23e0841fd
C6035 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\first_delta_actions.txt | 25afc21559a74ae3f554563dc88caa4fe494a098c01530bb992998cf64b93187
C6037 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DELTA_ACTIONS_29N_r2.txt | 8281db82a3167d2edce5e733a7d467eebb6a9cbc1d59cd9b7570f802cb0c7fca
C6038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P07_VERSION_29N_r2.sh | ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5
```
