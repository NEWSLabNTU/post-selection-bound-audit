# 29M　NDPNet 原写端 P12 本机接入 [C101][C105]
Tier 1 - 错接会混淆物理动作和三颗目标。可撤下本机增量，保留全部原入口 [C101][C105]。
Action: none
2026-12-29 12:38 台北。已接至共用内存目标接口，首次手例通过。交付限本机代码与核验记录。真实成员、实际部署、现场计量、拟合和评分均未执行。未占用原任务次数 [C101][C104][C105][C110][C111][C127][C128]。

## 0　原令与已有工作 [C101][C102][C103][C104]

派单及相邻回执的两份摘要、填时绑定与末行通过相符。核本格及共用十五件和两技能版本，逐件单一引用，原两份交接回执相符。统筹代批工程，负责人放宽历史签收，仍限首读绑定和单独无标签用途。后续单格调度沿原范围。本单只给本机新增工程，未见与本岗依据冲突的原证。未改旧件或重新执行已交辅助任务 [C101][C102][C103][C104][C13][C27][C1800][C4038][C4576][C5012]。

旧接口有三处不能直接沿用。29A 的 T1 投影依赖人工校准列和玩具版本。原写端正式入口第 197 行会取真值。29L 的生产配对交接用于原窗和赢家。此次只复用普通软件中可独立调用的无标签函数，不加载旧正式程序 [C3840][C3867][C3869][C5360][C116][C120][C105][C108]。

## 1　调用、输入与交接 [C105][C108][C117][C118]

按 verify_m.py 开头绑定原软件路径，令 m 为 ndp_m。最小调用为 `p = m.project(scope, history, packets)`，`s = m.basis(p, expected_view)`，再按世界执行一次 `groups = m.triplets(s, code)`。若下游直接接共用对象，则每个世界只调一次 `bank = s.bank(code)`，把同一 bank 与 s.cell 给三颗使用，两种调用择一。无需单独再生成一份目标 [C105][C108][C121][C122]。

- Scope 接独立核定的批次、F0-29、最终原序 Anchor 及三颗 Seed。每窗原键、注册序号、原折、原锚、名单和位姿必须已绑定。history 仅收同序的名单、折、上下文、速度与覆盖列，精确名单见 _meta。沿用既有上下文位置，不给未核的十八列另造释义。原折由原函数校验 [C105][C116][C117][C118]。
- 每颗 Packet 只接该批该颗的原绑定和已独立分离、按最终窗顺序交来的 R9 字节块。原清单每窗五项取 r9_input.py 第 158 行。按原始起行、行数、物理键和块摘要核对，再调 block 核序、六模式、有限性和首个最大值。保留原块起行，不能用终窗重新编号。原字段分离须在调用前完成，禁止用此函数筛混存产品 [C101][C105][C117][C118][C3875]。
- 沿原物理菜单核全块，保留原生及替换的实际行位置和对象对，删除与 O 均不进替换菜单。按 deep_02.py 第 652 行取首选全局坐标，未调用其混合读取。按 R9 第 72 至 79 行的位姿变换进入原几何函数，只取主视图。共用 Item 以毫米给原生及相对位移，生成器保留米。空菜单窗留在总轴 [C105][C117][C118][C119][C121]。
- 选择沿共用程序首颗原生、菜单和速度列生成四种手造情形。保持 F0-29 名称，由独立传入的原视图核键、列序及锚点，再接原 signals、noise、rounded 与 intake_h.shared。三颗按同一索引共用同一只读目标。该接法只核合成接口，不代证真实锚点或实际生成配置 [C105][C108][C111][C121][C122][C123][C126]。

## 2　验收计划与结果 [C106][C107][C108][C109][C110][C111]

先定 DESIGN.md 手算与 PLAN.md 逐项期望，凭运行前摘要执行一次。原输出 records/first.txt，前后摘要及退出记录 records/run.txt。退出为零，脚本、手算、计划和适配器摘要未变。共用入口按自身清单核普通依赖。无首次意外拒绝，无修复重跑 [C106][C107][C108][C109][C110][C111][C125]。

两窗三颗覆盖满槽有外侧及仅自车。分别核原位次、对象对、空菜单、原生与相对坐标、完整几何列、最近替换及四种情形的共享目标。十七个单错按计划在批次、颗号、原绑定、窗键、序号、折、历史名单、物理键、块字节、行号、非有限坐标、并列错选、特征宽度、额外列、视图、列序或锚点处拒绝。未测非零航向、全量吞吐或实际成员读取 [C106][C107][C108][C111]。

## 3　最短未齐项 [C101][C105][C3875][C4038]

**共用工程岗的下一接点是 NDPNet 分支。** intake_h.project 限原两格，common_link.bind_view 限 F0，worlds_i.basis 另一分支按 AutoBot 特征宽度处理。可直接消费上节的 s.cell 与共享 bank，保留原名。packet_j.py 第 67 至 72 行还缺本格拟合包消费，measured_next.py 第 116 至 135 行及 supervise_p12_open.py 第 14 至 28 行尚无本格完整受监督入口。本岗未修改这些文件，未将合成接线报成现场可发 [C121][C122][C123][C124][C4463][C4513][C105]。

**原域首先要提供各颗与首读相符的原账摘要及已证独立无标签的最终窗投影。** 还须给同源原锚、姿态、上下文和速度、各颗清单与预测块及对应原版本。最短软件定位为 main.py 第 73 至 96 行及 r9_input.py 第 18 至 42、136 至 159 行。本接口核传入绑定相等与逐块一致，不认证传入者、整库来源、清单完整性或真实部署。历史签收不单列为前置。本次无站权，未核上述成员是否具备，未另开流补缺 [C101][C105][C116][C118][C3869][C3875][C4038]。

## 4　前提及扫描 [C112][C113][C114][C115][C127][C128]

本轮二十七条本机命令分三段留存，另扫四个本机脚本。原始扫描见 records/scan.txt。命中为新建、写稿、重定向、比较符及位移变量。records/register.txt 逐行附前提、背景、工具与支持编号，并补动态导入及扫描后的交付动作。未接站，无现场命令或实物目录枚举 [C112][C113][C114][C115][C127][C128]。

```claims
C101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_NDP_DENSE_ADAPTERS_29M.md | dd9375130665e3c858ac7893c4f5f24e55c783c069008f5be079e30ced99457a
C102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_NDP_DENSE_ADAPTERS_29M.txt | d88804eb81760a6c0829665c67e1bbefa63b0ae0d20d2fbf51fe8dd30c0ea3cb
C103 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\step0.ps1 | 37e86e80b29c1a55e7752e5cd86310a61fc71a86d07c79c8f582c30a78aa4196
C104 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\records\step0.txt | d221bc90b7b65408b0b1fd3abb41699a9ed2b9bb383025ffa9f3ffa94ef4cbd1
C105 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\ndp_m.py | 16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3
C106 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\DESIGN.md | f3d2e5ccfff1e8da03a11262000a62e2cc2e027956303566c752204745877cb4
C107 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\PLAN.md | 6bd74a7b1b4cdf6227d187beb4c9111aa3ce4d6014b8fa37225303d8686d72f8
C108 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\verify_m.py | 4ec80b70583caee15058fa3de86ddbbde432e8c2e84e3525b022eda103569046
C109 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\run.ps1 | b43a24891b65ac3360c659dfb0ae9bebbec2267a94e30133ce1af5b0e2f75d46
C110 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\records\run.txt | 6bda1d9c3ba85d2402fca83a4b62eb264d7226cb71f7c1f049e15d75260b35b0
C111 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\records\first.txt | 13f39de911fa0ec23bb974f4e3641fc0efb945d769ddaad6a52aaed4becc55b9
C112 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\audit_m.py | 0edef29b5d09d9f345a827e7b875e33ab53710d282c66f0fc84716b326865902
C113 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\records\commands1.jsonl | 94dc62fbcf2df8757ca3045d96d19dc6922ff0b8a896ec86065744f3f86cca8c
C114 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\records\commands14.jsonl | d45d0fd504d9055a8cd2c6244e32b2c2eaabdc882a4f7189c28dcedf96e31856
C115 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\records\commands23.jsonl | 2229c8160060d5a910500c2137abc3f6d0633dbaf93f7222f38dc956fd7f7f63
C116 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C117 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb
C118 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | 421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb
C119 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C120 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C121 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C122 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\worlds_i.py | 86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a
C123 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\common_link.py | 78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae
C124 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\packet_j.py | b4cfdab1e87efa9a0a2a5660a09a1fa90a948f59f5c613abe5d5fdab8222b118
C125 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\entry_h.py | d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c
C126 | sha | T5\cl1329_keyan11\primary_29a\shared\shared_target.py | 1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3840 | sha | T5\cl1329_keyan11\primary_29a\P12_INPUTS_29A.md | 10e9c5bf9da9fc44602617bacb4438ef0e27c9276fb61aaf9a3cf5699a2e968e
C3867 | sha | T5\cl1329_keyan11\primary_29a\HANDOFF_P12_29A.md | 8e20bffcaa61e99cefb92b6e4ea62f1dd64d2c3576cfd9cd702776eb0c59f5af
C3869 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\admin_29b\HANDOFF_NDP_ADMIN_29B.md | b3ca30e87dde49b9ca52516b6b0c5e53e3af52240f8e7fc0c6801c459e89bf59
C3875 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4463 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C4513 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C4576 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PER_CELL_29J_r3.md | 4304ce4fb78103de7761f95b12bdb7ac6ffa235e7bf4ca9e02f3777006562bfd
C5012 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_ACTIVE_29K_r2.md | 3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af
C5360 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ndp\HANDOFF_NDP_29L.md | 5e3e65b8596be7bbc19482ead674585047d6df822f108742062f77fa09a6f3c4
C127 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\records\scan.txt | 88fc95431269f0fcb6ca6ba09fb838d86a9ed179c7dae07fb22bafa6ff3c0b71
C128 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\records\register.txt | 51b0e603a46c38526ab49a1a21b3229bf1024f43289b68bc456a8b276c5f5ed9
```
