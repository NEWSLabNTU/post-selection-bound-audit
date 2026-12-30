# Wayformer WOMD A24　锁定首步的同窗接入 29P [C7100]
Tier 1 - 接线错误会把别的动作当成原首步，可回到已核的原序及原交接。[C7100][C7007]
Action: none
主线保持原安排。本项只在本机 step_p 写入接口、模拟、底单及文证，未接站、未取实物、未重开上一批的流。速度分支继续停在原处。未增加正式结果或实发权。[C7100][C7016][C7219][C7220]

## 0　接办依据 [C7100][C7101]
先核本单相邻回执、末行与填后摘要，再核第七版双技能、纪律 v4、负责人原答和有关交接，七组正文与回执摘要及末行均符。负责人第三答准 A24 及限名单无标签轨迹，第二项先行。上一批本格行政收货沿统筹原证，未发现冲突。[C7100][C7101][C7012][C7013][C7014][C7016][C7023][C7041][C7007][C7032][C7102][C7103][C7219]
本次只补 Wayformer WOMD 一格。供原统计保管岗审阅的接口为 wf_a24_p.py 的 wayformer(expected,source,scope,holder)，精确字段及定位方式取 LIST_P.tsv。前稿 ROSTER_P.tsv 留档，正式清单改用 INDEX 中的 windows、字典下标和数组行索引写法，不改程序或条件。[C7100][C7207][C7213][C7212]

## 1　选择列不足的依据 [C7007][C3988]
共用 columns 路须有原生起始的有序代表行、首步压缩号和对应物理号。原 null_core 第 122 至 154 行在内存返回 maxdisp 与 reps，rep8 取收益所用的集合另作排序。现有表端处理均值，不能由均值恢复有序行。本岗查到的资料没有可直接绑定到三颗原误差菜单的已交顺序列，未断言域内没有其他原件。[C3988][C1630][C2071][C7007]
SUPERSEDED-OK deep_02.py 仅引用既有 Wayformer 的字段、原 F 定位和旧代表集出口，不调用旧入口。第 537 至 562 行先在含删除的整块上贪心，之后才分替换。第 604 至 624、766 至 786 行的半径与收益列不保存本题所需的替换顺序。[C7105][C1630]
原写端摘录第 56 至 75、538 至 572 行表明，rows 每行的 J 是概率首选的已存毫米误差，mode 是按误差选出的最佳模态。两者均不是首步或余席序列。29L 的 packet 仅取旧用途的臂、长度及 b7 字段，未把原顺序留作本项输入。[C5311][C5441][C5639][C7104][C5412]
故本候选只走 top1，一次选定，不在失败后切换来源。若保管岗已有上述完整、同源、同序的选择列，直接沿原共用 columns 接口，本候选及轨迹均不需要。[C3988][C7007][C7206][C7207][C5717]

## 2　原域可审名单及待核项 [C7213]
- 三颗只取原 20261006、20261007、20261008。本岗旧核第 3 至 9 行已对上原首读与指定 F 配置摘要、三颗与三个原账本根。旧程序第 714 至 725 行的 WF_F、WF_F_PIN 和逐颗 WF_LEDGERS 是定位依据，限定原 formal、整存、批量 128、K 为 31、32 槽、原 epoch 150。HEADER 和 INDEX 分别与同一 F 的原承诺相符才可用。这里只沿普通源码与已出具的软件证据。[C7158][C7159][C7105][C7161][C7140]
- 凭原绑定在域内定位。J 端按 wf_path(WF_ROOT,s) 所指既有提交中的 b7 键定位同行，不按磁盘位置对齐。F 端为同颗 INDEX 中唯一对应的 vehicle_day，原窗编号决定唯一分片。原接口另核 recording_id 与该键一致，原 physical 第 101 至 136 行按原序映射核对物理动作并送入同次预测。不能把两份索引的行号直接等同。[C7105][C7161][C7153][C5311][C7213]
- 原账本 writer 第 54 至 69 行只向该预测分片写 trajectory、probability、top1。动作与对象信息在另一索引内。原 adapter 第 46 至 57 行检查 top1 为概率首个最大值。storage 第 68 至 72 行是无压缩保存。没有由这些源码推出站上文件现存、部署版本或实际表项合格。[C7140][C7146][C7141][C7142]
- 只给原岗已独立绑定的两份 Header 和原序 Scope。原轴、原折、三颗门、同一场景原抽号、只读小端整数矩阵及全量和前缀承诺均须原样对应。按原编号 0 至 19999 匹配，前缀为前 2000 行，不重抽。三份均须原门通过，缺门不填数。[C5251][C5411][C5405][C5441][C3988][C7207]
- 全轴保持 5858 窗、非自车实占和 148468、外部和 96660、整块总行 3150786。每窗长度为 1+n+nL，L 大于零时 n 为 31。不可换窗只留结构，分母用原可换窗数。仅原生行 0 和从 32 起按出槽外层、候选内层的合法替换行进入计算。两端共享同颗、键、原折、完整原序凭证，单看长度不能证明顺序。[C7153][C5311][C7142][C3988][C7207]
- holder 只负责原域权项和独立来源。bind_once 先确认承诺与名单，seed_binding 给原颗、门及两段抽取承诺，route 给不含对象的原物理位置、类别、槽、候选序和已绑定成员定位。取到的物理序须来自原证，不能用本程序预期序自证。[C7207][C7213][C7007]
- take_error 只给原生加替换的 J 行。已有合规单列只读视图可用 error_field 投影。take_shard 只交同颗同窗已核纯预测成员的不可变字节。第 40 至 97 行对照成员原摘要及格式，仅按存下的首选位取前三十帧二维坐标，转双精度米，不解概率或其他模式的值。只接原写法的无压缩 ZIP 与 NPY 1.0，其他格式停下。[C7207][C7213][C7140][C7141][C7146]
- 只调用原共用 wayformer 归约。锁首步后余六席均匀无放回求精确期望，保留原生下界，按原过门颗先均再按可换窗归约。输出仅为域内原级汇总，配对差沿同抽，H 非正时不给比值。没有另设随机流。[C3988][C1630][C1641][C7207]
- 实发缺口为原岗既有独立凭据能否同时证明当前提交与同颗 F、唯一窗与成员、完整动作顺序、原门分母及原轴抽号，并能仅交合规的非身份列和误差视图。程序只验传入值，不能签发上述证明。未交任何实际键、保护定位或其摘要。若只能打开整份带身份索引或混存件才能给出这些列，保持缺口，不能依本文开读。[C7100][C7023][C7007][C7140][C5311][C7207][C7213]

## 3　验收计划和原输出 [C7206][C7209]
性质 P 及单改动预期在首次调用前固定。共用十件程序按原接线验收器的版本载入，只验证新增接口。两个人造窗经过本件 _join 与原共用 wayformer。首个可换窗的末行是概率首选轨迹中唯一偏离原生的合法行，删除、非首选、末三十帧和额外维给干扰值。不可换窗不取数。[C3989][C7206][C7207][C7208][C7209]
唯一新增组合验收退出 0，正例逐颗各取一次误差和对应分片，分母和归约符合手算。只把第一颗首个替换行的物理槽由 1 改成 2，实拒 physical-order，两个载荷调用合计 0。程序、计划和共用依赖前后摘要符。没有执行实物规模、真实绑定或旧手例。[C7208][C7209][C7210][C7211][C7219]

## 4　首错与差异 [C7012][C7200]
本机第 8 条文字摘录命令将三个省略行号误传成 undefined。首件摘要符，进入正文前参数转换失败。旧命令、原输出、原值诊断、原因和差异已留存。按 E 在独立目录只恢复缺省行号，相同六件及匹配式执行一次，第 14 条退出 0。与正式输入、判据及接线验收无关。[C7200][C7201][C7202][C7203][C7204][C7205][C7219]

## 5　前提、命令和审计 [C7217][C7218]
本会话自有执行工具底单覆盖本单第 1 至 35 条 PowerShell 调用，含完整前缀截取长度、命令、返回值和文件写入正文引用。正文按相应原件与换行标志复原。逐项底单按前提、背景、工具标注。核 59 件普通件、两技能和 17 件本岗新件，含三份命令分页。脚本按 PS 命令及修正工具、两件新增 Python 源码检查，未见破坏性或远端调用。[C7214][C7215][C7216][C7217][C7218][C7219][C7220]
手补未覆盖部分为同一会话内存排版、解释器与原绑定模块内部读取，以及截点后新建分页、底单、审计脚本、一次本机审计及输出、本稿、原 v6 文证与交接摘要工具。无服务器命令、SSH 行或应查未见文件，无目录扩查。未核的域内条件列在第 2 节，不据此判定实物存在或缺失。[C7100][C7214][C7215][C7216][C7217][C7218][C7219][C7220][C3295][C3296]

```claims
C1630 | sha | T5\cl1329_keyan11\b2_1226\null_core.py | 0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C2071 | sha | T5\cl1329_keyan11\b2_1226\null_table_01.py | 44b3b87b8cd0a2b23680a710fb2ebbfee2d09cadc15e4ec1e389c6af76b736f2
C3295 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C3296 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C3988 | sha | T5\cl1329_keyan11\aux_29m_a24\a24_m.py | ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702
C3989 | sha | T5\cl1329_keyan11\aux_29m_a24\verify_a24_m.py | 1ce7bf963fd833ed49b458135ce92aa1d202801fd37a8d11ac4865082644f601
C5251 | sha | T5\cl1329_keyan11\aux_29l\entry29l.py | fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a
C5311 | sha | T5\cl1328_wf_origin\aux_29l\site_only\records\writer_l.txt | e143bfa6eea79d4ec97e5ce238e1b930ebc7b367ee705a3d79b1a8e64f1014b7
C5405 | sha | T5\cl1329_keyan11\aux_29l_site\old_draw.py | 019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f
C5411 | sha | T5\cl1329_keyan11\aux_29l_site\axis_nd.py | 3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4
C5412 | sha | T5\cl1328_wf_origin\aux_29l\site_only\CLAIMS_HANDOFF_WF_SITE_29L.txt | 91403f6297db2c73a24db568b84564b339c0c299cab93ec78b2bae313f158bf3
C5441 | sha | T5\cl1328_wf_origin\aux_29l_envelope\site_wf01.py | 1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303
C5639 | sha | T5\cl1328_wf_origin\aux_29l\site_only\wf_site_l.py | 5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008
C5717 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\pending_owner_28k.json | 1f53cae4ea945fb06bc9c6abdf1c7b45231a1005338c7403da5c5e0545192172
C7007 | sha | T5\cl1329_keyan11\aux_29m_a24\HANDOFF_A24_M.md | e9ed5cfb75d9502a4740c933949877f8c113f281cf3df546bf6155b579ff5cf3
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7016 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C7023 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A24_29M.md | 2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27
C7032 | sha | T5\cl1329_keyan11\aux_29m_a24\CLAIMS_HANDOFF_A24_M.txt | 01463685cfd687df74d4c5eba85b52d5ce6a5b1c6fa75e6a3b3c279ca4aa6a77
C7041 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A24_29M.txt | 48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4
C7100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_LOCAL_GAPS_29P.md | 52056d9b50faed919bdc02ff373f277b635e7d3189100e10a3182bb684b8c164
C7101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_LOCAL_GAPS_29P.txt | a34f849e063f5169bd07c162f37507edf8bed98c0254d7aa3ee2991659671b27
C7102 | sha | T5\cl1328_wf_origin\aux_29l_envelope\HANDOFF_WF01_ENVELOPE.md | 0f86f6fdac5abb669838958e11adfbb13480d7b2516844067750c35f4c54a870
C7103 | sha | T5\cl1328_wf_origin\aux_29l_envelope\CLAIMS_HANDOFF_WF01_ENVELOPE.txt | 9f754509990ced608c83b77823baca82f62b0921fc8cd2917a9f935f3bdcaa1f
C7104 | sha | T5\cl1328_wf_origin\aux_29l\site_only\HANDOFF_WF_SITE_29L.md | 35311f605011ff803f10e6a94e151e69e98a83d9b1b8113ffb13a9b89abca583
C7105 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C7140 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C7141 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C7142 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C7146 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C7153 | sha | T5\cl1328_wf_origin\p12_29h\records\source29h.txt | 27aee33fd1b0473d21323e92f6e40e814ea63364fc22ad4c3d1abfe4c96c50a5
C7158 | sha | T5\cl1328_wf_origin\p12_29h\anchor29h.py | 7e93391968e9fe3695081820ae207848de29f005e1b6dd8f4f76857b80c8eb4a
C7159 | sha | T5\cl1328_wf_origin\p12_29h\records\anchor.txt | 59167382bf8c428256d2ca4fac1588419ee2eb1b6213c9a1b635e3a9da3065cc
C7161 | sha | T5\cl1328_wf_origin\p12_29h\wire29h.py | b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d
C7200 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\records\tools8.json | 3d7d4f07910c3ff6314b83def1c326d0443261fba603cdc0faba68ad74ef3347
C7201 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\records\params8.txt | fdd32f079f31475270b23fe0c5b5e93a7f4eefd7716e7d4cf294482ec886b20f
C7202 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\tool_e\WHY.txt | 7565952c3dfaa6881e7dcb8f3585a47cde8140629a6af9f3779da86aa63b7ca9
C7203 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\tool_e\params.diff | 3f06a23136819e3d518ef027b60a910161c37ada98c74320ccb3108bead6ce7a
C7204 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\tool_e\show_terms.ps1 | 7f863f4b7b065c2641df6804b9f01820a6d9733fc1dbb74ad9c9d6df7b025960
C7205 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\records\tool_e.txt | 98867c152dec002498e53fd00d88dd405d3c8d3d4e00a705c012a60bd5b69f64
C7206 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\INTENT_P.txt | 947651e11fdee6dafbe100e7adcdcdd1e5541b288b9e086ce7c7a8e8373b4989
C7207 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\wf_a24_p.py | 59704c03cc865d0843e5198dd8de0dadf03585d3d6a6ecca47b62127ce8462c5
C7208 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\check_link_p.py | 395a2c1fcc4d02eac355364b0261da9a16ea04886423417b93835579ead5fa50
C7209 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\PLAN_LINK_P.txt | f2d2359ec355c60712851098bc360c0beafda88c6b7cc4bb44cac5f04070e282
C7210 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\records\check_link_p.txt | 77755f14719c395b0519480e64a2e7f1e703083206f5c678fe7bd811c6bfa713
C7211 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\records\outer_check_link_p.txt | 1ccb9cdaa37313b4f7bb9b5f7968e018392ac56676c400f579b71d17a87ecfc4
C7212 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\ROSTER_P.tsv | d20aac347649df38122e7bccf77466a4f64896042cb1df592f7bca36b08b2499
C7213 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\LIST_P.tsv | 5c4dc0062bd1d64307629d1e84ddd807293f78a88101f8b4922fc49710bfc9ff
C7214 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\records\calls1.json | 7bc548a490e1ef531520bfd857994a1d6c52bd45a93862579507dbb80cf48577
C7215 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\records\calls2.json | 17074bdf409227856a4c32fd3db0fc78ecfe0823df6e586d0271df14c6becd25
C7216 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\records\calls3.json | 1e337ad816b99a0055f685bc1c20c279b024f72aed5c10e8dc6c77fad351f8ba
C7217 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\records\base_p.tsv | 3786ab6202ac4c3bc0e0dc148847c5f942b7c01a5a03af10b2a5c278be0a65fe
C7218 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\audit_p.py | e518ceb390e40f5e4e4286faa4565b98880893d39c2e835e61aed3b6e1bca725
C7219 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\records\audit_p.txt | 57c3bc72229fee0f00df5b0c0a4b82e187f7679d9cce56e6a0c7d5b93bbf4c58
C7220 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\records\outer_audit_p.txt | 56eab678d6ad5e685bfddaa1be34db4bcfe67e0a527b0ad24fa72d73a1090903
```
