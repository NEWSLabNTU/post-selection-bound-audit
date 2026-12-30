# MTR nuPlan 08 开发集 I01 索引、动作重建与并列清点 [C2566][C2567][C2680]

Tier 1 - 混淆索引或把清点误当评分会误放后续。报告首笔原口回执，其他笔另收 [C1800][C2429][C2566]。
Action: none
台北 2026-12-28 01:01。本件只验 I01。两份索引各 2915 窗、2563170 动作。正式账动作重建无摘要差异或次序违规。替换动作之间的首选轨迹完全并列为零组。未读标签、未作评分或签署处置 [C2402][C2457][C2460][C2545][C2566][C2680][C2681][C2901][C2902][C2903][C2904]。

## 0 原单与时段

07 两笔已实退与核回，本岗接班后依第 0 步先核相邻回执、末行、填时后摘要、本人原答及 51 个文件绑定，原口未占，未见撤回或相冲突的实发。命名草稿在 Windows 会与说明文件同名，首次运行前另名，保留原件。运行时授权为 118 本岗 CPU 单发，原凭据和程序不变 [C13][C27][C1800][C2400][C2401][C2402][C2507][C2508][C2566][C2567][C2652][C2653][C2655][C2656][C2672][C2673][C2674]。
后给的 FOLLOW、PARALLEL、EARLY_COMPUTE 和 B01 r5 分别核 58 件、52 件加一行、53 件、51 件加两行及两项计划。新令替代三笔之间串行、起算须先有总回执的旧安排，I01 控制进程未中断或重发。T01、P01 用早接版，B01 用 r5，未用旧入口。第 0 步先后依据一致，原 T3、装批与 B10 判断不变，其终收另交。独立阶段的开始和依赖不视为其通过 [C2570][C2571][C2590][C2591][C2592][C2595][C2596][C2600][C2601][C2602][C2603][C2608][C2609][C2620][C2621][C2650][C2651][C2657][C2658][C2659][C2660][C2661][C2662][C2663][C2664][C2683]。

## 1 本笔实收

本机原口命令如下，实际执行一次。合流第 1 至 8 行记录台北 12 月 28 日 00:03:11 受理、请求、首句、08 末轮身份、双卷及复用。两卷实余 129864589312 和 15052089425920 字节，要求 40000000000 和 500000000000 字节。首句返回编号 1，四个计算子过程均隐藏 GPU。原账留在原位，工作根 /home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CHECK27_A01/I01，按原视图只读链接账和分片 [C2042][C2043][C2048][C2439][C2538][C2545][C2566][C2680][C2681]。

    python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_I01.sh dev08_118_I01.txt --timeout 14400

共用 T1、T2、T4 输入凭据按原程序核 100 窗、146358 动作，含 3100 删除和 143158 替换。旧行和原程序、名单、窗序、08 正式账头的绑定按计划核对。沿用原输入结论，不把它当作 08 的模型实跑。旧 T124 汇总自身不提供当时编辑器的独立摘要，本笔只报现场核符的编辑器与名单。四项摘要见合流第 8 行 [C2430][C2433][C2467][C2468][C2538][C2584][C2585][C2680][C2681][C2900]。

| 合流行 | 台北初末时刻 | 原步与核回 |
|---|---|---|
| 9–11 | 00:03:12 至 00:11:17 | 正式账索引退 0，2915 窗，2563170 动作 [C2551][C2680][C2901] |
| 12–14 | 00:11:17 至 00:19:00 | 证书账索引退 0，同样的窗数与动作数，索引摘要与正式账不同 [C2551][C2680][C2902] |
| 15–17 | 00:19:00 至 00:30:09 | RANK 十工退 0，S0、删除、替换分别为 2915、75574、2484681，摘要差异和次序违规均为 0 [C2457][C2538][C2680][C2903] |
| 18–20 | 00:30:09 至 00:39:03 | 完全并列十工退 0。2484681 个替换中与原生同轨迹的动作 0，其余同窗完全并列 0 窗、0 组、0 动作。同输入组、同槽组、重复输入均为 0 [C2460][C2680][C2904] |

原 RANK 的拒例为替换放在原位和调换有距离差的两个槽。原程序要求拒例总数为正且全部拒绝，外层在发 RANK 行之前再核这一条件。未回传拒例总数及分项，不能报具体数量。并列按首选轨迹原字节计算，只说明这一类并列，不能推出没有概率近并列、没有其他并列或评分通过 [C2429][C2457][C2460][C2538][C2680][C2681][C2907]。
合流第 21 至 26 行给出完成件和退出。两账清单、账头、缓存、两种索引、输入回执、RANK 与清点摘要及支持逐项核回。合流第 21 行 COMPLETE 的 sha 与本机核收第 109 行 complete.json 的 observed 和 expected 一致。下附两条完整行证及两个本机记录的文件摘要，站端完成件只按记录中的字段核回 [C2680][C2681][C2905][C2908]。END_08、SSH_EXIT、包装器退出均为 0，00:39:03 本笔实退，00:39:09 本机验收记录生成，随即报统筹交还本笔时段。其他笔仍按各自授权 [C2042][C2538][C2566][C2665][C2680][C2681][C2905][C2906]。

## 2 验收计划、前提与扫描

原表和已验正反例不重跑，例含错身份、错次序、错摘要、错颗和交叉换索引。新增排期使用统筹原计划和合成记录，不把替身当现场。PC 核收程序只解析原合流及绑定源码，执行前后摘要相同。PC 显示缓存缺项的首错、原值、原因及显示修正另附。未改变验收项目或预期 [C1800][C2429][C2430][C2539][C2541][C2542][C2584][C2585][C2606][C2607][C2622][C2624][C2665][C2668][C2681]。
前提底单、背景与工具分类及破坏性命令扫描原文同附。本线程自 UTC 12 月 27 日 16:00:45 起到第 13885 行，92 次外层调用。第 13186、13203、13431、13674、13877 行的 SSH 字样在生成材料或代码中。动态命令按四份原口实发补记，本笔第 1 至 26 行，其他笔由启动行到各自终态另交。未发现额外上站、删除、停止进程、发信号或重配设备的调用。扫描后本件续有本机撰稿、门禁、回读和其余原前台的值守 [C1800][C2654][C2669][C2670][C2671][C2680][C2682][C2683]。

## 3 本机文证订正

本稿另存为 REPORT_DEV08_I01_r2.md，取代 REPORT_DEV08_I01.md 的文证。保留首稿及第 28 行原拒件，不据首稿认定完成。依订正单第 0 步核过正文及旁证、23 件绑定、相关原回执和两处行证，未见与订正理由相冲突的原证。除填时、原第 28 行的字段出处、两条完整行证及本节订正说明和引证外，观察、判据和原核验均保留。后续三笔与续接的扫描另交。本次仅作本机文证核读、撰稿、门禁和回读，未重做原检查或发站 [C2691][C2692][C2693][C2930][C2931][C2932][C2933][C2934][C2935]。

SUPERSEDED-OK run118.py 本岗实际发出的原包装器 [C2042][C2566]。
SUPERSEDED-OK transport.py 原包装器使用的固定传输口 [C2042][C2043]。

```claims
C2566 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_I01_20261228.md | 05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513
C2567 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_I01_20261228.txt | acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024
C2680 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_I01.txt | 09a68b4b007037ffaf5fc6becbcac197e24e14913809d22ac677c799c46f16be
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2429 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_SCORE_GATES.md | 060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a
C2402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_two118_27.json | eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1
C2457 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C2460 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ties_mtr.py | 9ff73d4160801a5e3efdbc9d1a221e383f973020ed6df8937f28cc8abd7d39d9
C2545 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_I01.sh | 86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5
C2681 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\receive_I01.txt | 4d042b5218c2fadb2a3aedab449e26a3ac4aabfc7b3255c8b2b9f28af90d06ee
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2400 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md | 329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595
C2401 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt | 89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96
C2507 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_K407_118_TWO_PACKINGS_20261227_r2.md | 3af171767e311251ace6e8f44f49c830eaa40352d37dfb6719e1d283b95afddf
C2508 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_K407_118_TWO_PACKINGS_20261227_r2.txt | 34a7e23a3fc204db7735a51049527a88ad775792a650e5db9a1a5c570b0f6015
C2652 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\REPORT_K407_118.md | a4ffabfd77b0ab2c9507cc4cd45bd5d85f59051b7051e4b438fd92fe2e982001
C2653 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\CLAIMS_REPORT_K407_118.txt | c83e469e3376892666b787a46e65d9c375b503ff788c194fa2f99dfbdcbe98cd
C2655 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_i01.py | 4d7806addb1fbd329fd3ba5e2875635f3b28d94ca634d69e544b8838a80b47de
C2656 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_i01.txt | 26d3aac239733590d7bd33706ad5d0a29c37e3ab1e8d5d41149e9326b3d46c72
C2672 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\ENTRY_I01.txt | 7a50afd83a0625a321928f6d56edfd590fbe4d3f1a85b40c7f1062cdb60c0f03
C2673 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\PC_NAME_NOTE.txt | 1b1772ed94eb8e05eb038249df8ec99bbcb6b47d3b9964a9eeef3e325c074c84
C2674 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\entry_i01.py | 47e5310b97d675c3249cd305e48c7c2dfcbe1d4caacdf98ec316dc78724682d6
C2570 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_FOLLOW_20261228_r3.md | 48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb
C2571 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt | 360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4
C2590 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_parallel_28.json | 2e208ffcf8f65196a45d7a7832e3b26381d80f1d3c177211d206af46c14817de
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2595 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_PARALLEL_20261228_r3.md | 705269b257511745cc39e7171c6f179e26632a3fb3e57e7cffe828437da61e9c
C2596 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r3.txt | f0a051f6eb5e8071993dc9fdd1f92917ceedc6749ef509913cd05f2e25ded6bd
C2600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\i01_index_formal_prefix_28.json | cd8a1a6d032a202669973735b526d2ff009de149eb64ae3a551d1ecb330593dc
C2601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\parallel_entry.py | 7270dcf35c2d4704e5ca8c1895b3658b04ca6385490e68d2031785cece5f7dfc
C2602 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_T01.sh | 8df0b99522818d21c0790f348def71c1c66f71a744a79ddce3ee6e3854527617
C2603 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_P01.sh | 229eed70af5702b0d1980c6eb2ee87881a7410068f75235bb30ad52372e97226
C2608 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_DEV08_EARLY_COMPUTE_20261228.md | 2441dc4837d532f14a02aacb6786ee0b143e5efb3b3cf978c3443f63a3c0dad3
C2609 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_DEV08_EARLY_COMPUTE_20261228.txt | f13c2874f6d24f2471129a63a075ac8b31eee0cbbe5df1a8e02a457c50e61b2f
C2620 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4
C2621 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\COMPUTE_B01.sh | f969636ff63fd6b231cabf2c87434ef1e386b42b43ffaf8f5c5e209dc0249fd7
C2650 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_B01_COMPUTE_20261228_r5.md | 2f790aba2f95aea10ff08e683fdafaa3ce44e471be7c481c641633f283b71ab2
C2651 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_B01_COMPUTE_20261228_r5.txt | 407f059c98e1b845714a257029aecc78c24afd42610f12a43334dc15e1fe6d53
C2657 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_follow.py | d22e933cda720f4a3ebc329d4ecdb2a9758d960e8e1298b1782e89789525b8d1
C2658 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_follow.txt | 79dfa6ae74e1be43f38996b61ab2d901a1ed4e8883eb79e792270be3789f8e4d
C2659 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_parallel.py | 0882b9ea59f289feada2eb45361dc200874d3267e7fd60fa954162e087789a13
C2660 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_parallel.txt | bd80b3d48d9dd9431bcdaa0e318a75d9fb44478a0e10559579d478ee732bdc7a
C2661 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_early.py | 6bb911620d17fb1e0cce07c12ca3373429ed143219a484491b01199b868bf2e0
C2662 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_early.txt | 7120a4607c0d3492f0c93f4d375f5b65664952bc76c715308d2818aada6752c8
C2663 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_b01_r5.py | a947cb1ba94043bed69efaae30348e06095e6a248ebfb741f64b681d04c5f872
C2664 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_b01_r5.txt | c9037d07c8220f883b5e968f663e25f7ad7f1cde4097662cd92bcf709ad57ae7
C2683 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\basisI01run.txt | 38d78e7ed0edfec5db52f82db226ee981f6b43426d047abe43e0cb1a3ec60455
C2042 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C2043 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C2048 | sha | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519 | af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb
C2439 | sha | T5\cl1332_mtr_nuplan_118\exec\report_s08\DIGESTS_S08.txt | b48e6f416a28ebfc3989983d981bb6bcb8484f51b26d95c7045420dd5e477cca
C2538 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\gate08.py | 100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0
C2430 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_T124.md | b8d20cb6b9fe0e7a8ad3b8723737bcd7a8cf6f666809d8945e8ded458ccf11de
C2433 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\t124_mtr.py | b83c2d868c120d01a6235f6e386c22cdadacfb860b56e2a5f033804a8fbd81c3
C2467 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_01.txt | 87512c7f592e60de35866f674874ac42904860529abff0d39a1f2847c6717420
C2468 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\START_T124_r1.sh | be140fabb904236cbbc08e84d1902338bceb4500a1f23b7aa05cdd1ab9e58dff
C2584 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\REPORT_DEV08_PREP.md | b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810
C2585 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\CLAIMS_REPORT_DEV08_PREP.txt | c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80
C2551 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\index_mtr_ledger.py | f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e
C2665 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\receive08.py | f2cc307c70d73cec9b97ad8caa8aba5b750d6920a0dc58dd189c93af642ac174
C2539 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\PLAN_DEV08.txt | cc534e1caf7f51f9ab2af5687b9ce0fe77a2d14d3990dbcc56548e6c91ed96de
C2541 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\tests_posix08.py | 5d30066374f3662e1a9af090521d0c4c5360d918e50880ea7826bf3f5eda0f9e
C2542 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\test08.txt | ac3ff88802ca4e36cd4d93df228a047048e919ff4f6db662add3e2d683b184f3
C2606 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\PLAN_28.txt | 6791ff8bc32126079bf56c694de7abe941a61251d20fa018d05a64dfa25ba74c
C2607 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_partial_27.txt | a65f80098f5fe844a8d3b05b8041b3fa97ffa47b5c3a60d0770341e4c7e4c7a4
C2622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\PLAN_B01_28.txt | f845ca4e8bd05ca5598404256923a7ed4527a63eecf716717c25390bbad1233a
C2624 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_b01_defer_27.txt | e5c564260fb57a6ee803cd3e2b0eea613b03c50cabf6c205896eef1a2924003f
C2668 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\display_note01.txt | a27c430033c1151e493d0ffd423e34ff6f06765d48225f9bcf938303d44567fa
C2654 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C2669 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\EARLY_NOTE.txt | e6af806965355c37826a95b2877a2c2d154b4e293805c97558e7c8a7cef3020f
C2670 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\B01_R5_NOTE.txt | efd4b8286cc7b9a315f9a0621bc5195ceff749951052257978b1aa944f9e06ff
C2671 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\PARALLEL_NOTE.txt | 48ea853c707b8d46203f692090aa9afe3cd789ff956958923257f55e99c75b41
C2682 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\basisI01run.py | a363bf19c1373e820642c8beeff5b70fbb726f5e6a2ed40c4119aae9b70f4283
C2691 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\CLAIMS_REPORT_DEV08_I01.txt | e70dbf2ddc7de17f252f44c7318c84283964caeb78f3e7d42eb6411990612158
C2692 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\basisfollow08run.py | d7a2de1a8c04f24876b55dcebdf20428b8dbac6a01587d1367fe7e7f77a88cfb
C2693 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\basisfollow08run.txt | abca11fd596fe8642b6d9e5dc72cca8efb830c5bc4018e83e97b29e72a8ddc97
C2930 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_118_DEV08_REPORT_ONLY_20261228.md | f5cbe3d21c67168628db3c63ccb15bf899a34b6e02315782cd7821422f664f7f
C2931 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_118_DEV08_REPORT_ONLY_20261228.txt | efa22ae26f70f8ffdbbac6f02d3ea8d26f11b39b8b996b10c886e4c20fb4c799
C2932 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_docs.py | 717860fcc423155b1d6cf9ae50faf000305673a097397c9944940f427515c1c2
C2933 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_docs.txt | b532ca09f64283900398fcaddefe838c98053f2796f7e04a363ecea8e18c61ca
C2934 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7
C2935 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\CLAIMS_REPORT_DEV08_T01_P01_B01.txt | 69e071492be7fd4d20d947fa40308e88e98ef84ea58d4c9a5b381ceb935a3b3d
C2900 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_I01.txt | 8 | contains "0952008ba99688557ccc135dd862c76064be8edb5bade8db440287cb77b98504"
C2901 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_I01.txt | 11 | contains "cbf95aeb7f077289c711ac6d39c41cd71e3d46015b3206e5447878c0f60688eb"
C2902 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_I01.txt | 14 | contains "22b3767f4a9393efb99485bf788def69a9f7b8cb97335655dab059fc2e817e98"
C2903 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_I01.txt | 17 | contains "809bd92dc585d176f980444d0b3f2422981c6f136710066fd46862b80f12b418"
C2904 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_I01.txt | 20 | contains "8f48420da31e7a55c9788379617fa514fb24fed542068410456a01e95aba20a3"
C2905 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_I01.txt | 21 | contains "COMPLETE {"actions": 2563170, "cache": "7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d", "checkpoint_sha256": "1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db", "headers": {"certificate": "2ee76a76e3873d6566e7b6c69087d93332fe36b3ffd711911d7775ab66c2d338", "formal": "0f8a9a0f7949196f5416743bd8a221fdb25a6e7a7e4fdc2aab984481cbeca631"}, "indices": {"certificate": "22b3767f4a9393efb99485bf788def69a9f7b8cb97335655dab059fc2e817e98", "formal": "cbf95aeb7f077289c711ac6d39c41cd71e3d46015b3206e5447878c0f60688eb"}, "inputs_receipt": "0952008ba99688557ccc135dd862c76064be8edb5bade8db440287cb77b98504", "ledgers": {"certificate": "f28e461a1691dd37f4b0fc79b47d5da4bb9cdec95b527864e19e5bf2b59c3a45", "formal": "a477d4be81d4795f40a9545426a737cc1e4dba45ce239d11274f7f9493c31962"}, "list_sha": "d43ea858893ca7fb5b22b3e568ac15ff0eb6e801297e9af2af7a90dabad149de", "n_windows": 2915, "parent": null, "rank_sha": "809bd92dc585d176f980444d0b3f2422981c6f136710066fd46862b80f12b418", "rc": 0, "seed": 20261008, "sha": "26a14d0d28cdb05218b2f00f56ef4bb6e35aabc077546fbf980abf419e8f5dfc", "stage": "I01", "ties_sha": "8f48420da31e7a55c9788379617fa514fb24fed542068410456a01e95aba20a3", "when": 1798389543.3626025, "windows": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931"}"
C2906 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_I01.txt | 25 | contains "SSH_EXIT 0"
C2907 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 163 | contains "controls > 0 and refused == controls"
C2908 | line | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\receive_I01.txt | 109 | contains "complete.json observed 26a14d0d28cdb05218b2f00f56ef4bb6e35aabc077546fbf980abf419e8f5dfc expected 26a14d0d28cdb05218b2f00f56ef4bb6e35aabc077546fbf980abf419e8f5dfc"
```
