# P06　开发 06 部署依据、未发取证请求与本机补版交接 [C6800][C6801][C6830]
Tier 1 - 静态文件一致只能说明当时版本。若据此认定原始出处或实际加载，后续核验会失去独立依据 [C6851][C6852][C6858][C6859][C6886]。
Action: none
台北 2026-12-29 12:22。交原统筹。已有 15 件包内软件的历史部署版本对应，控制根后来建成，四件包外有两次同版观察。现有限定材料尚不能证明同次全套部署、包外签发或独立安装出处。只交未发工程候选，原真实权限不变。未接站、未查磁盘实物、共用试验日志或科研输入，无评分、实权、部署、在跑作业操作、支出及另转 [C6850][C6851][C6852][C6919][C6920][C6929][C6970][C6971][C6988]。

## 0　第零步、依据与范围 [C6800][C6801][C1800]
原单 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363 [C6800]，回执 60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9 [C6801]。按第 07 版 research-core、research-analysis 及纪律 v4，首核 step0_next29l.py 的记录在相邻 29k/records/step0_next29l.txt。末行及填时后摘要均符。第 1 项和共同条款 16 个原摘要已核，统筹对首支的核收范围与本岗回执一致，未见具体矛盾。原件均保留，未复跑旧项。补令摘录及前次终端退出见本目录 records/ORDER_29L_R2.txt，已再核相邻原单 [C13][C27][C4038][C6802][C6803][C6854][C6855][C6856][C6910][C6857][C6858][C6804][C6805][C6830][C6905][C6906]。
工作根为 T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l。本文及新版在其 control_list_r2 下。以下行政对应见上层 records/accept_next29l.txt 第 89 至 202 行。该文件整体在第 204 行停于首例，不能视为整轮验收通过。新版验收见第 3 节 [C6815][C6816][C6891][C6978][C6840]。

## 1　历史部署与签发范围 [C6800][C6851][C6852]
**包内。** 以 01_s06_f3.in 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd [C3206] 的已登记成员、独立候选参考 P06_REFERENCE_29H.json 和 runtime06.py 原名单为准。原部署程序 d03_scoring_r3.sh 3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230 [C5040] 的 1696 至 1720 行与第 12771 号已验请求中的清单及 24 项按顺序全符。该号于台北 2026-12-29 10:10:06 留下 ALL_LISTED_MATCH。逐个软件的相对位置、绝对位置、部署表行号、原请求序号和完整摘要见首次核对第 105 至 151 行，15 件均能回到原模板。只取原软件表及既有行政结论，未重开成员或解包 [C4063][C4607][C6860][C6861][C6865][C6879][C6911][C6912][C6914][C6915][C6916][C6917][C6918][C6919][C6931][C5060][C5313][C4460][C4461]。
旧走查的部署行有完成说明和单测引用，其中 06 的证据为单测记录。部署脚本可定版本，旧核对能证明列名文件在观测时相符。上述证据仍不能代替原部署操作者和安装签发方的独立凭据，也不证明实际装载 [C5043][C5045][C6939][C6940][C6919][C6859][C6887]。
**控制根。** 第 12771 号当时缺末两级。第 12773 号 10:23:12 至 10:23:13 在原父锚下建成两级，按原程序核属主、私有模式和身份。第 12774 号 10:24:32 至 10:24:33 只支持当时的卷对应。故 12771 的包内证明早于建根。已核的行政底单报告身份核对结果，未用此次观察倒推当时两组设备号与节点号。现时对应待核 [C6913][C6920][C6932][C6933][C6934][C6935][C6863][C6864][C6866][C4430][C5510][C5517][C4506][C5715]。
**包外。** 第 12775 号 10:38:52 至 10:38:53 的四组位置、长度和摘要用于检查变化。对照第 12803 号 12:01:06 至 12:01:07 首支，cl149_gate、cl131、cl131.common、cl131.scoring 的路径、实址和摘要均对应，首支另核原长度。完整四行在首次核对第 173、176、179、182 行。仍缺原发行或部署一方的四件原版本及主机路径对应，不能用两次读数互签 [C6936][C6937][C6925][C6926][C6927][C6928][C6862][C6867][C6888][C5809][C4617][C4618][C5182][C5211][C5215]。
**安装出处单列。** 首支原件保留原请求、两流及元记录。仅为 13 件的安装候选。Python 3.10.22 取自安装头，NumPy 2.2.6、h5py 3.16.0 取自安装元数据。解释器、NumPy 入口与原扩展三件吻合旧锁，四件包外仅核连续性。另六件是 h5py 入口、解释器头和两个库各自的 METADATA 与 RECORD。库内指定文件的长度和摘要由原程序核过，不能独立证明头文件和解释器同一发行，也不能证明库内记录来源。仍需安装或发布方提供可独立核回的主机环境、解释器别名与版本、两库版本和已列文件出处，尤其 h5py。新增请求不再读这九件安装文件 [C5190][C5210][C5211][C5212][C5213][C5214][C5215][C6938][C6921][C6922][C6923][C6924][C6929][C6941][C6942][C6889][C6859]。

## 2　实际接口、未发范围与独批 [C6800][C6852][C6853]
仅在统筹仍需控制根和 19 件源码同次取证时另审。原口软件请求候选 P06_DEPLOY_DELTA_29L_r2.sh e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a [C6836]。从 T5 的拟议命令为 `python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh --timeout 90`。沿前次原口短请求的时长建议，尚未分时、编号、核发或执行。若已有同等独立原证，直接用原证。此取证也无法补签历史安装出处 [C3895][C5180][C6943][C6944][C6957][C6850][C6851][C6859][C6970]。
首句只取帮助，禁卡，隔离 Python 用户环境，按已列父目录逐段持柄，不列目录、不导入业务。核控制根父锚与两级私有身份，只读 15 件原包内 Python 文件与 4 件原包外 Python 文件，分别校验原版本和记录观测。关闭前核文件及路径身份变化。分时读取加前后核对，不能保证文件系统原子快照。完整时仅回 DEPLOYMENT_OBSERVATION_ONLY，退 0。缺件、内部不符或错误退 5 并报 HOLD，前置失败可能无帧，保留原退后停报 [C6930][C6945][C6946][C6947][C6948][C6949][C6950][C6984][C6985][C6836]。
上层 read_delta29l.py f6947a1b0b27db2325f021f545de3f0c20785fa780482757d7c0b6a57c5dde2f [C6814] 的 receive 接已在外层独核的 stdout、stderr、真实退出及独立参数。主机沿首支旧锁，控制根用 06 模板，父锚用原建根稿，inner 用独立参考，outer_paths 用原四件位置，prior_outer 仅取第 12775 号变化对照。historical_ids 只接第 12773 号独立核回的 control1、control2 顺序身份，未给保留 IDENTITY_PENDING。原通道的站点、原始请求、核准、实退和双流绑定仍须外层独核。回传至多 STATIC_OBSERVATION_ONLY。包外变化即拒，相同只记 CONTINUITY_ONLY [C6872][C6873][C6874][C6951][C6952][C6953][C6954][C6960][C6961][C4063][C3206][C4430][C5182][C5809][C5510]。
29K 的 bind29k.py 仍需统筹另核部署原证及其独立摘要，独立给出 REVIEWED_ENV_29K.json，连同首支原字节和两份外给摘要才能定稿。同次静态观察或首支摘要不能自行改名顶替。未生成独核件、实发装载脚本或授权凭据，后段同环境装载和实际评分进程仍分别待证 [C5042][C5180][C5181][C6885][C6886][C6887][C6858]。
- 01_s06_f3 仅开发 06 判定，须单独由本人批准，本单未给。共用日志由统筹持有 [C6881][C6986][C4622]。
- 02_s06_score 待 01 核收并有同颗 F3 及装批结论，06 评分另批 [C6882][C6986]。
- 03_s07_f3 按原顺序接 02，07 判定单独获批才可做，不能沿用 06 采集器 [C6883][C6880][C6986]。
- 04_s07_score 接 03 的同颗 F3 与装批结论，07 评分另批。四笔各自按新双卷线在临发时实测，旧值不作发前凭据 [C6884][C6880][C6986][C6987][C4622]。

## 3　验收计划、首拒与修订 [C1800][C6830]
初版计划 4295f2d5ef77535f6d47e2b5e54f7b0ad127439a134591f9f9fd683228a7304e [C6820] 第 11 至 14 行所列四项按原预期保留，相邻回执 ce1b8097841e6e780ecc46d10225e875569be094f1bda0560cae2508a5fb4a0d [C6821]。原检查 accept_next29l.py 4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05 [C6815]，首次输出 1be56697863fd7a9a24c6c89c17ec6f07ff2b927693f1d553bc9082a69f7dabc [C6816]。原候选 a968c7455a009c613512c632aace4b6ce026004f9cf14c7c9013b7dd7be84660 [C6813] 首个正例为 (0, False, True)，本机核对退 1。此前行政比对可定位，第一个手例未过，其余未跑 [C6891][C6901][C6902][C6903][C6904][C6978]。
原始诊断 diag_frame29l.py 与输出、补令后 raw_objects.py 和 compare_raw.py 的输出分别留存。原 controls 内层为元组，手算对象为列表，其余字段和全部原 JSON 字节相同。统筹只准补这一处，差异 records/DIFF_29L_R2.txt 7cd48b2c61234ce30279862a3c4e1025ef6ad2e3f60aebd1f06856ad9c130c75 [C6835]。第 167 行显式返回内层列表，内部仍按元组查重，原手算对象、来源、检查与判据不变 [C6817][C6818][C6830][C6831][C6832][C6833][C6834][C6890][C6892][C6893][C6894][C6895][C6896][C6897][C6907]。
本目录 PLAN_LIST_R2.md 667ddbd737bb4eeb39fd87e2967313874a441d9c10cc9191db57d8a94a7bf3cd [C6838] 第 11 至 15 行及 CLAIMS_PLAN_LIST_R2.txt 95f8b7d2fdceef09f5eff0baeaf0db00fe28070577c94b2a025ece9c44d589aa [C6839] 在运行前通过。accept_list_r2.py ccb719d4abf8de4faf6ce2a7727a5dc69a0e6ded9b9c37c1c084d78d8adc8da7 [C6837] 只接原测试第 327 至 481 行和新增差分核，不再执行原行政核对。原样本、正例和单变反例均见计划。首轮新版输出 records/accept_list_r2.txt 6631984118ccd6806d0a9722df60099762a837a280d392aba7ac25a7cf42b8a0 [C6840]。共 58 项逐项合预期，别名和包外漂移拒收，缺创建身份只到待核。候选单行差分、两份原帧与新帧字节、程序前后摘要均核符。通过只限本机替身，无现场读数 [C6898][C6899][C6900][C6908][C6955][C6956][C6957][C6958][C6959][C6960][C6961][C6962][C6963][C6964][C6965][C6966][C6979][C6980]。

## 4　前提文件与命令扫描 [C1800][C6841][C6842]
原样附本岗 scan_next29l.py d570dcdab61ca1b06dee029f8f53527f0127f3d1c5206d4c2e5ffa46b4d98209 [C6841] 及 records/scan_next29l.txt ea22fd49ab09827c1869569e7331475ce6f1345205810a17007031cdad788dd6 [C6842]。来源为本人会话首次出现本单的字节 206479648 至快照长度 211600284。56 条工具输入，三处词面命中均为原入口限制表达式名 RM 或相关摘录。无对应删除命令。第 67 至 160 行逐件标前提、背景和工具。按文件名首次提及加人工映射，非系统打开追踪。第 161 至 165 行补动态路径、原记录、文证内部读取和快照后本机复读、交接、文证、摘要。本轮无新站端命令或行段。第 1 节原时点限历史，旧 12803 请求正文 1 至 183、标准输出第 1 行、空错误流及元记录仅为本机原行政依据。缺证指本单未取得独立凭据，不声称其他目录中不存在，未列目录 [C6967][C6968][C6969][C6970][C6971][C6972][C6981][C6982][C6983][C5210][C5211][C5212][C5213]。
本机工具另列。第一次摘录在 JS 正则字面量解析时停止，原调用、输出和诊断见上层 records/raw_helper29l.txt。原因与新旧差异见 records/DIFF_HELPER_29L.txt。仅去掉多写的一个反斜线，原范围不动，另版一次的摘录在 records/helper29l_r2.txt。第二次只显示缓存，未加载原单直接文本，出现 undefined。原工具返回照录于 records/CACHE_FIRST_29L.txt，诊断 records/raw_cache29l.txt 和差异 records/DIFF_CACHE_29L.txt 留存。只先载入同一原单，原显示一次的输出为 records/cache_r2.txt。两处均未改变任何原件、交付判据或检查脚本 [C6806][C6807][C6808][C6809][C6810][C6811][C6812][C6823][C6824][C6825][C6826][C6827][C6828][C6829][C6973][C6974][C6975][C6976][C6977]。

SUPERSEDED-OK P06_DEPLOY_DELTA_29L.sh 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6813][C6830]。
SUPERSEDED-OK accept_next29l.py 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6815][C6830]。
SUPERSEDED-OK accept_next29l.txt 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6816][C6830]。
SUPERSEDED-OK PLAN_ORIGIN_29L.md 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6820][C6830]。
SUPERSEDED-OK CLAIMS_PLAN_ORIGIN_29L.txt 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6821][C6830]。
SUPERSEDED-OK raw_helper29l.txt 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6808][C6830]。
SUPERSEDED-OK DIFF_HELPER_29L.txt 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6809][C6830]。
SUPERSEDED-OK helper29l_initial.js 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6810][C6830]。
SUPERSEDED-OK helper29l_r2.js 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6811][C6830]。
SUPERSEDED-OK helper29l_r2.txt 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6812][C6830]。
SUPERSEDED-OK cache_initial.js 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6827][C6830]。
SUPERSEDED-OK cache_r2.js 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6828][C6830]。
SUPERSEDED-OK cache_r2.txt 按原令留存的原件、工具或首拒，原手例只复用固定段，本轮仅交修订候选 [C6829][C6830]。

SUPERSEDED-OK P06_REFERENCE_29H.json 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4063][C6800]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4622][C6800]。
SUPERSEDED-OK P06_P09_ORIGIN_29K.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5042][C6800]。
SUPERSEDED-OK HANDOFF_P06_29K.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5180][C6800]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29K.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5181][C6800]。
SUPERSEDED-OK P06_BASE_29K.sh 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5182][C6800]。
SUPERSEDED-OK P06_BASE_ONLY_29L.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5190][C6800]。
SUPERSEDED-OK meta.json 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5210][C6800]。
SUPERSEDED-OK stdout.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5211][C6800]。
SUPERSEDED-OK stderr.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5212][C6800]。
SUPERSEDED-OK request.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5213][C6800]。
SUPERSEDED-OK recv_base_29l.py 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5214][C6800]。
SUPERSEDED-OK recv_base_29l.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5215][C6800]。
SUPERSEDED-OK ssh_log.py 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C3895][C6800]。
SUPERSEDED-OK 01_s06_f3.in 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C3206][C6800]。
SUPERSEDED-OK runtime06.py 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4607][C6800]。
SUPERSEDED-OK HANDOFF_P06_OUTER_29I.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4617][C6800]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_OUTER_29I.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4618][C6800]。
SUPERSEDED-OK check_outer.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5809][C6800]。
SUPERSEDED-OK d03_scoring_r3.sh 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5040][C6800]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5043][C6800]。
SUPERSEDED-OK WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5045][C6800]。
SUPERSEDED-OK P06_PATHS_MANIFEST_29I.sh 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5060][C6800]。
SUPERSEDED-OK receive_c.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5313][C6800]。
SUPERSEDED-OK HANDOFF_P06_COMPONENTS_29I.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4460][C6800]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4461][C6800]。
SUPERSEDED-OK HANDOFF_P06_CREATE_AND_MEASURE_29I.md 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4506][C6800]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5715][C6800]。
SUPERSEDED-OK check_make.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5510][C6800]。
SUPERSEDED-OK check_measure.txt 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C5517][C6800]。
SUPERSEDED-OK P06_DIRS_29I.sh 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4430][C6800]。

```claims
C6800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363
C6801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_NEXT_29L.txt | 60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9
C6802 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\step0_next29l.py | 4bc05c516f91ed0740fc74f3cb9a04d212e9346379b181f9fa18494226323d52
C6803 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_next29l.txt | 79a15b5f4129de8c7fab3623e63642af712f24284f83271ccb85553458e86af2
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4063 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0
C4622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C5042 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d
C5180 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36
C5181 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\CLAIMS_HANDOFF_P06_29K.txt | 6c04330c17abdaee76163fff447708c8bf21e1b917027b4d78fdc9af492a5df4
C5182 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7
C5190 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_BASE_ONLY_29L.md | 2a41a2f2b1f427f337f31f89a967f1f150db1231f8becac0f655c2f244b78a3b
C5210 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\meta.json | f45b55e65d32594e44f7287496abf4f28766d11cd21f0666c0e7ee6c7421c9c3
C5211 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\stdout.txt | 2c2d8c1ab6b0e74c34ee4438e68b94c0cddaed38b940a637250a6473cdc22374
C5212 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C5213 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\request.txt | 89f15aca57804139a6f114eee91e7082db0f41f934c5db5268680bf5a7622d3c
C5214 | sha | T5\cl_mainline_coord_resume_20261226\takeover\recv_base_29l.py | 711d5597c2cd590c5380ed3ed273fcc35c6065122d3aae38950661101ca80c5d
C5215 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\recv_base_29l.txt | f12cb4375412acf34b0a593905b72d9e241319eac7f3a39956ebda8dcb9d097e
C6804 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384
C6805 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\CLAIMS_HANDOFF_P06_BASE_29L.txt | d2ec1c4190dfa1713c38c29a5dd2aaa9bc5e86a64ed2f3a80c47c8771bbb6bb0
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C4617 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d
C4618 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\CLAIMS_HANDOFF_P06_OUTER_29I.txt | 114c8cb451922e7f8fb175e112209660efefbc08ece255d0964eb4c43d50cc20
C5809 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\check_outer.txt | b198c8d884d393b9ca129751170b1bef6b62b661e9f26a0e4b32dfd9c495b241
C5040 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230
C5043 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C5045 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
C5060 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_PATHS_MANIFEST_29I.sh | b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50
C5313 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 0e2bdd9f108ca84d9b0c29219d5e30ac122d32b17a098ca0042de203a242cb7a
C4460 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_COMPONENTS_29I.md | a0027dae60e89beec915b34fc56154e6f505df6ce7c181379ecf8a2c5611a135
C4461 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt | 591937afcb76817e0c7f0c6b0ce799fd132aec7c0ae6a259c80680844f9495e6
C4506 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_CREATE_AND_MEASURE_29I.md | 3952af60ff4d459272e76be146b5fa3da48e2f0bc7fa417705528266be576409
C5715 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt | 8054b4b38d38e1b1002bf96e71ff0da29b88fe22b073d325d2d7d3adb31eca8f
C5510 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 207d3a86c16f9ec96f96a9c9c5662bb26c5c17662d1d03c4ba0033333f7f85fd
C5517 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | e509b65e70b5e27bdc83a2410ac8a4c8ab75b1f3ad9c01ede011ec26972e2150
C4430 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7
C6813 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\P06_DEPLOY_DELTA_29L.sh | a968c7455a009c613512c632aace4b6ce026004f9cf14c7c9013b7dd7be84660
C6814 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | f6947a1b0b27db2325f021f545de3f0c20785fa780482757d7c0b6a57c5dde2f
C6815 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\accept_next29l.py | 4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05
C6816 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 1be56697863fd7a9a24c6c89c17ec6f07ff2b927693f1d553bc9082a69f7dabc
C6820 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\PLAN_ORIGIN_29L.md | 4295f2d5ef77535f6d47e2b5e54f7b0ad127439a134591f9f9fd683228a7304e
C6817 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\diag_frame29l.py | 10764c053e9729f5c2f98ad1b1d317eb655d31e7114367506e70a1008dd1feae
C6818 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\diag_frame29l.txt | 80a76adc5a5157a4236d366aca379c5389395f4ea7989ab75ca80095233399b3
C6821 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\CLAIMS_PLAN_ORIGIN_29L.txt | ce1b8097841e6e780ecc46d10225e875569be094f1bda0560cae2508a5fb4a0d
C6806 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\ORIGIN_NEXT_29L.txt | e6c53542301286a246d6debfb3abfee794156fe097bcc982721b206c1206d1d2
C6807 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\raw_helper29l.py | 365b03f6823464aa2fdb4ae5c49188ae27f0571e917ddf496a1c59a1d6d6468d
C6808 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\raw_helper29l.txt | fa368e776076412072819c2da2edd4bc4f93e32e097d76d6adcdd87f6d8896a9
C6809 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\DIFF_HELPER_29L.txt | 8e8e7d495d38e6c0e5c3f7e5c55fff0bae6f7e784d8ac459da7582bc1fdd3787
C6810 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\helper29l_initial.js | 9d56b7d2c5effd1f772dde658fa6fe013161a82f6ae9d5dcfd65c6452e4ccd82
C6811 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\helper29l_r2.js | 7621d5f38668b4d45d2b7bac75ed7474fe04912dd96255e282e675d443b10df3
C6812 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\helper29l_r2.txt | 1424b439209fcdbf3d1bfafa8df0a24a91087342a66a0ebb00bbfc4b4333e079
C6823 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\raw_cache29l.py | 3267080ce36b3af146795cde04e1d1a5a82672f3e445231636cba59454745c94
C6824 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\raw_cache29l.txt | 3aeef9164b0e865c6f1bd6cdf46c0527bf4e494d6eaa437ab8774e8354a6c6ba
C6825 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\CACHE_FIRST_29L.txt | eacb1cee81efbac149019354cd3c9950f28d773aaf71a702bfca37c07ddad854
C6826 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\DIFF_CACHE_29L.txt | 79952241db18a9269b22149eb880007f8433d60ad9bb55ffd874fb93360399e9
C6827 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\cache_initial.js | 2b2b8d783cc1dd3c1530ca9c0e5d63ec7babc9ff61458acd64344d1ab7a463d3
C6828 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\cache_r2.js | f4f554a6169de5efbba9655c7a6604ae4630b105f2de0d64bac0a9620fc989c6
C6829 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\cache_r2.txt | f43dd1cc65c30c68ec9c600ea6f573b9b148bd9379aa4f75067f0468102f8a1c
C6830 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\ORDER_29L_R2.txt | 68c1bdcffb0e1887ec14196ae6b81ab546050e5487436b2349d9d8d496359c4a
C6831 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\raw_objects.py | a72fd6218d4d0f1aedab7bc127c11dc4331401d760de2a8296bcdcb7772a5733
C6832 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\raw_objects.txt | b0b72f4b75f66996e4bb10153aca54cd94c66dfbfdf1ba0ab55488e57cf271c3
C6833 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\compare_raw.py | d7dee2c9870b9edc88caf6897acb0b02e1278d6d8436ad3d1bfacb172e0a8762
C6834 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\compare_raw.txt | 8138f90e1699ff6f1e6346a36d7f425aa1f501a11422a033150b8cadfb776382
C6835 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\DIFF_29L_R2.txt | 7cd48b2c61234ce30279862a3c4e1025ef6ad2e3f60aebd1f06856ad9c130c75
C6836 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a
C6837 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\accept_list_r2.py | ccb719d4abf8de4faf6ce2a7727a5dc69a0e6ded9b9c37c1c084d78d8adc8da7
C6838 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\PLAN_LIST_R2.md | 667ddbd737bb4eeb39fd87e2967313874a441d9c10cc9191db57d8a94a7bf3cd
C6839 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\CLAIMS_PLAN_LIST_R2.txt | 95f8b7d2fdceef09f5eff0baeaf0db00fe28070577c94b2a025ece9c44d589aa
C6840 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 6631984118ccd6806d0a9722df60099762a837a280d392aba7ac25a7cf42b8a0
C6841 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\scan_next29l.py | d570dcdab61ca1b06dee029f8f53527f0127f3d1c5206d4c2e5ffa46b4d98209
C6842 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\scan_next29l.txt | ea22fd49ab09827c1869569e7331475ce6f1345205810a17007031cdad788dd6
C6850 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 4 | contains "限各自前单所引普通源码"
C6851 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 5 | contains "若没有历史部署证"
C6852 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 5 | contains "不能用自己的待验输出当预期"
C6853 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 5 | contains "四笔审批分列"
C6854 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_next29l.txt | 3 | contains "C6801 last observed RESULT: PASS"
C6855 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_next29l.txt | 4 | contains "draft sha256 after fill"
C6856 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_next29l.txt | 44 | contains "RESULT: PASS"
C6857 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\recv_base_29l.txt | 25 | contains "INSTALL_CANDIDATE_ONLY"
C6858 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\recv_base_29l.txt | 75 | contains "Narrow install only, no approval"
C6859 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 22 | contains "安装树内记录不能单独证明来源"
C6860 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | 2 | contains "PC_REFERENCE_ONLY_NOT_ISSUED"
C6861 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 18 | contains "INNER ="
C6862 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 21 | contains "OUTER ="
C6863 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | 9 | contains "45501673"
C6864 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | 87 | contains "0o700"
C6865 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 51 | contains "ALL_LISTED_MATCH"
C6866 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 40 | contains "CREATED"
C6867 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\check_outer.txt | 38 | contains "no independent pin"
C6868 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\P06_DEPLOY_DELTA_29L.sh | 94 | contains "def snapshot(fs)"
C6869 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\P06_DEPLOY_DELTA_29L.sh | 132 | contains "private"
C6870 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\P06_DEPLOY_DELTA_29L.sh | 160 | contains "inner_digest"
C6871 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\P06_DEPLOY_DELTA_29L.sh | 166 | contains "DEPLOYMENT_OBSERVATION_ONLY"
C6872 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | 13 | contains "def receive("
C6873 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | 53 | contains "IDENTITY_PENDING"
C6874 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | 54 | contains "CONTINUITY_ONLY"
C6875 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\accept_next29l.py | 352 | contains "class Tree"
C6876 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\accept_next29l.py | 480 | contains "new synthetic cases"
C6877 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\accept_next29l.py | 260 | contains "BEGIN 15 REGISTERED SOFTWARE JOINS"
C6878 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\accept_next29l.py | 308 | contains "PROVENANCE only 3 historical byte locks"
C6879 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 88 | contains "d03_scoring_r3.sh"
C6880 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 8 | contains "首步的采集器不得当其他三步使用"
C6881 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 27 | contains "01_s06_f3"
C6882 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 28 | contains "02_s06_score"
C6883 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 29 | contains "03_s07_f3"
C6884 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 30 | contains "04_s07_score"
C6885 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 25 | contains "deployment_sha256"
C6886 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 26 | contains "不得把 A 或 B 回传改名充作独立签认"
C6887 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 32 | contains "SIBLING_ONLY"
C6888 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 157 | contains "continuity checks only"
C6889 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 18 | contains "未把本次观测当作此前独立锁定值"
C6890 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\ORDER_29L_R2.txt | 2 | contains "被验程序显式返回 list"
C6891 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 204 | contains "CASE positive.full observed (0, False, True)"
C6892 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\raw_objects.txt | 33 | contains "[(44, 102), (44, 103)]"
C6893 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\raw_objects.txt | 34 | contains "[[44, 102], [44, 103]]"
C6894 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\compare_raw.txt | 17 | contains "byte equality of the complete original frames observed True"
C6895 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\compare_raw.txt | 20 | contains "RESULT: PASS"
C6896 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 167 | contains "control_ids=[list(pair) for pair in controls]"
C6897 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 131 | contains "value[:2] not in controls"
C6898 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\accept_list_r2.py | 111 | contains "one substitution strictly by byte"
C6899 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\accept_list_r2.py | 131 | contains "original case block C6815 L327-481"
C6900 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\accept_list_r2.py | 135 | contains "unchanged wire vs both original complete frames"
C6901 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\PLAN_ORIGIN_29L.md | 11 | contains "R1　accept_next29l.py"
C6902 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\PLAN_ORIGIN_29L.md | 12 | contains "R2　accept_next29l.py"
C6903 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\PLAN_ORIGIN_29L.md | 13 | contains "R3　accept_next29l.py"
C6904 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\PLAN_ORIGIN_29L.md | 14 | contains "R4　accept_next29l.py"
C6905 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\raw_objects.txt | 3 | contains "last observed RESULT: PASS"
C6906 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\raw_objects.txt | 4 | contains "draft sha256 after fill:"
C6907 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\DIFF_29L_R2.txt | 4 | contains "查重"
C6908 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\DIFF_29L_R2.txt | 5 | contains "第 327–481 行原块"
C6910 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 89 | contains "assigned hashes observed 16 expected 16"
C6911 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 92 | contains "01_s06_f3"
C6912 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 93 | contains "(15, 4)"
C6913 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 97 | contains "same control observed"
C6914 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 102 | contains "(25, 25, True)"
C6915 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 103 | contains "manifest identity observed"
C6916 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 106 | contains "scoring_entries D03:1713"
C6917 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 110 | contains "access_io D03:1697"
C6918 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 150 | contains "wfledger.packing D03:1717"
C6919 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 152 | contains "END 15 REGISTERED SOFTWARE JOINS"
C6920 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 160 | contains "No simultaneous full snapshot inferred"
C6921 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 165 | contains "A vs dispatch observations only"
C6922 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 167 | contains "PRIOR LOCK python"
C6923 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 168 | contains "PRIOR LOCK numpy"
C6924 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 169 | contains "PRIOR LOCK native"
C6925 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 173 | contains "CONTINUITY ONLY #12803 vs #12775 cl149_gate"
C6926 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 176 | contains "CONTINUITY ONLY #12803 vs #12775 cl131 observed"
C6927 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 179 | contains "CONTINUITY ONLY #12803 vs #12775 cl131.common"
C6928 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 182 | contains "CONTINUITY ONLY #12803 vs #12775 cl131.scoring"
C6929 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 189 | contains "3 historical byte locks, 4 drift comparisons, 6 observations"
C6930 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 202 | contains "19 names distinct observed 19"
C6931 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 22 | contains "10:10:06+08:00"
C6932 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 49 | contains "measured control MISSING depth 4"
C6933 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 37 | contains "10:23:12+08:00"
C6934 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 34 | contains "10:24:32+08:00"
C6935 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 56 | contains "control volume from first response observed True"
C6936 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 19 | contains "10:38:52 至 10:38:53"
C6937 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 12 | contains "12:01:06 受理，12:01:07 退出"
C6938 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_BASE_29L.md | 16 | contains "共 13 个不同路径"
C6939 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 23 | contains "单测两颗各 13/13"
C6940 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 101 | contains "test_units_s06.txt"
C6941 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 129 | contains "row==[rel"
C6942 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 151 | contains "PY_VERSION"
C6943 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 1 | contains "nvidia-smi --help"
C6944 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 4 | contains "-IBS -X utf8"
C6945 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 108 | contains "fs.O_NOFOLLOW"
C6946 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 139 | contains "fs.O_RDONLY"
C6947 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 163 | contains "fd_change"
C6948 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 165 | contains "path_change"
C6949 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 166 | contains "DEPLOYMENT_OBSERVATION_ONLY"
C6950 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 181 | contains "HOLD"
C6951 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | 16 | contains "independent control1,control2"
C6952 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | 19 | contains "exit_or_stderr"
C6953 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | 51 | contains "outer_change"
C6954 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | 52 | contains "STATIC_OBSERVATION_ONLY"
C6955 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 36 | contains "one substitution strictly by byte observed True"
C6956 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 37 | contains "changed lines observed [167]"
C6957 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 42 | contains "static candidate checks observed []"
C6958 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 45 | contains "CASE positive.full observed (0, True, True)"
C6959 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 55 | contains "CASE reject.alias"
C6960 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 121 | contains "IDENTITY_PENDING"
C6961 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 122 | contains "reject.outer_drift observed outer_change"
C6962 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 140 | contains "new synthetic cases (unique) observed (58, 58)"
C6963 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 141 | contains "no target import observed []"
C6964 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 142 | contains "unchanged wire vs both original complete frames observed True"
C6965 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 144 | contains "new control type, list elements"
C6966 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 155 | contains "RESULT: PASS"
C6967 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\scan_next29l.txt | 2 | contains "206479648 to snapshot length 211600284"
C6968 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\scan_next29l.txt | 65 | contains "call count 56 lexical flags by byte offset"
C6969 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\scan_next29l.txt | 66 | contains "not OS open tracing"
C6970 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\scan_next29l.txt | 161 | contains "No new server command"
C6971 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\scan_next29l.txt | 164 | contains "Never invoked the shell"
C6972 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\scan_next29l.txt | 165 | contains "later readback"
C6973 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\raw_helper29l.txt | 8 | contains "SyntaxError: Unexpected token"
C6974 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\DIFF_HELPER_29L.txt | 2 | contains "只去掉多写的一个反斜线"
C6975 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\CACHE_FIRST_29L.txt | 4 | contains "TypeError: Cannot read properties of undefined"
C6976 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\raw_cache29l.txt | 2 | contains "undefined"
C6977 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\DIFF_CACHE_29L.txt | 1 | contains "Prime only the same assigned C6800"
C6978 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\ORDER_29L_R2.txt | 3 | contains "进程退出 1"
C6979 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\PLAN_LIST_R2.md | 15 | contains "增量　本目录"
C6980 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\accept_list_r2.txt | 11 | contains "C6839 last observed RESULT: PASS"
C6981 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\scan_next29l.txt | 30 | contains "DENY"
C6982 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\scan_next29l.txt | 36 | contains "DENY"
C6983 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\scan_next29l.txt | 56 | contains "DENY"
C6984 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 160 | contains "inner_digest"
C6985 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 132 | contains "private"
C6986 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_BASE_ONLY_29L.md | 6 | contains "后续四笔各请本人批准"
C6987 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 5 | contains "双卷仅临发再测"
C6988 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 4 | contains "禁止改变旧软件或在跑实验"
```
