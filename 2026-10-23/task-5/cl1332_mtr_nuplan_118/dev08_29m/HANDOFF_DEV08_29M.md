# 开发 08 两句处置绑定及判定、评分两份待批稿交接 [C7100][C7101][C5525]
Tier 1 - 本机工程若将摘录当成现场签字，会错用读取机会。保留真实前件空位，两种用途须分别报本人批准 [C7178][C7201][C7298][C7299]。
Action: none
台北 2026-12-29 12:42。交原统筹。T5/cl1332_mtr_nuplan_118/dev08_29m。第三节两句与原答绑定并独立读回，48 个单变反例均按原计划拒绝。判定和评分分开备稿，均未获批。29M 只在本机完成第 2 项，未接站、查业务日志、运行填签或评分、接触账本、标签、留出实物或封存。没有支出 [C7170][C7171][C7253][C7256][C7257][C7259][C7294][C7296]。

## 0　第零步与原批边界 [C27][C1800][C7100][C7101]
按第 07 版 research-core、research-analysis 和 v4。原令 7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff [C7100] 与旁证 e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe [C7101]。首核见 step0_29m.py 和原输出，继核派单、指定判断件 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1 [C5520] 及第二份回执 facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69 [C5521]，两对均核末行与填时后摘要。本人原答 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3 [C5525] 的编号 01a2c00b-51ca-7ee0-b2f2-34631334c63d、第三节指向及限制已独核 [C13][C7102][C7103][C7308][C7110][C7172][C7173][C7174][C7175][C7176][C7177][C7178][C7319]。
旧报告第 13 行只陈述旧签字情况。新原答明确签 08 的两句，未见与本单矛盾。次序超线、双精度第 2、3 条未过和最近邻四条原结论分别保留。装批超线、首选差 6 个按原登记，正式账为准，证书账只比较。没有重新判定 [C7191][C7200][C7204][C7205][C7208][C7310][C7311]。

## 1　绑定件、原接口和验收 [C7160][C7161]
|本机交付|含义与 SHA-256|
|---|---|
|RECORD_DEV08_29M.txt|原表结构，原答编号、原话、两件摘要和第二回执，句一、句二在第 10、11 行。97e273f838452bd70040e48b7e811f139f2d6d31b585e24365cc78b756aa63ab [C7162] [C7196][C7303]|
|ORDER_08.in.json|ORDER_OWNER 与 ORDER_RULING。decision 为 include，rationale 取原第 37 行正文，406 字节。0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c [C7163] [C7179][C7180][C7264][C7304]|
|PACKING_08.in.json|PACKING_OWNER 与 PACKING_RULING。comparison 为 include，rationale 取原第 41 行正文，293 字节。6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db [C7164] [C7181][C7182][C7265][C7305]|

两组均写种子 20261008、颗号 08、dev、句序、原答号、节行和第二回执，内层按原字段放 signed.record、words、judgement 的 T5 相对路径与文件摘要。两句只去掉原 Markdown 引用前缀，未改正文。两份外层均为 PC_ONLY_INCOMPLETE，两个授权槽为空。原 owner 角色与 include 只复述已签处置。没有代填审核人、真实父件或生成可被当作已签实件的输出 [C7183][C7185][C7188][C7189][C7190][C7197][C7251][C7252][C7261][C7262][C7298][C7299][C7300]。
旧 fill_signatures.py 第 28 行要求旧原话，第 30 行要原四份空白件。旧 check_signed.py 只绑定 06、07 的三摘要和颗号。旧原话在新原答中不成立。未修改或运行这些程序，未借用其他颗实件。这批仅提供原表和入口字段，后续实接须按 08 自身原件复核并另审，不能把 .in.json 当正式裁定 [C7121][C7122][C7123][C7124][C7125][C7184][C7186][C7187][C7263][C7312][C7313]。
先核 PLAN_29M.md f20d7584d41648ec77984587fa88e7a5b4677822f87a246bad47c076483f8866 [C7160] 和 CLAIMS_PLAN_29M.txt 4ed6a5fabb078bceed05339ebc444f88855c2a14bab31c8905d6b260968cb5d5 [C7161] 第 12 至 15 行的完整计划。build_29m.py cde3ebb7a260c1ab98510ecb43516a455c444a7520c8cb0df5e9de44b609c39d [C7154] 独占写三件，原输出 records/build_29m.txt 6dbcfced1ee5149f39018f88dd4ed82774b02d9275859b5116095b9d79b7f133 [C7165]。readback_29m.py 4aea5a681543c395c86463a3c5e1be2a3ddbbc3bbce7e090ea711a08c2151950 [C7155] 另起进程，重新读原引文、签字原答、原登记和已写字节，直接比表列与理由。原输出 records/readback_29m.txt c3b974ad4736fbe20582bc004b50a6601b7d5f7f132bad24cd02f3713a277efa [C7166]。正例及 48 项反例全部合预期，含单字、编号、错颗、父件、三引用、越填两种许可及重复键。三件复核未变，两个脚本前后摘要相同。此处未验实机业务 [C7276][C7277][C7278][C7279][C7253][C7254][C7255][C7267][C7268][C7256][C7269][C7270][C7271][C7266][C7257][C7301][C7302][C7303][C7304][C7305][C7306][C7307]。

## 2　可接续的两份独立请批稿 [C7201][C7206]
|用途|正文和相邻文证|
|---|---|
|仅判定|REQUEST_DEV08_F3_29M.md fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b [C7290] 与 CLAIMS_REQUEST_DEV08_F3_29M.txt 53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd [C7291]。未批 [C7294]|
|仅评分|REQUEST_DEV08_SCORE_29M.md 75003758357b36e88a0f232158d3c1898324e096b5d567624ce900826d54f9ea [C7292] 与 CLAIMS_REQUEST_DEV08_SCORE_29M.txt 9c91fdfed85af6feba9ab73cdbe7759a1a3c9a9b8a593aaed410776036f5c148 [C7293]。未批 [C7296]|

两稿均与 06、07 分颗并列。旧 01、02、03、04 的顺序、专批和结果不外推至 08。判定只要同颗 minimum_usability_gate，按入口在评分专属条件前返回。评分另核前一用途的授权引用、同颗 F3 通过原件及评分专批。不能以已签两句代替任何一笔 [C7241][C7242][C7243][C7244][C7283][C7220][C7221][C7222][C7230][C7231][C7297][C7178]。
**判定首缺。** 需取得 08 专用入口的独立登记与真实输入绑定，含正式索引、检查点、缓存和生产 RANK、B10 同源回执，补齐 ORDER 真实调查、同颗 owner_disposition、审核身份及其摘要。原查因已有行政结论，不要求重算。还须核原 A1、名单身份和组映射，旧 795 窗只作对照。判定不等未来评分，也不能凭本次备稿实开 [C7211][C7212][C7213][C7228][C7229][C7237][C7238][C7239][C7284][C7287][C7295][C7314][C7316]。
**评分另缺。** 同颗有效 F3、装批比较和差异、正式及证书索引、查因、处置与另算的 settled 且 include 回执，各自按源核实。拟限原全账 2915 窗，正式先提交，证书复用同次读取。原有收益隔离继续。主备、支出范围和失败处置见两稿第 1 节 [C7207][C7216][C7217][C7218][C7232][C7233][C7234][C7235][C7236][C7240][C7245][C7246][C7282][C7285][C7286][C7315][C7297]。
未生效位置示例仅为 home／〈开发08正式账〉、evo／〈开发08证书账〉。不是已部署地址。容量由统筹另核，原双卷令只管旧四步。真实日志、同次环境、实余、签发身份、时段与唯一性保留到获准环节，未从其他单移用。缺证仅指本单未取得，未列实物目录 [C7202][C7249][C7250][C7247]。

## 3　首错、前提底单和破坏性命令扫描 [C1800][C7167][C7168]
本机工具首次 basis_29m.py c369a4f0aecb5f2f7acee42945a4b96d1ab2d16686a389975bbb782c3e6490ce [C7104] 在打开输出时即退 1。首错原文 records/FIRST_BASIS_29M.txt 9a4263e4bf89ef7a0acb9e7fb25e18c148ca61203e2b630dabe324344f617b74 [C7105]。diag_29m_path.py a2e0edeee3b47d6765e2f9434debb2c7e6f1c78df01fdb06013100251da52853 [C7106] 只印原值，输出在 primary_29a/env_29h/29i/29k/records/diag_29m_path.txt 18cd4f94e9923ad52af9fa8b32853940227689056924769c88abe6881521449d [C7107]。原因是新目录未建 records，尚未读取被核输入。先留原因及新旧差异 records/DIFF_BASIS_29M.txt 65bf8ae4a0071976e9176a112e5dc8a0d408ccec3e7d967d590a15f07dc414ef [C7108]，按 v4 E 另版 basis_29m_r2.py 2d29e9534da701632a3663d2b7d73886acb301c04ad35b5928e8e9de1a9c922f [C7109] 仅加本机输出目录和新文件名。原项及预期不变，核一次，原证 records/basis_29m_r2.txt 16164871046430e71f3ce878dc37a09f479e1db6af9e6d20d392b03c752402a1 [C7110] [C7192][C7193][C7194][C7195][C7309][C7318]。
原样附 scan_29m.py 0c5bf8f8ce5007fe9f133c84457152d76a3ca45105b7ad980aa54364dcd31415 [C7167] 和 records/scan_29m.txt 183945f2ecfeea1822d7528663edb9f881e557b1274907139988251c3b229fc6 [C7168]。本岗 Codex 自己的会话字节 212074507 至快照长度 217017139。第 57 行共 48 条工具输入，三处命中为并行 P06 原许可说明、其交接中对限制常量及 SSH 的引用、本扫描说明。P06 唯一实例在其单据独立交还。29M 没有站端命令。第 59 至 129 行按首次文件名提及与手工映射逐件列前提、背景和工具，非系统打开追踪。第 130 至 133 行补静态原程序、工具内部读取及快照后的本机请批稿、交接、文证和摘要，未声称查遍其他目录 [C7272][C7258][C7273][C7274][C7275][C7259][C7260]。

SUPERSEDED-OK step0_29m.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7102][C7100]。
SUPERSEDED-OK step0_29m.txt 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7103][C7100]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C4622][C7100]。
SUPERSEDED-OK DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C5520][C7100]。
SUPERSEDED-OK CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt 签字原件指定的第二份回执 [C5521][C7100]。
SUPERSEDED-OK REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md 仅采历史账本报告，签字按本单新原答 [C5523][C7100]。
SUPERSEDED-OK OWNER_MTR_08_SIGN_29M.txt 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C5525][C7100]。
SUPERSEDED-OK d13_sign_real.sh 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7121][C7100]。
SUPERSEDED-OK check_signed.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7122][C7100]。
SUPERSEDED-OK ACCEPTANCE_PLAN_SIGN_REAL.md 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7123][C7100]。
SUPERSEDED-OK scoring_entries.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7134][C7100]。
SUPERSEDED-OK preconditions.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7136][C7100]。
SUPERSEDED-OK packing_gate.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7137][C7100]。
SUPERSEDED-OK fill_signatures.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7124][C7100]。
SUPERSEDED-OK SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7125][C7100]。
SUPERSEDED-OK RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7126][C7100]。
SUPERSEDED-OK order_gate.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7138][C7100]。
SUPERSEDED-OK access_io.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7135][C7100]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C5043][C7100]。
SUPERSEDED-OK basis_29m.py 仅保留首错脚本，已由 r2 取代 [C7104][C7100]。
SUPERSEDED-OK FIRST_BASIS_29M.txt 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7105][C7100]。
SUPERSEDED-OK diag_29m_path.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7106][C7100]。
SUPERSEDED-OK diag_29m_path.txt 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7107][C7100]。
SUPERSEDED-OK DIFF_BASIS_29M.txt 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7108][C7100]。
SUPERSEDED-OK basis_29m_r2.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7109][C7100]。
SUPERSEDED-OK basis_29m_r2.txt 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7110][C7100]。
SUPERSEDED-OK f3_inputs.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7139][C7100]。

```claims
C7100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff
C7101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt | e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe
C7102 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\step0_29m.py | c97d1d7a10ac3c5751979911c39de8bff7b7b11456c2efd34cf6abdb1de9fd81
C7103 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_29m.txt | 14a4999d53fdde3670a0d18e97d826a161cf8f7b98b5e2fc459bf28574e9ad32
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C5520 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1
C5521 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt | facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69
C5523 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7
C5525 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C7121 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d13_sign_real.sh | 0cd8cefedce1c9765436c7dbfdfae28fd2e1fb28e89b7d062bbd25c82eaab940
C7122 | sha | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\check_signed.py | 241fd8bd2b08ce1d443f0ebf0435f134417591f92f4ba5e349e8063d84c2fc28
C7123 | sha | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\ACCEPTANCE_PLAN_SIGN_REAL.md | de13e464e68985d304cbbc7d63686baa1053e9065098ee9932094e0f49afeeb9
C7134 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C7136 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C7137 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C7124 | sha | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 4b7fa869250958343acc70f6176a6745ecea713a4752555b8eb7a6bd1e136327
C7125 | sha | T5\cl_mainline_mtr_nuplan_sign_20261226\SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md | 3b88f802f785bb6cf7144222ccbca9efd1f50b5551a7c5f5f4372e3eb6650775
C7126 | sha | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616
C7138 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed
C7135 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C5043 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C7104 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\basis_29m.py | c369a4f0aecb5f2f7acee42945a4b96d1ab2d16686a389975bbb782c3e6490ce
C7105 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\records\FIRST_BASIS_29M.txt | 9a4263e4bf89ef7a0acb9e7fb25e18c148ca61203e2b630dabe324344f617b74
C7106 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\diag_29m_path.py | a2e0edeee3b47d6765e2f9434debb2c7e6f1c78df01fdb06013100251da52853
C7107 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\diag_29m_path.txt | 18cd4f94e9923ad52af9fa8b32853940227689056924769c88abe6881521449d
C7108 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\records\DIFF_BASIS_29M.txt | 65bf8ae4a0071976e9176a112e5dc8a0d408ccec3e7d967d590a15f07dc414ef
C7109 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\basis_29m_r2.py | 2d29e9534da701632a3663d2b7d73886acb301c04ad35b5928e8e9de1a9c922f
C7110 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\records\basis_29m_r2.txt | 16164871046430e71f3ce878dc37a09f479e1db6af9e6d20d392b03c752402a1
C7154 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\build_29m.py | cde3ebb7a260c1ab98510ecb43516a455c444a7520c8cb0df5e9de44b609c39d
C7155 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\readback_29m.py | 4aea5a681543c395c86463a3c5e1be2a3ddbbc3bbce7e090ea711a08c2151950
C7139 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C7160 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\PLAN_29M.md | f20d7584d41648ec77984587fa88e7a5b4677822f87a246bad47c076483f8866
C7161 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_PLAN_29M.txt | 4ed6a5fabb078bceed05339ebc444f88855c2a14bab31c8905d6b260968cb5d5
C7162 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\RECORD_DEV08_29M.txt | 97e273f838452bd70040e48b7e811f139f2d6d31b585e24365cc78b756aa63ab
C7163 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\ORDER_08.in.json | 0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c
C7164 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\PACKING_08.in.json | 6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db
C7165 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\records\build_29m.txt | 6dbcfced1ee5149f39018f88dd4ed82774b02d9275859b5116095b9d79b7f133
C7166 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | c3b974ad4736fbe20582bc004b50a6601b7d5f7f132bad24cd02f3713a277efa
C7167 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\scan_29m.py | 0c5bf8f8ce5007fe9f133c84457152d76a3ca45105b7ad980aa54364dcd31415
C7168 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 183945f2ecfeea1822d7528663edb9f881e557b1274907139988251c3b229fc6
C7290 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b
C7291 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_REQUEST_DEV08_F3_29M.txt | 53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd
C7292 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_SCORE_29M.md | 75003758357b36e88a0f232158d3c1898324e096b5d567624ce900826d54f9ea
C7293 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_REQUEST_DEV08_SCORE_29M.txt | 9c91fdfed85af6feba9ab73cdbe7759a1a3c9a9b8a593aaed410776036f5c148
C7170 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 4 | contains "逐字提取两条引用正文"
C7171 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 7 | contains "按原入口格式制成绑定件"
C7172 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\basis_29m_r2.txt | 3 | contains "RESULT: PASS"
C7173 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\basis_29m_r2.txt | 4 | contains "draft sha256 after fill"
C7174 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\basis_29m_r2.txt | 16 | contains "RESULT: PASS"
C7175 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\basis_29m_r2.txt | 17 | contains "draft sha256 after fill"
C7176 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 1 | contains "01a2c00b-51ca-7ee0-b2f2-34631334c63d"
C7177 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2 | contains "两句处置我签"
C7178 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 3 | contains "判定和评分仍各自报我"
C7179 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 35 | contains "句一，打乱次序超线（08）"
C7180 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 37 | contains "MTR nuPlan 08 的打乱次序核对"
C7181 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 39 | contains "句二，装批差异（08）"
C7182 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 41 | contains "MTR nuPlan 08 正式账与证书账"
C7183 | line | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | 1 | contains "种子 20261008"
C7184 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 28 | contains "句一，句二我签"
C7185 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 33 | contains "signed=dict(record=dict"
C7186 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\check_signed.py | 15 | contains "20261007"
C7187 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\check_signed.py | 53 | contains "句一"
C7188 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 23 | contains "cl1332-order-disposition-v1"
C7189 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 23 | contains "cl788-packing-disposition-v1"
C7190 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 35 | contains "comparison"
C7191 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 13 | contains "只管 06、07"
C7192 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\diag_29m_path.txt | 3 | contains "exists False dir False"
C7193 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\FIRST_BASIS_29M.txt | 9 | contains "FileNotFoundError"
C7194 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\DIFF_BASIS_29M.txt | 6 | contains "mkdir(exist_ok=True)"
C7195 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\basis_29m_r2.txt | 35 | contains "RESULT: PASS"
C7196 | line | T5\cl_mainline_mtr_nuplan_sign_20261226\SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md | 17 | contains "判断件里的位置"
C7197 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 38 | contains "owner_disposition"
C7200 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 6 | contains "首选差 6 个均保留"
C7201 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 7 | contains "写出独立未批的判定和评分请批件"
C7202 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 8 | contains "正式账放 home，证书账放 evo"
C7204 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 37 | contains "双精度查因照“未过”登记"
C7205 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 41 | contains "证书账不替换正式账"
C7206 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 51 | contains "与 06、07 排在一起"
C7207 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 10 | contains "各 2,915 窗"
C7208 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 12 | contains "首选换了的动作有 6 个"
C7211 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 63 | contains "production requires the released formal ledger"
C7212 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 82 | contains "identities_sha256"
C7213 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 86 | contains "group map incomplete or ambiguous"
C7216 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 116 | contains "formal_files.commit"
C7217 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 127 | contains "first=False"
C7218 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 140 | contains "labels.raw"
C7220 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 42 | contains "minimum_usability_gate"
C7221 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 52 | contains "wrong unlock seed"
C7222 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 53 | contains "unsigned unlock draft"
C7228 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 49 | contains "order_decision"
C7229 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 53 | contains "gate producer bindings differ"
C7230 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 58 | contains "if not scoring"
C7231 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 64 | contains "minimum_usability_gate"
C7232 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 71 | contains "access_gate"
C7233 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 73 | contains "packing disposition differs"
C7234 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 74 | contains "packing excluded"
C7235 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 25 | contains "differences_sha256"
C7236 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 38 | contains "cause_resolved"
C7237 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 29 | contains "rules"
C7238 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 34 | contains "investigation_sha256"
C7239 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 79 | contains "registered matched evaluation identity differs"
C7240 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 87 | contains "wid_map.items()"
C7241 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 27 | contains "01_s06_f3"
C7242 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 28 | contains "02_s06_score"
C7243 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 29 | contains "03_s07_f3"
C7244 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 30 | contains "04_s07_score"
C7245 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 34 | contains "不得拿裁定摘要填 SETTLED"
C7246 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 56 | contains "禁止任何人汇总"
C7247 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 60 | contains "禁重开"
C7249 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 4 | contains "限开发 06、07 四步"
C7250 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | 10 | contains "共用日志由统筹保管"
C7251 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 21 | contains "answer id observed"
C7252 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 26 | contains "seed observed 20261008"
C7253 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 34 | contains "positive full readback observed verified"
C7254 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 36 | contains "exact rationale L37"
C7255 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 39 | contains "exact rationale L41"
C7256 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 89 | contains "negative count observed 48 expected 48"
C7257 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 98 | contains "RESULT: PASS"
C7258 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 57 | contains "call count 48"
C7259 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 130 | contains "Item 2 only, local"
C7260 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 133 | contains "Post-snapshot"
C7261 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\build_29m.txt | 47 | contains "registered seed observed 20261008"
C7262 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\build_29m.txt | 49 | contains "[37, 41]"
C7263 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\build_29m.txt | 52 | contains "legacy words predicate in this answer observed False"
C7264 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\build_29m.txt | 60 | contains "body bytes 406"
C7265 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\build_29m.txt | 62 | contains "body bytes 293"
C7266 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\build_29m.txt | 68 | contains "RESULT: PASS"
C7267 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 35 | contains "exact record body L37"
C7268 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 38 | contains "exact record body L41"
C7269 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 49 | contains "observed permission expected permission"
C7270 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 72 | contains "observed permission expected permission"
C7271 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 88 | contains "negative shadow key observed False"
C7272 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 2 | contains "212074507 to snapshot length 217017139"
C7273 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 5 | contains "P06 29L"
C7274 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 32 | contains "包装器限制常量"
C7275 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 54 | contains "29M station command"
C7276 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\PLAN_29M.md | 12 | contains "两个 rationale"
C7277 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\PLAN_29M.md | 15 | contains "合计 48 项反例"
C7278 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 3 | contains "RESULT: PASS"
C7279 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 4 | contains "draft sha256 after fill"
C7282 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 61 | contains "certificate index differs"
C7283 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 19 | contains "未做 F3"
C7284 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 39 | contains "cache_sha256"
C7285 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 125 | contains "certificate window support differs"
C7286 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 15 | contains "DIFFERENCES.jsonl"
C7287 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 31 | contains "forward_sha256"
C7294 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | 4 | contains "当前未批"
C7295 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | 18 | contains "须从 08 同颗登记"
C7296 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_SCORE_29M.md | 4 | contains "不提前签发"
C7297 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_SCORE_29M.md | 19 | contains "通过且核收的同颗 F3"
C7298 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\build_29m.py | 202 | contains "PC_ONLY_INCOMPLETE"
C7299 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\build_29m.py | 204 | contains "minimum_usability_gate"
C7300 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\readback_29m.py | 142 | contains "incomplete"
C7301 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\readback_29m.py | 158 | contains "exact record body"
C7302 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\readback_29m.py | 159 | contains "exact rationale"
C7303 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 90 | contains "RECORD_DEV08_29M.txt observed"
C7304 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 91 | contains "ORDER_08.in.json observed"
C7305 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 92 | contains "PACKING_08.in.json observed"
C7306 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 97 | contains "self observed"
C7307 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\build_29m.txt | 67 | contains "self observed"
C7308 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_29m.txt | 33 | contains "RESULT: PASS"
C7309 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\DIFF_BASIS_29M.txt | 1 | contains "before a single assigned input"
C7310 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 20 | contains "第 2、3 条不过"
C7311 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 21 | contains "最近邻四条"
C7312 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\check_signed.py | 12 | contains "RSHA"
C7313 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 30 | contains "_UNSIGNED.json"
C7314 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 54 | contains "RANK action support differs"
C7315 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 32 | contains "owner_disposition"
C7316 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 27 | contains "owner_disposition"
C7318 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 131 | contains "basis_29m pre-read failure"
C7319 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\build_29m.txt | 44 | contains "original owner answer observed"
```
