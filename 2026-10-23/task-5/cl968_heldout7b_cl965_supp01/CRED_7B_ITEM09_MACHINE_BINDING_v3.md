# 7b 凭据第 9 项（草稿第 3 版）：留出 H5 构建的机器、位置、环境、换机子集、字节处置与删除规则

Tier 1 - 写错的代价是 7b 批准时按错误的环境、处置或删除规则核凭据；恢复途径是按本文所列原件重核。本件是 7b 批准材料的草稿，不放行任何留出输入。[N01]
Action: none
写于 2026-12-05 22:39，会话「留出线7b」。本件取代第 2 版 [C01]，第 2 版已交统筹，原文不改。凭据清单第 9 项原文见 [C02]，管辖条文是登记 11.21 [C03] 与 9.10 [C04]。[N01]

## 1 机器与位置（同前两版）

- 场景转换在 243 进行。数据库从 `data/raw/nuplan/zips` 解开；入口 `production_entry.py`，摘要 550cc8e0；环境 `convert_nuplan` [C05][C06]。[N01]
- 场景照 CL133 的方式从 243 直接拉到 241。在 241 用写入器 651d3030 和 CL133 环境写 H5，写到 /home，不进 /mnt/evo；前向也读 241 的 /home [C05][C07][C08]。[N01]
- “整次构建只用一台机器”读作写 H5 这一段，负责人 19:17 同意 [C05]。写 H5 与 dev 同在 241，所以 11.21 的换机一支对这一段不触发 [C03]。[N01]

## 2 场景转换的环境

- 设 `PYTHONHASHSEED=0`，单线程运行，`CUDA_VISIBLE_DEVICES` 置空；地图用复制到运行目录下的副本 [C09][C10]。[N01]
- 依据是补充 06：同一批 55 个锚点转两遍，逐字节相同 [C11]。[N01]

## 3 dev 子集与字节处置

- dev 子集：补充 05 选的 3 段录制，55 个锚点；写 H5 这一段对应 684 条记录 [C12][C13]。[N01]
- 场景段（负责人 20:10 同意 [C14]）：字段值必须全部相同；字节差别只在字典键插入顺序时，记为允许差异；任何字段值不同，停下报负责人。实测 55/55 字段相同 [C15]。[N01]
- H5 段对现行 dev H5（负责人 21:52 同意 [C16]）：
  - 第一类、第二类照 CL133；第三类按以下四条判据，四条同时成立才算：
    1. 不同只出现在最后历史帧无效的槽位；
    2. 最后一帧有效的槽位，对象全部相同；
    3. 两边共有的对象逐行相等；
    4. 其余字段没有差异。
  - 第三类是看到补充 07 的结果之后定的 [C16][C17]。“差异的先后来自场景键序”仍是推断，没有读 dev 场景核对 [C16]。[N01]
- 留出自身的同机重建：同一批场景两遍写出的 0.h5 与 provenance 逐字节相同 [C18][C19]。所以留出 H5 若在标签连接前需要同机整份重建，要求逐字节相同，不同就停下。[N01]

## 4 共用账本、空间与删除

- 不走共用账本，作为写明的例外；同时占用上限约 50 GB；不换盘，留在 243 的 /mnt/disk1；留空间回执，记起止可用空间、临时占用峰值、最终产物字节数 [C20]。[N01]
- 243 上转好的场景保留到 7b 全部结束，不删 [C21]。243 上 `cl968_rehearsal/` 与 241 上 `cl968_h5rehearsal/` 是本项的演练凭据，7b 批准前不删。[N01]
- 只删留出转换自己解开的数据库批次。条件全部写在这里，删除脚本 `cl968_delete_extracted.py` 已在本机合成目录演练，15 个情形全部按预期 [C22][C23][C24]：
  - 前提：该批数据库的全部读取方都已完成；11.21 的枚举器若读数据库，删除排在它之后，具体时点在第 2 阶段定 [C22]。
  - 只按本次解开日志里的确切文件清单逐个删；不对目录整体删除，不用通配符。
  - 每个待删路径先核实在留出转换自己的目录之内，并且是普通文件；任何一条不满足就整批不删。
  - 删除命令里不出现压缩包目录、地图目录和两个演练目录。
  - 开始和结束各记一次压缩包的文件数与大小，两次必须相同。[N01]
- 压缩包第二份：241 与 lab drive 上查到的范围内没有，142、118 没有查 [C25]。按 243 上只有一份对待。[N01]

## 5 第 9 项其余内容（未齐）

- 11.21 要求绑定的四项：枚举器、时间网格与场景配置、键序列化、独立覆盖比较器，各自的版本与 SHA-256 [C03]，还没有绑定。[N02]
- 输入清单摘要：7b 批准后由封存切分清单的摘要给出 [C02]。[N02]

SUPERSEDED-OK CRED_7B_ITEM09_MACHINE_BINDING_v2.md 本件即取代它的第 3 版，绑定第 2 版是为了写明取代关系
```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v2.md | a29d025feb99a5632f553d861b573ec9e58933bc2f82963e6db61fac060e3116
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
C12 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r11_243_console.txt | 53 | contains "member 1: recording index 33, shard train_vegas_3"
C13 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 101 | contains "new_records: 684"
C14 | line | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2010.txt | 4 | contains "同意"
C15 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r16_243_console.txt | 357 | contains "DIFFERENT_BYTES_SAME_FIELDS': 55"
C16 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 4 | contains "第三类允许差异：负责人“同意”"
C17 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 18 | contains "differing_slots_all_invalid_at_last_frame_both 10"
C18 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 165 | contains "BYTES 0.h5: SAME"
C19 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 169 | contains "BYTES provenance.jsonl: SAME"
C20 | line | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2114.txt | 3 | contains "同意"
C21 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 6 | contains "243 上转好的场景留到 7b 全部结束，不删：负责人“同意”"
C22 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 5 | contains "该批数据库的全部读取方都已完成"
C23 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\cl968_delete_extracted.py | 8ca5baa83fa8dd485e5c556b2b733e793d9e5fe25fa16e087e32bac11940928f
C24 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\rehearse_s08_delete_f1.txt | 52 | contains "cases 15; CASE PASS 15; CASE FAIL 0"
C25 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP08.md | 8efe8befa71058812648fed40b94688dbe6d03485220eb2aee1645f86ca07454
N01 | nocode | 已定事项及其依据
N02 | nocode | 未齐事项
```
