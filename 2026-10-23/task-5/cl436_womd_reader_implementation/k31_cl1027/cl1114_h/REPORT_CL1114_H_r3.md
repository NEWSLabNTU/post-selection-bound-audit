# CL1114 甲 · DenseTNT 与 NDPNet 主读取候选
Tier 1 - 可重复的 PC 合成验收。用小样本替代正式签发会损失一次读取机会。本报告不签发任何读取。[C01][N01]
Action: none
Kind: disclosure

**结论。** 两个模型的三颗主读取、原输入第二轮和联合在合成输入上通过。覆盖表把缺实物、训练表待定、只测短步及不属本次的条目分开。请统筹优先收 [NDPNet 无标签清单](INPUTS_H6_NDPNET.md)，另核 [MTR 附录原文](mtr/records/first/M5.tsv) 及第 355 行。真实结果、同输入复测、完整策略训练预算和服务器资源均无本段证据。[C08][C09][C10][C12][C18][C32][N01]

## 0 · 来源与计划

收到时相邻回执、派发摘要和 C01 至 C26 已核。没有发现足以否定派发理由的材料。C30 是验收范围。戊段原估时不作实测，E-8、E-9 仍以统筹裁定为准。这里沿用候选修订与冻结合同，未动已交付字节。[C01][C02][C33][C34][C35][C36][N01]

[主计划](PLAN_H.md) 及其回执在首次集成前留存。策略与投影各有先行计划和独立检查器。正文 C05、C06、C07 分别锁定实际通过的入口、夹具和检查器。预先取散列、运行过程和封包重核见底单。各试次的原因及替代关系见第 3 节。[C03][C04][C05][C06][C07][C27][C28][C29][C39][C40][C41][C42]

## 1 · 六项验收

|项|范围与证据|
|---|---|
|H-1|第 2 节逐项对应合同 46 行、R1 七行，另保留第 116 行 K31 冲突约束。两次最终检查各逐删 54 行，均检出。自动核对编号和来源行号，语义对照为人工判断。[C07][C08][C09][C10][C33][C34]|
|H-2|A、B 每种三颗，每颗 20 个合成窗，逐窗 125 动作。用标量欧氏距离独立核六路、原生和最小 ADE，另从配对臂重建两视图 W1、W4、W2 点值与区间。单改动作分数、N6、供体摘要、交接摘要、敏感列或小格支持均拒绝或隔离，缺一窗不联合。该复算覆盖计分与汇总，未独立重写全部嵌套拟合。[C05][C06][C07][C08][C09][C14]|
|H-2 策略与联合|策略独立 36 项检查用 31 窗，含一个不可替换窗。CL162 采用场景等权，短步快照仅 1、2、3 更新。正式分支保留原预算。两个视图分别重拟合。两颗过门保留限定，一颗和零颗均无合并尺度或 W 状态。E9 平均逐颗比值。投影在 item 12 后复用供体，K3、item 11 和普通 T 只用主产物。供体不合只使投影失败。投影核以已核赢家下标作独热编码，限取最大下标。[C05][C07][C08][C09][C11][C12][C13][C14]|
|H-2 控制与披露|execute 接受外部签发摘要及能力接口。先 verify 和 bind，再按 06、07、08 顺序 reserve、计分、签收，最后只读回已核的主产物做 joint。首颗注入异常不进入后两颗。私有根保留键、动作和逐模态标量、臂收益、供体索引、比值分量及投影汇总。简报限聚合字段，未把私有表或投影中间量并入简报。公开逐项披露仍须获批。真实授权核验、持久预留及来源读取由现场接口提供，本次只注入内存替身，无真实访问条目。[C05][C06][C07][C08][C09][C35][N01]|
|H-3|每模型逐颗清空检查点、回执散列及签收绑定，另清空名单、缓存、历史、折、代码、来源、许可、正对照各一项。逐项拒绝时均未触发模拟预留或取值，原始输出见 H3 reservations 行。[C08][C09]合成签收表达身份绑定，不提供来源方实际签字证明。[C05][C07][C08][C09][C28]|
|H-4|生产建表语句与原动作生成器造 100 窗，102400 行，899502080 字节。新进程顺序核库、逐窗解码和准备。每十万行流读约 3941 毫秒，含文件散列、结构与计数约 4701 毫秒。初始 RSS 36589568 字节，进程峰值工作集 48766976 字节。按 3299254 行和相同吞吐外推，单遍约 155 秒。只测一份可能热缓存的 PC 合成库。[C15][C16][C17][C36][C38]|
|H-4 限制|不会整库载入六模态原块。准入遍历三库，计分再读，投影按窗取替换轨迹。历史、Top-1、必要删除路径、动作标量、共享重抽及拟合矩阵仍占内存，联合还会保留三颗的标量表。上述工作集不能外推为全流程峰值，单遍时间也不能替代读数工时。真实分片若不用同构整库，需另核传输和解码。[C05][C15][C17][N01]|
|H-5|按折平衡正负方向，每个场景两个外部候选。合计 120 次 S 主视图非弃权，正向第一槽、负向第二槽，均选首个候选。把进场下标改成同窗另一个有效值可检出。合成预设产生 W4 约正 500 mm 与 W2 约负 250 mm，仅说明符号和选择路径，不给模型效果或 K6 结论。[C06][C07][C08][C09][C28]|
|H-6|清单及独立回执通过。建议逐颗收 S0 抽取件，格式、原生分数约定与身份分开核。不由启动稿推断当前服务器状态。[C18][C19][N01]|

## 2 · 主读取覆盖表

A 对应 records/integration03_DenseTNT.txt，B 对应 records/integration03_NDPNet.txt。AB 表示两次运行走过所列路径或待定分支，未做项仅核边界。r 指戊段 reader_r2，未加前缀的控制和汇总函数在 main_r3。来源行取合同，R1 行取伴随规格。Next 为另需授权的假设。相同输入复测不以顺序控制替代。合成分支不签发 E8 后备。[C05][C08][C09][C10][C11][C13][C33][C34][C37][N01]

|编号|函数或状态|产出与边界|来源行|算例|
|---|---|---|---|---|
|P1|ledger.roster/physical + bind|raw20 pose, identity, K31 ordering|25|AB [C10][C33][C34][C05][C08][C09]|
|P2|ledger.decode + reconcile|first maximum, six ADEs and Top-1, 30 frames|26|AB [C10][C33][C34][C05][C08][C09]|
|P3|r.prepare_scene|world to SDC, frames 10/20/30|27|AB [C10][C33][C34][C05][C08][C09]|
|P4|r.score_prepared|six modes, minADE6, H_nat, repeated slots|28|AB [C10][C33][C34][C05][C08][C09]|
|P5|r.features + r.fit|F0-29 from bound history summaries|29|AB [C10][C33][C34][C05][C08][C09]|
|P6|r.features + r.fit + ws|F0-36-weight6 separate refit, both W pairs|30|AB [C10][C33][C34][C05][C08][C09]|
|P7|scoring|unavailable pwADE and probability F1, no substitute|31|AB [C10][C33][C34][C05][C08][C09]|
|D1|policies.tables/first|S0 and full-menu uniform mean|37|AB [C10][C33][C34][C05][C08][C09]|
|D2|policies.features/first|H_cv and fitted gate|38|AB [C10][C33][C34][C05][C08][C09]|
|D3|policies.first|G_direct and P_del, G_rank exploratory|39|AB [C10][C33][C34][C05][C08][C09]|
|D4|policies.first|CL162 budgets in run, synthetic smoke uses short snapshots only|40|AB [C10][C33][C34][C05][C08][C09]|
|D5|r.Grid + policies.first|strict grid, per-arm ties|41|AB [C10][C33][C34][C05][C08][C09]|
|D6|scoring + ws|未做 real C-train, missing training table. W3 pending|42|AB [C10][C33][C34][C05][C08][C09]|
|D7|r.fit|nested P10/P3 C-eval|43|AB [C10][C33][C34][C05][C08][C09]|
|D8|bind + r.fit|salted folds and inner exclusions|44|AB [C10][C33][C34][C05][C08][C09]|
|D9|r.fit + scoring|N6 direction and gate|45|AB [C10][C33][C34][C05][C08][C09]|
|D10|r.fit + scoring + policies.second|S increment, selected physical key, abstention|46|AB [C10][C33][C34][C05][C08][C09]|
|D11|r.fit + ws|C, CG and N1–N5 minus C-eval|47|AB [C10][C33][C34][C05][C08][C09]|
|D12|r.fit + ws|Sdonor, M1, M2|48|AB [C10][C33][C34][C05][C08][C09]|
|D13|r.fit + ws|N6-1se|49|AB [C10][C33][C34][C05][C08][C09]|
|E1|scoring + policies.first|H, Hdel, Hdelall, Hcomb, H_nat and eligible means|55|AB [C10][C33][C34][C05][C08][C09]|
|E2|ws|paired W4, mm|56|AB [C10][C33][C34][C05][C08][C09]|
|E3|ws|paired W2 independently|57|AB [C10][C33][C34][C05][C08][C09]|
|E4|ws|W1 paired, W3 pending|58|AB [C10][C33][C34][C05][C08][C09]|
|E5|items18.usability_gate + joint|CV gate per seed, passer limits|59|AB [C10][C33][C34][C05][C08][C09]|
|E6|draws.build_matrix + ws|shared prefix and continued draws|60|AB [C10][C33][C34][C05][C08][C09]|
|E7|ws + cl253_core.state|fixed Delta and ordered A–E|61|AB [C10][C33][C34][C05][C08][C09]|
|E8|execute + align + joint|all three required, 未做 exceptional fallback without prior signature|62|AB [C10][C33][C34][C05][C08][C09]|
|E9|r.ratios + average_ratios|draw support, donor identities, mean of ratios|63|AB [C10][C33][C34][C05][C08][C09]|
|E10|profiles|signed longitudinal Top-1 and CV by speed and acceleration. Training unavailable|64|AB [C10][C33][C34][C05][C08][C09]|
|K1|policies.second|original round two. 未做 identical-input retest without outputs, noise separate|70|AB [C10][C33][C34][C05][C08][C09]|
|K2|r.score_prepared + policies.paired|additive, alignment U1/U32/Uall, O and boundary. Matched noise deferred|71|AB [C10][C33][C34][C05][C08][C09]|
|K3a|projected.pair|both directions, CL168 and CL176, missing pairs|72|AB [C10][C33][C34][C05][C08][C09]|
|K3b|projected.joint|two incoming Q to T. Noise-dependent rows deferred|73|AB [C10][C33][C34][C05][C08][C09]|
|K4|projected.seed|post-item12 deletion, companion, Top-1 and best-mode|74|AB [C10][C33][C34][C05][C08][C09]|
|K5|projected.site|S5/S6 seed and site, suppression and qualifiers|75|AB [C10][C33][C34][C05][C08][C09]|
|K6|bind + execute|未做 formal evidence, external approval and full-size positive control pending|76|AB [C10][C33][C34][C05][C08][C09]|
|K7|policies.paired|hindsight and decision-time raw decomposition|77|AB [C10][C33][C34][C05][C08][C09]|
|Next-A|policies.hypothetical|H synthetic example only, no T1 claim|78|AB [C10][C33][C34][C05][C08][C09]|
|Next-B|policies.matched_s|H synthetic example only, no T1 claim|79|AB [C10][C33][C34][C05][C08][C09]|
|Next-C|none|未做 H, design required|80|— [C10][C33][C34][C05][C08][C09]|
|Next-D|none|未做 H, retraining required|81|— [C10][C33][C34][C05][C08][C09]|
|T1|execute|three original reads then joint. A04 sequence change disclosed|101|AB [C10][C33][C34][C05][C08][C09]|
|T2|none|未做 separate stage|102|— [C10][C33][C34][C05][C08][C09]|
|T3|none|未做 noise stage|103|— [C10][C33][C34][C05][C08][C09]|
|T4|none|未做 curve stage|104|— [C10][C33][C34][C05][C08][C09]|
|R1-1|bind + scoring|menu, per-mode ADE. N1b angles outside T1|9|AB [C10][C33][C34][C05][C08][C09]|
|R1-2|projected.seed|S1-equivalent rows at S5/S6|10|AB [C10][C33][C34][C05][C08][C09]|
|R1-3|execute + private + accepted|typed entry, signed config, keyed scalar and draw handoff|11|AB [C10][C33][C34][C05][C08][C09]|
|R1-4|none|未做 independent noise and curve entries|12|— [C10][C33][C34][C05][C08][C09]|
|R1-5|joint + projected.pair|verified products only. W, pairs, item 11, T, projection|13|AB [C10][C33][C34][C05][C08][C09]|
|R1-6|execute|T1 capability interface only. 未做 actual access records under this dispatch|14|AB [C10][C33][C34][C05][C08][C09]|
|R1-7|execute + r.ratios|registered seed order and sidx|15|AB [C10][C33][C34][C05][C08][C09]|
|K31|bind + scoring + projected.k31_tables|K31 vs legacy conflict. Both physical paths use 31, no rescaling of 14.|116|AB [C10][C33][C34][C05][C08][C09]|

## 3 · 自行修复和复核入口

1. H1 初稿正则也识别了冲突表的 K31 行。保留这项，覆盖表增列该行，accept_r2 只换表名。首次输出和原因均保留。[C20][C21][C22]
2. 第二次 DenseTNT 三颗结束后，再绑定代码未过。诊断显示首次清单漏了延迟导入的 cl474_core 和 cl485_core。main_r3 在预检加载投影核，明确绑定原依赖和两个策略源文件。fixture_r3、accept_r3 改导入和分模型运行，两份新目录重做全部判据。两模型均完成，封包重新核代码及三颗产物摘要。[C05][C06][C07][C08][C09][C23][C24][C25][C26][C28]
3. 查源时曾在 dev35/frozen 下寻找分析模块，实际由 dev35/cl298 提供。策略和投影独立检查一次完成。乙的计划标注修复在其报告内列明。[C12][C14][C28][C29][C30][C31][C32]

下列命令以本目录为工作目录，用未占用的末级目录。H4 建库与读库分进程。已完成的结果在 records，无需为接收重跑。[C06][C07][C15][N01]

```text
python -B -X utf8 candidate/accept_r3.py independent_D DenseTNT
python -B -X utf8 candidate/accept_r3.py independent_N NDPNet
python -B -X utf8 candidate/measure.py independent_bench build
python -B -X utf8 candidate/measure.py independent_bench read
```

4. 首稿与 r2 的第 22 行均因汉字数值未覆盖被标记。r2 补句末文件标签仍未满足数值检查。r3 同一行改为描述未预留、未取值并指向原始行，本节同步记录。两份 REFUSE 回执均保留，判据、结果和代码不变。[C08][C09][N01]

## 4 · 前提与范围

records/scope.jsonl 为本线程本次 CL1114 用户消息至 package.py 取摘要的 read_thread 命令和文件变更记录。records/package.txt 按序号分前提、背景与工具，72 项命令和补丁的破坏性关键词与写入根检查未标记。PowerShell 管道退出码不替代内部 Python 结果，失败以原始输出为准。绑定程序按自身导入开发核与 CL162 源码，运行依赖逐项摘要另见封包。未跟踪第三方库内部系统调用，底单后仅整理交付、核对证据、写文档和检查。策略、投影代理的工具范围另附，乙附独立底单。没有远端命令。没有读取或列出真值、封存件及访问日志。未收件项按输入清单列为待核，未断言现场缺失。[C18][C27][C28][C29][C30][C31][C32][N01]

## 5 · 到第一颗

DenseTNT 尚需正式三库及来源签收、历史特征接通、现场权限实现和预算、K6 全规模演练及放行。按既有清单，在输入已就位且沿用同构库时，估读取线还需两至四人日，分为接线和现场绑定约一至两日、正对照准备与交签约一至两日。MTR 还需正式字段头、08 合并样例、噪声次序、双账本配对、资格与拟合、附录各项及正对照，按适配、拟合联合、演练交签三组估三至六人日。两项均为人力估计，不含等待和服务器运行，缺全规模吞吐和排期，不能给出首颗日期。[C17][C18][C32][C36][N01]

SUPERSEDED-OK accept_r2.py Retained for the second run failure only. Active checker is accept_r3.py.
SUPERSEDED-OK measure.py H4 uses the original unchanged ledger and fixture. No newer measurement supersedes it.


```claims
C01 | sha | T5\cl1114_dispatch_reader_stage_h_main_read_rest_and_mtr\DISPATCH_CL1114_READER_STAGE_H_MAIN_READ_REST_AND_MTR.md | 77f5344c9f938e386d2a2ea9dc39f5229ab8eb5a88682289a7d43a2ff7593845
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\step0.txt | ef4dc70c86c599699dc43ee9ac4b798b076fd7971d89f6a1f4872bdffb408387
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\PLAN_H.md | c42002f5b727dd10f7189bcd301d18a0cb8c2388f34441f9901e1591c0f76c7a
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\CLAIMS_PLAN_H.txt | a1fe227966518866d287939ed809928744deac2d0e6233093197e577b9f8a539
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\candidate\main_r3.py | 6a02f070ca261b45586775913f5e44e12a9c830ce783f8d2a40624506700136c
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\candidate\fixture_r3.py | d1261a0bbe3d49505ec4f6c8a6b8b9440824185666d41d18838cf24327349ce0
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\candidate\accept_r3.py | 10b360ae01edfdf48ca16664a9a6862a1f80d7df0daa2800a73cd0435ee6fc63
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\integration03_DenseTNT.txt | 34a5bd684cf9ac8c1825509b211afae7f9b8255488f2bd12a181cce6e0be0247
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\integration03_NDPNet.txt | 692242c2468440359e0ed8876f6fb276f68a41dd4240d9069b5e58af6f965942
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\COVERAGE_r2.psv | df3a24c43dd9690bf21d883adb7a4e16465d3b737a58ae78be56df7a9bc43e71
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\records\POLICIES_01.txt | 625c2b0011f1d46e37a988a951088da2242afd51a61b927157e18cbc141951f0
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\records\test_01.txt | a78a13037e1c51dc4a37b96b3e8ecee0eddb0e42eee0b167d31b535685ce1577
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\candidate\measure.py | 617c5b3e8b98b68480e9c93ae4ca4a8a2e3dd894aa43e33d6b92a1713aaa87e5
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\build.txt | aa8af9e9cf9e7f06a48f550d39bfc7b25ea8ee1545c011f550e339f8f9987f65
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\measure.txt | 5f1faad05b3387a72f069331c0cf80b08bd09252e99caf2ac45901e339d519ba
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md | f68fbc996d355e2db296010c0e9ad824dd15e9bda9f9a644116af7657f1c9652
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\CLAIMS_INPUTS_H6_NDPNET.txt | f971bcce157716316483480021134f3d20dce1b690c52a6de8efccad91e1e546
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\fix02.txt | ae9a993ddb3829d264903bc46047c4f1b1eb202495bb4ea22c20c179b361bdde
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\integration01.txt | f6dfa0b9a88834f34a668e6529325c4be919fd2b36fdf42cd5dd6c03a353c6d3
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\candidate\accept_r2.py | 7d518f725df09edb6bd811a4ed6ce3a99381432cb52f67931ddc5cc11a1c9351
C23 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\integration02.txt | 1031d8b744fa2bbb54eef85683a2578406dcfa1255abf8ccdc8de6c0fc4cf67b
C24 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\fix03.txt | 5bdf6cefe32156596a59847406d0aa7e4b55c5df04e8f314f412af297a00345f
C25 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\candidate\diagnose.py | 18bace76f710b980c82badc221b4111809dd6a38c23ca391148078f82182b40a
C26 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\diagnose.txt | c41112fa034cbd319b17aec3c66082ef026e51b7a2f55ac1b899d6c715d17186
C27 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\package.py | 5febf16166f76683888e3a2665cc7fa8c775d6e1d12bafabc8089794ed3dadb3
C28 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\package.txt | 1c3a040ec1ad594c28e3e0cb02b16028b238abf11328f079472d3f2dfa6bd424
C29 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\scope.jsonl | 5033d15436bc226912f8f1c4fc248c63f7ee53e4adee7177de77d359c87c5bf0
C30 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\records\TOOL_SCOPE.txt | 606f7ef673a8aba2c16171453efbee14753e985a319da350f1acfb4e18f20d27
C31 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\records\TOOL_SCOPE.txt | bab0d2590f4a62facb7f9bb5b89d9017e2a85befbe26d93c64902feb0125da5f
C32 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md | 4362ca9a7fd56a29bdbd0c2530b8118adf6f6aa3825737b6a823aa9d3d3176ed
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C35 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CANDIDATE_READER_AMENDMENT_K31_r2.md | 31044b773d41c0195765802e5b9b39fcf3b517f753d654223e69e0ff0ea15096
C36 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\REPORT_CL1084_G_r2.md | e9d146ef15cfacd93e444613a77bfca90f99435acca69034536bec78f698475b
C37 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C38 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\ledger.py | 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4
C39 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\PLAN.txt | ff144b339ad4b42bb14cdd51399874ee7ccacfdc186b38cfb408f12161d83bf6
C40 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\PLAN.txt | 10328f2e46eaacc7aa92998ae6bfa31d16b9ddec37d373c5006cad792fa3e78d
C41 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\check_policies.py | 3895bec971bfe938e555e9edea6829085f1840546801ddb161cb112b80bf4fd8
C42 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\check_projection.py | bb522ca536e9667760cc5c43e1e55c56f009cc038544ed8d0857c117a98045a5
N01 | nocode | Scope, planned checks, estimates or limitations.
```
