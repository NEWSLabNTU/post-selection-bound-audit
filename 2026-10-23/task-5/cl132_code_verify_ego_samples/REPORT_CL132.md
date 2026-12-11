# REPORT_CL132

## 1. 问题 1 结论

**是：AutoBot 对每个入选目标生成一个样本，以该目标当前帧为中心转换坐标，并分别重新计算距离 Top-K（总槽位 15，通常为目标＋14 个非目标）。**

下文文件代号的完整路径在链接目标中，SHA 统一见第 4 节；行号为本地原文件行号。

| 结论要点 | 文件:行号 | 文件 SHA |
|---|---|---|
| AutoBotDataset 继承 BaseDataset；每个合格中心拆成一条记录 | [B:1–7](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/autobot_dataset.py:1>)；[A:367–375](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:367>)、[A:453–458](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:453>) | B：`620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41`；A：`c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` |
| 每个目标分别减去自身当前位置、按自身航向旋转 | [A:544–549](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:544>)、[A:657–673](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:657>)、[A:691–706](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:691>) | A，同上 |
| 每个中心分别按末帧 xy 距离排序；末帧无效置 1e10；不足补零 | [A:600–638](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:600>)；[C:26](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/configs/method/autobot.yaml:26>) | A，同上；C：`df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82` |

## 2. 问题 2 结论

**本机无法确定训练与实际 dev 评估的 ego 预处理完全一致：共享源码可确认坐标及输入规则，但 dev 场景速度调用链、最终豁免配置和实际评估接线缺失，旧 dev-v1 材料还记录了运动过滤造成的 ego 缺失。**

| 步骤 | 训练路径（文件:行号） | dev 评估路径（文件:行号） | 一致 / 不一致 / 本机无法确定 |
|---|---|---|---|
| ego 速度 | 生产入口调用 81 帧适配器，再调用后向差分：`v[i]=(p[i]-p[i-1])/真实dt`，dt∈[0.05,0.15]秒，首帧复制第 1 帧速度；[H:113](<D:/Codex/2026-10-23/task-5/task_D_v0_27_production_contract/operations/production_bundle/C/production_entry.py:113>)、[G:66](<D:/Codex/2026-10-23/task-5/task_D_v0_27_production_contract/operations/production_bundle/C/anchor_81_adapter.py:66>)、[G:97](<D:/Codex/2026-10-23/task-5/task_D_v0_27_production_contract/operations/production_bundle/C/anchor_81_adapter.py:97>)、[F:8–39](<D:/Codex/2026-10-23/task-5/task_D_v0_27_production_contract/operations/production_bundle/C/anchor_backward_velocity_adapter.py:8>) | [P:9491](<D:/Codex/2026-10-23/task-5/cl82_dev_v1_evidence/R2_SUMMARY.json:9491>)仅记录元数据键 `ego_velocity_convention`，没有其值；最终 dev 构建调用链：**本机无此代码**。 | 本机无法确定两者实际均应用；训练生产适配器已确认，不能外推所有既有缓存 |
| 航向、加速度等派生量 | 场景航向直接读 `state.heading`；适配器只覆盖速度，原 ScenarioNet 转换器如何生成航向：**本机无此代码**。UniTraj 将相对航向编码为 sin/cos，加速度用速度差除固定 0.1 秒，首帧复制次帧；[A:180–183](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:180>)、[A:563–579](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:563>)、[F:35–39](<D:/Codex/2026-10-23/task-5/task_D_v0_27_production_contract/operations/production_bundle/C/anchor_backward_velocity_adapter.py:35>) | 若走同一 BaseDataset，派生公式相同；实际 dev 场景转换与 writer 完整实现未在范围内，[U:10](<D:/Codex/2026-10-23/task-5/cl101_eval_entry/FIELD_MAP_REPORT.md:10>)也明确真实 H5 schema 未确认。 | 本机无法确定实际一致；加速度的固定 dt 不能当作速度适配器的真实 dt |
| 坐标归一化 | 原点为**当前目标**第 `past_len-1=20` 帧位置，按该帧航向旋转；ego 作为目标时即 ego 锚点；[D:15](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/configs/config.yaml:15>)、[A:315–316](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:315>)、[A:667](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:667>)、[A:691–706](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:691>) | ego-only 分支只改目标选择，后续共用上述变换；[A:318–343](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:318>)。评估字段约定为相同中心坐标；[T:2–6](<D:/Codex/2026-10-23/task-5/cl100_f3_scorer/reference_predictors.py:2>)。 | 一致（共享源码/接口）；实际 dev 接线本机无法确定 |
| 目标与运动过滤 | 非 ego-only、无预设目标时调用 trajectory_filter：类型、有效比例≥0.5、车辆移动距离≥2m、锚点有效；再筛 VEHICLE；[A:318–343](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:318>)、[A:993–1010](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:993>)、[D:17–21](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/configs/config.yaml:17>)。协议要求全部合格 VEHICLE，[X:59](<D:/Codex/NewsLab RTX5090/冻结实验协议与数据边界/EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md:59>) | 只评 ego 是协议要求，[X:67](<D:/Codex/NewsLab RTX5090/冻结实验协议与数据边界/EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md:67>)；资格函数的既有报告只读取 ego 类型/valid，[Q:273–285](<D:/Codex/2026-10-23/task-5/cl82_dev_v1_evidence/CL82_REPORT.md:273>)。但旧 dev-v1 仍用过滤，ego-only 豁免仅为未实现草案，[N:3](<D:/Codex/2026-10-23/task-5/cl81_dev_v1/SUPPLEMENT_WRITER_FEASIBILITY_DRAFT.md:3>)、[N:40–44](<D:/Codex/2026-10-23/task-5/cl81_dev_v1/SUPPLEMENT_WRITER_FEASIBILITY_DRAFT.md:40>)；[R:16–20](<D:/Codex/2026-10-23/task-5/cl85_dev_confirm/PROMPT_CL_v0_85_dev_confirm_shell.md:16>)记载 783 个缺失 ego 待独立确认。 | 不一致（训练过滤与评估资格口径）；最终 dev 缓存是否豁免，本机无法确定 |
| masked_attributes、remove_outliers 等 | 生产配置：mask=[z_axis,size]，remove_outliers=False，only_train_on_ego=False，21/60 帧、15 槽；[I:39–48](<D:/Codex/2026-10-23/task-5/task_D_v0_27_production_contract/operations/production_bundle/E/code/run_dynamic_autobot_sample.py:39>)。种子 2 YAML 绑定 SHA 与本地 C/D 完全相同，use_cache=True；[L:130–160](<D:/Codex/2026-10-23/task-5/cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json:130>)。rev12 显式覆盖 remove_outliers=False；[J:292–324](<D:/Codex/2026-10-23/task-5/cl123_seed2_139_prep/rev12/src/train_entry.py:292>) | 指定目录没有最终 dev writer 配置；旧配置 only_train_on_ego=False 由审查稿记录，[N:42](<D:/Codex/2026-10-23/task-5/cl81_dev_v1/SUPPLEMENT_WRITER_FEASIBILITY_DRAFT.md:42>)。掩蔽及离群处理在缓存生成阶段，[A:423–448](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:423>)。 | 本机无法确定；训练入口配置不能反证已有 H5 的生成配置 |
| 模型实际 ego 输入 | 原生 obj_trajs 为 (15,21,39)，经目标索引 gather 后仅保留 xy＋mask，ego_in=(B,21,3)；邻居/地图也只取 xy＋mask，速度、加速度、航向等列不直接入模型；[A:551–579](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:551>)、[E:352–370](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/models/autobot/autobot.py:352>) | 同一 AutoBot forward 无训练/评估输入字段分支；但 scorer 只接收内存映射、不运行模型，[S:4–11](<D:/Codex/2026-10-23/task-5/cl100_f3_scorer/ego_scorer.py:4>)；真实 H5→模型接线：**本机无此代码**，[U:10](<D:/Codex/2026-10-23/task-5/cl101_eval_entry/FIELD_MAP_REPORT.md:10>)、[U:35–37](<D:/Codex/2026-10-23/task-5/cl101_eval_entry/FIELD_MAP_REPORT.md:35>)。 | 一致（模型源码）；实际 dev 输入本机无法确定 |

## 3. 不一致或无法确定的项

- 训练的运动门槛与 dev 资格口径不同；“只评 ego”不等于“构建缓存时已跳过运动过滤”，旧 dev-v1 的缺失记录不能证明最终修复完成（N:3、40–44；R:16–20）。
- dev 速度约定值、场景航向来源、最终 writer 配置及 H5→模型入口均未闭合；**本机无此代码**，不以元数据键名或草案代替实际调用证据（F:36；P:9491；U:10、35–37）。
- 种子 2 两份 GPU payload 均为 20261007（L/M:143）；种子 3 20261008 仅见允许种子登记（K:27、273–276），指定范围内实际运行配置**本机无此代码**。
- 航向虽不作为独立列进入 AutoBot，仍参与 xy 坐标旋转；参照预测器用固定 DT 的位置差（T:35–40）也不能证明场景速度适配一致（A:691–706）。

## 4. 读过的文件清单

以下列出定向阅读的代码、配置及证据文件；目录全文搜索仅作定位的命中不逐项列入。路径均为完整绝对路径链接，SHA-256 均为本次实算。

| 文件（完整路径链接） | SHA-256 |
|---|---|
| [A · base_dataset.py](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py>) | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` |
| [B · autobot_dataset.py](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/autobot_dataset.py>) | `620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41` |
| [C · autobot.yaml](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/configs/method/autobot.yaml>) | `df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82` |
| [D · config.yaml](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/configs/config.yaml>) | `d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b` |
| [E · autobot.py](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/models/autobot/autobot.py>) | `ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431` |
| [F · anchor_backward_velocity_adapter.py](<D:/Codex/2026-10-23/task-5/task_D_v0_27_production_contract/operations/production_bundle/C/anchor_backward_velocity_adapter.py>) | `d1f1f2fb269384ff6dd8eec9b7f577f984f62192f5cb98ea663c61f103b3d7b7` |
| [G · anchor_81_adapter.py](<D:/Codex/2026-10-23/task-5/task_D_v0_27_production_contract/operations/production_bundle/C/anchor_81_adapter.py>) | `96e58bc6dfe763e1cc7248b102b98a2611af11a254264979bab3958139b60076` |
| [H · production_entry.py](<D:/Codex/2026-10-23/task-5/task_D_v0_27_production_contract/operations/production_bundle/C/production_entry.py>) | `754519197da97907cee8fbaad0a785f900732b02b62064961fe1f6b9fb37f9e4` |
| [I · run_dynamic_autobot_sample.py](<D:/Codex/2026-10-23/task-5/task_D_v0_27_production_contract/operations/production_bundle/E/code/run_dynamic_autobot_sample.py>) | `5139a1c87e1457383bb0391b14f667817acc050cdccd7f571373a6685d9d7d1f` |
| [J · train_entry.py](<D:/Codex/2026-10-23/task-5/cl123_seed2_139_prep/rev12/src/train_entry.py>) | `ee9232b3a93241bcac444c5c28eaae78c16a7e8ae66c7d7426e0131a77e54fef` |
| [K · entry_config.py](<D:/Codex/2026-10-23/task-5/cl123_seed2_139_prep/rev12/src/entry_config.py>) | `5b271ecb0f769a8dbd02740d981f3268a4cd81dba61b088ef1c6631e5c98ae0f` |
| [L · job_payload.00000000_04_00.0.json](<D:/Codex/2026-10-23/task-5/cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json>) | `56daae5355d35f654032bd525fec45e1247ad3375f4d8d443ca917303945693e` |
| [M · job_payload.00000000_02_00.0.json](<D:/Codex/2026-10-23/task-5/cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_02_00.0.json>) | `09a2edf1b8d4505860e22023edc61479ba068f2cb7c5ff313b8ccc08a1269b7e` |
| [N · SUPPLEMENT_WRITER_FEASIBILITY_DRAFT.md](<D:/Codex/2026-10-23/task-5/cl81_dev_v1/SUPPLEMENT_WRITER_FEASIBILITY_DRAFT.md>) | `28f05207c71fdbb3b75de5463424d6ea22d17ee2ac421cf53120477cbfc0ed79` |
| [O · DEV_V1_P1_DRAFT.md](<D:/Codex/2026-10-23/task-5/cl81_dev_v1/DEV_V1_P1_DRAFT.md>) | `ed8e499b4df6d9f98d47ff6ad3bbf43eeb5cbeda8d0eb492370ddbe48e84d215` |
| [P · R2_SUMMARY.json](<D:/Codex/2026-10-23/task-5/cl82_dev_v1_evidence/R2_SUMMARY.json>) | `8f7e36ecb5fae5651d1bd48fe4ed9e46aecb81929dacdf20ce7815f51fd2c750` |
| [Q · CL82_REPORT.md](<D:/Codex/2026-10-23/task-5/cl82_dev_v1_evidence/CL82_REPORT.md>) | `3d4675ab972272ac3e14f8a01e8da6b619fe47d6aec06398ca6dbab7ef5be656` |
| [R · PROMPT_CL_v0_85_dev_confirm_shell.md](<D:/Codex/2026-10-23/task-5/cl85_dev_confirm/PROMPT_CL_v0_85_dev_confirm_shell.md>) | `2ee46bd788d86bf8add2cd1df830924e9292914d4a676e9906797b2991c6a27c` |
| [S · ego_scorer.py](<D:/Codex/2026-10-23/task-5/cl100_f3_scorer/ego_scorer.py>) | `2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5` |
| [T · reference_predictors.py](<D:/Codex/2026-10-23/task-5/cl100_f3_scorer/reference_predictors.py>) | `c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb` |
| [U · FIELD_MAP_REPORT.md](<D:/Codex/2026-10-23/task-5/cl101_eval_entry/FIELD_MAP_REPORT.md>) | `a2bd7a05c00a0a3569919f7d1196c5860007cf465020380afe4fa17d216a769b` |
| [V · job_formal_local.py](<D:/Codex/2026-10-23/task-5/cl128_seed2_launch_241/formal_241_corun/job_formal_local.py>) | `a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533` |
| [W · make_formal_payload_241.py](<D:/Codex/2026-10-23/task-5/cl128_seed2_launch_241/formal_241_corun/make_formal_payload_241.py>) | `2a4c21496e0cb30dd940239e9293a7a1b9bb47b3729797829c648c2d252299af` |
| [X · EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md](<D:/Codex/NewsLab RTX5090/冻结实验协议与数据边界/EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md>) | `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583` |
| [Y · R2_TIME_AXIS_BINDING.md](<D:/Codex/2026-10-23/task-5/cl82_dev_v1_evidence/R2_TIME_AXIS_BINDING.md>) | `4dc04e2e4623a259149a590b94a65984eb56c2f383ac6ea7aa4ffe69e1be2b09` |
| [Z · remote_cl82.py](<D:/Codex/2026-10-23/task-5/cl82_dev_v1_evidence/scripts/remote_cl82.py>) | `7db6fda469a2009c1a6bb9dbd874c570921a9d4819bd488ca2dc27cddf2921b5` |
| [派发文本](<D:/Codex/2026-10-23/task-5/cl132_code_verify_ego_samples/PROMPT_CL132_code_verify_codex.md>) | `8cc65ecd026f8be521d3e07889c6030c15df5ef6a3c25e900b916a9ede609fa3` |

