# 7b 凭据第 9 项（草稿）：留出 H5 构建的机器、位置、写入器与换机处置

Tier 1 - 写错的代价是 7b 批准时按错误的机器或位置核凭据；恢复途径是按本文所列原件重核。本件是 7b 批准材料的草稿，不放行任何留出输入的读取或构建。[N01]
Action: none
写于 2026-12-05 19:53，会话「留出线7b」。凭据清单第 9 项原文 [C01]；管辖条文是登记 11.21 [C02] 与 9.10 [C03]。[N01]

## 1 机器与位置（已定）

| 段 | 机器与位置 | 依据 [N01] |
|---|---|---|
| 场景转换 | 243；数据库来自 `data/raw/nuplan/zips`，解开到 243 上的临时目录；入口 `production_entry.py` 摘要 550cc8e0，`convert_nuplan` 环境 | 负责人 19:17 同意，统筹转告第 1 条 [C04]；入口摘要 [C05]；压缩包内含 dev 全部 1273 个数据库文件，见补充 04 交付 [C06] [N01] |
| 场景传输 | 243 → 241，照 CL133 的方式直接拉，不经 lab drive | 统筹转告第 2 条 [C07] [N01] |
| 写 H5 | 241，写到 /home，不进 /mnt/evo；写入器 base_dataset_provenance_cl133.py，摘要 651d3030；CL133 环境（241 上 28 项与 CL133 记录相符） | 统筹转告第 1、2 条 [C04][C07]；写入器摘要 [C08]；环境比对 [C09] [N01] |
| 前向 | 241，读 /home 上的 H5 | 统筹转告第 1 条 [C04] [N01] |

“整次构建只用一台机器”[C02] 读作写 H5 这一段，场景转换不算在内：这是负责人 19:17 的意见，由统筹转告 [C04]。写 H5 的机器与 dev 相同，都是 241，dev H5 是在 241 上建的 [C10]；所以 11.21 里“若不可用，在新机重建 dev 子集”那一支 [C02] 对写 H5 这一段不触发。dev H5 原在 241 的 /mnt/evo [C10]，留出写到 /home，这是同一台机器上换了目录。[N01]

## 2 dev 子集与字节不一致的处置（预定；场景转换段）

- 子集：补充 05 选的 3 段 dev 录制（序号 33、43、67），共 55 个锚点 [C11][C12]。[N01]
- 判据：场景按字段比较，必须全部相同。这一点在补充 05 已经满足：55/55 字段相同，dataset_summary 也相同 [C12][C13]。[N01]
- 字节不一致的处置：差别只在字典键插入顺序 [C14] 时，记为允许差异，不重建，不改参数。差别出现在任何字段值上时，停下报负责人。这条处置是我拟的，尚待负责人确认。[N02]
- 未定：要不要固定 `PYTHONHASHSEED`、地图用副本还是原地，等补充 06 的结果 [C15]，结果出来后填进这里。[N02]

## 3 第 9 项其余内容（未齐）

- 11.21 要求绑定的四项：录制到锚点的枚举器、时间网格与场景配置、键序列化、独立覆盖比较器，各自的版本与 SHA-256 [C02]。本件还没有绑定，要从 CL965 第 2 阶段与 11.21 引的定义处逐一找到。[N02]
- 输入清单摘要：等 7b 批准后，由封存切分清单的摘要给出，本件不列内容 [C01]。[N02]
- 主机、CPU、操作系统与库版本：在构建时记录 [C02]。场景转换段已有一组读数：Python 3.9.23、numpy 1.23.4 [C16]。[N02]

## 4 打分掩码（统筹转告第 5 条）

- 留出 blind-fit 入口里冻结的打分器 `ego_scorer.py`，在转成布尔之前已经检查前 30 帧必须属于 {0,1}，不满足就报错 [C17][C18]。[N01]
- 留出打分最终调用的是否就是这一份，要在凭据第 3、10、11 项绑定时核对，本件没有核。[N02]

```claims
C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 296 | contains "换机时的 dev 子集及字节不一致处置"
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "整次构建只用一台机器"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 187 | contains "同一份数据只在一台机器上构建"
C04 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_1951.txt | 4 | contains "负责人 19:17 同意"
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 40 | contains "550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae"
C06 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP04.md | 68cd9c7db1335c85b24e16e7dd874902092ca46f5d94b481976fcd778004b5cc
C07 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_1951.txt | 5 | contains "H5 写在 241 的 /home，不进 /mnt/evo"
C08 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 341 | contains "651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP01.md | 54 | contains "CL133 环境"
C10 | line | T5\cl133_dev_to_241_and_783\REPORT_CL133.md | 9 | contains "/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5"
C11 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r11_243_console.txt | 53 | contains "member 1: recording index 33, shard train_vegas_3"
C12 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 154 | contains "main comparison: {'DIFFERENT_BYTES_SAME_FIELDS': 55}"
C13 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 155 | contains "dataset_summary entries compared: 55; differing leaves 0 over 0 paths"
C14 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r13_243_console.txt | 73 | contains "order: files affected 55, instances 241"
C15 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_06_CL968_H5_PRECHECK.md | d3b062fbdd9f4caa982f512d5b4e902210940119b6711ae309655c61a1015079
C16 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP05.md | 7bc402d7aad18181e405ece59a3c0a8e5b55366815c2d38d8298310e81657784
C17 | line | T5\cl449_heldout_blind_fit_entry\code\frozen\scorer\ego_scorer.py | 60 | contains "np.isin(m[:30], [0, 1])"
C18 | sha | T5\cl449_heldout_blind_fit_entry\code\frozen\scorer\ego_scorer.py | 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
N01 | nocode | 已定事项及其依据的记录
N02 | nocode | 未定事项与我拟的处置，待确认
```
