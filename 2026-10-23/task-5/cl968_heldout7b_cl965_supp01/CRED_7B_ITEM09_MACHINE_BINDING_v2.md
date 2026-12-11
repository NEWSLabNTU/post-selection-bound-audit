# 7b 凭据第 9 项（草稿第 2 版）：留出 H5 构建的机器、位置、环境、换机子集与字节处置

Tier 1 - 写错的代价是 7b 批准时按错误的环境或处置核凭据；恢复途径是按本文所列原件重核。本件是 7b 批准材料的草稿，不放行任何留出输入。[N01]
Action: none
写于 2026-12-05 21:17，会话「留出线7b」。本件取代第 1 版 [C01]：第 1 版已交统筹阅读，原文不改。凭据清单第 9 项原文见 [C02]，管辖条文是登记 11.21 [C03] 与 9.10 [C04]。[N01]

## 1 机器与位置（同第 1 版）

- 场景转换在 243 进行。数据库从 `data/raw/nuplan/zips` 解开，入口 `production_entry.py`，摘要 550cc8e0，环境 `convert_nuplan` [C05][C06]。[N01]
- 场景照 CL133 的方式从 243 直接拉到 241；在 241 用写入器 651d3030 和 CL133 环境写 H5，写到 /home，不进 /mnt/evo；前向也读 241 的 /home [C05][C07][C08]。[N01]
- “整次构建只用一台机器”读作写 H5 这一段，这是负责人 19:17 同意的，由统筹转告 [C05]。写 H5 与 dev 同在 241，所以 11.21 的换机一支对这一段不触发 [C03]。[N01]

## 2 场景转换的环境（新定）

- 设 `PYTHONHASHSEED=0`；地图用复制到运行目录下的副本，不原地读共用地图 [C09][C10]。依据是补充 06：同一批 55 个锚点转两遍，逐字节相同 [C11]。[N01]
- 补充 06 运行时的环境另有：单线程（`OMP_NUM_THREADS=1` 等）、`CUDA_VISIBLE_DEVICES` 置空，留出转换照用 [C09]。运行时版本为 Python 3.9.23、numpy 1.23.4 [C12]。[N01]

## 3 换机时的 dev 子集与字节不一致的处置

- dev 子集：补充 05 选的 3 段录制，55 个锚点；H5 段是这 55 个锚点的 684 条记录 [C13][C14]。[N01]
- 场景段的处置（负责人 20:10 同意 [C15]）：字段值必须全部相同；字节差别只在字典键插入顺序时，记为允许差异；任何字段值不同，停下报负责人。结果：55/55 字段相同 [C16]。[N01]
- H5 段的处置：与现行 dev H5 比，684/684 对上，第一类、第二类允许差异 0 处；另有 10 条记录的差异出现在最后历史帧无效的并列槽位上 [C14][C17][C18]。我拟定的第三类允许差异见把关记录 [C19]，待负责人定。[N02]
- 留出自身的再造：在固定种子下，同机重建应逐字节相同；不同就停下报告。这条是我拟的 [N02]。

## 4 共用账本与空间（负责人 21:14 同意 [C20]）

- 留出转换作为写明的例外，不走共用账本；转换本体走入口原代码。数据库按批解开，同时占用上限约 50 GB；不换盘，留在 243 的 /mnt/disk1 [C20]。[N01]
- 留空间回执：起止可用空间、临时占用峰值、最终产物字节数，写回本项。[N02]
- 删除的范围：只删留出转换自己解开的数据库批次，而且要在该批场景核对摘要之后才删。负责人要求删除前先确认这些数据有没有任务要再用 [C20]。我的确认：解开的数据库是压缩包成员的副本，压缩包留着；这些副本由留出转换自建在自己的目录里，别的任务不读。11.21 规定标签连接前出故障要在同机整份重建 [C03]，到时从压缩包重新解开即可，所以删掉不影响以后再用。[N02]
- 不删的：243 上的 `cl968_rehearsal/` 与 241 上的 `cl968_h5rehearsal/` 都是本项的演练凭据，7b 批准前不删。[N02]

## 5 第 9 项其余内容（未齐）

- 11.21 规定要绑定的四项：枚举器、时间网格与场景配置、键序列化、独立覆盖比较器，都要版本与 SHA-256 [C03]，目前还没有绑定。[N02]
- 输入清单摘要：等 7b 批准后，由封存切分清单的摘要给出 [C02]。[N02]

SUPERSEDED-OK CRED_7B_ITEM09_MACHINE_BINDING.md 本件即取代它的第 2 版，绑定第 1 版是为了写明取代关系
```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING.md | 5888ed279b00914e42a66a34570bd41849557a140b67475e8075be4e1369f7ac
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 296 | contains "换机时的 dev 子集及字节不一致处置"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "整次构建只用一台机器"
C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 187 | contains "同一份数据只在一台机器上构建"
C05 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_1951.txt | 4 | contains "负责人 19:17 同意"
C06 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r12_243_console.txt | 40 | contains "550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae"
C07 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_1951.txt | 5 | contains "H5 写在 241 的 /home，不进 /mnt/evo"
C08 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 341 | contains "651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 62 | contains "PYTHONHASHSEED=0 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1"
C10 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 148 | contains "cl968_rehearsal/maps/nuplan-maps-v1.0"
C11 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 291 | contains "main comparison: {'SAME': 55}"
C12 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP05.md | 7bc402d7aad18181e405ece59a3c0a8e5b55366815c2d38d8298310e81657784
C13 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r11_243_console.txt | 53 | contains "member 1: recording index 33, shard train_vegas_3"
C14 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 101 | contains "new_records: 684"
C15 | line | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2010.txt | 4 | contains "同意"
C16 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 357 | contains "DIFFERENT_BYTES_SAME_FIELDS': 55"
C17 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 117 | contains "unclassified_records: 10"
C18 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 18 | contains "differing_slots_all_invalid_at_last_frame_both 10"
C19 | line | T5\cl968_heldout7b_cl965_supp01\GATE_CL968_SUPP07.md | 1 | contains "补充 07 交付"
C20 | line | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2114.txt | 3 | contains "删除之前请先确认这些数据是否有任务再用"
N01 | nocode | 已定事项及其依据
N02 | nocode | 我拟的处置与未齐事项，待确认
```
