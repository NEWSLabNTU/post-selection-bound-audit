# 待批　MTR nuPlan 开发 08 正式评分一笔 [C7100][C7201]
Tier 3 - 未来打开一次会消耗本颗评分机会，缺失的读取不能靠重开恢复。本件限备审 [C7178][C7247]。
Action: none
台北 2026-12-29 12:41。请负责人仅在开发 08 判定通过并完整核回、下列前件齐备及最终请求核定后，另行决定是否准原受托入口在 241 对种子 20261008 执行一次 score，仅用于 scoring。未批，不提前签发，无业务号。不重开判定，不含噪声、其他颗或留出 [C7178][C7201][C7209][C7210][C7231][C7281][C7289]。

## 0　负责人已经签了什么 [C7100][C7101][C5525]
第 07 版 research-core、research-analysis 及核对纪律 v4。29M 第 2 项仅交本机请批稿。已核派单、填时后摘要、末行、原答编号、第三节及第二份回执，未见与本次理由冲突的原件。12 月 26 日的签字范围只反映旧时点。本人只签 08 两句处置，明确保留逐项审批。次序、装批仍记超线，双精度仍记未过，装批首选差 6 个照报，正式账为主，证书账只比较 [C27][C1800][C7103][C7110][C7172][C7173][C7174][C7175][C7176][C7177][C7178][C7191][C7200][C7201][C7203][C7204][C7205][C7208]。

|开发颗|最低可用性判定|评分|
|---|---|---|
|06|01_s06_f3，06 专批 [C7241]|02_s06_score，须 06 的 F3 和另批 [C7242]|
|07|03_s07_f3，07 专批 [C7243]|04_s07_score，须 07 的 F3 和另批 [C7244]|
|08|dev，20261008，minimum_usability_gate 未批 [C7209][C7178]|dev，20261008，scoring 未批，须同颗 F3 [C7231][C7178]|

并排只对照原接口。06、07 已有填签核对，不移用它们的授权、业务号、空白件、判定结果或硬编码摘要。08 这两项不共用许可 [C7206][C7283][C7184][C7186][C7220][C7221]。

## 1　评分专用范围和阻断条件 [C7134][C7135][C7136][C7137]
**建议按原次序先正式后证书。** 本次拟限开发 08 原全账 2915 窗，每窗只取一次。两账支持和顺序须现场逐项核同。先提交正式结果和正式界，复用同次缓冲完成证书比较、证书描述和证书界。证书不替换正式账，证书描述不能顶替正式判定。主备收两账文件、回执及界阶段凭据，逐项查异常和缺件，局部失败保全原件。原生误差三颗齐并锁定 Δ_MTR 前，收益和事后最优项不得汇总、打印或转出 [C7205][C7207][C7216][C7217][C7218][C7219][C7240][C7246][C7248][C7285]。
**第一项实际依赖是通过且核收的同颗 F3。** 缺该件时不得定稿。须核 unlocks.minimum_usability_gate 的原引用和本笔独立 unlocks.scoring。核 receipts.F3 的同正式账、dev、同身份与双份一致。另需证书索引、装批比较及差异、同颗完整查因、双方处置和签发来源。decision 为签字裁定，receipts.disposition 为原函数独立核得的 settled 且 include 回执，二者分别绑定，不能混填 [C7220][C7231][C7232][C7233][C7234][C7235][C7236][C7245][C7282][C7286][C7164]。
**共同缺项。** 需要核 08 专用的入口包、登记、检查点、正式账索引及缓存、生产 RANK 和 B10 的同源绑定、完整次序查因和对应裁定。另核原 A1 名单、非演练装配与分组。实名复核和真实父件未填。本机资料只给字段映射。241 共用日志由统筹保管，真实接入须另核环境、精确字节、日志连续、号未用、主备及临发实余。旧 06、07 容量令限原四步。判定授权和评分授权均须核本人原批、登记摘要、同颗、用途、有效期和非草稿状态 [C7211][C7212][C7213][C7228][C7229][C7237][C7238][C7239][C7249][C7250][C7220][C7221][C7222][C7280][C7284][C7288][C7289][C5043][C7163][C7164]。
**收尾与风险。** 真实打开机会不可恢复。将来若批，须锁内预约，独立核原始退出、同号打开凭据、整件摘要、唯一窗口计数和终结记录。重复、数量不符、打开后异常或未知均保留首证停报，不补读。任一前提不齐则保留本稿，不执行 [C7223][C7224][C7225][C7226][C7227][C7247]。

## 2　验收计划、前提文件及原样扫描 [C1800][C7160][C7161]
本机验收只覆盖行政绑定。PLAN_29M.md f20d7584d41648ec77984587fa88e7a5b4677822f87a246bad47c076483f8866 [C7160] 第 12 至 15 行在运行前通过。readback_29m.py 4aea5a681543c395c86463a3c5e1be2a3ddbbc3bbce7e090ea711a08c2151950 [C7155] 按原答和第 37、41 行核正例及单变错字、错颗、错引用、冒填权限等 48 项反例，全符。原始输出 records/readback_29m.txt c3b974ad4736fbe20582bc004b50a6601b7d5f7f132bad24cd02f3713a277efa [C7166]。未验证现场业务，不以文证通过充作签发 [C7276][C7277][C7253][C7256][C7257][C7154][C7165]。
第 0 节按原单、原答、原判断与旧签字边界。第 1 节只据原普通入口、前置条件、旧行政交接和本机摘录。本目录 records/scan_29m.txt 第 59 至 129 行逐项标来源，第 130 至 133 行补动态路径和快照后文证。同期 P06 的独立操作见另一单，08 无站端命令。原样附底单 183945f2ecfeea1822d7528663edb9f881e557b1274907139988251c3b229fc6 [C7168] 和工具 0c5bf8f8ce5007fe9f133c84457152d76a3ca45105b7ad980aa54364dcd31415 [C7167] [C7258][C7259][C7260][C5043][C7162][C7163][C7164]。

SUPERSEDED-OK step0_29m.txt 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7103][C7100]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C4622][C7100]。
SUPERSEDED-OK DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C5520][C7100]。
SUPERSEDED-OK REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md 仅采历史账本报告，签字按本单新原答 [C5523][C7100]。
SUPERSEDED-OK OWNER_MTR_08_SIGN_29M.txt 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C5525][C7100]。
SUPERSEDED-OK check_signed.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7122][C7100]。
SUPERSEDED-OK scoring_entries.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7134][C7100]。
SUPERSEDED-OK preconditions.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7136][C7100]。
SUPERSEDED-OK packing_gate.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7137][C7100]。
SUPERSEDED-OK fill_signatures.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7124][C7100]。
SUPERSEDED-OK RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7126][C7100]。
SUPERSEDED-OK order_gate.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7138][C7100]。
SUPERSEDED-OK access_io.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7135][C7100]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C5043][C7100]。
SUPERSEDED-OK basis_29m_r2.txt 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7110][C7100]。
SUPERSEDED-OK f3_inputs.py 原单限用此版的来源、接口或过程记录，旧权限不沿用 [C7139][C7100]。

```claims
C7100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff
C7101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt | e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe
C7103 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_29m.txt | 14a4999d53fdde3670a0d18e97d826a161cf8f7b98b5e2fc459bf28574e9ad32
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C5520 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1
C5523 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7
C5525 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C7122 | sha | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\check_signed.py | 241fd8bd2b08ce1d443f0ebf0435f134417591f92f4ba5e349e8063d84c2fc28
C7134 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C7136 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C7137 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C7124 | sha | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 4b7fa869250958343acc70f6176a6745ecea713a4752555b8eb7a6bd1e136327
C7126 | sha | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616
C7138 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed
C7135 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C5043 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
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
C7172 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\basis_29m_r2.txt | 3 | contains "RESULT: PASS"
C7173 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\basis_29m_r2.txt | 4 | contains "draft sha256 after fill"
C7174 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\basis_29m_r2.txt | 16 | contains "RESULT: PASS"
C7175 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\basis_29m_r2.txt | 17 | contains "draft sha256 after fill"
C7176 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 1 | contains "01a2c00b-51ca-7ee0-b2f2-34631334c63d"
C7177 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2 | contains "两句处置我签"
C7178 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 3 | contains "判定和评分仍各自报我"
C7184 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\fill_signatures.py | 28 | contains "句一，句二我签"
C7186 | line | T5\cl1332_mtr_nuplan_118\exec\dispositions\sign\check_signed.py | 15 | contains "20261007"
C7191 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 13 | contains "只管 06、07"
C7200 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 6 | contains "首选差 6 个均保留"
C7201 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 7 | contains "写出独立未批的判定和评分请批件"
C7203 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 33 | contains "08 的判定与评分各自另批"
C7204 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 37 | contains "双精度查因照“未过”登记"
C7205 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 41 | contains "证书账不替换正式账"
C7206 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 51 | contains "与 06、07 排在一起"
C7207 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 10 | contains "各 2,915 窗"
C7208 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 12 | contains "首选换了的动作有 6 个"
C7209 | line | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | 1 | contains "种子 20261008"
C7210 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 57 | contains "minimum_usability_gate"
C7211 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 63 | contains "production requires the released formal ledger"
C7212 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 82 | contains "identities_sha256"
C7213 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 86 | contains "group map incomplete or ambiguous"
C7216 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 116 | contains "formal_files.commit"
C7217 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 127 | contains "first=False"
C7218 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 140 | contains "labels.raw"
C7219 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 146 | contains "CERTIFICATE_RADII"
C7220 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 42 | contains "minimum_usability_gate"
C7221 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 52 | contains "wrong unlock seed"
C7222 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 53 | contains "unsigned unlock draft"
C7223 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 94 | contains "requested more than once"
C7224 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 111 | contains "reserved_before_open"
C7225 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 134 | contains "whole H5 digest differs"
C7226 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 139 | contains "READ_COUNTS.json"
C7227 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 142 | contains "log_row"
C7228 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 49 | contains "order_decision"
C7229 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 53 | contains "gate producer bindings differ"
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
C7248 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 62 | contains "判定核 795 窗"
C7249 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 4 | contains "限开发 06、07 四步"
C7250 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | 10 | contains "共用日志由统筹保管"
C7253 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 34 | contains "positive full readback observed verified"
C7256 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 89 | contains "negative count observed 48 expected 48"
C7257 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\readback_29m.txt | 98 | contains "RESULT: PASS"
C7258 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 57 | contains "call count 48"
C7259 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 130 | contains "Item 2 only, local"
C7260 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\records\scan_29m.txt | 133 | contains "Post-snapshot"
C7276 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\PLAN_29M.md | 12 | contains "两个 rationale"
C7277 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\PLAN_29M.md | 15 | contains "合计 48 项反例"
C7280 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 51 | contains "wrong MTR registration"
C7281 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 151 | contains "score"
C7282 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 61 | contains "certificate index differs"
C7283 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 19 | contains "未做 F3"
C7284 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 39 | contains "cache_sha256"
C7285 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 125 | contains "certificate window support differs"
C7286 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 15 | contains "DIFFERENCES.jsonl"
C7288 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 56 | contains "two independent result directories required"
C7289 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 38 | contains "host 241"
```
