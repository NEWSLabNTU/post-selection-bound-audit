# 118 MTR nuPlan 开发集 08 已成材料先算、总回执后核 [C13][C2590]

Tier 2 - 防止早算误作验收，或同一分支发两次。原岗独占各自记录，同一时段可并行 [C1800][C2590][C2591]。
Action: release run118.py
台北 2026-12-28 00:19。统筹按业主原批、研究规范第 07 版和核对纪律 v4，落实并行单第 1 项的未发分支更正。CL829 原岗明确接本时段。I01 原前台不动。**本单只替代还没发出的 T01、P01、B01 的入口、依赖就绪时点和外层超时。** 同一记录名和同一输出根，旧版、新版二选一，已发、已占或情况不明绝不补发。原科学程序和判据不变，无生产、评分、标签、拷账、留出或其他实验 [C13][C27][C1800][C2400][C2401][C2402][C2566][C2567][C2570][C2571][C2590][C2591][C2592][C2595][C2596]。

## 先核原证 [C2538][C2573][C2600]
原岗按第 0 步先核原答、两份并行相关单及回执和本单、无撤回、无冲突、请求关键原件和本机未用情况。对回 I01 正在值守的本机原口记录前 12 行，含已校验的同号输入凭据、正式索引原步退出 0、2915 窗 2563170 动作及其摘要。索引或 RANK 只在原口已报成后选用，未报不取。不得另探，不调用未列分支。若 I01 已在本单交班前正式核收，则沿既有并行单直接并发，无需改用早接。新入口接走的各分支不得再由旧单办理 [C2545][C2566][C2573][C2579][C2593][C2594][C2595][C2600][C2601][C2607]。

## 现场顺序由输入决定 [C2539][C2590][C2595]
T5 下 python -IB -X utf8 后用原 [C2042] 的绝对路径。三项参数依次为本段对应脚本绝对路径、本机原口记录名及超时。各笔独立前台，分别持有原口，值守到真退。额外超时只为末端留出等父件的时间，各笔原计算、显存、双卷与实物边界不变。首句、主机与落件方式沿原入口 [C2042][C2043][C2048][C2546][C2547][C2548][C2570][C2595][C2601][C2607]。
- T01 已有原输入凭据和正式索引，核齐即办 [C2602]、dev08_118_T01.txt、--timeout 28800。不等证书索引、RANK 或完全并列。GPU1 两工 4608 MiB [C2192][C2431][C2459][C2530][C2539][C2600]。
- P01 两边 INDEXED 和相应原步退出齐、身份及数量符合即办 [C2603]、dev08_118_P01.txt、--timeout 43200。九工 CPU，不等 T01 或 RANK，不等卡 [C2429][C2449][C2538][C2539][C2556]。
- B01 正式索引和原 RANK 实退、核符且原口已有摘要即办 [C2604]、dev08_118_B01.txt、--timeout 43200。GPU1 八工 9216 MiB。不等完全并列、P01 或 T01 收件。T01 若已报工作者 EXIT 不再预扣其显存，若同卡同时新起按 13824 MiB、可用量和未体现部分沿并行单第 3 项核；足量就办 [C2192][C2429][C2432][C2457][C2458][C2539][C2594][C2595]。

## 核验及处置 [C1800][C2429][C2431][C2570][C2595]
原许可实物范围和分支用途不变。另限读取本号 I01 两个 index 步和 rank 步相应退出小件、正式索引身份及 first_error.txt 的存在性。核实原分支的新入口 [C2601] 第 259 至 316 行，对应材料和退出先验后按原分支只算一次。PREREQUISITES 在 SPACE 前，核实际分支所用摘要，对原 I01 合流逐一核。原 I01 全件核验移至计算后，B01 写回执前。原程序正常运行所需的权重、输入和缓存沿原件准入。明细不出站 [C2538][C2457][C2458][C2459][C2463][C2489][C2552][C2553][C2554][C2555][C2556][C2557][C2566][C2570][C2601][C2602][C2603][C2604]。
本机已按计划在虚拟文件和替身计算中核时序、三种早算和原身份冲突拒例。科学函数、设备和真实运行成效仍须按原单验收。原岗本机接收另存新名，核真实事件先后、两终态及自身原件，保留原脚本。延后出现的 I01 仍逐字核对首单原合流的完成摘要与双索引。父件缺失、异常或错配停报，不签通过。I01 原包装实退未核齐时，任何分支都不终收。B10 超线或任一非零返回保留原事件与退出先停报，不得因缺后续成功标记补发；同号失败保全、并行隔离和原停点按两原单，仍不批新增查因 [C1800][C2429][C2431][C2539][C2570][C2595][C2601][C2605][C2606][C2607]。

SUPERSEDED-OK run118.py 原口及记录名 [C2042]。
SUPERSEDED-OK transport.py 限包装器第 42 行所调函数 [C2042][C2043]。

```access
READ | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\
READ | pc | T5\cl1332_mtr_nuplan_118
READ | pc | T5\cl829_mtr_formal_training_entry\exec
WRITE | pc | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\
WRITE | pc | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_T01.txt
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_P01.txt
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_B01.txt
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
RUN | 118 | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\parallel_entry.py
RUN | 118 | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_T01.sh
RUN | 118 | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_P01.sh
RUN | 118 | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_B01.sh
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\score_gates\t3_mtr.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\score_gates\packing_parallel.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\ledger_4090_s08_pc.py
RUN | 118 | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py
READ | 118 | /home/thsxw/mtr_eval_118_20261212
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan
READ | 118 | /home/thsxw/cl820/cl823/venv
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1/entry
READ | 118 | /home/thsxw/cl820/cl823/src
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212 # gate08.py:126-156,162-201,255-280 [C2538] 目录本身不写，新增件另列
NOWRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan # gate08.py:126-156,162-201,255-280 [C2538] 目录本身不写，新增件另列
NOWRITE | 118 | /home/thsxw/cl820/cl823/venv/bin/python # gate08.py:126-156,162-201,255-280 [C2538] 目录本身不写，新增件另列
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/cache
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/tmp
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/home
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CHECK27_A01/T01
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CHECK27_A01/P01
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CHECK27_A01/B01
```

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2042 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C2043 | exec | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C2048 | sha | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519 | af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb
C2192 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620
C2400 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md | 329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595
C2401 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt | 89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96
C2402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_two118_27.json | eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1
C2429 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_SCORE_GATES.md | 060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a
C2431 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_T3.md | 903a7fa5aa08a27a1e7d5077ddbe4121db4765b0360b855368a8025a3bf53da1
C2432 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\chain_gates.sh | ff3af519746228314bb7c1780d915cdb9ea0b868fc965c4d530b5555799f3657
C2449 | exec | T5\cl1332_mtr_nuplan_118\exec\score_gates\packing_parallel.py | 88332c005719cd3e54798a69672ac685aa896d0e9d2fa445644b29e56d21dc86
C2457 | exec | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C2458 | exec | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309
C2459 | exec | T5\cl1332_mtr_nuplan_118\exec\score_gates\t3_mtr.py | bb70200cf431613b3de54539b6ef515c2afdf57c9a9995feb06fe603489ab46f
C2463 | exec | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\ledger_4090_s08_pc.py | 468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262
C2489 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C2530 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\START_T3_r1.sh | 4d05c840c36ab4daceedb26f8ca2fec32ab8624d85628f2884f8335ef4bdcc30
C2538 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\gate08.py | 100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0
C2539 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\PLAN_DEV08.txt | cc534e1caf7f51f9ab2af5687b9ce0fe77a2d14d3990dbcc56548e6c91ed96de
C2545 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_I01.sh | 86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5
C2546 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_T01.sh | 9dda320ca2f04ff1d3f96b76ca0bd4942108463de78caed6a6cc216e52626a83
C2547 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_B01.sh | 416f95fafb14413e494add24b0c2c035f56b27bdbd8f8e1ae8b2423ee8b50c38
C2548 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_P01.sh | a8022e615785c02daff3efe60409300196f7892c89feb1d41210122a081cb6f9
C2552 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C2553 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C2554 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C2555 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\__init__.py | 1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782
C2556 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C2557 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C2566 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_I01_20261228.md | 05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513
C2567 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_I01_20261228.txt | acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024
C2570 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_FOLLOW_20261228_r3.md | 48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb
C2571 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt | 360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4
C2573 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\i01_start_28.json | 13fbb9f73e23c54f6a301581a0103c20c71c299daa0179a6bc9ba2b04bbe12ab
C2579 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_dev08_start_ticks_27.txt | e207652529afa79b7319078e090654e1405a00c6bce9dce7d9f83948e72a75af
C2590 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_parallel_28.json | 2e208ffcf8f65196a45d7a7832e3b26381d80f1d3c177211d206af46c14817de
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2593 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_schedule_27.py | 4e8cd73dbe07be0c05c56097f256f9aafee879401fd1ea9f0f58ded2e6171f92
C2594 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_schedule_27.txt | 81aa9c2d7b522e070e25dedb48e19ff6f67b1e17c2eb5dd1c9eaa093cacf13e6
C2595 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_PARALLEL_20261228_r3.md | 705269b257511745cc39e7171c6f179e26632a3fb3e57e7cffe828437da61e9c
C2596 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r3.txt | f0a051f6eb5e8071993dc9fdd1f92917ceedc6749ef509913cd05f2e25ded6bd
C2600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\i01_index_formal_prefix_28.json | cd8a1a6d032a202669973735b526d2ff009de149eb64ae3a551d1ecb330593dc
C2601 | exec | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\parallel_entry.py | 7270dcf35c2d4704e5ca8c1895b3658b04ca6385490e68d2031785cece5f7dfc
C2602 | exec | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_T01.sh | 8df0b99522818d21c0790f348def71c1c66f71a744a79ddce3ee6e3854527617
C2603 | exec | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_P01.sh | 229eed70af5702b0d1980c6eb2ee87881a7410068f75235bb30ad52372e97226
C2604 | exec | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_B01.sh | 4805d87660cbe5ff155ef6fc7b007f4324d232a2321c93f78d03c391df404a34
C2605 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_partial_27.py | 86aec639996f43820d68fb34926b84082c0097babb1d63ec20e63aec8bfbefd8
C2606 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\PLAN_28.txt | 6791ff8bc32126079bf56c694de7abe941a61251d20fa018d05a64dfa25ba74c
C2607 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_partial_27.txt | a65f80098f5fe844a8d3b05b8041b3fa97ffa47b5c3a60d0770341e4c7e4c7a4
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
