# 29L　三格分开接入的人工验收计划 [C3700][C3701]

Tier 1 - 错用窗序会改变配对抽，错用动作代理会改变分解。只做本机虚构输入和普通程序对接，保持旧停点及主线隔离 [C3700][C3800][C5100]。
Action: none

## 第零步 [C3700][C3701][C3702][C3703]

派单旁证存在，末行通过，登记和本机填后字节与所交相符。按第 07 版和 v4。本人本批同意分格与同抽比值，旧单的权限缺口对应当时，原授用途与当次工程发令分开。既有合取件缺由本批直接提交的分格请求和首颗原序交接，未见派发理由与本机证据相反。原核已做处不复跑。上界和组证由独立岗办理。本件只接入已有调用 [C3519][C3202][C3800][C5100][C5114][C5117][C5119][C3705][C3707]。

## 验收计划与依据 [C3709][C3710][C3711][C3712][C3714]

全行以本目录 verify_l.py 检查，路径及先定 SHA-256 见下方 C3714。按 nd、ab、wf 各自独立运行一次，首出分别为 records/verify_nd_l.txt、records/verify_ab_l.txt、records/verify_wf_l.txt。每个用例用新的人工流，不能用本例的三抽替换实际原抽。预期由下述人工输入与原公式手推，不用待验程序反填 [C3714][C3700][C1641][C1714][C5121][C5123][C5124][C5125]。

每颗 5858 个虚构键，原颗顺序、首尾过门，中颗只把第一窗 S 设为十二。前三窗 nR 分别一二三，其余无资格且增量为零。首尾颗前三窗的 S 为六零零，N6 为二二零，CG 增量为二零零，同缓冲有 H 时为八四零，单位毫米。原序、逆序各抽一次，第三抽把第二位置换成第一位置。点与抽的区间沿原双侧分位数 [C3714][C5124][C5127][C1641][C5121]。

- 模块、列与执行权。每格自带七件基础名单，有原生上界的两格另加两件。原位绑定正确可取一次。分别单改一个字节、多报一列、改为无执行确认，均须在取流前拒绝，不能回传或交轴 [C3714][C3709][C3710][C3711][C3712][C3700]。
- 来源与抽。版本、过门、抽位与独立头相符时可按键还原。分别改来源版本、中颗门或一个抽位均须在取流前拒绝，抽位按原序原重数。三颗各消费一遍，仅向保管回调交一次，外层无返回值 [C3714][C3709][C5123][C5124][C5127]。
- 首颗原序。无独立原序时仅 NDPNet 可从同次第一颗投影交轴，另两格接轴后保留自己的版本与门。第一颗只改一个键造成重复，应取一次后拒绝且无交付。接轴只改抽表标识应拒，另两格缺原序也应在取流前拒绝 [C3714][C3709][C5126][C5127][C3700]。
- A25 对 N6。按全窗分母，B_S、D_I、O_k、D_A、总差分子为零、四、负二、四、二，三抽总差分子二、二、八。两真位、动作行加代理、双代理按格区分。只缺 NDPNet 的 N6 位或 AutoBot 的 S 行应使本项不能成数，不能改用增量猜测 [C3714][C1714][C5123][C5124][C5125]。
- A27。三层各一窗，W2 为四、负二、零，S 减 CG 为四、零、零。缺真位仍保留这些增量且相应率为空。第三抽缺中层须记一次不可用，单改中颗门拒收而不重算 [C3714][C1641][C5123][C5124][C5125]。
- AutoBot 的 A26。只接旧组接口，人工共组为第二和第三窗，余组第一窗，S 减 N6 两组均值差负五。无组证仅此项留缺。只倒置组证键序在取流前拒绝，不开发同集证明 [C3714][C3711][C1641][C5123][C3700]。
- 比值。仅 AutoBot、Wayformer 同缓冲有合法列时接并行件。点与前两抽为三分之一，第三抽二分之一，沿用原分位带。无列留缺且解码字段不为 H 扩大。只改单位为米须在取流前拒绝。NDPNet 不增列 [C3714][C3708][C5121][C5100][C3700]。

## 前提与未覆盖 [C3700][C3704][C3705][C3706][C3707]

沿原件的幅度、阈值和资格，不读真实资料，不核现场承诺、物理装载、原岗实件及独立分组凭据。底单及会话命令扫描随终交。比值只核本次所列程序版本和连接，不代签并行件 [C3700][C3708][C5117][C5119][C3714]。

```claims
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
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
C3714 | sha | T5\cl1329_keyan11\aux_29l\verify_l.py | 1bc05c4d464446aee90fc98dbd2021ea2f45cddf63e8c856736fa83b72d4a19c
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C5100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_SEPARATE_CELLS_29C.md | 017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0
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
