# 7b 凭据第 9 项（草稿第 4 版）：补上 11.21 的四项绑定与删除时点

Tier 1 - 写错的代价是 7b 批准时按错的绑定核凭据；恢复途径是按本文所列原件重核。本件是 7b 批准材料的草稿，不放行任何留出输入。[N01]
Action: none
写于 2026-12-06 00:06，会话「留出线7b」。本件取代第 3 版 [C01]，第 3 版第 1 至 4 节原文照旧有效，这里不重抄；本件改写第 5 节。第 9 项原文 [C02]，11.21 [C03]。[N01]

## 5 四项绑定与删除时点（新定）

- 四项绑定都已由 CL965 第二阶段实现，并在 3 段 dev 录制上走通 [C04][C05]：枚举器、时间网格配置、键序列化、覆盖比较器。版本与完整摘要见绑定清单 [C06]；接口见 [C07]。[N01]
- 正对照：枚举器只从数据库导出 3 段录制、4 个分片的 55 个键，与 dev 锚点清单逐个同序；从 H5 枚举的变体被拒 [C08][C09]。[N01]
- 受保护核对：55 个键、1650 个评分位逐位相符；决策侧只拿到 key 与 qualified 两列，直接打开 H5 被拒 [C10][C11]。[N01]
- 删除时点：同批的独立枚举与场景转换都成功退出之后，由 `readers_done.py` 写出含本批清单摘要的回执 [C12][C13]。删除脚本 `cl965_delete_extracted.py` 只认这份回执，本机演练 16/16 [C14]。真实第一批删除前先 `--check-only` 并报条数 [C15]。[N01]
- 输入清单摘要：仍待 7b 批准后由封存切分清单给出 [C02]。[N02]

SUPERSEDED-OK CRED_7B_ITEM09_MACHINE_BINDING_v3.md 本件即取代它的第 4 版，绑定第 3 版是为了写明取代关系并沿用其第 1 至 4 节
```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | c3015cd09d3fe981f8b9fac7ac7e0892b8a68d93663bc888bac92edb886ee342
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 296 | contains "换机时的 dev 子集及字节不一致处置"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 前须绑定录制到锚点的枚举器"
C04 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md | d2b097ac294cea266d65a52dee5381fd7690fba566c1c77786511f236e07fc29
C05 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
C06 | sha | T5\cl965_heldout7b_apply_entry\exec2\SOURCE_BINDINGS_CL965_STAGE2.txt | f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721
C07 | sha | T5\cl965_heldout7b_apply_entry\exec2\INTERFACE_CL965_STAGE2.md | 39f6155736c2f5dd8ff0ba8e1f24ef344ef52d48d5aac202b728dbf50cbc82bb
C08 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5956_10.4.42.243\stdout.txt | regex keys.: 55, .recordings.: 3, .shards.: 4 | exactly 1
C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5956_10.4.42.243\stdout.txt | regex ordered_equal.: true | exactly 1
C10 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5957_10.4.42.241\stdout.txt | regex mask_bits_checked.: 1650 | exactly 1
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5957_10.4.42.241\stdout.txt | 18 | contains "protected-open-denied"
C12 | line | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md | 10 | contains "删除点在同批 243 场景转换成功结束之后"
C13 | sha | T5\cl965_heldout7b_apply_entry\exec2\readers_done.py | 120f1f6f719a74d2decdf35007f1217eb53031ad3b9ab261863ab592271f1711
C14 | line | T5\cl965_heldout7b_apply_entry\exec2\records\C_run_wsl.txt | 54 | contains "cases 16; CASE PASS 16; CASE FAIL 0"
C15 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2249.txt | 6 | contains "--check-only"
N01 | nocode | 已定事项及其依据
N02 | nocode | 未齐事项
```
