# 118 MTR nuPlan 开发集 07 固定样本跨卡核对实收 [C2600][C2607][C2608]

Tier 2 - 跨卡比较错配会误判可用性。两次各自合流原件、逐项核收和两个判定分开保存 [C1800][C2600][C2605][C2606]。
Action: none
台北 2026-12-28 00:03。07 的正式批和证书批各自对原 GPU1 基准，32 窗的 18832 个动作在 GPU0 原判全等，五个字段也逐字节全等。本结论限这颗的固定样本和两种指定装批，不外推其他样本或种子，不作生产、评分、转存或分卡启动令 [C2400][C2402][C2600][C2605][C2606][C2615][C2616]。

## 0 原令、交班及第 0 步

按 research-core、research-analysis 第 07 版和核对纪律 v4。准备、目录订正、传输订正三对正文和相邻回执，核了填时摘要、末行及 20、28、26 件来源。现场 r2 原令先核回执再核正文及 59 个独立引用。交班、权限、已有的同颗基准、记录名未用、未见撤回或另发均与原令相符，未见原证矛盾。第一笔合格后再核第二笔请求及记录名 [C13][C27][C1800][C2401][C2420][C2421][C2453][C2454][C2500][C2501][C2502][C2503][C2504][C2505][C2508][C2509][C2600][C2601][C2602][C2603][C2605][C2611][C2614]。
本件取代未填时的准备稿，准备稿保留为沿革。原提议的相对路径和 5400 秒未用于实发。采用执行单的绝对路径和 7200 秒，现场两份请求字节不变 [C2609][C2610][C2600][C2515][C2516][C2607][C2608]。

## 1 对照与原判

沿用 07 的 40 轮权重和本颗派生 A1，不借 06 或 08 的输出。原 s07_checks_wait_02.txt 第 109、112 行分别是正式与证书基准。两份 GPU1 作业各 32 窗、18832 个动作。原件与头、清单和实际输入顺序由 118 原程序核，GPU1 无新作业。原装批、代码、精度和权重身份不变，GPU0 派生差异为设备号和 UUID、配置对应引用与摘要、作业名及新落点 [C2413][C2422][C2423][C2424][C2425][C2427][C2435][C2444][C2445][C2475][C2476][C2477][C2478][C2479][C2514][C2517][C2518][C2523][C2524][C2525][C2526][C2531][C2532]。
原 compare_ledgers.py 第 46 行核形状、类型和数值相等。沿用原 K4 判定并以同一已核缓冲按原序独立核字节。原字段名 bitwise_equal_actions 不单独证明字节一致。两笔每笔的头、账清单、作业、原比较及汇总身份在各自合流件第 7、9 行。两卡同批的清单摘要相同，头有设备差异，未声称两份头逐字节相同 [C2434][C2426][C2475][C2527][C2533][C2534][C2535][C2536][C2607][C2608]。

## 2 串行两笔实际结果

前台原口命令见下，均已执行一次，禁止作为重发清单。对端按原包装器和原受托主机绑定。两次实退及包装器退出分别见原口合流与本机核收 [C2042][C2043][C2048][C2515][C2516][C2600][C2604][C2613][C2617][C2618][C2621][C2622]。

    python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_F01.sh k407_118_F01.txt --timeout 7200
    python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\K407_C01.sh k407_118_C01.txt --timeout 7200

| 批及台北 PC 时间 | 首读 GPU0 可用量和所需增量，MiB | 本机卷与 Lab Drive 实余，字节 | 工数及实退 | 原判相等动作 | 字节相等动作 | 原证 |
|---|---:|---|---|---:|---:|---|
| F01 正式 128，12 月 27 日 23:43:04 至 23:45:37 | 18985 / 13312 | 130680303616 和 15052893278208 | 2 工全 0 | 18832 | 18832 | [C2537][C2605][C2607][C2615][C2619][C2623] |
| C01 证书 1，12 月 27 日 23:45:55 至 28 日 00:00:45 | 19209 / 6949 | 130646249472 和 15052487225344 | 8 工全 0 | 18832 | 18832 | [C2538][C2606][C2608][C2616][C2620][C2624] |

GPU0 为 NVIDIA GeForce RTX 4090，GPU-24d17003-cd42-7adc-fa80-2da689e6f151，驱动 615.71.09。原 GPU1 为 GPU-911e7491-9515-5b40-860a-2a3e24c60be8。按共卡实余判定，两卷分别满足 40000000000 和 500000000000 字节下限。显存数是当次读数，非全程峰值。两笔实际 matmul 为 highest，comparable、original_holds、byte_all、eligible 均为真，traj、probs、kept_ids、kept_traj、top1 每项逐字节相等各 18832 个动作。两次 SUPERVISE_EXIT、END_K407、SSH_EXIT、原包装退出及本机核收均为 0。证书实退收件后交还 118 时段 [C2192][C2193][C2423][C2424][C2428][C2475][C2478][C2604][C2605][C2606][C2607][C2608][C2617][C2618][C2621][C2622]。
原端 /home/thsxw/mtr_eval_118_20261212/prod_r1 下 K407_F01、K407_C01 分别留监督与退出、原比较和 receipt.json。ctl、spool 对应 gpu0_formal_off_s07 和 gpu0_cert_off_s07，检查输出在原 Lab Drive 的 eval_4090_checks_20261212 对应作业名下。本机收的是原口原始合流、计数和身份，未另开分片或查询现场 [C2475][C2476][C2477][C2517][C2518][C2600][C2607][C2608][C2613]。

## 3 验收与留证

准备阶段的计划、合成与原输出沿用，未重做。正反例含合成全等、错颗、错键、1 微米差及只改零符号。零符号例原判相等 18832，字节相等 18831，联合判定拒绝。显存模拟恰足通过，少 1 MiB 或卡号不同拒绝。现场验收按原单第 0 步和原计划逐项核收，未把合成替代实测 [C2519][C2520][C2521][C2522][C2600][C2604][C2605][C2606]。
目录多写一级的首错、诊断、订正差异及原输出完整保留。初包正式批原样使用，证书压缩表示触发原口禁词静态检查而停，七件明文核符后由新稿改为直接可审文本，旧拒件、原计划与订正差异都保留。没有修改原判据和原包装器 [C2451][C2452][C2453][C2471][C2472][C2473][C2474][C2480][C2481][C2500][C2506][C2507][C2510][C2511][C2512][C2513][C2522][C2600]。
前提底单和本会话破坏性命令扫描按原文件附，准备段 65 次，总表覆盖 164 次外层调用至本机第 13194 行。两处 SSH 字样命中在说明和扫描生成文本中，另将动态命令展开为上列两次原口调用，对应合流各第 1 至 14 行。未发现独立删除、清理、改卡或发信号命令。原程序按批文读原依赖、暂存和读回。扫描后补记为本机稿件、文证门禁及摘要读回。同会话的 08 本机准备与工程记录另交 [C2528][C2529][C2530][C2600][C2607][C2608][C2612][C2613]。
SUPERSEDED-OK run118.py 执行单指定的原口，实际请求据此发出 [C2042][C2600]。
SUPERSEDED-OK transport.py 该口原有的绑定依赖 [C2042][C2043][C2600]。
SUPERSEDED-OK K407_F01.json 正式作业原件，与同目录 pins 摘要表配套使用 [C2517][C2518]。
SUPERSEDED-OK K407_C01.json 证书作业原件，与同目录 pins 摘要表配套使用 [C2476][C2477]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2042 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C2192 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620
C2193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt | 7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e
C2400 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md | 329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595
C2401 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt | 89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96
C2402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_two118_27.json | eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1
C2403 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7
C2413 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md | 5072027865c0d9db633a54d9e28a41c7666e60ac113148dc33ebc798af8cbd14
C2420 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_NUPLAN_118_K407_CHECK08_20261227.md | de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900
C2421 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt | b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446
C2422 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C2423 | sha | T5\cl1332_mtr_nuplan_118\jobs_w2\gpu1_formal_off_s07.json | 3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f
C2424 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_cert_off_s07.json | 25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276
C2425 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\payload\EVAL_07_118_GPU1.json | 48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2
C2426 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\judge_k4.py | 87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0
C2427 | sha | T5\cl1332_mtr_nuplan_118\exec\kit08\check_gpu0_jobs.py | a76b9bbcc36e9b9bbbe667a226548b8ba9ab4ce148542793447fd30ed32134e8
C2428 | sha | T5\cl1332_mtr_nuplan_118\exec\kit08\make_seed_r5.py | 05559cb63eed9fb20eed5110f03339410526660e38d63336ed1fe27cf2665299
C2434 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C2435 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 465943cd853a0abc591c2ec62ed077480ef16294d7e3c38bc496dd6fb895e89a
C2436 | sha | T5\cl1332_mtr_nuplan_118\DISPATCH_MTR_NUPLAN_118_20261222.md | ed96ae0291a6681f58e78781a91dbd07da1d7a81389f86472d855b480113ede4
C2437 | sha | T5\cl1332_mtr_nuplan_118\CLAIMS_DISPATCH_MTR_NUPLAN_118_20261222.txt | 70cf1e60a14116ad62359d0c49c7bafcbee9d2af359fc1da3db300e6f54cd64e
C2444 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_k407_history_27.py | b8ba1f622aabcb77ce0d25b968390ec7ccfa630c8b348598f84b7008cbd59f1e
C2445 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_k407_history_27.txt | b62cdfdb6747eac437456e6ab92b38fb87ef7192e4279ef6a321dbb8ca1af6cf
C2451 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc01\records\source_lookup_first.jsonl | 846fbf095d7793867a8c74f177996d7792650a30464818a6f0120a877e1143a3
C2452 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc01\records\lookup_diagnostic.txt | 3c746690e5a9b982a55298852acc94741d829791ee306f1483ee89bc366e8cf5
C2453 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_NUPLAN_118_PC_PATH_20261227.md | 5861250ef4ffcbd2e2adfbb701f207df840608c7ca1e820f05d16290cf71d263
C2454 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_NUPLAN_118_PC_PATH_20261227.txt | cfff7be40ced72c933a02464cf10dc78ff0a195e69b610c4747bd8eddb9b70e0
C2471 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\pack07.py | edd77396e767c5cc4f189daaf5fd28a81d2cb9bd8e0a98a1cb3b20452dbb9387
C2472 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\records\pack07.txt | f9238dfbe0c82e8ba6bb18bc486de9f8dd06e406ed4e05b224ee084fe99cf269
C2473 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\diagnose07.py | 70b399ea218f3b2351c6d28a96ffdcbde9a46c36795c51a897cb4a1392252da0
C2474 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\records\diagnose07.txt | 0daeae605286e46777d0a56af14df562939ee19bdb7f49e54ebbef2480e9e958
C2475 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\k407.py | b8debaceb2da0fd99a2600a4b1dc3ef531e3531a29817cf80de361b742b736ab
C2476 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_C01.pins.json | 30cf8b02fef902bef2d740872b78cce822565cd2ac7a55d70c7388070067824d
C2477 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_C01.json | 703ae5cce2da426cf8c9c383ddbe541c4baf6c4a2673647e81e340742c2f6aae
C2478 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\ledger_4090_s07_g0.py | 3e3bd0f782fd14b8d1d900d4a269d001fd48cc7fcb0bbbd7df892c0d9f94503a
C2479 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\EVAL_07_118_GPU0.json | 7a4d21b67dc07c44c8986a7dab251df167185327932cd348c73c97020cc01315
C2480 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_k407_text_27.py | baf3e638f493a1371a2c367a3bc91ac6aba75714af7aada24c980297d9315387
C2481 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_k407_text_27.txt | d3492586407c7592a8281a11960e6645dfe7b2f24d29110f30e864e1dd6fea86
C2500 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_K407_PACKAGE_TEXT_20261227_r2.md | e25fa9ae5c473033c68a2388e4281a505a3309a711a329357c78b328d0812c58
C2501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_K407_PACKAGE_TEXT_20261227_r2.txt | 2921626a44147f75d002f01925c957413d5757e047b8d1d95995a637b3786fe0
C2502 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc01\prep_bound.py | ce0bb11f7f0c1add7087059a7b7d0df6d7f8b58938bb67a8a85127660e7bc75b
C2503 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc01\records\prep_bound.txt | c504a99e87ac2d531575f6788d99879ecb494f1ad38e00ab58a5b2555e030860
C2504 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\resolve_pc.py | dd671f1643a8b002e8c463689c15176d99e41e75411196367491f40c2d4a5392
C2505 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\records\resolve_pc.txt | 03f9a232624ee2d48ce53a99c7856e49df51a658ff64e356b1ac48df1aa3d515
C2506 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\records\lookup.diff | 5e16c590daa1f5d61e7619e5f8624e1439bbc4c48323897fc2c2f729120e3ccd
C2507 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\records\lookup_corrected.txt | ca11f4e1b9733d2fd53ca00922ff3b7508be6f8c738720e37c18241f20032d00
C2508 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\resolve_text.py | 7f7a163b5f340b00ae026a86df7246c35fa6a1182af5737d0cde9931c4c4d932
C2509 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\records\resolve_text.txt | 9d13e4f107966ba11d997326d23ee10628a336e2b284f74154ceb1b0717b30e0
C2510 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\records\CHANGE07.txt | 079142f106297dd355ddc267a15ac6876a766bc65016d645b57d69106111db0e
C2511 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\pack07_text.py | 247be2055afaf4e3212258e752ddc090413540cfa05821fe57f29c895fa1b2d6
C2512 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\records\pack07_text.txt | ad4dbc7ae5815d3f4c9ccbc5ae2adb3c99b7eb722809d838041b37d0913712b0
C2513 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\PACK_CHANGE.diff | 3682848269b5fa08e9ab9843985f20cde10f562b457ea42aa8fd8008d9dff195
C2514 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\DIFF07.txt | 0447d1b473066ec9008ed57305d4c32b118b39108bd3b71407ca89d3aa044520
C2515 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_F01.sh | c2bc780db321ae9aa370765bd8e7b1e43287f06928781d9787e76af7576ae51b
C2516 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\K407_C01.sh | 077b3599c85aa95500848707767c0783a34d3f37a6875ecc6af368bf6bb365ff
C2517 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\K407_F01.json | aafd67df32838b1b0ee61c7447215bc38e06ed301bad9011e50bd2dda6d1f006
C2518 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\K407_F01.pins.json | 1f5c20325c6c8d58a018d87f855f9056a386cfb9655fb9afb5364a1940a6c4f8
C2519 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\test07.py | 62cb1b5860eb510082548e55514c18a93a26712ad87f756fb5e3023a16e0fb6f
C2520 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\PLAN_K407.txt | b2214dfecfa502f531314ff5b79817227a0cb50d46e682bc4f8b1c268534f5a2
C2521 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\records\test07.txt | a77f2ff5ce58178c733e26cc2351fbb6a3e939976b20cdacd491a80fe51e1d28
C2522 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\PLAN_TRANSPORT07.txt | 3cbf5dbf318244ce345d3fed322caffa70333a8c8fbc4f3c65917f2e9a29c571
C2523 | sha | T5\cl1332_mtr_nuplan_118\exec\s07_r1\tools\chain_checks_s07.sh | 2f21cb0da4d866b1a9daad5b11a357b4cc76980f74d08c77363366febac4c928
C2524 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\replacement\payload\WEIGHTS_07_E40.json | 8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7
C2525 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\replacement\payload\A1_DERIVED_FROM_06_SEED07.json | b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb
C2526 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C2527 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\audit.py | 0b9c87e5efbb42f95837d050cd3fce6293e8f6f330156e6a58497fd04d38da98
C2528 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C2529 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\basis07_v2.py | 0298d2828157807e7f20bca5d216bef1e477d99a91692aa9b9383ac2039a24fa
C2530 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\records\basis07.txt | c531150ce8c2c127a2be137a5aeab16de9ab2f75e70529c71539f3850654b878
C2600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_K407_118_TWO_PACKINGS_20261227_r2.md | 3af171767e311251ace6e8f44f49c830eaa40352d37dfb6719e1d283b95afddf
C2601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_K407_118_TWO_PACKINGS_20261227_r2.txt | 34a7e23a3fc204db7735a51049527a88ad775792a650e5db9a1a5c570b0f6015
C2602 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\entry07.py | 6f70b0051601882eb73b3a7d73431086ba2adb263bc7e044d9834d777c152d5a
C2603 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\records\entry07.txt | 149b10560232bde4eea3c3c3d2b06d351d2d6bb17fa418d4e1dcd97da3b96ddc
C2604 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\receive07.py | 218aadbf95f1e467680f8891537ea017699d1e26336782f66f47dcfa81cbb71a
C2605 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\records\receive_F.txt | de146c83a34dce3e9f5aa0d1a6d836c6236aa9d0aa7cc41a8fd260a00f8365bc
C2606 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\records\receive_C.txt | e68c89935ec88bb838ad1ed9b6e65192f031aae63bdae71d21972c5f4a7b4b3d
C2607 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_F01.txt | 484c11c647af20c0f42c2db1ff791eabe58c20d5af72956248b66d5c81a371aa
C2608 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_C01.txt | 94c0aec1247678bb46204af2fb3d866c84bc21e4e175228a4a5463f645d45a72
C2609 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\records\ORDER_NOTE.txt | 28eab23f1953a3160cd8fc4226833422fa42015287c6c7199b4ec557ba24e994
C2610 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\REPORT_K407_PC.md | 4a97c3fd09bdf1ac78bd24af3139471f667e2291555fabb75926146aa2d0a332
C2611 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\k407_slot_27.json | ec0667a72ff849c1651b370e8a2ef8d55d59a5f91db52d29b356b0249aa53c00
C2043 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C2048 | sha | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519 | af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb
C2612 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\basis7run.py | e72c186f97b6336fadb37fe26c90a5b31d8e2e964fd5185feb3758eda670ea39
C2613 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\records\basis7run.txt | b9cdb07b5b5a7c9d816645471759b9347d4015077c5ad30c2a3b97102e2e0744
C2531 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 109 | contains "gpu1_formal_off_s07"
C2532 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 112 | contains "gpu1_cert_off_s07"
C2533 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 46 | contains " == "
C2534 | line | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\judge_k4.py | 14 | contains "bitwise_equal_actions"
C2535 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 410 | contains "'mtr-query-ledger-1'"
C2536 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 412 | contains "'editor.py'"
C2537 | line | T5\cl1332_mtr_nuplan_118\exec\kit08\make_seed_r5.py | 35 | contains "13312"
C2538 | line | T5\cl1332_mtr_nuplan_118\exec\kit08\make_seed_r5.py | 36 | contains "6949"
C2614 | line | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\records\entry07.txt | 5 | contains "references observed 59 expected 59"
C2615 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_F01.txt | 9 | contains ""byte_equal_actions": 18832"
C2616 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_C01.txt | 9 | contains ""byte_equal_actions": 18832"
C2617 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_F01.txt | 13 | contains "SSH_EXIT 0"
C2618 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_C01.txt | 13 | contains "SSH_EXIT 0"
C2619 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_F01.txt | 14 | contains "2026-12-27T23:45:37.791169"
C2620 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_C01.txt | 14 | contains "2026-12-28T00:00:45.146690"
C2621 | line | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\records\receive_F.txt | 2 | contains "observed 0 expected 0"
C2622 | line | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\records\receive_C.txt | 2 | contains "observed 0 expected 0"
C2623 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_F01.txt | 5 | contains "18985 MiB"
C2624 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_C01.txt | 5 | contains "19209 MiB"
```
