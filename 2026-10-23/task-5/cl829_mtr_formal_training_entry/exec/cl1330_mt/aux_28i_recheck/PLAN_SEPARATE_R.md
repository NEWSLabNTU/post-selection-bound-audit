# MTR WOMD 28I 第一节　独立对照验收计划 [C61][C62]

Tier 1 - 旧手表与分层冲突会误判归约器。以新造数组、独立逐项手表和原程序精确对照，任一意外保留首证停报 [C07][C61]。
Action: none
研究规范第 07 版和纪律 v4，技能摘要见原受单件。仅在本机 aux_28i_recheck。新样本、预定手表和检查工具另立，原归约器字节、比较、原序及两种分段不动。无真实数、模型、取速、实用抽号或站点 [C07][C08][C40][C45][C61][C65][C67]。

## 第零步与预定参照 [C61][C62][C67]
新单、旧分工、原计划及各自旁证已核齐。首次手表和原输入静态对照见 records/legacy_r.txt。中段原点和第二抽各漏一窗，高段各多列一窗，与裁定所述相符。首次失败原样保留，不据观察值填写预期 [C01][C02][C46][C47][C49][C50][C51][C60][C61][C64][C68][C71]。
本次预期取 [独立手表](records/reference_r.json) SHA-256 b6d1afb09e3340fb09b83254675e1c5019c8dd95e64fa19010692a896f5a4157。新层号、窗序和重复抽次已由逐位手列、每颗逐窗单位分项和有理数归约交叉核对。手表前核退出 0，未导入被验程序。详见 [规程](TABLE_PROTOCOL_R.md) 和 [前核](records/book_r.txt) [C65][C66][C69][C72][C73][C74][C75][C76]。
实际对照对象为原 paired_i.py，SHA-256 573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4。三份正例均须与锁定手表逐块及完整序列化一致，原字段不增删。十三个反例均从独立正例单改，I8 应在 order 拒绝，其他应在 review-values 拒绝。核对脚本仅用新样本、锁定表与原函数，复用原三种正例及八项性质的覆盖，不重新执行旧验收 [C34][C45][C47][C49][C61][C74][C77]。

## 逐项核对 [C61][C77]
|编号|性质|本目录脚本及 SHA-256|预期依据、正例与单改拒例 [C74][C77]|
|---|---|---|---|
|I1|两层四臂及贡献|judge_r.py f6fa306511b9904acb3a58f42b2b1fe7f428def60130971911c33ceb75dbfeff|三颗两种掩码各核四臂、两组差和全窗贡献。只把低层贡献分母从十二换成三须拒 [C12][C15][C74][C77]。|
|I2|配对组差及低速回退|judge_r.py f6fa306511b9904acb3a58f42b2b1fe7f428def60130971911c33ceb75dbfeff|按同抽两组实际质量核差，前核回退用全窗分母。只改成跨抽端点、只改成未回退点，各拒 [C12][C15][C74][C77]。|
|I3|中高段|judge_r.py f6fa306511b9904acb3a58f42b2b1fe7f428def60130971911c33ceb75dbfeff|原点中五高四，第二抽中四高四，核条件点带、分母与两份贡献。只把中段全窗贡献分母换五须拒 [C14][C15][C74][C77]。|
|I4|补位四差|judge_r.py f6fa306511b9904acb3a58f42b2b1fe7f428def60130971911c33ceb75dbfeff|全窗十二、原点可换八、第二抽可换七。只改减 N6 补位带上端为按八作分母，或只改第一差全窗数，各拒 [C13][C34][C74][C77]。|
|I5|同窗和真门|judge_r.py f6fa306511b9904acb3a58f42b2b1fe7f428def60130971911c33ceb75dbfeff|两支持同窗扣 C，未入 U 仍占原分母。只关首颗一号位的零增量真门须拒 [C13][C65][C74][C77]。|
|I6|逐颗逐折|judge_r.py f6fa306511b9904acb3a58f42b2b1fe7f428def60130971911c33ceb75dbfeff|三颗各五折的 O、U 窗数和两项带符号 C 和逐项相符。单改 U 数、O 和、U 和、O 数，各拒 [C12][C13][C74][C77]。|
|I7|空抽|judge_r.py f6fa306511b9904acb3a58f42b2b1fe7f428def60130971911c33ceb75dbfeff|空支持抽次保留原点，条件带留缺。只把可换窗减 S 缺带填回须拒 [C12][C13][C14][C74][C77]。|
|I8|原序|judge_r.py f6fa306511b9904acb3a58f42b2b1fe7f428def60130971911c33ceb75dbfeff|三颗同序且同折。只逆转首颗的窗键元组须拒 [C12][C13][C65][C74][C77]。|

## 前提与扫描 [C63][C67][C70]
原分工与续单、手表与代码、独立核验及本次计划为交接前提，运行回显只写 records/judge_r.txt。最终交接一并列出前提底单、可见工作区调用扫描和截点外操作 [C61][C62][C69][C70][C74][C75][C77]。
SUPERSEDED-OK DISPATCH_AUX_28I.md 原分工和禁令，续验按本次第一节 [C01][C61]。
SUPERSEDED-OK CLAIMS_DISPATCH_AUX_28I.txt 只证原分工身份 [C02][C61]。
SUPERSEDED-OK post27.py 原交班所绑分母定义 [C12][C61]。
SUPERSEDED-OK fallback.py 原交班所绑四差定义 [C13][C61]。
SUPERSEDED-OK segments.py 新单 C3146 所绑边界 [C14][C61]。
SUPERSEDED-OK reduce_remaining28.py 原批投影范围 [C15][C61]。
SUPERSEDED-OK peer28.py 保留原批精确比较 [C34][C61]。
SUPERSEDED-OK manual_i.py 仅作首次不符的静态依据 [C46][C61]。
SUPERSEDED-OK PLAN_PAIRING_28I.md 原八项范围和首次手例记载，旧结果不动 [C49][C61]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_28I.txt | 6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C13 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py | 2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\reduce_remaining28.py | c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\peer28.py | 64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\start_i.txt | b4f21ffa905a0f3274c54fe71c7c6a401bc4661a764aab6e332e77d690b3c3aa
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\paired_i.py | 573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\manual_i.py | 33293410c491963eb8755889d01d9061af1015bbdf3ed10c4bd46db304dae7fb
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\check_i.py | e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\PLAN_PAIRING_28I.md | 99f57056ae617d63c7140ec667ae7a6784a3d2fa4a44f65b39973bd8e7da76c6
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\CLAIMS_PLAN_PAIRING_28I.txt | f807f7c200acb3019d5f34fbd3c462a4603b6c1cbfc6ce69754779b2c950d751
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\check_i.txt | 54ccc5cb551d3f983baca80b72b046592844fc8a3b168eba662020e81d3e6d89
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
```
