# MTR nuPlan 开发集 08 槽序停点的本机工程准备 [C13][C2700]

Tier 1 - 核清版本和所需证据，沿用停点。06、07 的计划不能直接充当 08 许可 [C2429][C2461][C2905][C2906]。
Action: none
台北 2026-12-28 01:04。统筹接收四笔既成状态，发原 118 岗。本机工程与其余岗并行，原时段已交还。按第 07 版及核对纪律 v4 先核第零步，注意计划适用颗号和未决项 [C13][C27][C1800][C2400][C2401][C2591][C2592][C2650][C2651][C2700][C2903][C2904][C2905][C2906]。

1. 在 T5 下 cl1332_mtr_nuplan_118/pc_b01_scope_1228 新目录，限原单列明的本机代码、验收计划和已经获准的行政凭据。照本颗槽序原判定和出证条件，先核能否就既有原名单和现有记录复用旧工程入口，逐项列明可复用、缺证、版本差异、名次与身份、必须另办的最小输入、资源及接点。把旧查因计划的适用颗号与本颗明确分开。能先完成的本机参数映射、一次交接候选和只读核验清单现在做，未定科学取舍不写入程序。若有既成同件直接引用，不重做 [C2429][C2457][C2458][C2461][C2620][C2621][C2622][C2801][C2905]。
2. 原装批保留项可同时对照旧查因的范围与现有行政证据，说明重合、差别和未定之处即可。旧查因不复跑，禁止凭其他颗或其他比较的结论自行归因。先回决定能否接续的具体出处，再按原纪律交本机文证、前提和命令底单 [C2854][C2855][C2905][C2906]。
3. 仅本机静核与准备，原停点都不解除。不得接站、改原件、开明细或研究材料、重算、上卡、试运行查因、签实件、出通过凭据、开评分或标签。任何现场用卡或读取均未由本单放行。不得改变判据、名单、装批、科学口径或后续权限 [C13][C1800][C2400][C2458][C2461][C2905]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2400 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md | 329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595
C2401 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt | 89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96
C2429 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_SCORE_GATES.md | 060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a
C2457 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C2458 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309
C2461 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_B10_CAUSE.md | 8b57812aff49ed1850e4bbde1c179a37f431f22d36a11d164a18a002f2b0f693
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2620 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4
C2621 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\COMPUTE_B01.sh | f969636ff63fd6b231cabf2c87434ef1e386b42b43ffaf8f5c5e209dc0249fd7
C2622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\PLAN_B01_28.txt | f845ca4e8bd05ca5598404256923a7ed4527a63eecf716717c25390bbad1233a
C2650 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_118_PARALLEL_START_20261228_r2.md | aec2577ce1bfe591c4a56092c97bb9e17cef197a00c9d5fa5aca6d78d5e50690
C2651 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_118_PARALLEL_START_20261228_r2.txt | b428233bbe7b9dd0c0a0da47546e2c27ae7e011df90dc20f88a3664620aaa795
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_queue_28.json | 97ee7234824d7e0e130092009fd378acc71f1fa544e7b1f68221d925f20396ed
C2801 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_B01.txt | 10a6d1fa8c938fd14c5c3a8bb153c3009bbb0599992a9d6552267b134c0ea91c
C2854 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_P01.txt | 409561cd487063ce21c7d43425e38c814aceb7cc23f24de9dd7dc5047f34d316
C2855 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\records\receive_early_P01.txt | c8d9786111bad35570ab980f74297eda245243535200cc43000a17fd4515fe9c
C2903 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_I01_r2.md | 25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77
C2904 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\CLAIMS_REPORT_DEV08_I01_r2.txt | e42c0baa2dfa2fb86ee7939c1b03c017191d8c37c681b7955c2d35e73fb37e00
C2905 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7
C2906 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\CLAIMS_REPORT_DEV08_T01_P01_B01.txt | 69e071492be7fd4d20d947fa40308e88e98ef84ea58d4c9a5b381ceb935a3b3d
```
