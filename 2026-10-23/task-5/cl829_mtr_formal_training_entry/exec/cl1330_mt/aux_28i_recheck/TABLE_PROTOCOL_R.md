# MTR WOMD 28I 续验第一节　独立手表生成规程 [C61][C62]

Tier 1 - 层位与手表分母不一致会让对账失效。先独立核手表，再固定对照，任何意外停报 [C07][C61]。
Action: none
本机 aux_28i_recheck。第 07 版两技能及摘要见前单受单记录。手表准备只消费新造数组、标量程序与逐项常数，既有程序只核身份和定义，不取任何实物 [C08][C40][C61][C63][C65][C66][C67][C69]。
第零步先核新单旁证末行和填时绑定，再核原计划、程序及原证。旧输入静态复核见 records/legacy_r.txt，三种表共十五项字段差异，集中于中高段。未见对新单所述原点、第二抽与高段成员的相反证据。旧验收仍为失败 [C45][C46][C47][C49][C50][C51][C60][C61][C62][C64][C67][C68][C71]。

## 手表前核 [C61][C69]
程序 make_book_r.py 的 SHA-256 为 72f1929f12189114d0e771b8f261c177fdf5546ac5793d96db94c3f5d4f13f52，在本规程取得回执后执行一次。实际被验的原归约器留到手表锁定与八项计划生效之后。两步为同一批的准备和对照 [C45][C61][C65][C66][C69][C70]。
- 十二个新窗，五折，十个层号逐层列位置。低、中、高的原始窗数分别为三、五、四。第二种抽次为四、四、四。另设近静止位与一个仅在中段的空支持抽次。逐位、逐抽次核实际成员、重数与手填分母 [C12][C14][C65][C69]。
- 纯标量按每颗每窗作策略选择、原量相减、同窗选择和分组后合计。独立手列单位分项按种子倍数和明确的零增量真门修正进行核对。两套分组的分项和、全窗回退、各层贡献、逐颗逐折四合计均须对回。用有理数合计，组间差先分别转双精度均值再减。两种等频抽次各重复一万次，手表的两个端点取有效抽次值的有序两端，存在空抽的条件带留缺 [C12][C13][C14][C15][C34][C65][C66][C69]。
- 每一项观察和预期均写入 records/book_r.txt。全部一致才排他写出 records/reference_r.json，先锁其摘要再独立比较。未通过即停，不替代原手表，不试跑原程序。正式计划逐项给正反例，本规程只管手表生成 [C07][C61][C69]。

## 前提 [C61][C67][C71]
本阶段的原证与工具如下。原单写作止于首次失败，本次只承接明批部分。前提底单及破坏性命令扫描随最终交接附上 [C01][C02][C07][C61][C63][C67][C68][C71]。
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
```
