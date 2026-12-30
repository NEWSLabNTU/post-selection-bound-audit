# MTR WOMD 28I　两套分组与补位的独立对账计划 [C01][C02]

Tier 1 - 把条件分母当作全窗分母会改变贡献，把零增量当弃权会改变同窗差。可以通过独立手表查明并留在本机处置 [C01][C12][C13]。
Action: none
研究规范第 07 版，核对纪律 v4。第零步见本目录 records/start_i.txt，含两技能与原门摘要。接续原余项交班的独立核对，不用实物、不取速度、不动已交程序或已用实次 [C07][C08][C39][C40][C16][C17]。
范围为本机 aux_28i，输入由 manual_i.py 独立手填，预期只来自手算表与下列原程序的定义。新函数 paired_i.py 只从给定分组、同序总量和真门、给定配对抽号还原接收投影，调用方先验身份的责任不变。不设站端动作、研究量交付、真实签发或解停 [C01][C34][C45][C46]。

## 一　第零步与依据 [C01][C02][C40]
派发、前单核收与板上本岗十二格已核。原交班确认原计算与位置合成，独立证据端仍需另给预期。新件不复跑旧计算与旧故障，未见对应理由的相反记录 [C03][C04][C16][C17][C34][C42][C44]。
两个掩码由层号和给定近静止位取得，第七切点为虚构转交字段。分母按抽次实际窗数，第一行取全样本原点。两种抽样行各重复一万次，故手表两端按两行的较小值和较大值列出。空抽例只抽同一不可换窗。全部为虚构计数，不声称抽号来自实用登记 [C12][C13][C14][C15][C46]。
正例含三颗合并、仅前核一颗、空抽三份。对完整投影作原接收格式的序列化精确比较，观察项及预期留在 records/check_i.txt。每个反例从同一正例独立改一个字段，I8 拒于 order，其余拒于 review-values。首次运行遇意外即留原件停报 [C34][C45][C46][C47]。

## 二　一次验收的性质、正反例与依据 [C01][C07][C47]

|编号|性质|本目录脚本及 SHA-256|必须通过的手例与单改必须拒绝的例，预期及依据 [C46][C47]|
|---|---|---|---|
|I1|两套四臂、组内差与全窗贡献|check_i.py e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa|三颗两层的臂点、带及组分母与手表相同，低层贡献为四除十。只换成四除三拒绝 [C12][C15][C46][C47]。|
|I2|同抽组间差及回退|check_i.py e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa|同一抽次先作两层比，再直接相减。近静止回退按全窗计，前核排除补位。单换跨抽端点或前核回退点，各拒绝 [C12][C15][C34][C46][C47]。|
|I3|中高段与原点贡献|check_i.py e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa|原中段三窗，第二抽两窗，高段四窗，贡献分母均十。只把中段贡献分母换成三拒绝 [C14][C15][C46][C47]。|
|I4|两支持补位四差|check_i.py e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa|全窗十、可换原点六、第二抽可换五。只把减 N6 补位端点分母改六，或只把全窗第一差窗数改六，各拒绝 [C13][C34][C46][C47]。|
|I5|同窗差及真门|check_i.py e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa|同窗扣普通 C，未选窗保留在原分母。零增量的已选窗仍进 U，只把首颗此门改关拒绝 [C13][C46][C47]。|
|I6|逐颗逐折四合计|check_i.py e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa|逐颗五折各核 O 与 U 窗数、两列带符号 C 增量和。分别单改一个 U 数、O 和、U 和、O 数，各拒绝 [C12][C13][C46][C47]。|
|I7|空抽处理|check_i.py e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa|点保留，遇无可换窗的抽次时可换带留缺。只填回减 S 的缺带拒绝 [C12][C13][C14][C46][C47]。|
|I8|同一窗序|check_i.py e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa|三颗同一有序键序列与固定折归属。只逆转首颗的键序列，归约前拒绝 [C12][C13][C46][C47]。|

## 三　前提与记录 [C39][C40][C41][C42][C43][C44]
本机前提为本单、原余项与接收端、原分组和补位定义及手表。工具为受单与文证检查程序。无远端命令。执行后合交本会话前提底单及破坏性命令扫描 [C01][C07][C12][C13][C14][C15][C16][C34][C39][C41][C43][C45][C46][C47][C48]。
SUPERSEDED-OK post27.py 取原余项交班 C505 绑定的共同定义，专用增量以 C2763 绑定的程序为准 [C12][C15][C16]。
SUPERSEDED-OK fallback.py 原余项交班 C216 所绑补位定义，后续同名件不扩大口径 [C13][C16]。
SUPERSEDED-OK segments.py 只用原交班 C640 绑定的分层附页 [C14][C16]。
SUPERSEDED-OK reduce_remaining28.py 原交班 C2763 所绑归约，沿用此次接收的版次 [C15][C16]。
SUPERSEDED-OK peer28.py 原交班 C2766 所绑接收端，只用其投影和比对定义 [C16][C34]。
SUPERSEDED-OK RECEIPT_AUX_28H_r2.md 本单指定前序行政核收，后续稿不替换这次引用 [C03][C04]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_28I.txt | 6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28H_r2.md | e387d046e643b515263bd5f7622bf96a6e66f66ab7a11a8e4fcb46eff3a6a899
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AUX_28H_r2.txt | ea42cc7232e3e47aa08c3c6d1a2e7a554d946a6d51f19ed463fc371c7291db50
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C13 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py | 2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\reduce_remaining28.py | c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\HANDOFF_REMAINING_28.md | d37643b6cc2ae7125403743e227eafc393cc2e21a77853dbf5eae8e189a8fa8e
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\CLAIMS_HANDOFF_REMAINING_28.txt | 3c347fb904cd0222fcd0a8df233f07f757a7854f214724035686ddcb2c037e65
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\peer28.py | 64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\start_i.py | a7940ff211867e9ab80cbda2d4ef59bd5013df1ea2ce4d177e8e68e5480de8dc
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\start_i.txt | b4f21ffa905a0f3274c54fe71c7c6a401bc4661a764aab6e332e77d690b3c3aa
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\rows_i.py | 059a667ba19377e488553e6c2329f59c071d5e7d93ef1f3609cd5413007183b1
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\rows_i.txt | c1e78ceee1a9b84ec4c6d008aa1ac755938e238b6a280e6fc7f2d255e5ed742e
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\sources_i.py | de84d2ce8bdad5d130619a523885e0900b70bac55e0e0af047f0a944a1d045f0
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\sources_i.txt | b61753fc08cdba7609e53943086aada84a766c00f3fc96ddb71971e2f0c0355b
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\paired_i.py | 573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\manual_i.py | 33293410c491963eb8755889d01d9061af1015bbdf3ed10c4bd46db304dae7fb
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\check_i.py | e34323237f07fe4f5c6e5ae8ca790fd9fe240f3e3d20a4e01139fc165e9d4efa
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\doc_i.py | 8a346f60bbab7a394a88baa887fe894c56278240d3f2dc7f97be3a1fd58bab97
```
