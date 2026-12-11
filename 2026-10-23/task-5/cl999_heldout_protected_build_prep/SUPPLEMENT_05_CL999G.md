# CL999G 补充 05：答复补充 04 第二次停下的五个问题；给演练 A 的只读权限；其余照补充 04 [C02][C03]

Tier 1 - 判错的代价是照错的定义写登记输出；恢复途径：本件仍不读任何标签，只写代码与合成演练，可改可重跑。
Action: run postlabel_analysis.py [C01]
写于 2026-12-08 21:30，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\cl999g\STOP_CL999G_SUPP04_QUESTIONS.md` [C02]。[N01]

## 1 五个问题

1. **演练 A 的读权限：选 (a)。** 给三个开发集账本目录与 r2 交接物目录只读，见 access 块。它们不含标签。不读这几个目录里交接物与账本以外的文件。[N01]
2. **连通块。** Stage 2 给的三个大小 150、92、1 [C04] 加起来是 243，正好是 confirmation 的车日数 [C05]。所以取这个定义：以车辆 ID 与日期为两类节点、每个车日为一条边的二部图，在全部 243 个车日上求连通分量，按大小降序标为块 1、2、3。入口先用封存的车辆 ID 与日期复算，三块大小必须恰为 150、92、1；不符就把这一分层记 NA 并写原因，不另找定义。各块点值只在有效日上算。这是我按大小反推的定义，入口复算相符才用。[N01]
3. **日期是否在 dev 或训练集出现过：选 (a)。** 用 `date_seen_dev` 或 `same_city_date_seen_training` 合成；表注写明训练一侧是同城口径，比 Stage 2 的字面更窄 [C06]。不读新的元数据。[N01]
4. **策略部分：照你的读法。** 对五组封存参照动作按摘要载入冻结的 `report.py`，调用 `policy`、`item9`、`b11` 与 `rswap`；不算阳性对照、B*、P8，在报告里写明原因是留出包没有它们的输入。带照 `report.py` 原样；θ 的带仍按登记第 4.2 节的固定五层 [C07]，两者不混。[N01]
5. **Stage 2 A13 第 4 点：照你的读法。** 只对 θ1–θ4 算，按系统报，另报三系统算术平均，不扩到十二项新增对比 [C04]。[N01]

## 2 你列为可自行定的四项

- 接受：H、W、H^del 照 `report.py` 第 62–64 行与 Stage 2 第 269 行 [C08][C09]；W-N6、W-S 的取法与不可用处置；补充分析 (a) 照 `donor_draw` 写法另用计划的新随机流；补充分析 (c) 的适配层逐窗调用 `cl485_core.Seed.add`。这个适配层的摘要由我在 WALK 里绑定。[N01]

## 3 其余照补充 04

- 先写验收计划，摘要在第一次运行之前记下；再写代码，在 `join_build` 里跑 A、B、C。O18 与 Q9 用你说的派生替身包。不读任何标签。交回后停下。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec2
READ   | pc  | T5\cl949_heldout_v1_1_scripts\exec_r2
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout
READ   | pc  | T5\cl943_keyan2_heldout_v1_1_freeze
READ   | pc  | T5\cl439_heldout_blind_final_fit\out
READ   | pc  | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md
READ   | pc  | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md
READ   | pc  | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md
READ   | pc  | T5\cl489_push59\staging\push59_2026-11-22\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md
READ   | pc  | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
READ   | pc  | T5\cl488_projection_sign_core\IMPLEMENTATION_SPEC_v1.md
READ   | pc  | T5\cl488_projection_sign_core\cl485_core.py
READ   | pc  | T5\cl474_projection_sign_deletion_minade6\code\cl474_core.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\cl162\report.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\cl162\core.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\cl162\__init__.py
READ   | pc  | T5\cl162_policy_pipeline_code\FREEZE_RECORD_v1_1.md
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl999_glue_rehearsal
READ   | 241 | /home/thsxw/cl999_ho7b_decision/code_r3
READ   | 241 | /home/thsxw/cl999_ho7b_decision/code_g1
READ   | 241 | /home/thsxw/cl131/formal_s20261006/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261007/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261008/ledger
READ   | 241 | /home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/input
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/code_g1/inputs
WRITE  | 241 | /home/thsxw/cl999_glue_rehearsal/join_build
```

```claims
C01 | exec | T5\cl965_heldout7b_apply_entry\exec2\postlabel_analysis.py | 37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\STOP_CL999G_SUPP04_QUESTIONS.md | 8ac47d85b89221365dbb369493f2bb3536eab41fa1faa48cb099e209cdb791b9
C03 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999G.md | c4ef3f2bc53083c0ebe622b83dc0cd6364836b8f307f134daea62bdd881f5154
C04 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 241 | contains "按连通块（150、92、1）"
C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 19 | contains "confirmation 有 243 个录制、243 个车日"
C06 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 241 | contains "该日期是否在 dev 或训练集出现过"
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 103 | contains "EXPECTED_CITIES"
C08 | sha | T5\cl162_policy_pipeline_code\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C09 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 269 | contains "H_w = max(0, max_{a∈A_w} D_w(a))"
N01 | nocode | answers to the five stop questions, read grant for rehearsal A, and acceptance of the executor's self-settled items
```
