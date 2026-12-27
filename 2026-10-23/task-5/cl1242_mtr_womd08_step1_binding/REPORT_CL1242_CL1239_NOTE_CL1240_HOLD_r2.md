# CL1242 | MTR WOMD · CL1239 补记与 CL1240 双卡部署前停报 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 02:13 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

SUPERSEDED-OK ssh_log.py 采用 CL131 记录本次只读检查的原包装器，未换用其他任务的变体 [C27]。

## 负责人订正及 CL1239 补记 [N01]

已核。上次聊天把 position39.py 摘要抄错。以本机文件、回执 C26 和交付索引三处相同的值为准。原代码、回执和索引均未改动 [C21][C22][C23][C28][C29]。

```text
D:\Codex\2026-10-23\task-5\cl1239_mtr_position_length_241\position39.py  674aa740f951f47a0c95f952d099418d863bd74a352154b3f49d9f56d5923937 [C21]
```

1. 已核。批长 1 对应证书路径的单行装批。CL1239 三窗中，六个保留模态前 30 帧坐标相对正式批的最大绝对差为 23.538664 mm，见 06 的 1162 窗。两种装批数值上不等价。这个数是同一诊断中单行与正式摆放的比较，没有用另一套账本打分 [C19][C20][C21][C24]。
2. 已核。08 正式清单源于 139。241 GPU1 的零幅 N2 两段按相同装批重建，750 和 608 窗的正式分片逐位相同。就受检范围而言，同形状跨机可复现，换形状同机即变。仍有未变化的格，不能外推到别的设备。机制解释限于“对计算形状与行号敏感，具体算子未定位” [C03][C04][C14][C17][C18][C19][C20][C25][C26][N01]。

## CL1240 第一步的结果 [N01]

已核。按负责人批准的 r2 一次抽定。Python 3.9.13，种子 2026121508，按清单原序分组、无放回，保留原样本。单行调用只含 S0 和替换。全体权重为各组总体数除以 5,858 再除以组内样本数，低层内部以 2,918 为分母。清单保留每窗原始序号、两级权重、分片及检查点摘要；可交付的抽样表给出精确分数与抽取顺序 [C01][C02][C03][C04][C05][C07][C08][C09][C29]。

| L | 总体 | 抽取 | 本机匹配 | 本机缺对照 | 拟单行调用 [C08][C29] |
|---|---:|---:|---:|---:|---:|
| 0 | 2611 | 8 | 1 | 7 | 8 [C08][C29] |
| 1–3 | 307 | 24 | 5 | 19 | 1605 [C08][C29] |
| 至少 4 | 2940 | 32 | 6 | 26 | 27591 [C08][C29] |
| 合计 | 5858 | 64 | 12 | 52 | 29204 [C08][C29] |

已核，台北 2026-12-15 02:07:52 至 02:07:57，241 只读核查回执 #9125，退出 0 表示清点成功，结论 HOLD_PREDEPLOY。清单、08 轮末检查点、配置、程序摘要已对，64 窗均已核历史输入摘要、窗口身份、由输入枚举的键数与正式行数。对 12 窗另核了实际动作键及顺序、零幅分片和原正式分片摘要。其余 52 窗不能由键数相同推定实际键相同 [C03][C04][C09][C10][C11][C12][C13][C14][C28][C29]。

- 已核。241 既有 32 窗参考分片没有补足缺项。此次 12 窗均来自 4500 起的两段 N2，可绑定的调用为 4,228，缺对应原件的为 24,976。没有在 139 复查现场，也没有据此认定原件丢失。逐窗状态见 BINDING_CL1240_STEP1.txt [C09][C10][C12][C16][C17][C18][C29]。
- 已核。08 既有检查目录中，正式装批回执对应 GPU1。GPU0 无本颗匹配回执。两卡在该范围内均未见单行回执。host_check.py 第 84–93 行按卡、装批和检查点核身份。此处不把其他种子或另一张卡的凭据当成当前卡的，也不以此自动增设实验 [C01][C10][C12][C13][C15][C29]。
- 已停。任一所抽窗或任一卡未能绑定即停报。未换窗，未先跑子集，未搬片、未在服务器部署、未额外前向、未拟合或评分，双卡 90 分钟预算未启用。仅完成准入前置盘点，未声称完整部署验收。恢复原方案要补齐同批对照和缺卡凭据，再按逐机规则核实 [C01][C06][C10][C11][C12][C29][N01]。

## 结论边界 [N01]

两侧仅为不同摆放，后续只报逐动作差。选择、出手、N6 修正翻转均不可判定。上界口径为同权的 D(S) + D(N6)，此处无可报数值。08 两段 1,358 窗不并入，主比较暂不作论文或台账结论。候选预检不改变原有 R 判定 [C01][C17][C18][N01]。

```claims
C01 | sha | T5\cl1240_mtr_batch_bound_plan\PLAN_CL1240_MTR_WOMD08_BATCH_IMPACT_r2.md | eb4365a1b7fd03437dfc6fd2e20fc1027f9ee624c7ba4108a964872bb7e44c5b
C02 | sha | T5\cl1240_mtr_batch_bound_plan\CLAIMS_PLAN_CL1240_MTR_WOMD08_BATCH_IMPACT_r2.txt | 779fa4ed64fc7338b3575e1bd525e0c4c09b6135d5ba898c312842388566efea
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\formal_LEDGER_s08.jsonl | 0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55
C05 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\editor.py | 048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259
C06 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C07 | sha | T5\cl1242_mtr_womd08_step1_binding\sample42.py | b549b730ffc09a0ae2b48da1b18884833e2049389e60ad24a83257e4a835ded1
C08 | sha | T5\cl1242_mtr_womd08_step1_binding\DRAW_CL1240.txt | 99a65749e96c72f07bb013dd5a165f76f937ec2862a0761936a20cba176bdbad
C09 | sha | T5\cl1242_mtr_womd08_step1_binding\BIND_TARGETS_64.json | 69c3dddd0ae45c5b7da5d7afa754b34a8daf8ebbe36335d54e56d78bb88332d7
C10 | sha | T5\cl1242_mtr_womd08_step1_binding\inventory42.sh | a3cdb87c3b942681a56ba1eb02a7bd151240f9a18fe014dc28af86e73fc4d6ed
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9125_10.4.42.241\meta.json | e7b5febcab942fe7829870cd4819a6eea077b86fb0c36f58fc6ae075657e1e94
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9125_10.4.42.241\stdout.txt | da4fba0684a9c2f029c23f5b8a0ab476493ef6bd582665cc5fa25bf7e0720269
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\host_check.py | e27598899d7e9e31d42b7c690485fed6c9087336f12ea15bd321e5823c2b691e
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12
C15 | sha | T5\cl1200_ruling_mtr_womd_241_gpu0_no_s08_rows\RULING_CL1200_MTR_WOMD_241_GPU0_NO_S08_ROWS.md | ceff9d0ca72e628f96662855334314660de8820055fb549d2bc36c0b29ba8575
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\RECORD_CL1163_S08_PACKAGE_ON_241_PREFLIGHT_PASS_20261214.md | 560f2a47cb99b68af306c6fdcdea357cb92e08ce3dbbad833d926bfe14de5876
C17 | sha | T5\cl1234_mtr08_r_diagnostics\SEG_VERIFIED_s08_4500_5250.json | f03ce24f550e395818f1f9453b4b8680a7b7ef15d0727fa7d31d86062f5dbe1e
C18 | sha | T5\cl1234_mtr08_r_diagnostics\SEG_VERIFIED_s08_5250_5858.json | 9b30dd5de7e735f2bb8d2b468e2483f4f57d790a125ccf80f6b0b80e925e17f3
C19 | sha | T5\cl1239_mtr_position_length_241\CELLS_CL1239.txt | 9fbabc4f239651a30cda33a45f9f975413d302aeee121d532ea6a1273ec42510
C20 | sha | T5\cl1239_mtr_position_length_241\REPORT_CL1239_POSITION_LENGTH.md | ac5db3ad6c49aa1c133460cfdd436bddd3334619f81651f893d9ec66ee103c7c
C21 | sha | T5\cl1239_mtr_position_length_241\position39.py | 674aa740f951f47a0c95f952d099418d863bd74a352154b3f49d9f56d5923937
C22 | sha | T5\cl1239_mtr_position_length_241\CLAIMS_REPORT_CL1239_POSITION_LENGTH.txt | 7c7cfb39961f157a305361e190ded7c8c6b631231a47e214e2c5b927e7a2e183
C23 | sha | T5\cl1239_mtr_position_length_241\INDEX_CL1237R2_1239_1241_20261215.txt | 5e6d349468c0dbd3355f8cf504b3dfb39800572ec7a4655a5c10b0f1d1cea38a
C24 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s08_formal__HEADER.json | d02f57099d30aa57d5f7d9c672601778e8837b43fb86c34cd7387b6db5d11ee8
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s08_formal__RUN_IDENTITY.json | 4a24b9192c59612ee4cf7cc56785e5f55541ed369bb958694c41ba44c8cc01ce
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C28 | sha | T5\cl1242_mtr_womd08_step1_binding\audit42.py | 1f525eb447fe699060a32459b0ab27be3f8217a93f64a00c56accc316cc17bae
C29 | sha | T5\cl1242_mtr_womd08_step1_binding\BINDING_CL1240_STEP1.txt | 1bc1f9c473c58ae0525656a96cbdcd86168615ce5d472f4bdb07b02162d8a5f4
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
