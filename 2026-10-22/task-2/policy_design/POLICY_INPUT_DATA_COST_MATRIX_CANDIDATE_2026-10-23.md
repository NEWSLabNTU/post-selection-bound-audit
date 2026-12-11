# 逐策略输入—训练数据—推理成本矩阵

**CANDIDATE / NOT FROZEN / NOT IMPLEMENTATION APPROVAL / 2026-10-23**

本表只整理已有登记、历史实现和当前候选定义，不表示这些策略都已完成新 Wayformer/AutoBot 接入。共同底座是同一冻结目标预测器、同一模型/K、同一 one-swap 动作身份与历史/地图/agent 有效性字段。**部署时**，历史策略先用 selector 选定动作，再为该选定动作承担一次目标预测器前向；表中成本列其增量。**离线效用审计**还需要原始 `S0` 对照；Oracle 和精确随机期望需要合法动作损失枚举。若多个分析复用同一冻结 action-loss 账本，应记为复用既有计算，不能称为零计算。公共预测器的权重来自正式 train 边界；预算/检查点由 train 内部分组验证选择，dev 只做选择完成后的质量审计。下表“额外训练数据”不重复这一公共底座。

| 策略或参照（状态） | 决策时输入 | 额外组件所用数据范围 | 单窗口增量推理/评估成本 |
|---|---|---|---|
| `S0` 原始基线（已登记） | 公共预测器原始 top-K 输出；不读未来标签或 oracle | 无额外训练、OOF 或阈值选择 | 无 selector、donor 或动作枚举；公共前向后直接返回 `S0` |
| `R_swap` 均匀随机合法 swap（已登记参照，PMF 接口仍待正式衔接） | `S0`、合法 one-swap 集合；若实际随机执行还需要预登记 RNG/seed | 无训练数据；无开发阈值 | **可执行策略**只抽取并执行一个合法 swap（无合法动作才 no-op）；**离线精确期望**须枚举全部合法 swap 并求收益均值，成本与合法动作数成正比。可复用同一 action-loss 账本，但账本生成不是零计算；不能把可执行抽样与离线精确期望混写 |
| `H_cv` 常速度启发式（已登记 family；仅旧 SF/WF 探索实现可定位） | 历史轨迹、实际历史时间间隔/有效性、`S0` 与合法动作身份；不得读未来轨迹 | 无训练数据。新 WF/AutoBot 的评分、弃权与 tie-break 接口尚待锁定和验证 | 每个候选对象做确定性 CV 外推并为合法 swap 评分；非零计算但无需辅助网络。真实毫秒数未测 |
| 原 Q2 learned ranker（已实现的候选参考基线，是否进入新 confirmation family 待审） | Q2 的 184D pair 特征：共享 120D 加 frozen `future16` pair 特征；推理只接收当时可观察字段和 donor 输出 | selector 在旧 Q2 development/outer-fold 流程拟合，使用 exhaustive cached gain 标签、BCE+RankNet；`future16` donor 的完整训练/验证/调参/checkpoint 数据身份仍 **HOLD** | 对全部合法动作运行小型 selector 并 argmax/abstain；另含 donor 前向或预缓存生成成本。旧成本不能自动外推到新 WF/AutoBot；毫秒数未测 |
| `G_direct-MSE`，120D history-only（本轮候选，未实现/未冻结） | 每个合法动作的 120D history-only 特征；score 为预测 `J(S0)-J(a)`；阈值/弃权只读 score | selector 标签来自 `development_v2_full` 内合法动作的真实 gain；拟议 vehicle-day grouped OOF 用于有限阈值/模型选择，最终拟合边界和 40-day/146-recording 口径须在执行前锁定。不得使用 confirmation；A 线 confirmation OOF 不是 B 线独立证据 | 为每个合法动作做一次 MLP score；一维输出头。阈值候选含 0，但网格、准则和 tie-break 尚待锁；真实毫秒数未测 |
| `SR-error` signed-response（本轮候选，未实现/未冻结） | 与 `G_direct` 相同的 120D history-only 特征；30 维预测 `error_S0(t)-error_a(t)`，固定 30 时刻均值形成 score；推理不得读取未来 mask | 与 `G_direct` 相同的 development、grouped-OOF 和 confirmation 隔离边界；监督为固定 30 时刻 response。共同 30 时刻全有效资格和最终阈值程序尚待锁定 | 为每个合法动作做一次同主体 MLP；30 维输出头，故与一维 `G_direct` 容量/算量不同。真实毫秒数未测 |
| `G_direct` / `SR-error` + deterministic `cv_motion16`（候选特征变体，非新增信息） | 上述 120D 历史字段，加仅由历史位置、mask 和实际 `dt` 确定性外推的新命名 `cv_motion16`；不得冒称等同旧 `future16` | CV 外推**不使用任何训练数据**；selector 本身仍按各自行的 development/grouped-OOF 边界训练和选阈值。schema、单位、时间点和异常编码待锁定 | 每窗口/对象增加确定性 CV 外推与 16D 特征构造，再运行 selector；无 donor 网络，但计算不为零。真实毫秒数未测 |
| history + learned `future16` / learned motion16（可选，默认不纳入；HOLD） | 决策时仍只读历史并输出辅助 16D 描述；不新增决策时场景观测 | 权重编码其训练/预训练数据的知识。必须登记训练集、预训练来源、fold/OOF、调参和 checkpoint 选择；旧 donor 身份不完整，HOLD 不解除。若未来重训，只能按获准的数据与 split 边界执行 | 增加辅助 donor 前向或离线缓存生成、存储与读取；随后再运行 selector。并非“几乎免费”，端到端延迟未测 |
| Oracle `H` / oracle best swap（**事后参照，不可部署**） | 需要所有合法动作的未来真值损失；这不是历史策略输入 | 不训练；但使用 evaluation future labels，仅用于离线审计 | 穷举全部合法动作并计算真实损失/最大 gain；离线成本随动作数增长。可与精确 `R_swap` 复用同一冻结 action-loss 账本，但不能把账本计算写成免费，也不得计入部署 selector 成本 |

## 阶段边界

- **公共预测器**：train 拟合；预算/检查点只由 train 内部分组验证选择；全 train refit 规则仍需最小登记；dev 不参与其预算或 checkpoint 选择。
- **学习型 selector**：当前正式边界指向 `development_v2_full` 内 vehicle-day grouped OOF 和 development-full 拟合；阈值网格、选择准则、tie-break、最终 refit 与 3-seed 规则仍是候选待锁。OOF 已参与选择，其最优 OOF 分数不是完全无偏泛化证据。
- **B confirmation**：只评估已冻结策略，不再拟合 normalizer、阈值、特征或 checkpoint。不能把 A 线 confirmation 内 OOF 写成 B 线的严格独立确认。
- **信息条件**：`S0`、`R_swap`、`H_cv`、120D `G_direct` 与 `SR-error` 都不增加决策时未来观测；CV 变体也只是历史的固定变换。学习型 donor 同样只读历史，但其权重携带训练来源知识，因此信息来源条件与无训练的 CV 不同。

## 核对来源

- `POLICY_DEFINITION_REVIEW_READY_V0_1_2026-10-23.md`, SHA256 `c4598a30dc164182fb7ae05d493a05c18a975e569e5cd532e010a09cf63ce1d6`。
- `GATE_C_AND_POLICY_SOURCE_EXCERPTS_2026-10-23.md`, SHA256 `ea2438f663f7521cb9e4d06fbe02f6bd6b513cba879635bd41e1f67dbe43fc26`。
- `IMPLEMENTATION_READINESS_INVENTORY_2026-10-23.md`, SHA256 `82246e663c26fb3af26821fdef97e75ad8bb816d6fc91660459b7336d110d850`。
- `TRAINING_BUDGET_AND_DETERMINISTIC_MOTION16_CANDIDATE_V2_2026-10-23.md`, SHA256 `59991816233a003e506136a3e7b234bfd907b5292f12bb4c891fd31b073307c1`。
- `EVIDENCE_INDEX_AND_OPEN_GAPS_2026-10-23.md`, SHA256 `10f0ed6e065332b472c4f3cc59cecc977c6adca271fedd03621bfc16fc82f59c`。
