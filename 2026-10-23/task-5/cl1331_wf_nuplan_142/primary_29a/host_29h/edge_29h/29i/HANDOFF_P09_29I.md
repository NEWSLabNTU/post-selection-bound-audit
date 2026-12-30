# Wayformer nuPlan P09　29I 第 5 项　241 主机与写端定位交接 [C1001][C1006]
Tier 1 - 把程序声明误判成已部署会误报准入。保留程序身份、模拟实测和现场缺项，供原装载岗独立核对 [C1001][C1008][C1040]。
Action: none
台北 2026-12-29 09:52。**补充分析，非登记终点。** 本次交本目录 locate29i.py 第 72 行的同进程只读接点。可凭已核软件身份和静态声明查错版、缺件及同名异物。当前普通依据未能定位 241 已认证的 P09 装载程序、部署根或登记服务健康口。无可据此签发的现场命令。程序没有部署，未接站、开真实业务件、凭证或账本，未评分、读标签或调用服务。没有新设服务和改动原代码 [C1001][C1004][C1005][C1011][C1024][C1027][C1030][C1040][C1049][C1051][N01]。

## 0　第零步和既有证据 [C1001][C1003][C1041]

原单点名九件与交来摘要相合。首先核了本次派单旁证，再核原任命及写端修订稿旁证。三件均记录对应填时后正文摘要并以 RESULT: PASS 结束。另核派单第 5 项所引 CL812 交接与旁证，以及上轮第 2 节。原任命划定写端与独立核回职责，恢复安排不改变其分界。原四处调整不改 P09 评分权限。对本次接续、责任、合成覆盖与实况缺口各点未见所查依据相矛盾 [C1001][C1002][C1003][C1004][C1005][C1006][C1007][C1008][C1009][C1011][C1012][C1013][C1041][C1042][C1047]。

采用第 07 版两技能和核对纪律 v4。发布表前两行与本机技能逐一相合。上轮初稿问题按原修订交接保留。统筹合成已验证主件和三个后续件依次核回、撤权后保留并停下。本次不重跑。普通联调源码 pair_services_29h.py 第 244–283 行临时提供 current、enter、模拟编码与本机登记。它不能提供现役的登记地址或在线证明。29A 第 1 节的原通道回执只支持旧传输事实，不能据以指定本批软件根、主机或签收服务 [C1003][C1008][C1010][C1011][C1014][C1024][C1030][C1047][C1090][C1091]。

## 1　可接位置、来源和实装前件 [C1015][C1040]

**现在能交的定位口。** 在既有受信进程的装载核验后、调用 Host241.use 之前使用 locate(versions, software, installed, declarations, site_host=原主机模块, site_p7=原 P7 模块)。只传普通软件投影。该函数无命令行、目录搜索、动态业务导入、服务请求或写入。可单用 runtime() 获取当前解释器名、版本、平台、字长、字节序及隔离和缓存标志。没有任何字段代表已获准。若缺装载依据，保留未知，不从候选目录推断远端位置 [C1001][C1015][C1018][C1040][C1051][N01]。

- **装载端。** versions 沿用 VERSIONS.json 原字节，缺时为 None。software 为普通字典，按清单 23 个角色名及 host29h、file29、connect29、service_link、writer29d_py39、budget29d_py39、resource29g 七个程序名传入二元组，每对由已装模块本体和装载端独立实核的源码摘要组成。installed 沿原 host、p7 两对，另给原 site 实际使用的两模块以核对象相同。不要交整个 site。清单中已有 parent。九个外部程序名用于本件查对，未写入原清单。比对使用清单原摘要、模块逐项摘要和十个静态符号。不可把本件内置期望抄成实测，字典缺项只说明未提供。前次原代码清单验证直接复用，本次没有重新装入 23 件或证明其现场状态 [C1015][C1016][C1017][C1018][C1019][C1020][C1021][C1022][C1023][C1026][C1027][C1028][C1029][C1040][C1047]。
- **登记与写端声明。** declarations 只收第 55–57 行列出的未绑定软件符号。登记方的 current、site.enter 和租约类 valid、release 分别报告，另列 emit、编码、原保留及均值保存、前件复核、预测检查与两个打开接口。只判是否有可调用声明，不取真实租约、权限参数和输入，不调用动态取属性。声明为 DECLARED 也保留 registration_live 为 NOT_PROBED。外部身份仍按 service_link 原十项，不能把十二个符号当十项认证。需登记方指出实际提供程序、签核版本与既有非消耗式可用性依据，不能把 current 或 enter 当健康探针 [C1015][C1018][C1020][C1030][C1040][C1047][N01]。
- **现场接入边界。** 真入口仍是上级 host29h.py 第 126 行的 Host241.use。必须先有可信现场解释器、已加载版本及其来源、原主机和 P7、唯一首窗前生产者、原父端与独立签定的同域同批同代身份。主机方仍须提供原输入适配、预测检查、编码、保存和核前件的真实实现与版本，以及原绑定、撤回和归还的可信来源。原 preflight 和 use 涉及实际范围及成员，不能借作本次定位口 [C1006][C1008][C1014][C1015][C1017][C1018][C1020][C1026][C1027][C1028][C1029][N01]。
- **写端与资源。** 还需外部保证同号唯一且不可替换的私目录、一次占用和撤回语义，写端身份须区别于读端。connect29 先以 Writer.begin 排他落 attempt，再进原租约。file29 按用途写原体再写提交标记，要求排他创建及文件同步，POSIX 另同步所在目录。原主机与读端预算要用同一范围和时点的实测上限、池及余量，按原 estimate 和 LengthMeter 约定，不提前编码试算。存储语义、实际身份、预算及原域真实退出都没有用本机模拟替代 [C1015][C1016][C1017][C1021][C1022][C1023][C1024][C1025][N01]。
- **读端交界。** CL812 独立取批次、世代、授权和查址，并在取回前后复核。仍仅接 reader.lookup(binding, kind)，不把写端目录、引用或预期摘要传作读端依据。父端逐件比原引用和原字节后按原后继推进。写端不兼签收，出现未决维持原号。读端程序只引用其修订交接，本件不测它。下一步由统筹核原装载位置及登记方普通证据、确切命令和时段。评分、读真值须另批 [C1001][C1006][C1008][C1011][C1012][C1013][C1015][C1016][C1017][C1018][C1020][N01]。

## 2　增量验收计划与实测 [C1043][C1045][C1047]

先固化 PLAN29I.tsv 十行，每行列程序与摘要、预期来源、正例和单项反例。原始时点与五件前后摘要在 records/before29i.txt 和 records/after29i.txt，逐件相同。台北 09:49:31 至 09:49:37 之间，本机 python -IBS -X utf8 运行 cases29i.py 一次，退出 0，原输出在 records/cases29i.txt。只装入新增定位模块。普通输入、首步原摘录和新增两件程序的逐行差异分别见 inputs29i.tsv、records/step0_29i.txt 和 add29i.diff [C1040][C1041][C1042][C1043][C1044][C1045][C1046][C1047][C1048][C1051]。

正例使用清单内 23 项摘要及九件另核的普通源码身份，配空模块和人工函数。32 个角色、两处对象一致性、十个符号及十二个声明均符合所造预期。单处变更覆盖清单尾字节、错源码摘要、漏角色、空安装对、同名替身、未给 P7 引用、缺 current、不可调用 enter、惰性导出和越界键。各项均按计划区分，回调和惰性加载均未发生。环境输出只描述本机。未验证实装、存活性、真实身份、现场资源或业务读取 [C1019][C1040][C1042][C1043][C1045][C1047][N01]。

## 3　前提与破坏性命令扫描 [C1049][C1050][C1051]

records/commands29i.json 为本次 Codex 会话从原单到手例输出取摘要的命令底单，列 44 行文件角色、前提支持节号、32 次执行命令和六次直接新增。前缀按序号与命令拼合。未交的现场材料单列，未认定现场缺文件。无本机预期件缺失，无站端命令或观测。audit29i.py 首跑退出 0，原输出 records/audit29i.txt。所列命令头和新增两件程序的调用扫描未命中所列破坏或远端调用，逐行增量与本机程序一致 [C1042][C1044][C1049][C1050][C1051]。

手核 cases29i.py 第 31–51、122、127 行，只涉及普通文件读数、已核新定位模块载入和新增手例记录。扫描不覆盖解释器和工具内部、内存编辑或快照以后的步骤。快照后仅新增底单、审计程序及原输出、本交接稿、原门输出和旁证，读回摘要。原 v6 工具按设计读取所绑定普通件及相邻版本名，文件名检查不产生现场读数。限定在本机本次交接，未发站端操作 [C1001][C1003][C1031][C1043][C1049][C1050][C1051][N01]。

SUPERSEDED-OK PRIMARY_STATUS_29H_r2.md 只沿第 2 节联调证据，旧停联安排按新令更新 [C1001][C1011]。
SUPERSEDED-OK host29h.py 取上次修订交接同目录的写端边界版本，不用上级初版 [C1008][C1015]。
SUPERSEDED-OK host13.py 采用写端预检中 HOST 常数固定的原版，仅核身份与入口 [C1015][C1028]。
SUPERSEDED-OK p7.py 采用写端预检中 P7 常数固定的原版，仅核身份与入口 [C1015][C1029]。
SUPERSEDED-OK pair_services_29h.py 仅指上轮人工构造位置，不作为真实服务 [C1011][C1030]。

```claims
C1001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C1002 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESUME_PRIMARY_29I_r2.txt | 97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460
C1003 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1004 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1005 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_resume_29i.json | 1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02
C1006 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C1007 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C1008 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\HANDOFF_P09_EDGE_29H_r2.md | 5d89f680ec7027e23ded90a81ec77673790d390cbc94a853a4d313bec75876f5
C1009 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\CLAIMS_HANDOFF_P09_EDGE_29H_r2.txt | 64a9c6536b89c644a918a3d71134afb6ef156f531b60c7196490ff21e05c072a
C1010 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1011 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29H_r2.md | 276aa5195df2b8f01cb6bf0f637d6532cf5af1d599e6455f7296d925d64b0b20
C1012 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\HANDOFF_P09_READER_EDGE_29H.md | 08054aaa82d4016ade347477f1b8b5372eee163c7a69a72f8c9fcad0dfa110e7
C1013 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\CLAIMS_HANDOFF_P09_READER_EDGE_29H.txt | 9d5526e874d615053775e16abbbdd789dac06598996f8a1f820b8522cd6a8d4f
C1014 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\HANDOFF_P09_29H_r2.md | e0c7387eef99f1c47164a2e4d378dccd0ce79939a0b9968af7960400760a3bd3
C1015 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\host29h.py | 6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65
C1016 | sha | T5\cl1331_wf_nuplan_142\primary_29a\file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C1017 | sha | T5\cl1331_wf_nuplan_142\primary_29a\connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C1018 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1019 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\VERSIONS.json | 4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8
C1020 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C1021 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\writer29d_py39.py | e6b345e1fb1efdd564a9cc0429123964cf693f930b5e9031082eae24eefbc300
C1022 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\budget29d_py39.py | 6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa
C1023 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\resource29g.py | 5a200bfd044055cb382b8ca0497634c81e1d0b4a62ba526a903f37efa67d37f5
C1024 | sha | T5\cl1331_wf_nuplan_142\primary_29a\HANDOFF_P09_29A.md | 9d28590e250b80f4eec0f9692a05fa2979a29b4aa8c1b6af6a9334655cf1839d
C1025 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\HANDOFF_P09_29G.md | bc3de955319e7c3c91102a797cf9a3b818ef68ccc77471ad0fa69235a4b986b7
C1026 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\REPORT_WF_PARENT_PC_20261228.md | 9ec598bc33369953dca7e44c250b29b06a5a0c4b3be149fd63d782e0a51a5544
C1027 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\REPORT_WF_EVIDENCE_LINKS_PC_20261228.md | 2a7b3b1c042d227d0a290ae5e4bcbaa28583711b815db058baa93d422ac968ad
C1028 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\host13.py | a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38
C1029 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\p7_pc\p7.py | 5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499
C1030 | sha | T5\cl_mainline_coord_resume_20261226\takeover\pair_services_29h.py | 55f88327c7777a759120cf79f5dc9f1cd73ae869639faef64feca5b2bef3715a
C1031 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C1040 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\locate29i.py | 2fef4263723fc6bce55a86315c1b8706f04a3af30eac8d0afcebbde739cd72b7
C1041 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\records\step0_29i.txt | 91a6613f3cb52e9cea6ca89647244d597d727677aa74ed2cf9038193671581fe
C1042 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\inputs29i.tsv | 96106a82c6f1b376896c9c4784223230cc8cd1d41d67eb6c3ce2eb7acdc0428d
C1043 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\cases29i.py | a11c663f206f585a3d11ab5d99067fb7f0142a6c9371d175673d543ba2fc53ef
C1044 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\add29i.diff | f65f5d9964720d58fa472175999e0cc1ec47b1e9ad841806eb260c12b72665a5
C1045 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\PLAN29I.tsv | 7aa579036a73cee3ab604879b992ce6da5fb58c7de5f2e2aac03df113d07c4b8
C1046 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\records\before29i.txt | de7823cd68ec6246ea738dbd06434b0fad08228ff8d388bd0c87c72ce6443248
C1047 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\records\cases29i.txt | d7069ce803620d4bdec55b3142b4f82bda05150558545b5cbe593936e789667f
C1048 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\records\after29i.txt | b4fe77fdd3d603ff9f8e0ef66b6ead05c3ef52164016eea559764d1629fe9495
C1049 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\records\commands29i.json | 8ab3568a966c2e783dfd60b819aa4c3865c03c358b49d2ae4b985a469f31a328
C1050 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\audit29i.py | 858a26837644c589e65c46ce07fb0e2b458ce8e8e09dab2b6896c89599a740e3
C1051 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\records\audit29i.txt | 418ccec0ede03d5c7218ebd64670c623bc7cf869cfb69ca4a7914a26b4bad598
C1090 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C1091 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本机工程与普通软件身份定位。未核站端部署、登记服务、权限、在途、实物、评分或真实独立回读。
```
