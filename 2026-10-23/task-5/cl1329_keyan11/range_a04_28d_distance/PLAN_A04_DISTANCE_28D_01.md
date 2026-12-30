# A04 续单 01　两项距离增量事前验收计划 [C01][C02]

Tier 1 - 若回填消失对象或共用分母会扭曲有效覆盖。保存同一造例、原输出和差异，首错按纪律留证 [C01][C1800]。
Action: none

## 第 0 步及变动范围 [C01][C41][C43]

本单及前单原令、相邻文证、前次交接与回执的正文登记值和末行 PASS 已核。本次主线答复与上次做法的差别已有续单明文处理，未见审查理由与原证矛盾。旧手例、旧日志和真实数据不打开。上次合成证据仅据交接分列，乙不变 [C01][C02][C40][C41][C42][C43][C574][C575][C600][C614][C615][C628]。

仅在本机另存两件。history_d1.py 取代原 WOMD 距离两列的算法，summary_d1.py 指向新分支并把两项定义、单位 m、不可直接跨集比较写入汇总。nuPlan 开发仍对各对象按末有效和所有有效位置取到固定原点的距离再跨对象取小。WOMD 锚时必须双方同帧有效，历史最近含锚时。保留原输入有效性检查和其他全部定义。完整差异见 records/distance_d1.diff [C01][C43][C44][C45][C46][C570][C576][C585][C602][C603][C628]。

## 全新手算依据 [C47][C48]

只用 cases_d1.py 的内存样本。为能用同例核开发分支，构造 21 槽，前 17 槽无效，末四槽自车横坐标依次 −12、缺、−6、0，纵坐标 0。以下省略的纵坐标均为 0。每行给本分支独立手算的末距和历史最近距，单位米。不同定义只核各自预期，不作跨数据集比较 [C47][C48][C576][C628]。

|造例 [C47]|对象历史尾部 [C47]|WOMD 手算 [C48][C628]|开发定义手算 [C48][C576]|
|---|---|---|---|
|A [C47]|−9、0、−5、缺|缺、1|5、0|
|B [C47]|A 加仅锚时有效的另一对象 12|12、1|5、0|
|C [C47]|仅自车缺帧时有对象 0|缺、缺|0、0|
|D [C47]|−6、缺、(−6,8)、(3,4)|5、5|5、5|
|E [C47]|无对象|缺、缺|缺、缺|
|F [C47]|(−6,8)、缺、缺、(0,20)|20、10|20、10|

WOMD 末距有效排序为 5、12、20，历史最近距为 1、1、5、10。每项缺失都保留在总覆盖，各自有效窗才进分位和占比。近静止子集只有 C、E，两个分母均空。可换子集只含 B。其他组及对象资格完全沿原程序。手算连续值沿绝对容差 1e−9，覆盖、计数、允许变动以外的规范字节精确比较 [C47][C48][C572][C585][C600][C628]。

## 原两条性质 [C01][C48]

两个检查都用同目录 verify_d1.py，路径和完整摘要见 [C48]。固定一个样本，分别套五个 WOMD 及三个 nuPlan 开发模型标识，只核通用纯计算。实物资格、数据适配、五格和三格实际支持均不在本验收范围 [C01][C47][C48][C574]。

|性质及依据 [C01][C628]|正例和预期 [C47][C48]|单错反例须拒 [C48]|
|---|---|---|
|1 几何与定义 [C45][C46][C48][C576][C628]|每种标识逐项核六组手算，定义、单位和跨集禁比标志精确符合|只把 A 锚距填 5，或只漏 B 的 12，或只把 C 的历史距填 0，或只把 D 历史距改为不含锚时的 6 [C48]|
|2 覆盖、分母与差异 [C46][C48][C602][C603][C628]|总覆盖 6，末距有效 3、历史有效 4。不超过 2、5、10、20 米的计数各为 (0,1,1,3)、(2,3,4,4)。核两套九个分位、占比、无定义与可换子集。核新旧输入同字节，去新增定义后只准 WOMD 指定两列变化，开发集完整旧汇总逐字节一致|只把一格末距的占比改除 4，或历史改除 3，或空分位补 0，或改一个速度有效数，或改一个开发集末距有效数 [C48]|

## 前提与扫描 [C41][C43][C49][C1800]

原方法与上单源码为前提，前次交接为历史证据，v6 和纪律为工具。仅使用新目录和 records，扫描、前提底单及未覆盖范围随本单交接。没有现场调用 [C41][C43][C49][C614][C1800]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_DISTANCE_28D_01.md | bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt | 8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317
C40 | sha | T5\cl1329_keyan11\range_a04_28d_distance\start_d1.py | 4ec022ff1146400cb35251fa83cabb4d64486ccc086cc1e18c37f22acd5179f7
C41 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\start_d1.txt | eb23271b1ca8dc9f9a769391d6926f599613483ffb776b79fb898039957ca4fd
C42 | sha | T5\cl1329_keyan11\range_a04_28d_distance\derive_d1.py | 89508478afba6c64756df940733795fc39ba47a311c995e01e94bc9729c32c63
C43 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\derive_d1.txt | 8b0de59d7cacf3fdffa997f16564dfdae2723d44336821fc409f79b6337579bc
C44 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\distance_d1.diff | 2488bcca40738d7baa243294866d7e89f857bba1ec072ae1adc25b66899e9bd2
C45 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C46 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C47 | sha | T5\cl1329_keyan11\range_a04_28d_distance\cases_d1.py | c3cc53b9716df7a857d7a8a8837573fda1d7af5d5d76fef802e3a5a8382f9d16
C48 | sha | T5\cl1329_keyan11\range_a04_28d_distance\verify_d1.py | 1daaf491c0d384ad4febf797996c1cce3502e872726f4f304e1f0a0dc32cf971
C49 | sha | T5\cl1329_keyan11\range_a04_28d_distance\gate_d1.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C570 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C574 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C575 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C576 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C585 | sha | T5\cl1329_keyan11\range_a04_28d\method28d.txt | dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e
C600 | sha | T5\cl1329_keyan11\range_a04_28d\PLAN_A04_28D.md | a59861b6c0dc74882764f3611bf553c7ff5bcd73a7c9ea081907d9815877fdc5
C602 | sha | T5\cl1329_keyan11\range_a04_28d\history28d.py | 03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04
C603 | sha | T5\cl1329_keyan11\range_a04_28d\summary28d.py | 06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59
C614 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C615 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_HANDOFF_A04_28D.txt | 42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693
C628 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/distance_question_reply_28d.json | a3b352a7857272eab940dbd6fcff495e54d83d3702fa54451ca90580829bf799
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
