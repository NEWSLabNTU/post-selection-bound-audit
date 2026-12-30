# MTR WOMD 28I 第一节　A17 与 A18 本机独立验收 [C61][C62][C80]

Tier 1 - 分母错位会改变组间差、回退和同窗解释。用独立手表逐层核位后，再比较未改字节的归约器。首次失败保留 [C07][C51][C61][C74][C80]。
Action: none
本次只交本机工程证据。新对照首跑退出 0，八项性质的三份正例和十三个单改反例均符合预定结果。原 I3 手表冲突未改判。A16 与 W22 原停点、受托验证和原域权限不动。没有取实际速度、接站、开原研究件、触标签或运行其他岗的检验 [C01][C60][C61][C78][C80][C82][C83][C85]。

## 0　第零步与接续范围 [C61][C62]
第 07 版两技能摘要沿 records/start_i.txt。新单先核旁证存在、末行、摘要与填时绑定，再核原派发、原验收、原软件及记录。原分段中段含层号三至六，与旧输入相对照，首错理由有据。原岗只办第一节，未见与其理由相反的记录。现场签发、既有保管与研究权限均未变化 [C01][C02][C07][C08][C14][C40][C45][C46][C47][C49][C50][C51][C61][C62][C63][C67][C71]。
[原停报及十二格行政差集](../aux_28i/STOP_MTR_WOMD_28I.md) 和相邻回执继续有效。本文更新第二节所述“后续须先由统筹裁定”的进度。第一节 W21 至 W25、A03、A04、A05、A11、A16 的来源和缺项均原样沿用，A17、A18 增加下列新造对照证据。其余既有合成和检索没有重做 [C60][C64][C61][C82][C85]。

## 1　原错误及手表全差异 [C46][C51][C71]
[首次输出](../aux_28i/records/check_i.txt) 第 53 行停在中段正例，真实退出 1。原手表末个窗位 9 的层号为五。中段原点位置为 2、3、7、9，第二抽为 2、7、9。高段分别为 4、5、8 和 4、4、8。旧表将中段分母写为三及二，高段均写四。见首次 [原值摘录](../aux_28i/records/first_evidence_i.txt) 及 [静态差异全表](records/legacy_r.txt) [C14][C46][C49][C51][C53][C54][C56][C61][C68][C71]。
静态处理只取原源码中的常量和手列公式。legacy_r.py 对常量用语法树提取，对旧门位、整型位移、带和合计用明列公式转录。旧基准在整型相减时逐窗抵消。未导入旧手表或运行旧验收，没有把原观察值用作新版预期。下列差异按展开到末级的字段统计，空带按一个缺值字段计 [C46][C47][C66][C68][C71][C85]。

|原表情形|比较字段|不同字段|全部差异所在位置 [C71]|
|---|---|---|---|
|三颗|244|6|中段窗数、点、带两端，高段窗数与下端。第 8–20 行 [C71]。|
|一颗|144|6|同一组字段。第 21–33 行 [C71]。|
|空抽|225|3|中段窗数及点、高段窗数，条件带均留缺。第 34–43 行 [C71]。|

共 613 个字段、15 处不同。层内分母与分子分开核记，贡献沿用全窗分母。此表只说明静态冲突，旧例未走到的判断继续未验 [C51][C61][C71][C85]。

## 2　事先计划、独立手表与实际对照 [C72][C73][C78][C79]
- [手表规程](TABLE_PROTOCOL_R.md) 经文证门核收，先核 [新窗与抽次](sample_r.py) 和 [独立标量归约](scalar_r.py)。用十二窗及另设的两种等频抽次，各一万行。空抽情形只含中段不可换位置。保留真实门位语义，包括有动作但无增量的情形。上述均为本机新造定义，不作为实用抽号来源 [C12][C13][C14][C15][C65][C66][C69][C72][C73][C76]。
- make_book_r.py 另列位置、重数、分母、十二列单位分项和各折原量，核全层位置及边界、各点各抽的条件质量和带符号和、闭合与回退。三颗、单颗、空抽的种子检查在 [前核原输出](records/book_r.txt) 第 39、189、300 行。第 477 行才报手表可用。该步未导入原归约器 [C65][C66][C69][C75][C83][C85]。
- 前核退出 0 后锁定 [标量手表](records/reference_r.json) 的 SHA-256 为 b6d1afb09e3340fb09b83254675e1c5019c8dd95e64fa19010692a896f5a4157。原计算只用已核分组，独立手表不拟合分组。先按逐窗门选择策略、分组累计，组间差在同一抽次按两组各自质量转为双精度均值后相减。抽次两种取值等频，故两端在有序两值的各自常量段内，空支持缺带 [C12][C13][C14][C65][C66][C74][C75][C83]。
- [验收计划](PLAN_SEPARATE_R.md) 的 SHA-256 为 04892903237ba8559ee25a42697eeff669d29a2be46ccf60ce8f5da1a36067f5，逐行给出 I1 至 I8 的定义来源、正例与单改拒例。judge_r.py 的 SHA-256 为 f6fa306511b9904acb3a58f42b2b1fe7f428def60130971911c33ceb75dbfeff。凭据生效后才载入原 paired_i.py，原 SHA-256 为 573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4。前后逐一核同，未加容差 [C34][C45][C61][C77][C78][C79][C80][C81]。
- [一次执行原输出](records/judge_r.txt) 第 102、116、155 行给合并、单颗、空抽三份完整序列化相等。第 157–180 行第一至第七项的十二个单改均报 review-values，逆序单改报 order。第 181–182 行核总数与全序列，第 241 行为总体结果。前核和本次验收分别有 476 和 237 行含观察与预期，包含身份与重复项，不能按独立试次计。两条命令均退出 0 [C74][C75][C77][C78][C80][C83][C85]。

|接续点|本机已核范围|未核范围 [C60][C61]|
|---|---|---|
|A17|两种掩码下的四臂、分组差与全窗贡献，组间同抽配对、回退及中高段，另含单颗受限投影和空抽处理 [C74][C78][C80]。|未验证实际主视图、有效位、切点、正式抽号或独立签发。缺项沿原 A16 [C60][C61]。|
|A18|两支持四差、同窗差、每颗五折 O 与 U 数及两项 C 增量和。零增量仍按门计，同窗未入选位置仍占所属分母 [C13][C45][C74][C78][C80]。|不判断挑窗优劣。未做真实汇总、同批接收或现场精度证明，未重取直接借菜单行 [C60][C61][C82][C85]。|

可供本机复审的接点为原 paired_i.reduce_selected 和 reconcile。原受托端负责身份、实际原序、真门、分组与登记抽号，接口本身不签发任何凭据。下一实用接点仍是原岗补 b02 实发、部署及双方独立保管签收，按既有范围先办前核。当前没有现场放行 [C34][C45][C60][C61][C80]。

## 3　前提文件与破坏性命令扫描 [C55][C58][C59][C82][C84][C85][C86]
首段第 1–45 个工作区调用沿 [原扫描](../aux_28i/records/audit_i.txt) 和 [原前提表](../aux_28i/records/premises_i.tsv)。续段以本会话逐次保存的已展开 Shell 命令和新增文件名为源，覆盖 46–81 共 36 项，包括原停报收尾及新单。原样附 [调用](records/calls_r.json)、[八次返回的可见段](records/returns_r.json)、[原扫描](records/audit_r.txt)、[54 个文件或目录位置的前提表](records/premises_r.tsv)。按角色和陈述节号逐行标记。未检出远程或破坏性命令，没有服务器观察、原口记录或应有未见的本机指定文件 [C55][C57][C58][C59][C82][C83][C84][C85][C86]。
手动补列。扫描未展开标准库、门内子程序和内存操作。两个脚本的 open 仅排他创建旧前提表与新手表，doc_i.py 及 proof_r.py 的子程序只调用本机文证门。原停报尾段的文证输出与旁证对应原目录。各门按自身设计读取绑定件与同名版本。截点后仅写调用记录及回显、自扫工具与输出和底单，取其摘要并读范围，追加本交接及相邻回执和门输出。工具均在底单或本段注明，旧件不覆盖 [C09][C48][C57][C64][C69][C70][C82][C83][C84][C85][C86]。

## 历史依据 [C61]
SUPERSEDED-OK DISPATCH_AUX_28I.md 原分工和禁令，续验按本次第一节 [C01][C61]。
SUPERSEDED-OK CLAIMS_DISPATCH_AUX_28I.txt 只证原分工身份 [C02][C61]。
SUPERSEDED-OK post27.py 原交班所绑分母定义 [C12][C61]。
SUPERSEDED-OK fallback.py 原交班所绑四差定义 [C13][C61]。
SUPERSEDED-OK segments.py 新单 C3146 所绑边界 [C14][C61]。
SUPERSEDED-OK reduce_remaining28.py 原批投影范围 [C15][C61]。
SUPERSEDED-OK peer28.py 保留原批精确比较 [C34][C61]。
SUPERSEDED-OK manual_i.py 仅作首次不符的静态依据 [C46][C61]。
SUPERSEDED-OK PLAN_PAIRING_28I.md 原八项范围和首次手例记载，旧结果不动 [C49][C61]。
SUPERSEDED-OK STOP_MTR_WOMD_28I.md 原首错与已核行政差集，续验另交 [C60][C61][C64]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_28I.txt | 6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C09 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C13 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py | 2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\reduce_remaining28.py | c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\peer28.py | 64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\start_i.txt | b4f21ffa905a0f3274c54fe71c7c6a401bc4661a764aab6e332e77d690b3c3aa
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\paired_i.py | 573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\manual_i.py | 33293410c491963eb8755889d01d9061af1015bbdf3ed10c4bd46db304dae7fb
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\check_i.py | e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\doc_i.py | 8a346f60bbab7a394a88baa887fe894c56278240d3f2dc7f97be3a1fd58bab97
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\PLAN_PAIRING_28I.md | 99f57056ae617d63c7140ec667ae7a6784a3d2fa4a44f65b39973bd8e7da76c6
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\CLAIMS_PLAN_PAIRING_28I.txt | f807f7c200acb3019d5f34fbd3c462a4603b6c1cbfc6ce69754779b2c950d751
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\check_i.txt | 54ccc5cb551d3f983baca80b72b046592844fc8a3b168eba662020e81d3e6d89
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\first_evidence_i.py | 2d154bd418550afd0ae8fa04a3236283ae75a234c448dea1de25323c0fa421fd
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\first_evidence_i.txt | 079fd69683f44d16fbf7cb1b70ca841195ef0063d0ab9662e7ec2b44edf69d0c
C55 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\calls_i.json | 43c9a3d991d57e7b90ad41a4d49ab7e5705408e4280133af206bbe1291dc861a
C56 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\first_exit_i.txt | 4522b6b76e4f139c170484bbc67ecb54f264f9fb6f5085ffa29e9edf0a3cf03d
C57 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\audit_i.py | f94779312dc21e10ef77d83471015317e4173c3c4d5d6c4e30f42724f0b33a12
C58 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\audit_i.txt | 18c07149c19c2ebefc66c1d0af71726702fdf5c1a717e416f2495a3f0a012dd8
C59 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\premises_i.tsv | c6fe26911d43a71b4f39fee3ce1cabfa6579c2fd36322d62df5f7d9a171802d3
C60 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\STOP_MTR_WOMD_28I.md | 65a90225c9ed6e439d396886b0ebdf27ea3e1a484a240c14f17419124df557d0
C61 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PAIRING_AND_KEY_28I_R2.md | 51a33c3dcd6e2d7031215df697a885a1aad270d94292f06e1f76c10a806d5746
C62 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PAIRING_AND_KEY_28I_R2.txt | 00e8f56a17aa680fb45d52da075b522e43e70ad300896c1cfcdca9ea49e02c65
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\intake_r.py | cdabcb6582eb617411a41bdccd03bf0ced2fb462942896e9e5838c428e673b31
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\CLAIMS_STOP_MTR_WOMD_28I.txt | 795bbec29118e85a2fee845d7557a6082eb828b87358a79dd6ad8685f11da3f7
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\sample_r.py | a2ce2a41712d5227787eaac9b034ec44a58ea3a546072e806220787d2c6ade78
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\scalar_r.py | 47143ab7745d119d770e78c3d03b59147669768e71d006d8b4ca7791ea553fdb
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\records\intake_r.txt | 09348a5958842cb3af5a166739804beffbcacce42387abd9fda9a6538ad9004c
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\legacy_r.py | 73dc2968d3fa1b0c6475266ceb0b7f849acf408ee5d280d78842a9a01b4bae43
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\make_book_r.py | 72f1929f12189114d0e771b8f261c177fdf5546ac5793d96db94c3f5d4f13f52
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\proof_r.py | e969b4f02040903b120151994697d96e948289c87880dfa552645e42b22a81fb
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\records\legacy_r.txt | 6eb805901f73e409d3b081221421d8e6809e332a5a0f2bde4ab6ae21319a83e1
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\TABLE_PROTOCOL_R.md | 095d91200e774f58e0446f767712b8aba13c069225ef7ea5a4aabb9f6599ac64
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\CLAIMS_TABLE_PROTOCOL_R.txt | 8330196eb798ae0a3f74087f9ee7ec16bb9fe61c84ad39c802c2dc4a5d06bd33
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\records\reference_r.json | b6d1afb09e3340fb09b83254675e1c5019c8dd95e64fa19010692a896f5a4157
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\records\book_r.txt | edd5c3e084cad20772a7e1e657d0c50f476895461554286bb1e8dd134eb06e10
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\records\table_gate_r.txt | 694a3a366392ee39d9c64619b2ceeb9ac1751ba405c598a7a8e3954750ccf031
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\judge_r.py | f6fa306511b9904acb3a58f42b2b1fe7f428def60130971911c33ceb75dbfeff
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\PLAN_SEPARATE_R.md | 04892903237ba8559ee25a42697eeff669d29a2be46ccf60ce8f5da1a36067f5
C79 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\CLAIMS_PLAN_SEPARATE_R.txt | 6b73185f99942e533c302193b01588b3fee47b64cb4ee844f95823d79bc18297
C80 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\records\judge_r.txt | 120cc87b30f1930a3650f6f01f3101cccbe28dfca8cb463a5cb2801ae12052bd
C81 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\records\plan_gate_r.txt | 42ecfc2d5cbb404bca1bfd235f820d7501a392bfd95d377d0141c368cf988156
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\records\calls_r.json | 5af53a262869cdb26f9dd5e10850e2045cd388661231f641998b397bb80e84a7
C83 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\records\returns_r.json | 8f1b82dab3977eb8125d77ed7e059927e60c9fa9758bf6d7e477a5b0061007a4
C84 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\audit_r.py | 409954bd25d7f7649fc41f9790522dd9a56a375d81cd930e261b1b50a0fa46da
C85 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\records\audit_r.txt | b167785ceac3771f87e0d5485240dae4a7924faf4fe20b897ddf0950f8393ba4
C86 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\records\premises_r.tsv | 040f0216e2cbd4ade9bde986b29113f46550ac665a11b78cbeff33b630203867
```
