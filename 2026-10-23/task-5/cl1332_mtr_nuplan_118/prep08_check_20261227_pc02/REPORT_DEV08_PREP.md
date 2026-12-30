# 118 MTR nuPlan 开发集 08 无标签核对本机准备 [C2420][C2453][C2740]

Tier 1 - 错把已查的装批误差当作槽序结论，或套用旧种子的回执，会误报评分条件。此件没有现场效力 [C1800][C2403][C2420]。
Action: none
台北 2026-12-28 00:07。供统筹核收。四个候选共用同一正文，I01 是第一笔可独立审定的 CPU 工作。准备截点的四个记录名均未占，本机合成未接站、未取研究输入或模型。现场只依另给的首单及顺序单，07 已另交两笔实证 [C2850][C2851][C2852][C2853][C2854][C2855][C2856][C2857][C2858][C2859] [C13][C27][C2400][C2401][C2402][C2740][C2754][C2756][C2759][C2779]。

## 0 原批、接续与排重

原准备单和路径补条核对见两组脚本与原始记录。查询订正件先核相邻回执及填时后摘要、末行，再核 18 个不同来源，未见与原始命令和错误输出矛盾的证据 [C2420][C2421][C2453][C2454][C2502][C2503][C2504][C2505][C2740][C2741][C2742][C2744][C2749][C2750]。
08 原两账、回读、全量比较和 11 片查因已交，不再发这些任务。08 查因的原判只针对装批。旧汇总报告 64 路超过 1 毫米的 2238 个动作、6 个首选变化，不能从几乎并列的概率推定替换动作的首选轨迹完全相同。前次交班与准备期的本机记录未见本轮四笔已办或同号在途，发前仍需原岗和统筹核最新状态，不能据本机推定站端目录未用 [C2403][C2408][C2411][C2412][C2503][C2756][C2803]。

## 1 复用边界

绑定 08 末轮、原两作业、原头和账清单，不以 06 或 07 回执替代。原 GPU1 证书检查作业用于 T3、B10 的模型和输入身份，样本由这两个原程序按各自清单选，未把作业里的 K4 固定子集当成母集。权重说明指向 118 原本地末轮文件，按原构建器装载核摘要与 08 的 A1。没有另拷检查点 [C2700][C2701][C2702][C2703][C2704][C2705][C2706][C2707][C2708][C2709][C2710][C2526][C2800][C2801][C2802][C2808][C2713][C2715]。
T1、T2、T4 原表明确各颗共用。旧原口第 10 行给出 100 窗、146358 动作、3100 删除、143158 替换及输入清单和程序摘要。原启动件第 9 行把 T3 名单复制到输入核对目录。名单和未满槽表的锁定值取自旧 T3 行，不复用其模型结果。I01 核原输入清单、两处名单、共用程序与原回执各项，再核 08 正式账头绑定的 entry_tp.py 和 editor.py 现件。错一项停止，不重做旧输入实验。旧 T124 汇总自身没有名单及当时编辑器的独立摘要，历史同源依靠启动件、程序、清单和现件交叉核，不能补称当时另有实测 [C2430][C2714][C2728][C2729][C2730][C2734][C2742][C2754][C2804][C2805][C2806][C2807]。

## 2 申请顺序和逐笔条件

原口 run118.py，以下按首单及后续 r3 的实际顺序和超时列出，取代准备期的次序及超时建议，四份脚本原样。首单 I01 独立，续单须等 I01 实退、验回、报统筹后，才依次接 T01、P01、B01。逐笔核无冲突、无撤回和记录未占，上一笔验回后再接，不可重发。两单独核分别 51、58 件。准备件不充作现场收件，现场每笔合流另交 [C2042][C2192][C2193][C2420][C2453][C2740][C2754][C2762][C2763][C2764][C2765][C2850][C2851][C2852][C2853][C2856][C2857][C2858][C2859]。

    python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_I01.sh dev08_118_I01.txt --timeout 14400
    python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_T01.sh dev08_118_T01.txt --timeout 14400
    python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_P01.sh dev08_118_P01.txt --timeout 28800
    python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_B01.sh dev08_118_B01.txt --timeout 28800

I01 在 118 原目录 /home/thsxw/mtr_eval_118_20261212/prod_r1 下独占新根 DEV08_CHECK27_A01，四笔各占同号子目录，已有即拒。只在 I01 的本地视图链接两账 w、HEADER.json、LEDGER.jsonl，新索引落在视图下。使用原 score_gates_r2 的程序、缓存及清单，两种装批各核 2915 窗、2563170 动作、次序与身份。RANK 十工重建正式账输入，摘要差、次序违规均须为零，原对照有效。完全并列十工核正式账，按替换动作的首选轨迹原字节分组，单列等同原生的项，再统计其余组，首选没有在六路中出现一次时原程序拒绝。以上串行，CPU 不加载模型 [C2429][C2707][C2711][C2712][C2713][C2716][C2717][C2720][C2721][C2722][C2723][C2725][C2731][C2754][C2762][C2815]。
P01 专为回执补字段。原全量比较只留总体和超线窗计数，缺双索引、逐动作输入摘要和差异，不能直接包装。沿用原九工 CPU 写法，按索引读两账的每一对应分片并核清单摘要，按原顺序生成 DIFFERENCES.jsonl 与 RECEIPT.json，保留两边索引和差异文件摘要。会逐动作算回执所需的 30 帧距离与概率量，不调用原全量比较或重做双精度查因。原 0.1、1 毫米线和翻转可达性照旧。程序退出 0 也可能交出 hold，照原样报，处置仍需另签 [C2447][C2448][C2450][C2453][C2723][C2724][C2732][C2733][C2754][C2763][C2818][C2819][C2820]。
T01 只用 118 GPU1，原两工预算 4608 MiB，核 959 个未满槽原生输入与 100 窗 3100 个单槽删除。原样再跑一遍即 T5，重复不等不得归因。三种填充有变化按原表记敏感，正对照无变化或支持不齐则停。原 T3 名单与 UNDER.json 的摘要现场再核，未取旧颗重复结果充当 08 [C2715][C2719][C2727][C2730][C2743][C2754][C2764][C2809][C2810][C2811][C2814]。
B01 只用同一 GPU1，八工预算 9216 MiB。打乱周围对象，100 窗、3200 动作、四种次序，共 12800 项。按原程序核证书基线、正对照和有效项，报最大差、超 0.1 与 1 毫米数、首选及保留变化。有效项超过 1 毫米或首选变化，保留原 over_line、原详细件与实退，停止，不签通过。原 06、07 有等距邻居取序问题，08 目前没有槽序结果或已证原因。若超线，须先交本颗证据，另审查因及处置，不借本单启动。原 RANK、B10 双通过才按原程序生成两张正式索引绑定回执，装批与槽序两类处置均不借旧签字 [C2403][C2429][C2711][C2713][C2718][C2726][C2727][C2754][C2765][C2812][C2813][C2816][C2817]。


两卷沿原程序在 prod_r1 与 /home/thsxw/labdrive_home/mtr_formal/nuplan 按字节核 40000000000 和 500000000000 的可用量条件。显存按两笔各自实际可用量判定，卡号 1、GPU-911e7491-9515-5b40-860a-2a3e24c60be8、NVIDIA GeForce RTX 4090，允许共卡。CPU 笔首句查编号，子进程隐藏卡。每步原始标准输出、错误和退出件留本号，保留原任务的 cache、tmp、home 使用。原口本地合流在 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records 下，记录名见各命令，核请求、余量、各步 BEGIN 和 EXIT、摘要、COMPLETE、END_08、SSH_EXIT、包装退出。后续回显的父摘要和双索引还要对 I01 实收，字段自述不能替代比对。超时、断链、错配及其他意外保留第一份原件停报。P01 已知 hold 按 r3 留存，满足既定条件才继续独立 B01。B01 按实收分 over_line、fail 和其他情形，不能由返回码推断超线 [C2042][C2192][C2193][C2704][C2754][C2850][C2856]。

## 3 验收、前提与命令扫描

原三张验收表及其反例沿用，本次没有重做旧试验。新计划列明来源、预期、通过及单字段拒例。共用正文、打包及本机合成原件和原始输出附后。四份请求与原正文一致。错颗、错权重、错清单、换索引、把超线写成 ready、改重复标志、少 1 MiB 等合成反例按预期拒绝。合成保留敏感和超线分支，未发故意损坏的脚本。原测试草稿未执行，运行前改用本机模拟的 POSIX 路径，属路径语义适配。结果只证明所列元数据、接口及判断，不能证明实机资源、安装或模型输出 [C2429][C2430][C2719][C2754][C2755][C2756][C2757][C2758][C2759][C2760][C2761]。

原路径多一层的初错、诊断、差异及订正输出保留。另一次原查询模式在下划线前误加转义，末尾时间命令成功不能覆盖本次报错。按补单只去该转义后命中原行，保留首次命令、诊断、差异和复核结果 [C2453][C2454][C2740][C2741][C2742][C2744][C2745][C2746][C2747][C2748][C2749][C2750][C2751][C2752][C2753][C2766][C2767][C2768][C2769][C2821][C2822]。
扫描工具首错为第 122 行源代码解码，原输出含未生成清单的后续读错。诊断所见长行和全文均能按 UTF-8 解码，未推定解释器内部实现。按 v4 E 分段书写同一说明、另用新输出名，范围和内容未改。原错、原调用、原值、差异及新底单均保留。现场值守期间 PC 引文显示助手缺 C2420 正文缓存，抓取同一已绑正文才显示，原错误、诊断及差异见附记，核对未变 [C1800][C2420][C2770][C2771][C2772][C2773][C2774][C2775][C2776][C2777][C2778][C2779][C2860]。
原岗 Codex 命令扫描及逐件前提以原表附入，准备段覆盖 156 次外层调用至本会话记录第 13129 行。说明中的 SSH 字样与实际命令区分，07 现场两次另表列明。该截点后是新脚本输出、展示、本文和门禁读回，另有独立现场令的 08 接班与执行，另列实发、退出和扫描。本次准备范围未发现清理、删除、发信号或改卡命令。材料中内嵌名单的旧脚本只用摘要、具名程序行，不取作本机研究输入 [C2528][C2743][C2778][C2779][C2850][C2854][C2856][C2860]。
SUPERSEDED-OK run118.py 两份现场令指定的原口 [C2042][C2850][C2856]。
SUPERSEDED-OK basis08.py 原失败件只保留初错来源，实际扫描用 basis08_v2.py [C2770][C2771][C2778][C2779]。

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
C2408 | sha | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt | b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8
C2411 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN08_AFTER_EXIT_20261226.md | f65e511acc61c1e51560b20a76213f0257dd8170866ad54317f0f2a0da79daca
C2412 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_NUPLAN08_AFTER_EXIT_20261226.txt | 1e9f7be0e0b3e4a948aa3d60df57e7274be601f3522a7afc537fc70b5ea1ab9f
C2420 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_NUPLAN_118_K407_CHECK08_20261227.md | de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900
C2421 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt | b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446
C2429 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_SCORE_GATES.md | 060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a
C2430 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_T124.md | b8d20cb6b9fe0e7a8ad3b8723737bcd7a8cf6f666809d8945e8ded458ccf11de
C2447 | sha | T5\cl1332_mtr_nuplan_118\exec\kit08\full_compare_r2.py | 0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b
C2448 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C2450 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\compare_packing.py | cf449708b7431159d355513524fef12ba30075a7eddb9743f547579db527bf30
C2453 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_NUPLAN_118_PC_PATH_20261227.md | 5861250ef4ffcbd2e2adfbb701f207df840608c7ca1e820f05d16290cf71d263
C2454 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_NUPLAN_118_PC_PATH_20261227.txt | cfff7be40ced72c933a02464cf10dc78ff0a195e69b610c4747bd8eddb9b70e0
C2502 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc01\prep_bound.py | ce0bb11f7f0c1add7087059a7b7d0df6d7f8b58938bb67a8a85127660e7bc75b
C2503 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc01\records\prep_bound.txt | c504a99e87ac2d531575f6788d99879ecb494f1ad38e00ab58a5b2555e030860
C2504 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\resolve_pc.py | dd671f1643a8b002e8c463689c15176d99e41e75411196367491f40c2d4a5392
C2505 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\records\resolve_pc.txt | 03f9a232624ee2d48ce53a99c7856e49df51a658ff64e356b1ac48df1aa3d515
C2526 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C2528 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C2700 | sha | T5\cl1332_mtr_nuplan_118\exec\report_s08\DIGESTS_S08.txt | b48e6f416a28ebfc3989983d981bb6bcb8484f51b26d95c7045420dd5e477cca
C2701 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\config_s08.json | c19d584fe94cc60ddea016e265b7543103ed012d845f0d0d891919a57c224025
C2702 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_formal_s08.json | 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f
C2703 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_certificate_s08.json | 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c
C2704 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\gpu1_cert_off_s08.json | e9bc3a149eda6c384e4ab3c10c7f8c70fdc3e69a0127b6759e899a7fc05eb017
C2705 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_r1\jobs\checks_gpu1_s08_w2\ORDER.txt | aafb0a001ea7655d0ecdcd76e39a3f90bf1b8ef850c30424d583baee1d1df5f5
C2706 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_r1\tools\chain_checks_s08.sh | a4e699bf9da90f09715c53eaacc39190e57aa8ce5d02e0d7ada8e13bbad06f4f
C2707 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\ledger_4090_s08_pc.py | 468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262
C2708 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\payload\EVAL_08_118_GPU1.json | 602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45
C2709 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\payload\WEIGHTS_08_E40.json | 7dacbf49081746b7adf58f76c3b60602d4773a14b9ae9d2dd81b8bceb65ae731
C2710 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\payload\A1_DERIVED_FROM_06_SEED08.json | 04d51faca65d48f2f729d2d3bfc11eae30c9cac40d61f60720c928e1f944565b
C2711 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\chain_gates.sh | ff3af519746228314bb7c1780d915cdb9ea0b868fc965c4d530b5555799f3657
C2712 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\SUMS_r2.txt | 3a11643f6215317023321f14e1e6d7027f2cb86be0dc8ee44ddd67e0043ec87f
C2713 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C2714 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\t124_mtr.py | b83c2d868c120d01a6235f6e386c22cdadacfb860b56e2a5f033804a8fbd81c3
C2715 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\t3_mtr.py | bb70200cf431613b3de54539b6ef515c2afdf57c9a9995feb06fe603489ab46f
C2716 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ties_mtr.py | 9ff73d4160801a5e3efdbc9d1a221e383f973020ed6df8937f28cc8abd7d39d9
C2717 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_ties_start.py | 48cc261e44542921502652f3d3e39ef1ba07da6f0b575b2bcb99976b057b8540
C2718 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309
C2719 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_T3.md | 903a7fa5aa08a27a1e7d5077ddbe4121db4765b0360b855368a8025a3bf53da1
C2720 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\index_mtr_ledger.py | f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e
C2721 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\__init__.py | 1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782
C2722 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C2723 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C2724 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C2725 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C2726 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C2727 | sha | T5\cl1332_mtr_nuplan_118\exec\APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md | 66124535465b07008b756a505c72d20472b79a1ad79f4db2cc7c42ee20f64771
C2728 | sha | T5\cl1332_mtr_nuplan_118\exec\EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2
C2729 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_01.txt | 87512c7f592e60de35866f674874ac42904860529abff0d39a1f2847c6717420
C2730 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | c46446aa39451cc2c29b34c9d21662cdd42035bb17d306f90ff708b85b90a937
C2731 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\build_start_r2.py | d224531de4133516e8f37befb59b1596ca1b3e349888046ba0b49c073591b8cf
C2732 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\packing_parallel.py | 88332c005719cd3e54798a69672ac685aa896d0e9d2fa445644b29e56d21dc86
C2733 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\START_PACKING_r2.sh | 2f2fb38648c45c58d915ea5c16445ce5c1dbd2602e0589a132cfc6968761ea8a
C2734 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\START_T124_r1.sh | be140fabb904236cbbc08e84d1902338bceb4500a1f23b7aa05cdd1ab9e58dff
C2740 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_DEV08_PATTERN_20261227.md | 0e395ad6726aa1e5395a4bd6b107a12878f2b7ba5d37e69cf3a904c731059879
C2741 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_DEV08_PATTERN_20261227.txt | f7b6423c424180401b904dba290adc8ba6ed0dc39c59e7be7171c0d4020d02ee
C2742 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_dev08_scope_27.txt | 22d1fcbf19c9dbe67b20e70ba5df620d462ef5328a1a931dc020eb137ba52b55
C2743 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\START_T3_r1.sh | 4d05c840c36ab4daceedb26f8ca2fec32ab8624d85628f2884f8335ef4bdcc30
C2744 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\local08_pc_search_27.json | 9465f51c1f0e4524f9341a6d9ee2210e87a307c1532859dcf04ed3419b5dd13a
C2745 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc01\lookup_record.py | cf7b01b21308ffe51917c58f5b7ed8dbf468f01c52cb420deedcf3a592111bd3
C2746 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc01\records\lookup_first.jsonl | 6328fbbaf6f7d2a402a92f48ed316b5c541e26e2b275b820350b43aeb720ed8c
C2747 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc01\records\lookup_diagnostic.txt | bb233c416004df374b201d6565659cb9e1e641f87a19779214e2e0d8720eb3bb
C2748 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc01\records\STOP_08.txt | dddcdb0fcc0fd468659b5dbd9655a00dde591112402c69716c78f76c487986fc
C2749 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\bound08.py | 5835e08c03261b5d5c02b2a286248b5d7411957d57e4fbf1da19f9135da840ca
C2750 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\bound08.txt | 1d95fe59b251a2378e5e9cf93cc6be53dc5b15d4f3a25666ab7d98b3ced45967
C2751 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\lookup.diff | 83ec4f8df679a13d5f890dac8957efed89a322a0e2dc03ab24b39b30a748f0f6
C2752 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\lookup_second.ps1 | 0a12d7fbe33e360658b6c6b7e4bd2e4e94bdf5e64f84d2f537ddc7a3aee782a7
C2753 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\lookup_second.txt | dda8c434e90741d5d46ae51757e7bb9ed48d917745cd341b97da45698803f1d8
C2754 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\gate08.py | 100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0
C2755 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\pack08.py | 78e11c91f78db2afc7c614bc824f5aaf055b21990cd2c0dc3670e556eb1234fd
C2756 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\pack08.txt | c3c6db0ace05a687604d1bc45ca58964246b5a155de41abd93fb6ac005c10eea
C2757 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\PLAN_DEV08.txt | cc534e1caf7f51f9ab2af5687b9ce0fe77a2d14d3990dbcc56548e6c91ed96de
C2758 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\tests_posix08.py | 5d30066374f3662e1a9af090521d0c4c5360d918e50880ea7826bf3f5eda0f9e
C2759 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\test08.txt | ac3ff88802ca4e36cd4d93df228a047048e919ff4f6db662add3e2d683b184f3
C2760 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\PC_PATH_NOTE.txt | 8ceef182a3de901bf3847d7d70c846f0084e26b68915506a5bb6bbf92de309b5
C2761 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\test08.py | 370808b116c92f021de27de431fffc5c019221ceeaa5451d38a3a58a0777d248
C2762 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_I01.sh | 86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5
C2763 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_P01.sh | a8022e615785c02daff3efe60409300196f7892c89feb1d41210122a081cb6f9
C2764 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_T01.sh | 9dda320ca2f04ff1d3f96b76ca0bd4942108463de78caed6a6cc216e52626a83
C2765 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_B01.sh | 416f95fafb14413e494add24b0c2c035f56b27bdbd8f8e1ae8b2423ee8b50c38
C2766 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc01\records\source_lookup_first.jsonl | 846fbf095d7793867a8c74f177996d7792650a30464818a6f0120a877e1143a3
C2767 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc01\records\lookup_diagnostic.txt | 3c746690e5a9b982a55298852acc94741d829791ee306f1483ee89bc366e8cf5
C2768 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\records\lookup.diff | 5e16c590daa1f5d61e7619e5f8624e1439bbc4c48323897fc2c2f729120e3ccd
C2769 | sha | T5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\records\lookup_corrected.txt | ca11f4e1b9733d2fd53ca00922ff3b7508be6f8c738720e37c18241f20032d00
C2770 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\basis08.py | 11bbb2ac8c504b55859f66cc8e86a0edf7e04c268d4c2c4f1533fc20c7551809
C2771 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\basis08_first.txt | 663ad31878f24e6013b7a9a7b543ad9ddb165e0da60df74b26385558a0efe743
C2772 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\inspect_basis.py | 950819963a624919be44f45f51e681c644cb0a87160f245512c5376997ae1a3d
C2773 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\inspect_basis.txt | 511239ff2c9af5d84ec9a02448b0724850b870cc7054b756a3907de8e00c287b
C2774 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\scan_original.jsonl | 4840fe41eb633bd1a6e7107d921c6ed1e11080d803e6a2b5842466188e787d37
C2775 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\inspect_line08.py | 3ab86f468306eb3272e29baff726780f16c4bc6abb7cad77015007154d8ce395
C2776 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\inspect_line08.txt | b1a33fadd8fdb107feb0bbad67d8f4b6d2f88fdada59a0f6134964c75509138a
C2777 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\basis08_change.diff | d4b60d7b6fcbb2f8b65f18fad84c6ef5149f53edcf9efb2b57c47299d23830b1
C2778 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\basis08_v2.py | 80ba92ca6d479df1a90c1d1c838bf7031d4d098aff2d54d021b47ce60b775da2
C2779 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\basis08_v2.txt | 0cd7a30357f9010ed1a7cfe595f7598ad9694fb6be0a959e31de9e16cf710285
C2850 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_I01_20261228.md | 05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513
C2851 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_I01_20261228.txt | acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024
C2852 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_i01.py | 4d7806addb1fbd329fd3ba5e2875635f3b28d94ca634d69e544b8838a80b47de
C2853 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_i01.txt | 26d3aac239733590d7bd33706ad5d0a29c37e3ab1e8d5d41149e9326b3d46c72
C2854 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\REPORT_K407_118.md | a4ffabfd77b0ab2c9507cc4cd45bd5d85f59051b7051e4b438fd92fe2e982001
C2855 | sha | T5\cl1332_mtr_nuplan_118\run_k407_118_pc01\CLAIMS_REPORT_K407_118.txt | c83e469e3376892666b787a46e65d9c375b503ff788c194fa2f99dfbdcbe98cd
C2856 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_FOLLOW_20261228_r3.md | 48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb
C2857 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt | 360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4
C2858 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\step0_follow.py | d22e933cda720f4a3ebc329d4ecdb2a9758d960e8e1298b1782e89789525b8d1
C2859 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\step0_follow.txt | 79dfa6ae74e1be43f38996b61ab2d901a1ed4e8883eb79e792270be3789f8e4d
C2860 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\display_note01.txt | a27c430033c1151e493d0ffd423e34ff6f06765d48225f9bcf938303d44567fa
C2800 | line | T5\cl1332_mtr_nuplan_118\exec\report_s08\DIGESTS_S08.txt | 2 | contains "prod_formal_s08 ledger_jsonl_sha256"
C2801 | line | T5\cl1332_mtr_nuplan_118\exec\report_s08\DIGESTS_S08.txt | 6 | contains "prod_certificate_s08 ledger_jsonl_sha256"
C2802 | line | T5\cl1332_mtr_nuplan_118\exec\report_s08\DIGESTS_S08.txt | 10 | contains "checkpoint of seed 20261008, epoch 40"
C2803 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 95 | contains "T3、T5"
C2804 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_T124.md | 3 | contains "各颗种子共用一份"
C2805 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_01.txt | 10 | contains "146358"
C2806 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\START_T124_r1.sh | 9 | contains "t3_r1/T3_LIST.json"
C2807 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | 16 | contains "d43ea858893ca7fb5b22b3e568ac15ff0eb6e801297e9af2af7a90dabad149de"
C2808 | line | T5\cl1332_mtr_nuplan_118\exec\s08_r1\jobs\checks_gpu1_s08_w2\ORDER.txt | 3 | contains "gpu1_cert_off_s08"
C2809 | line | T5\cl1332_mtr_nuplan_118\exec\APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md | 69 | contains "（T5）"
C2810 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\START_T3_r1.sh | 346 | contains "4608"
C2811 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\START_T3_r1.sh | 349 | contains "--workers 2"
C2812 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\chain_gates.sh | 44 | contains "9216"
C2813 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\chain_gates.sh | 45 | contains "b10 $s 8 0"
C2814 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\t3_mtr.py | 124 | contains "R0prime"
C2815 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\ties_mtr.py | 24 | contains "seen.pop(native"
C2816 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 269 | contains "not r['top1_same']"
C2817 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | 39 | contains "b10['status'] == 'pass'"
C2818 | line | T5\cl1332_mtr_nuplan_118\exec\kit08\full_compare_r2.py | 95 | contains "windows_above=above"
C2819 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\packing.py | 66 | contains "DIFFERENCES.jsonl"
C2820 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\packing_parallel.py | 52 | contains "formal_sha256"
C2821 | line | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\lookup_second.txt | 2 | contains "t124_r1/t124_mtr.py"
C2822 | line | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_DEV08_PATTERN_20261227.md | 7 | contains "去掉它紧邻的反斜杠"
```
