# 118 MTR nuPlan 开发集 07 固定样本跨卡核对准备件 [C2420][C2453][C2500]

Tier 1 - 若误收错卡或错批会误判 K4。由历史双摘要、固定样本、逐动作比较和分批原证复核 [C2420][C2435][C2475]。
Action: none
台北 {{NOW}}。按第 07 版 research-core 和 research-analysis 执行，两项技能摘要分别见版本表第 1、2 行。此件供统筹审定，未授现场操作。范围限本机程序、配置、行政回执及合成，未用服务器和研究数据 [C27][C1800][C2420][C2500][C2530]。

## 0 第 0 步与排重

原准备单、目录补单、传输补单及各自回执的原址和完整摘要在下表。三个本机脚本与记录依次核对填时摘要、末行和 20、28、26 件来源，未发现与两次更正相冲突的证据 [C2420][C2421][C2453][C2454][C2500][C2501][C2502][C2503][C2504][C2505][C2508][C2509]。
本机本任务既有交班、核验记录及原口记录名中未见本颗 GPU0 K4 已办或在途证据。该观察不能代替发前查重，原 08 生产、全比与查因不重做 [C2400][C2401][C2402][C2403][C2413][C2503]。

## 1 哪一侧能复用

原 s07_checks_wait_02.txt 第 109 行正式批及第 112 行证书批各完成 32 窗、18832 动作，丢失数为 0，工作进程返回码均为 0。对应原口收据、两份作业、程序和旧头与账清单的成对摘要均已绑定，待现场核原件。两份作业均用开发集该颗 40 轮权重、07 派生 A1、同一输入清单和升序固定选择，核验前提不含另一颗的输出 [C2435][C2531][C2532][C2444][C2445][C2422][C2423][C2424][C2425][C2524][C2525][C2526][C2518][C2476]。
每批先从本颗 GPU1 取原 JOB、RESULT、HEADER 和 LEDGER 清单，核头与清单、任务与程序、权重身份、配置、实际 matmul_precision 为 highest、模型及框架、驱动程序表和帧定义。对照本颗原输入清单的 32 窗及动作计数，按 GPU0 实得头再比其余模型身份、实际标志和源码。旧件不符即停，不补 GPU1。旧头未提供整套历史操作系统版本，驱动版本在首命令当场留存，不据历史推断当前环境 [C2475][C2422][C2526][C2535][C2536][C2527][C2515][C2516]。

## 2 候选入口和处置

以下两行是待批后在 T5 分别使用的原口命令。先正式后证书，各一次，每条以命令行所列文件为准，分开核准，不通过或状态不明时不续发。启动前须再核现场单、原口、本号未用、无并发同项及未体现在 free 的承诺。当前不占号 [C2042][C2515][C2516][C2420][C2500]。

    python -IB -X utf8 cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_F01.sh k407_118_F01.txt --timeout 5400
    python -IB -X utf8 cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\K407_C01.sh k407_118_C01.txt --timeout 5400

两条都在 118 原解释器跑。首命令取 GPU0 行，UUID 为 GPU-24d17003-cd42-7adc-fa80-2da689e6f151。原 GPU1 为 GPU-911e7491-9515-5b40-860a-2a3e24c60be8。核对用 4090 及原环境，显存按同型任务，正式 128 行两进程增量 13312 MiB，证书单行八进程 6949 MiB。按实际可用量扣尚未体现承诺后判断，脚本自身用原 free 数，外层须核无遗漏。可共卡，不等整卡空闲，GPU1 不启动。两份作业本地及 Lab Drive 可用量下限分别为 40000000000 与 500000000000 字节。两处先核实余，另留原 supervisor 卡盘检查。原 GPU1 用时供估时，超时为本次建议，不保证工期 [C2192][C2193][C2428][C2537][C2538][C2422][C2478][C2475][C2517][C2477][C2523][C2435]。
P 取 /home/thsxw/mtr_eval_118_20261212/prod_r1。新请求分别独占 P/K407_F01、P/K407_C01。只补 gpu0_formal_off_s07 和 gpu0_cert_off_s07，控制与暂存分别在 P/ctl、P/spool 的对应作业名下，产物为 /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212 下各自同名目录。已有原目标或控制历史即停。原程序有写失败后暂存、等候并在成功读回后清理自己暂存的逻辑，拟发单须覆盖该行为，否则不发。没有额外清理或重发入口 [C2517][C2477][C2518][C2476][C2475][C2478]。
保留原工作程序，派生版只换卡号、UUID 与对应说明。模型配置只换 UUID，作业差异为卡、对应配置路径及摘要、作业名和三个落点。逐批沿用原环境与顺序，不用旧链反复调度。supervise.out 原地保留检查、开始、放行、进度及结果，supervise_exit.json 留原退码。原比较只留原域 original.json，receipt.json 记录汇总及其摘要，exit.json 与原口 SSH_EXIT 均须核真退。异常看原域失败记录，断链、拒绝或缺证即停报，保留现场，不重试 [C2422][C2427][C2475][C2478][C2479][C2514][C2523][C2042]。
原 compare_ledgers.py 第 46 行以同形及同类型的数值相等判定。原判定输出保留名称 bitwise_equal_actions。对同一已核缓冲按动作和元素原序，独立比较 traj、probs、kept_ids、kept_traj、top1 五字段字节。两种装批各须原可比、原 holds 为真、原相等和字节相等均为 18832，且头、窗口顺序、动作键、输入和退出均合格，才可提请核收。未生成生产通过标志，不据距离界放行 [C2533][C2534][C2434][C2426][C2475][C2420]。

## 3 本机验收、原误与扫描

计划、脚本、原始输出依次为 [C2520][C2519][C2521]。正式和证书各自的合成相等例均过。仅改一个零的符号，原数值仍相等 18832，字节相等 18831，联合拒绝。仅差 1 微米均拒绝，错键不可比，错种子拒绝。每例 64 个模拟分片各读一次。模拟显存恰足可行，少 1 MiB 或卡号错拒绝。未实测设备、真分片或服务器运行时 [C2520][C2519][C2521]。
首个路径误写的命令与诊断保留，目录更正差异与首次正确输出见直接绑定。证书初次打包在压缩文本命中禁词而退出 1。七件明文无命中。正式批保留首次请求，证书改用 UTF8 可审文本，复原两包的各七件与原件相同，完整文本按原口静态预检符合。未调用原口。原稿、诊断、变更原因、生成器差异和新输出均保留 [C2451][C2452][C2506][C2507][C2471][C2472][C2473][C2474][C2480][C2481][C2510][C2511][C2512][C2513][C2522]。
前提底单和命令扫描原样附在 records/basis07.txt。扫描本会话本次任务至底单生成前的 65 个工具调用，按外层命令初筛，代码文本、动态拼接与检查后动作人工补记。外层未见破坏命令，后续为本机底单、报告与门禁读写。初拟扫描脚本在运行前发现引号写法问题，另存 v2 才运行。没有新增 SSH 命令 [C2529][C2530][C2528]。
SUPERSEDED-OK K407_C01.json 原证书作业本体，后写的同名 pins 是摘要和来源清单，两者配套 [C2476][C2477]。
SUPERSEDED-OK K407_F01.json 正式批作业本体，配套 pins 记录双摘要，不替换该作业 [C2517][C2518]。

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
C2531 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 109 | contains "gpu1_formal_off_s07"
C2532 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 112 | contains "gpu1_cert_off_s07"
C2533 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 46 | contains " == "
C2534 | line | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\judge_k4.py | 14 | contains "bitwise_equal_actions"
C2535 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 410 | contains "'mtr-query-ledger-1'"
C2536 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 412 | contains "'editor.py'"
C2537 | line | T5\cl1332_mtr_nuplan_118\exec\kit08\make_seed_r5.py | 35 | contains "13312"
C2538 | line | T5\cl1332_mtr_nuplan_118\exec\kit08\make_seed_r5.py | 36 | contains "6949"
```
