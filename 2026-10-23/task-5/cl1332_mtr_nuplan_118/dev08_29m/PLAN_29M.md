# MTR nuPlan 开发 08 两句绑定与独立读回计划 [C7100][C7101]
Tier 1 - 如果错配句号、颗号或来源，后续会误用其他颗签字。本机摘录可作废重备，真实权限保持关闭 [C7170][C7171][C7178]。
Action: none
台北 2026-12-29 12:38。本岗 T5/cl1332_mtr_nuplan_118/dev08_29m。只核 29M 第 2 项，按第 07 版 research-core、research-analysis 和核对纪律 v4。只用指定行政原件、普通程序文本和内存反例。无站端操作、业务程序运行、数据读取和额外支出 [C13][C27][C1800][C7100][C7101]。

## 0　第零步及原约束 [C7100][C7101][C7102][C7103]
原件 7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff [C7100] 与回执 e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe [C7101] 末行和填时后正文均核符，判断件 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1 [C5520] 与指定第二份回执 facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69 [C5521] 同样核符。本人原答 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3 [C5525] 指定第三节两句。旧报告的签字范围按当时记录保留，本次以新原答确认 08，不改变超线登记，不给实际判定或评分权限。未见与第 2 项相矛盾的具体现状 [C7172][C7173][C7174][C7175][C7176][C7177][C7178][C7191][C5523]。
首次 basis_29m.py 在打开本机记录前因缺 records 停止。保留首次终端输出、只印原值的诊断、原因与差分。按 E 另版只加本目录创建和新输出名，原比较与预期不变，一次核完。工具和原件见底单 [C7104][C7105][C7106][C7107][C7108][C7109][C7110][C7192][C7193][C7194][C7195]。
旧填写程序第 28 行只识别旧原话，旧独核第 15 行只登记两颗。只用作表和字段依据，绝不改写本人用词、运行旧件或替 08 填现场签字。原登记给出 20261008。build_29m.py cde3ebb7a260c1ab98510ecb43516a455c444a7520c8cb0df5e9de44b609c39d [C7154] 只生成一份本机文字摘录和两组未生效字段，保留原文的 UTF-8 正文字节，去掉行首引用符及其后一个空格。原检查表只取第 3 条的文本核法 [C7121][C7122][C7123][C7124][C7125][C7126][C7183][C7184][C7185][C7186][C7187][C7196][C7198]。

## 1　执行前验收计划 [C7170][C7171][C7154][C7155]
R1　本目录 readback_29m.py SHA-256 4aea5a681543c395c86463a3c5e1be2a3ddbbc3bbce7e090ea711a08c2151950 [C7155]。从原第三节引文与表第 3 列、两个 rationale 独立逐字比。原第 37、41 行及句一、句二同序通过。表中一个字或单条理由改一字须拒 [C7179][C7180][C7181][C7182][C7187][C7198]。
R2　本目录 readback_29m.py SHA-256 4aea5a681543c395c86463a3c5e1be2a3ddbbc3bbce7e090ea711a08c2151950 [C7155]。原答编号、第三节、两行、开发 08 与种子 20261008 齐全通过。每例仅改句号、引用行、节号、原答、开发域、颗号或种子之一须拒 [C7176][C7177][C7183][C7179][C7181]。
R3　本目录 readback_29m.py SHA-256 4aea5a681543c395c86463a3c5e1be2a3ddbbc3bbce7e090ea711a08c2151950 [C7155]。原 ORDER、PACKING 及各自 OWNER、RULING 的处置字段和三引用一致通过。单变出处、第二回执、所有者、决定或格式号须拒。缺真实父件、复核人和权限应保持空，单造其一须拒 [C7185][C7188][C7189][C7190][C7197][C7178][C7138][C7137]。
增量　本目录 readback_29m.py SHA-256 4aea5a681543c395c86463a3c5e1be2a3ddbbc3bbce7e090ea711a08c2151950 [C7155]。防止错将手例、附加字段或重键当原绑定。原两份规范 JSON 通过，单加 constructed 或重复 seed 字段须拒。每组各 22 项单变，另两次表内单字、一处句号和一次重键，合计 48 项反例。所有反例只在内存生成 [C7155][C7122][C7171]。

## 2　前提和记录 [C1800][C7100]
先核本计划及相邻回执，独占新建 RECORD_DEV08_29M.txt、ORDER_08.in.json、PACKING_08.in.json，以三件实际摘要另起独立读回。输出分别为 records/build_29m.txt 与 records/readback_29m.txt。第 0 节按派单、原答、原判断、第二回执和历史行政件。第 1 节按上述原文、格式、普通入口和 08 登记。两项请批件分别按原程序用途和前置条件备稿，06、07 只列旧口径。逐件底单和原样扫描随交接 [C7154][C7155][C7134][C7135][C7136][C5043][C4038][C4622][C7171]。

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
C7198 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\ACCEPTANCE_PLAN_SIGN_REAL.md | 9 | contains "改一个字"
```
