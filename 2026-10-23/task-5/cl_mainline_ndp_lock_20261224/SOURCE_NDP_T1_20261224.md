# NDPNet WOMD 首读：来源启用记录（交负责人签）

Tier 3 - 若有错，首读会绑在错的来源上，读过不能重读；签字之前可以改正 [N01]。
Action: none

写于 2026-12-24 13:44，主线总表（二）（Claude 对话）。本记录填时后的摘要，填进放行件的 source 一格 [C01]。**它不是首读批示。** 程序只核这一格是 64 位摘要，不核内容；内容以本记录为准 [C02][N02]。

## 一　首读用的来源

| 来源 | 钉在哪里 |
|---|---|
| 三颗 20261006、20261007、20261008 在 243 上生成的正式账本，经导出落在 241；每颗的原账、适配器、检查点、生成回执的摘要写在数值来源记录里 | 数值来源记录 72a19d10…，全长见 [C03] |
| 固定输出的范围记录 | 8750f707…，全长见 [C04] |
| 读本包与工具包 kit05 | 4ec1182a…、ad788ba1…，全长见 [C05] |
| 训练集校准表三颗（出自 118），已落在 241 | 统筹 12 月 14 日的裁定收下并准予绑定 [C06] |
| 合同 R3（冻结） | e5b17e97…，全长见 [C07] |
| 终点误差登记页（负责人 12 月 23 日已签）；签字记录 | 69467957…、082df4f1…，全长见 [C08][C09] |
| S5 正控的投影回执 | 25ddde0a…，全长见 [C10]；其中两个摘要见 [C11] |
| 数值清单 | aad37f41…，见数值清单复核记录 [N02] |

## 二　启用的条件

1. 负责人签本记录、固定决定记录、数值清单复核记录三件 [N02]。
2. **S5 正控照登记口径没有通过**：纵向锚各格都恢复，横向锚没过。判读写在同目录的内部判读件里 [N02]。合同要求首读之前正控获批 [C12]。所以本记录要生效，负责人的首读批示里须写明对这一处给一次限定例外；批示里没有这一句，本记录不构成启用 [N02]。
3. 首读批示、起止时间、最晚起跑时间仍由负责人另批 [C13]。

## 三　请负责人签的

回“签署 NDPNet 首读来源启用记录”即可。签后本记录不改；要改，另出更正件再签 [N02]。

```claims
C01 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 55 | contains "T1 所用来源的记录摘要"
C02 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 71 | contains "EXTERNAL = ('source', 'clearance', 'positive_control', 'fixed_decision_sha256', 'inventory_review_sha256')"
C03 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\records\numeric_sources_ndp_r2.json | 72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef
C04 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\records\fixed_output_scope.json | 8750f7071b1dbddc299d616dc475901a30ff98cfe430d8df93f3596652b6a76b
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 6 | contains "FILES_JSON 4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952 ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6"
C06 | line | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md | 55 | contains "三张 NDPNet 表可以绑定"
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C08 | sha | T5\cl1339_ndp_womd_fde_registration\REGISTRATION_SUPPLEMENT_NDPNET_WOMD_FDE_20261223.md | 69467957e9a2f6f94063384e8cbda8bc203d3ee906207cff0cbde4263a3c71c4
C09 | sha | T5\cl1340_signatures_womd_pages\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md | 082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b
C10 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\restricted_pc\S5_PROJECTION.json | 25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471
C11 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 1 | contains "closed 736dfa05751b06dec976f6c88384154369c749bed7c64fab1853f517a23b19e2 restricted ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 76 | contains "require the positive control approved for that access stage"
C13 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 59 | contains "负责人首读批示的摘要"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断与安排
```
