# CL1324 · DenseTNT E9 a02 复联记录 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · {{NOW}} 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]


**原号仍有 CPU 活动，完整首组 G、预算决定和最终峰值待收。** [C005][C006][C007]
本次只核验原号的行政记录及资源，未重发作业、重交私表或接触真实评分。[C008][C009][C010][C011]

## 复联核对，12 月 18 日台北时间 [C011][C012]
- 11:34:25，241 独立接管 a02。11:41:41 初始化完成，I 为 615.419642186 秒，至此进程峰值 10.008 GiB。[C012][C013][C014]
- #9726 仅核到请求文件，与原脚本换行归一后相同，原查询的退出状态未知，未重放。[C015][C016][C017]
- 12:26:57，#9727 核到原进程 531296 在运行，常驻内存 16.757 GiB，当时累计峰值 19.560 GiB。[C018][C019][C017]
- 13:38:19，#9728 的前台等待达到 4,200 秒上限，未见决定、预算收口、正常返回、外层退出或终态故障记录。[C006][C020]
- 本次行政查询退出 0 只说明查询本身完成，首个零档须等独算及组回执才完成计时。[C006][C020][C021][C022]

## 进程与资源 [C005][C023][C010]
- 13:39:51 至 13:39:58，进程 531296 和父进程 531294 与原会话相符。[C005][C023][C007][C018]
- 两次状态均为 R，在 7.010 秒内用掉 53.34 个 CPU 秒，平均约 7.61 个逻辑核。[C005][C007][C010]
- 第二次常驻内存 16.985 GiB，进程累计峰值 20,620,820 KiB，约 19.666 GiB。[C005][C007]
- 同时有效可用内存约 67.458 GiB，扣除 Wayformer 24 GiB 后约 43.458 GiB，后续 K6 需求仍要计入，维持 HP07 峰值错开。[C005][C007][C011][C024]
- 活跃程度无法换算为完成比例，进程峰值也不包含另行封存的三份未映射缓存。[C005][C012][C010]

## 预算与下一步 [C011][C022]
按 ceil(I + 133.5G) + 7,200 秒及 48 小时上限，G 理论上限约 1235.84 秒，另受剩余有效期及资源约束。[C013][C022][C011][C025][C007]
缓存就绪到 13:38:19 已过 6,998.2 秒，按此时长已难在预算内完成全部 107 组，不能用墙钟间隔替代 G 或原端决定。[C006][C013][C021][C022]
原端保留独算、组回执、预算决定与退出记录，按实际状态接收，不自动重开。[C026][C021][C011]

## 现在需要负责人决定的事项 [C011][C001]
暂无，保留原号与资源安排，未取得完整正控验收前不发 T1。[C011][C012]


```claims
C001 | sha | T5\cl_mainline_next_after1323_20261218\NEXT_KEYAN10_AFTER_CL1323.md | d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd
C002 | sha | T5\cl_mainline_next_after1323_20261218\CLAIMS_NEXT_KEYAN10_AFTER_CL1323.txt | 132b0d64ef545adc769ca434572afc538ea42da6f2d61ab2c22490097ff963cc
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9729_10.4.42.241\stdout.txt | 6e160cb65c906fef0194c7352f4cf2322f98fcbbeddf764ee47ab9ec0f6541d0
C006 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9728_10.4.42.241\stdout.txt | b8cd377d3328347919ecb2831eacfbd291010106737c40c3fba09c779eb3a3fe
C007 | sha | T5\cl1324_keyan10\work\network24_note.py | 5bda3e66e4d49d8128000c24028814077957ac4d429b194ce08fe23d06715604
C008 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\a02_reconcile241.sh | 42c365d2c1c55464ac14cecbcc777520526212821bb4740ea30eeb2430da19be
C009 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\a02_final241.sh | 280b94e4cffb2ec5e276c75e77cddd8aee2e20f2fda5759ec63229834c27c92e
C010 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\a02_resources241.sh | cefd108b65867f4ed9abb6c88696e1d1fab88460011096e75aa193b61c45011e
C011 | sha | T5\cl1324_keyan10\OWNER_E9_A02.txt | d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d
C012 | sha | T5\cl1324_keyan10\SUMMARY_CL1324_r2.md | 022b981da9b5109c4d5d47a8f1994f23ae1e6ce760b05c0cbe837e6208870210
C013 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\event\cached241.json | 1d16680cbefe5a6d73eda86aa720a2d498b77cc6af71e484cd633a68601da00c
C014 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\event\detach241.json | 37c254237dad510e5efab5c1a8953e07863f51793644196f9bceadb6cfedcec6
C015 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9726_10.4.42.241\request.txt | 66f78bd6822519e11076924dd3529560ffe0a24ac3158d39c548c6ea00fd3892
C016 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\event\timing241.sh | 179763ef91039b867a438d9a92414ce256f05138e6d6ffb5c98a4ea4b6254163
C017 | sha | T5\cl1324_keyan10\work\network24.py | f55fdb4a21cd2a01a04831e00b443b463f853f1e49d889c853d70ba348fb02de
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9727_10.4.42.241\stdout.txt | c3b4d02d9469c1962e1cfa13564e4cab734224b55c1b051f6757834039e18313
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9727_10.4.42.241\meta.json | 9a30e361781b895f03ea10aff340be693f51fefddb319e0777f062d340908f75
C020 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9728_10.4.42.241\meta.json | 9cb7d994a86f4f6ed26f44362a4b93716face1e67bb181cd6314bd77afec81ce
C021 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\series19.py | 7d824dba106d9ded8785845cba078cad32a369b8037c70a18bf691e0f8eee231
C022 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C023 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9729_10.4.42.241\meta.json | 5eebe810c9a3a61f756fee84849383f3cc6dfcf484a3dfcf98978403ddb2b756
C024 | sha | T5\cl1324_keyan10\work\rv78_24.txt | 5a51880387931b7592eab01357101351ab9a950c4efc36dd55f3ac8bb04ad02d
C025 | sha | T5\cl1324_keyan10\dense\grant_a02.json | bcab549e2c1bd982922a8c476040ed7cdcccee91bf0f02262203b42cdd84c69c
C026 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\worker24.py | e6134311395420c5377391087615ef1af5da6dcfd305d88ea67ee2e3afbfdd3c
```
