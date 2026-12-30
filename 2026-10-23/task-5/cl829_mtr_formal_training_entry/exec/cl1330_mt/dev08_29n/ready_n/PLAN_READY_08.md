# 开发 08 三行行政比对事前计划　29N ready_n [C90][C91]
Tier 1 - 将请求原文误当核准原件会伪造就绪状态。三项分列，仅核指定版本，空位不得自补 [C82][C88][C90]。
Action: none

## 0　第零步 [C90][C91][C94]
本单与上两单派发回执均核存在、末行及填时后摘要，正文和相邻回执与指定值一致。两份交接由原回执锁定。第 07 版两技能实文件与发布表相符，沿纪律 v4 [C01][C02][C03][C04][C60][C61][C62][C63][C88][C89][C90][C91][C93][C94]。
原三行是定向行政请求，前单状态均未证。上一交班已有单项比较函数，但未接固定三行的原件版本与汇总。原出具安排归原岗，原答未批读取。本岗只做本机增量。无文件与新令要求、前单核收或分工相反。旧行政记录不作现场证明，不追未点名实件，不重跑旧例 [C06][C15][C54][C62][C75][C81][C82][C83][C88][C90][C92]。

## 1　首次验收和手表 [C03][C90][C95][C97]
原附件按已验字节绑定。固定入口 ready08.py 127b0dc2a276547db8234788700e03a36289d4bcbce7c1a943f025f9886de01e [C95] 不接受文件参数，前单普通代码按绑定只在本机载入。核准位按原三行固定，本轮均空。只运行一次本机命令。组合手例用虚构版本、全量五、匹配三、不同组五，初始差数均零。不构造任何身份记录、权限或现场件。反例每次改一个字段或替换一个固定条目，解析用例在独立虚构版本内核，旧输入不动 [C75][C81][C82][C88][C90][C95][C97]。

| 性质 [C90] | 脚本及 SHA-256 [C97] | 必过及预期 [C95][C97] | 单改须拒 [C97] | 依据 [C90] |
|---|---|---|---|---|
| 只认指定三行 | check_r.py 0efbc5ba676dcfee74b459f58bb26d63294be7a485fb41a626b739bb9d8d5d2d [C97] | 核准三行按逆序到，三键各得行政相符，总数三 | 只增加第四项、只复用第二个核准位为首位、只把第二项角色改成首项，各须拒 | [C82][C88][C90] |
| 名与版本先核 | check_r.py 0efbc5ba676dcfee74b459f58bb26d63294be7a485fb41a626b739bb9d8d5d2d [C97] | 三项与独立固定版本相符才比较 | 仅对中间件附一个空格须因版本拒，另只撤整组核准绑定也须拒收 | [C75][C81][C82][C90] |
| 缺件独立 | check_r.py 0efbc5ba676dcfee74b459f58bb26d63294be7a485fb41a626b739bb9d8d5d2d [C97] | 依次每次只撤某一份，余两项仍核，缺的一项记未证 | 只把同一项换为多一个外层字段、重复一个键或加非约定明细字段的虚构样本，均须拒 | [C62][C75][C88][C90] |
| 原比较结果须传到组合 | check_r.py 0efbc5ba676dcfee74b459f58bb26d63294be7a485fb41a626b739bb9d8d5d2d [C97] | 三项一致只回行政版本相符 | 分别只改装包版本、规范比对不符数、分组去重数，均须拒 | [C75][C81][C88] |
| 本机原入口的输出边界 | check_r.py 0efbc5ba676dcfee74b459f58bb26d63294be7a485fb41a626b739bb9d8d5d2d [C97] | 本单没有单列已核准原件的名称与版本，固定命令应仅一行，三项未证、相符零、退出零、标准错误空 | 上文单增一项和单增明细应在输出前拒绝。手例不进原入口 | [C82][C88][C90][C95] |

## 2　前提及范围 [C03][C90]
首核 records/intake_r.txt，前提见各行，工具 intake_r.py、paper_r.py 和原文证程序。首跑前固定本计划、相邻回执及脚本，跑后核回。原输出 records/check_r.txt 与 records/status_r.json。原 Codex 命令扫描、前提和首次不符情况随交班。无服务器和外部动作 [C03][C05][C90][C93][C94][C95][C96][C97]。

SUPERSEDED-OK DISPATCH_PRIMARY_29N.md 本轮前单共用限界和原岗划分 [C01]。
SUPERSEDED-OK CLAIMS_DISPATCH_PRIMARY_29N.txt 第一单回执 [C02]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单指定的第 4 版纪律 [C03]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 按本单锁定两份技能的发布版本 [C04]。
SUPERSEDED-OK gate_all.py 仅沿本单文证工具 [C05]。
SUPERSEDED-OK DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md 只取开发颗第三节及既有查因依据 [C06]。
SUPERSEDED-OK OWNER_MTR_08_SIGN_29M.txt 只用本人签署两句及保留逐笔审批的原答 [C15]。
SUPERSEDED-OK GAPS_08.tsv 只取三条指派缺项 [C54]。
SUPERSEDED-OK HANDOFF_DEV08_PC_29N.md 保留原行政附件和出处 [C60]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV08_PC_29N.txt 核前单正式交班 [C61]。
SUPERSEDED-OK P12_AND_DEV08_EXECUTORS_29N.md 上一接点的分工 [C62]。
SUPERSEDED-OK CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt 上一接点的派发回执 [C63]。
SUPERSEDED-OK joint08.py 只调上次已验的行政比较函数 [C75]。
SUPERSEDED-OK PLAN_C125.md 只承接原验收边界 [C78]。
SUPERSEDED-OK CLAIMS_PLAN_C125.txt 核前单计划 [C79]。
SUPERSEDED-OK C125_ADMIN.json 已验三项版本和计数口径 [C81]。
SUPERSEDED-OK C125_REQUEST.tsv 仅本单 C6011 所指三行原问 [C82]。
SUPERSEDED-OK accept_j.txt 只供核已验范围 [C83]。
SUPERSEDED-OK HANDOFF_C125.md 三项绑定及未证状态沿用 [C88]。
SUPERSEDED-OK CLAIMS_HANDOFF_C125.txt 上次正式交接回执 [C89]。
SUPERSEDED-OK PRIMARY_ORIGIN_AND_SETUP_29N.md 仅本单第 3 条的本岗部分与共用限制 [C90]。
SUPERSEDED-OK CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt 核本单填时摘要 [C91]。
SUPERSEDED-OK P12_FIT_AND_DEV08_ISSUER_29N.md 仅作原岗权限分工依据 [C92]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C06 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99
C60 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\HANDOFF_DEV08_PC_29N.md | 42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\CLAIMS_HANDOFF_DEV08_PC_29N.txt | d03d8af699aca6e3deae1e0196cb7d963cc3f46a484089fc47e968af6372adc1
C62 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AND_DEV08_EXECUTORS_29N.md | 37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6
C63 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt | f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\joint08.py | 030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\PLAN_C125.md | aea1dc5148ebb6c6d5b422a1a99fd8c78d31d3521ae75af57139eaeed8ffee05
C79 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\CLAIMS_PLAN_C125.txt | b934ce6deca1d47f96b9ce4582a07bbb5ccdd93eb03f5278f6136aafa0826d36
C81 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\C125_ADMIN.json | 48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\C125_REQUEST.tsv | af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba
C83 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\records\accept_j.txt | 9e6ac7a08599b7fd42363f6d89777a387281f2a66c97a876b66e65a1bd83c0dc
C88 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\HANDOFF_C125.md | 4d3729d388004e40eebc3ec430c082c57fb1dda9eacb87c8e85380988b5ec02d
C89 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\CLAIMS_HANDOFF_C125.txt | d64736c91a6116cc329f505d140b24b436ccc41bfe14680003c638bd57ec133c
C90 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_ORIGIN_AND_SETUP_29N.md | 30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be
C91 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt | f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df
C92 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIT_AND_DEV08_ISSUER_29N.md | 2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853
C93 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\intake_r.py | cf69543c134f77456a7852d30a406284664e905c6d56e85a7de8de363cb7b66e
C94 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\records\intake_r.txt | 3fcbcb52e64e47808d9429486e77780d6309adab68c343ca604548c11c1bc305
C95 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\ready08.py | 127b0dc2a276547db8234788700e03a36289d4bcbce7c1a943f025f9886de01e
C96 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\paper_r.py | d980a50ef24a4a3249eae6e1e834927c0c715356306ec9d61d1f40a5acfbaf24
C97 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\check_r.py | 0efbc5ba676dcfee74b459f58bb26d63294be7a485fb41a626b739bb9d8d5d2d
```
