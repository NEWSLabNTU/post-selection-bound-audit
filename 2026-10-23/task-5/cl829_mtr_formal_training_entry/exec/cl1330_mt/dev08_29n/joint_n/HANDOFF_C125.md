# 开发 08 判定前件　29N 续单第 3 条行政交班 [C62][C63]
Tier 1 - 若把原造数版本混作判定入口，或让全账规模顶替匹配数，原岗将无法按批准范围核收。保留原交班，缺证位不填 [C08][C54][C60][C62]。
Action: none

**交原统筹。三处均可先按同号旧记录独立问，不开新访问。** 旧证能确定入口需核的四个导出常量、原索引和缓存的确切口径、原窗序程序版本及匹配与全窗分组应分别核什么。未取得两侧独立实证，三个状态均为 unverified。只交判定阶段的本机接口与三行未发请求，不提前索取后续阶段材料 [C07][C08][C17][C18][C19][C22][C54][C62][C74][C75][C81][C82][C83]。

## 0　第零步 [C62][C63][C73]
新单与本岗原单、前单计划和正式交接均核相邻回执存在、末行通过、原件填时摘要，指定两单的正文与回执均核派发版本。按第 07 版两文件实际摘要及 v4 核回。原始记录在 records/intake_j.txt [C01][C02][C03][C04][C49][C50][C60][C61][C62][C63][C65][C73]。
新单所据的前次核验是两份行政候选和缺件表，本机首验与统筹行政记录第 87 行相符。旧生产报告及发布件仅作背景。前单判定稿第 18 至 20 行仍待同颗登记、入口、缓存和匹配依据，原答第 3 行保留逐笔审批。原实办归属、分支依赖和既有证据范围均与续单相符，未见相反文件或状态。只接本岗 C1、C2、C5，旧清单按其交接与原核收所记版本接续，不重开名单或实际清单 [C06][C07][C08][C14][C15][C16][C26][C27][C54][C55][C60][C61][C62][C64][C74][C83]。

## 1　三处独立依据和最小补件 [C54][C62][C81][C82]

**C1　原入口包出具岗与登记保管岗。** 由原交接和判定稿各自锁定的四个通用读端版本取接口。入口核正式索引及检查点，权限函数要求登记与 PLAN_SHA 一致并核颗号。交接附件 C125_ADMIN.json 中 required_module_exports 已接同颗 SEED、CHECKPOINT 和 FORMAL，PLAN_SHA 留空。原输入页只证预定检查点来源。旧打包程序第 12 至 26 行绑定的是 I01 等准备程序，不能凭此认定判定入口在用，也不把旧颗目录下的通用代码视作本颗发布 [C07][C08][C17][C18][C19][C22][C31][C36][C37][C71][C72][C74][C81][C83]。
最小请求为同号原生效登记、核定判定包与原部署对应的版本凭据及四个导出常量核符。若只有核定版，部署记未证。实际加载版本和原件一致性由原域核，本机不制包、不填签 [C08][C18][C62][C75][C82]。

**C2　原正式索引与缓存保管岗。** 原准备件 C2720 与 I01 交接 C2551 锁定同一索引程序。索引生成程序第 32 至 44 行核原账、原序和缓存映射，第 58 至 63 行形成索引并由 Ledger 读回。读端第 69 至 71 行以 INDEX.json 定正式账身份。缓存程序第 230 至 240 行核缓存索引版本及键唯一。原准备程序第 52、54、148、171、187 行与 I01 完成记录对照后，cache 是缓存索引版本，windows 是原窗文件版本，list_sha 是 T3 版本。三者用途分开 [C36][C37][C66][C67][C68][C71][C74][C81][C83]。
原条件程序指定的 CL807 版本与原准备程序一致。规范口径为对正式窗键按 UTF-8 字节排序，拒重复，取有序键列表按原规范 JSON 编码后求摘要。这个版本核符不能给出实际规范窗序摘要。最小请求只问同号既有映射版本和原域规范比对凭据，含全窗覆盖、重复、缓存漏窗及规范差数。旧记录没有就留缺，规范摘要实值留在原域。当前实装映射只由原域核 [C19][C66][C67][C68][C69][C70][C71][C75][C82][C83]。

**C5　原 A1 登记与分组保管岗。** 非演练装配按 matched 和原窗序确定实配支持，匹配身份须非空且唯一，依原顺序与登记比对。入口第 78 至 86 行另核装配、A1、请求三方身份一致，组映射键须覆盖正式全窗且组值互异。原 I01 不走设备作业的附加校验。脚本中同名 A1 线索不能代替原匹配凭据。全账计数只校验全窗覆盖，未预设本颗匹配数 [C08][C17][C22][C37][C71][C74][C81]。
最小请求只问同号非演练登记、五输入与分组版本、登记和实际匹配计数、唯一数、原 A1 与有序身份差数、全窗键覆盖差数及不同组数。五输入为 scorer、eligibility、windows、matched、scene_manifest。身份原值、摘要及各键原文均留在原域。实际装配和逐键覆盖由原域证明，不能由数量相等推出 [C08][C17][C22][C62][C75][C82]。

## 2　可接入原件与验收计划 [C74][C75][C77][C78][C79]
工作目录 dev08_29n/joint_n。C125_ADMIN.json 48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3 [C81] 是前单判定清单的独立版本附件，含三处字段和未证位。C125_REQUEST.tsv af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba [C82] 为同号旧状态的三条定向文字，交统筹留存，没有外发、二次取件或占号 [C54][C60][C62][C75][C83][C85]。
对接调用为 `joint08.compare(basis, lane, source, check)`，其中 basis 为该行政附件在内存中的对象，lane 仅取 C1、C2、C5 之一，另两项是原出具方与复核方分别提供的版本和计数字段，字段名见 `joint08.schema(lane)`。不得传入路径、身份行或权限。接口只核约定字段和相互关系，不能验证原证出具人的真实性。缺一侧返回 unverified。两侧符合只返回 administrative-match-only，版本漂移需另核，不能据此解锁。旧记录字段不足就保留未证，本机字段名不要求原岗重造单据 [C62][C74][C75][C77][C81][C83]。
首次运行前锁 PLAN_C125.md aea1dc5148ebb6c6d5b422a1a99fd8c78d31d3521ae75af57139eaeed8ffee05 [C78] 和回执 b934ce6deca1d47f96b9ce4582a07bbb5ccdd93eb03f5278f6136aafa0826d36 [C79]，原门输出在 records/gate_plan_j.txt。核对脚本 accept_j.py f28232ea2bf3edf7e4f7683246fa255076eb594a896d95b94083bc55e98e87a5 [C77]。本机调用记录 J31 按脚本、计划、回执摘要顺序传参，脚本、原据与计划的前后版本相符。只读源文本及静态语法，不执行原程序。首次验收原文 records/accept_j.txt 9e6ac7a08599b7fd42363f6d89777a387281f2a66c97a876b66e65a1bd83c0dc [C83]，台北 2026 年 12 月 29 日 13 时 18 分 55 秒落盘，实退零 [C73][C74][C75][C77][C78][C79][C80][C83][C85][C86]。
第 157 至 179 行核五个依赖版本及 I01 字段关系，第 205 至 207 行实证空位均报未证。独立手例用四全窗、二匹配、四组，无身份内容。第 212 至 224 行三正例只报行政相符，六份单侧缺件均报未证。第 225 至 248 行二十四次单改按预期逐一拒绝。第 255、259 行读回两件，第 309 行结算。未跑原验收、未作真实分组、未验现场程序或实际支持，不从本机反例得出现场结论 [C77][C78][C81][C82][C83]。

## 3　首错、前提与扫描 [C03][C84][C85][C86][C87]
本轮无意外拒绝。原件原地保留。前单第 3 节、原交接第 33 行所列首证、诊断、修正差异与原 I01 第 32 至 37 行旧订正继续有效。未把旧停件改判，未读其原流，未重跑任何既有测试 [C07][C37][C60][C73][C80][C83][C86]。
原样附本岗 Codex 记录 records/commands_j.json、扫描程序 audit_j.py、输出 records/audit_j.txt 和 records/premises_j.tsv。自首读新单回执至读回行政附件和请求，共三十三个命令与新建事件。底单五十三行，按前提、背景、工具逐件标明所支撑的节号。没有本地应备而缺件或缺件列目录命令。原域待证不等于文件缺失。无服务器观察、SSH 命令、记录或行段 [C03][C84][C85][C86][C87]。
扫描无破坏或远端命令命中，无未分类路径。五个脚本静态扫描的五处候选为内存字符串替换、本机文证进程及标准输出、独占新建并写入附件。已绑定的文证工具按自身设计读取。未追踪工具内部库和系统级打开事件。截止后补列工具为扫描程序与命令快照、两份原输出的摘要与只读摘查、本交接和相邻回执及 records/gate_handoff_j.txt 的原门与摘要读回。第三节前提为扫描原文及底单，无新增材料或其他作业操作 [C05][C65][C74][C75][C76][C77][C84][C85][C86][C87]。

SUPERSEDED-OK DISPATCH_PRIMARY_29N.md 仅认本单第 2 项和共用条款 [C01]。
SUPERSEDED-OK CLAIMS_DISPATCH_PRIMARY_29N.txt 核本单编号及填时后摘要 [C02]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单指定的第 4 版纪律 [C03]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 按本单锁定两份技能的发布版本 [C04]。
SUPERSEDED-OK gate_all.py 仅沿本单文证工具 [C05]。
SUPERSEDED-OK DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md 只取开发颗第三节及既有查因依据 [C06]。
SUPERSEDED-OK HANDOFF_DEV08_29M.md 只取原两句的行政绑定和原验收边界 [C07]。
SUPERSEDED-OK REQUEST_DEV08_F3_29M.md 只取判定需求，不作授权 [C08]。
SUPERSEDED-OK REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md 只取原生产与出证时点的同颗依据 [C14]。
SUPERSEDED-OK OWNER_MTR_08_SIGN_29M.txt 只用本人签署两句及保留逐笔审批的原答 [C15]。
SUPERSEDED-OK RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md 只沿原生产作业版本 [C16]。
SUPERSEDED-OK scoring_entries.py 仅静读共用接口，不移植其他颗的绑定 [C17]。
SUPERSEDED-OK access_io.py 只沿两笔用途和登记接口 [C18]。
SUPERSEDED-OK preconditions.py 只沿生产绑定和阶段接口 [C19]。
SUPERSEDED-OK f3_inputs.py 只沿匹配与缓存接口 [C22]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV08_29M.txt 只作对应历史件的配对回执 [C26]。
SUPERSEDED-OK CLAIMS_REQUEST_DEV08_F3_29M.txt 只作对应历史件的配对回执 [C27]。
SUPERSEDED-OK PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md 仅接同颗生产输入依据 [C31]。
SUPERSEDED-OK REPORT_DEV08_PREP.md 只核原出具条件 [C36]。
SUPERSEDED-OK REPORT_DEV08_I01_r2.md 仅用订正交接所载同颗合流和原支持 [C37]。
SUPERSEDED-OK CLAIMS_PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.txt 只作对应历史件的配对回执 [C40]。
SUPERSEDED-OK CLAIMS_REPORT_DEV08_PREP.txt 只作对应历史件的配对回执 [C43]。
SUPERSEDED-OK CLAIMS_REPORT_DEV08_I01_r2.txt 只作对应历史件的配对回执 [C44]。
SUPERSEDED-OK PLAN_08_29N.md 仅继承前单验收范围 [C49]。
SUPERSEDED-OK CLAIMS_PLAN_08_29N.txt 只核前单计划 [C50]。
SUPERSEDED-OK GAPS_08.tsv 只取三条指派缺项 [C54]。
SUPERSEDED-OK check_n.txt 只核前次本机结算和判定行政清单版本 [C55]。
SUPERSEDED-OK HANDOFF_DEV08_PC_29N.md 保留原行政附件和出处 [C60]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV08_PC_29N.txt 核前单正式交班 [C61]。
SUPERSEDED-OK P12_AND_DEV08_EXECUTORS_29N.md 仅本轮补单第 3 条和共用条款 [C62]。
SUPERSEDED-OK CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt 本轮补单正式回执 [C63]。
SUPERSEDED-OK accept_admin_primary_29n.txt 只用原统筹已核行政状态 [C64]。
SUPERSEDED-OK index_mtr_ledger.py 只核原索引生成程序版本 [C66]。
SUPERSEDED-OK history.py 只核原缓存索引接口 [C67]。
SUPERSEDED-OK ledger.py 只核正式索引读端身份 [C68]。
SUPERSEDED-OK storage.py 只核摘要规范 [C69]。
SUPERSEDED-OK cl807_forward.py 只核窗序函数 [C70]。
SUPERSEDED-OK gate08.py 只取 I01 调用关系、版本与计数 [C71]。
SUPERSEDED-OK pack08.py 仅静读原打包程序版本来源 [C72]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C06 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1
C07 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\HANDOFF_DEV08_29M.md | 41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705
C08 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b
C14 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C16 | sha | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616
C17 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C18 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C19 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C26 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_HANDOFF_DEV08_29M.txt | 69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1
C27 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_REQUEST_DEV08_F3_29M.txt | 53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd
C31 | sha | T5\cl1332_mtr_nuplan_118\exec\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md | 32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4
C36 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\REPORT_DEV08_PREP.md | b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810
C37 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_I01_r2.md | 25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77
C40 | sha | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.txt | ae724b3b11944c469bf0303c8b1fa46de95a80c96787ddbf07fcc97abe62c44f
C43 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\CLAIMS_REPORT_DEV08_PREP.txt | c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80
C44 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\CLAIMS_REPORT_DEV08_I01_r2.txt | e42c0baa2dfa2fb86ee7939c1b03c017191d8c37c681b7955c2d35e73fb37e00
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\PLAN_08_29N.md | 557275ea03188f5f0df3bba117ca26e4f1eaaad21f4130b7753acd0e02764234
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\CLAIMS_PLAN_08_29N.txt | 7c760ad46f2a5562434accbc8443e00e8947c272ad819566f07dd9610950bbd1
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99
C55 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\records\check_n.txt | 4d91eff5321831041a000c4c57ab0146aa7d9c2e07c7cbd052bdffc7e5c7cc29
C60 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\HANDOFF_DEV08_PC_29N.md | 42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\CLAIMS_HANDOFF_DEV08_PC_29N.txt | d03d8af699aca6e3deae1e0196cb7d963cc3f46a484089fc47e968af6372adc1
C62 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AND_DEV08_EXECUTORS_29N.md | 37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6
C63 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt | f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0
C64 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_admin_primary_29n.txt | 373401a74183e4aa856948ab359db56715228c16a7f4b7a6cad961730144b2a2
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\intake_j.py | b1add395eb279b0c22c9683e3f8c9ca0a401df0a6a80b64af06274889b61bf9a
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\index_mtr_ledger.py | f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C71 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\gate08.py | 100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0
C72 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\pack08.py | 78e11c91f78db2afc7c614bc824f5aaf055b21990cd2c0dc3670e556eb1234fd
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\records\intake_j.txt | 1e18093ff56a6edc2bd2339d3899a5c6a261545d8876f3cbf5f24cdf1de8be41
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\basis_j.py | 96656467878a1c7a9a61c6d1bbbcfa3928e29ab263002919a00d2992436a70b8
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\joint08.py | 030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\paper_j.py | 0f25245de5a5ba78ed48a5467f51b2448b90722e307bf5b9edbb65d2690f2bcf
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\accept_j.py | f28232ea2bf3edf7e4f7683246fa255076eb594a896d95b94083bc55e98e87a5
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\PLAN_C125.md | aea1dc5148ebb6c6d5b422a1a99fd8c78d31d3521ae75af57139eaeed8ffee05
C79 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\CLAIMS_PLAN_C125.txt | b934ce6deca1d47f96b9ce4582a07bbb5ccdd93eb03f5278f6136aafa0826d36
C80 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\records\gate_plan_j.txt | 37661ad01427c2e3caa465408c99f719f2b514c9487a4a8081fbaf9ef590a90d
C81 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\C125_ADMIN.json | 48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\C125_REQUEST.tsv | af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba
C83 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\records\accept_j.txt | 9e6ac7a08599b7fd42363f6d89777a387281f2a66c97a876b66e65a1bd83c0dc
C84 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\audit_j.py | d5ecda4fc12927b05afbd1acd88cf4d99cb6438a062233b127f54303b062f163
C85 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\records\commands_j.json | 054cd1109e46b7affc20c21f339360b00df180e75477d1c56a7216ccabf14663
C86 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\records\audit_j.txt | eadbbaecb38d1bfaec884bd49eeef4c3313a6fa359e0f0d3b1ee77807778700a
C87 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\records\premises_j.tsv | 844f41cd2b4cb04a4932c71c6611a621f2f2a29349be0f3903abc1370b4c49d0
```
