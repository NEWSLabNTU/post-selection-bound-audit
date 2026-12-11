# CL103：训练路径实际用到的 H5 键（本地只读核查）

## 工作要求（先读）
1. 只写一份报告 `cl103_key_usage\KEY_USAGE_REPORT.md`（不超过约 120 行）和 `cl103_key_usage\FINAL_SHA_CL103.txt`。不写代码、不改任何文件、不建其他文件。
2. 每条结论写出处：文件路径＋行号。查不清的标「未确认」，写明缺什么；不猜，不凭常识补。
3. 不连接服务器，不读真实 H5 或任何真实数据。交付后停止。

## 依据
- 上游本地副本：`readonly_consumer_binding_20261026\originals\project\unitraj\`（`datasets\base_dataset.py`、`datasets\autobot_dataset.py` 或实际使用的数据集类、`models\autobot\autobot.py`、`models\base_model\base_model.py`）。
- 训练入口 rev10：`cl98_server_test_d0_tools\cl99_formal\rev10\src\`（数据集构建、`IdentityTrackingDataset`、collate、`build_loader`）。
- H5 契约：`cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md`；如契约或转换代码中列出每个样本 group 的键清单，一并引用。

## 要查明
1. **每个样本 group 存了哪些键**：键名、各自的形状与 dtype（来自写入代码或契约）。写明来源；若只能从写入代码推出，标明是推出的。
2. **读取路径**：rev10 训练实际调用的 `__getitem__`（文件与行号），它读了哪些键（上游是否读全部键）。
3. **collate 用到哪些键**：rev10 与上游 collate 函数逐个列出访问的键（含通过 `**`、循环、`keys()` 等间接访问的情况）；`IdentityTrackingDataset` 是否额外需要键。
4. **模型前向与损失用到哪些键**：AutoBot 的 `forward`、损失、日志指标（含 base_model 中训练步调用的部分）逐个列出访问的键。
5. **结论表**：每个键一行——是否被 collate／模型／损失／日志／身份追踪使用；未被任何训练路径使用的键单列。
6. **影响评估（只列事实）**：若只读被使用的键，训练输入张量是否逐位不变（逐条说明依据）；未用键在 batch 中是否会被传下去、有没有代码分支依赖它们「存在」。
7. 末尾「未确认」清单。
