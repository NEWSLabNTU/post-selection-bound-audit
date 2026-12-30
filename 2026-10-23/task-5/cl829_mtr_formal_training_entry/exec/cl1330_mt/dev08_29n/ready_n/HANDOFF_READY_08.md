# MTR 开发 08 计数与版本比对　241 岗 ready_n 交班 [C90][C91]
Tier 1 - 将原问当成原证可能误报判定前件齐备。缺少核准绑定就保留未证，按原出具方补同号版本 [C82][C88][C90]。
Action: none

**本机状态为相符零项、未证三项。** 本单第 3 条点名的 C6011 只含三行问题、责任方和用途。没有为这三行逐项指定可读的纯行政核准原件和版本。三处固定核准位均空。该结果只说明这份候选没有可比的补件，不推断原域记录是否存在。没有代原岗销缺 [C54][C81][C82][C88][C90][C95][C101][C102]。

## 0　第零步 [C90][C91][C94]
本次相邻回执与正文、前两单及回执均核存在、末行通过、填时后摘要及绑定摘要相符。两份原交接和前次计划均核回执。沿用第 07 版 research-core、research-analysis 和 v4，两技能实文件与发布表一致。原始输出 records/intake_r.txt [C01][C02][C03][C04][C60][C61][C62][C63][C78][C79][C88][C89][C90][C91][C93][C94]。
原行政附件已给三项的单项比对口径，旧验收只覆盖分支。原问不含具名补件，原答只签处置。原保管岗核原域，本岗只接固定三行。两岗分工、原可见范围和上单状态相符，未见与新单理由矛盾的行政证据。原件只作引用或已验函数复用，首错与差异留在前两份交班第 3 节。未重开旧拒、原核验、原打包或研究入口 [C06][C15][C54][C60][C62][C75][C81][C82][C83][C88][C90][C92]。

## 1　固定入口、三行和责任边界 [C75][C81][C82][C95]

本机版本 ready08.py 127b0dc2a276547db8234788700e03a36289d4bcbce7c1a943f025f9886de01e [C95]。在 ready_n 的准确调用是 `python -IB -X utf8 ready08.py`。本次已由检查程序隔离运行一次，无需再跑。它只读相邻 joint_n 下固定的 C125_REQUEST.tsv、C125_ADMIN.json、joint08.py，逐份核字节版本，核三行及对应角色，载入已验行政比较函数。无路径参数、文件搜索、标准输入或新装配读取。标准输出只有相符数、未证数、总数和三个版本状态 [C75][C81][C82][C95][C97][C101][C102]。
只有原岗核准的纯行政投影才可按名与外部固定版本接入。内存调用为 `ready08.compare_approved(packets)`。按三行顺序对照 APPROVED 中的核准名与字节版本，内容仅为 key、source、check，后两组沿原接口的计数和版本字段。独立实名比较、原始明细与身份摘要均留原域。现版不接任何未列名输入，不能自行补名、改常量或使用手例填空。即使今后行政相符，仍不证明出具人身份或实际授权 [C75][C81][C82][C88][C90][C95][C97]。

| 原问 [C82] | 当前版本状态 [C101] | 需要由原出具方独立证明的内容 [C88][C90] |
|---|---|---|
| C1 | unverified | 原包出具岗和登记保管岗核判定生效登记、核定包、实装版本、颗号和正式索引、检查点、登记常量的对应。准备程序版本不能代实装 [C81][C82][C88] |
| C2 | unverified | 正式索引和缓存保管岗核同号受控映射、原规范窗序比对凭据、覆盖数、重复数、漏窗与规范差数。原窗文件版本不能代规范比对 [C81][C82][C88] |
| C5 | unverified | A1 与分组登记岗核非演练登记、五输入及分组版本、匹配及唯一计数、有序身份不符数、全窗键覆盖差数与不同组数。全账计数不能代匹配数 [C81][C82][C88] |

只留原三行定向文字，不再发第二份请求。未接站、未开共用日志、名单正文、身份、业务材料、缓存或研究数据，未用任何实际权限，未占号或外发。未扩到评分或其他任务 [C82][C90][C95][C104][C105]。

## 2　验收计划和实际结果 [C97][C98][C99][C100]
先锁 PLAN_READY_08.md 77015ead3ca5de3d6b57ce975af885cc434609f6740e2e321401750a300fd18b [C98] 与相邻回执 d67d6f8638959846819050ceb5a5fdad272d2dd32689365f0211a85f23e3ff0f [C99]，原核证输出 records/gate_plan_r.txt [C100]。首次核对程序 check_r.py 0efbc5ba676dcfee74b459f58bb26d63294be7a485fb41a626b739bb9d8d5d2d [C97]。精确调用见本机命令 R18，依次传脚本、计划和回执摘要。原输入和检查版本前后相同，验收首退零，未意外拒绝或补跑 [C97][C98][C99][C102][C104][C105]。
台北 2026 年 12 月 29 日 13 时 25 分 49 秒原输出落盘。records/check_r.txt 第 39 行逆序三行组合手例相符，第 40 至 42 行各单缺一份时只该项未证，第 43 至 53 行十一个有意拒例均与预期一致。拒例只调合成输入的内存比较，不签发。第 57 行本机候选退零，标准错误空，仅一行状态逐字节核回，第 86 行结算。原样状态 records/status_r.json 730dd44af3b88c3ad28e4cc8598e99c2d6423084642565644c79f464bac439cd [C101]，验收原文 6c3684716bc6b048fbf9a4fea03ca9d5ef6669e5fce93d62db43ffe4ad76b254 [C102]。实证空位与手例相符分开交，不计实际原件比对通过 [C97][C98][C101][C102][C105]。

## 3　前提文件和扫描 [C03][C103][C104][C105][C106]
原样附 records/codex_r.json、audit_r.py、records/audit_r.txt、records/premises_r.tsv。本轮 Codex 工具包装器按次记录实际命令、退出和新建路径，自首次回执读到状态读回共二十项，底单三十五行分别标前提及支撑节号、背景和工具。无破坏性或远端命令命中，无未归类路径。未见本机应备却缺文件，无列目录命令。没有服务器观察、SSH 记录或行段。未核准的原域对象不作缺失文件认定 [C03][C103][C104][C105][C106]。
静态命中逐处核为两处内存字符串替换，原固定函数编译及载入，本地文证子进程及标准输出，候选子进程及其新建输出与写入。已绑定程序按其设计读取，扫描不覆盖操作系统与文证库内部。截止后工具补列为命令快照和扫描本身、原扫描及底单摘要读回、本交班、相邻回执和 records/gate_handoff_r.txt 的写入与原门核回。第三节前提为扫描原输出和底单，无新增原材料 [C05][C75][C93][C95][C96][C97][C103][C104][C105][C106]。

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
C98 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\PLAN_READY_08.md | 77015ead3ca5de3d6b57ce975af885cc434609f6740e2e321401750a300fd18b
C99 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\CLAIMS_PLAN_READY_08.txt | d67d6f8638959846819050ceb5a5fdad272d2dd32689365f0211a85f23e3ff0f
C100 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\records\gate_plan_r.txt | 7b9b5cb3f08a0cd26da7e14a9b3ebc3aa8e87d103b27dc64732e96e0cbfea92b
C101 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\records\status_r.json | 730dd44af3b88c3ad28e4cc8598e99c2d6423084642565644c79f464bac439cd
C102 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\records\check_r.txt | 6c3684716bc6b048fbf9a4fea03ca9d5ef6669e5fce93d62db43ffe4ad76b254
C103 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\audit_r.py | 1e7130afeda2f46dff9c9fdf7e12d7089f7adc754e14be2b7f01ab45622056ff
C104 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\records\codex_r.json | 247f42d48c5951bea5c32f19f6ae8828517d7cb928646dc63893adb18987919d
C105 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\records\audit_r.txt | af6655b1af5967f4d38048c163fd4aa63d452de402f48851f183fbbf14727e91
C106 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\records\premises_r.tsv | ff1a3c1b0f6136338f92965c67052fbf8ae3b39bba7f797227f32ffe01d3dcb8
```
