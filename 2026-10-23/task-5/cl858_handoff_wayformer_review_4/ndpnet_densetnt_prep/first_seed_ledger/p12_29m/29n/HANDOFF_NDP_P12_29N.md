# 29N 第四项　NDPNet 首读核对与实跑候选 [C201][C205][C212]
Tier 1 - 误接会用错输入来源。保留原程序，本地候选可独立撤下 [C201][C5650]。
Action: none
2026-12-29 13:04 台北。先交 REQUEST_NDP_29N.md 与 PORT_N.md，行政请求未发。只交本机无标签接入候选及手例。未接站、取实件、填签、部署、启动拟合或评分。无真实次数使用，无其他格前置。本件不签发现场许可 [C201][C205][C206][C217][C225][C226]。

## 0　核准与唯一性 [C201][C202][C203][C204]

仅沿本单与相邻回执。两件摘要、填时绑定与回执末行核符。核派单引用十件、本机两技能与原接入七件源码，所选编号各一条，29M 回执相符，另建本岗空目录。29M 只接到内存，当前仍须核首读来源并装配实际输入。负责人允许独立并行，放宽旧签收，未给本岗接站或评分权限。未见与本岗派发理由相抵触的文证。无新现场号，未占原编号 [C13][C27][C1800][C201][C202][C203][C204][C4038][C5556][C5650][C5651][C5756][C5800]。

## 1　第一交付与可核来源 [C205][C206][C210][C211]

**第一缺件为首读当次实际生效的配置绑定及其独立部署对照。** 主程序第 359 至 380 行要求正式配置与原绑定一致。parent30.py 第 7 至 21 行给出固定输入和原引用约束，receipt_args.py 第 28 至 44 行限定原三颗。已从普通源码提取候选参照，无法据此断言该版本当时已经装入 [C116][C207][C208][C209][C223][C224]。

- 首读配置岗提供 first，落地岗提供 landed，独立保管岗提供 evidence。逐颗比原账、原引用和落地登记的清单、载荷、检查点与已有特征绑定。仅缺历史签收不挡，不重建旧签收。清单行及原流读法分别定位 r9_input.py 第 136 至 159 行及 deep_02.py 第 628 至 652 行，不调用后者的混存分支 [C116][C118][C119][C205][C206][C210][C4038]。
- 受控包内固定命令为 `python3 -I -B -X utf8 admin_only.py`，仅收三方已经核实的行政投影。输入字段、原持有人和返回规则见 PORT_N.md。只比对原行政信息，不能用不能证明隔离的文件生成投影。只读命令退出零也仅表示投影一致。脚本不具备认证签发人、取得审批或开站能力 [C205][C206][C209][C210][C211]。
- 尚需证明原名单、缓存索引、历史特征、三份清单及三份 R9 预测整件独立纯净且摘要同源。另需原终窗有序支持和锚点依据。支持摘要是传入两侧对齐用的内存校验，可用已有独立投影计算。没有要求历史另签该格式。缺来源、混存或未知均不可开，禁止为补证另开流 [C201][C205][C206][C210][C3875][C4038]。

## 2　实际接入点 [C105][C206][C212]

原域按既有审计能力提供 `open_member(role, digest)`。该能力须在打开之前绑定不可替换的原件、允许名单和当前摘要，登记实际打开动作。候选不根据文件名拼接路径。原行政投影和独立视图由原岗保持固定，按 PORT_N.md 在读段仅一次调用 `reader.read()`，把返回投影交 `ndp_m.basis(projection, reader.view)`，每个世界调用一次 `src.bank(code)`。三颗共用同一只读目标。拟合与监督仍归共用岗 [C105][C121][C122][C206][C212]。

按原名单顺序验物理清单，按注册序对齐原终窗、折与历史，再在每颗同一柄内按原偏移取块。整表和清单按原字节核对，整条预测流依赖开件前独立整件绑定，实际消费的块由 29M 核摘要、动作、首选及原几何。未为重算整流或副视图增加读取。不会由旧误差恢复终窗 [C105][C116][C117][C118][C119][C210][C212]。

## 3　验收与未比项 [C213][C214][C215][C216][C217][C218]

NOTES_N.md 和 PLAN.md 先锁手算、脚本及单错预期。首次 records/first.txt 通过，records/run.txt 记录退出为零，前后摘要一致。手造小规格走同一装配函数，九件各取一次，三颗均从物理序取指定两块，跳过中间非终窗。核原动作位置、坐标及同窗三颗目标同对象，句柄全部关闭 [C213][C214][C215][C216][C217][C218]。

十七个单错按预定原因拒绝，其中六类行政错误零开件。另验同一读入器二次使用拒绝、固定行政命令在部署错误时只回预定状态且子进程退出一。没有意外首错。固定正式规格未做成功放行，未核实际资源、部署、认证凭据、隔离句柄、现场审计和访问计次。下步由统筹先核行政来源与固定包并分配编号，实际读取须另核环境、原批准范围及当次控制 [C201][C205][C206][C214][C215][C217][C218]。

## 4　前提与扫描 [C219][C220][C221][C222][C225][C226]

本会话本次二十二条原命令分三份留存，另扫八件脚本。命中为新建、写新稿、记录重定向和代码比较。records/register.txt 逐条列前提、背景与工具，补足动态引用、合成子进程和收尾。原扫描见 records/scan.txt，无现场命令 [C219][C220][C221][C222][C225][C226]。

```claims
C201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C202 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C203 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\zero.ps1 | ee58b6070c189088e96e802aeba57ba455e6c1a5fc0f52b0b400cda48b66eb8a
C204 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\records\zero.txt | 007e7becc42ec42a377703aa65c46a1936ea48ea92902341775a5f87af08689c
C205 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\REQUEST_NDP_29N.md | 6aaabafe52c0c3c500f69e47526b3ce4431ef083335a1eb8656ec433d6a71bc8
C206 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\PORT_N.md | 485124311137838ae4d0f51598b3d75302382efd4279b8210f9aa65296ca7960
C207 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\build_n.py | 79dec5dbd89af6a8e81b16b4a2eec667949a4501946c55b718e4e014705a4dfc
C208 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\records\build.txt | 8026f277c930f78f71cd5415c8f12382e672163932b1894869866029bac14220
C209 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\reference_n.py | a17fc007a8871ec9b896c715abce386b74396f8e6d984fee74f545ffdd6fafa0
C210 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\preflight_n.py | 7f3c7cf34e13693d77ea02b1e5a8dbbf8a4890d40d754df883221fa505fe514b
C211 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\admin_only.py | 630755234ff4eb20f3bd3de0a20e3b860296d94b30d827e41752abcf1c74cfae
C212 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\reader_n.py | 79a546750d92ca081096cdb171e6a7f03903b8b6bc911ce9a7b7347ef6799cdc
C213 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\NOTES_N.md | 5fd2729c93468818302fa594df15d75d788fab91fd8aec737d086d9fb671b272
C214 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\PLAN.md | d69dffd777149e09d61c73ee8e093f7281820d5676f3c01c3840fd87876a0206
C215 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\verify_n.py | 79b88ba489b4f70a037f10d79282b37b29cd083e8fd6d07a656f7e1ac9af3e6b
C216 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\run.ps1 | 77dbe0bcba86773bc862fffb5a5a6c7303e1274ace3cac3d70efb8482fd86e1c
C217 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\records\first.txt | b0fd9dc40a0609b4fd271e3936bbfa3bae599b800152fb1f2722f27068bd03b6
C218 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\records\run.txt | ce483990a6b6cf4aee5fa6d46c0698a6191f4557b5c882d27bb321b280f438bb
C219 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\audit_n.py | f2ac9f10de31ef1a855a49bc196945524891ac4e92b9094335a7c84878404538
C220 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\records\commands1.jsonl | ab0d4f65d70794e12013a6a6320c27da5941097630f4cfff28a6ba320bfee71e
C221 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\records\commands12.jsonl | 936e72d043230503344f3244952421a736b73e0549d2121eee36fdb649b352d4
C222 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\records\commands18.jsonl | 2dbf96612f7da804f05698f4bf8e93ad511e8c65d10135c0c932746a7cc2e14d
C223 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\parent30.py | 25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4
C224 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\receipt_args.py | fbe61b54726985e6355541532f435d4d1298c9b19f06cb0f7c3fa40af177b04a
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3875 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5556 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_NDP_DENSE_ADAPTERS_29M.md | dd9375130665e3c858ac7893c4f5f24e55c783c069008f5be079e30ced99457a
C5650 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\HANDOFF_NDP_P12_29M.md | 99aac36bb0cdda158c9417a7cfb7370dde9159b729ce1037f6b0a26726ca2498
C5651 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\CLAIMS_HANDOFF_NDP_P12_29M.txt | ad3eff1faa6b59c363361512c77392790bcbb11d11deed8ad89486b470ad15c9
C5756 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29M_r4.md | fb994603e3e911a436180c41ae14961eed08ecfa5bfcb4c74a088a36c4c6c68e
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C105 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\ndp_m.py | 16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3
C116 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C117 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb
C118 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | 421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb
C119 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C121 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C122 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\worlds_i.py | 86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a
C225 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\records\scan.txt | de0c7326512dfe3844d440371c666f6560ad66b7527330a68f7a50f35b18fa99
C226 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\records\register.txt | 2e17fd3a6d7e3c13684fb47d7eb271ab7063d060f405171c00e9cf7b1e621c84
```
