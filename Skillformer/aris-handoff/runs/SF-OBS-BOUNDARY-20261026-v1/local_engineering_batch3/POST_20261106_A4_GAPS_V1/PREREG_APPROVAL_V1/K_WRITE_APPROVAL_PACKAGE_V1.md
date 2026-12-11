# 预注册 K 写入批准包

**待 Claude 复审和用户独立批准。** 真实预注册 SHA `d54aee7dc86a8efb081fa8f60c57b7f171e7d54461545adc7b3c6070a967af04`。准备范围仅是 `unresolved.K_E_K_M_K_N_n_min_and_input_only_selection`，拟登记值 E=4、M=2、N=2、n_min=30。

[批准原文记录模板](USER_PREREG_K_WRITE_APPROVAL_RECORD_V1_DRAFT.json) 和 [新 K 条目预览](K_ITEM_APPROVAL_BOUND_PREVIEW_V2.json) 保留真实写入批准记录 SHA 的空位。待收到用户对这项本地写入的批准后，将原文与时间写入新文件 `USER_PREREG_K_WRITE_APPROVAL_RECORD_V1.json`，固定 Claude 复审回复和批准记录各自 SHA。预览的 `frozen_by` 写明经用户委托由 Claude Opus 5.5 按 V3 冻结，以及用户对写入的批准记录路径。四份既有证据保持原 pin，第五份 evidence 固定新增批准记录路径和 SHA。批准记录绑定当前 SHA、已复审的基准提案 SHA 和确切目标 K 项。最终候选 SHA 由这份已固定批准记录导出。

实际写入获批后，在写入前先以独占新文件保存真实原字节快照，名为 `preregistration_before_k_<UTC时间戳>.json`。重算原件和快照的 SHA，二者须等于上面的当前 SHA。以下命令从交付目录运行，`<...>` 替换为届时的绝对路径或经核对的 SHA。

```powershell
python.exe -I -B .\prepare_prereg_k_write_v1.py prepare --baseline <快照> --approval-record <批准原文记录> --approval-record-sha256 <批准记录SHA> --output <新的本地候选目录>
python.exe -I -B .\prepare_prereg_k_write_v1.py verify --baseline <快照> --approval-record <批准原文记录> --approval-record-sha256 <批准记录SHA> --actual <待验证文件>
```

`prepare` 只输出新候选、机械 diff 和字节证明。用 `verify` 先核候选，再在用户批准的写入完成后对真实路径复验。写入前再次核实原件 SHA，采用同目录新 pending 文件和原子替换，保留快照和回写的实际 SHA。工具本身只会读取 `--actual`，没有安装真实配置的动作。机械核对要求整个文件等于确定性的候选字节，并比对 K 项外的前缀和后缀。候选 SHA 在批准记录落盘后才能固定。

预注册 SHA 变化时，历史 K、冻结证据与历史复审继续保留原 pin。未来两阶段 A4 计划和获批 controls 绑定新的真实 SHA。其他既有科学规则仍适用。
