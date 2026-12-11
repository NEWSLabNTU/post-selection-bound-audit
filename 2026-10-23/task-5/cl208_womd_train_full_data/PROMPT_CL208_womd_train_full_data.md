# CL208：WOMD 训练数据全量处理（100 个分片；只处理数据，不训练）

执行方：Claude Code（做过 CL206 的同一会话）。审查方派发，2026-11-15。**须在 CL207 删除完成、`/mnt/evo` 剩余 ≥ 外推总量 + 100 GB 后才开始。**

## 依据（开工先核 SHA）

- CL206 报告 `T5\cl206_womd_train_pilot\REPORT_CL206.md`（c62145d2e33775acae87cfa26a855638f627cea23fc8a4ea0862b170368d56a7）及其脚本与清单（`SHA256SUMS_CL206.txt`）：转换、写出、读取核对一律用 CL206 的同一套脚本与配置，只改分片列表与输出根目录。
- 裁定：`T5\cl205_womd_training_registration\RULINGS_2026-11-15_1220_delete_copy_and_skip_rule.md`（e7ff36fedb14d5db0764d892a67cd3afcd350008105e4fb5157887a94a7fea90）；`T5\cl202_womd_train_shards\RULINGS_2026-11-15_1111_window_rule_and_disk.md`（22eaf3f11f7143794c6aed67665a7afa41fb716a35ade6db5401794bc9824789）。
- 分片清单 `T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt`（1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4）；原始分片已在 CL206 校验 100/100。

## 做法

1. 对清单里 100 个分片（含 00008）逐个转换并写原生缓存，每个分片一个根目录，写到新目录 `/mnt/evo/thsxw/womd_train/cache_v1/`（根目录名照 CL206：`training-<五位序号>`）；转换后的场景写到 `/mnt/evo/thsxw/womd_train/converted_v1/`。pilot 目录不动。
2. 可以按分片并行（每个分片一个独立进程，最多 8 个），每个分片的输出只取决于该分片，与并行方式无关；CPU 运行，不用 GPU。长步骤脱离会话运行（`setsid nohup`），每个分片完成写 DONE 标记（含 H5 与 `file_list.pkl` 的 SHA、场景数、跳过数、样本数）；中断后跳过已有 DONE 的分片。
3. **确定性核对**：分片 00008 的 `0.h5` 与 `file_list.pkl` 的 SHA 须与 CL206 pilot 产物一致；不一致即停。
4. **跳过规则（12:20 裁定）**：原生预处理里只接受两类已知异常——`get_kalman_difficulty`（common_utils.py:349）的 `TypeError: 'NoneType' object is not iterable`，与 `find_true_segments`（common_utils.py:197）的 `IndexError: index 0 is out of bounds for axis 0 with size 0`；跳过并计数，不设比例线。任何其他类型、消息或位置的异常：该分片停，其余分片照常完成，最后一并报告，不修补。
5. 全部完成后：用训练入口自己的数据集构建路径对 100 个根目录构建一次数据集（同 CL206 第 3 步，只数样本、核对身份清单，不建优化器、不跑训练步）；写出样本身份清单（根目录、记录键、顺序）并取 SHA；逐键比较配置与绑定的 nuPlan 正式配置，差异只限登记稿第 3 节允许的项。
6. 空间：每完成 10 个分片检查一次 `df`，剩余 < 100 GB 即暂停新分片并报告。

## 约束

只写 `/mnt/evo/thsxw/womd_train/cache_v1/`、`converted_v1/` 与本任务日志目录；不读评估分片；不训练；不用 sudo，不动他人进程；交付只含聚合数字。

## 交付

`T5\cl208_womd_train_full_data\REPORT_CL208.md`：每分片的场景、跳过（按异常类别）、样本数与 SHA 汇总表；总场景、总跳过、总样本、总字节；00008 确定性核对；数据集构建核对；配置差异表；用时；`df`。回复里给报告完整 SHA-256、总样本数、总跳过数（按类别）、身份清单 SHA 与剩余空间。
