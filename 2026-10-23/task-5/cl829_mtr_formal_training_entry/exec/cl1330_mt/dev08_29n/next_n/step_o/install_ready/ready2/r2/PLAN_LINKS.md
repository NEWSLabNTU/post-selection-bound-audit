# 241 开发 08 部署与判定接点的增量验收 [C257][C258]
Tier 1 - 把安装记录当成生效授权或移植旧匹配数会错误放行。本次仅核本机文证并用虚构行政字段验新接点 [C03][C15][C257]。
Action: none

## 0　接单 [C257][C258][C267][C268]
先核相邻回执、末行和填时后摘要以及两件来文版本。本岗及共用十五项定位按原输出，原安装实收由核收程序和原行政记录承接。原装配交班先于原安装令，故原待装状态与后来的十六件已收相容。旧环境报告明列原程序和安装对应仍缺，原两句处置未扩大。上述理由与本岗已核文证未见矛盾 [C15][C228][C255][C257][C259][C260][C262][C266][C267][C268]。
本次沿研究规范第七版及第四版纪律。只使用本机原程序与行政文本，不核其他岗。原始安装双流、元信息、真实输入、私件及权利均不打开。已绑文证程序按自身设计核本单列出的文证，不重跑软件安装、原核收或原验收 [C03][C04][C05][C154][C257][C288]。

## 1　验收计划 [C03][C257][C286][C287][C289]
下表路径相对本计划目录。先固化本文及其回执，再将摘要作为命令实参。bind_receipt.py 的两个输出只由本次程序排他新建。check_links.py 正例仅到假调用，反例各在独立内存副本上只改一项，核精确拒因且转交次数为零。第二次提交例累计只允先前一次。不导入业务模块，不检验算法本身 [C199][C208][C257][C286][C287][C289]。
|性质与原据 [C257]|核对文件及版本 [C286][C289]|应通过 [C287]|单改应拒 [C289]|
|---|---|---|---|
|原回读接至装配和 C1 [C194][C195][C204][C245][C247][C260][C266]|bind_receipt.py ed4e341de90826407e58d7369fdf5f4b5b844e6d65358e52e2a9035597f8d7d7 [C286] 及 check_links.py 21f79314e3cf12491188c27b681ba9594f977a9464f2ea6c05b5c7f7cc2ee802 [C289]|核收同号、两退均零、原版本与十六件树相符，仍只证明软件 [C260]|改部署收据指向，拒于安装收据比对 [C287]|
|登记链、引用与签署区分 [C31][C158][C284][C285]|bind_receipt.py ed4e341de90826407e58d7369fdf5f4b5b844e6d65358e52e2a9035597f8d7d7 [C286] 及 check_links.py 21f79314e3cf12491188c27b681ba9594f977a9464f2ea6c05b5c7f7cc2ee802 [C289]|引用相同，候选未签状态保留，另造不同于旧签的声明投影可转交 [C158][C287]|只换成排除相关节的旧签，拒于签署范围 [C284][C287]|
|总数和规范窗序 [C37][C81][C199][C201][C207]|check_links.py 21f79314e3cf12491188c27b681ba9594f977a9464f2ea6c05b5c7f7cc2ee802 [C289]|取本颗正式索引总数，给独立规范版本 [C37][C287]|只改总数或只去规范版本，各自拒绝 [C287]|
|匹配数、名单、五输入、分组 [C201][C202][C203][C234][C280][C281]|check_links.py 21f79314e3cf12491188c27b681ba9594f977a9464f2ea6c05b5c7f7cc2ee802 [C289]|独立虚构匹配数，三方名单同版，按原定义确定的组映射与原文件相符 [C287]|单去匹配数、单换名单、单换一个输入版本或单换核回分组，分别拒绝 [C287]|
|同次入口和原验证先后 [C199][C208]|check_links.py 21f79314e3cf12491188c27b681ba9594f977a9464f2ea6c05b5c7f7cc2ee802 [C289]|完整三项和规范版本按原参数同次送达一次 [C287]|只改单一模块来源，拒于来源检查。另以同一进程第二次提交验拒 [C287]|
|两颗原部署及原模块对应 [C17][C22][C169][C171][C172][C186][C235][C259][C275][C277][C279][C281]|bind_receipt.py ed4e341de90826407e58d7369fdf5f4b5b844e6d65358e52e2a9035597f8d7d7 [C286] 及 check_links.py 21f79314e3cf12491188c27b681ba9594f977a9464f2ea6c05b5c7f7cc2ee802 [C289]|逐颗绑定三个接口和包外导入，虚构原件、版本与安装观测全符时只回比对相符 [C287]|单改为测试文件路径、改安装版或改原字节分别拒绝 [C287]|

## 2　前提和扫描 [C03][C267][C268]
本轮起点与版本见 records/admit_links.txt。后续原记录依次为 records/plan_ticket.txt、records/bind_receipt.txt、records/check_links.txt。脚本运行前后各核版本，全程仅本机。最终交班附从本轮 Codex 调用记录生成的逐项前提底单、破坏性命令扫描原文和未覆盖说明 [C03][C267][C268][C286][C288][C289]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版纪律 [C03]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 仅用指定第七版发布表 [C04]。
SUPERSEDED-OK gate_all.py 本机文证门 [C05]。
SUPERSEDED-OK OWNER_MTR_08_SIGN_29M.txt 原答仅两项处置 [C15]。
SUPERSEDED-OK scoring_entries.py 只核第六颗原装配入口 [C17]。
SUPERSEDED-OK f3_inputs.py 只核第六颗原装配依赖 [C22]。
SUPERSEDED-OK PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md 只核本颗登记引用 [C31]。
SUPERSEDED-OK REPORT_DEV08_I01_r2.md 本颗 I01 原行政汇总 [C37]。
SUPERSEDED-OK C125_ADMIN.json 本颗前期管理依据及明确留空项 [C81]。
SUPERSEDED-OK intake_o.txt 两技能已验原记录 [C154]。
SUPERSEDED-OK MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md 仅绑定原文字与签字位 [C158]。
SUPERSEDED-OK mtr_binding.py 旧第六颗程序仅作引用来源 [C169]。
SUPERSEDED-OK scoring_entries.py 只核第七颗原装配入口 [C171]。
SUPERSEDED-OK f3_inputs.py 只核第七颗原装配依赖 [C172]。
SUPERSEDED-OK mtr_binding.py 旧第七颗程序仅作引用来源 [C186]。
SUPERSEDED-OK DEV08_SOFTWARE_PC.zip 安装回执所指普通原档 [C194]。
SUPERSEDED-OK SOFTWARE_08.json 安装回执所指普通清单 [C195]。
SUPERSEDED-OK boundary08.py 仅本颗已验普通源码版本 [C199]。
SUPERSEDED-OK dev08_entry.py 仅本颗已验普通源码版本 [C201]。
SUPERSEDED-OK f3_inputs.py 仅本颗已验普通源码版本 [C202]。
SUPERSEDED-OK joint08.py 仅本颗已验普通源码版本 [C203]。
SUPERSEDED-OK mtr_binding.py 仅本颗已验普通源码版本 [C204]。
SUPERSEDED-OK scoring_entries.py 仅本颗已验普通源码版本 [C208]。
SUPERSEDED-OK HANDOFF_ASSEMBLE_O.md 原装配验收范围 [C228]。
SUPERSEDED-OK CLAIMS_HANDOFF_ASSEMBLE_O.txt 原装配验收凭据 [C229]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 两旧颗名单、组、计数分工 [C234]。
SUPERSEDED-OK d03_scoring_r3.sh 仅旧两包部署清单文字 [C235]。
SUPERSEDED-OK pack_contact.py 原装包算法及凭据构造 [C241]。
SUPERSEDED-OK INSTALL_08_241.sh 仅核指令身份，已用不发 [C245]。
SUPERSEDED-OK INSTALL_CONTRACT_08.json 沿原安装核回契约 [C247]。
SUPERSEDED-OK HANDOFF_INSTALL_CONTACT_08.md 仅原待装稿的装配出处 [C255]。
SUPERSEDED-OK CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt 原待装稿收据 [C256]。
SUPERSEDED-OK PRIMARY_PREP_LIVE_LINKS_29O.md 本次生效第三项 [C257]。
SUPERSEDED-OK CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt 本次生效回执 [C258]。
SUPERSEDED-OK HANDOFF_P06_CURRENT_O.md 仅环境岗共用版本要求 [C259]。
SUPERSEDED-OK receive_MT08SW29O01.txt 只取本次软件回读的原验证记录 [C260]。
SUPERSEDED-OK MTR_08_SW_INSTALL_29O_r2.md 只认已用安装令 [C262]。
SUPERSEDED-OK CLAIMS_MTR_08_SW_INSTALL_29O_r2.txt 已用安装令回执 [C263]。
SUPERSEDED-OK receive_MT08SW29O01.py 只读原核收程序，未重新运行 [C266]。
SUPERSEDED-OK current_o.py 只沿原环境接口 [C275]。
SUPERSEDED-OK ORIGIN_REQUEST_N.json 沿原观测的角色，未充发布 [C277]。
SUPERSEDED-OK r03_full.sh 旧装配程序路径依据 [C279]。
SUPERSEDED-OK rehearse_mtr.py 只沿原分组关系 [C280]。
SUPERSEDED-OK prepare.py 旧两颗组装字段依据 [C281]。
SUPERSEDED-OK SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md 原设计签署明确排除条款 [C284]。
SUPERSEDED-OK DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md 仅被签设计原稿 [C285]。
```claims
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C17 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C31 | sha | T5\cl1332_mtr_nuplan_118\exec\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md | 32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4
C37 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_I01_r2.md | 25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77
C81 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\C125_ADMIN.json | 48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3
C154 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\intake_o.txt | fa2e6a3e01161492b7dcef4dd12059d7ff852868ac8a489cbb49785f947e5ed0
C158 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C169 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\mtr_binding.py | e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde
C171 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C172 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C186 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\mtr_binding.py | b247c9cab43f82cf9f32fa46cac8cec6c65f0a25280011fd16cb203fb20719dd
C194 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\DEV08_SOFTWARE_PC.zip | ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116
C195 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\SOFTWARE_08.json | 2a0d39219edf823ba9c6d0042a84881b1ada759f38c05568b1943aa53472a7d4
C199 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\boundary08.py | 7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902
C201 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\dev08_entry.py | 971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c
C202 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\f3_inputs.py | efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998
C203 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\joint08.py | 030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850
C204 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\mtr_binding.py | af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447
C207 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C208 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\scoring_entries.py | 8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca
C228 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\HANDOFF_ASSEMBLE_O.md | dbc51d172488886017af2d0b8a434dccb3b7ee8ab49c327a4d5538d757730154
C229 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\CLAIMS_HANDOFF_ASSEMBLE_O.txt | b814533e1f2bba999643232ff148a340a69595da48a9e755f0f894d8dfc26097
C234 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C235 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230
C241 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\pack_contact.py | eae2b2537aada0487c93bc46da951d7440662795d78bae199eeaa050cb89d034
C245 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\INSTALL_08_241.sh | a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb
C247 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\INSTALL_CONTRACT_08.json | 6728e5f07c7a7708743b32359f22b4ba7d883af83e31835d3aa50dc0495a946c
C255 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\HANDOFF_INSTALL_CONTACT_08.md | 5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f
C256 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt | 287615d554000dca8331e73ab8a0b8e82d49ad2724b54b0ad3b8d8e6e2dcba16
C257 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d
C258 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt | 3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637
C259 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\HANDOFF_P06_CURRENT_O.md | 1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897
C260 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\receive_MT08SW29O01.txt | 312925ab5986f00da9f3288d7de628b111cd2f403b6a9feab662036d4814c3a9
C262 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_08_SW_INSTALL_29O_r2.md | 6f264310c162188880f66b9224e90aa9b292a3da05edc88e6c6623af631f1fdd
C263 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_08_SW_INSTALL_29O_r2.txt | c3440c55e472c2abc7fb9414f4f3183bf76276ebf983583ec5bc5d703d7a543e
C266 | sha | T5\cl_mainline_coord_resume_20261226\takeover\receive_MT08SW29O01.py | 9624a09e5e62a518011fa6fd3c4c519606d451db8d712bbd450d7ee62c607228
C267 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\admit_links.py | 1e0c1b6d4010541cabcddb30449e5be28f6e98f779200092f218263b1f54dc34
C268 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\records\admit_links.txt | f21122daa036021f4d300019dd16852e420e21c4dbfe3b734458edfad4cdb7e4
C275 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\current_o.py | 99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc
C277 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\ORIGIN_REQUEST_N.json | 4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8
C279 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\r03_full.sh | 454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109
C280 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\rehearse_mtr.py | f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7
C281 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C284 | sha | T5\cl783_mtr_design_r10\SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md | 8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5
C285 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C286 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\bind_receipt.py | ed4e341de90826407e58d7369fdf5f4b5b844e6d65358e52e2a9035597f8d7d7
C287 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\join_once.py | ef462df9f0c33371fdc6c2132cfb23183779571635b040cf2c5c0a6fb454e5a4
C288 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\ticket_links.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C289 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\check_links.py | 21f79314e3cf12491188c27b681ba9594f977a9464f2ea6c05b5c7f7cc2ee802
```
