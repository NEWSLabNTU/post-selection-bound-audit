# P12 两项本机工程停报处理 [C6330][C6333]
Tier 1 - 接续已批本机准备，不发现场令 [C13][C4038][C5800]。
Action: none
台北 2026-12-29 14:14。原两岗各只接本条对应部分，按两技能第 07 版与纪律 v4 的第零步、验收、首拒留存和审计；各自新建 repair_o 保留原草稿、输出和诊断，版本与差异分列。原合成边界、资源与科学判据不变，不重做已交项，不接站、不开实件、不发票。两项同时进行 [C13][C27][C1800][C6196][C6330][C6331][C6333][C6334]。
1. 原 118 环境岗。首拒来自把命令参数的引号数用到了整个脚本。按原版和本版固定前缀中第五行关闭显卡所需的空串另算两个，引号另两个只界定解释器的程序参数。准另版验收器保留原请求摘要及前缀逐字、无回车、末换行、拆参及全部后续检查，并分别按四处确切位置与仅程序参数两处边界核字节，防止移位或注入。只改本机验收器和计划的错误计数对象，先定稿、核差异后一次验收。请求、守卫、源和全部实质预期不改，异常仍停报。P06 独立继续 [C6139][C6330][C6366][C6374][C6375][C6376][C6377][C6378]。
2. 科研（11）。原写稿工具解析失败，未产生新版文件或开始正式验收。准只改文本生成命令中 reprice 引号转义，保留旧稿，按原五组先定转换验收再跑，本机准备接续原第二项。不以旧例的单参调用替代两参，DenseTNT 同一次回收。两格齐一交一，不等实测 [C6309][C6310][C6333][C6379][C6380][C6381][C6382]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C6139 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\capacity_29n.sh | 1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad
C6196 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C6309 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\HANDOFF_29O.md | e9439793c4b294e3d5443de28a8f14d11136f5ac52ee20b5613920ab17203136
C6310 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CLAIMS_HANDOFF_29O.txt | 05df29e3462ce265cd2bff1d779ce4c47abd1286d83008a4b4d93d0438a5d4da
C6330 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C6331 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt | 0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318
C6333 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_ND_AND_ADMISSION_29O.md | b66844944ecf7ecda859e0f6bbb09dff5cfb5a39027e583facd1620907164243
C6334 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_ND_AND_ADMISSION_29O.txt | dfa728a0007b6c92ee4a1b2e513e30c6e5916024af54d2ceb114e4e57cb29abd
C6366 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8
C6374 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\PLAN_CAPACITY_O.md | b3666d58c7e638e5e35c66a1610eef60a08ac0f42e9266d77ca3de72e5539dff
C6375 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\CLAIMS_PLAN_CAPACITY_O.txt | 9f291a5d30791ca49a5baaca5efe0df845794ab7db05356fde7bf883a888c177
C6376 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\accept_capacity_o.py | 989c6d18dfd1829471616503a13c216162b271c2fd7198b3f4416e333b3088ac
C6377 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\records\accept_capacity_o.txt | d2bad339317dc0c45f0fbd28358f3d3a661f0bd5cfba0b3b7d1ff6fe473bee35
C6378 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\records\diag_capacity_quotes.txt | f190106d1e42c6c1277cbaf50d273fef66b0cbc2d0d66cb19b240621febfacc2
C6379 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\preflight\STOP_ADMIT_O.md | d873a0abcb7b0e23483f3351624ea026233cdfc87677e25b57b9f5d9fd7d4a73
C6380 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\preflight\CLAIMS_STOP_ADMIT_O.txt | 098173bea291be3df4a86880f0a88db7ce4b68d69ada0f78a6c942ed4cc147d1
C6381 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\preflight\records\writer_a_first.txt | 0c6a793b6b6e675d3909cf941a857777fd0ffc265d1bc97743a338b67280d0bb
C6382 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\preflight\records\writer_diag_a.txt | 997bc77517349c6553dec36fd40e7e38fe51a53aeb09791f46b071b9fe947d8d
```
