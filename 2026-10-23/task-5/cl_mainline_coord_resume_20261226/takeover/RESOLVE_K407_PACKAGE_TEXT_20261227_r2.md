# 118 开发核对　07 证书批本机打包停报处置 [C2472][C2474]
 
Tier 1 - 传输格式会影响原包装器的检查，必须同时核可见正文和最终原件身份 [C2042][C1800]。
Action: none
台北 2026-12-27 23:36。按研究规范第 07 版及核对纪律 v4。只解除本次本机打包停点。两项原准备令、路径订正和不接站范围不变 [C13][C27][C1800][C2402][C2420][C2421][C2453][C2454]。

1. 原报错、原诊断及首次落件全部保留。统筹另按原七件和原打包方式复原，证书批原始清单及七份正文摘要相符，七份明文逐件用原规则均无命中。唯一命中在压缩文本偏移 30409，解包后字节身份不变。此时仅本机预检报错，原规则继续适用 [C2471][C2472][C2473][C2474][C2475][C2476][C2477][C2478][C2479][C2424][C2426][C2434][C2480][C2481][C2042]。
2. 批准原岗仅订正传输表示，另存新生成器、差异及输出。证书批改用直接可审阅的 UTF8 源文和配置正文，按原字节逐件独立还原核摘要，原任务和身份不得改。正式批可沿已成原件，同法验解包和明文。不得改禁词、命令头、检查范围和预期，不用反复压缩试碰。完整请求仍须原包装器原样通过。若有实际命令冲突照停报 [C13][C1800][C2042][C2471][C2474][C2481]。
3. 原岗继续完成原准备令的本机候选与合成验收。07 可交即报，独立接 08 本机准备。仍待统筹核签现场操作。无新增实验、评分、真值、留出或拷账 [C2400][C2401][C2402][C2420][C2453]。

SUPERSEDED-OK K407_C01.json 作业正文由生成器第 59 行写出，第 66 行另存的是核对该正文的身份清单。首次核稿把清单认成替代件，保留原拒，原派发范围不变 [C2471][C2476][C2477][C2484]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2042 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C2400 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md | 329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595
C2401 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt | 89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96
C2402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_two118_27.json | eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1
C2420 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_NUPLAN_118_K407_CHECK08_20261227.md | de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900
C2421 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt | b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446
C2424 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_cert_off_s07.json | 25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276
C2426 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\judge_k4.py | 87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0
C2434 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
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
C2484 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\k407_text_v6_first_27.txt | 3b8bb67db6f5917af18ca439d5a44941b5621d257542d64ef0235b7ca6fd1143
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
