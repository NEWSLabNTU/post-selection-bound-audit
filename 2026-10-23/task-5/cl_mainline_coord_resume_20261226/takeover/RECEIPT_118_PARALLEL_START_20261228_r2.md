# 118 开发集 08 并行启动记录与各岗排期回报 [C13][C2590]

Tier 1 - 核对本机行政记录和原岗回报，不签科学通过 [C1800][C2591]。
Action: none
台北 2026-12-28 00:29。统筹按研究规范第 07 版与核对纪律 v4，确认本轮工程排期已经执行。保留无标签范围、原停点与全部验收条件 [C13][C27][C1800][C2400][C2401][C2402][C2590][C2591][C2592]。

## 已开算的三项 [C2611][C2643]
我此前把同岗分笔值守写成逐笔等待，又把出证时的 RANK 依赖放在 B01 开算前。已取消两处多余等待。三个分支互不使用对方的计算结果。原程序的证书账输入、原 06 和 07 并行链及出证程序分别见 [C2432][C2457][C2458]。原三项的取证、验收条件沿 [C2429][C2431][C2538][C2539][C2566][C2567][C2570][C2571]。并发单及两次对未发入口的改动见 [C2593][C2594][C2595][C2596][C2601][C2607][C2608][C2609][C2620][C2621][C2622][C2623][C2624][C2625][C2626]。

台北 12 月 28 日 00:28:08 的本机原记录前缀显示下列各步已经开始，当时均未报该步退出。各时间取站端 BEGIN，原口受理时刻另存。各笔原脚本身份、原窗数与动作数、前置索引、同颗及共卡和两卷条件已对回 [C2545][C2600][C2602][C2603][C2611][C2612][C2613][C2621][C2643][C2644][C2645][C2646]。

| 工作 | 台北时间 | 启动时核到的条件 |
|---|---|---|
| I01 动作次序 | 00:19:00 | 两份索引各已退出 0，均为 2915 窗、2563170 动作 [C2611][C2613] |
| T01 槽位填充与重跑核对 | 00:21:07 | 两工用 GPU1，可用 18996 MiB，需求 4608 MiB [C2608][C2611][C2613] |
| P01 装批差异格式核对 | 00:21:22 | 两索引摘要符合，九工用 CPU [C2608][C2611][C2613] |
| B01 周围对象换序 | 00:28:05 | 八工与 T01 在同卡，可用 17245 MiB，需求 9216 MiB [C2625][C2643][C2646] |

B01 本次使用 COMPUTE_B01.sh，计算取原证书账和绑定输入。原岗各守原前台至真退。出证仍需核同号父件与 RANK 的实退、身份、判据和摘要，异常保留原证停报，不重发。本件不作完成或结果验收 [C2429][C2457][C2458][C2608][C2620][C2621][C2625][C2643][C2644][C2646]。

## 其他执行岗 [C2610][C2613]
科研（11）、MTR WOMD、Wayformer 142、DenseTNT 保管岗及 Wayformer 241 相关岗均确认已接通用排期。按各岗当时已有记录，未报其他因串行排队滞留的已批独立任务。原有限权、凭据缺失及停点照旧。后续无实际依赖的已批任务并行，按显存可用量共卡，等后续材料的环节单独等 [C2191][C2192][C2193][C2590][C2591][C2592][C2610][C2613]。

## 统筹侧核对底单 [C1800]
原岗作业仍在值守，本次核对范围为上述本机启动记录。首次本机会话查询超出单页上限，改为同范围两页，原错误及差异在 [C2610]。并行单两次缺句内依据，B01 草稿一次缺访问块、三次缺验收性质标识。原输出、诊断、改动及最终计划依据见 [C2597][C2598][C2627][C2633][C2634][C2635][C2636][C2637][C2638][C2639][C2640][C2641][C2642]。已发版本均有通过回执，B01 请求与判据不因文证订正而改变 [C2596][C2609][C2626][C2642]。
本会话截至四笔启动核对止，命令和文件变更分两段共 196 条，扫描命中项为空。六个非零退出均为上述本机文证退件。会话消息另按接收对象及回话核，后续本机归档和本件文证另计 [C2610][C2613][C2614][C2615][C2616][C2644][C2646][C2647][C2648][C2649]。
本行政记录首稿所列旧单需标明历史用途，保留退件及订正 [C2652]。
SUPERSEDED-OK ORDER_118_B01_COMPUTE_20261228.md 旧稿只为保留首轮退件履历 [C2627][C2637][C2642]，现场用 r5 [C2625][C2626]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_vram27.json | 347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd
C2192 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620
C2193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt | 7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e
C2400 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md | 329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595
C2401 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt | 89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96
C2402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_two118_27.json | eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1
C2429 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_SCORE_GATES.md | 060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a
C2431 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_T3.md | 903a7fa5aa08a27a1e7d5077ddbe4121db4765b0360b855368a8025a3bf53da1
C2432 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\chain_gates.sh | ff3af519746228314bb7c1780d915cdb9ea0b868fc965c4d530b5555799f3657
C2457 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C2458 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309
C2538 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\gate08.py | 100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0
C2539 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\PLAN_DEV08.txt | cc534e1caf7f51f9ab2af5687b9ce0fe77a2d14d3990dbcc56548e6c91ed96de
C2545 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_I01.sh | 86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5
C2566 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_I01_20261228.md | 05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513
C2567 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_I01_20261228.txt | acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024
C2570 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_FOLLOW_20261228_r3.md | 48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb
C2571 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt | 360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4
C2590 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_parallel_28.json | 2e208ffcf8f65196a45d7a7832e3b26381d80f1d3c177211d206af46c14817de
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2593 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_schedule_27.py | 4e8cd73dbe07be0c05c56097f256f9aafee879401fd1ea9f0f58ded2e6171f92
C2594 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_schedule_27.txt | 81aa9c2d7b522e070e25dedb48e19ff6f67b1e17c2eb5dd1c9eaa093cacf13e6
C2595 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_PARALLEL_20261228_r3.md | 705269b257511745cc39e7171c6f179e26632a3fb3e57e7cffe828437da61e9c
C2596 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r3.txt | f0a051f6eb5e8071993dc9fdd1f92917ceedc6749ef509913cd05f2e25ded6bd
C2597 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228.txt | f797f19bf3781ab9af868fdf7aea0ea82f674356fcea55aba76c72b2f9a795e3
C2598 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r2.txt | 843b12e54a8553edcdada3d159dfc5ee7647c1bd62c607bd983596695cfaa05d
C2600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\i01_index_formal_prefix_28.json | cd8a1a6d032a202669973735b526d2ff009de149eb64ae3a551d1ecb330593dc
C2601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\parallel_entry.py | 7270dcf35c2d4704e5ca8c1895b3658b04ca6385490e68d2031785cece5f7dfc
C2602 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_T01.sh | 8df0b99522818d21c0790f348def71c1c66f71a744a79ddce3ee6e3854527617
C2603 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_P01.sh | 229eed70af5702b0d1980c6eb2ee87881a7410068f75235bb30ad52372e97226
C2607 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel08_partial_27.txt | a65f80098f5fe844a8d3b05b8041b3fa97ffa47b5c3a60d0770341e4c7e4c7a4
C2608 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_DEV08_EARLY_COMPUTE_20261228.md | 2441dc4837d532f14a02aacb6786ee0b143e5efb3b3cf978c3443f63a3c0dad3
C2609 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_DEV08_EARLY_COMPUTE_20261228.txt | f13c2874f6d24f2471129a63a075ac8b31eee0cbbe5df1a8e02a457c50e61b2f
C2610 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\parallel_aux_ack_28.json | e9aebe5ff05290e1bf370956e34d80d3ff4d4c92516bbec774bf7ae0a9aface7
C2611 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\dev08_parallel_start_28.txt | 4fd60fbb1a3d9e71535ab3828c338143a936aeca2c4b79d6c75768148fe53502
C2612 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel_start_27.py | d6fc12751d00293b86a94da3491d9596da1797eb4aff8b9ac88db66e067c3e51
C2613 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_parallel_start_27.txt | 23bca677682cf1a3ef23dbc2ebc37a32882bf89f533f1b66bfbd9a473c90d785
C2614 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\own_parallel_28.jsonl | ed9f83768139f9d5c0b8ff7db4a3c85ce20607c23de8cb104041337f0d5f027a
C2615 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_parallel_28.py | ccf398e7603120e4ae835393dc2a13723e045b10c78a6f33b1492d9dc438b84c
C2616 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_parallel_28.txt | adaf1a419524e2ac1c7fb784c723b5cfda6cb2e8e7a3355d1747e1236047684f
C2620 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4
C2621 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\COMPUTE_B01.sh | f969636ff63fd6b231cabf2c87434ef1e386b42b43ffaf8f5c5e209dc0249fd7
C2622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\PLAN_B01_28.txt | f845ca4e8bd05ca5598404256923a7ed4527a63eecf716717c25390bbad1233a
C2623 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_b01_defer_27.py | 05bee42b7140c55471a69c0a2a2cfd85c9ce68ef7b34e7875460175ed2590d7e
C2624 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_b01_defer_27.txt | e5c564260fb57a6ee803cd3e2b0eea613b03c50cabf6c205896eef1a2924003f
C2625 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_B01_COMPUTE_20261228_r5.md | 2f790aba2f95aea10ff08e683fdafaa3ce44e471be7c481c641633f283b71ab2
C2626 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_B01_COMPUTE_20261228_r5.txt | 407f059c98e1b845714a257029aecc78c24afd42610f12a43334dc15e1fe6d53
C2627 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\b01_schedule_gate_first_28.txt | f925c32023ad7628eb2296b3bd57f6778425101968a5ac0c83cb3b77d0b6afc4
C2633 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_B01_COMPUTE_20261228_r2.txt | 48e86408135a54d937734aa8f0bc1cd80b59e910e2dde91e257eef03af0f2d18
C2634 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_B01_COMPUTE_20261228_r3.txt | c2a9b79fd8373d5817d94639273eab5474e9c8925c7997d2987be24ab06e7127
C2635 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_B01_COMPUTE_20261228_r4.txt | cd9562b00763cb702fc3a6a37439a6e926ff03966a880e8e244e4d68ca0963a9
C2636 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C2637 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_B01_COMPUTE_20261228.md | 4005309f525003da4665596cb779ac0f1f1174e86ae34b24918e3bb1a7d636dc
C2638 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_B01_COMPUTE_20261228_r2.md | 4fc13d604b6ac8a8bdf473d9088d5193398e697243990bc3f9f6a1dca6cdb5cf
C2639 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_B01_COMPUTE_20261228_r3.md | 996c3373d78856bfbf3f1672a500067f568ae615828ca3fcc440cd86aaf66691
C2640 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_B01_COMPUTE_20261228_r4.md | 6cf8eef42fb1b16876c2bd1afdb2c9286466ac975fc44444060040dabd187184
C2641 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_schedule_evidence_history_27.py | 89845a9589d8c9362f6150364fc6e0b993e290fbbd12d19c13cf1da2d7996ea5
C2642 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_schedule_evidence_history_27.txt | ece7348531d61fcdd513179e79489854a28551d0621f24448a1aec7c681a9f1f
C2643 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\start_four_28.txt | c7e78043925fe62a461daebe848ac891aa583cf508bd2357c597c63663ac994f
C2644 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\ack_b01_28.json | fbd4f2004f39311b97eb4e90555212d8e6a87f191a59288079a2bb2a5d30c485
C2645 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_start_four_27.py | 84fd8481500f3f1f0419fa301ba6c640c3e89e01b0702b73d298223ef9c4c308
C2646 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_start_four_27.txt | 491be608088d40dd79137f0953f3f0098f21330072dcd298d49708b8bd6f4e65
C2647 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\own_parallel_b28.jsonl | b5010de62ced8644296e21953316e41e13b1dd5901f6df476d73b953671e6bde
C2648 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_parallel_b28.py | c5871f9a7ec1f70118aefe518efef7c03463e8c51d4fa240d2c6ae310681e744
C2649 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_parallel_b28.txt | dbfa56cd50fe7fcc592a57c68afaee31b283a3be747c8f9de939bf931273005c
C2652 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\parallel_receipt_first_28.txt | 87e23c2426087d34c38995d7b88511511caaa59a4e4bfabd8ec8d840b4a14e35
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
