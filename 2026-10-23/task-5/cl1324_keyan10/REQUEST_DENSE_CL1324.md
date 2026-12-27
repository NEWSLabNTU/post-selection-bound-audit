# CL1324 · DenseTNT WOMD 三项申请，分别生效 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-18 10:25 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

## 依据和范围 [C001][C005]
241 于 12 月 18 日 10:24:56 完成 B5，三颗及 13 项证据通过，回执第一串为核验结果，第二串为拟用源方案，末项 activated=false。[C006][C007][C008][C009][C010]
06 保留原成功分项及整批失败，07 绑定原前缀和补窗实收，08 绑定双盘整窗，三颗均与对应 B2 a02 同源，沿用原检查点、顺序、折和排除。[C011][C012][C013][C014][C015][C016][C017]
双端签收、联合补验和 B4 无标签独算均已完成，选源依据预先锁定为同源可比性，不按收益选取。[C018][C019][C020][C021][C022][C023]

## 请负责人分项决定 [C001][C005][C024][C025]
1. **切源**。仅为本次 DenseTNT WOMD 读者启用上列 B5 对应的统一 B，逐颗匹配 B4 的来源、接收和锚点摘要。[C006][C019][C017][C016] 118 保留完整 60 帧，241 仅用已验的前 30 帧及原定分数和身份，保留 133 旧账、CL1205 及故障证据。[C026][C012][C027][C015] 批准并登记前仍沿用 CL1205，此项不含私表或评分。[C005][C025][C027]
2. **E9 私表及首个零档**。第 1 项生效、原端身份、隔离、资源、计次和受限退出均核实后，在一次在线时段由 118 按原序各提供一次 B2 a02 表，仅含 cuts、values、support 及必要身份，241 仅在受限内存使用。[C005][C025][C028][C029][C017] 沿用端到端加密和原端认证，本机只在内存中转发密文，不落载荷、不持解密能力、不走 B3、不重试直连。[C028][C005][C029] 241 一个 CPU 作业以最终读者、三颗全规模输入和合成目标执行首组 (1,P0,0,0)，从绑定前至独算回执计 t 秒，含私表、缓存及两视图，协调端只收计时及资源依据。[C024][C025][C030][C031][C032]
3. **预准余下 106 组的费用规则**。第 2 项首组计入最多 107 组，单作业总历时上限 48 小时，估算为向上取整的 133.5t 加 7,200 秒，即余组各按 1.25t，另留两小时检查和收尾。[C024][C033][C032] 在同进程、观察非零结果前，以实耗、剩余时限及资源复核，只有估算不超限、期限覆盖且逐项绑定获准时才继续，运行中继续核验。[C033][C031][C030] 25% 和两小时为估算，理论首组上限约 1,240.45 秒，实际还需扣额外开销。[C024][C033] 若只批首组或任一条件不满足即保留证据关闭，不重开、不补抽、不调整阈值。[C005][C025][C022][C033]

## 方法不变 [C005][C022][C034]
按 r3 固定两次拟合的输出，分别对两个目标交叉评分并交四格，逐锚同抽同剂量报告未打断增量、残余和衰减。[C022][C024][C025] 19 个零档极差只作经验筛查，M 只描述，未有效改变对应关系、已恢复锚不衰减或打断后仍恢复均不认证。[C022][C005] 保留独算、故障注入和 CV 正反分支，分列信号不足与程序错误。[C022][C005] 不读真实结果，不含 T1、真实评分及其他模型用途，最终 K6 全规模实测通过再送 T1。[C005][C025]

```claims
C001 | sha | T5\cl_mainline_next_after1323_20261218\NEXT_KEYAN10_AFTER_CL1323.md | d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd
C002 | sha | T5\cl_mainline_next_after1323_20261218\CLAIMS_NEXT_KEYAN10_AFTER_CL1323.txt | 132b0d64ef545adc769ca434572afc538ea42da6f2d61ab2c22490097ff963cc
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1318_keyan10\OWNER_CL1318.txt | 07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3
C006 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9697_10.4.42.241\stdout.txt | 1164b5fdd2f141abc5b86a9c602c0b1e16122a5d25d9eb8b0b8ed6e26217f55e
C007 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9697_10.4.42.241\meta.json | 5f57f7b107d01edb3c066bc67d20539745df65e6362058e04eafc212fa9efa6d
C008 | sha | T5\cl1324_keyan10\dense\grant24.json | 3a4f95888defe7c62954442f208a422365624912332cfc6f17ad8255a9c35951
C009 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\b5\registry24_r2.py | e118e66068163e66918de152ceab17fec8fe81ad49a41b20dcc78444037fe220
C010 | sha | T5\cl1324_keyan10\work\mt23_24.txt | 728c2db51f179c48c8fb7807c275d149f996f42c3e0369775ab027036d42548d
C011 | sha | T5\cl_mainline_next_after1323_20261218\OBS_118.txt | f6806ed7eb2b4a66df3281fa810e3bb1cea55a0606b20bff8371b3e85b2d01c6
C012 | sha | T5\cl1322_keyan10\REQUEST_CL1322_r3.md | 62ffa66cb62323a4c1b61ae774c1c41bf997ae8ff26a8852a59a8376979a9deb
C013 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1324_r3close | 217d46b581875f50a67cb7f0cacaf0fc95844217ebb784287c8d2085b79bb9c5
C014 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9689_10.4.42.241\stdout.txt | da4535d5d50eafac0eeb6e2f626d35fd19b821911c64e7d6374e10b4c73111c1
C015 | sha | T5\cl1324_keyan10\dense\B5_SUPPORT.txt | 3f26f1b3965eeceb8a58fd880e859e1c5f808b46cacea1bd8bb9c1753b038c4c
C016 | sha | T5\cl1324_keyan10\work\mt22_24.txt | fe0065779de677d1cdcd1040fddc3891f6b8355c78ee5e8afac63782e5f5949c
C017 | sha | T5\cl1324_keyan10\dense\LINKS.tsv | de7e319f8eae74f14d1d55deb6d2568902be9be2f687d74f7aa41f1cfeb7fd8a
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9693_10.4.42.241\stdout.txt | 50f5b507c32c8eee8e264a26833567a8f5e52fd5f926ed38bb87e1ad8078b733
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9696_10.4.42.241\stdout.txt | 69b317719669e409d4d024b37c8a24e39d8b8e174b92a74f735d58d75f74cbab
C020 | sha | T5\cl1324_keyan10\work\admin_audit.txt | 3080f197cf43bfaac8673ebe403cabee1fc048856cd23d5644aa97dfc4386b2a
C021 | sha | T5\cl1324_keyan10\work\B4_SCOPE.txt | bd2ff27090fe307373d23dc80e9b610658a18d33d0bcf765da11e5c3f3a843f0
C022 | sha | T5\cl1324_keyan10\dense\B5_METHOD.txt | 00d86815c58d99ee11cdc23d364669d536017d996e6bd6093399d90475f6a4c8
C023 | sha | T5\cl1324_keyan10\dense\reviews24.json | a36e5f4d93f6c8964fc525e406de3eb5833c9e6294b20b92c88902b654fc85ab
C024 | sha | T5\cl1321_keyan10\SUMMARY_CL1321_r2.md | 917dcf405f93924d9a480b1370c2211642fbef3fd807907fbf7f6c20cfca5a11
C025 | sha | T5\cl1320_keyan10\NEXT_USE_CL1320_r2.md | d89023db9503eacb1ddb91d6071e9c684028504ccf57fcf967292e0830f468d2
C026 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C027 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C028 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\C18\public_once.jsonl | 89254cc20f7f006f45722b8d62a3e0bea74cd8ef95ae5d55f92d21b7f12d42a0
C029 | sha | T5\cl1319_keyan10\work\rc19.txt | e7d70bce1eef7bc74c5c60bd7176dd0853b152f248fcf176760f19f60e363521
C030 | sha | T5\cl1319_keyan10\k6r3\series19.py | 3414480367a108bb27e4ff2c5111b0ac9a81e6e6c9fd1a5dde1409acb3334bdd
C031 | sha | T5\cl1324_keyan10\dense\runtime24.py | 93ea7aeb1c158dbd1c54e6822e352ecec0e8f96c5779eeadd7ded5b1688838b5
C032 | sha | T5\cl1324_keyan10\work\rhp13_24.txt | 7c90a2e1b0e7397344a28bbcdbd211937ec93563876953c2dadce6a88deebb90
C033 | sha | T5\cl1321_keyan10\adapters\budget21_r2.py | 364b61a3bc44ca8186e2fb4cf1555417e452d12cb32e66491fdcc4831843cf10
C034 | sha | T5\cl1319_keyan10\K6_r3.sha256 | b0c1adb88a48ccb5fac79deb96db8b02a65a3430d32041fc41bde4ea6578a952
```
