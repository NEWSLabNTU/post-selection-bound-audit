# 28F　表二共同可换窗总体独立交接 [C701][C734]

Tier 1 - 键错位、平均菜单条数或误除上界会改变配对比较。用受托原序与完整菜单、独立枚举和同一场景抽号核回 [C47][C49][C50][C53]。
Action: none

## 0　结论与边界 [C27][C40][C41][C42][C43]

第 07 版两技能、v4、派发正文、回执摘要及填时后绑定、末行 PASS、原答和两批文证已核。旧入口确实联取四格且旧表 E 除 H。按本次授权改为三格、按本格 E 归一，未见相反的授权证据。限本机合成，总体已可交共用计算程序。原域读入、完整动作映射与同批身份仍有前件。总体不需要对象分档、速度、臂的选中行或出手位 [C701][C702][C730][C731][C734][C735][C736][C737][C738][C1800]。

## 1　程序与差异 [C47][C730][C734]

表二交 table2.py 的 overall(ref,batches,M,pin)。它只接同一原域已核内存，返回汇总字节。Reference 来自独立原序、折、逐颗过门、实际资格、逐格完整有序合法替换对和三格共同键。拟由各原岗在域内提供与签收件相符的投影。每格按原三颗顺序给 Seed，每颗 Row 对场景键、折、资格、全部合法对、原生误差 E 与按对排列的 R 误差，均为毫米。空合法集仅表示确认不可换，未知不作空集。首颗 NDPNet 保持原序，其他逐键双射。全序每窗三格资格取交，旧交集数不作新数。明确未过门的颗允许无评分，不能据缺评分推断未过门 [C47][C730][C731][C739]。

- 复用 C730 第 168–179 行纯函数，逐字核在 C53 第 17 行。先在每颗每窗取 E 减各替换误差。H 允许不换，抽 1、3、7、15 条的期望保留非正条目，不换不占预算。逐对逐窗各抽两边真实合法条数之小者。两侧各在自己的菜单取优，无需两方动作取交。短边等于 H，等长两边均为 H。既有 C17 第 333–340 行先均动作误差的另一问题不沿用。本单先逐颗择优再均过门颗 [C17][C47][C730][C734]。
- 返回各模型的 E、H、四档抽数，六个有向对的左减右及等量两侧与差。每对另列左短、等长、左长的窗数。E 是原生误差，E/E 只作分母参照。其余分量正值表示改善。fraction_E 是未乘百的比，各自聚合再除本格 E。旧表 E 第 139 行的 H 分母和旧归约后的数均不能补新量 [C47][C735]。
- M 为同序场景位置矩阵。全序保留每次抽的重复项，仅在计算时套共同窗。每抽先重算均值及比值，再作配对差，带取 2.5% 和 97.5% 线性分位。空支持只缺对应统计，分母非正只缺比例。任一抽缺失不删抽，明确列 invalid_draws 并留空该带。总体与分档可在同一受托进程复用 _prepare 的私有归约，绝不导出其中间量 [C47][C216][C730][C735]。

## 2　验收及原输出 [C48][C49][C50][C51][C52][C53]

计划先核文证，入口 run2.py 绑定前后摘要。只用新造五窗、三格三颗、五抽。records/run2.txt 第 19–35 行核 144 个模型字段和 450 个配对字段、键折门、菜单及额外字段。第 36–56 行核等量、非正条目、六种长菜单预算。第 57–64 行核分母、配对带、空抽和零 E。三项均通过，核对子程序及入口实退 0。反例中错误交接字节须拒收，数值正确性另以有理数穷举并逐项对照。仅验纯计算和小抽号入口，未跑真实抽表或受托读取 [C47][C48][C49][C50][C51][C52][C53][C57]。

## 3　原域最短接法与缺证 [C17][C216][C730][C734][C739]

后续由统筹对接各格出具和独立接收岗。以下是已定位的读取定义和待核件，无一项代表本轮已打开原物。科研（11）作原统计接收岗，限三格事后汇总，无实物签收权限扩展 [C44][C45][C701][C734]。

|原岗 [C701]|最短接点 [C730]|须补的原证 [C739]|
|---|---|---|
|AutoBot 产品岗 [C614]|C730 第 350–408 行。聚合过门、臂表键及折和 replaceable 对窗表 L_w，原存储按键与 offsets 定原生首项和类别 2 的有序评分，核 H_top1 [C730]|产品成员映射、轴与原身份的已存等价证明须能独立定位每个合法 R 的物理对和偏移。只留长度、H、抽样均值或一个被选行均不足。若无等价件保留硬缺口，三颗原动作身份表不得再开 [C17][C614][C737][C739]|
|NDPNet T1 原岗及独立收件岗 [C614]|C730 第 261–333 行。逐颗门、抽号摘要、场景键、index、fold，原生首项和 S0、D、R、O 中完整 R 块。由 slots 去自车及 outside 按原槽外循环配对，不需读取臂选择 [C730]|缺原正式版本、配置、逐颗产品签收、独立原键序与折源及原处理后评分投影。不得为此开混存件，未证接口不接 [C614][C739]|
|Wayformer 原约简及接收岗 [C590]|C730 第 451–493 行。过门、b7 键与候选数、分数 J 的原生项及按同版 wf_expected 取得的 R 子序，核原生项与 H [C730]|原提交至逐颗约简绑定、物理动作键序与 J 的同版映射、原折与交接资格待证。严格沿条件四，表二不需要其速度 [C590][C737][C739]|

抽号由原统计岗用独立签收的 NDPNet 首颗全序接原折函数、C730 第 875–880 行的矩阵和三颗登记摘要。C735 第 49 行与其 C380 绑定原表，C216 第 51–82 行为已交本机抽号、摘要编码和归约参照。本件核输入矩阵的小端整数摘要、三颗同号和 20000 行原序抽号，原域须先独核与原版产生器及摘要编码一致。原批摘要与本地候选口径未在实件上互证。不能用新抽表替换，不能在子集重建 [C17][C47][C216][C730][C735]。

原域最小工程前件是独立受托投影入口，先于导入和读入按确切产品与代码清单收紧旧守卫，不用旧 run 或旧广域白名单。表二总体不放行 formal_v1 下任何项目，不接旧流、预测、标签、混存或未准格。汇总由原统计保管岗在原域按原保护级独占写入并核回，行政只回同号、完整状态、守卫与真退，无逐窗、身份或受限指纹。实际入口、清单、独占号、交接出口和执行令尚待统筹核 [C47][C701][C730][C734][C737]。

预算按原序长度 n，抽号数组自身为 20000 × n × 8 字节，归约每段最多 128 抽。另计九份输入、实际菜单及峰值副本、解释器、输出和余量，原岗据实核内存、磁盘、时限和并行占用。无实测时不承诺容量或时长。任一断流、原证冲突、写入或核回失败保全原号与首次输出，不补读不重发，不将半件作成功。旧授权及本机文证不产生发站资格 [C47][C701][C730][C1800]。

## 前提与命令扫描 [C55][C56][C57]

records/calls2.json 据本轮 Codex 可见调用按原模板与实际参数转录。records/audit2.txt 为扫描原件，含前提及节号、背景、工具、外调点与未覆盖范围。手工补工具 audit2.py、自身输出、本文、相邻文证和 records/gate_t2.txt。未扫描系统、绑定程序内部或其他会话。无服务器命令。本机手例无缺件，原域缺证仅按上节列出。另表不影响本件独立交接 [C40][C41][C42][C43][C44][C45][C46][C55][C56][C57]。

```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md | 4d069a5968a7f58de35e1a18e2ab23591366c299b9ca9fceac78a2e455330bb3
C702 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.txt | 14eb84908ab5e3e63e2369c026f2e23fbdef8b3ae21fe254de55abadef12c05f
C730 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C731 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C734 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_28f.json | 947183d2919a669331708eecce794cccff6ec1ef452a0b7126c624422a431f5b
C735 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C736 | sha | T5\cl1329_keyan11\b2_1226\deliv\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt | 7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f
C737 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C738 | sha | T5\cl1329_keyan11\b2_1226\deliv3\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt | ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3
C739 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358
C17 | sha | T5\cl1329_keyan11\b2_1226\b2_sec2_01.py | 91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4
C216 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C13152 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\columns.py | c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C590 | sha | T5\cl1328_wf_origin\range_a04_28d\HANDOFF_A04_WF_WOMD_28D.md | 936bec2dae11808920258032e6c9b79752d3ead1351031a1225450bee7c1490d
C614 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C40 | sha | T5\cl1329_keyan11\four_tables_28f\start_f.py | 6769c1cd1bca153518106f8fd1debf492d27cc137dc502237c493210bd468a9e
C41 | sha | T5\cl1329_keyan11\four_tables_28f\records\start_f.txt | 886eed552eb337c2dfc7fc3c8a1257d41c19c25a2148ae659ff4089c691c1d26
C42 | sha | T5\cl1329_keyan11\four_tables_28f\sources_f.py | 7c861c18d4beebea9af513977689e5bbe20e249f6adcaef25f9406487bd0741b
C43 | sha | T5\cl1329_keyan11\four_tables_28f\records\sources_f.txt | 9149f2ae6b49ea955b3022371ad26a64497d5330e7fcb04ac9a529db711cacb1
C44 | sha | T5\cl1329_keyan11\four_tables_28f\bind_f.py | 64a8be6be435cb97c9598f1333320e19c5f462fde7f85bc30d0ae93ee15ec050
C45 | sha | T5\cl1329_keyan11\four_tables_28f\records\bind_f.txt | 730c158f4af57711af6637b33d3ef82c7f3ebb911b04f20acb20fe856639b6c3
C46 | sha | T5\cl1329_keyan11\four_tables_28f\gate_f.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C47 | sha | T5\cl1329_keyan11\four_tables_28f\table2.py | 347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30
C48 | sha | T5\cl1329_keyan11\four_tables_28f\hand2.py | 6000036a4ece258ebb8f8650d0b15f5a80afa5581ccb36e620655d9ff177a2b0
C49 | sha | T5\cl1329_keyan11\four_tables_28f\check2.py | f3f82df49db029716b4a491d8947fcc82ac43982bfb0c8cd750c19aa314f2420
C50 | sha | T5\cl1329_keyan11\four_tables_28f\PLAN_T2_28F.md | 5f294080739ab67db7b8ccbbe019dc6e93b3c1029682293c2b334374a2159a03
C51 | sha | T5\cl1329_keyan11\four_tables_28f\CLAIMS_PLAN_T2_28F.txt | b47420469af6a01f4ca6ca11ff7223b38d251badf0ea7a8e241332e494d8917d
C52 | sha | T5\cl1329_keyan11\four_tables_28f\records\gate_plan2.txt | 26820166f4de02972b81f713a3c42f3035ca8aed92524badc918aa51d52abe5b
C53 | sha | T5\cl1329_keyan11\four_tables_28f\run2.py | e404945aaeb4840d3458d9d6c6a00326c715e8c329b10bb75447f33c77302e7c
C54 | sha | T5\cl1329_keyan11\four_tables_28f\records\run2.txt | 0146413c96cd9b116c0bee281bc73af06d99a5cd3c4124db61938cf621aa1b91
C55 | sha | T5\cl1329_keyan11\four_tables_28f\records\calls2.json | 23cb17508916cf2e24278210fc6a92a63b1983961808ce1cd7fa3c198c30b71f
C56 | sha | T5\cl1329_keyan11\four_tables_28f\audit2.py | ed3544cf76e08389b7740d5c92bc81ab8b4f095af6a8b22f2efe1558b0e8e303
C57 | sha | T5\cl1329_keyan11\four_tables_28f\records\audit2.txt | 1bd6656273311f582f663bcc33c84d1438719dc9f323ace0db6d047559c8ac46
```
