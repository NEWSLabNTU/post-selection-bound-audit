# 把关记录：留出H5前提 补充 08 交付（同机再写 H5、删除脚本演练、压缩包第二份）

Tier 1 - 判错的代价是 7b 第 9 项“同机重建”一句或删除步骤用错了依据；恢复途径是按交付原始输出与 241 上留着的目录重核。
Action: none
写于 2026-12-05 22:39，会话「留出线7b」。被审交付 [C01]，回执 [C02]。[N01]

| 项 | 依据 | 结果 [N01] |
|---|---|---|
| 交付摘要与回执 | 本机重算 [C01]；回执 [C02] | 相同；PASS [N01] |
| 0.h5 两份逐字节 | r24 第 165 行 [C03] | 相同，468014321 字节 [N01] |
| provenance.jsonl 两份逐字节 | r24 第 169 行 [C04] | 相同 [N01] |
| 删除脚本演练 | 演练记录第 52 行 [C05]；脚本摘要 [C06] | 15 个情形全部按预期；只在本机演练 [N01] |
| 压缩包第二份 | 报告第 72、74 行 [C07][C08] | 241 与 lab drive 查到的范围内没有；142、118 没查，因为包装器只接受 241 与 243 [N01] |

结论：
- 验收通过。
- 第 9 项“同机重建逐字节相同”一句，在写 H5 这一段已有依据：同一批场景两遍写出的 0.h5 与 provenance 逐字节相同。回执类文件只差路径、进程号与用时，不算数据。
- 压缩包第二份：142、118 的空缺不追，查不到就按“只有 243 一份”处理。删除步骤本来就不碰压缩包，开始和结束各核一次压缩包。[N02]

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP08.md | 8efe8befa71058812648fed40b94688dbe6d03485220eb2aee1645f86ca07454
C02 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\CLAIMS_REPORT_CL968_H5PRE_SUPP08_2.txt | 129 | contains "RESULT: PASS"
C03 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 165 | contains "BYTES 0.h5: SAME; size 468014321 / 468014321"
C04 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 169 | contains "BYTES provenance.jsonl: SAME"
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_delete_f1.txt | 52 | contains "cases 15; CASE PASS 15; CASE FAIL 0"
C06 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\cl968_delete_extracted.py | 8ca5baa83fa8dd485e5c556b2b733e793d9e5fe25fa16e087e32bac11940928f
C07 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP08.md | 72 | contains "labdrive_home"
C08 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP08.md | 74 | contains "包装器不接受这两个地址"
N01 | nocode | 核对表的判读
N02 | nocode | 把关结论
```
