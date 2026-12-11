# AMENDMENT_REQUEST.md excerpt: 2026-11-14 joint decision entry (verbatim copy for review)

## 2026-11-14 — 用户决定：Q 路线下 joint 臂的定义（选 A；冻结核心修订草案待复审与用户确认）

- **背景：** 用户要求先准备一份不带引导的材料包，交给新的 GPT 会话独立判断（材料包 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/JOINT_IDENTITY_CONSULT_PACKAGE_V1.md`）。回复倾向 A，并指出这属于冻结核心修订。事实核对见同目录的 `JOINT_IDENTITY_CONSULT_CHECK_V1.md`。
- **用户原话**（2026-11-14T13:12:16Z，台北时间 21:12，应用记录时间；回应的选择题是"joint 的定义选哪个？"）："A：共同 Q 编码器，替代旧 9 条"。该选项的说明为："joint 用 QK-RMS、学习率 3e-4，目标、λ、use_z_norm 不变；定义为'共同 Q 编码器下的联合损失参照臂'，正式替代旧的 9 条必需作业；不再称原项目复现。我起草冻结核心修订（新合同版本）交你确认并送复审"。
- **性质：** 合同第 9 节把三个 head 及其地位列为冻结核心，所以这是冻结核心修订，按合同第 1 节须保存为新的合同版本，旧版本保留。决定时已看过 B/L/Q 的工程诊断和相应的 V0 信息，joint 没有参与诊断；确证集 B 与测试集都未读取。
- **下一步：** 修订草案 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/CONTRACT_CORE_REVISION_R2_DRAFT_V1.md` 先送 Codex 复审，再由用户确认文本。确认之后才写出新合同文件和新的封存条目，并生成 entry 要求的 joint 身份决定记录。在此之前，joint 行仍被拒绝。
