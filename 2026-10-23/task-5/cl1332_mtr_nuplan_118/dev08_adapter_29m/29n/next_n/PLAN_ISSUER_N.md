# 29N　开发 08 原凭据衔接与出具差异验收计划 [C7854][C7855]
Tier 1 - 把工程核对当成出证会掩盖历史停点。本次限本机行政接口和合成，旧版不改 [C8100][C8101][C8120]。
Action: none
台北 2026-12-29 13:46。第 07 版 research-core、research-analysis 与核对纪律 v4，沿发布表两项版本，原角色原范围 [C13][C27][C1800][C4038][C7800][C7801]。

## 0　第零步与冲突检查 [C7854][C7855]
第二项 2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853 [C7854] 及相邻回执 4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221 [C7855] 的填时后原件、摘要和末行已核。前单第 4 项、两句引用和旧适配原件均沿原资料。旧调用遇非零先退，且出具端只接受双通过。后端独立分判与此不同，正是本单所指缺口。与统筹理由相符。旧科学判据、实退和原审核权限全部保留 [C7856][C7857][C7802][C7803][C7804][C7805][C8050][C8051][C8107][C8108][C8110][C8111][C8112][C8114][C8120][C8122]。

## 1　仅验新接点 [C8102][C8103][C8104][C8105][C8106]
被验 review_issuer_n.py a7a8ff448d2ce3839f9d9f98125f16b7c8bc888c96ce0a11abb7ae674ec77b9a [C8053] 与 records/issuer_fragment.diff 427f8164d92b76559079b7764466d776bed414e8d05e62959cee26c9a1197a77 [C8052]。审核片段只取原第 35–45 行做未应用差异。验证用人工内存对象、虚构角色、回执字段和独立预期。没有写生产件、业务号或变更原入口的能力。测试外给摘要固定本计划及相邻回执后首跑，输出 records/test_issuer_n.txt [C8050][C8051][C8124][C8125][C8132][C8133]。
R1　本目录 test_issuer_n.py 1f13e7f5ad3ed97d31a545c919cc2f721b5abeccb17f17857c4612a320c9a349 [C8054]。原门表达式对同一超线手例拒绝，候选仅在 RANK 完整、次序仍超线、原始明细与 I01 一致时核两项投影。手算原绑定和两种不同状态应逐字段相符。仅将 B10 状态改为 pass 或仅把原步退码改零均拒。同源父件的派生校验随单错更新，独立来源不随之伪造 [C8107][C8108][C8109][C8110][C8113][C8129][C8130][C8131][C8136]。
R2　本目录 test_issuer_n.py 1f13e7f5ad3ed97d31a545c919cc2f721b5abeccb17f17857c4612a320c9a349 [C8054]。生产绑定单独核原两索引摘要、正式账身份、缓存、规范窗序、程序、三项手造动作计数、原工人及控制。完整手例应仅返回 C3 且无执行权，单改种子、拒绝计数、证书基线、任一摘要或 informative 为布尔时拒绝 [C8115][C8124][C8137][C8138][C2457][C2458]。
R3　本目录 test_issuer_n.py 1f13e7f5ad3ed97d31a545c919cc2f721b5abeccb17f17857c4612a320c9a349 [C8054]。次序处置另接原判定入口，四项原因依据与父件、句一、原核方均符才到 C4。只调 check_preconditions 与 settled，无评分专用输入。单改任一来源、规则、审核身份或双精度状态即拒 [C8114][C8116][C8118][C8139][C7824][C7829][C8126]。
R4　本目录 test_issuer_n.py 1f13e7f5ad3ed97d31a545c919cc2f721b5abeccb17f17857c4612a320c9a349 [C8054]。装批独立分支用同双索引、支持同序、历史 hold 路径、差异摘要和首选变化。S1 可先核，不要求处置或判定。单换一索引、顺序、差异或状态须拒。固定坐标手例限衔接 [C8121][C8127][C8134][C8135][C7820]。
R5　本目录 test_issuer_n.py 1f13e7f5ad3ed97d31a545c919cc2f721b5abeccb17f17857c4612a320c9a349 [C8054]。句二、独立审核与查因、原 access_gate 与另存结果须一致且 settled、include，才返回 S2 工程状态。单变查因、裁定或保存结果拒绝。以上均不得授权、签发或执行 [C8117][C8119][C8128][C8140][C7825][C7829]。

## 2　前提与扫描范围 [C1800][C8102]
上述前提均为原普通行政件、接口原文或程序。没有索取原件中引述的实物。手造索引仅含模拟身份，明细只承接不透明字节的摘要。没有重跑原年度交接、旧验收或真实计算。完整底单与破坏性命令扫描随本批交接留存 [C7810][C7811][C7829][C7834][C7835][C7836][C7837][C8051]。

SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。
SUPERSEDED-OK GAPS_08.tsv 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5911][C7600]。
SUPERSEDED-OK gate_evidence_mtr.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C2457][C7600]。
SUPERSEDED-OK make_receipts_mtr.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C2458][C7600]。
SUPERSEDED-OK b01_defer_receipt.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C2620][C7600]。
SUPERSEDED-OK packing_parallel.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C2449][C7600]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AND_DEV08_EXECUTORS_29N.md | 37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6
C7801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt | f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0
C7802 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\step0_dev_n.py | acdb351b2e5bf1ec510150d79b7ab04afc52d080e4e7c6d6c16f420da7cbf55f
C7803 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\step0_dev_n.txt | 146407d811a62c748d3ddb0c7667715934451ec3376b9c0b46c57fdc51439964
C5911 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99
C7804 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\basis_joint.py | 07b6af1cd12b5243e49f31e6a90ec57b472a20e46680648c40add5c04a28fa3d
C7805 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\records\basis_joint.txt | c56ace74947bc7acf4e1a59276fe4a3d20b7a613aa4eb63b32e5be06f1f380c8
C7819 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C7820 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C7821 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed
C7824 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\ORDER_08.in.json | 0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c
C7825 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\PACKING_08.in.json | 6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db
C7834 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7
C7835 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\scope02\REPORT_B01_SCOPE_02.md | 936b5a0db9244843970ca23f538025a00708f5cddefe53200373fa370faaf08e
C7836 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\REPORT_DEV08_PREP.md | b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810
C7837 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_I01_r2.md | 25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77
C7810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\HANDOFF_ADAPTER_29M.md | 18d487588a7a6b53ca9ad5ceb9e30c7b425cbb8d058a02a330512ef157f5e199
C7811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\CLAIMS_HANDOFF_ADAPTER_29M.txt | 066e0d0894f2f936c7b79b688ed4ec8410d9fb7c4a3d3cc9ed90d20f0c201499
C7829 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9
C2457 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C2458 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309
C2620 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4
C2449 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\packing_parallel.py | 88332c005719cd3e54798a69672ac685aa896d0e9d2fa445644b29e56d21dc86
C7854 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIT_AND_DEV08_ISSUER_29N.md | 2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853
C7855 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt | 4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221
C7856 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\step0_issuer.py | d631e688223333827b73419cb60c69cb2f3cf1263e199aa3068e0122a275c900
C7857 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\records\step0_issuer.txt | 7c5a19b30af0b7f2d93897bd35b3f6f2bca4e3651e1a1ab6a0acab601763a0a8
C8050 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\source_issuer_n.py | 6f79cccae10db3d6d9ae87429f2d8a8344fed9332faf9dedfbd0b08dc18dc5b7
C8051 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\records\source_issuer_n.txt | b5bc237daf71bd0aafa050ea5d9ec0e0b9afedf2ef02eb35735c2c39c67e5c38
C8052 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\records\issuer_fragment.diff | 427f8164d92b76559079b7764466d776bed414e8d05e62959cee26c9a1197a77
C8053 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | a7a8ff448d2ce3839f9d9f98125f16b7c8bc888c96ce0a11abb7ae674ec77b9a
C8054 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\test_issuer_n.py | 1f13e7f5ad3ed97d31a545c919cc2f721b5abeccb17f17857c4612a320c9a349
C8100 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIT_AND_DEV08_ISSUER_29N.md | 6 | contains "另给可审的最小差异与合成正反例"
C8101 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_AND_DEV08_EXECUTORS_29N.md | 8 | contains "评分专有件与判定独立"
C8102 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_AND_DEV08_EXECUTORS_29N.md | 4 | contains "任何新增接点先锁摘要和验收计划"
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
C8113 | line | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 292 | contains "RANK_BOUND"
C8114 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 49 | contains "else settled"
C8115 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 53 | contains "gate producer bindings differ"
C8116 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 58 | contains "if not scoring:"
C8117 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 73 | contains "saved == calculated"
C8118 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 29 | contains "cause_resolved"
C8119 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 38 | contains "receipt['status'] == 'hold'"
C8120 | line | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 48 | contains "未到 RANK_BOUND"
C8121 | line | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 42 | contains "按原 0.1 和 1 毫米两条线为 hold"
C8122 | line | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\REPORT_DEV08_PREP.md | 176 | contains "b10['status'] == 'pass'"
C8124 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | 54 | contains "def verify_original_parents_and_evidence_before_projection"
C8125 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | 93 | contains "original_complete=False"
C8126 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | 125 | contains "def order_preview"
C8127 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | 142 | contains "def packing_preview"
C8128 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\review_issuer_n.py | 173 | contains "saved disposition"
C8129 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\test_issuer_n.py | 235 | contains "old rejects over_line"
C8130 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\test_issuer_n.py | 237 | contains "new guard called once without permission"
C8131 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\test_issuer_n.py | 249 | contains "def edit"
C8132 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\test_issuer_n.py | 125 | contains "def make"
C8133 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\joint_n\test_issuer_n.py | 196 | contains "def call"
C8134 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\HANDOFF_ADAPTER_29M.md | 20 | contains "固定坐标手例只检验装批接口"
C8135 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\packing_parallel.py | 53 | contains "top1_flips=flips, actions=count"
C8136 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 284 | contains "return 0 if ok else 3"
C8137 | line | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 114 | contains "worker_rc=[0]*8"
C8138 | line | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 159 | contains "ledgers=TABLE"
C8139 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 33 | contains "owner.get('b10_sha256')"
C8140 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 40 | contains "status='settled'"
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
```
