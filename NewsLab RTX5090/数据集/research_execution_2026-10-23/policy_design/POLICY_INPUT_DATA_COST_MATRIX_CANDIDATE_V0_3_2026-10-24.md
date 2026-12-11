# 逐策略输入—数据—成本矩阵 V0.3

**CANDIDATE / NOT FROZEN / NOT EXECUTION APPROVAL / 2026-10-24**

相对 V0.2 的修订依据：研究日志第四十二节第 4 小节的对齐审查，以及 10/24 11:39、11:49、11:52 的用户决定。改动：公共底座补删除账本与标签时序；`R_swap` 写明自身门控、条件期望与联合结构；`H` 注明含 no-op，新增行 oracle 与门控固定删除 oracle；新增“选择准则”一节（主决策、强制出手诊断、定义要求、数据总体、平局）。V0.2 原样保留。

共同底座仍为同一冻结预测器、模型/K、合法 one-swap 身份和历史/地图/agent 有效性。部署时先选动作，再对选定动作做一次预测器前向；离线 U 还需 `S0` 对照，精确随机与 oracle 需要动作损失枚举。共享冻结 action-loss 账本是复用已有计算，不是零计算。 主估计量中的删除分量、`F` 与 `F excess` 还需要删除动作前向 `Jdel(o)`，其表示与 `P_del` 历史的 K−1 删除定义共用一个，语义在阶段 2 预演中核验：分解所选动作时每个出手窗口至少 1 次；门控固定删除 oracle 与三项恒等式自检需要该窗全部有合法 swap 的 outgoing，至多 K 次。确认阶段的评价标签（swap 与删除）必须在全部策略动作（含强制出手诊断）封存后才生成或揭示；dev 上用于训练 `P_del` 或联合策略的删除标签可以提前计算，但只能按分组折隔离使用，因为它们会经由训练间接影响 S* 的选择。

| 策略/参照与状态 | 决策时输入 | 额外组件训练、开发选择与标签范围 | 增量成本 |
|---|---|---|---|
| `S0`（已登记；主决策候选＝不行动） | 原始 top-K | 无 | 无 selector/donor/枚举 |
| `R_swap`（已登记参照；主决策候选，使用自身门控） | `S0`、合法 swap、执行时 RNG | 无训练或阈值。自身门控：有合法 swap 即在全部合法对中均匀随机执行，否则 no-op；按精确期望评估，逐窗条件期望 `E[U_w]=R_w`，单次抽取的实现收益不等于 `R_w`。联合结构：`o` 的边际为该行合法动作数占全部合法动作数的比例，给定 `o` 时合法 `i` 均匀；行内均匀均值即 `F excess` 的匹配随机补入。按其他策略门控事后匹配的 `g_w R_w` 只是参照，不是可执行策略 | 部署抽一个 swap；离线精确期望枚举全部合法 swap，可复用账本但生成不免费 |
| `H_cv`（已登记 family；新链未验证） | 历史位置、实际 `dt`/mask、合法动作、`S0`；不读未来 | 启发式本体无梯度训练；**阈值使用 dev 标签**。与学习型策略采用同一预先锁定的网格规模、单轮 vehicle-day grouped OOF、选择准则（dev 日等权分组 OOF `U` 最大）和 tie-break，经阈值选择可能退化为全弃权。因 score 单位不同，不硬套同一数值网格；若使用归一化，其参数只能在每个 OOF 训练折拟合，网格生成规则须在读取 OOF 结果前定义，不能用全 dev 标签反向设计 | 每候选作 CV 外推并评分；非零计算、无 donor 网络；毫秒数未测 |
| 原 Q2 ranker（历史参考，family 待审） | 旧 184D=`shared120+future16 pair` | 旧 development/outer-fold gain 标签；donor 完整训练身份仍 HOLD | 全合法动作小 MLP；另有 donor 前向/缓存成本；不能外推到新链 |
| `G_direct-MSE` 120D（候选） | 每合法动作 history-only 120D | `development_v2_full` gain 标签；预先锁定 grouped-OOF 阈值程序，confirmation 禁用 | 每动作一维 MLP score；毫秒数未测 |
| `SR-error` 120D（候选） | 同 120D；固定 30 时刻 response 均值 score，不读 future mask | 同 development/OOF 边界；30 时刻监督资格待锁 | 每动作 30 维头；不能假定与一维头同成本 |
| 上两项 + deterministic `cv_motion16`（候选变体） | 120D 加由历史确定性外推的 16D | CV 模块不用训练数据；**learned selector 仍使用 development 标签、grouped OOF 和阈值选择** | 多 CV 特征构造，无 donor 网络但非零成本；未测 |
| learned `future16`/motion16（可选、HOLD） | 推理只读历史；权重携带训练来源知识 | 必须登记训练/预训练来源、split、OOF、调参与 checkpoint；旧 donor HOLD 不解除 | donor 前向或缓存生成/读取，再运行 selector；未测 |
| `P_del`（旧 Q2 已实现；v1.2 仅保留描述性，新模型链未验证） | 历史定义：从当前 top-K 删除一个对象 `o`，输出 K−1；62D=`o_only+window_shared`，不读换入对象 `i` | 历史 Q2：每窗 K 个 deletion 标签 `J_base−J_delete(o)`，与 `P_swap` 同 MLP/损失/3 seeds/内部选择；这些旧 SF/WF 权重与数据身份不自动迁移到新链 | 部署为 K 个 selector score 加选定 K−1 输出的一次预测器前向；离线完整标签/oracle 为 K 次删除动作前向，另加一次公共 `S0` 基线前向。账本可复用但生成不免费；`oracle_del` 与 swap oracle 分离，不得互相代替；与门控固定删除 oracle 的动作集合和门控也不同，不直接比较 |
| swap oracle `H`（含协议允许的 no-op；事后、不可部署） | 全部合法 swap 的 future-label loss | 无训练；只用于离线审计；对照 `U`，`Q=W(U)/W(H)` 只作 `U` 的 oracle 尺度描述，不设 1/2 界线 | 枚举真实动作损失；可与精确 `R_swap` 共用账本但不免费 |
| 行 oracle（事后、描述参照） | 固定策略实际门控与所选 `o`，该行全部合法 `i` 的 `F` | 无训练；与该行均匀均值比较；门控固定后不含 no-op | 来自 swap 账本与该窗 `Jdel(o)`，无额外前向 |
| 门控固定删除 oracle（事后、描述参照） | 固定策略实际门控，当前有合法 swap 的 outgoing 集合上的 `G_del` | 无训练；门控固定后不含 no-op；与 `H`、行 oracle 的动作集合不同，各自最优动作可能不同，最大值不得相加冒充 swap oracle | 该窗全部合法 outgoing 的删除前向（至多 K 次），与删除账本共用 |

**选择准则（10/24 用户决定；待定项已标明）：**

1. 主决策：在 `S0`（不行动）、`R_swap`（自身门控）与登记的历史策略候选（`H_cv`、`G_direct-MSE`、`SR-error` 及其 `cv_motion16` 变体；`P_del` 与 HOLD 项不在内）之间，按 development 日等权分组 OOF `U` 最大选择，允许完全弃权；各策略阈值按同一整体效用目标选择。不以 `F` 或 `F excess` 最大来选，也不为得到非零分解强迫部署出手。能出手的策略可能经阈值选择退化为全弃权，此时其分解为零、执行条件均值未定义，照实报告。
2. 强制出手诊断：对一个事先指定、独立于主决策的打分器，预先定义关闭弃权门的版本：在每个有合法 swap 的窗口执行该打分器排第一的动作，不设最低动作率。它是次要诊断，回答“若执行其排第一的动作，害处或收益来自哪一步”，不称可部署收益，也不因主策略弃权才临时启用。诊断打分器在看 dev OOF 结果前指定（候选：`G_direct-MSE`，其分数即预测的动作收益；待定）；其余打分器的强制版本只作描述性并列，不再选优。若改为在多个强制版本中选优，须现在写定 dev OOF `U` 规则。门控关闭后每个合法窗口 `g=1`，`D=U−R`，三项恒等式覆盖全部合法窗口。
3. 定义要求：各策略的动作排序独立于其弃权门；打分完全相同的动作按固定破平规则处理（候选：先按 `S0` 中 `o` 的排名，再按 `i` 的候选顺序；待定）；缺特征动作按固定规则处理（候选：该动作不参与排序，若窗口内全部动作缺特征，主策略弃权、强制版本记为 no-op 并披露窗口数；待定）。主策略与强制诊断在确认阶段的动作，须在评价标签生成或揭示前一起封存。
4. 数据总体：倾向用 `development_v2_full` 的 OOF 结果选择，前提是所有候选（含强制版本）都能在 full 的同一合法总体上输出，且缺特征规则已经固定；做不到时，不能让各候选在各自的可用子集上比较 `U`。冻结 `B*` 使用 matched；若改用 full，须在修订中写明，不沿用 matched 后又悄悄换数据。
5. 平局：dev OOF `U` 在预先固定的数值容差内相等时，先取动作率较低者，再按固定候选顺序。容差只依据实际存储精度与计算方式核定（候选 1e−6 mm，待核），不得看到结果后扩大。

阶段边界：公共预测器只在 train 拟合，预算/检查点由 train 内部分组验证选择；selector 和 `H_cv` 阈值均在 development 的预登记 grouped-OOF 程序选择；B confirmation 只评估冻结后的策略，不能再拟合 normalizer、网格、阈值或权重。A 线 confirmation 内 OOF 不是 B 线的独立确认。主决策与强制出手诊断的打分器、阈值、破平与缺特征规则均在 confirmation 前冻结。

**已调/计划调自由度：** `H_cv` 只选择阈值及必要时的折内归一化，不训练 selector 权重；`G_direct`、`SR-error` 等学习型策略还包括模型权重、训练预算/checkpoint、特征/normalizer 与阈值选择；可选 learned donor 另有自身权重和训练来源。所谓“同样机会”只指采用同一预登记的阈值选择程序、网格规模、单轮 grouped OOF、选择准则与 tie-break，不表示各策略的全部调参维度、计算预算或表示能力相同。不同 score 单位仍需预先定义各自数值网格规则。

`P_del` 的当前状态证据是 `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md:194`：“`P_del` 与 larger-K 保留描述性”；其历史操作定义来自旧 Q2，而非 v1.2 新链：`Q2_core_lock.md:57–69`、`implementation_v1/q2_rules.py:18`、`train_select.py:37–42`、`make_actions.py:31–42`、`forward_eval.py:47,95,112`。完整来源与 hash 见 `P_DEL_HISTORICAL_DEFINITION_AUDIT_2026-10-23.md`。正式协议 SHA256 `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`；STAT `a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca`。上一版矩阵 SHA256 `516bba789cc226c80c19fc103bd2c210d3d24db31d3562576fbed29f633a19f3`，保留作历史；V0.2 SHA256 `cf19adec64406192d1e5acd7ee03082cb4603e48f87c82964c9cf224031d377d`，同样保留。
