# CL1243 | MTR WOMD 三颗正式拟合件与证书 W2 · 已存记录核对 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 02:13 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 结论 [N01]

已核范围内，06、07、08 三颗均找到正式与单行证书的预测账本读回证据。未找到 MTR WOMD 正式评估的签发及完成回执，未找到由已签评估生成的选择映射、出手门槛、N6 参数或证书收益。表中“未核得”表示无可交付的对应路径、SHA256 或授权号，不排除另有未移交材料 [C01][C02][C03][C04][C06][C08][C09][C12][C13][C14][C15][C16][C17][C18][C21][C27][C29]。

| 种子 | 逐折 S 映射、门槛及 N6 参数 | 产生它们的已签访问 | 证书 W2、逐窗收益及与正式的差 [C04][C05][C06][C08][C29] |
|---|---|---|---|
| 06 | 三项均未核得 | 未核得 | 无可引用的既有数值 [C08][C12][C14] |
| 07 | 三项均未核得 | 未核得 | 无可引用的既有数值 [C04][C12][C15][C16] |
| 08 | 三项均未核得 | 未核得 | 无可引用的既有数值 [C04][C17][C18][C19] |

## 为什么三颗的读回都不能当作 W2 [N01]

- 登记签署 B 第 8 行把研究登记和执行许可分开。附录 W 第 266–267、289、301、321 行要求先正式后证书，正式选择与支持固定，证书不重拟，W2 为 J(N6) 减 J(S(F0))。CL1177 第 2 节是拟放行文字，仍须负责人另签 [C01][C02][C03]。
- CL1137 的 06 是 5,858 个预测分片的接线检查。07、08 当时核到正式头。CL1152 的两侧各两窗、159 主动作与 33 顺序动作为合成核验。paired_mtr.py 第 78–140 行用调用方提供的目标和动作选择，发出侧别、计数和摘要，不能从这种身份回执反推出拟合参数或既有收益 [C04][C05][C06][C07][C08][C09][C25]。
- 已核对本机 K31 读取线的交付及文件名。ARM_GAINS.csv、ENDPOINT_AGGREGATES.json 和 FOLDS_WOMD.csv 的命中位于 CL1027 和 CL1036 的演练目录，未取里面的数。CL1194 r3 签收的是另两家模型的训练表。未把同名演练、训练表或其他数据集当本问题的正式输出 [C10][C11][C22][C28][C29]。

## 已有物证与可核范围 [N01]

各颗单行预测均有 5,858 窗、3,150,786 动作的读回通过行。正式账本来源见三颗主清单。各颗两本清单及证书读回件的路径与 SHA256 逐项列于 RECEIPTS_CL1243.txt。它们是预测文件的身份记录，未申报为评分结果 [C12][C13][C14][C15][C16][C17][C18][C21][C29]。

| 种子 | 正式 / 单行账本落点 | 证书读回及摘要来源 [C21][C29] |
|---|---|---|
| 06 | 241 / 241 | ssh241_s06_join_verify.txt 第 10 行、M0 表 [C12][C14] |
| 07 | 139 / 139 | ssh139_10_waiter_stdout.txt 第 12 行、ssh139_01_m0.txt 第 56、62、64 行 [C15][C16] |
| 08 | 139 / 合并至 139 | ssh139_07_cert08.txt 第 15–16 行、CERT08_M3_01.txt 第 1–6 行，合并回执原件与摘要相符 [C17][C18][C19][C20] |

补充的只读观察。08 的正式和证书两部分登记的历史输入、筛选、检查点、模型源码、配置和运行身份一致。现成证书回执的 64 个抽样序号与正式清单的窗标识、动作数相符，证书批长均为 1。按原分段，序号 0–3644 来自 139，占 41 个样本，3645–5857 来自 133，占 23 个样本 [C19][C20][C21][C23][C24][C26][C28][C29]。

推断。若另议只读比较现成两套预测，可免新增前向，但应先核逐动作身份和实际可读性。后 23 窗还有跨机差异，不能把差值全部归于装批。前 41 窗的主机相同也没有单凭主机名认作同卡同环境。未改用该方案，未打开预测分片作比较，未调用策略参数、未重算收益，也没有从四舍五入数补算差值 [C19][C20][C26][C29][N01]。

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C02 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C03 | sha | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md | 083105e4efa7d1b8d1fa8dffb6ab6456938434a443ad49cda77a799d0750c932
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\STATUS_CL1152.md | 167564a117b183d532cb5ce86f9411cad6dc1d6db2c84f61251aa9169d15506d
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\paired_mtr.py | 89a0ae8501b96d78528e67f6e83860e109e06faf9e2a7574dea748c186cd2f6b
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\records\TEST.txt | bda7f1bf9cf32650b120663c25376bb5eae31b384430306b87eb520c73c6ab5b
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\M6.tsv | 6d62ccdb7c19075e1172ea3cfc951a805ba9afd25c4bc68afeaa1e1d2e271035
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_MTR06_r2.md | 3022eda2bb808d975a5498d8a8ca4f71a272f66099a20195c5b3b37e001ad030
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md | 4362ca9a7fd56a29bdbd0c2530b8118adf6f6aa3825737b6a823aa9d3d3176ed
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\REPORT_CL1027_PC.md | 70967ac04ef2750de9d97f860df5988f6e2d482985778e799f4b806d35a170fc
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\REPORT_CL1036_D.md | cfde9557184d0c2d7a833e546e975a7aea6d4b208ec4f609ac9cf427fd8617e7
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M0_CERTIFICATE_DIGESTS_20261213.tsv | 4cc26e17f05e278cd84d3be5fb837e4b959b975bcdaad06d65dd8ec2a292c4c7
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M0_MTR_NOISE_LEDGERS_20261213_r2.md | 606a2b364d8187cff85e3834f7b7d8f88a23d6d2a2304ded10f0753da5756c71
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_join_verify.txt | 838bdbc52bf3e7b3f491eac382e234f02721475d15430244de8e33a5397f4226
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_10_waiter_stdout.txt | 4ec86844f638ce42155b008f6f3397e90757f95129c58fb65b9d6d9d44a7f225
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\ssh139_01_m0.txt | 974e8e9b779647fe7c8cd1d5bb64cfb13e9a9da03a1365514ee2220700c2374d
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_07_cert08.txt | b58b942ab939c00863fe01ed8567847cb572a543217124a7dfc11ac3c43c670e
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\CERT08_M3_01.txt | 40f44e741e42dc6ed893735495c4f316472528312d5a09a3f8df719fb8800311
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\cert08_m3\READBACK.json | 005ccce3e48b1466210c5e081f9caa979b40e748f0e437d7db3fc0ad0c1d1e83
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\cert08_m3\RUN_IDENTITY.json | 96877d12e9cf8ca5eae8a3af26bea7b6ced18740d8967c2637adaa1ad271716d
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\INPUTS_TRAIN_CL1194_r3.md | fde20764bbc627d63b91b5f3103d26d6399508d6ae219927220ad1e90f174b6a
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\formal_LEDGER_s08.jsonl | 0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55
C24 | sha | T5\cl1242_mtr_womd08_step1_binding\DRAW_CL1240.txt | 99a65749e96c72f07bb013dd5a165f76f937ec2862a0761936a20cba176bdbad
C25 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\PLAN.txt | 321fd3f3984603691afe206503e6ec79a62d7bf65b37cd179d2ce32db0cd6830
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s08_formal__RUN_IDENTITY.json | 4a24b9192c59612ee4cf7cc56785e5f55541ed369bb958694c41ba44c8cc01ce
C27 | sha | T5\cl1152_gate_reader_cl1137_real_inputs_and_dates\GATE_CL1152_READER_CL1137_REAL_INPUTS_AND_DATES.md | 7931cc4774dbaec9883ee19115b847d1ca6104c305f4344ea92f081e8ab83f97
C28 | sha | T5\cl1243_mtr_womd_scoring_artifact_audit\audit43.py | cab2895279ccb8d8c734df576144ad75cf1dbc890edd519deb0be63161367f59
C29 | sha | T5\cl1243_mtr_womd_scoring_artifact_audit\RECEIPTS_CL1243.txt | ca4ea54eb9e430a6b1f3178661f86d47cb7927d294903818f880f839d7da125d
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
