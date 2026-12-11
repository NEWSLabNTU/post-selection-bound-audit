# Wayformer / AutoBot 正式训练配置冻结草案

状态：`DRAFT_BLOCKED_ON_SOURCE_AUDIT_AND_PILOT`。本文件不是训练授权。

## 已能冻结的项目

| 项目 | 冻结值 | 依据 |
|---|---|---|
| 数据边界 | split_registration_v2 | SHA256 `3ae01ecf…503b` |
| 模型 | Wayformer、AutoBot | 协议 v1.2 |
| 非目标 agent K | Wayformer 31；AutoBot 14 | 协议 v1.2；mini 张量总槽位分别 32/15 含目标 |
| 目标类型 | train 全部合格 VEHICLE；dev/confirmation 仅 ego | 协议 v1.2 |
| `remove_outliers` | `False`，显式写入 | UniTraj 当前 YAML 缺键；mini 已验证 |
| dev/confirmation 锚点 | 15 秒网格；每 recording 最多 20 | 协议 v1.2 |
| 评分未来 | +0.1 至 +3.0 秒，共 30 个 10 Hz 时刻 | 协议 v1.2 |
| 随机种子 | 20261006 / 20261007 / 20261008 | 统计补登记 |
| 导入策略 | 暂定沿用自写入口 + 非目标模型占位模块；必须记录偏差和零访问证据 | S2B mini 已验证 Wayformer/AutoBot 路径占位访问 0 |
| checkpoint | 必须保存 optimizer/scheduler/RNG/epoch/global_step；恢复连续性测试 | mini 已通过工程冒烟 |
| Wayformer eval batch 上限先验 | 512 已 OOM；128 在 RTX 5090 可运行 | 仅作 pilot 起点，不自动作为正式值 |
| GPU 数值设置先验 | `float32_matmul_precision='medium'` 在 GPU 304 步有限；CPU 曾间歇 NaN | 正式 GPU pilot 仍须梯度门控 |

## 尚不能冻结、禁止猜测的项目

以下数值必须从服务器实际 repo/config 与 pilot 证据填写，不能照抄 mini：

- UniTraj、ScenarioNet、MetaDrive commit 与工作树 patch/hash；
- Wayformer/AutoBot 的实际 YAML 路径及完整 SHA256；
- 历史长度、未来长度、原生采样频率、缺帧阈值和 ScenarioNet→UniTraj 时间映射；
- 训练共同步长：协议当前同时出现固定 2 秒和 2–20 秒机械选择，勘误前不得填；
- batch size、梯度累积、precision/TF32、optimizer、学习率、scheduler、warmup、epoch/step 停止标准；
- DataLoader worker、shuffle/sampler、每 epoch steps 与机械盘读盘策略；
- 训练/验证 cache 路径、峰值空间、重建命令和 ETA；
- 常速度与简单多模态最低可用性参照的精确定义和实现 hash；
- 三种子是三次完整训练还是冻结 checkpoint 下仅选择器三种子：须与协议的数据流图逐层标明，不能混写。

## 建议的正式入口

继续使用经过 mini 验证的自写训练入口比直接切回原生 `train.py` 更稳妥，但必须满足：

1. 对目标模型、数据集、优化器、scheduler、loss、指标逐项列出与原生入口差异；
2. 非目标模型占位模块在 import 后访问计数必须为 0，任何调用立即失败；
3. 不复用 Hydra 自动变更的输出目录；运行 ID、配置、checkpoint 和恢复路径显式绑定；
4. 每 20 步和每次验证写原子进度，SIGTERM 保存状态；只恢复同一 config/data/code hash；
5. 训练前、恢复后分别检查 GPU 是否无他人任务；不等待时占用 GPU，不接管其他进程。

## 必须先修的协议窄问题

建议 v1.2 勘误只写一条，不发散修改：

> 2 秒是训练锚点候选的最细母网格；pilot 对 `{2,4,6,8,10,12,16,20}` 秒分别从原始时间轴重新执行相位映射、去重与 500/vehicle-day 上限，不从已经封顶的 2 秒清单二次抽稀。按已登记预算规则选出的第一个可行值才是正式共同训练步长。若不接受此解释，则必须明确删除“2 秒固定”或“网格选择”之一。

这一定义避免先施加 500 上限再抽稀导致不同步长得到不可比锚点，也符合“各候选独立计算”的既有规则。
