# 28H　B3 七行普通源码对照 [C1500][C1501]

Tier 1 - 若把输出分支当成实物签收，会错判缺项。只定位已写的接口与差集 [C1500][C1502]。
Action: none

## 1　第零步和核对范围 [C1500][C1501][C1506][C1507]

本令及相邻回执填时后摘要、绑定、末行 PASS 相符。原登记仅核摘要。总表第 29 行按编号单取七条，普通程序仅静读。未见与派单理由冲突的原证。无程序性质试验，未调用或导入被审件，未查上游、旧表、实物或其他保管岗。七项独立，不改旧停点 [C1500][C1502][C1504][C1505][C1507][C1509][C1511][C1518]。

## 2　七行差集 [C1502][C1504][C1511][C1513]

行号均指 b2_item4b_01.py。run 第 864–905 行对齐原键，按通过的颗在窗内等权。第 887–890、1161–1175 行用 addcol 在掩码外放空，同一 M 交 draw_means，pt 取组内非空均值，band 取对应列的带。外部函数内部、实际抽号、落盘及签收本次均未核 [C1502][C1511][C1513]。

|编号 [C1504]|已有输入与函数 [C1502]|源码写出的汇总类型 [C1511]|仍缺的最小证明 [C1500][C1504]|
|---|---|---|---|
|A09 供体|run 1114–1133 在 NDPNet 核档后用分层、行序、速度、原窗序与可换位调用 first_donor，按供体索引查两边 nR。878–881 的 build_matrix 是另一路重抽 [C1502]|I4B_MENU 给有无供体、两边动作数均值和异数窗数。1196–1198 的 S 减供体臂为差带 [C1511]|缺拟合时逐窗供体序号与双菜单对应签收。1134–1136 明列 AutoBot 未复原原日序，Wayformer 速度停。安慰剂抽号、重抽矩阵和菜单长度均不证供窗 [C1502][C1511]|
|A10 五臂|103 的 PARAM_ARMS 为 S、CG、C、N6、Sdonor。ab_cell 364–367 接 per_fold。utilities 512–528 按 TEN 取 chosen 的 U 或 inner_U，pick_by_util 531–537 又限 CAND [C1502][C1513]|run 947–989 写逐颗逐折标量参数、可用效用和强臂选择、出手计数、表头或键名。TEN 不含 S 和 Sdonor，不能据此断言五臂效用齐 [C1511][C1513]|static_names 653–683、1068–1075 只定位速度列前缀。缺各格实际拟合列序、宽度与版本，门前分数及预测幅度写端，逐臂效用与参数签收 [C1502][C1511]|
|A11 两类上界|window_stats 193–200 取原生误差减替换误差的最大正部 H。t1_cell 315–328、ab_cell 399–408、wf_cell 490–493 各接本菜单。B 为校准基线 [C1502]|run 1006–1007、1180–1188、1201–1203 给全窗和本格可换窗的 H、臂总量及 C、CG 减原生 H 的合并点带 [C1511]|臂减 H 或总量减 B 不证明校准菜单上界。缺校准口径下逐候选定义和两种上界逐颗、合并各自点带签收 [C1500][C1511]|
|A24 锁首步|rand_m 168–179、window_stats 201–209 按全替换菜单均匀无放回取子集，允许不动。MS 第 105 行含七席 [C1502][C1513]|1204–1207 的 I4_RAND 给随机上界、相对 H 及带，rm7 没有锁首席 [C1511]|缺同窗最大位移首步、原同分序、贪心七席、去首后的余池及随机六席的配对依据 [C1504][C1511]|
|A25 单 S 与双开|run 935–941 逐颗按 N6 出手选 W4，否则选 W1。997–998、1021–1023 先作组合减 S 和组合减 N6 [C1502]|1229–1237 的 I4B_FALLBACK_PAIR 中，组合减 N6 是 N6 关时的 W1，只有全窗同键、同臂、同掩码、同号向、同分母、同抽才可候选复用 B_S [C1511]|组合减 S 未限定 S 也开。缺双开真门与 D_I 同抽直接差带，不能减两条带的端点 [C1500][C1504][C1511]|
|A26 旧 H 两组|run 882、1034–1039 以原模型集合的共同可换和 AutoBot 自有可换扣共同分组。1148–1155 仅比较其余组与三层集合 [C1502]|1238–1242 的 I4_ABSPLIT 按各组自身分母写 H、W4、W2、W1 点带，共用抽号。W2 为 S 减 N6 [C1511]|缺旧两组掩码签收、每抽组内有效分母、三臂各组所缺对比及同抽组间差。28G 共同资格不能顶替旧组 [C1504][C1511]|
|A27 替换数三层|window_stats 199 的 nR 是替换条数。terciles 726–729 在本格可换窗取三分位切点，严格大于才升层。1040–1048 校回加权均值 [C1502]|1243–1249 的 I4_TERCILE 仅列 H、W4、W2、W1、sact 的层内点带。全体或速度层 S 减 CG 不属此层 [C1511]|缺本层 S 减 CG 配对点带、N6 与 CG 分层真出手依据及大层减小层四项同抽差。对象数和速度不能代 nR [C1504][C1511]|

**真门与代理。** 逐颗通过位只管纳入。NDPNet 的 S 用记录位，N6 有完整记录才用，否则取非零增量。AutoBot 的 S 用动作行，N6 用非零增量。Wayformer 二者均用非零增量。代理不能识别出手但增量为零。见 301–308、343–346、390–395、420–422、501–505、895–901 行 [C1502][C1511]。

## 3　前提和破坏性命令扫描 [C1505][C1515][C1516][C1517][C1518]

原调度七行与源码为第 2 节前提。初索引遇交叉编号截短，完整范围取 records/map_b3.txt 中七条 scope。函数及常量另见 records/definitions_b3.txt，源码注释不作读数依据。Codex 本回合底单 records/session_b3.json 和逐项分类、原样扫描 records/audit_b3.txt 覆盖取页前 19 条命令、7 项文件变更，未命中破坏或直连。快照后手补分页后核、底单保存、扫描、短表、gate_h.py 及第六版文证工具、相邻回执和 records/gate_b3.txt。无现场读数或缺交的服务器记录 [C1508][C1509][C1510][C1511][C1512][C1513][C1514][C1515][C1516][C1517][C1518]。
SUPERSEDED-OK AUX_BOARD_20261228_r10.html 只用本单点名的七行作为静核范围 [C1500][C1504]。

```claims
C1500 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_B3_STATIC_28H.md | 5e2f7c49c250c1de560e44aaf5b3c297e38f6ab119ad03e817eb65d502ddec8d
C1501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_B3_STATIC_28H.txt | b5af5ba9de539a6f6c5311ebf8b7e0862e11953c160136afa345ee1d989068ef
C1502 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1504 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r10.html | 8983347b742589d4fb9d4f8861f4a0d3115f4c12239586dc64501379b175b565
C1505 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1506 | sha | T5\cl1329_keyan11\aux_b3_map_28h\zero_b3.py | e5542443ec9ef41a3a5df63ce986751aea6c1b6dab8fe0887820ad68ce29bae3
C1507 | sha | T5\cl1329_keyan11\aux_b3_map_28h\records\zero_b3.txt | 8169d001709540af7376c24b1184eefac39d3b4925837d51517c8d11adf3f0b3
C1508 | sha | T5\cl1329_keyan11\aux_b3_map_28h\index_b3.py | 98feee7476da8b23cb422f4f47716c251363acef65e13f603615d8ed05d552ee
C1509 | sha | T5\cl1329_keyan11\aux_b3_map_28h\records\index_b3.txt | 582375064ab49151d8ec16afbb3af4ca902350f830e4bbfda09b4059b0d68e97
C1510 | sha | T5\cl1329_keyan11\aux_b3_map_28h\map_b3.py | d94b35bc6c75de6945af1be9c241adbcc4021bbbc3629224cee5e63169cd874a
C1511 | sha | T5\cl1329_keyan11\aux_b3_map_28h\records\map_b3.txt | 0edd3ce045c53545d63db3ef7d606d2da224b094945fab6a25c827a6f25db50d
C1512 | sha | T5\cl1329_keyan11\aux_b3_map_28h\definitions_b3.py | 0fe3be290ec5d4ca2474b67dfd026b5b9ace1f5c606f94573ac64c5b5d2a8104
C1513 | sha | T5\cl1329_keyan11\aux_b3_map_28h\records\definitions_b3.txt | a8d1db0df38873240bfdee08fd9498e457354601ad7ade0fb11daf2de40774c7
C1514 | sha | T5\cl1329_keyan11\aux_b3_map_28h\gate_h.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C1515 | sha | T5\cl1329_keyan11\aux_b3_map_28h\pages_b3.js | c235caef75334f9ffbf73f6960c38a8925b776c1f5956918c766b184141e32ce
C1516 | sha | T5\cl1329_keyan11\aux_b3_map_28h\records\session_b3.json | da2ce8bdbe21e9f19fbf8b459c3bf501b005d845e9e216d99532c1dd7f2c08e6
C1517 | sha | T5\cl1329_keyan11\aux_b3_map_28h\audit_b3.py | 8f52556dde600102a5ef29602069b257e2b0e83ba6c5cf7b004fa3e0bbd03cb1
C1518 | sha | T5\cl1329_keyan11\aux_b3_map_28h\records\audit_b3.txt | 794ae2201ba427b7f0d693f2781c1c5f591fd290c25de6a958326722811a045b
```
