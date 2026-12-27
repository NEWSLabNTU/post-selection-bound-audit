# CL1324 · DenseTNT 首组停因和一次性处置 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-18 11:15 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

## 已消费边界 [C005][C006][C007]
12 月 18 日台北，241 于 10:53:25 接 E9 命令，10:55:24 独立接管，首组未完成。[C008][C009][C010]

**首个零档中断，未获得可用于预算的 t，未进入余下 106 组。** [C010][C005][C006][C011]
- 11:11:48.997，首组在拟合的校准表步骤后触发 ResourceStop，11:11:49.992 外层记录 PID 504880 退出 1。[C005][C012][C013][C014]
- 11:11:50 首次计时查询返回故障但未见外层退出，11:13:04 独立核到真实退出，查询本身的退出 0 不代表 K6 通过。[C010][C015][C005][C012]
- 原端 13 个步骤含三次全扫和三次私表消费、验证，受限区仅见启动和三颗预记，未见组收货、预算决定或正式收尾。[C005][C006][C016]
- 这次调用在 score_ext 第 177 行、该次 Ridge 拟合前停下，rss_check 第 65 行表明进程常驻内存超过 12 GiB。[C013][C005][C014]
- 回执未给精确峰值、具体种子与视图，也不能认定整机内存耗尽、数值错误或正控信号不足。[C013][C005][C016]
- 70 GiB 是作业准入要求，旧函数另有进程内检查，我方在发令前漏核了这两处限制的衔接。[C017][C013][C018]
- 保留原号、原验收、切源和本次故障，不重开，不重发，不将合成目标当作真实读数。[C007][C005][C019]

## 现在需要负责人决定的事项 [C020][C007][C005]
**建议只为 DenseTNT 合成正控另开 a02 一次，以下两项合并生效，缺一不发。** [C020][C007][C005]
1. CL1319 第 42 行原文为“保持原核心 12 GiB 常驻上限，匿名页仍消耗主机内存。” [C020][C013]
   仅本次 E9 将进程常驻检查线改为 32 GiB，保留原检查点，另留阶段耗时、内存峰值及故障位置，任何检查失败即停。[C020][C013][C017][C007]
   三颗匿名页按 4 KiB 向上取整共约 27.064 GiB，连同 32 GiB 在原 70 GiB 内另余约 10.936 GiB，仍为 WF 单列至少 24 GiB，与 HP07 峰值错开。[C021][C017][C022][C018]
   检查点不能保证瞬时峰值，实际发令需再核有效内存、并发承诺及有效期。[C013][C017][C007]
2. 保留已消耗的 DenseTNT-CL1324-E9-a01、锁和退出，以独立新号、目录及计次重做一次，沿用已验 B5 和当前启用记录。[C022][C005][C019][C007]
   申请重新绑定、全扫及缓存同三颗无标签输入，118 各重新提供一次原 B2 a02 私表，电脑仅在一个在线时段内存转发端到端密文，241 各一次受限消费，从相同首组重算，可能重复原来已完成的部分计算。[C023][C007][C005][C011]
   差异独审后才发，保留原科学定义、交叉评分、独算、故障注入和 CV 两分支，不读取真实目标，不含 T1。[C007][C023]
   新号首组计入 107 组，按 ceil(133.5t)＋7,200 秒核算，新号至多另用 48 小时 CPU 墙钟，不新增 GPU，首次故障所耗时间另记。[C023][C007][C015]
   只有首组实测、时限和资源均通过才自动续余下 106 组，理论首组上限约 1,240.45 秒，未证明可以满足。[C023][C007][C024]
   不准新号则保留本次切源和失败证据，正控未认证，T1 不开件，其他模型照常。[C007][C019][C005][C001]


```claims
C001 | sha | T5\cl_mainline_next_after1323_20261218\NEXT_KEYAN10_AFTER_CL1323.md | d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd
C002 | sha | T5\cl_mainline_next_after1323_20261218\CLAIMS_NEXT_KEYAN10_AFTER_CL1323.txt | 132b0d64ef545adc769ca434572afc538ea42da6f2d61ab2c22490097ff963cc
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9715_10.4.42.241\stdout.txt | 03f7569936c9a10f33a35bb8c4f7f65def2d9f638127cab1103837a5c5eb3bcd
C006 | sha | T5\cl1324_keyan10\work\terminal24.py | 6f1285322f908fb35f4282179a3e2d5a3eff3e88b64dc4a3cb138cb1809d5945
C007 | sha | T5\cl1324_keyan10\OWNER_E9_24.txt | cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c
C008 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9711_10.4.42.241\meta.json | cc48c24a5caad6ba3edd1644b5bc1adab1121a4596b167c36c4d31a70025be54
C009 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9\event\detach241.json | 95228dc95034030d6542a5344710f5393da325c0978a31badcbe2fcb07d55f45
C010 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9714_10.4.42.241\stdout.txt | 98bdf920e34faf238eaf721d312f4b9694c996c5134394acc4fc245867ab2b44
C011 | sha | T5\cl1319_keyan10\k6r3\series19.py | 3414480367a108bb27e4ff2c5111b0ac9a81e6e6c9fd1a5dde1409acb3334bdd
C012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9715_10.4.42.241\meta.json | b710d49f5b9bc8d900d850db278df7eb9cb5f077e4fc9faa5f9c6fe423da992d
C013 | sha | T5\cl1324_keyan10\dense\numeric_r3\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C014 | sha | T5\cl1324_keyan10\dense\numeric_r3\k6r3\capture19.py | a35a709093f17400952ff4894faea46b85293f9755069906d4fe1c56fb32c512
C015 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9714_10.4.42.241\meta.json | 0cb8bcf2985e21eae69569ac35c077707dc30084f10d1122977234865908e9e5
C016 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9\fault_admin241.sh | 22ce68b61b6f4ee0590bd52268d762b2db131f4e9dbab7e8d06617f934d4099a
C017 | sha | T5\cl1324_keyan10\dense\authority24_r2.py | 8be8491fa736845a6a98fb22f4807d59a5f877ba273a96c8a1ea31a6c80a7a03
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9698_10.4.42.241\stdout.txt | 20af9ac6eae2bcb8bd7938969265468ed8850662f9adae636283acbf65af4d0d
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9700_10.4.42.241\stdout.txt | 8f20b5d8c052533ea0f4c21a2fee3488177504f2ee3ce79a2467f9f6c2e988bc
C020 | sha | T5\cl1319_keyan10\SUMMARY_CL1319_r2.md | 57d6fef870834a42f92a4d1938c14c259e248b56c5631369ebd0714ecf4cf5e5
C021 | sha | T5\cl1324_keyan10\dense\numeric_r3\k6r3\bank19.py | 8c8aca011b5de95f48ab8ddf290e669f4180df668e71181c5a2eb6ee2fab84b1
C022 | sha | T5\cl1324_keyan10\dense\grant_e9.json | 732df0098385f7a0822324b3d90a81de7f661378aaf56fa35a668b7df8b62e9a
C023 | sha | T5\cl1324_keyan10\REQUEST_DENSE_CL1324.md | 618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036
C024 | sha | T5\cl1321_keyan10\adapters\budget21_r2.py | 364b61a3bc44ca8186e2fb4cf1555417e452d12cb32e66491fdcc4831843cf10
```
