# CL1310 | 241 重启后现场与接续 [C001]
Tier 2 - A duplicate would waste GPU time. Stop on failure or conflict.
Action: none

2026-12-16 16:55 台北 · 科研（10） · CL635 research-core 与 research-analysis · v6 [C002][C003]

**原机续算停在挂载检查。** 16:45 核 241 的开机时间为 16:34。GPU0 原卡、驱动及五件摘要相符。GPU1 在 16:45、16:47 两次报 Unknown Error，单卡查询亦未取得设备，未使用或改动该卡。原外层虽写 EXIT 0，但无 C_END、C_VERIFIED 或全账。2,979 组提交、结果片及诊断非空，均在原盘，较维护前 #9540 增加 3 组。[C001][C004][C005][C006][C007][C008][C009][C010][C011][C012][C013][C014][C015][C016][C017][C018]

**本次实做。** #9544 原锁内保存旧退出及两份日志，三项归档后摘要与 #9542 相同。16:48:59 进入原入口。#9548 核毕 5,858 个输入窗，绑定原 F，16:51:13 在 produce86.py 第 198 行调用检查点核验时以 1 退出。没有越过模型构建、没有新增 GPU 前向，三组断点数不变。遗漏项是重启后的 NAS 依赖，不能以本地文件齐全替代原回执。[C019][C020][C021][C007][C022][C023][C024][C025][C026][C027][C028][C029][C030][C031][C032][C033][C034][C035][C036]

**现场阻塞。** #9549 证实 /home/thsxw/labdrive_home 还在但已失去挂载，#9551 在 16:54:51 仍未通过挂载来源检查。未由此推断副本丢失。womd_throughput_gpu0.py 第 184–220 行要求原链 40 轮副本和回执存在，末轮回执逐字节相同，主副长度一致。保留原判据。[C037][C038][C039][C040][C041][C042][C043][C044][C036]

**独立收货。** 142 上 WF-T 的 #3142 为连接超时，旧 HOLD 保留。原端在 #3143 核回同一进程，接续原 PC 收货，收货函数不变，未再提交生产。截至 #3146 的 16:54:41 原进程仍在。未开私封。原收货终态须结合通信中断及接续证据核验。[C045][C046][C047][C048][C049][C050][C051][C052][C053][C054][C055][C056][C057][C058][C059]

SUPERSEDED-OK msg_wf10.json 首次要求仅核同号状态，恢复收货的后续范围取 msg_wf10b.json。[C046][C047]

SUPERSEDED-OK collect.py 仅作旧收货函数和两处差异的基准，接续用 collect_after_3143.py。[C048][C053]

## 现在需要负责人决定的事项

请负责人按 CL722 补充 09 第 15–26 行在 241 恢复原 lab Drive 挂载。原任务接续已获准，无须重新批准。原挂载恢复后先核来源及首末轮、末轮回执，再按 NAS_RESUME_CL1310 执行，未发第二次接续。不恢复则原任务保持停止，GPU 排程按实际接续情况重估。[C001][C060][C061][C062][C063][C044][C064][C015]

```claims
C001 | sha | T5\cl1310_keyan10\OWNER_CL1310.txt | 7b1665082e6cac70a0dcc767656f8ed019847df8a1ad9fb11c87d50705ae3df7
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9541_10.4.42.241\stdout.txt | 44f12ec00c5769da4dce64dc4e1f2cfbbd3a9e32f4257a223e9371b4e0d3cb79
C005 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9541_10.4.42.241\request.txt | 556f4795338f5fe68074b1ee39b10d5125c1ae3816a2b2be111c99bc5c1f9deb
C006 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9541_10.4.42.241\meta.json | f0c36a29bed8fa3920fb429b40ae73aab13f6333f89ba37c68bca26958a4a7e5
C007 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9542_10.4.42.241\stdout.txt | a46f03046604837cdf2c8a2fdb8c675bb18120f4c9922b51b353051b0feb6c16
C008 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9542_10.4.42.241\request.txt | cae8110cf01db2737ea754512fdd03b7ab0ff4030a504591cb73cfd8b925093e
C009 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9542_10.4.42.241\meta.json | e40ac66f4e8b4355b1633608a6fab85251f269d46db44c8d519e9ea79fdf9fc3
C010 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9542_10.4.42.241\stderr.txt | 6c2c26cf6cf669b78a718a3d8cb00a0407efc3eb1999954cf4804aebe845d039
C011 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9543_10.4.42.241\stdout.txt | 72a518da98f0517d347a1da39de9eee8da73c65a2d4fbe88709e6aafc8c8defb
C012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9543_10.4.42.241\request.txt | cb32a4fb4bc33c9168c86761819ce2d2a22a407cc50735b61332559d5b09f101
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9543_10.4.42.241\meta.json | 2e022ba406820580193c634e4d5c235b36c26ba95e908fb7bba637de489e8733
C014 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9543_10.4.42.241\stderr.txt | 23bc7892c93b416355ada1bf4bc6775492cf2abd587f8051060f48548ff17d0e
C015 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
C016 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C017 | sha | T5\cl1286_mtr06_highest_certificate\CLAIMS_RELEASE_CL1286_C06.txt | 82addb7f65e7caee1bfdecb87afb0cb03052ecbd9ab9d80ea0a2f80f7874ff2a
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9540_10.4.42.241\stdout.txt | 9842c68d83cdf1b1d502cb6c3d0ae8d6f1ef742bf36211f9bf57ce73a64c6881
C019 | sha | T5\cl1310_keyan10\resume.sh | 96cc3bd0fe06ac1972cb8094d982ad22beedf1f60b284f98daeb4de9500e4222
C020 | sha | T5\cl1310_keyan10\RESUME_CL1310_r2.md | 98456ca3725fb9f8be398ce3dfbf10f08565ce9695bc7a812ea69d499917f135
C021 | sha | T5\cl1310_keyan10\CLAIMS_RESUME_CL1310_r2.txt | f1892e9ea71c8e920b7dd17e482dbef1990db49b8e8a8870d32b4656effa8659
C022 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9544_10.4.42.241\stdout.txt | 6384774389c32b7ece3df02fbf04f8e8bef9a1bcf014b449fbafd22736c0ee90
C023 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9544_10.4.42.241\request.txt | d1442e892fd7d83d069096ffc5e43bcf9417f39b545377042ae816a6a697954a
C024 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9544_10.4.42.241\meta.json | 04f6f93fd1b251516c9647a7d50c53aed9eca4738f6deee8fd08a333e86d8b8f
C025 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9545_10.4.42.241\stdout.txt | 66549317162853d5f281fb7eefd23f40d94281ae97aa6b0db45f4e6ac1862eb3
C026 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9545_10.4.42.241\request.txt | bb5a620aeb2dc28bf4e37f8fbac611c1b64a492ac97f0d66949786e634010a7c
C027 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9545_10.4.42.241\meta.json | 62b5a2c294908a2d8fd3b4fc95a884aeb52de4d4b92058338a70bcbeb39171b1
C028 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9547_10.4.42.241\stdout.txt | ed6fbcdb0e8a9b1d5c6b165250bf4ffc93f237cf1d9bfa44af2d785f4c75fa38
C029 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9547_10.4.42.241\request.txt | faec73e89bf7e25ae32c1058044542489e3217af680e8c6e53ce1fc1cfb24402
C030 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9547_10.4.42.241\meta.json | 44c40f819a58d46a72ab7f3a0ce958753644baee02f2defcc8a3ccbc2c26d333
C031 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9548_10.4.42.241\stdout.txt | 41704d068117ae0d4fabe7f0312103e6edf22a674d034188cf6ff9e690f40f2c
C032 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9548_10.4.42.241\request.txt | faec73e89bf7e25ae32c1058044542489e3217af680e8c6e53ce1fc1cfb24402
C033 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9548_10.4.42.241\meta.json | 683cd1740f653b70de3156744373684ff442d50d3765ac1198d1595c5a7b0fb2
C034 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C035 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C036 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C037 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9549_10.4.42.241\stdout.txt | 55fed164f0035b4758e74ed07272818a894cadef378c3a54516a671a9d3e6f21
C038 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9549_10.4.42.241\request.txt | 191a112212514301e0d748735240f8882978be37cff814e63dfd97656fbdaa5c
C039 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9549_10.4.42.241\meta.json | 47969d0e404bb2d12f027c165896f1d09a63e596d687c648a0d535c67266c3bd
C040 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9551_10.4.42.241\stdout.txt | aa2f138a61343ae33c1e44936e0076c04adc77ca6f7bb350d7fb9819e8070c46
C041 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9551_10.4.42.241\request.txt | 8cdcb18abaf386b586b7e2ba988d298d2aa05fea2e8bb14ec1b5a9e5a71bed4f
C042 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9551_10.4.42.241\meta.json | 429d086dd1fe65b8b0154cbbd8809b53a9a796b6f6ba3d98c804200d6b962c57
C043 | sha | T5\cl1310_keyan10\nas.sh | 7189d979f2c27fcb0dcff0d7db87813cbbc0db6c5dd78cfeb0d078b5f2eced59
C044 | sha | T5\cl1310_keyan10\mount_check.sh | 82678fb89fb944fdaa64b94fd26cd16bf62cdac5b62844e6a52f4123f9a53d48
C045 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C046 | sha | T5\cl1310_keyan10\work\msg_wf10b.json | a8e531e6b0061c97ebf9d5b91299605b16613b99b5bf83ab6b69c0e9b1a223f4
C047 | sha | T5\cl1310_keyan10\work\msg_wf10.json | 4a206cd70f1995fddbb135d7219288495737396d9137e0dfe0a08e4074f6e60b
C048 | sha | T5\cl1307_wf_womd_origin\a01\collect.py | 077ce65935b54f8048d5224f2b3124368827715235afd066cc1a233487baf879
C049 | sha | T5\cl1307_wf_womd_origin\a01\WF-T-CL1307-a01.STARTED.json | 463e3ba79620dfe20f9e2ab27cb0b92d1a0f7afaf5bf4dbc7554ae225854af1a
C050 | sha | T5\cl1307_wf_womd_origin\a01\collect.sh | 298528cbe132593873714c56ebae7ca52b630ab4720bb53e000898fb86dd303a
C051 | sha | T5\cl1307_wf_womd_origin\a01\collection.HOLD | 65280d692cfe89331a47f6842499e9fca72b5208a62ce171e2b3e32b3c5acd29
C052 | sha | T5\cl1307_wf_womd_origin\a01\PC_RESUME_3143.json | 19a4037ac42a5436185850a67843ad4d480a8f92216b45a7a736e68e02ea8e14
C053 | sha | T5\cl1307_wf_womd_origin\a01\collect_after_3143.py | 31a620934c14d25b89ada27caf36ad07037d7acadff1cc1c5f4616c5799f3717
C054 | sha | T5\cl1307_wf_womd_origin\a01\receipt_3143.json | 82448fb05321c97a3e939783add749cf7239c13851776fbbfa98d4d51408ed06
C055 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3142_10.2.15.142\stderr.txt | 150f14264b050f95d199da449bcaf840cf743fa1aa2bd3f1d8a523ee2902d5bd
C056 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3143_10.2.15.142\stdout.txt | 7eeb1bd37407d1207f33094e5bc512ea8a59b273c69eb8dd19060a5051fd6fc7
C057 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3146_10.2.15.142\stdout.txt | fcb5e55e6a58beb93787fc73d2a6f6f78c12e3b9935bba81d8f9098e76941db9
C058 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3146_10.2.15.142\meta.json | a1c6ffa10e1aed0aa0910db01fe10b030776328722aa8632572fa193f10c23ac
C059 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3142_10.2.15.142\meta.json | 13c4d3e35538db1492e90947bb53cd60e71902748c5945b5b96512ee700edded
C060 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_09_CL722_WOMD_VIA_OWNER_MOUNT.md | 775947007c28f607e49cfc5b9f4d78dd59a7a60aa2425d8b38b79ddf1a417e42
C061 | sha | T5\cl722_mtr_trial_dispatch\CLAIMS_SUPPLEMENT_09_CL722_WOMD_VIA_OWNER_MOUNT.txt | ebb9243ede71bfe1fbc85bbdebc05cf406103a5f5f58a99983150e9de0a52772
C062 | sha | T5\cl1310_keyan10\NAS_RESUME_CL1310.md | c5374b307845d7e6603e31510d3a4b993fb90f9b4a7c0fbf2792c684f3cb9f06
C063 | sha | T5\cl1310_keyan10\CLAIMS_NAS_RESUME_CL1310.txt | 5d6525d46f3cb32ce147b013e538b7fa50cfc5d0f9f7a3dd31b4214d1ae4983f
C064 | sha | T5\cl1310_keyan10\continue_after_mount.sh | 8e2701459d4d1fd2ba95af1e55e73a9b4a101527c7ac4b4053d11f8badfafc24
```
