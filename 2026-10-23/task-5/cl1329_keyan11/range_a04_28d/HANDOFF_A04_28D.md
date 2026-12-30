# 科研（11）A04 共用历史范围与 AN 三格交接 [C01][C02]

Tier 1 - 若把合成核验当成实物认证，会混用资格或错误合表。保留原序、候选、历史和准入四类独立缺口 [C01][C570][C572]。
Action: none

## 0　第零步与结论 [C01][C02][C24][C25]

本轮接收 28D 指定的共用程序、AN 和乙登记。正文及相邻回执摘要、回执登记值和末行 PASS 已核，历史便条及两答和前单 AN 分工已核。按新答仅沿用旧历史定义。未见与审查理由相反的证据。既有 AN 筛选停点照旧，未复跑筛选。原表登记 A04 仍待核证，本单完成本机自造验收，真实范围表仍缺逐格签收和可用的历史入口 [C01][C02][C24][C25][C27][C28][C173][C174][C274][C275][C570][C571][C572]。

## 1　共用程序与验收 [C20][C21][C22][C23][C30]

先写定 method28d.txt，再存两件程序和核对脚本，PLAN_A04_28D.md 列三条预期、逐项反例和脚本字节。事前计划文证通过后，run28d.py 对固定件及两件上游程序核前后摘要，调用 verify28d.py 一次。原始输出 records/run28d.txt 第 18–19 行为绑定及启动，第 39、56、90 行为各块结论，第 109、112 行为子进程及外层实退 0。核前后摘要相符 [C20][C21][C22][C23][C30][C31][C32][C33][C34][C35]。

1. 纯内存接口按模型接原序 Contract、历史 Window 及独立 Menu。只接锚点及此前的时间和掩码，原点为自车锚位置。运动差分用连续有效段弦速，弦速与瞬时速度在曲线运动中有差异。差分不跨无效槽。锚速取原列，缺失不替填。自造未来旁路变化不改表，混存声明、未来时刻和步长不符均拒。直线、匀速圆、角度跨界、缺口、短史及对象锚前消失均符合手算。CL162 反例区分固定原点和两车同步距离 [C20][C21][C23][C35][C60]。
2. 按原排序未截断名单逐窗核对象身份，排除自车。菜单须在该模型该窗下独立提供合法对。完整非空、完整空集、未知分开。不从对象数推资格。自造三格核过预算边界、同计数异资格、早截断与严格近静止。开发域不使用 WOMD 两档预算 [C21][C22][C23][C35][C572]。
3. 分全体、可换、严格近静止和近静止可换。有效与缺失按量独立，用未舍入格点，二维表另带缺失边。开发覆盖按最高百分之一向上取整、同值全纳。合成逐项核对 19、16、30 条，原行索引见扫描件。只对外使用 summary28d.aggregate 的规范汇总字节，未开放文件读取或逐窗导出，错序、身份字段、扩展字段等已按反例拒绝。原域须另证原序、单位、锚相对坐标和资格全集真实性。内存校验不鉴别上游签发者，也不能排除谎报的历史来源 [C20][C21][C22][C23][C35][C49][C570]。

## 2　三格接口与首缺证明 [C25][C26][C29][C60][C61][C62]

原尺子 t2_01.py 第 322–334 行按菜单和臂归约，第 517 行区分读取入口。可复用其字段语义。先前的尺子、速度、响应汇总不能证明本表所需的原序、历史差分、距离、分位、近静止与可换性联合分布。本轮没有打开这些汇总的研究数。三格不得因计数相同或重排后相同而合表 [C25][C26][C61][C62][C274][C570]。

|格及普通依据 [C26]|已有接口 [C60][C61]|真正缺口与接回方 [C01][C62]|
|---|---|---|
|AutoBot WOMD [C61][C62]|原尺子第 147–160 行按 scenario_id 接 window_id，比较 replaceable 与 L_w，核支持总数。四格交接第 57 行另有动作类别和行定位。总数相符不足以确认原序 [C26][C61][C62]|请统筹接原产品出具及接收岗，补逐颗产品成员映射、原写出定义、主键编码和独立有序签收。需原池全名单、截断前数、合法换出换入映射与专用历史接口。当前不读混有误差的臂或动作表 [C01][C62]|
|NDPNet WOMD [C61][C62]|原尺子第 72–84、109–110 行以 slots 去自车、outside 和实际 R 类动作核菜单，附带 S_eligible 才对校。不能把已选槽位数当作原池大小，也不能拿动作金额当资格 [C26][C61]|由原 T1 出具及独立保管接收岗给正式版本、配置、键序、原折和逐颗签收链。按四格交接第 51、53 行的首缺，须另证两组对象覆盖了原排序全集、合法 R 对全列且可独立获准提供历史。旧 T1 接口混合得分，不能直接用于甲。原停点不解 [C01][C62][C274]|
|AutoBot nuPlan 开发 [C60]|CL162 第 28–31 行给 21 格、锚 20、步长十分之一秒，朝向正弦余弦列 33、34。第 86–91、108–123 行按有效位取平面米坐标到固定原点的最后和最小距离。第 391–396 行列出 window_id、vehicle_day、recording_id、N_w、L_w 和 ego_speed_t0_mps [C26][C60]|请统筹接回原开发资格登记与出具岗，确认开发域有序全集、车日记录、原历史来源、锚速和完整合法菜单。第 207–219 行特征入口只接有替换且槽位齐的窗，不可代替全体。索引预算标记不能单独证明合法对。未借用其他域 [C01][C26][C60][C572]|

两格 WOMD 还分别缺历史专用投影的实际长度、时间戳及帧率、有效位与缺帧规则、锚点和自车标识、锚速原字段及换算、航向符号与坐标系、未截断对象历史和资格来源的同窗签收。合成半秒网格只服务手算。nuPlan 开发须确认原历史掩码及对象关联，原索引锚速与第 98–103、203 行的末两有效点特征不可互换。第 137–141 行的锚有效距离也不能取代第 108–123 行的末有效定义。未获准件保持缺证，待原域分别核齐后由统筹衔接 [C01][C20][C26][C60][C61][C62]。

## 3　乙随单登记 [C36][C37][C38]

CONDITIONAL_REGISTER_28D.md 已登记四格、四世界和原两组的四项同次诊断。28C 只作计算接点。须重接原正式先验、当次示范、排折和完整底。禁止人工对称缓存、固定规模、正分母强断言。甲不正只让恢复比无定义，猜 0 均方误差为 0 只让模仿降幅无定义。无另批原域手续继续待排，MTR 独立。未为乙另造样、训练、重抽或启动模拟 [C01][C36][C37][C38][C572]。

## 4　前提底单和破坏性扫描 [C39][C40][C41][C48][C49]

按本会话 28D 可见命令和实际执行模板转录为 records/commands28d.txt。首版自用扫描将首行英文范围说明中的 SSH 一词误当作命令，原件 records/audit28d.txt 第 62 行退出前保留该项。只读原字节诊断见 records/raw28d.txt。命中的是名词，不曾调用该命令。按纪律 E 先记原因，再另存分类修订版，原词匹配、转录、范围、比较项和预期不变。完整差异 records/audit28d_e1.diff。只再扫一次，同一词项带原文保留在 records/audit28d_e1.txt，按说明语归类，实际命令候选为空。修订扫描实退 0。合成验收和乙均未重跑 [C39][C40][C41][C42][C43][C44][C45][C46][C47][C48][C49][C1800]。

底单逐文件按本稿 0、1、2、3 节标记前提，另列工具和背景。手工补记第 4 节工具 raw28d.py、patch28d.py、audit28d_e1.py 及各自原输出、原因和差异。原字节诊断不写原件，制稿独占创建新稿和差异。最后新增本稿、相邻文证与 records/gate_handoff28d.txt。未覆盖解释器、库内部、动态调用、未显示的会话记录和原 v6 内部动作。无站端观察、无需补取的合成前件。原域需补证明见第二、三节 [C32][C39][C42][C43][C44][C45][C46][C47][C48][C49]。

SUPERSEDED-OK audit28d.py 仅保留首错与修订对照 [C40][C48]。
SUPERSEDED-OK audit28d.txt 仅为首错原记录，正式扫描另列 [C41][C49]。
SUPERSEDED-OK AUX_REGISTER_20261228_r3.md 仅作本单指定历史状态和旧停点依据 [C274][C275]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C20 | sha | T5\cl1329_keyan11\range_a04_28d\method28d.txt | dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e
C21 | sha | T5\cl1329_keyan11\range_a04_28d\history28d.py | 03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04
C22 | sha | T5\cl1329_keyan11\range_a04_28d\summary28d.py | 06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59
C23 | sha | T5\cl1329_keyan11\range_a04_28d\verify28d.py | 357c703ffa2ec8ac4247c4313c613bbb7172231ee5ccb8c30646c1a36a66f0b1
C24 | sha | T5\cl1329_keyan11\range_a04_28d\records\start28d.txt | 972fd621719b459c45970aca6775fa9a21b5ae9b1cec587e5956ea928c5ff028
C25 | sha | T5\cl1329_keyan11\range_a04_28d\records\scope28d.txt | d72950ed3cb02aefdf9fa1dd41ecb71327387b5ae54561ec254b1489629f4c00
C26 | sha | T5\cl1329_keyan11\range_a04_28d\records\sources28d.txt | 0ade2de07f75ad0b44abecb40e44f2cfda689a52a2873b719419d501638f17a7
C27 | sha | T5\cl1329_keyan11\range_a04_28d\start28d.py | 87a32f94b08394e3752e19186a864f6ffd4b7cd392eeb0fc67e0b484f463e606
C28 | sha | T5\cl1329_keyan11\range_a04_28d\scope28d.py | 278f45e6367423c7c756bd168992030e3d7945cef2f59575e10eac28b721ee67
C29 | sha | T5\cl1329_keyan11\range_a04_28d\sources28d.py | 73e70e44cbcb3c31295064e97c296fbd4b1baf3d66f214c6d8259f6d9e2a0636
C570 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C571 | sha | T5\cl_mainline_range_table_20261224\CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt | dc63a752b72a89f0ca8b952ba2ab0a2ce7d8ddd7f3c1b76fe5dc7c01720eef67
C572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C30 | sha | T5\cl1329_keyan11\range_a04_28d\PLAN_A04_28D.md | a59861b6c0dc74882764f3611bf553c7ff5bcd73a7c9ea081907d9815877fdc5
C31 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_PLAN_A04_28D.txt | e959a50b47e667ac690195b94213aa5603cfe8ddb3f0cc15f1b846a4068df6fd
C32 | sha | T5\cl1329_keyan11\range_a04_28d\gate28d.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C33 | sha | T5\cl1329_keyan11\range_a04_28d\records\gate_plan28d.txt | 245f82ee5caad5c83fab5eaaa6102c22488455e49b79173a28c872eec4758ccc
C34 | sha | T5\cl1329_keyan11\range_a04_28d\run28d.py | 3316b1192aeb3f8693c61e42c3c001752c131f23ad308eb74f375a215d3f88f5
C35 | sha | T5\cl1329_keyan11\range_a04_28d\records\run28d.txt | 3c96d65f6c222d3858d4cb42ed96f6cf00ec53fc95bb6e9823e1efa79872c48a
C36 | sha | T5\cl1329_keyan11\range_a04_28d\CONDITIONAL_REGISTER_28D.md | 2af617c23992da218ebb11344f02f732b862c0cfe79ef5964b4b4f8306e8f819
C37 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_CONDITIONAL_REGISTER_28D.txt | b32b2efa9f7203ae065772d4def73a5f6adb2625ba133ffc0171b35fbeb90eeb
C38 | sha | T5\cl1329_keyan11\range_a04_28d\records\gate_reg28d.txt | bbfff0272df57ee8da6e5836a6eab2dbf32c6e715a349775d9d00b552aab0ae8
C39 | sha | T5\cl1329_keyan11\range_a04_28d\records\commands28d.txt | bdd464e89ba38dd1e9b78513df1e64700f38596ffce0fb76195c2253e898367a
C40 | sha | T5\cl1329_keyan11\range_a04_28d\audit28d.py | 6fd046b16dbe2ff232f723eb3ef900c225119083c9488a11df9cdd07bd22c4e6
C41 | sha | T5\cl1329_keyan11\range_a04_28d\records\audit28d.txt | fbab442089848ce458a9a3264b0e3d138dd6c59ed3665e810118c96e588b5af3
C42 | sha | T5\cl1329_keyan11\range_a04_28d\raw28d.py | de0838b443ede59130dbb2c59305de16d2596882b251f2170fe3b31c7c54a26f
C43 | sha | T5\cl1329_keyan11\range_a04_28d\records\raw28d.txt | 6593e1647a5b0bf10fc214ade439064c760361d451e8e3cd397244f4c053bad2
C44 | sha | T5\cl1329_keyan11\range_a04_28d\records\reason28d.txt | 75706eec2500792d7121e978976dfd152e9ae54d80e3ea5f3fd44faf8f4d9b9a
C45 | sha | T5\cl1329_keyan11\range_a04_28d\patch28d.py | c41de0ce033aa9ad4869391a11e17e11660b3f2b0756a8843b405952de6e1c7f
C46 | sha | T5\cl1329_keyan11\range_a04_28d\records\patch28d.txt | 23d64f002585726626bff03478a1f9d35696fc6b6b9749c4faedaa664d38cc93
C47 | sha | T5\cl1329_keyan11\range_a04_28d\records\audit28d_e1.diff | 38874dacfef10227529bca6f7813dda80669362632e1a98083533dd3c328f6b1
C48 | sha | T5\cl1329_keyan11\range_a04_28d\audit28d_e1.py | bad118dff0333ad19745bb43b767f75915c682403e7ecb9cd4bb108f663a1582
C49 | sha | T5\cl1329_keyan11\range_a04_28d\records\audit28d_e1.txt | e5cb330c1c12db9f7010561e14641904144098bb3b682b93b31d4773b6dfaa48
C173 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md | 1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba
C174 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_AUX_FOUR_PC_EVIDENCE_20261228.txt | 511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c
C274 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001
C275 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_REGISTER_20261228_r3.txt | e7868b1bd9464116ce487c827ac6ca1779ffe16f875383aa990ca2b1c567928c
C60 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C61 | sha | T5\cl1329_keyan11\ruler_1225\t2_01.py | 003ff1d2220dc8cdf1d991cf58d08220a45e1e7c9e78ab133244d7fb6cced5fc
C62 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358
```
