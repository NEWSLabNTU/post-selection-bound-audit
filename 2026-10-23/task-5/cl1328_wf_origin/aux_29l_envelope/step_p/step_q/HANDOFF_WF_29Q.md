# 29Q　Wayformer WOMD 的 A24 单格与 A23 保管接点 [C7400]
Tier 1 - 若版本或对应关系有误，会影响后续工程核收。可回到已交版本并保持实口关闭。[C7400][C7181][C7402]
Action: none
主线不变。本次仅在两处 step_q 新建本机软件、版本表、虚构例和审计文件。没有接站、保管根操作、真实输入、领号、用次、试验或下游放行。上批缺项、速度停点和 A23 硬停照旧。[C7400][C7195][C7016][C7521]

## 0　接单与范围 [C7400][C7401]
先对 29Q 邻证、末行、填后摘要和实际字节，再对第七版 research-core、research-analysis 和纪律 v4。连原单共十组正文及邻证核符。两项分工均由本岗承接，未见与本机准备理由相反的原证。A24 沿原第三答和 29M、29P。A23 取前次受托接点，交接和程序不能自行补出委托事实。[C7400][C7401][C7012][C7013][C7014][C7016][C7023][C7041][C7059][C7063][C7198][C7199][C7521]

## 1　A24 可接的列和仍缺的原证 [C7400][C7509]
**最短调用**为原统计保管进程内的 `join_wf_q.wayformer(expected, held)`。版本取 LOCK_Q24.tsv 的十二件。expected 为保管方独立给出的原 Header，不能由 held 反填。只把结果交回同域共用计算。复用原 29P 的 wayformer 与原统计岗 a24_m，未改旧件。[C7509][C7510][C7410][C3988][C7181][C7182][C7007][C7032]
- **软件身份。** 原三颗 20261006、20261007、20261008，formal 整存、批量 128、31 个非自车槽、总槽 32、epoch 150。沿原锚程序第 29 至 45 行与记录第 3 至 9、31 行固定配置、缓存及三根的组合摘要。运行时仅在域内比组合，逐颗对 F 中的 HEADER、INDEX、代码、缓存承诺及 INDEX 对 HEADER 的反向引用。四份账本源码在旧包内未见同字节副本，原程序从外部校验加载。不能据此证明实际部署相等，也不能因此认定版本冲突。[C7158][C7159][C7153][C7181][C7509][C7514]
- **原岗交付形式。** Held 含原批、配置与缓存承诺、原轴、原只读抽表、原分母、三份 Seed 和两个只读取件函数。各 Seed 按各自 b7 顺序给 Window 与已持有的只读 J 单列，可换窗才有 J。另给该颗 F 原序中的可换成员，每项为整本中的原序号、原键、原窗定位、物理菜单凭证、整块行数、分片摘要。两份来序可以不同。还须有独立 F 颗号、原门、原抽两段承诺、旧输入大小和摘要及原五整数标记、原根与实测版式。保管方先核来源及整份物理菜单，不能用程序算出的期望去充当观测。[C7509][C7213][C5441][C7140][C7161]
- **对应。** 从首颗全键恢复原秩，逐颗核整轴、同窗原折与菜单、成员对应和原门。原抽为原序 20000 行，前 2000 行承诺另核。按原轴取可换窗，physical(seed,i) 对应真实 F 行 i，仅返同键、窗定位、菜单凭证及原生行和全部合法替换行的物理序。先对齐原 J，再从 member_bytes(seed,basename) 借入该颗唯一原窗预测分片不可变字节。原行号不因跳过不可换窗而重编，全部取毕必须无余项。没有新抽、额外拟合或另一条读取路线。[C7509][C5411][C5441][C7410][C5251][C3988]
- **原量。** 完整格按 29P 的 5858 窗及三项合计核，保留不可换窗的结构。分母严格核原可换数。只用原生和全替换的概率首选轨迹前三十帧二维米值，按原最大位移锁首步，余六席用无放回精确期望，保留原生下界。三颗原门均须通过。沿原同抽计算差与原带，H 非正时比值空。没有拿旧均值、最佳误差模态、含删除的贪心次序代替。[C7410][C3988][C1641][C1630][C7181][C7213]
- **纯件与缺口。** 原 F 账本按原窗编号写的单个 npz 只含 trajectory、probability、top1，原写法与概率首个最大值见 29P 第 19、23 行及其原源。原账本第 75 至 114 行的完整索引另含槽和对象身份。原写端摘录第 56 至 75 行把 J 与其他列合存。现有证据未给出可直接借用的独立 J 视图和无对象的 F 顺序投影，亦未给出足以跳过轨迹的原有序选择列。仅凭纯预测格式不能开放混存件。保管方若无合规已持投影、同批承诺和绑定原抽，停在借用前。若有，实际部署、成员、原序、物理来源、门和字节完整性仍在同次核，不能重开上批流。[C7140][C5311][C7181][C7213][C7509][C7400]
首稿 join_q.py 未运行，首验前已另存 join_wf_q.py，改为只向可换窗要定位并分核 F 颗号。原草稿和原因留存。不使用打开完整索引再删列的做法。[C7500][C7507][C7508][C7509][C7521]

## 2　A23 可锁的装载与未解除条件 [C7400][C7198]
**用途。** 原负责人受托许可及工程分工指向原 241 岗、原任务和原账户。只容原有第 3 项三颗 E、H、Hdel、W、Hcomb 与原带，及第 7 项的 base.T1、base.T2、base.T4、add.T1、add.T2、add.T3。排除已收 base.T3。缺列、空值、未过门分开，不补算，不领新用途。[C3081][C3113][C7][C8][C7198][C7195]
**版本和交点。** LOCK_Q23.tsv 固定原六件及 loader_q.py。原监督层保留用途原答，直接层保留原条件单及 28C 的引用，父端另绑 28I。各自的引用已与原件核对，两份工程单承担不同职责。入口只供独立鉴真且已实测加载的同一受托进程。装载前由原宿主提供 __file__ 和 __a23_q_origin__，依次为统筹核定元组、原岗独立保管元组、实测装载器与实测解释器及已持祖先句柄、原六件程序字节。原程序顺序按锁表前六行。无命令行、常驻服务或运行时授权设置口。[C7501][C7502][C7511][C44][C21][C24][C36][C7411][C7412][C7198][C7505]
**接线。** 同进程的 loader_q.receive 只收 decision、custody、submission、original_order、active_script、reader、request、image 八份既有字节。先取走一次装载上下文、验六件和两方交易关联，再把原上下文与五项依赖传给 parent28i.receive。授权固定域、独占、记用、双流、双真退和结案仍由原父端负责。装入定义和受托事实分开，任何传入元组本身不证明授权。[C7502][C36][C24][C21][C7402][C7403]
**闭合证据。** 已交 PC41 和 28I 样件支持受控祖先下相对打开、原根关闭后仅复核元数据及身份、实际退出后留结案的程序路径。原父端第 87 至 155 行把根、记用、结案与受托对象核回同一祖先，不能凭文件存在认收。此前样件没有证明正式关闭后的持续保管权源。保留前次拒件及原停点，没有再验旧样件。[C165][C238][C23][C22][C36][C7402][C39]
**仍缺。** 原岗需独立提供本用途实际账户、主体与当次进程出生身份的对应、委托依据与有效期、持续防替换的受托祖先实物身份与唯一子名、同一已持句柄和关柄后保管责任。现有材料还不能确认正式可信宿主及其实际装载测量。统筹独立核实际装载与固定投影、用途仍有效、专属实例首号唯一关联、未用无在途、通信及独占时段。本机不生成这些事实，未触真实入口或消耗额度。[C7198][C3111][C3112][C3113][C7402][C7502][C7505][C7521]

## 3　验收计划及原输出 [C7012][C7519]
- A24 的 PLAN_Q24、check_q24.py 及版本先锁后跑。虚构三窗按不同来序进入原计算，原序号 2、0 各颗各借一次，分母、点和抽取端点符合手例。颗号、同窗成员、原序号、承诺四个单改各在零次分片取用时拒绝，另拒虚构来源。只在小例接 _Holder 与原 _join，未走真实整格或实源鉴真。原输出与外退为 check_q24.txt 及 outer_check_q24.txt，退出 0。[C7512][C7513][C7514][C7515][C7521]
- A23 的 PLAN_Q23、check_q23.py 和候选先锁后跑。原六件版本、四个引证、预置槽和十三个关键字匹配。只装入定义，使用故意无效的占位字段。父程序字节、装载器、解释器、保管关联四项单改各自拒绝。没有调用原 receive 或真实句柄接口。原输出与外退为 check_q23.txt 及 outer_check_q23.txt，退出 0。[C7503][C7504][C7505][C7506][C7521]

## 4　前提和扫描 [C7519][C7520]
底单 base_q.tsv 按本次 Codex 命令记录和两次载入清单生成，分节列前提、背景和工具。扫描实核 60 份原依据、2 份技能、19 份本次文件。calls1 至 calls3 保存 PS 1 至 31，common 取各次前缀长度，写入文本按 body 与摘要还原，a/ 指 A23 的 step_q。两次本机验收为 PS 17、30。静查排除非命令正文，另扫四份新程序语法树，两个动态载入点仅装入锁定定义。破坏性或传输命令命中为零。没有服务器命令、日志号、读数或目录缺失断言。未证的是上列受托事实和投影来源。[C7516][C7517][C7518][C7519][C7520][C7521][C7522]
未覆盖解释器内部、传递依赖执行及扫描自身和结稿工具。手工补列尾段为独占新写三份命令底单、前提表与 audit_q.py，按已取摘要执行本机扫描一次并保存内外原输出，新写本交接、文证门及交接摘要核回。原稿外无执行请求，不据本件启动后续。[C7516][C7517][C7518][C7519][C7520][C7521][C7522][C7400]

```claims
C7 | sha | T5\cl1328_wf_origin\aux_parent_direct28\HANDOFF_A23_DIRECT_28C.md | 2bece67f6a7d257e0d12d94951cb240c779f54c65b7eff58a7d8219bac8e5f4b
C8 | sha | T5\cl1328_wf_origin\aux_parent_direct28\CLAIMS_HANDOFF_A23_DIRECT_28C.txt | f10f8d93b0478e47f4cd7270c8b0c019eaf7d9c09159c33758f64b6483e951ee
C21 | sha | T5\cl1328_wf_origin\custody_pc41\supervisor41_final.py | 990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703
C22 | sha | T5\cl1328_wf_origin\custody_pc41\parent41_final.py | 57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070
C23 | sha | T5\cl1328_wf_origin\aux_parent_direct28\custody28.py | affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c
C24 | sha | T5\cl1328_wf_origin\aux_parent_direct28\direct28_final.py | 2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273
C36 | sha | T5\cl1328_wf_origin\aux_28i_parent\parent28i.py | f14e30a18b0b802b7444525a081350b41d3133963be2790d50daafd01d9757d3
C39 | sha | T5\cl1328_wf_origin\aux_28i_parent\records\checked.txt | aaf43b0d471d3e63987fe9a761e6039615a87d858b7cfe6bfac2c8939608b17e
C44 | sha | T5\cl1328_wf_origin\aux_28i_parent\PUBLIC_SOURCES.json | db63f73fe5ba152d0108557b7d11c6cca2d95865ac330da0ea46b54d960b5f19
C165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_WF241_CUSTODY_PC41_AM28.md | c19e2d8614b68016a928aa4b2251f9d2c016cba8671f71370c19320b96694945
C238 | sha | T5\cl1328_wf_origin\custody_pc41\HANDOFF_WF241_PC41_AM28_r2.md | eee77fd32509dac80cfd5e96c02a89165523c90c6d420a6ac3cf16ed387cfe6b
C1630 | sha | T5\cl1329_keyan11\b2_1226\null_core.py | 0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C3081 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_wfsummary28.json | 765f2a1ecf5b89f8205ea831f60e6abdd94a7730c1b02e1bf9a25dbf27287292
C3111 | sha | T5\cl1328_wf_origin\aux_parent_map28\HANDOFF_A23_PC41_PARENT_MAP28.md | e72aa7260d61f122e971da94a74c243f13359d4b291d7bb40feb349f59b0f4c4
C3112 | sha | T5\cl1328_wf_origin\aux_parent_map28\CLAIMS_HANDOFF_A23_PC41_PARENT_MAP28.txt | 6158e2d73ae509ae70828d965a5d3843d9dd4712c66f87db263ed553b8cd2e40
C3113 | sha | T5\cl_mainline_coord_resume_20261226\takeover\READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.md | 84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4
C3988 | sha | T5\cl1329_keyan11\aux_29m_a24\a24_m.py | ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702
C5251 | sha | T5\cl1329_keyan11\aux_29l\entry29l.py | fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a
C5311 | sha | T5\cl1328_wf_origin\aux_29l\site_only\records\writer_l.txt | e143bfa6eea79d4ec97e5ce238e1b930ebc7b367ee705a3d79b1a8e64f1014b7
C5411 | sha | T5\cl1329_keyan11\aux_29l_site\axis_nd.py | 3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4
C5441 | sha | T5\cl1328_wf_origin\aux_29l_envelope\site_wf01.py | 1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303
C7007 | sha | T5\cl1329_keyan11\aux_29m_a24\HANDOFF_A24_M.md | e9ed5cfb75d9502a4740c933949877f8c113f281cf3df546bf6155b579ff5cf3
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7016 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C7023 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A24_29M.md | 2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27
C7032 | sha | T5\cl1329_keyan11\aux_29m_a24\CLAIMS_HANDOFF_A24_M.txt | 01463685cfd687df74d4c5eba85b52d5ce6a5b1c6fa75e6a3b3c279ca4aa6a77
C7041 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A24_29M.txt | 48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4
C7059 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_LOCAL_GAPS_29P.md | 52056d9b50faed919bdc02ff373f277b635e7d3189100e10a3182bb684b8c164
C7063 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_LOCAL_GAPS_29P.txt | a34f849e063f5169bd07c162f37507edf8bed98c0254d7aa3ee2991659671b27
C7140 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C7153 | sha | T5\cl1328_wf_origin\p12_29h\records\source29h.txt | 27aee33fd1b0473d21323e92f6e40e814ea63364fc22ad4c3d1abfe4c96c50a5
C7158 | sha | T5\cl1328_wf_origin\p12_29h\anchor29h.py | 7e93391968e9fe3695081820ae207848de29f005e1b6dd8f4f76857b80c8eb4a
C7159 | sha | T5\cl1328_wf_origin\p12_29h\records\anchor.txt | 59167382bf8c428256d2ca4fac1588419ee2eb1b6213c9a1b635e3a9da3065cc
C7161 | sha | T5\cl1328_wf_origin\p12_29h\wire29h.py | b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d
C7181 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\HANDOFF_WF_A24_29P.md | 8763bfa11dcdb90f77cd5fa9c222a15196948e0f73118f28e01a57c3c3e8386f
C7182 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\CLAIMS_HANDOFF_WF_A24_29P.txt | 40faa54c2a599a55bc64d19a730423a64fe671ea0408e1737cc9c552b27a7e6c
C7195 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\AUX_QUEUE_29Q.tsv | 5d30a7d3abb3f69a33e346b145827fd42ed667d8c6f46f3c30295f7e5550b38c
C7198 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A23_PARENT_28I.md | fb7ba3bac196d94d2acd010229331db4dd71a3f8ff9b8b17236b5aecb3f12059
C7199 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A23_PARENT_28I.txt | a4d9d1bbd4bb45ad551c3801b2fe5fe0034bacaad8efc52642ea643bdc28ce8f
C7213 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\LIST_P.tsv | 5c4dc0062bd1d64307629d1e84ddd807293f78a88101f8b4922fc49710bfc9ff
C7400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_RESUME_29Q.md | 92ed1b2a01ec24b496785eaa6347b760f5d38cdb509b6468451ac4043d316de6
C7401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_RESUME_29Q.txt | a7834b704ff5fcc89a6f51ac3f87646a5235ec367d8d1ed4b012e9959d6cdedc
C7402 | sha | T5\cl1328_wf_origin\aux_28i_parent\HANDOFF_A23_PARENT_28I.md | 280d5f13a51f79f28b6e451ae4925f16f60854c3f49f4b69faa4d6967adc2af3
C7403 | sha | T5\cl1328_wf_origin\aux_28i_parent\CLAIMS_HANDOFF_A23_PARENT_28I.txt | 2b580c6248f7e7fa4de1fa3eac4bcbc27bab7186b0838591e168002725ff4d82
C7410 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\wf_a24_p.py | 59704c03cc865d0843e5198dd8de0dadf03585d3d6a6ecca47b62127ce8462c5
C7411 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.md | 2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e
C7412 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.txt | 19c31ecf9b932a93f9d22aa526828b3e520fab196d71b10a20b14f890e1ba7d6
C7500 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\DESIGN_Q.txt | a5d3a65ccd5db5c79c836d66fe509dc0a65e4210ea3f8e319c6c106e2b2af148
C7501 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\DESIGN_Q.txt | 04bb0f8b06839db6e7bded8776c850a009a05710767060a208d68403f4f441df
C7502 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\loader_q.py | e89276a9fb57a17f1ccb8914abb51626cf21e882a96ee3d7c0af747f37db5449
C7503 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\check_q23.py | 5177709cdb8a1e4ba7eddd5a7f47b9d2ea7c7bc5993286cc87b41fdcc994d791
C7504 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\PLAN_Q23.txt | 817fd0a39d1c745fd625e9187f3097fe609ccaf4c2cc70181143485f1841160b
C7505 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\records\check_q23.txt | 8c1c2f868f7f29ef4903a947c4bf3c27f295c172945e904a869394af864df7e4
C7506 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\records\outer_check_q23.txt | 1f9e91308fc8ed1be540650166669cc7996fe7340dcb4a6fceebd0ecac5a3fb7
C7507 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\join_q.py | b2fba72963e71711129142aba6098904e71d1a47ac2341ad5521df48bf42f4b1
C7508 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\DELTA_Q.txt | 6679625353e0b25f236403b92a7b6b24bc7df67a5f254e455d7c20d817e52177
C7509 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\join_wf_q.py | db24cfe3cca1bb0c1e5f49a95d6988fe9b92150220e76a4601c446fe3486afe6
C7510 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\LOCK_Q24.tsv | d40ed1bf3ebc8f6ef0ca85e971fa227bf07430d10de53772064f48d82006041f
C7511 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\LOCK_Q23.tsv | fad18986d7ef97356980851d0b879dc2aa1096d0a2548ed071a584d8b654a891
C7512 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\check_q24.py | 5ae9dd882f6af36df5c51546ea1d6a78ca2cb4d6b39ab944f592140743a9ad81
C7513 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\PLAN_Q24.txt | 44c94223e8c21ce081fc9b8881bd2d6dd215f08f7da6b5130710ed3dacef5804
C7514 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\records\check_q24.txt | 8adc61a5a28aedc66d2b83ecae517690bf809ae9bc08423ad93b43f7f9fbf226
C7515 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\records\outer_check_q24.txt | 6a1a90612163beb242892364cc361f0685b138820036b10dcd4513074fbad48f
C7516 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\records\calls1.json | 310de5c81d51b1bc987599b8f6039d100251fd209e953fc6e00f3f1ea9613d0e
C7517 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\records\calls2.json | 49b7d2d9f69b9c8cbf24748238b632ffe8da261500bd6bc3d30274b43abe0662
C7518 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\records\calls3.json | 5b69729a37e7ff7d8f3946d0734f59630c5234a7faec0c4f6fa1fbf450c5bf79
C7519 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\records\base_q.tsv | 5b9c47dc31aac0d7b6fe3424f8994b0145a5ee5ee494bd2daa03a9f3bcf2e6a0
C7520 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\audit_q.py | cb7e919eeed1a399032b612ce12746696bccc8e8f0513105a92d15f7c5bea9f7
C7521 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\records\audit_q.txt | b444d09aeee6fdefe7293bf20bee92310e4295d626b9445d74920fd9b832df3f
C7522 | sha | T5\cl1328_wf_origin\aux_29l_envelope\step_p\step_q\records\outer_audit_q.txt | 4a1093cbbaf82e8cd2b98ef0d9d7c27a8ce86f7bd9a1413a3d8904bc3c728f62
```
