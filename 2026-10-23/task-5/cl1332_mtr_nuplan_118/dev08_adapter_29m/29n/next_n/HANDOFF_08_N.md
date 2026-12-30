# 开发 08　原岗三项出证位置和两条独立衔接 [C7600][C7869][C8150][C8190]
Tier 1 - 把旧观察、手例或超线记录当作放行将误开正式读取。限原统筹本机复核，保留原停点 [C5525][C8100][C8243]。
Action: none
台北 2026-12-29 13:52。第 07 版 research-core、research-analysis 和核对纪律 v4。没有访问实物、签发有效版本、改变判据或改动现场 [C27][C1800][C13][C4038][C5800][C8190][C8212]。

## 0　第零步与范围 [C7800][C7801][C7854][C7855][C7869][C7870][C8150][C8151][C8190][C8191]
各单及相邻回执均核填时后摘要和末行。先前已核状态与两次续令相符。既有脚本没把生产来源充作部署，也没把全账数充作匹配数。旧出具端只写双通过，后端分判，原 B10 超线分支先退，未到 RANK_BOUND。各项正是既报缺口。未见新的反证 [C7802][C7803][C7804][C7805][C7856][C7857][C7871][C7872][C8152][C8153][C8192][C8193][C8107][C8108][C8110][C8111][C8112][C8114][C8120][C8254][C8255]。
本次修订只补拟交计划漏列的 C7600，沿 basis_joint.py 原绑定。原计划和首拒、完整首出、原因、逐行差异、校验均保留。另在 next_n 新建同名计划及逐字相同的检测脚本，满足原程序固定计划名的要求，旧目录不动 [C8055][C8056][C8057][C8194][C8195][C8196][C8197][C8198][C8259][C8260][C8261]。

## 1　给 241 的行政答复与下一步 [C8242][C8141][C6011][C5911]
原岗按三行逐项对照 11 处行政和接口摘录，三项均未取得可直接销缺的成套凭据。241 原候选三处也均未证。只说明已准材料覆盖范围，不判断站点存否。ready_n/index_c125_n.py bf3cc232ad690affa4afcfdfb75050603c4771916a3e75d62e65962249e1eb82 [C7875]，原证 ready_n/records/index_c125_n.txt b0fda77d0581719d5c7a11b8d0c598631e38d7ff2f2d79d90e59ca4083ad4ccd [C7876]。补核 241 已交接版见 [C6142][C6143][C8174][C8175][C8250][C8275][C8276]。
- C1　可复用双账生产发布、同颗作业与检查点选择及 I01 对应。第一缺件是 08 判定原包出具岗和登记保管岗的生效登记、核定入口包及实装对应。先核 registration_sha256 与 PLAN_SHA，再核 SEED、FORMAL 和 CHECKPOINT 与同版部署。06、07 版本及未发模板不填入该位 [C8244][C8247][C8251][C8254][C7808]。
- C2　I01 已分角色核两种索引、缓存、账头及输入回执。第一缺件是正式索引和缓存保管岗的同号受控映射与 CL807 规范序列独立比对。沿 window_set_sha256 的固定源码和规范序列口径，给覆盖、重复、漏窗及不符计数。原窗摘要用途不同，不补算或借用 [C8123][C8245][C8248][C8252][C8255][C8257]。
- C5　可复用 A1 接口和五输入字段定义。第一缺件是 A1 登记与分组岗的同颗非演练登记及装配比对。分别核 scorer、eligibility、windows、matched、scene_manifest 版本，再核登记、装配和唯一计数，同序身份不符数、全窗分组键覆盖差数和不同组数。实名及摘要原值留原域 [C8142][C8246][C8249][C8253][C8256]。
三项可并行出具。只有各自独立核准的行政投影才能交 241 按固定名和外给版本接 ready08.compare_approved。共用日志、移账、最低可用性判定与后续评分不属于本轮。未重跑空位核对 [C8258][C8276][C6011][C8243]。

## 2　新增差异、验收计划和原证 [C8200][C8201]
冻结计划 e2e4643d36ff3a5ca1ee3d39eb9f9f1a30430fdf184951e417af37cc45eaf66b [C8200]，回执 3b021e423a7349413e0e981bde2a78476811c15da34ea2de5c398c12e062e011 [C8201]。本目录 test_issuer_n.py 与原件均为 1f13e7f5ad3ed97d31a545c919cc2f721b5abeccb17f17857c4612a320c9a349 [C8198] [C8054]。被验原件 joint_n/review_issuer_n.py a7a8ff448d2ce3839f9d9f98125f16b7c8bc888c96ce0a11abb7ae674ec77b9a [C8053]，未应用片段 427f8164d92b76559079b7764466d776bed414e8d05e62959cee26c9a1197a77 [C8052]。下列为原计划首次整批，依据和单改字段详见原第 11–15 行。records/test_issuer_n.txt 79402a0fb15767cc18ba3e01af3335a60a96de03428f1715d156b81774ae6767 [C8202] [C8273]。
R1　原门拒超线，候选在原状态不变时核出两种投影。单改 B10 为 pass 或将原退码改零均拒。片段只供核读，不写业务件 [C8050][C8051][C8107][C8109][C8124][C8125][C8266][C8267][C8268][C8269]。
R2　C3 完整手例保留 RANK 通过和 B10 超线。单改种子等 44 例按预期拒。实际最早需要原出具岗同一程序、正式索引、缓存、检查点、规范窗序及原始次序明细和非零有效支持的独立绑定。本次不能补签旧终止步 [C8103][C8115][C8120][C8262][C8269]。
R3　C4 用句一和原查因核 check_preconditions 及 settled。单改审核身份等 12 例拒。首缺是前述同源凭据及对应查因、裁定实际父件与复核。无需等待评分专用件 [C8104][C8114][C8116][C8126][C8263][C8270][C7824]。
R4　S1 可独立核双索引、同序支持、原差异与原 hold，单改索引等 8 例拒。首缺为原装批比较父件及实际差异绑定，不能拿固定坐标例作生产证据 [C8105][C8121][C8127][C8134][C8264][C8271]。
R5　S2 核句二及独立复核、查因、access_gate 和实存处置一致。单改保存结果等 8 例拒。仍需真实比较、独立裁定和处置同版核回。原两句保留，四个正例全为 PC_ONLY，没有授权、签发或执行能力。判定、评分仍分批 [C8106][C8117][C8119][C8128][C7825][C8265][C8272][C8202][C8243]。

## 3　前提和破坏性命令扫描 [C8154][C8155][C8211][C8212]
附本会话原扫描 ready_n/records/scan_c125_n.txt 及 next_n/records/scan_join_res_n.txt，分别为 64 和 157 条工具输入，两段有交集。扫描输出逐项列前提、背景和工具。后段三处词面命中来自规则常量和 SSH 说明，另按原始调用人工补入同期独立三笔命令和行范围。08 没有现场调用、预期本机文件缺失或补取；扫描后写本交接与相邻回执，核对摘要 [C8274][C8236][C8237][C8155][C8212]。
另单现场稿只更正技能绑定。原件、退件和本轮差异均在 [C7918][C7919][C7920][C8173][C8174][C8175][C8180][C8181][C8182][C8183][C8184]。

SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。
SUPERSEDED-OK OWNER_MTR_08_SIGN_29M.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5525][C7600]。
SUPERSEDED-OK owner_primary_29n.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5800][C7600]。
SUPERSEDED-OK GAPS_08.tsv 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5911][C7600]。
SUPERSEDED-OK gate_evidence_mtr.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C2457][C7600]。
SUPERSEDED-OK make_receipts_mtr.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C2458][C7600]。
SUPERSEDED-OK b01_defer_receipt.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C2620][C7600]。
SUPERSEDED-OK HANDOFF_DEV08_PC_29N.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5949][C7600]。
SUPERSEDED-OK C125_REQUEST.tsv 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6011][C7600]。
SUPERSEDED-OK HANDOFF_READY_08.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6142][C7600]。
SUPERSEDED-OK CLAIMS_HANDOFF_READY_08.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6143][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5525 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C7800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AND_DEV08_EXECUTORS_29N.md | 37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6
C7801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt | f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0
C7802 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\step0_dev_n.py | acdb351b2e5bf1ec510150d79b7ab04afc52d080e4e7c6d6c16f420da7cbf55f
C7803 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\step0_dev_n.txt | 146407d811a62c748d3ddb0c7667715934451ec3376b9c0b46c57fdc51439964
C5911 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99
C7804 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\basis_joint.py | 07b6af1cd12b5243e49f31e6a90ec57b472a20e46680648c40add5c04a28fa3d
C7805 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\records\basis_joint.txt | c56ace74947bc7acf4e1a59276fe4a3d20b7a613aa4eb63b32e5be06f1f380c8
C7819 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C7820 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C7824 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\ORDER_08.in.json | 0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c
C7825 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\PACKING_08.in.json | 6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db
C7834 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7
C7837 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_I01_r2.md | 25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77
C7808 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b
C7810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\HANDOFF_ADAPTER_29M.md | 18d487588a7a6b53ca9ad5ceb9e30c7b425cbb8d058a02a330512ef157f5e199
C2457 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C2458 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309
C2620 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4
C7854 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIT_AND_DEV08_ISSUER_29N.md | 2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853
C7855 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt | 4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221
C7856 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\step0_issuer.py | d631e688223333827b73419cb60c69cb2f3cf1263e199aa3068e0122a275c900
C7857 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\records\step0_issuer.txt | 7c5a19b30af0b7f2d93897bd35b3f6f2bca4e3651e1a1ab6a0acab601763a0a8
C7869 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_ORIGIN_AND_SETUP_29N.md | 30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be
C7870 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt | f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df
C7871 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\origin_zero_n.py | 22815be83a976c860567233ed2d6137cd38af0031603126b29bbb80c903f680f
C7872 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\origin_zero_n.txt | 7457b2a32557867e9e886a5d80aad8cd4aa18673f8c2bf6954173a37aefe557f
C5949 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\HANDOFF_DEV08_PC_29N.md | 42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38
C6011 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\C125_REQUEST.tsv | af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba
C7875 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\ready_n\index_c125_n.py | bf3cc232ad690affa4afcfdfb75050603c4771916a3e75d62e65962249e1eb82
C7876 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\ready_n\records\index_c125_n.txt | b0fda77d0581719d5c7a11b8d0c598631e38d7ff2f2d79d90e59ca4083ad4ccd
C7918 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\HANDOFF_FIELD_29N.md | 8dff326c2e7063392436c397f990d6db7e77d486bd9bc82ed298da3307cff04c
C7919 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\CLAIMS_HANDOFF_FIELD_29N.txt | f583b93255f192ff05e6e963ae0c1c01604367ce5ea66ed1bf0ea7760ce44bcf
C7920 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\first_field_29n.txt | 7cd4207f26f19f070ddab52ac5c804d0718305e19d7ecaf500727ea547245a46
C8050 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\source_issuer_n.py | 6f79cccae10db3d6d9ae87429f2d8a8344fed9332faf9dedfbd0b08dc18dc5b7
C8051 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\records\source_issuer_n.txt | b5bc237daf71bd0aafa050ea5d9ec0e0b9afedf2ef02eb35735c2c39c67e5c38
C8052 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\records\issuer_fragment.diff | 427f8164d92b76559079b7764466d776bed414e8d05e62959cee26c9a1197a77
C8053 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | a7a8ff448d2ce3839f9d9f98125f16b7c8bc888c96ce0a11abb7ae674ec77b9a
C8054 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\test_issuer_n.py | 1f13e7f5ad3ed97d31a545c919cc2f721b5abeccb17f17857c4612a320c9a349
C8055 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\PLAN_ISSUER_N.md | 9c3983e0ac149398cd44275401019c34ad1fd5d4e905e7360d30144262bfe0dc
C8056 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\CLAIMS_PLAN_ISSUER_N.txt | 6b59a03642e05917258f00d5579e6d48289084ab1eb6cc5585d973b1e493799c
C8057 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\records\first_issuer_plan_n.txt | f721ad8acbc5d9696e02a4fed458e001bc019d43dd59f48973e238415c0eefef
C8150 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_SIGN_AND_ENGINE_29N.md | 201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52
C8151 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt | 84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9
C8152 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\sign_zero_n.py | 4184b8dbeb44064da38c43c38da786731c38d208cc0c936ab3813317c4759688
C8153 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sign_zero_n.txt | 56e2488bdc5efe16aa02af1a76295891112a88fd5b17f1176744a2c09e174fcb
C8154 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\ready_n\scan_c125_n.py | 24fdae731e286af399b48060d2839f88766896f30a6af3f63c62331e32d5ed6d
C8155 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\ready_n\records\scan_c125_n.txt | 61f8a0ebcf1eda8c7b07db66a2e167b425f7eb5f121e7e6ba8570439bf432f6c
C6142 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\HANDOFF_READY_08.md | 6c6649692f5ec5f573de232d1b836cdf259bd8236e5409cbc8ba40eb77fec91e
C6143 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\CLAIMS_HANDOFF_READY_08.txt | c34f499ee152464c37889e8450898c445cbd79c767a6680fa90a75c7ed8060ee
C8173 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\FIELD_REASON_N.txt | b144c9cf64f9eb3cbd40c003c8f6939c745347876af76ef3049f80fc30b52d82
C8174 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\bind_skills_n.py | 7ac0d86c8bcb5ddbfff8c849234ebd9a5ff5462e5dab16a31eece1dae7b5f073
C8175 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\bind_skills_n.txt | 43b67b8858f678e77c5ef6810a994c4f5ba3b95fe0799e28b2d548bfe868b367
C8180 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\rebind_n.py | f2c6047222b14030ec5cc40493bd6cc263954ee6da9c7093167ad0bcdd0efcc6
C8181 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\rebind_n.txt | be5e906a9cc6af49aeb6ac04ef5f4f5e6bc866ee904a7f4189dee5fbda355405
C8182 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\field_binding.diff | fd9ff6ab6e6e28527b9cfdcbbdcbb8817cc164b755fc8225f2f9737e479005fc
C8183 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_FIELD_29N_r2.md | 4dd2e203c17600ecc65ae5dec92d2d5a422e502913f8f3bdaf552c99e907b949
C8184 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_HANDOFF_FIELD_29N_r2.txt | d085c70f05f54007750a5fac5e56aa342caed0896a202c5da8f8a50c2646b1b1
C8190 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_08_P09_NEXT_29N.md | e0514c4260ee8b36bb33e63d172bc46a84f79bec64a8b999d41c189597fb1ad6
C8191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_08_P09_NEXT_29N.txt | b9d0c19516afbe049f1e4a0f5838b5a4d89de55a5ea3f0df3ecded018544d821
C8192 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\p06_next_zero_29n.py | ba38d9302cc434030afa6f76dfbb34b36b98e6054650641eb2f08d4075e6dbde
C8193 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\p06_next_zero_29n.txt | 0252bf81f81cc1443c4f614e9cf93af1877677a08b34abbe62416ded2a46cbd7
C8194 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\REASON_ISSUER_N.txt | 44c99acf0daf137d54d74d8a25196c677b8516af1ed12cec0018e731a7e4d207
C8195 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\repair_issuer_n.py | 8d5f1df20e8942ab794c36607164aecfae125defe9bbc9c40c4f3b862020a3e1
C8196 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\repair_issuer_n.txt | ffa6b515f5e4bd8081467b8d91b2a22c1b1e1f93294009e562e04a4aec680988
C8197 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\issuer_binding.diff | 820a451254c2b1b098d9e565ce82597169e8d8111cdfdf349dc5ac67cdfc2199
C8198 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\test_issuer_n.py | 1f13e7f5ad3ed97d31a545c919cc2f721b5abeccb17f17857c4612a320c9a349
C8200 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\PLAN_ISSUER_N.md | e2e4643d36ff3a5ca1ee3d39eb9f9f1a30430fdf184951e417af37cc45eaf66b
C8201 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_PLAN_ISSUER_N.txt | 3b021e423a7349413e0e981bde2a78476811c15da34ea2de5c398c12e062e011
C8202 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 79402a0fb15767cc18ba3e01af3335a60a96de03428f1715d156b81774ae6767
C8211 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\scan_join_res_n.py | 3b4e25d246f55f18d3f4850ec9a08cc4084b9ad70abe55206c7ebc0f364149fc
C8212 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\scan_join_res_n.txt | 3c7ea2904adfc1bb3d41277397b9f95e95cda3ab0ab4fbf5a8fa2b9999018484
C8100 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIT_AND_DEV08_ISSUER_29N.md | 6 | contains "另给可审的最小差异与合成正反例"
C8103 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | 4 | contains "同源双回执"
C8104 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | 5 | contains "次序原父件"
C8105 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | 8 | contains "证书与比较父件"
C8106 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | 9 | contains "独立裁定与回执"
C8107 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | 39 | contains "b10['status'] == 'pass'"
C8108 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | 44 | contains "gate='B10', status='pass'"
C8109 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 278 | contains "'over_line' if whole and over"
C8110 | line | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 240 | contains "if rc: raise SystemExit(rc)"
C8111 | line | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 242 | contains "join_full(parent)"
C8112 | line | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 249 | contains "match(z,gate=name,status='pass')"
C8114 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 49 | contains "else settled"
C8115 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 53 | contains "gate producer bindings differ"
C8116 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 58 | contains "if not scoring:"
C8117 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 73 | contains "saved == calculated"
C8119 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 38 | contains "receipt['status'] == 'hold'"
C8120 | line | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 48 | contains "未到 RANK_BOUND"
C8121 | line | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 42 | contains "按原 0.1 和 1 毫米两条线为 hold"
C8123 | line | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_I01_r2.md | 28 | contains "RANK 与清点摘要及支持逐项核回"
C8124 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | 54 | contains "def verify_original_parents_and_evidence_before_projection"
C8125 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | 93 | contains "original_complete=False"
C8126 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | 125 | contains "def order_preview"
C8127 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | 142 | contains "def packing_preview"
C8128 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | 173 | contains "saved disposition"
C8134 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\HANDOFF_ADAPTER_29M.md | 20 | contains "固定坐标手例只检验装批接口"
C8141 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_ORIGIN_AND_SETUP_29N.md | 7 | contains "只报是否已经有和依据"
C8142 | line | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | 18 | contains "从 08 同颗登记和 A1 列表独立核实"
C8236 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\scan_join_res_n.txt | 166 | contains "call count 157"
C8237 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\scan_join_res_n.txt | 534 | contains "request.txt L1-109"
C8242 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_SIGN_AND_ENGINE_29N.md | 10 | contains "三项行政依据"
C8243 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_08_P09_NEXT_29N.md | 5 | contains "原依据、预期、程序及判据不改"
C8244 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | 2 | contains "PLAN_SHA、SEED、FORMAL、CHECKPOINT"
C8245 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | 3 | contains "CL807 window_ordinals"
C8246 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | 6 | contains "scorer、eligibility、windows、matched、scene_manifest"
C8247 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\HANDOFF_READY_08.md | 18 | contains "准备程序版本不能代实装"
C8248 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\HANDOFF_READY_08.md | 19 | contains "原窗文件版本不能代规范比对"
C8249 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\HANDOFF_READY_08.md | 20 | contains "全账计数不能代匹配数"
C8250 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\ready_n\records\index_c125_n.txt | 73 | contains "three request keys observed"
C8251 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\ready_n\records\index_c125_n.txt | 80 | contains "C1 no complete named affirmative"
C8252 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\ready_n\records\index_c125_n.txt | 87 | contains "C2 no complete named affirmative"
C8253 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\ready_n\records\index_c125_n.txt | 94 | contains "C5 no complete named affirmative"
C8254 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\HANDOFF_DEV08_PC_29N.md | 21 | contains "生产发布和检查点选择规则不证明"
C8255 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\HANDOFF_DEV08_PC_29N.md | 22 | contains "没有把原窗摘要指认为 CL807 规范窗序"
C8256 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\HANDOFF_DEV08_PC_29N.md | 34 | contains "五项输入版本"
C8257 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 26 | contains "window_ordinals"
C8258 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\HANDOFF_READY_08.md | 14 | contains "ready08.compare_approved"
C8259 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\repair_issuer_n.txt | 105 | contains "all prior flags observed"
C8260 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\repair_issuer_n.txt | 112 | contains "unchanged tests, conditions and references observed True"
C8261 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\repair_issuer_n.txt | 116 | contains "test exact bytes observed"
C8262 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 48 | contains "C3 positive observed"
C8263 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 49 | contains "C4 positive observed"
C8264 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 50 | contains "S1 positive observed"
C8265 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 51 | contains "S2 positive observed"
C8266 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 55 | contains "old rejects over_line observed True"
C8267 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 57 | contains "RANK independent projection observed True"
C8268 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 58 | contains "B10 independent projection observed True"
C8269 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 103 | contains "passed negative count C3 44"
C8270 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 116 | contains "passed negative count C4 12"
C8271 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 125 | contains "passed negative count S1 8"
C8272 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 134 | contains "passed negative count S2 8"
C8273 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\test_issuer_n.txt | 143 | contains "RESULT: PASS"
C8274 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\ready_n\records\scan_c125_n.txt | 68 | contains "call count 64"
C8275 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\bind_skills_n.txt | 75 | contains "RESULT: PASS"
C8276 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\ready_n\HANDOFF_READY_08.md | 5 | contains "三处固定核准位均空"
```
