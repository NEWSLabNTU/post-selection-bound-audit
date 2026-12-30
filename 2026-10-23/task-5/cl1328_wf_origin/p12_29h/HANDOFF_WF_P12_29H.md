# P12 29H　Wayformer WOMD 原域无标签读取器本机交接 [C1][C28]

Tier 1 - 误用原序、可换支持或旧评分会改变模拟。已交独立代码和合成验收，现场条件未核 [C1][C5][C41][C42][C45]。
Action: none

## 0　第零步与范围 [C1][C2][C3][C5][C10][C28][C29]

按原单第 2 项及共用接口接续。两件邻接回执的填后摘要和末行均相符，派单 17 行、接口 13 行与原回执逐项相符。第 07 版两技能与发布清单相符。未发现与本次派发理由矛盾的证据。此前仅有本机合成和格式依据，不证明本次原域可读。本人四项修改优先，缺既往签收不另设条件。原第 12764 号连接超时仅据派单第 4 行，本次未访问站点或日志，未确认新连通 [C1][C2][C3][C4][C5][C8][C9][C10][C12][C13][C28][C29][C30][C61]。

旧单、辅助项、另一模型和控制程序仅定位，未取相关实物。原首读入口、旧误差和原缩表不接到本次程序。后续身份、独立原序、逐件许可、隔离与资源须由真实管理端核对。未部署、未签发、未实读、未测原域耗时或峰值，未变动历史任务 [C1][C5][C7][C14][C15][C16][C18][C19][C24][C25][C30][C61]。

## 1　接口和真实边界 [C28][C41][C42]

包内调用 p12_29h.wf29h.assemble(binding, parent)。只收 C41 第 75 行 Bound 和可信父端。parent.attest_originals(binding) 必须确认来源、原序、逐项例外和父端身份。每个 member 先由 parent.prove_member(role, logical_id, digest) 确认精确来源、整件无标签和许可，再由 parent.read_once(role, logical_id, digest) 交同一件不可变 bytes。每件只用一个缓冲先核摘要再解码。逻辑名仅限配置、历史索引和分片、三颗账本头、索引和分片。程序不提供路径打开器，不生成自己的许可 [C1][C12][C28][C41][C42]。

返回严格四键 cell、axis、columns、seeds。颗名按 20261006、20261007、20261008 对应 06、07、08。轴取原序 vehicle_day，与 recording_id 同一。行严格七键 key、fold、slots、outside、actions、top_m、x。动作从 S0 到逐槽 D 再到出槽为外循环的 R。三颗同位共用主键、原折与物理键。只给 R 作为替换选择，保留其他行。top_m 逐物理行取原六模式首个最大，沿原生坐标交前三十帧 xy 的双精度米值。共用端以同窗米值相减再乘一千，原生也只换算一次。原单位由 native.py 第 59–66 行和共用约定第 17 行给出 [C6][C23][C26][C28][C33][C36][C41][C42][C51]。

首读软件包映射中的 wf16/receipts.py 第 6、14、28–30、80–83 行和 physical.py 第 23–38、86–91 行确定 F、缓存、模型、目录和账本索引。原指定读取器第 715–724 行的 F 固定摘要和该包相同。C38 把两份程序里的 F、缓存索引、三处账本目录合成单一软件校验值。正式 assemble 固定使用此值。配置按颗核 seed、batch、path、cache、code、model、header，核索引与账本头相互绑定、确定性模型和原训练轮。仅有原版程序中的常量比对，未读真实配置。F 其余行政字段的整件资格由父端开前证明，不能靠本程序已用的字段推定 [C6][C17][C20][C26][C31][C32][C33][C34][C35][C36][C37][C38][C39][C40][C41]。

## 2　独立名单、历史和物理动作 [C17][C20][C22][C23][C41][C48]

首读 bound.py 第 36–52 行经 registry 取得身份，site_calls.py 第 11–27 行核原元数据，native_link.py 第 16–49 行按原序号、场景、焦点及已匹配构建例外绑定。physical.py 第 55–84 行及 same_pass.py 第 14–34 行区分总体原序、全集 UTF8 位次与缓存位置。父端须独立给每行原序号、场景、源焦点、锚帧和是否原例外，另给已核例外的序号与场景对。先查原例外集合，再按独立名单的保留原序映射缓存。复核原 roster_pin 或由独立获准来源等价核定的四向量摘要。既不从动作反推名单，也不凭缓存缺行判例外。不启动旧的实读或资格程序 [C17][C33][C36][C39][C41][C47][C48][C49]。

历史依据为 build_candidates_wf.py 第 50–88、105–126、149、187–209 行和 history.py 第 10–16、55–84、101–168、199–258 行。该写法按可用历史确定对象，核原槽与独立历史对象行，缓存只写原生及候选各四个历史数组和三个地图相关数组。历史输入直接来自独立 P5X 缓存，未接触原建库输入。C41 第 146–216、278 行以后核名单、键、原序与 UTF8 池、覆盖、数组模式、掩码、历史摘要及原生输入摘要。实际写端版本、整件资格须在真实读取前另核 [C21][C22][C23][C41][C48]。

C41 第 217–277 行按 C20 第 14–18、27–69、82–113 行逐项比对三颗的窗键和历史槽池、动作五字段、批界和逐行输入摘要向量。三颗须同序，逐窗原生输入摘要另从缓存核算，未重建每个删除或替换张量。C42 第 66–111 行按 C26 第 46–56 行核三数组形状、类型、有限性、概率和、首个最大与轨迹对齐。原生覆盖和总数按 physical.py 第 135 行。没有用历史选择或分数改写行号 [C20][C21][C22][C26][C28][C33][C41][C42]。

## 3　原 F0、校准和选参的调用与支持集 [C17][C33][C36][C51][C54]

已找到首读实际代码入口。以下行号均在 C17 所带软件树，原文留在 C51 和 C54。readers39/three.py 第 40 行调 main.summarize_one，第 26–55 行经 native.reduce_window 到 native.fit_seed，第 126–149 行先做原可用性门，再调 cl298_core.score_ext。原两千抽前缀和 model_minus_CV 上限门见 items18_k31 第 164–176、224–230 行。这个原入口含其他输入与旧用途，本次只静核，不得原样调用。模拟只用本轮目标、重拟和重建门，不借旧门、校准或赢家 [C1][C4][C5][C12][C17][C50][C51][C52][C53][C54][C55]。

- **特征定义与行集。** features.py 第 12–47 行区分 20 列全窗描述和 36 列可替换设计。首读实际用 native.py 第 70–79、134–139 行的 36 列。L 为槽外数，m 为非焦点实占槽。L 至少一时取 31 个原非焦点槽历史的 16 个均值、焦点末两有效帧速度及路径长，再接 (m+L)/100、L/100、锚速和原生六概率、首二差、首选一二三秒 xy、六路末点 xy 总体标准差。L 为零只将前 18 列置零，余下照算，保留原位和折，禁止拿占位行训练。锚速取第 20 帧列 35、36，与末两有效帧速度分开。C42 的 x 未标准化。原折为 features.scenario_fold，和 C11 第 487、875 行所调 C27 第 95–97 行相符 [C11][C17][C27][C33][C36][C39][C42][C51]。
- **校准。** native.py 第 129–146 行及 cl298_core 第 153–176 行，五折，场景等权。以原生减本轮目标得到误差。每个排除折集合仅以集合外且 L 至少一的窗建表，analysis_core.correction_tables 第 50–66 行用 cl243_core 第 15–26、43–61 行的训练窗速度十分位切点、右侧入层、分层误差中位数，空层回退 P3，严格检查有限。校准量和基线给全部窗，含无替换窗。训练残差另排自身折，见 cl245_core 第 17–26 行。原 external 来自独立训练表，只给外部对照，不能替代本轮折外校准 [C17][C51][C54]。
- **折内拟合和选参。** cl298_core 第 178–232、274–301、306–376 行，岭回归只用允许的可替换训练窗，cl244_core 第 64–81 行按各训练集中心化和标准化，零方差列置零。外折测试与内折预测严格分开。native.Grid 第 115–124 行及 cl245_core 第 42–53 行在有限内折分数取阈值，严格大于才行动。增量和行动率先在全轴置零，效用分母是整个外折之外，包含无替换窗。外折无替换窗保留校准基线，额外增量零。C 依 cl244_core 第 84–86 行精确平手择小缩放再大惩罚。CG 和 S 依 cl253_core 第 116–121 行，N6 依 cl259_core 第 270–273 行，距最高效用不超过原百万分之一毫米时先小缩放或小步长，再大惩罚、低行动率、小网格号。独算见 independent.fit_view 第 19–122 行 [C17][C51][C54]。
- **本次接口的适用界限。** 给定本轮同窗目标，S 和 N6 独算的基本输入可由 key、x、原生及物理 R 的 top_m 取得。整套 score_ext 还会在第 315–318 行为 N4 调 cl259_core.n4_field 第 44–51 行，需 native.py 第 75、87–89 行的原生六条轨迹和首选下标。当前七键接口不含六条原生轨迹，无法从首选和统计量还原。若确需该分支，须在本次同缓冲选取时另约受托内存传递，不能事后补读。原整套可用性门还用 CV 对照，禁止据本验收认定门已复演。未把整套调用当成本格既定前置 [C1][C12][C28][C42][C51][C54]。

实跑尚缺真实独立名单与例外来源的同域鉴真、逐件开前无标签证明与父端、账本及缓存实际版本和物理对象映射、共用侧本轮模拟与原选参适配、隔离和逐件打开审计、调度时段及首格实测。账本四个外部模块的源码字节不在本次 81 件树内，physical.py 第 21–38 行由外部清单核它们。当前只能证写法及调用，不能从软件树推定实装一致。既往签收缺项依本人修订办理 [C1][C5][C12][C17][C33][C39][C41][C48][C51]。

## 4　验收计划与实退 [C3][C43][C44][C45][C46]

逐项计划、手算预期、正例和单错拒例见 C44。先固定程序和计划再运行，完整原输出见 C45。三颗纯造，含一窗跨批、一窗无替换、夹一例外和反序缓存。98 项吻合，38 个单错按原定原因拒绝。公共入口拒绝虚构绑定，未耗任何对象。测试仅在内部传入缩量身份与计数，未给公共接口加测试开关。退出 0，计划、验收脚本和两模块前后摘要不变。本岗未运行共用端、旧拟合或任何真实模拟 [C3][C41][C42][C43][C44][C45][C46][C61]。

## 5　前提文件与扫描 [C3][C56][C57][C58][C59][C60][C61][C62]

本机 Codex 本单实际命令第 1 至 54 条由三份底单按前缀长度和原钉正文复原，覆盖本次实际 shell 调用。逐件用途、前提与背景见 C59。原始扫描见 C61，复核 55 件、两技能和七次程序首退，破坏性命令命中为零。其余仅工具内组织和展示。未下追其他岗或日志。第 7 条的同层折程序假设路径仅测存在性，未作为缺件，实际 C27 位于 sec4 且与绑定相符。没有应有却不存在的本机派件 [C3][C10][C11][C27][C56][C57][C58][C59][C60][C61][C62]。

尾段手列。独占新写三份命令记录、前提表、扫描程序，固定摘要后运行扫描并保留外层退出，查看末行，独占写本稿，随后按原工具 cl958_reviewer_tools_v6/r3/commit_gate.py 和 cl834_reviewer_dispatch_conflict_check/handover_digest.py 核已填稿和相邻回执。实际文证以相邻回执与终交读回为准。无其他站点命令或清理 [C3][C56][C57][C58][C59][C60][C61][C62]。

SUPERSEDED-OK deep_02.py 只作原派单限定的无标签程序出处，未导入或执行 [C1][C6][C28]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIRST_PAIR_29H.md | fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_FIRST_PAIR_29H.txt | 84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c
C3 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_PRIMARY29_20261229.md | 06cc2f37ca9979539939e21a64804676d63b82f411e8ad430bad5c91664dc8d4
C5 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C6 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C7 | sha | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | dfe7f157843669b41efb597f7c6b2c2df845192d7f849d98495034a1c76aeaf9
C8 | sha | T5\cl1329_keyan11\primary_29a\block_29g\HANDOFF_BLOCK_29G.md | dfd95c5b685687520fe0f6b519698b055cf0a96a09073148fd8d162178f5a633
C9 | sha | T5\cl1329_keyan11\primary_29a\block_29g\CLAIMS_HANDOFF_BLOCK_29G.txt | 73be61b7e3f5ca7d4fbbfa13a24d2a7f4c57f2f48c851aa9b68587834a600e7a
C10 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C11 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
C13 | sha | T5\cl1329_keyan11\primary_29a\shared\HANDOFF_SHARED_29A.md | ec57da8c266a770838a04339b94b1550b65e4f31fbbaf7f50393f9d220ab2033
C14 | sha | T5\cl1328_wf_origin\aux_wf_28k\HANDOFF_WF_28K.md | cd6267e3f183dc3ca71ded5e25b454c3398871814a06eb7702154bba7c0149af
C15 | sha | T5\cl1328_wf_origin\aux_wf_28j\HANDOFF_WF_28J.md | 63b5d0ba41fadf8da1acf8d9a4f08e29a9fe191e55396d5a7f05f9dfcb417361
C16 | sha | T5\cl1328_wf_origin\womd_schema_28g\HANDOFF_WF_SCORED_SCHEMA_28G.md | 0cda7e41d38c935f2f1b1cc6d0ac73d0eb220956d726f56c5f3e1f0afeecf1a5
C17 | sha | T5\cl1328_keyan10\wf\cpu28\inactive28.sh | 7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2
C18 | sha | T5\cl1328_wf_origin\grant28.py | 78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb
C19 | sha | T5\cl1328_wf_origin\range_a04_28h\HANDOFF_A04_WF_WOMD_28H.md | bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b
C20 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | d97014797459471ad88ed13f330d043dfe0838f5b864cc14a2f42036cbde5bf0
C24 | sha | T5\cl1328_wf_origin\aux_wf_28j\records\layout.txt | 097103bf8a72e37e72560aaf5ae506932b6d60f06076ebfaefa675ceb3fd8d30
C25 | sha | T5\cl1328_wf_origin\aux_wf_28j\records\locate.txt | 9d4fa79d4ab62e58ff65d985f2121b2a897dc52b2f13c2ed36b4c78f345934f2
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C27 | sha | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0
C28 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CONTRACT_P12_29H.md | 9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c
C29 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CLAIMS_CONTRACT_P12_29H.txt | 6929085c0b8be9b67e202e017fae20286e9d999643b2d3594ba8e19024bbc039
C30 | sha | T5\cl1328_wf_origin\p12_29h\SCOPE_29H.txt | b2c33fa53a9facc1dc2646df0633151399456a2b78ab3c2c92a282fdc8f4607a
C31 | sha | T5\cl1328_wf_origin\p12_29h\source29h.py | 310dbffa2f4d519bd9695ddf326d26b169182af64437d4dd866e5cfaee953234
C32 | sha | T5\cl1328_wf_origin\p12_29h\SOURCE_PLAN.txt | 56f97dec60ec63f30273cb6937f1730d2e4b900a0c6426838066752272f6633c
C33 | sha | T5\cl1328_wf_origin\p12_29h\records\source29h.txt | 27aee33fd1b0473d21323e92f6e40e814ea63364fc22ad4c3d1abfe4c96c50a5
C34 | sha | T5\cl1328_wf_origin\p12_29h\records\outer_source.txt | 9ccff880fcf9ab1913c7d63c4ed972961aaf1e1fb6ac51b156a2977345279222
C35 | sha | T5\cl1328_wf_origin\p12_29h\feature_source29h.py | 69599c747f77b213d2ee5fad93598478496ec31000e683fbd8530df58b77e159
C36 | sha | T5\cl1328_wf_origin\p12_29h\records\feature_source.txt | decbbf33213e88759c2af281c376ead5ad000e168391c6b76ca994f12ef5eaf3
C37 | sha | T5\cl1328_wf_origin\p12_29h\records\outer_feature_source.txt | fc2520fb698c5d46facff6db7359ca09a4440e3b3f5a4564aaf73b8dd0896f90
C38 | sha | T5\cl1328_wf_origin\p12_29h\anchor29h.py | 7e93391968e9fe3695081820ae207848de29f005e1b6dd8f4f76857b80c8eb4a
C39 | sha | T5\cl1328_wf_origin\p12_29h\records\anchor.txt | 59167382bf8c428256d2ca4fac1588419ee2eb1b6213c9a1b635e3a9da3065cc
C40 | sha | T5\cl1328_wf_origin\p12_29h\records\outer_anchor.txt | 08a00270f7ed8e79aed04226f8ac4ffcb8440cb15051fec353f06b6f4e7993b9
C41 | sha | T5\cl1328_wf_origin\p12_29h\wire29h.py | b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d
C42 | sha | T5\cl1328_wf_origin\p12_29h\wf29h.py | 9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f
C43 | sha | T5\cl1328_wf_origin\p12_29h\verify29h.py | 7e9ed911a1dfd3af5336087fa1f6d2fe0dbc1c266a42a9feddf0721cf5f2e508
C44 | sha | T5\cl1328_wf_origin\p12_29h\PLAN.txt | 9d6773d21285b5ad97223583372e3b78adf81c70ab4b044287949c09a09d0a83
C45 | sha | T5\cl1328_wf_origin\p12_29h\records\verify29h.txt | 56ffa0ce650ca0f95b100a2918cfe632f5a11ac93a2c73f3ee064f3c38d491d5
C46 | sha | T5\cl1328_wf_origin\p12_29h\records\outer_verify.txt | 35737cc9583ee3b05e3dbca400df5d2dc3f640e5b5a439e9c6cf1bdca0810c11
C47 | sha | T5\cl1328_wf_origin\p12_29h\trace29h.py | ba4a78a33a441ad3f971b1a9cd35739a293a51f9011aba3b3e28e59587747b1d
C48 | sha | T5\cl1328_wf_origin\p12_29h\records\trace.txt | 23c572d87020cd3730aab208e35e324df4a5b5e868bdac68052af451a4905fd2
C49 | sha | T5\cl1328_wf_origin\p12_29h\records\outer_trace.txt | 6729a34e9b45a0201a33697f97dad82d5b35a280c08876953e2fc324e4729e9b
C50 | sha | T5\cl1328_wf_origin\p12_29h\fit_source29h.py | 2a1440d403a56a6918a6dab396399637788a7c0a71387cf696498f834fb5f875
C51 | sha | T5\cl1328_wf_origin\p12_29h\records\fit_source.txt | aaf5ae71e8d347e6502294b0529ffc80716684cf8f349bc5d274839fb886f477
C52 | sha | T5\cl1328_wf_origin\p12_29h\records\outer_fit_source.txt | ad711bd51818f3d669f8757d3e6bf44483930f73f8fd8b89a85cfdb7ea4a6fbc
C53 | sha | T5\cl1328_wf_origin\p12_29h\fold_rules29h.py | b2e741e2f12853d85f1f341b8810ba87ca5082172bdb4a0bf6bd3d6c63f99c57
C54 | sha | T5\cl1328_wf_origin\p12_29h\records\fold_rules.txt | 8691cd3b5d97a3f9130d5cc19d592c225415c26623098cbf5db5ca11bc07199e
C55 | sha | T5\cl1328_wf_origin\p12_29h\records\outer_fold_rules.txt | 791a50ff49881c8521c1d2a18c718147450373e75654c5f83c7590806e0ea08a
C56 | sha | T5\cl1328_wf_origin\p12_29h\records\log1.json | 7d3885a3ff5ffea583f5b74eea6bfb19d96c601ccee62cc16abe3e34e5f1e3e0
C57 | sha | T5\cl1328_wf_origin\p12_29h\records\log2.json | 101eeeced1273eb6499e9238110cfc2d3f4d896a4e092185b93dcba613eb6c60
C58 | sha | T5\cl1328_wf_origin\p12_29h\records\log3.json | a4ff417975b1ddc80ba42b9bc464e9a1b57ada79b5f7bcf5caae89c3d8ab488b
C59 | sha | T5\cl1328_wf_origin\p12_29h\records\files.json | fbe4481803efe18fd1799745e61f34cb7351dc53a4fda055fb4b1ab415342dc2
C60 | sha | T5\cl1328_wf_origin\p12_29h\audit29h.py | e308e8724d22cf758a8afdeebac7837930c643b52204ff3f7dcdcf84e7e7638f
C61 | sha | T5\cl1328_wf_origin\p12_29h\records\audit.txt | 3ff5a04568bee03de3ae755481d0c2a81b50da3b1e3b3e9a3e049fcea0d34011
C62 | sha | T5\cl1328_wf_origin\p12_29h\records\outer_audit.txt | 1fc86fa5203732ac21dd87128136da2b3b2678482055a470dc8007cf95ea23d2
```
