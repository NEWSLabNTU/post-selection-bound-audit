# 把关记录：留出H5前提 补充 05 交付（压缩包重转 3 段 dev 录制）

Tier 1 - 判错的代价是 7b 第 9 项按一条没被重现的转换链去绑定；恢复途径是按交付里的原始输出与 243 上留着的 `cl968_rehearsal/` 重核。
Action: none
写于 2026-12-05 19:21，会话「留出线7b」。被审交付 [C01]，回执 [C02]。[N01]

## 核对表

| 项 | 依据 | 结果 [N01] |
|---|---|---|
| 交付摘要与回执 | 本机重算 [C01]；回执末行 [C02] | 相同；PASS [N01] |
| 55 个锚点字段全同 | r12 第 154 行 [C03] | 原始输出与报告一致 [N01] |
| dataset_summary 这 55 条字段全同 | r12 第 155 行 [C04] | 一致 [N01] |
| 字节差只在字典键顺序 | r13 第 73 行 [C05] | 一致；“哈希随机所致”是执行方推断，未核 [N01] |
| P2 入口摘要 | r12 第 40 行 [C06] | 等于补充 01 所引 550cc8e0 [N01] |
| 账本换成空壳 | 驱动第 6 行 [C07]；r12 第 80 行 [C08] | 只换了三个名字，转换本体走入口原代码；产物未登记 [N01] |
| 地图目录时间被改 | r12 第 164 行 [C09]；r14 第 23 行 [C10] | 违反补充 05 第 3 节第 1 条；只改了目录时间，map.gpkg 内容与大小没变（执行方读数，未核）[N01] |
| 账本 4 TB 保留线 | r9 第 50 行 [C11] | 可用空间已低于它；留出转换走不走共用账本，交负责人定 [N01] |

## 结论

- 验收：在这 55 个锚点上，“压缩包解开指定成员 → 在案入口与环境转换”重现了 dev 场景的全部字段值。字节没有重现。[N02]
- 对 7b 的含义：任一次转换给出的字段值相同，所以键顺序不影响留出结果是否有效；它影响的是“同一留出 H5 能否再造出来”。dev 那边已有先例：241 与 243 之间 403 条记录的多段线并列顺序不同，按第二类允许差异处理 [C12]。[N02]
- 下一步：补充 06 用 `PYTHONHASHSEED=0` 并用复制出来的地图跑两遍，看字节能否重现，同时验证复制地图这条路线。结果直接决定第 9 项要不要写入这个环境变量与地图位置。[N02]
- 我的漏写：补充 05 让执行方在共用地图目录上只读使用，却没提醒 SQLite 只读打开也会在目录里建临时文件。这属于“写之前先看清所绑定的路径”的已有规则，TALLY +1。[N02]

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP05.md | 7bc402d7aad18181e405ece59a3c0a8e5b55366815c2d38d8298310e81657784
C02 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\CLAIMS_REPORT_CL968_H5PRE_SUPP05_2.txt | 151 | contains "RESULT: PASS"
C03 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 154 | contains "main comparison: {'DIFFERENT_BYTES_SAME_FIELDS': 55}"
C04 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 155 | contains "dataset_summary entries compared: 55; differing leaves 0 over 0 paths"
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r13_243_console.txt | 73 | contains "order: files affected 55, instances 241"
C06 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 40 | contains "match"
C07 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s05_drive.py | 6 | contains "Only three names in the imported production_entry module are replaced"
C08 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 80 | contains "STUB_NOT_REGISTERED"
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 164 | contains "nuplan-maps-v1.0/us-ma-boston/9.12.1817"
C10 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r14_243_console.txt | 23 | contains "2026-12-05 19:00:14.952853627 +0800"
C11 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r9_243_console.txt | 50 | contains "the production reserve must be exactly decimal 4 TB"
C12 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 153 | contains "403 / 403"
N01 | nocode | 核对表的判读
N02 | nocode | 把关结论与下一步
```
