# 29L 第一项　三格单次投影交接 [C3700][C3701]

Tier 1 - 保持主线隔离。三格请求可在受托进程内分别接入。这里仅交普通程序与人工验收，实际批次、实装和执行令未在本段验证 [C3700][C3800][C5114]。
Action: none

## L1　第零步与授权 [C3700][C3701][C3702][C3703]

相邻文证存在、末行通过、登记填后摘要和两件实算摘要与来件一致。原单十三件和补充普通依赖已核。沿第 07 版两技能和 v4，文证程序依自己原有设计读取引证件。旧交接只到合取归约，旧授权缺口对应旧批次。本人已同意新用途、分格独立和同批比值，现场仍须统筹核本次确切程序及环境。无与派发理由相反的具体原证。仅办第一项，A24 在后，原停点不变 [C3202][C3519][C3704][C3705][C3706][C3707][C3800][C5100][C5112][C5114][C5117][C5119]。

## L2　最小调用与准确成员 [C3709][C3710][C3711][C3712]

每格单选一份 request 程序。required(False) 是该格七件程序的文件名、相对路径和 SHA-256 字典。顺序为 aux_i.py、aux_i_key.py、cells_j.py、reuse_j.py、cell_k.py、one_pass_k.py、entry29l.py。仅另两格当次已有符合条件的 H 时用 required(True) 再加 ratio29.py 和 adapter29l.py，不先跑一次无比值版。验收逐一核实际装载路径和成员字节。请求本身另按末表绑定。未调用九颗总入口或旧乙，原两件只据软件核格式和原序 [C1641][C1714][C5125][C1939][C5124][C5123][C3709][C5121][C3708][C5126][C5127][C3714]。

共同调用为 `dispatch(expected, source, allowed, held, take, confirm, keep, members=members)`，各格的额外关键字见下。members 为核准源字节按文件名组成的字典，受托端在装入前核准所用版本，不以同名模块代替。两头 Header 分别来自核准与原端，含批次、模型、精确版本、原序依据、原抽依据、颗号元组、各自门位、抽号元组、只读整型抽位矩阵和键元组。颗号为 20261006、20261007、20261008，未过颗仍入序。抽位零起，每抽 5858 项含重复。禁另抽或以遍历顺序替代 [C3709][C3710][C3711][C3712][C5124][C5127]。

allowed 与 held 为许可及持列的冻结集合。confirm 按两头、用途和两集合核同次权限、原件与实装，只在确认后返回真。take 接投影列并一次返回三份稳定的颗号、门位、行流或索引视图、按键计数，不共享可失效的游标。keep 独收汇总和缺项，外层不回值。独立原序已有即可分别做，无须等待其他格。无原序时仅同次 NDPNet 第一颗允许两头 keys 留空。可传 publish_order，仅在原域交原序及抽的 Order，另格以 bind_order 核轴保留自己的门和版本。不得出域、补流或另取身份 [C3700][C3709][C5123][C5124][C5117]。

- NDPNet 首格 request_nd29l.py。按 FIELDS 的 id、fold、F0-29 校准及 S、N6、W1、W4、W2，A25 再用两原弃权位。A27 用 CG 总量和按键合法替换数、外侧长度二元组。第一颗只在进程内暂持所需标量。H 留缺，无动作误差反算。实际解码、域内承诺比回和受限收件另段接续 [C3710][C3709][C5124][C5126][C5127][C5100]。
- AutoBot 的 request_ab29l.py。键、折、校准和两臂增量与总量，S 原动作行，N6 代理。A27 再用 CG 总量、实际资格和合法替换数。support 只接旧四格 Masks 或同版同集整列依据 SameSet，后者须原序、资格、层与计数均已绑定，不能只给文字或三格交集。两者未证仅 A26 留缺。仅同次本就在用的窗表有 H_top1 才附 existing [C3711][C5124][C5123][C1939][C3708]。
- Wayformer 的 request_wf29l.py。原 b7 键、长度，臂原列二和十二，双代理。A27 再用原列一、原校准向量、合法替换数。仅同一行原下标三有上界时附 existing，不开放其他列、速度、标签或旧停项 [C3712][C5124][C3708][C5100]。

两格既有上界用 adapter29l.Existing 绑定同轴、格内字段、毫米、定义及同缓冲来源。投影列不追加 H。可换窗先按原颗门合，再取均值之比与同抽配对带。没有同次配对投影、缺上界或缺组证各自报缺，无出手位保留能证的增量。对接仅证所列版本，不代签并行件 [C3708][C5121][C5123][C5125][C3709]。

## L3　计划和首次输出 [C3714][C3715][C3716][C3717]

计划相邻文证先通过。按 nd、ab、wf 分开首跑，各退出零，验收器前后摘要不变。每格完整及缺列各一例，每例三颗各走一遍、只交一次。核原序、原抽重数、A25 分解与来源、A27 分层和缺抽、AutoBot 接原组与无证留缺、两格同缓冲比值和缺列。NDPNet 七项拒收另加两项接轴拒收，AutoBot 九项，Wayformer 八项，均命中预定原因。三份原始输出按序为 records/verify_nd_l.txt、records/verify_ab_l.txt、records/verify_wf_l.txt。未验真件、未核现场已持列、未跑已交手例、未重做同集证明 [C3714][C3718][C3719][C3720]。

## L4　前提文件和扫描 [C3479][C3721][C3722][C3723][C3724]

自用 pages_j.js 取本会话本轮至本段截点，底单 records/premises_l.tsv 分前提和节号、工具及背景。原样附 records/session_l.json 和 records/audit_l.txt。四十六条命令、十项新增，未命中破坏性或直连命令，无缺号文件词。第零步在上一工作目录单独新建，余件在本目录。无本段服务器命令、SSH 记录或应有而未见的指定文件。实际输入未查，不推定存在性 [C3702][C3703][C3721][C3723][C3724]。

截点后补记取页器后摘要和输出、扫描脚本和输出、底单、本文、相邻回执及 records/gate_end_l.txt。运行库内部、会话内存编辑和嵌套软件未由命令扫描穷尽，工具及绑定依赖列底单。后续首格原域候选另记 [C3295][C3296][C3713][C3722][C3723][C3724]。

```claims
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C1939 | sha | T5\cl1329_keyan11\aux_nd_28j\reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3295 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C3296 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C3519 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C3701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C3702 | sha | T5\cl1329_keyan11\aux_nd_28k\zero_aux_29l.py | 2a1e9938d33b11ece31ae39f41abe377fc742c8d1e3280aa96a114d3168e57f8
C3703 | sha | T5\cl1329_keyan11\aux_nd_28k\records\zero_aux_29l.txt | d670d2753dad82d832aadc2555db2b64df4a3a53d3893d7af921d7978d514f2d
C3704 | sha | T5\cl1329_keyan11\aux_29l\basis_l.py | bc366cffa45bd8d7547cf8ca08a05a4a0429de0f43beb46659c30eb52e98158b
C3705 | sha | T5\cl1329_keyan11\aux_29l\records\basis_l.txt | aa2e1ff7cb0fa1d746acad77262fc79976d3adeedc554d7bdc1481d8be84dc0b
C3706 | sha | T5\cl1329_keyan11\aux_29l\deps_l.py | 0eec4f79d333b54af7747047ea1f3db40d67b8181708a36af0bc7d80bdb8c688
C3707 | sha | T5\cl1329_keyan11\aux_29l\records\deps_l.txt | 25aecbcc2be2e004920d2903f468aaebb4a8c3b00170cda0199f984be22b747a
C3708 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ratio\adapter29l.py | 8c68e126edbcc8b00b3f0154b284409c3826c0f751add9de5c60c611ba4eab3a
C3709 | sha | T5\cl1329_keyan11\aux_29l\entry29l.py | fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a
C3710 | sha | T5\cl1329_keyan11\aux_29l\request_nd29l.py | 5c5593129b7b9fae4065afed89ca83c469b807e61b261de5d90da07e4581cbb3
C3711 | sha | T5\cl1329_keyan11\aux_29l\request_ab29l.py | 194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597
C3712 | sha | T5\cl1329_keyan11\aux_29l\request_wf29l.py | 1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce
C3713 | sha | T5\cl1329_keyan11\aux_29l\gate_l.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C3714 | sha | T5\cl1329_keyan11\aux_29l\verify_l.py | 1bc05c4d464446aee90fc98dbd2021ea2f45cddf63e8c856736fa83b72d4a19c
C3715 | sha | T5\cl1329_keyan11\aux_29l\PLAN_29L.md | 167526707c60e6884d3eec049443aaf25773cac4a8ea5ce1f2ec23522d2a784e
C3716 | sha | T5\cl1329_keyan11\aux_29l\CLAIMS_PLAN_29L.txt | 7e686345df8dda8937a12325c29e65d0874ddccacb5a01372cd907842a784d69
C3717 | sha | T5\cl1329_keyan11\aux_29l\records\gate_plan_l.txt | 611ae0c02486b267c796745afb25a91c2011bfe3508841f0a5d2d170fa49b629
C3718 | sha | T5\cl1329_keyan11\aux_29l\records\verify_nd_l.txt | 6f5f02fa6a5f25794720ee919201d16f70d1af78ec01e84ddd3f1e6c14663cd2
C3719 | sha | T5\cl1329_keyan11\aux_29l\records\verify_ab_l.txt | fd38b30f44a969a5bfa44c7f7f68c7e5945c907905197cff45f9048b16fad0f7
C3720 | sha | T5\cl1329_keyan11\aux_29l\records\verify_wf_l.txt | b06fc96071cb306a67820cefb78438ab0b70eb0021200488ded0a3947f282047
C3721 | sha | T5\cl1329_keyan11\aux_29l\records\session_l.json | b9558aa123ee254b061aca833df65872b51e645defbf99159e18c85f1c251de2
C3722 | sha | T5\cl1329_keyan11\aux_29l\audit_l.py | 0ecdd414f42f3ff83b6fb552da66da40daf0ae114aeb5270dc260f480b76dd5b
C3723 | sha | T5\cl1329_keyan11\aux_29l\records\audit_l.txt | 196a7672a5818d7850e1dc6e30e6fab801eb1ed7d02e32da6b1a9b92fc35461f
C3724 | sha | T5\cl1329_keyan11\aux_29l\records\premises_l.tsv | 578d96a9b7041df411c41497bb7af02f0859e09b83b536ae884c06b062c3e46e
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C5100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_SEPARATE_CELLS_29C.md | 017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0
C5112 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_ONCE_BY_KEEPER_29B.md | 54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647
C5114 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_29l.json | 6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df
C5117 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\HANDOFF_ONE_PASS_K.md | 174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483
C5119 | sha | T5\cl1329_keyan11\aux_nd_28k\HANDOFF_AUX_K.md | bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec
C5121 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ratio_29b\ratio29.py | 35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a
C5123 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\one_pass_k.py | fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c
C5124 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C5125 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C5126 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C5127 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
```
