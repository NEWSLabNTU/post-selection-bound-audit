# MTR 241 第三项 29P　首拒与可复用证据 [C01][C02][C501][C502]
Tier 1 - 接错源码会让导入判断失去依据。保全原件并停止有关装配和验收 [C03][C525][C526]。
Action: none

**停在验收计划文证门。** 原门实际退出 1。首次回执共列 63 项、3 个问题。未执行本批装配或合成，未接站、取实物、签发、实装或启动。本文只供原统筹在原会话取证，独立停报回执只证明本报告的文证 [C01][C03][C524][C525][C526][C529][C531]。

## 0　第零步与更正 [C01][C02][C501][C502]
原单及补单先核相邻回执、末行与填时后两版摘要。原单核对应七条，补单核十二条行政身份及第二份回执。原先交接只在当时范围未找到单独签署，补单另给存放位置，二者相容。现行发布、实装与加载可以另证，不能沿用旧观察当发布依据。新发现的不符在候选依赖，不推翻原核过的三件 [C06][C07][C09][C10][C11][C12][C503][C505][C506][C507][C5878][C5832][C525]。
沿第七版 research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2 [C13] 和 research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f [C14]，两件与发布表相符。纪律第四版 [C03][C04][C507]。
**独立签署已经定位，无需再签。** 用补单的 C7061 标识候选文字。PLAN_SHA、registration.text 和原 C1 的 registration 仍指向该文字。签署身份单用补单 C7072 的 SIGNATURE_A_NUPLAN.md，核 CLAIMS_SIGNATURE_A_NUPLAN_2.txt 的填时后摘要及末行。未打开声明正文或重填候选。拟以包含声明的签署整件标识声明版本，只在未验草稿内表达，原接口仍由原保管方核权限、适用范围和外部摘要。保留原交接和其当时状态 [C06][C204][C304][C310][C501][C507][C521][C7073][C7088]。

## 1　第一份不符与处置 [C03][C524][C525][C526][C528]
1. A6、A8。原计划第 117 行的 C410 对应 cl131_post_seed2_tools/tools/cl131/cache_build.py。A 版清单第 25 行和计划同为 fdafc9f0…，首拒第 41 行本机实测 b3d4303c…。两份完整摘要同列在 records/stop_raw_p.txt 的 C525 L41。该程序由 cl131.scoring 第 21 行直接导入。本次没拿到足以解释差异的独立发布记录，未换路径、未重取、未把观测值写作预期。请原发布保管岗提供可核的同版原件与版本出处，或由统筹另行明确独立当前发布依据。原工程批准仅覆盖原三个版本的限定用途，不能扩展到另五件的安装 [C09][C524][C525][C526][C527][C528][C5820][C5823][C5878]。
2. A6。原计划第 7 行引用发布表与核对记录，未把两份技能文件本身直接绑定到该行。我漏了这两处直接引证。原回执第 70、71 行和实际技能版本比对第 30、33 行分别留存。原计划与拒件未改，处置须保留原门和原比较 [C03][C04][C13][C14][C507][C524][C525][C528]。

## 2　验收计划及未启用接点 [C01][C03][C501][C524]
原 PLAN_29P.md 7e119b4483c7021e4f41f38eafd82682a0ba088f09022129cea511a4f2c202ee [C524] 及原回执 00a08f9c87f4d9e63aaab42b27264cae8762bec339fd342a1782efdd00650952 [C525]、记录 records/plan_ticket.txt [C526] 原样保留。计划逐项列 P1 至 P9 的检查路径、版本、预期与来源、正例和单改反例。文证未过，九项均未运行，无合成通过结论。原次只启动第零步、补件核对、原文证门和保全工具，未重跑旧项 [C12][C505][C507][C522][C523][C524][C525][C529][C531]。
- 软件草稿 software_p.py、assemble_p.py 拟在原发布保管岗提供独立门源码和当前发布凭据后，对齐原主机及目标位置、实际路径、同次前后字节、执行事件、模块对象及入口别名。原表只接原三件与门，其余依赖另列。本次不认定门源码版本、首次安装、额外依赖、实际加载或当前部署已核实 [C09][C275][C277][C304][C5046][C520][C522][C525][C8517]。
- 规范窗序找原 I01 正式索引和缓存保管岗。独立原参照经 ordinal.reference 交入，核正式索引所绑账头、缓存版和原规范映射。用正式窗键 UTF-8 排序、原字节规则算观察值，不能用总窗数或观察值回填参照 [C82][C148][C200][C201][C207][C210][C211][C213][C521]。
- 本颗 A1 找原非演练登记岗。核 A1.json 文件版、其中身份、S03_INPUTS.json、请求和五来源版本。早先 A1 写出分支只定接口，08 判定入口消费原件，不能用其他颗顶替。组表找分组保管岗，沿原场景清单、来源版和正式窗键核全窗映射，登记数找原匹配登记岗，独立绑定本颗身份和登记依据后再核元数据数与唯一数。组数、总窗数、装配数均不能代填。四项实证仍缺，候选 support_p.py 尚未验入 join_once.project [C17][C82][C148][C199][C201][C202][C208][C280][C304][C521][C523]。

## 3　前提、破坏性命令扫描与工具问题 [C03][C529][C530][C531][C532]
本岗 Codex 自写 scan_stop_p.py。来源为 29P 本段每次本机命令和新增文件操作随调用记录的底单，范围第 1 至 57 项及单列的内存显示错误。不是跨会话扫描。records/journal_stop_p.json 是原底单，records/scan_stop_p.txt 是原样输出，records/premises_stop_p.tsv 逐文件标前提及节号、背景或工具。五处 Tee-Object 各写本段新记录，subprocess.run 为原文证门，replace 只规范化回执路径字符串。无服务器命令、SSH 记录或现场读数。未作目录缺件判定，未获原证的事项只记未证 [C504][C506][C529][C530][C531][C532]。
手补范围。门内按其设计读取已绑文件及同名版本信息，未逐一跟踪解释器标准库或门的内部子调用。截止后仅新增底单、扫描程序及两份输出，核这些文件摘要并制本文及旁证，调用同版文证工具留 records/stop_ticket_p.txt，均属本段第 3 节的工具和记录。原签署正文只引用已核行政身份。无证据认定实际原件在站点缺失 [C05][C501][C504][C507][C529][C530][C531][C532]。
E 项单列。会话内查看已存摘录时，显示代码向新增文件事件取命令字段，发生 TypeError。首段显示代码及从会话保留的三段输出和报错、输入快照见 [C510][C511][C512]。只打印原三条记录的诊断显示首条只有 add。先存原因，另存处理 add 的显示文件，仍取同三处摘录及三项记录、同一截长，原输入只再显示一次。诊断、原因、差异和新输出见 [C513][C514][C515][C516][C517][C518]。该工具与原计划的拒绝无关，未据此改任何验收项 [C524][C525]。

SUPERSEDED-OK PRIMARY_CONTACT_29P.md 统筹原单第三项，接续签署身份另引补单 [C01]。
SUPERSEDED-OK CLAIMS_PRIMARY_CONTACT_29P.txt 仅核统筹第三项原单的相邻凭据 [C02]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 沿本次点名第四版 [C03]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 两技能的第七版来源 [C04]。
SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK HANDOFF_DEV08_LINKS_R2.md 复用安装和接口，原未定位签署一项由本次补单更新 [C06]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV08_LINKS_R2.txt 原接点回执，不作本次签署凭据 [C07]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 沿第一项当前版本基准口径 [C09]。
SUPERSEDED-OK CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt 核工程决定的原回执 [C10]。
SUPERSEDED-OK SKILL.md 本次由发布表核回第七版实际技能文件 [C13]。
SUPERSEDED-OK SKILL.md 本次由发布表核回第七版实际技能文件 [C14]。
SUPERSEDED-OK scoring_entries.py 仅取原 06 导入点和旧 A1 出具位置 [C17]。
SUPERSEDED-OK C125_REQUEST.tsv 三类保管角色沿原登记 [C82]。
SUPERSEDED-OK HANDOFF_08_N.md 原交接保留缺证范围，不索取已补签署 [C148]。
SUPERSEDED-OK boundary08.py 保留开发判定前置条件 [C199]。
SUPERSEDED-OK cl807_forward.py 规范窗序算法沿原软件 [C200]。
SUPERSEDED-OK dev08_entry.py 原装配的元数据函数及核对接口 [C201]。
SUPERSEDED-OK f3_inputs.py 08 装配使用的导入与五项角色 [C202]。
SUPERSEDED-OK mtr_binding.py 保留开发登记原文版本 [C204]。
SUPERSEDED-OK preconditions.py 沿原规范序列定义 [C207]。
SUPERSEDED-OK scoring_entries.py 08 判定入口来源，未调用 [C208]。
SUPERSEDED-OK history.py 只核缓存元数据格式 [C210]。
SUPERSEDED-OK ledger.py 仅核正式索引与账头装入 [C211]。
SUPERSEDED-OK storage.py 原规范化字节约定 [C213]。
SUPERSEDED-OK current_o.py 按原独立当前基准的输入形状 [C275]。
SUPERSEDED-OK ORIGIN_REQUEST_N.json 原询证件只取主机及目的位置，不取观测为预期 [C277]。
SUPERSEDED-OK rehearse_mtr.py 只用原程序的分组连接定义 [C280]。
SUPERSEDED-OK join_once.py 仅接既核接口，不调用实际入口 [C304]。
SUPERSEDED-OK CONTACT_BINDING_08.json 原安装及文字身份，旧签署状态仅为历史 [C310]。
SUPERSEDED-OK MTR_NUPLAN_EXISTING_A_29P.md 只用签署身份订正，不转述声明 [C501]。
SUPERSEDED-OK CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt 订正生效回执 [C502]。
SUPERSEDED-OK admin_link.py 原既定模块表不改 [C5046]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 原 CL131 A 发布表，限定核本次导入关系 [C5820]。
SUPERSEDED-OK scoring.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C5823]。
SUPERSEDED-OK bind131_29n.txt 复用独核三个位置及版本 [C5832]。
SUPERSEDED-OK PRIMARY_BIND_AND_PREP_29N.md 仅限原工程批准的三个版本及相应范围 [C5878]。
SUPERSEDED-OK CLAIMS_SIGNATURE_A_NUPLAN_2.txt 第二份才是独立签署记录的生效回执 [C7073]。
SUPERSEDED-OK contact_p01.txt 沿统筹对签署文件身份及完整性的原核 [C7088]。
SUPERSEDED-OK entry_current_o.py 只定位同进程观察接点 [C8517]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_CONTACT_29P.md | dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_CONTACT_29P.txt | 1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\HANDOFF_DEV08_LINKS_R2.md | bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\CLAIMS_HANDOFF_DEV08_LINKS_R2.txt | a66fcfaf96ec597e09063ad93dd743bdd0eb93a2658ebe916201184bb638e071
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt | 0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\intake_p.py | b9a224782a71bac4e7d3bb3352c9414af0b0962e230e84cb23921226a627b0c8
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\intake_p.txt | 4513ba601175a0bfb8ef4b34cfdc93bd64dba1f02a3a63067fdbc83a3705d0ae
C13 | sha | C:\Users\12254\.codex\skills\research-core\SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C14 | sha | C:\Users\12254\.codex\skills\research-analysis\SKILL.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C17 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\C125_REQUEST.tsv | af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba
C148 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136
C199 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\boundary08.py | 7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902
C200 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C201 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\dev08_entry.py | 971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c
C202 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\f3_inputs.py | efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998
C204 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\mtr_binding.py | af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447
C207 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C208 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\scoring_entries.py | 8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca
C210 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C211 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C213 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C275 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\current_o.py | 99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc
C277 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\ORIGIN_REQUEST_N.json | 4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8
C280 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\rehearse_mtr.py | f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7
C304 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\join_once.py | ef462df9f0c33371fdc6c2132cfb23183779571635b040cf2c5c0a6fb454e5a4
C310 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\CONTACT_BINDING_08.json | 7c9506ee5058e4d5063d129c5b47b72b58430cdaf1cf23768d51f3e33182084e
C501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_NUPLAN_EXISTING_A_29P.md | bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0
C502 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt | f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d
C503 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\supp_p.py | 57ce4b0fe94be2a26f61e66277a3d7e74ac5945500d66f3f73ab7151326efabc
C504 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\ticket_p.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\supp_p.txt | 28f407e62563e62c00856f6b4affecef9caae5659a449598012272b5ea7873ae
C506 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\intake_delta_p.py | 5b9f5c8cfb4316c5602c82ff37adb20442155db2e85812d1879b11bb128dc668
C507 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\intake_delta_p.txt | aaed6e375a06badfc65d71de1f15e40b195c15f3bd4f33c21d60a1327fda50f4
C510 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\show_fragments.js | 6a4e5909bd935d6b18b13a39792f175ab0978fa50309f149b10cb3fa261f9fdf
C511 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display_error.txt | d91dd08e43cb6aee7c777d1c6081e4ef247acaba4644f54cc7b52585324c7fe2
C512 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display_input.json | 094fbe6db86f35235637fb484572f7c123ed6fc049fe4781ad3dfbfd7dcf3540
C513 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\display_raw.js | 48084392ffb848e98496a5e64832f6defa72744f710f51afca001a17652ed433
C514 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display_raw.txt | 0d66471d2d28db8153cf698bbb45debd3f49a4928831cf4ae98a2a5dc7098135
C515 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display_reason.txt | 40a62baea9ce90bda42351090bf5e6ada741818af89079f59ecc9887792478a3
C516 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\show_events.js | 70fb69b8084d42ca10b193ad5395a1d8323290095c13104c5e40d79c62200fd0
C517 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display.diff | ceaf7c9f82424566a76e814de3313147f5f9cbbf3873fc12ae1fe9741873321f
C518 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\display_restored.txt | c78f9081ea4d5586a3cbaadd06e56a594d4d8f48aae29f05dcfaab7835c896df
C520 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\software_p.py | 35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883
C521 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\support_p.py | 56ff9641855ebb1c64f9ee7787b25ccd6034171ca8f179c5cc7e03f94e41fc61
C522 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\assemble_p.py | 75e166601043b3b1ddddc0346ce6aff7d712f39622cd5f1079c4801bf5a948b8
C523 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\check_p.py | df58fa64f4b72c34f7375c5c5555b80c15cb50e4ca361d4129bc6d61b904bd62
C524 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\PLAN_29P.md | 7e119b4483c7021e4f41f38eafd82682a0ba088f09022129cea511a4f2c202ee
C525 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\CLAIMS_PLAN_29P.txt | 00a08f9c87f4d9e63aaab42b27264cae8762bec339fd342a1782efdd00650952
C526 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\plan_ticket.txt | e7a9524964e5a2d3aadbf25aa52a8dae7088182ee808acaf3430390c317e302b
C527 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\stop_raw_p.py | cfdb05e360b77ab76f24b8f6f36aeaf67b921a4cfc745e2214826a04d1b4b50d
C528 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\stop_raw_p.txt | fafb5a7ff4de2627a6e5488accdcaf0fb1aa4f07b70fcce418aea650c27363e8
C529 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\journal_stop_p.json | d4cf31f2fa4df9a9df1cb2c1038b0b03c7879cba68d93a31af50eb7737eb9033
C530 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\scan_stop_p.py | 9c5332873a92939eb72e24be3279e2566339c78d7acf868ccc2aeeb9dff2d68f
C531 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\scan_stop_p.txt | 6cac0668c75e488279536b176f22a7a238d672c9665f88514b2db73b8d99f588
C532 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\records\premises_stop_p.tsv | 4804e7dc536f87a4c90cb4e23bc4d452f22a881e1abb84432ca7fab55dbd9d6c
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C5823 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C5878 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C7073 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\CLAIMS_SIGNATURE_A_NUPLAN_2.txt | bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f
C7088 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\contact_p01.txt | 2ef789efcc4b95fe37b22bf39aefd3289232de08441e2df81d718d3b03a5d118
C8517 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3
```
