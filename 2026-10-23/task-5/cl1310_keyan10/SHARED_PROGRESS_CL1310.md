# CL1310 | MTR 06 在 241 GPU0 共卡续算 [C001]
Tier 2 - A duplicate would waste GPU time. Stop on failure or conflict.
Action: none

2026-12-16 20:04 台北 · 科研（10） · CL635 research-core 与 research-analysis · v6 [C002][C003]

**241 GPU0 与 lab Drive。** 台北时间 12 月 16 日 19:28，#9574 在指定 GPU0 上 cuInit 返回 0，单卡及 PCI 地址匹配。#9575 核到原 SSHFS 挂载、检查点端点可见、末轮回执一致。#9577 核到原 2,979 个提交、分片及诊断。[C004][C005][C006][C007][C008][C009][C010][C011][C012][C013]

**共享方式。** 按负责人允许共卡的指令，派生启动脚本第 53 行仅将独占且空余 24,000 MiB 的等待条件改为空余至少 12,952 MiB，取此前观测值的两倍。这个余量不能保证后续峰值。保留原入口、科学代码与失败记录。#9579 在 19:30:55 启动一次，#9587 记录 5,858 窗输入检查、原 F 绑定、原精度及两个 GPU 进程。[C004][C014][C015][C016][C017][C018][C019][C020][C021][C022][C023]

**断点后新增已核。** #9590 为只读查询超时，#9591 原进程仍在，#9601 仍有 2,979 个提交。#9602 记录台北 20:03:09 出现 FIRST_NEW 2979，序号从零开始。20:04:17 提交、分片、诊断各为 2,980。produce86.py 第 247–300 行按序核回旧片，仅对缺少提交的窗运行前向，提交后回读 F、C 并写入诊断。每 50 窗打印的常规进度暂留在 2,950。[C024][C025][C026][C027][C028][C029][C030][C031][C032][C033]

**进度边界。** #9602 仍在共卡，MTR 进程 1002362 占 6,476 MiB。只确认 06 从断点继续，尚余 2,878 窗及原全量回读。一个新窗不足以估算共卡完工时间。保留原终态验收条件。本次无其他启动或评分。[C030][C032][C034][C035][C004][C018]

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
C011 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9577_10.4.42.241\stdout.txt | 1f9fe8a26b82ced46a99e1fe0979b76f125a881dba4453a802dfd5ecc6a15b56
C012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9577_10.4.42.241\request.txt | 556f4795338f5fe68074b1ee39b10d5125c1ae3816a2b2be111c99bc5c1f9deb
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9577_10.4.42.241\meta.json | b4828f3a3426da44365701eb30bc87cc3b14aa7f14c2ffaa54f850adb921fbfd
C014 | sha | T5\cl1310_keyan10\share.diff | ee345d35f8633a135e2bd9141115628aa0a836b98b62e88b47005eca32b3f8c1
C015 | sha | T5\cl1310_keyan10\SHARE_CL1310.md | 4ff29a95a3e1252a9f7aea2d7012534e0543c383a70be7af2f5caf6f09bab315
C016 | sha | T5\cl1310_keyan10\CLAIMS_SHARE_CL1310.txt | 80ef24c234291574c37ebfbc60b1e0477da5de93e86947d32a555bb85a49b15d
C017 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9538_10.4.42.241\stdout.txt | cb9da3be81ed2de10d2e712f8d689e7ff8f4c33d5d817bd4704a4fbcdee3fe4d
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9579_10.4.42.241\stdout.txt | 6184dc407be0b4aff5d5e9a5a7d971003c2f01dd24853e2bdfe369c325338e65
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9579_10.4.42.241\request.txt | 2ca1c615ecc51252901e2731637c14caedf5dd4b7f3971eb738f6e8bf48e8cf8
C020 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9579_10.4.42.241\meta.json | 4e4461e5c5335fc05f5dae2b4b48ead18225fc18bd02c592eac710fd4692a80f
C021 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9587_10.4.42.241\stdout.txt | 5744c304726fb11b587b20084850e1af43991b2e1375e68734f0cf4a4e913635
C022 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9587_10.4.42.241\request.txt | 02f98e5d997fb51bd34f00cfa9f068e507065c5254a1392644a9306a09f5bcdd
C023 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9587_10.4.42.241\meta.json | 6c1249230d686ea5d8c0c20d7d98b665c359bc83c3d9e8a31e371ba9152fdb7a
C024 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9590_10.4.42.241\request.txt | 02f98e5d997fb51bd34f00cfa9f068e507065c5254a1392644a9306a09f5bcdd
C025 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9590_10.4.42.241\meta.json | 6959e52078e3f37fa4d0a8e90337da4499c73312da8c3d437ba7ab4d5d0e0755
C026 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9591_10.4.42.241\stdout.txt | 8270e15ce8c1d29a578ed931f92505dc88f5c991cf1b47796f18a34fd799682a
C027 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9591_10.4.42.241\meta.json | 42ef60755af711378b91d985d14cedaffc1933435c4bd3e0bb6d1f9aeb670801
C028 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9601_10.4.42.241\stdout.txt | 7f46e97127f15b2a247761fb8512d48e65235a7d106c8e3aade3f799063ded52
C029 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9601_10.4.42.241\meta.json | 4b1d9ce7bd53d01e033d04b8027fc9622f43476ff8c49528268ec4794c54451d
C030 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9602_10.4.42.241\stdout.txt | bbd35d33378fb1d69c2fdef5dbc74f07033059914299e3d03d95a0ea01560b64
C031 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9602_10.4.42.241\request.txt | 02f98e5d997fb51bd34f00cfa9f068e507065c5254a1392644a9306a09f5bcdd
C032 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9602_10.4.42.241\meta.json | ccea72cf5e47995ef2cf7cdd4fa57707cfe343da8b2adc4ab450c8b2c4f69128
C033 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C034 | sha | T5\cl1310_keyan10\run86_share.sh | 69f93b3457eade70d5f98a93401fe072d396dcaada5af5e27dab34efa20a8163
C035 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
```
