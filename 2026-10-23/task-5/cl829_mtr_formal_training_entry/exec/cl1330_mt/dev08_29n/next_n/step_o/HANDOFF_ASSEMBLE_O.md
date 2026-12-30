# MTR nuPlan 开发 08 软件装配和分阶段核验 · 29O 本机交班 [C146][C147]
Tier 1 - 把文件一致误作实际装配会过早放行。保留未签发状态，由原岗在同一次判定中复核 [C15][C146][C199]。
Action: none

**本机已交可评审源码包。** 08 明确指向同一份登记文本。文件映射可以分项提前核，实际装配只能在获准的同次流程中认定。未签发、未部署、未做开发判定，无新增支出 [C31][C146][C158][C193][C194][C195][C214][C217]。

## 0　派发与依据 [C146][C147][C154]
相邻 CLAIMS 存在、末行通过、填时后摘要等于本单。派发及回执均与来文一致。原件、前轮交接和回执的版本核对见 intake_o.py 及 records/intake_o.txt。按 v4，沿用第 07 版 research-core 和 research-analysis，两份实文件摘要及逐项观察值和预期见该记录末段和发布表 [C03][C04][C109][C110][C144][C145][C146][C147][C148][C149][C153][C154]。
上次四件增量和差异仍在，未声称已装配。本岗观察函数与另岗超线接法各有已验原证，未重跑。原答保留实判另批，原统筹核收与两岗交接一致。就本单装配、登记同一性、权限边界三条，未见原据矛盾。原两句、阈值和旧停点未动 [C06][C08][C15][C111][C112][C124][C134][C137][C139][C144][C146][C148][C150][C151][C152]。

## 1　登记文本和本次具体版本 [C31][C158][C195]
**同一性依据。** 本颗生产输入页第 17 行按登记指定检查点，第 86 行直接将原页第 49 号依据定位到 MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md 第 75 行，原句含 “use the checkpoint at completion of epoch 40 of its predesignated run”。该条覆盖三颗，第 81 行明确列入 20261008。两旧绑定各自第 7 行与直接读取的登记原文相符，见装配记录第 50、85 行。本颗 PLAN_SHA 从该原文计算，值为 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d [C158]，未从旧颗抄入 [C31][C156][C169][C186][C188][C193][C204][C214]。
**证明边界。** 原文第 7、397、411 行区分候选、nuPlan 的 Signature A 与访问权。此副本签名栏仍待填，外部有效签件未获本轮证明。SEED、CHECKPOINT、FORMAL 沿本颗既有绑定。实际根、实址和对应版本不借旧颗，缺任一项时导入该字段即拒。清单中 signature_A、permission、approved_deployment、ROOT、REAL_H5、REAL_SHA、prior 七项均空 [C15][C132][C158][C195][C198][C204][C208][C214]。
**交件。** step_o/pc08 为新源码树，DEV08_SOFTWARE_PC.zip 为同内容归档，SHA-256 ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116 [C194]。SOFTWARE_08.json 逐件列归属、版本、依赖及待外接项，SHA-256 2a0d39219edf823ba9c6d0042a84881b1ada759f38c05568b1943aa53472a7d4 [C195]。用解开的源树审查，当前摘要只证明本次候选 [C146][C193][C214]。
- 两套普通程序各比 17 件，16 对字节一致，唯一不同为 mtr_binding.py。按判定调用路径省去注册评分、演练故障及 wfledger 的 radii、scoring 四个非所需模块。原始归属表及清点输出随件 [C155][C156][C157][C160][C161][C166][C167][C169][C177][C178][C183][C184][C186][C193][C195]。
- 共用九件保持原字节。cl807_forward 只作原窗序函数的静态解析源，另有 order_gate、packing_gate、preconditions 和 wfledger 的初始化、history、ledger、packing、storage [C195][C200][C205][C206][C207][C209][C210][C211][C212][C213][C214]。
- 三件按本颗适配。先将已验差异落到 scoring_entries 和 f3_inputs 并核两处中间版本，再接实装前检查，保留 F3，去掉其他业务分支和直接命令行入口。access_io 延后实址导入，保留原访问检查及预约顺序 [C17][C18][C22][C134][C135][C188][C193][C198][C202][C208]。
- 本颗专用绑定 mtr_binding 加上新并入的 boundary08、dev08_entry、joint08，后两件沿原字节。七件新增或改动均由 EDITS_08.json 记录可复原差异，SOURCE_08.diff 供阅览，旧实址字面量不复印。已按原件和编辑记录复原逐件比对 [C75][C132][C133][C187][C195][C196][C197][C199][C201][C203][C204][C214]。

## 2　原岗接续及最少外给项 [C82][C144][C146][C195][C199]
**阶段一，原域可提前核的版本。** boundary08.py 第 22 至 50 行的 file_check 可分项独办，file_stage 合并。由原岗提供独立原据 source 与实测版本 measured，不可让候选自证。每项最多返回 files-only，不生成签发、装配结论或访问权 [C75][C81][C82][C144][C199][C203][C214]。
- C1 需本颗批准的软件包、登记文本和安装版本实测。原稿与实测版本可以先比，进程实际导入值仍待核 [C132][C158][C195][C199][C201][C204]。
- C2 需本颗正式账及缓存索引映射、窗序代码、规范编码、正式读端和建索引程序的版本。独立规范窗序参照只在原域进程内传入 [C67][C68][C69][C70][C82][C199][C201][C202]。
- C5 需本颗非演练 A1 原登记及独立登记数、分组表与 f3_inputs 版本，逐件核 scorer、eligibility、windows、matched、scene_manifest。实际匹配数、同序身份和分组覆盖待装配 [C82][C144][C199][C201][C203]。
**阶段二，获准后同次核。** 原岗须将上述两份映射及 ordinal_reference 作为 prior 交给 checked_dev08。缺实址在读请求前即停。run 强制新建 BeforeRead，复核用途、请求与文件映射。对照端逐项用原比较函数，缺步、乱序、重复或差异均不能当作已核 [C199][C201][C203][C204][C208][C214]。
- scoring_entries.py 第 69 行据正式账和实载模块比 C1，随后仍走原许可与前置条件。f3_inputs.py 第 43 行用账和缓存核 C2，先于第 62 行载窗。回到入口第 79 至 87 行，以本次装配、原登记和分组核 C5。此时会用到获准的上游输入，不能提前在本机宣称已观测 [C198][C199][C201][C202][C207][C208]。
- 将原读者映射提前至第 90 行，第 91 行核完整、唯一、集合及组名。发现这些差异会先停，后面才是建目录、第 94 行 open_access、access_io 第 110 行预约和第 114 行打开。只证明读取前可知的差异能被挡住，未验打开后才可见的内容 [C17][C18][C198][C199][C208][C214][C227]。
**尚缺。** 原岗仍须提供有效 Signature A、独立授权和批准部署、私有根及资产位置与版本、上述各项独立原据和实测、原 RANK 与 B10 等前置证及实际调用方。外接环境需原版 Linux Python、fcntl、NumPy、h5py、cl131.common、cl131.scoring 的 H5Truth、cl149_gate 及其原依赖。实装后还须核实际加载版本。原超线接法沿用既有交接。此包未带生效签件、启动或解锁 [C08][C15][C19][C144][C148][C158][C195][C198][C199][C207][C208]。

## 3　验收计划、首次结果和前提文件 [C03][C190][C191][C214][C218]
事前固化 PLAN_ASSEMBLE_O.md 212b6f99c83e1a71af69d3028d24dd918cd91b0e9f4ec7c07b7719578ec5c59a [C190]，配对回执及原门记录随附。五行性质逐项列出处、正例和单改反例。assemble_o.py a1836fbcf065f651d15c56477c650ee4499367a7a535fae33935076f89b361ca [C188] 与 prove_o.py 806b477798d9910c07693be9ab82cbb9047a2822c76cace7eec879c4dff1d214 [C189] 均实退零，前后摘要相等。原始输出 records/assemble_o.txt 与 records/prove_o.txt 各有 151、235 行观察与预期，行数含版本核对 [C191][C192][C193][C214][C215][C217]。
十六件编译及归档读回相符，十五件在新树内组合导入，一件只解析。安装依赖使用替身。只抽取新增语句及原映射做虚构接点手例，未调用原业务函数。成员改动和三处实址空位按预期被拒。验收记录第 215 至 231 行含三项文件单改、完整手例仅一次抵达模拟边界和十一项同次反例，均合预期。第 234 行为本机验收通过。未联站、未开研究实物、日志正文、真值或标签，未判定或评分 [C146][C189][C193][C214][C215][C217][C227]。
**前提和扫描。** Codex 本会话操作底单 records/codex_o.json 覆盖 O01 至 O42，audit_o.py 扫描原样附 records/audit_o.txt。逐文件前提、支撑章节、背景和工具见 records/premises_o.tsv。未映射文件号和命令行破坏性、远端候选均为空。没有据以声称应有而不存在的文件，无服务器命令、SSH 行号或现场观测时间 [C215][C216][C217][C218]。
扫描补列。装配第 72 行与验收第 90 行为字符串替换。窗序源第 120 行为 dataclasses.replace，未导入。预约、解锁、打开及判定只在业务定义中。验收的 exec 仅运行抽出语句，intake_o 的子进程只用于本机文证门。语言运行库和绑定门内部读取不另展开 [C153][C188][C189][C198][C200][C208][C217][C227]。
截止后另列。底单、扫描脚本、摘要读回为工具，扫描原件和前提表支持本节。后续仅查看本节所列五个本机文件的指定行、保存摘行工具证据和本交班、配对回执及 records/gate_handoff_o.txt。交班与回执是本次交件，门记录为工具 [C153][C198][C199][C200][C208][C214][C215][C216][C217][C218][C227]。
**E 项单列。** 验收后自用摘行命令 O46 退出零但首段出现非终止 InvalidOperation。它只显示行号，不判断交件。首次返回含工具自身截断，原返回串见 records/excerpt_return_o.json，另附文本、原命令。诊断只打印原类型和语法树，首项为整数加数组。先留原因，再另名只将标量改成单项数组。原五件、行号和遮蔽规则不变，精确差异 records/excerpt_o.diff。仅重做显示一次，恢复五组摘行。诊断和新版显示工具前后版本不变，验收和扫描均未复跑 [C03][C219][C220][C221][C222][C223][C224][C225][C226][C227]。

SUPERSEDED-OK HANDOFF_DEV08_29M.md 仅为本岗较早行政定位背景 [C07]。
SUPERSEDED-OK PLAN_ASSEMBLE_O.md 仅作已冻结的本轮验收计划 [C190]。
SUPERSEDED-OK CLAIMS_PLAN_ASSEMBLE_O.txt 仅作运行前计划回执 [C191]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单指定的核对纪律 [C03]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单对应两技能实文件版本 [C04]。
SUPERSEDED-OK gate_all.py 仅本机正式文证门 [C05]。
SUPERSEDED-OK DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md 只认原处置文字和分支范围 [C06]。
SUPERSEDED-OK REQUEST_DEV08_F3_29M.md 只取本颗判定的原依赖口径 [C08]。
SUPERSEDED-OK OWNER_MTR_08_SIGN_29M.txt 原答仅签两句，保留判定另批 [C15]。
SUPERSEDED-OK scoring_entries.py 用作原判定入口的共用基线及差异端点 [C17][C171]。
SUPERSEDED-OK access_io.py 仅原共用检查和预约顺序，不沿用实址常量 [C18][C170]。
SUPERSEDED-OK preconditions.py 仅原判定条件和规范接口 [C19][C173]。
SUPERSEDED-OK packing_gate.py 仅保留原静态导入依赖 [C20][C174]。
SUPERSEDED-OK order_gate.py 保留原处置判断 [C21][C175]。
SUPERSEDED-OK f3_inputs.py 只沿用原装配接口和已验差异 [C22][C172]。
SUPERSEDED-OK PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md 只认原开发 08 生产输入页对登记文本的指向 [C31]。
SUPERSEDED-OK history.py 仅取同版缓存方法 [C67][C163][C180]。
SUPERSEDED-OK ledger.py 仅取同版正式读端 [C68][C164][C181]。
SUPERSEDED-OK storage.py 仅取同版编码与摘要原程序 [C69][C168][C185]。
SUPERSEDED-OK cl807_forward.py 同版规范序列源文件，只按原条件程序静态处理 [C70][C159][C176]。
SUPERSEDED-OK joint08.py 原计数比较函数保持不变 [C75]。
SUPERSEDED-OK C125_ADMIN.json 先前行政约定 [C81]。
SUPERSEDED-OK C125_REQUEST.tsv 只用原三问范围 [C82]。
SUPERSEDED-OK HANDOFF_READY_08.md 旧收件边界不再运行 [C107]。
SUPERSEDED-OK PRIMARY_SIGN_AND_ENGINE_29N.md 前轮分工与软件边界，不沿用调度 [C109]。
SUPERSEDED-OK CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt 前单配对回执 [C110]。
SUPERSEDED-OK owner_primary29h.json 只作原分工依据 [C111]。
SUPERSEDED-OK owner_primary_29n.json 只作安排 08 前件的依据 [C112]。
SUPERSEDED-OK OWNER_1308_20261226.txt 按原答划分工程及保留权限 [C124]。
SUPERSEDED-OK build_d.py 前单生成方法及材料归属 [C127]。
SUPERSEDED-OK mtr_binding.py 仅本轮绑定模块的原基线，旧颗同名两件仅作文本身份对照 [C132][C169][C186]。
SUPERSEDED-OK dev08_entry.py 已验观察函数按原字节并入 [C133]。
SUPERSEDED-OK observer.diff 只取前轮已验未装差异 [C134]。
SUPERSEDED-OK BINDINGS_08.json 原建议版本只核对合并起点 [C135]。
SUPERSEDED-OK VERSIONS_08.json 原四件的已交版本，不作部署证 [C137]。
SUPERSEDED-OK verify_d.txt 沿用前轮手例原验收 [C139]。
SUPERSEDED-OK HANDOFF_NEXT_08.md 本岗前单交班 [C144]。
SUPERSEDED-OK CLAIMS_HANDOFF_NEXT_08.txt 本岗前单回执 [C145]。
SUPERSEDED-OK DEV08_ASSEMBLE_29O.md 本次唯一生效工程单 [C146]。
SUPERSEDED-OK CLAIMS_DEV08_ASSEMBLE_29O.txt 对应本次填时后正文 [C147]。
SUPERSEDED-OK HANDOFF_08_N.md 只看另岗原交班及分工 [C148]。
SUPERSEDED-OK CLAIMS_HANDOFF_08_N.txt 只核另岗交接版本 [C149]。
SUPERSEDED-OK test_issuer_n.txt 只确认另岗已有验收 [C150]。
SUPERSEDED-OK intake_29o.py 原统筹核收来源 [C151]。
SUPERSEDED-OK intake_29o.txt 原统筹核收状态 [C152]。
SUPERSEDED-OK MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md 只用本单指定范围内的原登记文字，不作签发 [C158]。
SUPERSEDED-OK registered_scores.py 只作两套历史软件同版对照及本单判定所需的共用来源，不带入旧颗实权 [C160][C177]。
SUPERSEDED-OK rehearsal_faults.py 只作两套历史软件同版对照及本单判定所需的共用来源，不带入旧颗实权 [C161][C178]。
SUPERSEDED-OK __init__.py 只作两套历史软件同版对照及本单判定所需的共用来源，不带入旧颗实权 [C162][C179]。
SUPERSEDED-OK packing.py 只作两套历史软件同版对照及本单判定所需的共用来源，不带入旧颗实权 [C165][C182]。
SUPERSEDED-OK radii.py 只作两套历史软件同版对照及本单判定所需的共用来源，不带入旧颗实权 [C166][C183]。
SUPERSEDED-OK scoring.py 只作两套历史软件同版对照及本单判定所需的共用来源，不带入旧颗实权 [C167][C184]。

```claims
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C06 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1
C07 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\HANDOFF_DEV08_29M.md | 41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705
C08 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C17 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C18 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C19 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C20 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C21 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C31 | sha | T5\cl1332_mtr_nuplan_118\exec\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md | 32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\joint08.py | 030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850
C81 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\C125_ADMIN.json | 48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\C125_REQUEST.tsv | af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba
C107 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\HANDOFF_READY_08.md | 6c6649692f5ec5f573de232d1b836cdf259bd8236e5409cbc8ba40eb77fec91e
C109 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_SIGN_AND_ENGINE_29N.md | 201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52
C110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt | 84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9
C111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C112 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C124 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C127 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\build_d.py | d1a1948293eb23c8e9ddbb2bc707bc8f5c6fd7f17dc4e35100d7e304ec34ea37
C132 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\overlay08\mtr_binding.py | d1cadda161afa137e3983e1ce518165851b78a266d387dc9187de0d71713326f
C133 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\overlay08\dev08_entry.py | 971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c
C134 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\overlay08\observer.diff | 585f3970f68e572bfe145fcb7cc7eae55213512e88c6460ed6785fc2bb2a93fb
C135 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\overlay08\BINDINGS_08.json | 00a673de5aef6d88e0a6b165556f3588329c3b5c9d35becd4b036e3f5141d7c4
C137 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\VERSIONS_08.json | 7d928ac3b4606ae1efc44f5d0bdebc3c7078c93edb74ecd5716e2bb4ad59a34c
C139 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\records\verify_d.txt | 8dd37ecd6ddeb3d0cbab47661711a590b208dfd2cfdaf9ec6d24404234ef7075
C144 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\HANDOFF_NEXT_08.md | 43c9d9f9682f332546b794ed279d738a8264b1bfea793a53625b0e30186a93c4
C145 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\CLAIMS_HANDOFF_NEXT_08.txt | 64192ac485dac40823f18884a5fa4d73e9ddb192f73922f6d6bbc76b393c7f32
C146 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DEV08_ASSEMBLE_29O.md | b2424b6ca5cb1149a2b665ec572017151fee8b5cebcaa4422cac18b2203ad6a6
C147 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DEV08_ASSEMBLE_29O.txt | 341f76768b824fcf7b3e064f7d5c172ae81d4dbd7c40b3825e2524def3f20f93
C148 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_08_N.md | 0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136
C149 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_HANDOFF_08_N.txt | a07d6aa799aceec9a4c5385f2e8b6ed585f92a95befe0c5b2fdb4cf99313a732
C150 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 79402a0fb15767cc18ba3e01af3335a60a96de03428f1715d156b81774ae6767
C151 | sha | T5\cl_mainline_coord_resume_20261226\takeover\intake_29o.py | 55a729f0d656d6dd972c48306d1899126ad3593760565d9ac6013d36dd565386
C152 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\intake_29o.txt | 6e4afde41875b056787513b97f59a8cd6bcce965def3104f1437ac257363fbc2
C153 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\intake_o.py | 9685ddcb0d61751a013f151efb40f7c0e74a3d4297449918c88d6eb978d23905
C154 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\intake_o.txt | fa2e6a3e01161492b7dcef4dd12059d7ff852868ac8a489cbb49785f947e5ed0
C155 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\source_o.py | 9580239b9f18ad9b3220b12229507918f6ca44ac67553252fd117282dc1b3fc7
C156 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\source_o.txt | 445a55ed3fece81e4d132133538c97704d3c56076097d3d3711adff554e7a901
C157 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\origins_o.json | 7cedfad66947fc3a5d3d405684fbab466a4cd4a27928aed6258373da8357f6eb
C158 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C159 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C160 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C161 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\rehearsal_faults.py | 94b0105b33a3aa1cea2468cdfd84dfc384e0c6f2b5c1fbcba253a846451447a2
C162 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\__init__.py | 1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782
C163 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C164 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C165 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C166 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\radii.py | d528264fd298ca8728b451a0ef90c602ae8c0ef643981b6d8eae494d6cb9ddfc
C167 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e
C168 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C169 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\mtr_binding.py | e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde
C170 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C171 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C172 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C173 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C174 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C175 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\order_gate.py | 1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed
C176 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C177 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C178 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\rehearsal_faults.py | 94b0105b33a3aa1cea2468cdfd84dfc384e0c6f2b5c1fbcba253a846451447a2
C179 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\wfledger\__init__.py | 1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782
C180 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C181 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C182 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\wfledger\packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C183 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\wfledger\radii.py | d528264fd298ca8728b451a0ef90c602ae8c0ef643981b6d8eae494d6cb9ddfc
C184 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\wfledger\scoring.py | 0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e
C185 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C186 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\mtr_binding.py | b247c9cab43f82cf9f32fa46cac8cec6c65f0a25280011fd16cb203fb20719dd
C187 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\boundary08.py | 7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902
C188 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\assemble_o.py | a1836fbcf065f651d15c56477c650ee4499367a7a535fae33935076f89b361ca
C189 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\prove_o.py | 806b477798d9910c07693be9ab82cbb9047a2822c76cace7eec879c4dff1d214
C190 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\PLAN_ASSEMBLE_O.md | 212b6f99c83e1a71af69d3028d24dd918cd91b0e9f4ec7c07b7719578ec5c59a
C191 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\CLAIMS_PLAN_ASSEMBLE_O.txt | a9f8771b9d6aac0602d4a327da20e7745642be91b9aabf82a9853ee568cca19c
C192 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\paper_plan_o.txt | 808b86fd07249785a7b1b12fbf0fd509b0ec6f02383ce67e928247cea587b99c
C193 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\assemble_o.txt | 72eeeb2ff98cde1287db5a2d327be559f31cec9be67d6dbf94e8f82e99615b8b
C194 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\DEV08_SOFTWARE_PC.zip | ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116
C195 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\SOFTWARE_08.json | 2a0d39219edf823ba9c6d0042a84881b1ada759f38c05568b1943aa53472a7d4
C196 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\EDITS_08.json | a519b164eb1f92d03ff94db20a4c300f162f03d03f5659f01efea23edc1e9be2
C197 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\SOURCE_08.diff | adb1eb8d14f25ce10bb71cc913e18aed5a037e0d9b161c2a7893e2db838ab4d4
C198 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\access_io.py | 62e7a10f5daa43ded0f161656526858ba1684921d331f3bf1814a712ae00112e
C199 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\boundary08.py | 7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902
C200 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C201 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\dev08_entry.py | 971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c
C202 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\f3_inputs.py | efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998
C203 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\joint08.py | 030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850
C204 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\mtr_binding.py | af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447
C205 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\order_gate.py | 1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed
C206 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C207 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C208 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\scoring_entries.py | 8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca
C209 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\wfledger\__init__.py | 1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782
C210 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C211 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C212 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\wfledger\packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C213 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C214 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\prove_o.txt | e47cc33631c9c8dd41482cedae0fb014a555fe9f8651a1dda374bc6100134793
C215 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\codex_o.json | 02b5456ea098e0c9eca1cf432c477afc69e0c7bfff681e4cc397db366ab78e99
C216 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\audit_o.py | 0099fc7a2fddfe1f17ecefb0cd2df7f8d460f0c333d3599e4b49f9135b08b3f7
C217 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\audit_o.txt | 9260576f674ba3dbeeaaf84cb37dd4b4a25b09ebff3e441051147ffb4f5356da
C218 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\premises_o.tsv | 2866cfb7cbdc3fb23ff56fdf415b1f27769848cc5af7a8a7275e5475b87f9149
C219 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\excerpt_first_o.txt | 3e49398ae599b8372b9dd74f85fc78a4350d899f064eef5cb5e267afac62ae1c
C220 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\excerpt_first_o.ps1 | 81f002c161059764d745fb3ed96d740d488e7a1bcd72325009c13cba19a68a61
C221 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\excerpt_raw_o.ps1 | fe635bfe452f4ce245af9ee5665d88c5ab8c060b5ce53be3945311bd5542d96a
C222 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\excerpt_raw_o.txt | 239f708dcb1cbbcf0512f1f4edd37a5ebf9f29b1777d30fb57fbc033212c2a07
C223 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\excerpt_cause_o.txt | 3f1e39f18d18df11791d6aa02840aae1d337a01c8711df35d26a74854742c53a
C224 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\excerpt_return_o.json | dae1b4d760d15f01d84430ed123260e44c8e709c01513f64138593310078e626
C225 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\display_lines_o.ps1 | 7bbbfcb9f1bd3e337cd32b796271b7830f8a48cf384c697539c702674a30a539
C226 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\excerpt_o.diff | 3636c6fe8d254b57c0ee067c713597d0993dc3a0c2ab8218389e2b5f830537be
C227 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\records\display_lines_o.txt | 64647803294b05adc4e0e2ee0244e0096ac11f7deb47186ad6fd5782e8fcaeb1
```
