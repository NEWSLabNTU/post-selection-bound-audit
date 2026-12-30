# 28E　甲　对象数与锚速交叉计数事前验收计划 [C680][C681]

Tier 1 - 若用预算代替资格或把父档重复计入总数，会误报覆盖。以冻结原边际、独立小表与逐列加和复核 [C585][C650][C651][C681]。
Action: none

## 0　第零步 [C681][C682][C683][C684]

已核恢复件和原派发的正文摘要、相邻回执自身摘要、填时后绑定、末行 PASS 及原答。首错和留证报错均在第零步前，按统筹处理单改为逐文件先查未占再单独新增，保留两错，无试验重发。第 07 版两技能摘要、v4 与前单文证同见底单 [C27][C40][C41][C42][C43][C44][C685][C1800]。

原汇总 by_womd_count 每档的 all 与 eligible 已有 speed_bins_n 和 missing。按上单距离续件合读，未发现与本次计数理由矛盾的证据。只复用同批同格原序历史和菜单投影、原汇总，核计数时不重做原报表。仅本次新样本每格首次用原程序生成一份对照。真实来源、逐格资格与执行手续不在本机证明范围 [C574][C575][C585][C629][C630][C650][C651][C658][C659][C675][C676][C681]。

## 1　独立手算与持有范围 [C45][C46][C47]

固定 cases_e.py 的 15 个合成输入，完整对象池不含自车，速度取原锚列，轨迹弦速固定为零。资格用合法替换对非空、完整空集、未核三态。速度向量顺序为 [0,0.5)、[0.5,5)、[5,∞)、缺速，单位 m/s。下表每个字符代表一列的窗数，仅因本例各数小于十才简写。开发格另逐一对照原对象数十行的 ACTUAL 手表。无随机数 [C46][C47][C585][C650][C681]。

|范围 [C681]|全体 [C46]|可换 [C46]|不可换 [C46]|未知 [C46]|
|---|---|---|---|---|
|不超过 14 [C46]|2000|1000|1000|0000|
|15–31 [C46]|0200|0000|0100|0100|
|大于 31 [C46]|2333|1211|0111|1011|
|其中 32–44 [C46]|2021|1010|0010|1001|
|其中 45–64 [C46]|0201|0100|0101|0000|
|其中 65 及以上 [C46]|0111|0101|0000|0010|
|全体合计 [C46]|4533|2211|1211|1111|

## 2　首跑前固定的两项性质 [C45][C46][C47][C681]

每项检查脚本均为同目录 verify_e.py，路径与 SHA-256 见 C47，原程序见 C650、C651。按原五个 WOMD、三个 nuPlan 开发模型标识分别验算。两个域分别在 AutoBot 标识上注入单处错误，须按指定原因拒绝。计数、档位、结构、原字节均精确核对 [C45][C46][C47][C574][C585][C650][C651][C681]。

|性质及脚本 [C681]|正例及来源 [C46][C47]|单处错误须识别 [C47]|
|---|---|---|
|1 原池、真资格、原锚速与实际计数 [C47][C585][C650]|对象 14、15、31、32、44、45、64、65 两侧，速度 0、0.499、0.5、4.999、5 和缺，逐项核上表。32 个对象中两窗同速而资格相反，另有一窗资格未核。开发格用 0 至 66 间实际出现的十个对象数各自一行 [C46][C47]|仅把 32 个对象中的完整空集改有合法对，或仅把未知改空集，须报 old-status。仅把 44 个对象一窗的 0.499 改成 0.5，WOMD 报 old-by-band，开发格报 old-marginal。仅换一行档名或给开发格添预算行须拒 [C45][C47]|
|2 按列合回与汇总出口 [C47][C651]|四列各核全部、可换、不可换与未知。三细档只合回父档，三粗档合回总数，开发格按原数合回。全体与可换同时对旧速度边际。原输入不变，原汇总在调用前后规范字节全同，增量规范字节应收 [C45][C46][C47]|分别只减一个缺速计数、向细档重复附入父行、增一个身份字段，均须报 counts-only。不得改原汇总或附带原窗 [C45][C47]|

## 前提与扫描 [C40][C42][C48][C1800]

新目录只读本单点名普通依据与自身新增件。前提见文内节号，既有接收作背景，文本工具、调用底单及未覆盖项随交接。乙只记条件，不造例。未用服务器、原试验记录或实物 [C41][C43][C44][C48][C681][C683]。

```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C680 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_28e.json | ba7a10376cba9fe000901bf6dd950619cbf56454c770175af843183f7c8d0d12
C681 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md | bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f
C682 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt | 74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4
C683 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINEERING_RESUME_PC_WRITER_28E.md | 5f2ff8816dde86efa6092f1a32fe1edb5ef3c8c5f3823fc43aed0c21287df98b
C684 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINEERING_RESUME_PC_WRITER_28E.txt | 5fce38619e110890914b9e141a2e1ef31f8936d0c084b3a9a8f95015da14da54
C685 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/pc_writer_stop_28e.json | 44c35529051714f1d610e9e32859b78860cf2870c2ea5b19527659dd41ef8391
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C40 | sha | T5\cl1329_keyan11\range_a04_28e\start_e.py | 0adf3a33638268b590833e62ba32e4fbe5f6d65a01fd85369692c83d7b683658
C41 | sha | T5\cl1329_keyan11\range_a04_28e\records\start_e.txt | ac5c3e8c83a5c796c2f12b0ed342094292005045e2804db350581f3c063a4783
C42 | sha | T5\cl1329_keyan11\range_a04_28e\sources_e.py | d3dbc2ececda4404bd7e83b1e78dd05a96a6a16cd55640b13b8875719be9416b
C43 | sha | T5\cl1329_keyan11\range_a04_28e\records\sources_e.txt | 53f5740237b519d2f2d6a1e78a2a171ef2ff632b09e4bb9602dfdc5d8d5b3ded
C44 | sha | T5\cl1329_keyan11\range_a04_28e\records\writer_change_e.txt | f14fff4db43502906523871a26ffd78da7ec61b2505ef726a7bbfcb7cf73bcbb
C48 | sha | T5\cl1329_keyan11\range_a04_28e\gate_e.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C45 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C46 | sha | T5\cl1329_keyan11\range_a04_28e\cases_e.py | 593f7f659a15c10c107a370bc1b331130c4ef129fc5284b37dc907b51914e629
C47 | sha | T5\cl1329_keyan11\range_a04_28e\verify_e.py | 7eebce2ed6ffd903fae3ea37eb87a4442efc3b0a70b101928375587fe1071d2d
C574 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C575 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C585 | sha | T5\cl1329_keyan11\range_a04_28d\method28d.txt | dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e
C629 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_DISTANCE_28D_01.md | bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b
C630 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt | 8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317
C650 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C651 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C658 | sha | T5\cl1329_keyan11\range_a04_28d_distance\HANDOFF_A04_DISTANCE_28D_01.md | ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c
C659 | sha | T5\cl1329_keyan11\range_a04_28d_distance\CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt | 3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e
C675 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md | 4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e
C676 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt | d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4
```
