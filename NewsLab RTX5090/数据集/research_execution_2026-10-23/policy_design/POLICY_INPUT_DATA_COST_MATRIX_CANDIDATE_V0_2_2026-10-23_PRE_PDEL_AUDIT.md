# 逐策略输入—数据—成本矩阵 V0.2

**CANDIDATE / NOT FROZEN / NOT EXECUTION APPROVAL / 2026-10-23**

共同底座仍为同一冻结预测器、模型/K、合法 one-swap 身份和历史/地图/agent 有效性。部署时先选动作，再对选定动作做一次预测器前向；离线 U 还需 `S0` 对照，精确随机与 oracle 需要动作损失枚举。共享冻结 action-loss 账本是复用已有计算，不是零计算。

| 策略/参照与状态 | 决策时输入 | 额外组件训练、开发选择与标签范围 | 增量成本 |
|---|---|---|---|
| `S0`（已登记） | 原始 top-K | 无 | 无 selector/donor/枚举 |
| `R_swap`（已登记参照） | `S0`、合法 swap、执行时 RNG | 无训练或阈值 | 部署抽一个 swap；离线精确期望枚举全部合法 swap，可复用账本但生成不免费 |
| `H_cv`（已登记 family；新链未验证） | 历史位置、实际 `dt`/mask、合法动作、`S0`；不读未来 | 启发式本体无梯度训练；**阈值使用 dev 标签**。与学习型策略采用同一预先锁定的网格规模、单轮 vehicle-day grouped OOF、选择准则和 tie-break。因 score 单位不同，不硬套同一数值网格；若使用归一化，其参数只能在每个 OOF 训练折拟合，网格生成规则须在读取 OOF 结果前定义，不能用全 dev 标签反向设计 | 每候选作 CV 外推并评分；非零计算、无 donor 网络；毫秒数未测 |
| 原 Q2 ranker（历史参考，family 待审） | 旧 184D=`shared120+future16 pair` | 旧 development/outer-fold gain 标签；donor 完整训练身份仍 HOLD | 全合法动作小 MLP；另有 donor 前向/缓存成本；不能外推到新链 |
| `G_direct-MSE` 120D（候选） | 每合法动作 history-only 120D | `development_v2_full` gain 标签；预先锁定 grouped-OOF 阈值程序，confirmation 禁用 | 每动作一维 MLP score；毫秒数未测 |
| `SR-error` 120D（候选） | 同 120D；固定 30 时刻 response 均值 score，不读 future mask | 同 development/OOF 边界；30 时刻监督资格待锁 | 每动作 30 维头；不能假定与一维头同成本 |
| 上两项 + deterministic `cv_motion16`（候选变体） | 120D 加由历史确定性外推的 16D | CV 模块不用训练数据；**learned selector 仍使用 development 标签、grouped OOF 和阈值选择** | 多 CV 特征构造，无 donor 网络但非零成本；未测 |
| learned `future16`/motion16（可选、HOLD） | 推理只读历史；权重携带训练来源知识 | 必须登记训练/预训练来源、split、OOF、调参与 checkpoint；旧 donor HOLD 不解除 | donor 前向或缓存生成/读取，再运行 selector；未测 |
| `P_del`（v1.2 仅登记为描述性） | **未冻结**。v1.2 未给出删除候选身份或决策输入 | **未冻结**。未给出训练/标签/选择规则 | **未冻结**。无法从现登记推导枚举成本；不得把局部 swap oracle 当成 deletion 上界或实现 |
| Oracle `H`/best swap（事后、不可部署） | 全部合法 swap 的 future-label loss | 无训练；只用于离线审计 | 枚举真实动作损失；可与精确 `R_swap` 共用账本但不免费 |

阶段边界：公共预测器只在 train 拟合，预算/检查点由 train 内部分组验证选择；selector 和 `H_cv` 阈值均在 development 的预登记 grouped-OOF 程序选择；B confirmation 只评估冻结后的策略，不能再拟合 normalizer、网格、阈值或权重。A 线 confirmation 内 OOF 不是 B 线的独立确认。

`P_del` 的证据仅为 `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md:194`：“`P_del` 与 larger-K 保留描述性”；同文件没有可核实的输入、动作、监督或成本定义。正式协议 SHA256 `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`。STAT SHA256 `a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca`。上一版矩阵 SHA256 `516bba789cc226c80c19fc103bd2c210d3d24db31d3562576fbed29f633a19f3`，保留作历史。
