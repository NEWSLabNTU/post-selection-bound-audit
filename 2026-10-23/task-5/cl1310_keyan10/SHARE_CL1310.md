# CL1310 | GPU0 并行接续 MTR 06 [C001]
Tier 2 - A duplicate would waste GPU time. Stop on failure or conflict.
Action: run T5\cl1310_keyan10\resume1842.sh

2026-12-16 19:30 台北 · 科研（10） · CL635 research-core 与 research-analysis · v6 [C002][C003]

**按本次负责人原话仅续算 MTR WOMD 06 [C090]。** #9574 CUDA 驱动初始化返回 0，单卡及 PCI 地址符合原 GPU0。#9575 挂载来源、首末副本及末轮回执核对通过。#9576–9578 主机开机时间 18:42:27，原驱动与五件摘要一致，锁可用，三组 2,979 个断点仍在，前次故障日志未变。[C004][C005][C006][C007][C008][C009][C010][C011][C012][C013][C014][C015][C016][C017][C018][C019][C020][C021][C022][C023][C024][C025][C026][C027][C028]

**共享 GPU0。** 负责人同意不用等卡完全空闲。原 06 运行时观察到 6,476 MiB，本轮取两倍 12,952 MiB 可用作启动余量，当前 23,191 MiB，余量不能保证其他任务的未来用量。只在派生 run86_share.sh 第 53 行改等待条件，原件不动，进程锁、原 F、单行、highest、同构建及断点核验原样保留。其他进程不动，不换卡。[C004][C029][C005][C017][C030][C031][C032][C033][C034]

**仅发 resume1842.sh 一次 [C090]。** 复核 CUDA 和挂载，另存上一次失败的退出和日志。核对派生脚本落地摘要，再运行，按 FIRST_NEW 2979、提交持续增加及原终态条件验收。故障停止。无新增评估、真值或 07、08 任务。[C004][C035][C036][C031][C032][C033][C037][C038][C030][C034][C039][C026][C027][C028]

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
C004 | sha | T5\cl1310_keyan10\OWNER_BOOT1842.txt | 4af85560819076e3ca3b63fe176fe5ef824d5903c11a59ddf0e26e1fa169c34e
C005 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9574_10.4.42.241\stdout.txt | 431809e1c3e569af0c76e513652d29ed1539caf89f2efa6f63ff149e9c8d88ee
C006 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9574_10.4.42.241\request.txt | 2b60c133fa2a5038a358422d29ad830c1fc5abe9e36fff0375d8f53145bc8a39
C007 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9574_10.4.42.241\meta.json | 954ce000888cc4146bfbd5248f5729be0640ba219e86370e8aad768f21b0b76c
C008 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9575_10.4.42.241\stdout.txt | bc1be5cbe4f58044ac7a8de81e92a948a58b83acb2041d0d74156bd7d892aaed
C009 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9575_10.4.42.241\request.txt | 8cdcb18abaf386b586b7e2ba988d298d2aa05fea2e8bb14ec1b5a9e5a71bed4f
C010 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9575_10.4.42.241\meta.json | 7290b07539822703ef2c10c130f481ea9593afad2b93802c73edeece20f39a7a
C011 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9576_10.4.42.241\stdout.txt | 6e49562fcd4a0021ec27e72c557097426fb39bab78ce7adaccea23611af6b888
C012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9576_10.4.42.241\request.txt | cae8110cf01db2737ea754512fdd03b7ab0ff4030a504591cb73cfd8b925093e
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9576_10.4.42.241\meta.json | cfe7e79e17cdbb5b5f8dc53e973274c7553e1c00fca1c3549feb9a0ab8253c4f
C014 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9577_10.4.42.241\stdout.txt | 1f9fe8a26b82ced46a99e1fe0979b76f125a881dba4453a802dfd5ecc6a15b56
C015 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9577_10.4.42.241\request.txt | 556f4795338f5fe68074b1ee39b10d5125c1ae3816a2b2be111c99bc5c1f9deb
C016 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9577_10.4.42.241\meta.json | b4828f3a3426da44365701eb30bc87cc3b14aa7f14c2ffaa54f850adb921fbfd
C017 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9578_10.4.42.241\stdout.txt | 4d7a715abc2c0207b3b5d19524db6198b0173c23eb706affebcae7915e894145
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9578_10.4.42.241\request.txt | 2a98cb3ee48e55bdfd7116aad803ecbc38781a97967a09c95c369dcf8414ae3e
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9578_10.4.42.241\meta.json | 08f637208ab2cd1e5cb2f8912415abfcb88d5a454b3e5d13c934a9b2ad6dbdd5
C020 | sha | T5\cl1310_keyan10\cu_status.sh | e7d07be5a28bbe406162348379fd750fecda5b112e78551524be852425cf5924
C021 | sha | T5\cl1310_keyan10\mount_check.sh | 82678fb89fb944fdaa64b94fd26cd16bf62cdac5b62844e6a52f4123f9a53d48
C022 | sha | T5\cl1310_keyan10\card1842.sh | 05ebbfe60a11d0915a4555e145c8fbffe1a889ef550a2be4db28c9a65d5bf4de
C023 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9570_10.4.42.241\stdout.txt | fb52de99f3cbf5f7e2cc551d5f83412c933501e4797a2db8d10daa1d5b834f79
C024 | sha | T5\cl1310_keyan10\GPU_STATUS_CL1310.md | 7e400fc8531eaad2cd4f7d0a787004ec4f1448c365af697540373ee7463ff111
C025 | sha | T5\cl1310_keyan10\CLAIMS_GPU_STATUS_CL1310.txt | c9f0d9dc17f982a3c94c7568bc2217eb6b45034b75f2084e4e7201e186e42786
C026 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
C027 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C028 | sha | T5\cl1286_mtr06_highest_certificate\CLAIMS_RELEASE_CL1286_C06.txt | 82addb7f65e7caee1bfdecb87afb0cb03052ecbd9ab9d80ea0a2f80f7874ff2a
C029 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9538_10.4.42.241\stdout.txt | cb9da3be81ed2de10d2e712f8d689e7ff8f4c33d5d817bd4704a4fbcdee3fe4d
C030 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C031 | sha | T5\cl1310_keyan10\run86_share.sh | 69f93b3457eade70d5f98a93401fe072d396dcaada5af5e27dab34efa20a8163
C032 | sha | T5\cl1310_keyan10\share.diff | ee345d35f8633a135e2bd9141115628aa0a836b98b62e88b47005eca32b3f8c1
C033 | sha | T5\cl1310_keyan10\work\build1842.py | 9ab2b697ec125da4e7ab656993015fe81a8a1c17ef339b6a1eb1b50957a0554f
C034 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C035 | exec | T5\cl1310_keyan10\resume1842.sh | 777a78134ca390fbf648d42be8dbdacd80b53d2d24640709b07010c59aba05b5
C036 | sha | T5\cl1310_keyan10\progress1842.sh | 21e88a31a2fd6189047b515d159baa16f2ddeec24afd4ff4a9d04d83193a6523
C037 | sha | T5\cl1310_keyan10\resume_boot1732.sh | df87433bf23871b8b7a41a59004df0893fb429c32a5602bf73b752c62d17465d
C038 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C039 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C090 | plan | CL1310.MTR06.same-C.NAS-must-match
```
