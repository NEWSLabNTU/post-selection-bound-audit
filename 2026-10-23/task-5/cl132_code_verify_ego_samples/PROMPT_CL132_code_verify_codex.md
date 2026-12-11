# PROMPT CL132：两项代码核实（Codex，只读）

用户 2026-11-11 14:25（+08:00）批准："两项代码核实也可以做，批准"。

## 任务

只回答下面两个问题。每个结论都要给出处：文件完整路径 + 行号 + 该文件的 SHA-256。

**问题 1：UniTraj 的训练样本结构。** 一个场景里有多个合格目标时，数据集是否为每个目标生成一个样本；每个样本是否以该目标为中心重新建坐标系；非目标对象的 Top-K 截断（AutoBot K=14）是否按每个目标各自重新计算。只看 AutoBot 用到的代码路径。

**问题 2：ego 的预处理在训练与评估中是否一致。** 训练时 ego 作为多个目标之一进入样本；dev 评估时只评 ego。逐项比较下面这些步骤在两条路径上的做法：
- ego 速度怎么算（10/23 的决定是在场景构建时用后向差分、真实 dt；核实训练场景与 dev 场景是否都用了它）；
- 航向、加速度等其他由位置派生的量；
- 坐标归一化（以哪一帧、哪个对象为原点）；
- 过滤规则（训练的运动过滤 vs dev 不用运动过滤，见协议）；
- `masked_attributes`、`remove_outliers` 等配置；
- 模型实际读到的 ego 输入张量字段。

## 只读这些位置

`T5` = `D:\Codex\2026-10-23\task-5\`
- UniTraj 源码：`T5\readonly_consumer_binding_20261026\originals\project\unitraj\`、`T5\readonly_selected_model_imports_20261026\originals\unitraj\`
- 场景构建与速度适配器：在 `T5\task_D_v0_26_actual_adapters\`、`T5\task_D_v0_27_production_contract\`、`T5\task_D_v0_28_production_launch_batch2\` 中查找
- dev 构建：`T5\cl81_dev_v1\`、`T5\cl82_dev_v1_evidence\`、`T5\cl85_dev_confirm\`
- 评估：`T5\cl100_f3_scorer\`、`T5\cl101_eval_entry\FIELD_MAP_REPORT.md`
- 种子 2/3 实际用的训练入口与配置：`T5\cl123_seed2_139_prep\rev12\`、`T5\cl128_seed2_launch_241\formal_241_corun\`
- 协议：`D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`

在这些目录里可以用全文搜索定位。不要去这些目录以外找。某一步在本机找不到对应代码，就写"本机无此代码"，接着做下一步，不要扩大搜索范围。

## 禁止

- 不连接任何服务器，不运行除 `sha256sum`（或等价哈希命令）和全文搜索以外的任何程序。
- 不写测试，不写脚本，不改任何已有文件。
- 不提出改进建议，不评论代码质量，不讨论问题以外的事。

## 输出

只写一个文件：`T5\cl132_code_verify_ego_samples\REPORT_CL132.md`，不超过约 2 页，结构固定：

1. **问题 1 结论**：一句话（是 / 否 / 部分是，说明哪部分），后跟证据表（结论要点 | 文件:行号 | 文件 SHA）。
2. **问题 2 结论**：一句话，后跟比较表：

| 步骤 | 训练路径（文件:行号） | dev 评估路径（文件:行号） | 一致 / 不一致 / 本机无法确定 |

3. **不一致或无法确定的项**：每项一行，写清差在哪里；不写"建议"。
4. **读过的文件清单**：路径 + SHA。

最后在对话里报告 REPORT_CL132.md 的 SHA-256。
