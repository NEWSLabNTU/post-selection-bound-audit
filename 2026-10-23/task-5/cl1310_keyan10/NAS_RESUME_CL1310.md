# CL1310 | 原挂载恢复后的接续条件 [C001]
Tier 2 - A duplicate would waste GPU time. Stop on failure or conflict.
Action: run T5\cl1310_keyan10\continue_after_mount.sh

2026-12-16 16:54 台北 · 科研（10） · CL635 research-core 与 research-analysis · v6 [C002][C003]

**仅恢复同一单行 C** [C090]。原 CL1286 与负责人本轮要求不变。#9541–9544 表明原机、原构建、原卡身份及五件部署相符，原退出和日志已留存，未重发首次部署。[C001][C004][C005][C006][C007][C008][C009][C010][C011][C012][C013][C014][C015][C016][C017][C018][C019][C020][C021][C022][C023][C024][C025][C026][C027][C028][C029]

**前次没有新生产。** #9548 的 5,858 窗输入与 F 身份已验，16:51:13 在模型构建前的 NAS 依赖检查退出 1，三组仍为 2,979。#9549 证实原路径未挂载，不能由此推定原件损坏。补充 09 由负责人恢复原挂载，不由执行端操作。[C030][C031][C032][C033][C034][C035][C036][C008][C037][C038]

**条件执行一次。** 仅当原挂载已恢复且 mount_check.sh 现场通过才可发 continue_after_mount.sh [C090]。执行前再次核 sshfs 原来源、首末轮文件、末轮回执字节及主副长度。锁内按 #9549 的三摘要另存本次失败记录，继续原 run86.sh。仍由原入口核完整 40 轮、环境、锁和逐片一致性。校验异常即停止，不重发已提交窗，不换机器或卡，不含评估评分。以 FIRST_NEW 2979、稳定增加的提交及原回读和本段完整退出分段收货。[C001][C039][C040][C041][C033][C036][C007][C008][C005][C006]

```access
READ | pc | T5\cl1284_mtr06_highest_full
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | pc | T5\cl1286_mtr06_highest_certificate
READ | pc | T5\cl1310_keyan10
WRITE | pc | T5\cl1310_keyan10\*
READ | 241 | /home/thsxw/mtr_formal_241
READ | 241 | /home/thsxw/cl870_mtr_5090_short/venv
READ | 241 | /home/thsxw/cl1284_mtr06_gpu0
READ | 241 | /home/thsxw/cl1286_mtr06_gpu0
WRITE | 241 | /home/thsxw/cl1286_mtr06_gpu0/*
READ | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261006
```

```claims
C001 | sha | T5\cl1310_keyan10\OWNER_CL1310.txt | 7b1665082e6cac70a0dcc767656f8ed019847df8a1ad9fb11c87d50705ae3df7
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
C005 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C006 | sha | T5\cl1286_mtr06_highest_certificate\CLAIMS_RELEASE_CL1286_C06.txt | 82addb7f65e7caee1bfdecb87afb0cb03052ecbd9ab9d80ea0a2f80f7874ff2a
C007 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C008 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C009 | sha | T5\cl1286_mtr06_highest_certificate\activate86.sh | 088bf684954e6a6ece34935a949a8314086cb602eb8718be22ad57cb01990b6b
C010 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C011 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9452_10.4.42.241\stdout.txt | da5f537ebf713b81f0f39ff94bb0ba93209ed065d2decfc55db537fef4c65d27
C012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9452_10.4.42.241\request.txt | 51721b2be090eb0c71e5d03be9260e36989e7eee36ce5d7b24f4632d5ac42c0c
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9452_10.4.42.241\meta.json | 22188065d97e04667646d09795afa9757a2ddc698b59ade1e0e45f25260cf91e
C014 | sha | T5\cl1310_keyan10\resume.sh | 96cc3bd0fe06ac1972cb8094d982ad22beedf1f60b284f98daeb4de9500e4222
C015 | sha | T5\cl1310_keyan10\RESUME_CL1310_r2.md | 98456ca3725fb9f8be398ce3dfbf10f08565ce9695bc7a812ea69d499917f135
C016 | sha | T5\cl1310_keyan10\CLAIMS_RESUME_CL1310_r2.txt | f1892e9ea71c8e920b7dd17e482dbef1990db49b8e8a8870d32b4656effa8659
C017 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9541_10.4.42.241\stdout.txt | 44f12ec00c5769da4dce64dc4e1f2cfbbd3a9e32f4257a223e9371b4e0d3cb79
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9541_10.4.42.241\request.txt | 556f4795338f5fe68074b1ee39b10d5125c1ae3816a2b2be111c99bc5c1f9deb
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9541_10.4.42.241\meta.json | f0c36a29bed8fa3920fb429b40ae73aab13f6333f89ba37c68bca26958a4a7e5
C020 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9542_10.4.42.241\stdout.txt | a46f03046604837cdf2c8a2fdb8c675bb18120f4c9922b51b353051b0feb6c16
C021 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9542_10.4.42.241\request.txt | cae8110cf01db2737ea754512fdd03b7ab0ff4030a504591cb73cfd8b925093e
C022 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9542_10.4.42.241\meta.json | e40ac66f4e8b4355b1633608a6fab85251f269d46db44c8d519e9ea79fdf9fc3
C023 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9543_10.4.42.241\stdout.txt | 72a518da98f0517d347a1da39de9eee8da73c65a2d4fbe88709e6aafc8c8defb
C024 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9543_10.4.42.241\request.txt | cb32a4fb4bc33c9168c86761819ce2d2a22a407cc50735b61332559d5b09f101
C025 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9543_10.4.42.241\meta.json | 2e022ba406820580193c634e4d5c235b36c26ba95e908fb7bba637de489e8733
C026 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9543_10.4.42.241\stderr.txt | 23bc7892c93b416355ada1bf4bc6775492cf2abd587f8051060f48548ff17d0e
C027 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9544_10.4.42.241\stdout.txt | 6384774389c32b7ece3df02fbf04f8e8bef9a1bcf014b449fbafd22736c0ee90
C028 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9544_10.4.42.241\request.txt | d1442e892fd7d83d069096ffc5e43bcf9417f39b545377042ae816a6a697954a
C029 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9544_10.4.42.241\meta.json | 04f6f93fd1b251516c9647a7d50c53aed9eca4738f6deee8fd08a333e86d8b8f
C030 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9548_10.4.42.241\stdout.txt | 41704d068117ae0d4fabe7f0312103e6edf22a674d034188cf6ff9e690f40f2c
C031 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9548_10.4.42.241\request.txt | faec73e89bf7e25ae32c1058044542489e3217af680e8c6e53ce1fc1cfb24402
C032 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9548_10.4.42.241\meta.json | 683cd1740f653b70de3156744373684ff442d50d3765ac1198d1595c5a7b0fb2
C033 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9549_10.4.42.241\stdout.txt | 55fed164f0035b4758e74ed07272818a894cadef378c3a54516a671a9d3e6f21
C034 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9549_10.4.42.241\request.txt | 191a112212514301e0d748735240f8882978be37cff814e63dfd97656fbdaa5c
C035 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9549_10.4.42.241\meta.json | 47969d0e404bb2d12f027c165896f1d09a63e596d687c648a0d535c67266c3bd
C036 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C037 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_09_CL722_WOMD_VIA_OWNER_MOUNT.md | 775947007c28f607e49cfc5b9f4d78dd59a7a60aa2425d8b38b79ddf1a417e42
C038 | sha | T5\cl722_mtr_trial_dispatch\CLAIMS_SUPPLEMENT_09_CL722_WOMD_VIA_OWNER_MOUNT.txt | ebb9243ede71bfe1fbc85bbdebc05cf406103a5f5f58a99983150e9de0a52772
C039 | sha | T5\cl1310_keyan10\mount_check.sh | 82678fb89fb944fdaa64b94fd26cd16bf62cdac5b62844e6a52f4123f9a53d48
C040 | exec | T5\cl1310_keyan10\continue_after_mount.sh | 8e2701459d4d1fd2ba95af1e55e73a9b4a101527c7ac4b4053d11f8badfafc24
C041 | sha | T5\cl1310_keyan10\work\make_resume.py | 978ce46e8efe17d1f22264894fb1451c8c7458ef78903d134dfeaa6cff6616d0
C090 | plan | CL1310.MTR06.same-C.NAS-must-match
```
