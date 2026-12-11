# 公开模型平台：许可证与代码接口只读核查 v1（2026-11-14，台北时间）

接续 `PUBLIC_PLATFORM_SURVEY_V1.md`。经用户批准（"Yes, clone both"），把两个仓库浅克隆到项目外的独立空目录 `D:\Codex\Skillformer\EXTERNAL_READONLY_20261114\`，只读阅读，未运行任何代码，未安装任何依赖，未改动实验目录。
- planTF：commit `f54060850649710af8999c12d50598c8aeaa69aa`，483 KB。
- UniTraj：commit `0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1`，257 MB；其中带有示例数据和 EMP、FMAE 的预训练权重，本研究用不到。

## 1. 许可证（决定性）
| 仓库 | 许可证 | 对本研究的含义 |
|---|---|---|
| **PlanTF** | 仓库根目录**没有 LICENSE 文件**，README 也没有提到许可证 | 法律上默认保留所有权利：可以阅读，但基于修改后的代码做研究并发表，需要作者书面许可。在拿到许可前不能作为平台 |
| **UniTraj** | **GNU AGPLv3 或更高版本**（EPFL；商用另需联系 EPFL-TTO） | 研究使用和修改都允许；条件是如果公开发布修改后的代码，须同样以 AGPLv3 开源。对学术研究可行，但发布代码时要遵守 |
| ScenarioNet（UniTraj 的数据前置依赖） | 本次未克隆，许可证未核实 | 用到它之前须核实 |

## 2. 代码接口
### PlanTF（`src/models/planTF/planning_model.py`）
- **结构：** agent 编码器和地图多边形编码器各自编码，拼接后加位置编码，过 4 层 transformer encoder；然后取**自车 token `x[:, 0]`（128 维）**送入 `TrajectoryDecoder`（6 个模态，80 步，4 通道）。
- **挂三个 head：** 很容易。自车 token 就是一个场景向量，接 raw `[30,2]` 的 MLP，或接 `D(h)`（h 为 8 维 latent）、joint 都很直接。
- **三种观测条件：** agent 与地图多边形都有独立的 valid mask，去掉其他参与者或地图可以用 mask 实现，训练和测试一致。
- **要改的地方：**
  - 默认 `use_ego_history=False`（只用自车当前状态，还有 0.75 的 state dropout）。合同的 ego_only 条件要求"ego 历史加当前锚点"，须改为使用 ego 历史，并关掉或登记 state dropout；
  - future 从 80 步改为 30 步；
  - 历史 21 步（2 秒）需与我们的历史长度对齐。
- **数据：** 依赖 nuPlan devkit 的特征构建器，直接读 nuPlan DB，与我们的数据来源一致，记录对齐最容易。

### UniTraj（`unitraj/`）
- **模型：** autobot、mtr、wayformer，另有 SMART、EMP、SEAM、SHARP、FMAE 等。配置项有 `past_len 21`、`future_len 60`、`only_train_on_ego`、`masked_attributes`、可选地图元素类型。
- **AutoBot-Ego**（`models/autobot/autobot.py`）：以自车为中心，有地图编码器和社会注意力。decoder 为每个模态、每个时间步输出状态，再经 `OutputModel` 得到轨迹分布。
  - raw head：可直接沿用 `OutputModel`，取单模态；
  - `D(h)` head：需要从自车表示池化出一个 8 维 latent，改造比 PlanTF 多一步，但可行。
- **MTR：** 依赖要编译的 CUDA 算子（`models/mtr/ops`），在共享服务器上建环境的成本和风险更高。
- **wayformer：** UniTraj 自己的复现，与 SkillFormer 的骨干同源同类，不能体现骨干多样性。
- **数据：** `datasets/base_dataset.py` 用 ScenarioNet 的 `read_dataset_summary` 读场景，按 `scenario_id` 索引。要让四个数据角色和记录一一对应，需要：
  - 要么写一个转换器，把我们自己的记录窗口（父日志、时间锚点、3 秒未来）转成 ScenarioNet 格式；
  - 要么证明 ScenarioNet 对 nuPlan 的切分能与我们的记录对齐。
  这是 UniTraj 路线的主要工作量。

## 3. 结论与建议
1. **PlanTF 技术上最合适，但目前没有许可证，暂时不能用。** 可以由你给作者写信（Jie Cheng，项目页 jchengai.github.io/planTF）请求研究使用许可；拿到书面许可后，它是改造量最小、与 nuPlan 对齐最好的平台。
2. **UniTraj 的 AutoBot-Ego 是现在就能用的首选：** 许可证明确（AGPLv3，学术可用）；架构与 Wayformer 不同；以自车为中心；head 改造可行。主要成本是 ScenarioNet 数据对齐。
3. **MTR 作为可选的第二个公开骨干：** 代表性最强，但要编译 CUDA 算子，建环境的成本高；建议放在 AutoBot 之后再考虑。

## 4. 下一步（写修订请求之前）
- 由你决定：要不要给 PlanTF 作者写信请求许可。如需要，我可以起草英文邮件，由你发送。
- 我可以继续做的本地只读工作，不需要服务器：
  - 核实 ScenarioNet 的许可证；
  - 读 ScenarioNet 的 nuPlan 转换代码，判断能否与我们的记录窗口对齐；
  - 估算 AutoBot-Ego 路线的成本：环境、数据转换，以及按正式网格规模的训练时长，分最小和完整两档。
- 全部确认可行后，才起草修订请求，且须在正式网格读取 B 之前登记。
- 克隆下来的仓库只作阅读，不会被导入实验链，也不会上传到服务器。
