# 29I 第二段 Wayformer WOMD 首格单次接入与整件边界 [C56][C123][C126]
Tier 1 - 误把人工接线当成可读会失去开读前的保护。保留原端受理和本次扫描首错 [C3][C4][C56][C163]。
Action: none

**交接结论**　只接 [原岗子口](owner_c4513.py) 和 [运行源码清单](records/wf_c4513.tsv)。真实子进程的人工正例实退 0，两个单错例均实退 1。实际读取仍停。新接线没有并行读口，运行所需整件依据、原端身份和额度没有在本机补造。审计脚本另有未消除的静态命中，见第 5 节 [C126][C129][C151][C153][C154][C155][C163][C166]。

## 0　接收与前提 [C3][C4][C12][C56][C57][C123][C124]

第 07 版 research-core、research-analysis 两项摘要见发布表第 1、2 行，原技能文件核符。沿用核对纪律 v4 全文。先核各单旁证、填后摘要与末行。续单 25 条、前段 117 条、共用交接 92 条、监督令 13 条、另版计划 30 条逐条对照相邻文证，没有展开其中的旧日志或别岗实物。原父端签名差异和写钩冲突均有程序依据，统筹指定另版的理由成立 [C3][C4][C12][C56][C57][C95][C96][C106][C107][C123][C124][C125][C126][C127][C128][C130][C163]。

原第 12767 号的固定位置和软件核对止于前件。此处只用前次交接第 1 节，无新增现场动作。未读研究实物、旧评分、真值或混存件。原令认可同摘要，不加历史签收条件。没有用另一个缓存名单代证全集或例外 [C1][C4][C6][C56][C68][C95][C130][C163]。

## 1　开读前能证明到哪里 [C58][C59][C78][C84][C133][C137]

- stage0/windows.jsonl 有同版写出依据。原窗口程序第 68–99、118–131、155–181 行只用历史及当前状态组织名单，外层八字段包含身份、计数和两个对象集合，集合内七字段仅为对象身份、类型、名次、当前有效性与距离、排序距离和历史有效帧数。原链绑定和完整构造式见记录第 17–19、179–181 行 [C83][C84][C131][C132][C133][C134]。
- EXCLUDED_INPUT_WINDOWS.jsonl 有同版写出依据。建单程序第 156–177 行唯一写出处将场景和原序号与固定异常的五字段合并。原函数第 3–17 行限定异常类型、固定消息、文件、行和函数。记录第 182–185 行核其构造。两个结论均限普通源码和对应版本，实际对象必须仍由原端按既定构建与同摘要核定 [C78][C80][C81][C83][C92][C95][C133]。
- **配置整件仍缺证明。** 两版已点名冷装软件的发布清单与首读引用吻合。只解出清单和所指程序，未取配置成员。wire29h 第 217–236 行仅要求每颗具备一组必要键和若干头部字段。发布接收逻辑还访问进程、时刻、其他头键、参数与设备。引用相同及已用字段均不足以限定其余成员。最小补件为同版同摘要配置的完整写出程序或涵盖每颗、模型及嵌套头全部成员的已出具字段说明，不能以打开配置试查代替。发布检索范围及原句见两份记录，不推断范围外有无其他材料 [C16][C41][C93][C94][C103][C131][C133][C135][C136][C137][C138]。
- 真正的受托方在一个受控进程中独立核实范围、进程、解释器、代码锁、清单、构建。另给八组完整来源。名单与例外各绑本件和构建，配置绑首读引用和清单，历史索引和分片分列绑定缓存、历史及存储程序，账本头、索引及轨迹分列绑定配置、缓存、账本、存储和适配程序。历史与账本写端已有前段原证。由原端把已鉴真的两组映射交给 from_authority(current, cleared)，经 take_verified() 一次供给。只按原索引祖先核后代，未证明的成员不打开。此函数不签发，也不以本地常量自证 [C15][C16][C26][C27][C28][C32][C58][C59][C95][C103][C122][C129]。

## 2　唯一接口与隔离 [C106][C108][C122][C126][C129][C155]

外层只用 supervise_p12_open.supervise('Wayformer', absolute_approved_owner_entry)。参数须是原岗经审的绝对子程序。子端受托启动程序导入本岗模块，返回 SystemExit 所用的值为 owner_c4513.worker(take_verified, retain_in_memory)。原模块第 80–84 行在回调前固定行政流、转走双流。新件第 51 行原样安装写钩，不设写例外，第 68 行唯一调用 run(c.Origin(Keeper(consume)))。结果按四世界顺序连同 fixed 和 profiled 交给同一进程内 retain_in_memory(result)，只认明确 True。回调应在退出前完成已授权的域内处理，不将对象退回监督器，也不新落盘 [C58][C59][C108][C122][C123][C126][C129][C150]。

本岗候选本身没有发站或签令入口。清单第 2–29 行对应原共用与本格 25 件加三件保管依赖，第 30–32 行为原核源工具、唯一监督及本次适配。原工具只接独立组装、核源、上下文和写钩。保留旧稿及改根目录的静查依据。旧 Inputs.run、FirstCell.run、Worker.run、Supervisor、host.four 和另路 fit 均不调用。先前十四段小例仅属早期增量。旧双层验收稿及早版带流例外适配只写稿，未运行，未入运行清单 [C59][C104][C105][C109][C121][C122][C125][C126][C129][C139][C140][C141][C142][C146][C147][C148][C149][C150][C153][C155][C166]。

原域仍需真实授权与独占、固定且经审的受托子程序和两个回调、相同包根、原账户和解释器隔离、禁核心转储、禁 GPU、单线程库配置、操作系统读写和通信隔离、运行依赖及资源排期。原上下文和审计钩不能独立实现系统隔离。本机不证现场环境、当前可用量或任一真实处理。授权缺口独立于软件是否可导入 [C4][C56][C58][C59][C72][C95][C122][C123][C126][C129]。

## 3　整格计量与资源 [C72][C106][C108][C115][C117][C126]

计量含总段、一次读取、一次投影与抽号、AB、none、A、B 每世界生成、拟合合并、固定及再估各一段。原 06 锚、原窗名、F0 及速度列按原世界程序第 77–127 行，三颗共用本世界目标。每世界保留同号两千抽，读端仅在计量内一次组装，取视图在其后。真实退出后仅共用监督第 124–149 行调用 after_wait。出口只含终态、实退、分段计时及进程树峰值与状态、漏样、缺测、失败段。前后启动导入和行政输出不计入工作段。原采样可能重复统计共享页和漏过短进程 [C20][C22][C23][C24][C40][C72][C73][C106][C108][C115][C117][C126][C129]。

申请一个原域 CPU 作业时段，顺序完成一格，零 GPU。三颗未压缩字段累计 63.6119 GiB，三颗首选轨迹 4.2255 GiB，原生和差分投影 4.0264 GiB，单份抽号 93728000 字节。各量寿命不同，不能加成峰值或据此承诺磁盘、内存及墙钟上限。另有索引、历史和对象、活折、求解器、输出及库。缺实际整格资源与连续时段确认，不能把人工例的时间当排程依据 [C16][C20][C56][C72][C73][C106][C108][C143][C144][C145]。

## 4　验收计划与实收 [C3][C123][C127][C151][C152][C153][C154]

验收计划、逐项正反例和先定脚本摘要见 [计划](PLAN_C4513.txt)。原监督、原写钩及原 Keeper 同进程接合。人工替换身份、实读及计算边界。只有合成子进程实际启动退出，行政阶段是手填样本。八类各缺一项、各错一项及额外域都停。单次正常确认实退 0，保管拒收和末世界缺 profiled 各实退 1，后两例均不完整且保留行政阶段。记录第 1–59 行含 57 行比较，外退 0，脚本、计划、候选与原核源程序前后摘要一致。未复跑其他人的拒绝例、实际求解或第一段验收 [C122][C126][C127][C129][C151][C152][C153][C154][C166]。

## 5　前提、命令与原停点 [C3][C156][C157][C158][C159][C160][C161][C162][C163]

本岗 Codex PowerShell 第 114–182 条原命令底单分四件，114–119 与前段交接的尾部有重叠。无引用的旧日志常量等长遮蔽，写入正文按具名文件对应。两份前提底单逐行列类和节号。扫描先核 128 件和五对文证、两个技能与五份本地脚本前后记录。第 971–972 行实际脚本清单相符，无现场调用。没有以目录枚举推断缺证。没有新增实物读、生产、占号或原号接续 [C95][C96][C130][C156][C157][C158][C159][C160][C161][C162][C163][C166]。

**额外静态扫描保留 HOLD。** 首次第 981 行期望无命中，实见未用验收稿第 143 行 subprocess.Popen，外退 2。原值诊断第 10–40 行表明该稿用于旧的本机替身，第 166 条只写稿。检查遍历所有草稿的语法树，未区分执行和未执行。原判断、比较范围与首次输出均未改，未续跑，不能声称扫描全通过。后续未覆盖的两件手核，旧适配无进程调用，新验收第 187 行只走 C4513 本机监督，监督第 143 行启动本机短子进程。是否接受此静态命中的性质由统筹裁定。本交接只作停报和工程记录 [C3][C126][C147][C149][C151][C155][C162][C163][C164][C165][C166][C167]。

底单编辑时一条宿主 JS 草稿末尾有无效冒号，解析阶段即停，未生成命令。手补第 183–197 条为独占写底单、原件格式和末行、扫描、保留首次输出和原值诊断。其后仅本交接、原文证门和填后摘要。扫描不分析原工具和本机库内部，行政文证另交 [C3][C156][C157][C158][C159][C160][C161][C162][C163][C164][C165][C166][C167]。

SUPERSEDED-OK deep_02.py 仅保留原定义的静核，原评分和整入口均不运行 [C6][C41]。
SUPERSEDED-OK owner_next.py 仅留原根目录静查问题 [C121][C146]。
SUPERSEDED-OK owner_next_r2.py 仅用原核源和守卫，禁止用其中两套入口 [C122][C129]。
SUPERSEDED-OK supervise_p12.py 留行政流次序问题原据，仅用另版 [C125][C126][C127]。
SUPERSEDED-OK owner_c4501.py 保留未启用的前稿 [C149][C150]。
SUPERSEDED-OK cell_i.py 只保留原人工增量 [C105][C141]。
SUPERSEDED-OK CHAIN.json 本岗两份精确版本分别证明建单来源 [C78][C84]。
SUPERSEDED-OK COLD27.sh 只取原版发布软件出处，未执行 [C94][C137]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C3 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C6 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIRST_PAIR_29H.md | fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067
C12 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C15 | sha | T5\cl1328_wf_origin\p12_29h\wf29h.py | 9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f
C16 | sha | T5\cl1328_wf_origin\p12_29h\wire29h.py | b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d
C20 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C22 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\kernels.py | 2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9
C23 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\prepare_h.py | bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75
C24 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\choose_h.py | e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C27 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C28 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C32 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C40 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\common_link.py | 78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae
C41 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C56 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_PRIMARY_29I.md | e4cdc053d492daef8f03737f259643afdd72de0c5ba9da80adb9bf5ce7eeff31
C57 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NEXT_PRIMARY_29I.txt | 80e85a22fadbc76571a408fe5179f2dde9a1a9a528ba1a9eaeebd7be66d1c2c3
C58 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\custody_i.py | 771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6
C59 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\entry_i.py | fc506736fd66021cbd60ff1888b44af6102542cb020205cf03d0d05449666ea0
C68 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C72 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C73 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C78 | sha | T5\cl1314_wf9\CHAIN.json | 8371d9e73282187f67ed197b65037c978024d66ea3d2bd556a74bf124dffa510
C80 | sha | T5\cl250_womd_eval_ledger_forward\input_exclusion.py | bfad0f2564eb7b16924c4812a53b1a4e49a60926dbe91316a6aba8a847d2bd2c
C81 | sha | T5\cl250_womd_eval_ledger_forward\prepare_inputs_cl250.py | 9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4
C83 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C84 | sha | T5\cl1314_wf_first\CHAIN.json | c57d129b5d9eab28327570a104be62bdbb650b2f0dd0c57e61e4000cea24e69f
C92 | sha | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\check_nine.py | c7a6329beaf4487e646cec7453aefafec8c8d5b929bd3d66c690d9cb9a2465cc
C93 | sha | T5\cl1326_wf_origin\C2\COLD26C.sh | 4ec3d9c56c6e3ca866da2964ba023db917e81d9d716a81176d55626a22beb93e
C94 | sha | T5\cl1327_wf_origin\r3\COLD27.sh | 08bd55753b10b07ef177b036914f8d6784d598d2421a1ed6f2217c96b1d2ab07
C95 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\HANDOFF_WF_29I.md | e136a3bef4d38eae6c1354ecdeeaab42218ec126c46aa7a049513defb94392d5
C96 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\CLAIMS_HANDOFF_WF_29I.txt | 1818382da327e84edc411354252ca59774965099937cce1d0e2604ec2085cffc
C103 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\origins_i.py | 1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392
C104 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\port_i.py | 327040f12837c77ba4f56154c6d0945e01831bc08646522fe49332e8e27ed98c
C105 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\cell_i.py | 1d6aae8cc8944f55216221807133329f31465b1621f70e3d35471e4ce37839a4
C106 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\HANDOFF_FULL_NEXT.md | a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e
C107 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\CLAIMS_HANDOFF_FULL_NEXT.txt | db5675fbcc081cdb9337931799f6972d14523589846cbdd680c80b64a92360a1
C108 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C109 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\records\deps_next.tsv | 4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01
C115 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\worlds_i.py | 86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a
C117 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\chain_i.py | 91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949
C121 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\owner_next.py | b1f0a3abd7ee76904cbe29529338c69af5ace6506c64480d551c909f3034880b
C122 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\owner_next_r2.py | c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8
C123 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_SUPERVISOR_29I.md | 6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa
C124 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_SUPERVISOR_29I.txt | af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516
C125 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12.py | 1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad
C126 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C127 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\PLAN_SUP_OPEN.md | 8d771baa170a1176795c8f022f0ac0ca0c8028fe796b2009dd77159265a59081
C128 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\CLAIMS_PLAN_SUP_OPEN.txt | 2f99eea312ab5e21f791f2d3171dc5af0b3e2964b569a54914cbf4c55c3b5dcc
C129 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\owner_c4513.py | 5000dfed05edad06883e5eff1b743b1b02624d8e900136ad22900451886467c5
C130 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\SCOPE_NEXT.txt | 37de0d1f9816a0a7fa1cecfdd883e7a7d7c10c4dab4a50b54c3b82ca80f0576c
C131 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\writers.py | 0a081e6b9756443535776dd3d5e60d0fdcd6766a78f04f4a05aa6209bd1ffb11
C132 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\PLAN_WRITERS.txt | 05e4d6cc8f1884905cc8efad06a2cc42b187b05799386d41463f5e87df9de956
C133 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\writers.txt | f9a159ff0b332c649e4821091f62371b9ac246d80203db498ac306514fd217b9
C134 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\outer_writers.txt | 37fad7562aeca6e6bd6a6c18c0c2121a4e649c987399a64c5b756c8111e14fde
C135 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\config_chain.py | 3ca05f6726f58b1ca88ba9c700e626515ef88fb5c9b4d385c3470600cdad7a28
C136 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\PLAN_CONFIG.txt | d5142897ba40404f40ab9d6eb218335c590a3461538193b13042de3c0b1fb965
C137 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\config_chain.txt | 97efb40ccf5bd7e16179493be823cb8b0c2fcfe421b2b64930c1ec23336def32
C138 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\outer_config_chain.txt | c5494e6a37d178a1daa90ee63febfda2fe4e86d4b309cab775fa4bd3169abee2
C139 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\accept_first.py | 00f56b90dfb98ae29296674681d09b758dad1716ee6f6fbec602fc18df35ecec
C140 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\PLAN_FIRST.txt | 8aca4e1c8018ed9a736d58f628e7b2e4022d00d7ccee6c1ef0d52fc8f3fd60c6
C141 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\first.txt | d60dee1e3c09e2c8364765ac874f842ac36f905bdffd8fa9c961ac8cda21df41
C142 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\outer_first.txt | df431553911eb3eb85364a20dc2094432455dc321a5b6baf8839f1320ed4d0dc
C143 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\size_i.py | ffb7f2d4fd5d4615cfee56bfa182c38fc899cf78c9cf5d2d6b41285dd11ae11f
C144 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\space.txt | 79cd7e84e1d5a2acd0e7775de7d7b180a8d928e9f156595fea29c01bbd1a7b22
C145 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\outer_space.txt | b26d8237dea0d6257f2bb9d18c6e4e397581a06387a07fd720595104e36bea83
C146 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\ROOT_NOTE.txt | 36952fe9bb785772b7a4f9563a5a21f7d10fc9a1f11628f46b97fe1193a081c7
C147 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\accept_owner.py | 97272d0e1235e1b4e789decda869bdd7b7a91dee6782fa22b11fc6a26e80f5cb
C148 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\CHANGE_C4501.txt | 8c747323225a48e941f18b528e315423c5ca97b7517d4199c16b151253cd748c
C149 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\owner_c4501.py | 86d06e55bd1fccc76a40d699a432085aa4a97842c727c6d0c4fa487a9e949386
C150 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\CHANGE_C4513.txt | 3c4f70ebba3699f69d9e11597de6ce471ef2fe3f1be8c16759d2abd75f321cfe
C151 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\accept_c4513.py | cedf6e52dbae7ee3f2724103a0ffd27a47e0f2de359f1d08ae7edc2fb0aa9fcf
C152 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\PLAN_C4513.txt | 9a4cd20c51dd442b1cafb0dc32610d30c006f55fe061479bcec8716321f6c1b6
C153 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\c4513.txt | ebdf971935b87d2fee00a29c6d35dcbca1cccba97af5fc9c2e5f10a35d1f7d4f
C154 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\outer_c4513.txt | 02d3ba582ac0e01e2c32000ff881433b3dde0a394276651c1fcd14d6f2d80fd4
C155 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\wf_c4513.tsv | 2a5ce67003f9ac21505358ba1e4ad9094875a29be5316adfa79010d6b2bd84d2
C156 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\calls1.json | 39cab247c624c4785f33a04c7c087d9b86bbec37364993396661480201a1edde
C157 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\calls2.json | 36e0141d5f3b11e2bb9a2c3a69a6335b10296c7f5d39cf81a370fd5d950788e5
C158 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\calls3.json | 80593d7520c35fafa49f14d622f25741e8f1afbae0a5f9bb26375940ccd21506
C159 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\calls4.json | 2f01fb48a6758008a35f4eac5f51f9c8d8e0d6a59de3ea325acb0737c83a502d
C160 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\refs1.json | 4a88b6503cbaef0cca462c50fc5d9d4d1c61805297f9442e8158a6938f3f84da
C161 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\refs2.json | 507745cac1272b339e94c135a8e405e683e537435c6201ee54efce55ec67324c
C162 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\audit_next.py | 691d4aed19f933d32eeaaf4d0785f5c4356bb015c0ebc933b6324d9afa448380
C163 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\audit_next.txt | 4d96d83f244ab6ad9711314a1f6eeea9a2f6ec3c2106eb02dcb70f3e6214d163
C164 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\outer_audit_next.txt | de40fc7ea912d33857a2d44844df257d02597fed7eb60682336ff07f518c31c7
C165 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\describe_scan.py | a6c97b9a6ae9ca4555631033465a9f07630fd51487ac823f6052416af88639c2
C166 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\diagnose_scan.txt | 015f69e12f3ab692ddea745de40c98b6b9cb2f7ef424739ffba1ebf484bd5dc5
C167 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\outer_diagnose_scan.txt | de4422b61c088995284fc9104760263536b32b627c46ac79bc2588c896bfd113
```
