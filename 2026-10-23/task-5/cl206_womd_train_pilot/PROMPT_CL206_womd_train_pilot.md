# CL206：WOMD 训练数据单分片实测（只处理数据，不训练）

执行方：Claude Code（建议用做过 CL196、CL197 的同一会话，转换环境与 241 现场都在它手里）。审查方派发，2026-11-15。

## 目标

用训练分片 `training.tfrecord-00008-of-01000`（清单里序号最小的一个），按登记稿 v0.1 第 2.1 节的做法，从原始分片走到训练入口能读的原生缓存，实测：场景数、跳过数、样本数、每场景样本数、每样本字节、各步用时；据此外推 100 个分片的总量，判断 241 `/mnt/evo` 放不放得下。

## 依据（开工先核 SHA，不符即停）

- 登记稿 `T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v0_1_DRAFT.md`：cca80785f6ec40fd3d356515e2b82c7c0b6c25446446c1a1bd53495dbbe51e0a（以 2.1 节为准）。
- 裁定：`T5\cl202_womd_train_shards\RULINGS_2026-11-15_1111_window_rule_and_disk.md` 22eaf3f11f7143794c6aed67665a7afa41fb716a35ade6db5401794bc9824789；`T5\cl205_womd_training_registration\RULINGS_2026-11-15_1119_Q1_Q2.md`。
- 训练分片清单 `T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt` 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4。
- 241 原始分片哈希清单 `/mnt/evo/thsxw/womd_train/raw/training/SHA256SUMS_RAW_TRAIN.txt`：先算它的 SHA，应为 a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c（用户截图转录；不符先报告，不自行判断哪边对）；再 `sha256sum -c` 全部 100 行，并核对 100 个文件名与 `TRAIN_SHARDS_v1.txt` 一一对应。
- nuPlan 正式训练配置：241 上种子 3 部署目录的 `configs/formal-s20261008-v1.json`（27b0ff96ce106289c77d9bd3433bc6f5c7142ae6538a5293e74cecc1c73d8791）与同目录的训练入口 rev11。

## 步骤

1. **转换**：用 CL196 的同一转换器提交与环境（`env_stage0_py39_plan2`）转换这一个分片。**与 CL196 的一处差别**：CL196 为了不接触未来轨迹，没有调用 `SD.update_summaries`；训练数据需要 `object_summary`（冻结的 `trajectory_filter` 读它），所以这里按 ScenarioNet 的标准转换流程生成 summaries。除此以外参数不变。把这处差别与对应代码行写进报告。
2. **写原生缓存**：用与 nuPlan 训练 H5 相同的写出代码路径（`run_full_autobot_h5.py`，CL76 部署版；只取它调用原生 `AutoBotDataset` 预处理并写 `0.h5` + `file_list.pkl` 的那部分），配置取自绑定的 nuPlan 正式配置，只改登记稿 3 节允许的差异（数据根目录、`max_data_num`、`starting_frame` 列表、输出目录）。**不走串行驱动、账本与守护进程**。如果写出代码离不开驱动或账本，停下报告可选方案，不自行改写写出逻辑。
   - 原生预处理对单个场景抛异常：照上游批量入口跳过并计数（异常类型、消息、位置）；跳过数超过该分片场景数的 1% 即停。
3. **核对**：逐键比较 WOMD 配置与绑定的 nuPlan 配置，列出全部差异；超出登记稿 3 节允许范围即停。用训练入口自己的数据集构建路径（与 rev11 相同的 h5 路径重映射）构建一次数据集，只数样本、核对样本身份清单与 `file_list.pkl` 一致，**不建优化器、不跑任何训练步**。
4. **外推**：按本分片的场景数、样本数、字节数与用时，外推 100 个分片的样本数、总字节（缓存 + 转换后场景）、处理总时长，以及每个 epoch 的步数（批大小 128）。再按种子 3 的实测每步时间（CL129：约 0.39 s / 步，供参考）估每颗种子的训练时长，标明是估计。
5. **空间判断**：报告 `df -B1 /mnt/evo`。外推总字节 + 处理中的临时占用 > 剩余 − 100 GB 时，在报告里写明"放不下"及差额；不开始全量处理（本任务本来也不做全量）。

## 约束

- 只写 `/mnt/evo/thsxw/womd_train/pilot/`；不动原始分片、探路目录、nuPlan 数据与任何部署目录。不删除任何已有文件。
- 不训练，不用 GPU（预处理若原生代码要求 GPU，例如 `base_dataset.py` 里某段 `.cuda()`，照原生行为用，按 11-14 共用规则选卡并报告）。
- 不读、不下载任何评估分片。训练分片的未来帧属于训练数据，可以读。
- 每次远端操作前 `nvidia-smi`；SSH 用密钥、BatchMode；长步骤脱离会话运行（`setsid nohup`）；VPN 断开只重连一次。不用 sudo，不动他人进程。
- 交付只含聚合数字，不含轨迹、坐标或逐对象明细。

## 停止条件

任何绑定 SHA 不符；写出路径需要驱动/账本；配置差异超出允许范围；跳过超过 1%；样本身份清单与 `file_list.pkl` 不一致；任何歧义。

## 交付

`T5\cl206_womd_train_pilot\REPORT_CL206.md`：上述各步的实测数与核对结果、配置差异表、外推表、空间判断，脚本与 `SHA256SUMS_CL206.txt`。回复里给报告的完整 SHA-256 和这几个数：场景数、样本数、每场景样本数、每样本字节、外推总字节、`/mnt/evo` 剩余、放得下与否。
