# 29L　NDPNet 首格原域候选 v2 与受控收件 [C3700][C3759][C3760]

Tier 1 - 限原统计岗本机工件。旧 28G 次数不可复用。本单没有发站、实取或操作现有主线作业，候选待统筹核当次字节、原域权限和资源后独立下令 [C3700][C3701][C3800][C5114][C3768]。
Action: none

## S1　第零步和实际边界 [C3700][C3701][C3728][C3729]

本单旁证存在、末行通过，登记填后摘要、实算派单及旁证与来件相符。首段三格程序交接及回执、原账本适配与其交接已核。按第 07 版和 v4。旧完整入口需要九颗与额外输入，原单格适配要求已检查的输入。本人许可新用途，统筹只批工程准备，没有支持复用旧实发或扩读的原证。未见与派发理由相反的具体观察。首段结果沿用，未重做其他格 [C3202][C3519][C3725][C3726][C3727][C3734][C3735][C3736][C3737][C3738][C3730][C5126][C5100]。

**放行前实际待核。** 本件要求原岗可在原域内核已受理 28G 收件中对应六件输入的登记，并核同批六件本身。若当次权限不含该项，本候选不能发。没有把旧收件当成新授权，也没在本机查看该收件。旧收件的来源、保护与无改动仍须由原保管岗保证。当前环境的真实包装器及准入规则、机位、解释器、目录空位、CPU 亲和性和原物状态未在本次本机范围验证。真实请求只认另发工程令，不能凭文证通过执行 [C3700][C3800][C3730][C3732][C3733][C3755][C3759][C3760]。

## S2　候选及收件 [C3754][C3755][C3756][C3757][C3759][C3760]

**唯一候选。** 本目录 request_nd_v2.sh 和 receive_nd_v2.py，固定行政号 AUX29L-ND01。首版仅保留首证。候选从任务根目录启动和收件共用以下一条命令，禁止另调壳、探连、读回第二次或重发 [C3757][C3759][C3760]。

`python -IB -X utf8 cl1329_keyan11/aux_29l_site/receive_nd_v2.py AUX29L-ND01 5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5` [C3759][C3760]

请求与收件器的完整字节摘要在末表 C3759 和 C3760。十二个内嵌模块依次为 aux_i、aux_i_key、cells_j、reuse_j、cell_k、one_pass_k、entry29l、request_nd29l、ndp29l、old_draw、axis_nd、site_nd_v2。原抽只从 old_g 提取种子、两个抽次段和三个函数。工作体与壳按装配输出和隔离取回交叉核对。原程序路径常量只在程序内绑定。未运行旧入口、原表或其他模型 [C1641][C1714][C5125][C1939][C5124][C5123][C3709][C3710][C3734][C3731][C3742][C3754][C3755][C3741][C3757][C3765]。

- 原域工作位置为原任务目录的独立同级目录 AUX29L-ND01，模式 0700。只读旧收件的 inputs 对应六项，三颗 20261006、20261007、20261008 各取 seed.json 与 actions.jsonl 一遍，固定位置沿 job_g 的命名。逐件先对原设备、文件号、长度与时间标记，读取中同一字节流求摘要，读末复核文件及路径，正式归约前六项必须都符。不读旧历史量、身份表、旧输出或私有日志 [C3730][C3755][C3757][C3759]。
- 原三门取 gate.pass。按第一颗严格递增的原索引行序定轴，逐键核折及覆盖。原 5858 位置，原构造先两千再一万八千，逐颗 bootstrap.sha 须与整表相符。未过门颗保留在轴上。只解必要的 F0-29 臂和原布尔位，slots 和 outside 跳过元素计长度。动作核四种类型、合法 R 数与顺序位置，跨颗核长度与资格。沿同批原收件承接旧菜单及原 S 选择核验，不另解对象、S_action、动作误差或轨迹。旧收件身份不符即停 [C3730][C3731][C5126][C5127][C3734][C3742][C3755][C3758]。
- A25 对 N6 和 A27 共用一次投影，缺真位不造代理。NDPNet 原生上界 H 留缺，不从动作误差恢复。域内仅独占写汇总 summary.json 与回执 receipt.json 并核回，模式 0600。收件器仅接固定状态、原口真退、编号、时点及双流与请求一致性，不外传结果、逐窗、轴承诺或任何受限指纹。原口独占凭据 records/claimed_nd_site.json，在成功后另写 records/admin_nd_site.json。失败或状态不明不重发 [C3700][C3710][C3734][C3755][C3759][C3760]。
- 另两格只在相同原域和本批权限下接 receipt 的 axis 字段。axis_nd.restore(tuple(local_keys), record) 要求局部全键为互异非空字符串，按 Unicode 码点升序，不转数值、不改大小写。原序第 i 位对应排序后第 rank[i] 位，零起。恢复前核完整整数置换，恢复后核整轴承诺。签出时已比首颗轴和本地还原轴。仅留方案名、整轴摘要与整数置换，绝不写键值、物理身份、臂值或逐窗结果。接收方仍须独立核本格门、原抽与同批来源。未核两格实收 [C3754][C3755][C3761][C3765]。
- 资源沿 28G 固定环境。首句设备帮助，不用 GPU。可用内存门为 16777216 KiB，文件系统可用门为 10485760 KiB。亲和范围为 8、11、15、16、17、18、21、22，数值库单线程，低调度和低磁盘优先级。工作体超时 3600 秒，包装器 3900 秒。达到上限也不得推定已真退。两件候选与域内工作体的摘要见组包和增量记录 [C3732][C3756][C3757][C3759][C3760][C3765]。

## S3　验收计划、原输出和新增覆盖 [C3746][C3747][C3748][C3750][C3751][C3761][C3762][C3763][C3764][C3765]

**首版。** 计划先通过。使用内存文件替身及封装工作程序，人工三颗各 5858 行，按原两万抽与另一路百抽分块承诺核对，三门取首尾，核各项手算点及两端、缺 H、同次六件、两件回读和行政收件，十九个预定反例命中，退出零。原始输出 records/verify_site.txt，执行约二十四秒，整体验收约二十七秒，进程峰值工作集 1939132416 字节。只代表本机人造负载。首版人工文件接口没有真实 Linux 文件及系统钩子语义 [C3743][C3744][C3746][C3747][C3748][C3750][C3751]。

**增量。** 隔离进程观察首版装载后随机模块仍未载入，另版在原守卫前导入 NumPy 随机模块及两类生成器。原 Local、原输入承诺、process、execute、跳过段逻辑和前十件程序保持。新增计划先通过，首次输出 records/verify_v2.txt。按封装装入后安装真实审计钩子，核三位置两万抽与分位数可执行，未列文件事件拒绝。工作函数的原归约位置换人工供轴器，只验新增回执路径。全长人工流核最小解码、计数、两位及倒序重建，十三个预定拒绝命中，退出零。收件器仅换请求名与绑定摘要。本次未复跑旧统计、未调用实际包装器或模拟远端现场 [C3752][C3753][C3754][C3755][C3756][C3757][C3758][C3761][C3762][C3763][C3764][C3765]。

## S4　前提文件与命令扫描 [C3479][C3766][C3767][C3768][C3769]

原样附 records/session_site.json、records/audit_site.txt 和 records/premises_site.tsv。自用取页器从本会话本轮至截点共三页，含前段，一百零三条命令、二十七项新增，未命中破坏性或直连命令。前提逐行列支撑节、工具与背景。无本次站端命令、SSH 记录、现场读数或应到未到的点名普通件。未核实件不据此判定存在性 [C3479][C3766][C3767][C3768][C3769]。

手补命令扫描未穷尽的嵌套行为。生成件为原抽片段、两版请求和收件器以及差异。工具按自身绑定运行文证，隔离检查只装入内嵌程序并作本机人工验证。截点后为取页器后摘要、采集输出、扫描与底单、本文、相邻回执和 records/gate_end_site.txt。系统隐式库和会话内存编辑未逐条记录 [C3295][C3296][C3740][C3741][C3749][C3756][C3757][C3766][C3767][C3768][C3769]。

SUPERSEDED-OK pack_nd_site.py 组包草稿未运行，静读原末段替换后采用 assemble_nd.py 首次组包 [C3732][C3740][C3741][C3745]。
SUPERSEDED-OK site_nd.py 仅作原合成首证，保留原版与逐行差分，以 site_nd_v2.py 为候选 [C3739][C3755][C3758]。
SUPERSEDED-OK assemble_nd.py 仅作首次组包依据，签前候选由 assemble_nd_v2.py 在原包上增量装配 [C3740][C3756]。
SUPERSEDED-OK verify_site.py 原全规模验收保留，verify_site_v2.py 仅核新增边界 [C3746][C3751][C3761][C3765]。
SUPERSEDED-OK receive_nd_site.py 首次收件合成依据。唯一候选为 receive_nd_v2.py [C3744][C3760]。
SUPERSEDED-OK request_nd_site.sh 首次验收程序，唯一候选为 request_nd_v2.sh [C3743][C3759]。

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
C3709 | sha | T5\cl1329_keyan11\aux_29l\entry29l.py | fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a
C3710 | sha | T5\cl1329_keyan11\aux_29l\request_nd29l.py | 5c5593129b7b9fae4065afed89ca83c469b807e61b261de5d90da07e4581cbb3
C3725 | sha | T5\cl1329_keyan11\aux_29l\HANDOFF_AUX_29L.md | c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd
C3726 | sha | T5\cl1329_keyan11\aux_29l\CLAIMS_HANDOFF_AUX_29L.txt | 701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0
C3727 | sha | T5\cl1329_keyan11\aux_29l\records\gate_end_l.txt | e4ee404fbc32498ace0064dc35cf3eec2c168f630f0cdba4965c07b2e8653e85
C3728 | sha | T5\cl1329_keyan11\aux_29l_site\basis_site.py | 85d7d61a38f3f5d1224b0544002cf8ae82c656edea655f334143a1a59ac30d76
C3729 | sha | T5\cl1329_keyan11\aux_29l_site\records\basis_site.txt | f06385aefb8e6e6abb9ad3db080903902a1c22ed7a00910bb54304b757c61193
C3730 | sha | T5\cl1329_keyan11\four_tables_28g\job_g.py | 05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625
C3731 | sha | T5\cl1329_keyan11\four_tables_28g\old_g.py | 23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec
C3732 | sha | T5\cl1329_keyan11\four_tables_28g\pack_g_r2.py | df52972dad9c5ca137992b4b9c5208797e799c66acd54e48736fbfeb071139c4
C3733 | sha | T5\cl1329_keyan11\four_tables_28g\receive_g_resume.py | 4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01
C3734 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\ndp29l.py | a3f8cb3b2a90dff9c7759de52388689495bfa5e2c39d781893c3fded33771c64
C3735 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\HANDOFF_NDP_29L.md | dd69362835b334bdc7ca87dd97e35744130fefd5618a8056863bea70cff33a82
C3736 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\CLAIMS_HANDOFF_NDP_29L.txt | ae9cda52f218001594aa811db9fe95b3d883b9009e694646fc83e63d1548d380
C3737 | sha | T5\cl1329_keyan11\aux_29l_site\pre_site.py | c2636df066e369c3f7413305d1938421672359a3a31c8f67c7de64908b125845
C3738 | sha | T5\cl1329_keyan11\aux_29l_site\records\pre_site.txt | f6ef50aff5fe88bb228728076144742738ebf9130c1729a994b941785184551d
C3739 | sha | T5\cl1329_keyan11\aux_29l_site\site_nd.py | cdea23a3874f09a256c5a354699335b8494ac876f2476198db22b5a704b5435a
C3740 | sha | T5\cl1329_keyan11\aux_29l_site\assemble_nd.py | 094f162c5e87028748dcd156464d7a11e03c0ef6cb16216bb17fb53c8f0359c2
C3741 | sha | T5\cl1329_keyan11\aux_29l_site\records\assemble_nd.txt | 95ba2953c98950e07e7c51f214b7c6ccef259bb2c7440343d247e3cc3a5f2c15
C3742 | sha | T5\cl1329_keyan11\aux_29l_site\old_draw.py | 019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f
C3743 | sha | T5\cl1329_keyan11\aux_29l_site\request_nd_site.sh | 1099eeb2a46ed19b51f4a2be69f2c73707a52a352c5ca33bc078c3c836c4ba1c
C3744 | sha | T5\cl1329_keyan11\aux_29l_site\receive_nd_site.py | b857cb61fb982e614cae51d8aa713b09c784362484fa5251f667116538c2d193
C3745 | sha | T5\cl1329_keyan11\aux_29l_site\pack_nd_site.py | 3cf7c783e83b9c7ee853a05c49f35d74c40176b298038651ffa2053298aaccca
C3746 | sha | T5\cl1329_keyan11\aux_29l_site\verify_site.py | 76755b4f207a61aa6a02ea401d08413886eaa1f6f21fc45002e1e9dacaf1cbb1
C3747 | sha | T5\cl1329_keyan11\aux_29l_site\PLAN_ND_SITE.md | 6b17ef29836dfd80af5e6a75dfb1e460aaf3f8e08ab3af2535f36c22a467522f
C3748 | sha | T5\cl1329_keyan11\aux_29l_site\CLAIMS_PLAN_ND_SITE.txt | a5483ffd3bff38fa26c35fbbb02f95ec580b0979592c7c69a5fca694f69c3217
C3749 | sha | T5\cl1329_keyan11\aux_29l_site\gate_site.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C3750 | sha | T5\cl1329_keyan11\aux_29l_site\records\gate_plan_site.txt | d94b5198c0ac783fb6ccadb90503d7eb4777a9a72dbdaf75e1ab42de1c68574a
C3751 | sha | T5\cl1329_keyan11\aux_29l_site\records\verify_site.txt | 95f2317d7313c9f64770a62be2cbddc8145d2ad46ba38403eb60bb3b111c6fb3
C3752 | sha | T5\cl1329_keyan11\aux_29l_site\cold_nd.py | 33775fc00a1c214593f967b88ef1cc1e4045689e26284dd2217607b3d63613f8
C3753 | sha | T5\cl1329_keyan11\aux_29l_site\records\cold_nd.txt | 3d42b6e0f5106224d59d622dd4d86f759f984879e13614834f6cf6477a39a91d
C3754 | sha | T5\cl1329_keyan11\aux_29l_site\axis_nd.py | 3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4
C3755 | sha | T5\cl1329_keyan11\aux_29l_site\site_nd_v2.py | 2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0
C3756 | sha | T5\cl1329_keyan11\aux_29l_site\assemble_nd_v2.py | 43bea12df03504daa2a61ec5c6be99225590a59e7431a45be352c17517c80351
C3757 | sha | T5\cl1329_keyan11\aux_29l_site\records\assemble_v2.txt | b19923803879af439e8908d11d98b11bc89dda1cb329569d2c71544437040e64
C3758 | sha | T5\cl1329_keyan11\aux_29l_site\records\site_v2.diff | 5231e575de8ea55e17380ba196645db42bdf8986b4755111a98de2755b610f9b
C3759 | sha | T5\cl1329_keyan11\aux_29l_site\request_nd_v2.sh | 5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5
C3760 | sha | T5\cl1329_keyan11\aux_29l_site\receive_nd_v2.py | e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66
C3761 | sha | T5\cl1329_keyan11\aux_29l_site\verify_site_v2.py | f0960abebabd6c25854a79be3c90c107413ae9616bd6a4f30e65ffd542208035
C3762 | sha | T5\cl1329_keyan11\aux_29l_site\PLAN_ND_DELTA.md | 2e3bcfd47d2121f33cf2dd2cc8ab6714d2a51720ab56a50d526682ff3dcc7255
C3763 | sha | T5\cl1329_keyan11\aux_29l_site\CLAIMS_PLAN_ND_DELTA.txt | 348e90de953a9ba9f5041d5074bf1b65160efa346ac60109eaa59690b9e1bb39
C3764 | sha | T5\cl1329_keyan11\aux_29l_site\records\gate_delta.txt | c66a297b603213fa52b219464ebc334f99507d8cf996e3d73eab360d166e4eec
C3765 | sha | T5\cl1329_keyan11\aux_29l_site\records\verify_v2.txt | 3963f6d0483a2b125b7a534907dc1582dbcdc7895e430d938beaed0e10cb778f
C3766 | sha | T5\cl1329_keyan11\aux_29l_site\records\session_site.json | e8589dff9c521f8ba174b5d765632b9754229dca12fede8900bd8fea61f4f8c1
C3767 | sha | T5\cl1329_keyan11\aux_29l_site\audit_site.py | 37ef211c20d42639f95c8aed233620a4990f16a25f944d248e7665f184864895
C3768 | sha | T5\cl1329_keyan11\aux_29l_site\records\audit_site.txt | 6eee6fa76f3c483ce1ed301f98ab3b8539f9f193f97bfa01ef6443582c25bec1
C3769 | sha | T5\cl1329_keyan11\aux_29l_site\records\premises_site.tsv | b75778c2def1d284166604db6093f9e3b84e6a61ac41d29e505cdc15e9029098
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C5100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_SEPARATE_CELLS_29C.md | 017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0
C5114 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_29l.json | 6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df
C5123 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\one_pass_k.py | fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c
C5124 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C5125 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C5126 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C5127 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
```
