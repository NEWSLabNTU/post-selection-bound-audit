# MTR nuPlan 08 开发集　原单三笔并行更正 [C13][C2590]

Tier 2 - 并发须防同卡重复承诺、重复发件、交叉验收及故障误传。授权、检查及判据仍按原单 [C13][C1800][C2402][C2570]。
Action: release run118.py
台北 2026-12-28 00:15。按研究规范第 07 版及核对纪律 v4。原 118 岗按本人本轮直接指令和原授权接续。**取消 r3 的串行、禁止并发和前一笔真退才发下一笔要求**，含 r3 第 5、11、13、23 至 27 行和交班文字里的同义要求；三笔各自单发仍有效。替代范围还包括 I01 单第 1 段关于本笔独立时段的排他安排。已启动 I01 不变，不动既有进程。前两稿第 5 行未给管辖文本的具体行，均留原退件 [C2597][C2598]。沿用原 r3 第 13 至 17 行的单次约束、记录名及超时参数，三份请求各办一次 [C2599][C2570]。不含新增读数、评分、留出、拷账、标签、处置或其他实验 [C2429][C2539][C13][C27][C1800][C2191][C2192][C2193][C2400][C2401][C2402][C2566][C2567][C2570][C2571][C2574][C2590][C2591][C2592]。

1. 原岗先并行做本机第 0 步和接收准备。原三个入口有共同的完成件读取，在 I01 终态实收、按原令验回并报出时，各笔均可起，无须等本岗再确认。三者之间不交换任何结果。T01 原 T3 及原输入重跑用本颗名单、输入和权重，P01 回执用两个索引，B01 用 RANK、正式索引、证书原账和本颗检查输入。P01 独用 CPU，不能因为同岗值守、T01 在跑或等显存而等待。若另有经正式核准的同号提前接入版本，以该版本对相应**未发**分支的交班为准，新旧互斥。不得把缺件伪作完成，当前原脚本不得在父件未生成时抢发 [C2429][C2431][C2449][C2457][C2458][C2459][C2538][C2539][C2542][C2559][C2560][C2584][C2585][C2586][C2587][C2593][C2594]。
2. 按原 r3 的三个绝对路径、参数、记录名和原口，原岗分别保持前台、分柄值守，可以同时在途。先交出可启动的作业再分别等真退。T01 用 [C2546]、dev08_118_T01.txt、--timeout 14400；P01 用 [C2548]、dev08_118_P01.txt、--timeout 28800；B01 用 [C2547]、dev08_118_B01.txt、--timeout 28800。T5 下 python -IB -X utf8 加 [C2042] 原绝对路径。每个独立目录、每份收件各用一次，禁止重复发站。原程序依赖访问与各阶段读写范围不变。使用 [C2043][C2048] 原身份，按本次实需用原程序和原依赖 [C2463][C2489][C2552][C2553][C2554][C2555][C2556][C2557][C2570][C2571]。
3. GPU1 两工 T01 用 4608 MiB，八工 B01 用 9216 MiB。两笔同时新开合计 13824 MiB，沿同单首笔 GPU 的 CARD 实测，能容纳两笔立即并发，不等首笔结束。不够两笔就先跑装得下的，后续按足量时点接。已经反映在余量里的用量不二扣，未反映的先算入。禁止以空闲率、共卡、另一卡、交付次序为门。两卷余量按原单即时核，底线不叠加。三个记录名已占、在途或状态未知的逐个排除，不为检查另开 SSH [C2191][C2192][C2530][C2432][C2538][C2546][C2547][C2570][C2590][C2594]。
4. 每笔独立按原验收表和 r3 逐项核父件、索引、退出及终态，按实报出。P01 自身 hold 保留，B01 有超线或错误先停报，不连带修改其余笔结果。单笔异常原号停报不补发。已有在途不打断，独立值守至退出。牵涉共用来源、授权或输入异常时停受影响的未发项，保留全部原证；不得把前序错误当作授权有效。无额外查因或放行 [C1800][C2429][C2431][C2457][C2458][C2538][C2570][C2571][C2590]。

SUPERSEDED-OK run118.py 原口与参数 [C2042]。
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
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_T01.sh
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_P01.sh
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_B01.sh
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\gate08.py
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
C2191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_vram27.json | 347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd
C2192 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620
C2193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt | 7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e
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
C2538 | exec | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\gate08.py | 100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0
C2539 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\PLAN_DEV08.txt | cc534e1caf7f51f9ab2af5687b9ce0fe77a2d14d3990dbcc56548e6c91ed96de
C2542 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\test08.txt | ac3ff88802ca4e36cd4d93df228a047048e919ff4f6db662add3e2d683b184f3
C2546 | exec | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_T01.sh | 9dda320ca2f04ff1d3f96b76ca0bd4942108463de78caed6a6cc216e52626a83
C2547 | exec | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_B01.sh | 416f95fafb14413e494add24b0c2c035f56b27bdbd8f8e1ae8b2423ee8b50c38
C2548 | exec | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_P01.sh | a8022e615785c02daff3efe60409300196f7892c89feb1d41210122a081cb6f9
C2552 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C2553 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C2554 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C2555 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\__init__.py | 1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782
C2556 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C2557 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C2559 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_dev08_desk_27.py | 0b88f36bf31a8de5ecd68bd8ddbf12d68e734c117615e234b45e53f74a57344e
C2560 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_dev08_desk_27.txt | e8ee2abc2c83b17b5337e1916fdfd744858370b2baa35336cfe2fa47de2fbeea
C2566 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_I01_20261228.md | 05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513
C2567 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_I01_20261228.txt | acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024
C2570 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_FOLLOW_20261228_r3.md | 48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb
C2571 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt | 360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4
C2574 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\follow08_ack_28.json | 9eaada099924d090c3071244fa42c0b4577b2cfcf418b983c9823cb6d1b88c0c
C2584 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\REPORT_DEV08_PREP.md | b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810
C2585 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\CLAIMS_REPORT_DEV08_PREP.txt | c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80
C2586 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_dev08_prep_receipt_27.py | e30f65ba3d80a3c3b0cea516f330062de8b103279d685441f21092057ab0aae3
C2587 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_dev08_prep_receipt_27.txt | 7fcc75410131287acf7f95be29fdd8fe1878c2cc7b3ee77b42207585cd3965b7
C2590 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_parallel_28.json | 2e208ffcf8f65196a45d7a7832e3b26381d80f1d3c177211d206af46c14817de
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2593 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_schedule_27.py | 4e8cd73dbe07be0c05c56097f256f9aafee879401fd1ea9f0f58ded2e6171f92
C2594 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_schedule_27.txt | 81aa9c2d7b522e070e25dedb48e19ff6f67b1e17c2eb5dd1c9eaa093cacf13e6
C2597 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228.txt | f797f19bf3781ab9af868fdf7aea0ea82f674356fcea55aba76c72b2f9a795e3
C2598 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r2.txt | 843b12e54a8553edcdada3d159dfc5ee7647c1bd62c607bd983596695cfaa05d
C2599 | line | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_FOLLOW_20261228_r3.md | 13 | contains "和既定主机身份执行一次"
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
