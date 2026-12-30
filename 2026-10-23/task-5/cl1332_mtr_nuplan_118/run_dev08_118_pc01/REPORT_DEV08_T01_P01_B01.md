# 118 MTR nuPlan 开发集 08 后三笔原口收件与槽序停报 [C2570][C2595][C2608][C2650]

Tier 1 - 把正常退出当作科学通过会误发回执。本件按原字段分报，不给处置或接标签授权 [C1800][C2429][C2650]。
Action: none
台北 2026-12-28 00:59。B01 槽序核对超线，未出通过回执。P01 装批保留 hold。T01 填充实比无变化，原输入重跑相同。三项各自结算，无补发、接标签、评分或新查因 [C2570][C2595][C2608][C2650][C2684][C2685][C2686][C2687][C2688][C2689][C2693]。

## 0 第 0 步、原口和验收

负责人同意范围为 118 两项无标签工作，原 07 单独结算。初始 FOLLOW r3 第 0 步 58 件。按负责人并行原话及 PARALLEL r3 的 52 件加一条行证，撤销三笔间串行等待。EARLY_COMPUTE 独核 53 件，只接未发分支。B01 又在同号未发未占时改由 r5，核 51 份摘要、2 行、2 项计划。各单先核相邻回执末行与填时后摘要，再核原答、权限、原包装器、实用脚本和未占情况。未见撤回、同项在途或交叉发令的证据。各单第 0 步原件与输出按次保留 [C13][C27][C1800][C2400][C2401][C2402][C2420][C2421][C2570][C2571][C2590][C2591][C2592][C2595][C2596][C2608][C2609][C2650][C2651][C2652][C2653][C2657][C2658][C2659][C2660][C2661][C2662][C2663][C2664]。
I01 原程序未改，以下三笔都用本颗末轮身份。前置取已成索引。初始索引与 RANK、终态凭据对照依据为 I01 原合流、首单和 PC 实收，未引用其被拒稿作完成依据。T01、P01 在计算完成后逐一核 I01 完成摘要和双索引，B01 计算不消费 RANK，须通过后才会进入末端出证核验。三笔依各自的授权独立运行 [C2432][C2439][C2457][C2458][C2538][C2566][C2567][C2600][C2601][C2620][C2655][C2656][C2665][C2680][C2681][C2691]。
以下是本次实发原命令，每笔只发一次。由原口独占各自合流，按进程真退取回。本机原件及前提在声明区和底单按路径列出。站端各笔在 /home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CHECK27_A01 下用 T01、P01、B01 同名子目录，工作者文件和差异明细留在原端。原脚本按所批范围读依赖及无标签材料 [C2042][C2043][C2048][C2601][C2602][C2603][C2620][C2621][C2684][C2685][C2686][C2692][C2693]。

    python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_T01.sh dev08_118_T01.txt --timeout 28800
    python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_P01.sh dev08_118_P01.txt --timeout 43200
    python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\COMPUTE_B01.sh dev08_118_B01.txt --timeout 43200

| 12 月 28 日台北时间 | 本机受理 / 计算开始 / 本机实退 | 两卷实余字节 | 设备实据 |
|---|---|---|---|
| T01 | 00:21:02 / 00:21:07 / 00:49:56 | 128096088064、15051921698816 | GPU1 余 18996 MiB，两工需 4608 MiB [C2684][C2687][C2910] |
| P01 | 00:21:20 / 00:21:22 / 00:57:21 | 128489066496、15051921698816 | 九工 CPU，计算隐藏 GPU [C2449][C2601][C2685][C2688][C2911] |
| B01 | 00:27:59 / 00:28:05 / 00:42:16 | 129877655552、15051914276864 | GPU1 余 17245 MiB，八工需 9216 MiB [C2686][C2689][C2912] |

两卷条件按各笔即时可用 40000000000、500000000000 字节，T01 和 B01 均为 118 的 NVIDIA GeForce RTX 4090，GPU-911e7491-9515-5b40-860a-2a3e24c60be8。首读 18996 MiB 覆盖 13824 MiB 合计需求，后开 B01 在本次 17245 MiB 余量下也足够，未二扣、不等空卡。各笔结束交还对应时段，最后一笔为 P01。余量是原时点观察 [C2191][C2192][C2193][C2595][C2650][C2664][C2684][C2685][C2686]。

## 1 两笔正常退出及各自结论

T01 前置正式索引，P01 前置双索引，均在各自 SPACE 前报出。各自的计算、END_08、SSH_EXIT、包装器均退 0。两份 COMPLETE 依原序列化重算，父摘要、两种索引与 I01 合流第 21 行一致。原始摘要分别见 T01 第 12 至 14 行和 P01 第 11 至 13 行 [C2601][C2666][C2680][C2681][C2684][C2685][C2687][C2688][C2913][C2914][C2915][C2916]。

T01 两工退 0，阳性对照有效。A 为原未满槽输入，B 为 100 窗的单槽删除。表内实比的五字段均无变化，首选变化、最大坐标差和概率差均为零。原样重跑 4059 项全同，三种填充按原表记 invariant。P2 没有可复制的非目标已占槽时依原程序跳过，跳过项不计实比 [C2431][C2459][C2602][C2684][C2687][C2917]。

| 组与操作 | 输入 | 实比 | 跳过 | 非有限 | 变化 |
|---|---:|---:|---:|---:|---:|
| A 原样重跑 | 959 | 959 | 0 | 0 | 0 [C2684] |
| A P1 | 959 | 959 | 0 | 0 | 0 [C2684] |
| A P2 | 959 | 956 | 3 | 0 | 0 [C2684] |
| A P3 | 959 | 959 | 0 | 0 | 0 [C2684] |
| B 原样重跑 | 3100 | 3100 | 0 | 0 | 0 [C2684] |
| B P1 | 3100 | 3100 | 0 | 0 | 0 [C2684] |
| B P2 | 3100 | 3100 | 0 | 0 | 0 [C2684] |
| B P3 | 3100 | 3100 | 0 | 0 | 0 [C2684] |

P01 对原双索引逐窗核身份、动作顺序及输入摘要，并用原差异格式。2563170 个动作，首选变化 6 个。全 64 路同号轨迹前 30 帧的最大坐标差 865.4670842198495 毫米，与原报告展示精度一致。按原 0.1 和 1 毫米两条线为 hold。未用首选自身轨迹差替代全模式比较，未重跑旧查因。本机核回两索引及汇总回执的规范摘要，差异文件摘要由站端原程序核，明细未取回 [C2403][C2408][C2447][C2449][C2554][C2556][C2570][C2601][C2603][C2685][C2688][C2918]。

## 2 B01 原号停报

首步取正式索引，核 08 原证书账及锁定输入。八工均退 0，100 窗 3200 动作各四次序，实得与应得均 12800，全部有效。原证书基线差异 0。阳性对照 100 个均超过 1 毫米，最小 1759.7149773190602 毫米 [C2429][C2432][C2457][C2463][C2489][C2620][C2621][C2686][C2689][C2919]。
最大差 308.4288207237803 毫米，超过 0.1 毫米为 4464 组，超过 1 毫米为 3914 组，首选变化 0，保留编号数组变化 33，最大概率绝对差 0.022844702005386353。原判据对有效组按超过 1 毫米或首选变化判超线。此次超线来自坐标差，首选未变不免除停点。未把其他种子的已知原因推作本颗实证 [C2457][C2570][C2650][C2686][C2689][C2919]。
原 B10 行明确给出 over_line。工作步、END_08、SSH_EXIT 各为 3，包装器为 1。原始汇总和明细摘要在合流第 12 行。先按原号停报，只作 PC 停报留证。未到 RANK_BOUND、末端 I01 及出证步骤，没有本次正回执或 COMPLETE。PC 停报核对程序正常结束只表示原事件与退码对上。未启动额外查因，原因及处置待另定，不能放行评分 [C2042][C2429][C2457][C2458][C2620][C2650][C2667][C2686][C2689][C2920]。

## 3 验收计划、前提与扫描

原验收表及本机计划、已做正反例直接沿用。早接及出证时序用统筹已核的替身材料，覆盖先算后取父件、错索引、错颗、缺 RANK、不足显存及超线不出证。实际只经历本次记录所示分支。PC 接收分版本留摘要，旧件不执行或不用于被替换的分支。本机显示缓存缺项的诊断与原错留存。首笔报告第 28 行摘要归属退件单列，未改其原稿或核验逻辑 [C1800][C2429][C2431][C2539][C2541][C2542][C2584][C2585][C2605][C2606][C2607][C2622][C2623][C2624][C2666][C2667][C2668][C2669][C2670][C2671][C2691]。
本会话前提、背景、工具和破坏性命令扫描原样附入，覆盖 UTC 12 月 27 日 16:00:45 起至第 14044 行的 111 次调用。第 13186、13203、13431、13674、13877、13894、14038 行的 SSH 字样来自稿件或工具说明。动态实发补注为本岗四笔原口，I01 第 1 至 26 行、T01 第 1 至 19 行、P01 第 1 至 18 行、B01 第 1 至 17 行。未见其他站点命令、清理、重启或发信号。其后补记为本机成稿、文证门禁与回读 [C1800][C2042][C2654][C2680][C2684][C2685][C2686][C2692][C2693]。
SUPERSEDED-OK run118.py 审定原口 [C2042][C2608][C2650]。
SUPERSEDED-OK transport.py 该原口绑定的调用 [C2042][C2043]。

```claims
C2570 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_FOLLOW_20261228_r3.md | 48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb
C2595 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_PARALLEL_20261228_r3.md | 705269b257511745cc39e7171c6f179e26632a3fb3e57e7cffe828437da61e9c
C2608 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_DEV08_EARLY_COMPUTE_20261228.md | 2441dc4837d532f14a02aacb6786ee0b143e5efb3b3cf978c3443f63a3c0dad3
C2650 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_B01_COMPUTE_20261228_r5.md | 2f790aba2f95aea10ff08e683fdafaa3ce44e471be7c481c641633f283b71ab2
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2429 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_SCORE_GATES.md | 060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a
C2684 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_T01.txt | 97caae37a69025f58c4c3f2438944ea4f10b4a692abbe4ae2f0001431051a200
C2685 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_P01.txt | 409561cd487063ce21c7d43425e38c814aceb7cc23f24de9dd7dc5047f34d316
C2686 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_B01.txt | 10a6d1fa8c938fd14c5c3a8bb153c3009bbb0599992a9d6552267b134c0ea91c
C2687 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\receive_early_T01.txt | b877d7d659aac9260c71e6edf78f064c120eda35871aad890e806761616d27d8
C2688 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\receive_early_P01.txt | c8d9786111bad35570ab980f74297eda245243535200cc43000a17fd4515fe9c
C2689 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\receive_r5_B01.txt | f2b56dfc1045dce4eb99f82a2c4a4abaf61b310a4c302672a0d1bf05b15a3949
C2693 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\basisfollow08run.txt | abca11fd596fe8642b6d9e5dc72cca8efb830c5bc4018e83e97b29e72a8ddc97
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2400 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md | 329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595
C2401 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt | 89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96
C2402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_two118_27.json | eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1
C2420 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_NUPLAN_118_K407_CHECK08_20261227.md | de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900
C2421 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt | b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446
C2571 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt | 360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4
C2590 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_parallel_28.json | 2e208ffcf8f65196a45d7a7832e3b26381d80f1d3c177211d206af46c14817de
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2596 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r3.txt | f0a051f6eb5e8071993dc9fdd1f92917ceedc6749ef509913cd05f2e25ded6bd
C2609 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_DEV08_EARLY_COMPUTE_20261228.txt | f13c2874f6d24f2471129a63a075ac8b31eee0cbbe5df1a8e02a457c50e61b2f
C2651 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_B01_COMPUTE_20261228_r5.txt | 407f059c98e1b845714a257029aecc78c24afd42610f12a43334dc15e1fe6d53
C2652 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\REPORT_K407_118.md | a4ffabfd77b0ab2c9507cc4cd45bd5d85f59051b7051e4b438fd92fe2e982001
C2653 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\CLAIMS_REPORT_K407_118.txt | c83e469e3376892666b787a46e65d9c375b503ff788c194fa2f99dfbdcbe98cd
C2657 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_follow.py | d22e933cda720f4a3ebc329d4ecdb2a9758d960e8e1298b1782e89789525b8d1
C2658 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_follow.txt | 79dfa6ae74e1be43f38996b61ab2d901a1ed4e8883eb79e792270be3789f8e4d
C2659 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_parallel.py | 0882b9ea59f289feada2eb45361dc200874d3267e7fd60fa954162e087789a13
C2660 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_parallel.txt | bd80b3d48d9dd9431bcdaa0e318a75d9fb44478a0e10559579d478ee732bdc7a
C2661 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_early.py | 6bb911620d17fb1e0cce07c12ca3373429ed143219a484491b01199b868bf2e0
C2662 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_early.txt | 7120a4607c0d3492f0c93f4d375f5b65664952bc76c715308d2818aada6752c8
C2663 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_b01_r5.py | a947cb1ba94043bed69efaae30348e06095e6a248ebfb741f64b681d04c5f872
C2664 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_b01_r5.txt | c9037d07c8220f883b5e968f663e25f7ad7f1cde4097662cd92bcf709ad57ae7
C2432 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\chain_gates.sh | ff3af519746228314bb7c1780d915cdb9ea0b868fc965c4d530b5555799f3657
C2439 | sha | T5\cl1332_mtr_nuplan_118\exec\report_s08\DIGESTS_S08.txt | b48e6f416a28ebfc3989983d981bb6bcb8484f51b26d95c7045420dd5e477cca
C2457 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C2458 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309
C2538 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\gate08.py | 100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0
C2566 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_I01_20261228.md | 05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513
C2567 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_I01_20261228.txt | acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024
C2600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\i01_index_formal_prefix_28.json | cd8a1a6d032a202669973735b526d2ff009de149eb64ae3a551d1ecb330593dc
C2601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\parallel_entry.py | 7270dcf35c2d4704e5ca8c1895b3658b04ca6385490e68d2031785cece5f7dfc
C2620 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4
C2655 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_i01.py | 4d7806addb1fbd329fd3ba5e2875635f3b28d94ca634d69e544b8838a80b47de
C2656 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_i01.txt | 26d3aac239733590d7bd33706ad5d0a29c37e3ab1e8d5d41149e9326b3d46c72
C2665 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\receive08.py | f2cc307c70d73cec9b97ad8caa8aba5b750d6920a0dc58dd189c93af642ac174
C2680 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_I01.txt | 09a68b4b007037ffaf5fc6becbcac197e24e14913809d22ac677c799c46f16be
C2681 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\receive_I01.txt | 4d042b5218c2fadb2a3aedab449e26a3ac4aabfc7b3255c8b2b9f28af90d06ee
C2691 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\CLAIMS_REPORT_DEV08_I01.txt | e70dbf2ddc7de17f252f44c7318c84283964caeb78f3e7d42eb6411990612158
C2042 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C2043 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C2048 | sha | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519 | af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb
C2602 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_T01.sh | 8df0b99522818d21c0790f348def71c1c66f71a744a79ddce3ee6e3854527617
C2603 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_P01.sh | 229eed70af5702b0d1980c6eb2ee87881a7410068f75235bb30ad52372e97226
C2621 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\COMPUTE_B01.sh | f969636ff63fd6b231cabf2c87434ef1e386b42b43ffaf8f5c5e209dc0249fd7
C2692 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\basisfollow08run.py | d7a2de1a8c04f24876b55dcebdf20428b8dbac6a01587d1367fe7e7f77a88cfb
C2449 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\packing_parallel.py | 88332c005719cd3e54798a69672ac685aa896d0e9d2fa445644b29e56d21dc86
C2191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_vram27.json | 347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd
C2192 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620
C2193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt | 7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e
C2666 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\receive_early.py | 4ba21c766761c6c19de0fd9058ab6d9065ce22da8a4e890fa127ca560cb9d991
C2431 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_T3.md | 903a7fa5aa08a27a1e7d5077ddbe4121db4765b0360b855368a8025a3bf53da1
C2459 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\t3_mtr.py | bb70200cf431613b3de54539b6ef515c2afdf57c9a9995feb06fe603489ab46f
C2403 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7
C2408 | sha | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt | b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8
C2447 | sha | T5\cl1332_mtr_nuplan_118\exec\kit08\full_compare_r2.py | 0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b
C2554 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C2556 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C2463 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\ledger_4090_s08_pc.py | 468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262
C2489 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C2667 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\receive_r5.py | cf421107e5d416d1a88dd4eccf5d8eff9e772f7fd2fade66832a262e6623adbb
C2539 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\PLAN_DEV08.txt | cc534e1caf7f51f9ab2af5687b9ce0fe77a2d14d3990dbcc56548e6c91ed96de
C2541 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\tests_posix08.py | 5d30066374f3662e1a9af090521d0c4c5360d918e50880ea7826bf3f5eda0f9e
C2542 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\test08.txt | ac3ff88802ca4e36cd4d93df228a047048e919ff4f6db662add3e2d683b184f3
C2584 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\REPORT_DEV08_PREP.md | b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810
C2585 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\CLAIMS_REPORT_DEV08_PREP.txt | c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80
C2605 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_partial_27.py | 86aec639996f43820d68fb34926b84082c0097babb1d63ec20e63aec8bfbefd8
C2606 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\PLAN_28.txt | 6791ff8bc32126079bf56c694de7abe941a61251d20fa018d05a64dfa25ba74c
C2607 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_partial_27.txt | a65f80098f5fe844a8d3b05b8041b3fa97ffa47b5c3a60d0770341e4c7e4c7a4
C2622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\PLAN_B01_28.txt | f845ca4e8bd05ca5598404256923a7ed4527a63eecf716717c25390bbad1233a
C2623 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_b01_defer_27.py | 05bee42b7140c55471a69c0a2a2cfd85c9ce68ef7b34e7875460175ed2590d7e
C2624 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_b01_defer_27.txt | e5c564260fb57a6ee803cd3e2b0eea613b03c50cabf6c205896eef1a2924003f
C2668 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\display_note01.txt | a27c430033c1151e493d0ffd423e34ff6f06765d48225f9bcf938303d44567fa
C2669 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\EARLY_NOTE.txt | e6af806965355c37826a95b2877a2c2d154b4e293805c97558e7c8a7cef3020f
C2670 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\B01_R5_NOTE.txt | efd4b8286cc7b9a315f9a0621bc5195ceff749951052257978b1aa944f9e06ff
C2671 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\PARALLEL_NOTE.txt | 48ea853c707b8d46203f692090aa9afe3cd789ff956958923257f55e99c75b41
C2654 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C2910 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_T01.txt | 9 | contains "18996"
C2911 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_P01.txt | 9 | contains "format"
C2912 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_B01.txt | 9 | contains "17245"
C2913 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_T01.txt | 7 | contains "PREREQUISITES"
C2914 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_P01.txt | 7 | contains "PREREQUISITES"
C2915 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_T01.txt | 13 | contains "26a14d0d28cdb05218b2f00f56ef4bb6e35aabc077546fbf980abf419e8f5dfc"
C2916 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_P01.txt | 12 | contains "26a14d0d28cdb05218b2f00f56ef4bb6e35aabc077546fbf980abf419e8f5dfc"
C2917 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_T01.txt | 12 | contains "invariant"
C2918 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_P01.txt | 11 | contains "865.4670842198495"
C2919 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_B01.txt | 12 | contains "over_line"
C2920 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_B01.txt | 16 | contains "SSH_EXIT 3"
```
