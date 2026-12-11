# CL211：按补充说明 01 重测单分片，并在通过后全量处理（只处理数据，不训练）

执行方：Claude Code（做过 CL206、CL208 的同一会话）。审查方派发，2026-11-15。

## 依据（开工先核 SHA）

- 冻结版登记稿 `T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313。
- **补充说明 01** `T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md` 735c1fd06deb0c280341adcc107d0575034612b3c2362c182e1582264d767a35（以它为准）。
- 裁定 `RULINGS_2026-11-15_1310_target_branch.md` 36304273e8c8dc953abfa6e445037914f3f6dd327926bd6684bea2f58b582208；跳过规则裁定 `RULINGS_2026-11-15_1220_delete_copy_and_skip_rule.md` e7ff36fedb14d5db0764d892a67cd3afcd350008105e4fb5157887a94a7fea90。
- CL206、CL208 的脚本与报告（CL208 报告 25321e819537fae3ff96ca879bb7188e867ecc9b40b087673b7f8fa55f21a574）。

## 改动（只有这两处，其余照 CL206/CL208 的脚本）

1. 训练用转换：转换后、写盘前从场景元数据里去掉 `tracks_to_predict` 键（只去这一个键）。先在报告里写清：原生 `base_dataset.py` 里 `ret['tracks_to_predict']` 从哪个字段读来（文件与行号），并说明去掉该键后第 324 行的条件为真、会调用 `trajectory_filter`。如果读取来源不是场景元数据里的这个键，停下报告，不自行换别的做法。
2. 转换与写出两个进程都在解释器启动前设 `PYTHONHASHSEED=0`，在报告里给出实际生效的证据（进程环境或启动脚本原文）。

## 第一步：确定性与实测（分片 00008）

- 同一设置下独立处理两次，输出到两个新目录（例如 `/mnt/evo/thsxw/womd_train/repilot_a/` 与 `repilot_b/`）。比较：转换场景逐文件逐字节；`0.h5` 逐字节；`file_list.pkl` 统一路径前缀后逐字节。任一不一致即停，并做与 CL208 同类的只读定位。
- 确认目标确实走了 `trajectory_filter` 分支（例如在写出时记录分支命中计数，或核对样本目标 ID 与 `trajectory_filter` 的返回一致）；报告目标的类型构成。
- 报告：场景数、跳过数（按类别；只接受两类已知异常，其他即停）、样本数、每场景样本数、每样本字节、各步用时；外推 100 个分片的样本数、缓存与转换后场景的总字节、处理时间、每个 epoch 的步数（批大小 128），以及按 CL129 每步约 0.39 s 估计的每颗种子训练时长（标明是估计）。
- 空间：外推总量 + 临时余量 ≤ `/mnt/evo` 剩余 − 100 GB 才可进入第二步；否则停下报告差额。

## 第二步：全量处理（第一步全部通过才做）

照 CL208 的第 1–6 条与约束执行，只把设置换成补充说明 01 的设置、输出改到 `/mnt/evo/thsxw/womd_train/cache_v2/` 与 `converted_v2/`。分片 00008 用第一步 `repilot_a` 的设置重新生成，其产物须与 `repilot_a` 逐字节一致（`file_list.pkl` 统一路径前缀后）。旧的 `cache_v1/`、`converted_v1/`、pilot 与 repilot 目录都不删。

## 约束

不训练、不用 GPU（原生代码要求时照 11-14 规则）、不读评估分片；不用 sudo、不动他人进程；交付只含聚合数字。

## 交付

`T5\cl211_womd_train_repilot\REPORT_CL211.md`：两步的全部核对与数字、分支证据、配置差异表、样本身份清单 SHA、每分片汇总表、用时、`df`。第一步通过后先在回复里报一次第一步的数字（场景、样本、每场景样本、外推总字节、剩余空间、估计训练时长），再继续第二步。
