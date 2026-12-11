# 把关记录：留出H5前提 补充 06 交付（固定哈希种子与地图副本，两遍重转）

Tier 1 - 判错的代价是 7b 第 9 项写进一个再造不出同一份场景的环境；恢复途径是按交付里的原始输出与 243 上留着的 `cl968_rehearsal/` 重核。
Action: none
写于 2026-12-05 20:18，会话「留出线7b」。被审交付 [C01]，回执 [C02]。[N01]

## 核对表

| 项 | 依据 | 结果 [N01] |
|---|---|---|
| 交付摘要与回执 | 本机重算 [C01]；回执末行 [C02] | 相同；PASS [N01] |
| A 对 B 逐字节 | r16 第 291 行 [C03] | 55 个全部 SAME [N01] |
| A 对 B 的 dataset_summary | r16 第 292 行 [C04] | 差异 0 [N01] |
| A 对 dev 场景 | r16 第 357 行 [C05] | 55 个字节不同、字段相同 [N01] |
| A 对补充 05 产物 | r16 第 423 行 [C06] | 55 个字节不同、字段相同 [N01] |
| 两遍都设了种子 0 | r16 第 62 行的命令行 [C07] | 命令行里有 PYTHONHASHSEED=0 [N01] |
| 地图来自副本 | r16 第 148 行 [C08] | map_root 在 `cl968_rehearsal/maps/` 之下 [N01] |

## 结论

- 验收。在这 55 个锚点上，设 `PYTHONHASHSEED=0` 并使用地图副本后，同一条链转两遍逐字节相同；字段与现存 dev 场景全部相同 [C03][C05]。[N02]
- 对第 9 项的影响：
  - 留出转换写入 `PYTHONHASHSEED=0`，地图用运行目录下的副本，这样留出场景可以逐字节再造。
  - 和 dev 场景只能逐字段比。负责人 20:10 已同意，键顺序的字节差记为允许差异 [C09]。
  - “10-23 的 dev 转换没用种子 0”是执行方的推断，未核；第 9 项不依赖这一条。[N02]
- 补充 07 的输入 `out_h0_a/` 由本件产出，可以发补充 07。[N02]

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP06.md | ca0412e990d20057914e927e618bd99d56a70f065e3dd2ea2d88954a31070dc4
C02 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\CLAIMS_REPORT_CL968_H5PRE_SUPP06_2.txt | 123 | contains "RESULT: PASS"
C03 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 291 | contains "main comparison: {'SAME': 55}"
C04 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 292 | contains "differing leaves 0 over 0 paths"
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 357 | contains "DIFFERENT_BYTES_SAME_FIELDS': 55"
C06 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 423 | contains "DIFFERENT_BYTES_SAME_FIELDS': 55"
C07 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 62 | contains "PYTHONHASHSEED=0"
C08 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 148 | contains "cl968_rehearsal/maps/nuplan-maps-v1.0"
C09 | line | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2010.txt | 4 | contains "同意"
N01 | nocode | 核对表的判读
N02 | nocode | 把关结论
```
