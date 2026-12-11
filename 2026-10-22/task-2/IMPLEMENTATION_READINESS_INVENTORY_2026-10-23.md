# DRAFT / NOT FROZEN：B 线实现—测试接入盘点（2026-10-23）

状态：`READ_ONLY_STATIC_INVENTORY / NOT_TEST_PASS / NOT_EXECUTION_APPROVAL`。本次未访问服务器、DB、confirmation/sealed 数据，未加载模型或样本，未运行代码。有限检索范围仅含正式 v1.2/STAT/source bindings、`q2_supplement_v3/implementation_v1`（旧 SF/WF）、`outputs/mode_forward_v1/code`（旧 SF/WF）和 `pretraining_readiness_2026-10-21/code`；没有全盘追查。

## 结论表

| 项目 | 静态状态 | 可核实位置与边界 | 现在可接的测试 / 仍缺什么 |
|---|---|---|---|
| signed-response | **只有旧 SF/WF 探索实现，不能当新 Wayformer/AutoBot 正式链** | 旧 Q2 用 `P_swap` 表示 learned swap policy：`make_actions.py:17-39` 加载每 model/fold/seed 权重、对缓存 observable features 打分并冻结 action；`selection.py:6-16` 以正分数 argmax，否则 abstain。该命名、模型域与 v1.2 的 B 线 signed-response 不等价。 | 可借用有限动作表、abstain、action identity 的契约测试；仍缺新模型/K 的正式训练入口、配置/权重 hash、history-only 特征契约和 confirmation 前封存路径。 |
| `G_direct` | **没有可核实实现** | v1.2 与 STAT 只定义候选及 `development_v2_full` 训练边界；上述三个代码根中未定位 `G_direct` 函数、权重、入口或测试。 | 不能接真实路径测试；须等待实现，随后核查标签只用于 development 监督、推理只收 history-only 输入。 |
| `H_cv` | **只有旧 SF/WF 探索实现** | `make_actions.py:10-15,43` 仅用 20 帧 pool/ego/history 计算 CV 最近接近启发式，并映射 `index=o*(N-K)+(i-K)`；`forward_eval.py:109-113` 执行 swap。 | 可把手算有限动作表及索引往返作为新实现夹具；不能证明其适配 Wayformer/AutoBot 的 agent 排序、slot 身份和新 K。 |
| `R_swap` | **只有旧缓存诊断，不是当前正式 PMF 实现** | 旧 `upstream/data.py:96-137` 枚举 `K*(N-K)`，`random_mean_gain=mean(all gains)`；`analyze.py:24,53` 读取旧 reference。未定位“有 legal swap 时只在 legal one-swap 上精确均匀、无 legal 才 no-op”的新 B 线独立入口/登记衔接。 | 可复用 exact mean 的算术测试；仍缺 PMF/no-op 分支、人口覆盖和新模型动作表集成测试。 |
| one-swap 动作执行 | **旧 SF/WF 实现可定位** | `upstream/data.py:96-111` 枚举 flat index，`o,i=divmod(index,N-K)`，执行 `inside o -> outside K+i`；`forward_eval.py:44-47,91-100,109-132` 检查 action count/index、构造唯一 ranks、回放并与缓存值比对。 | 可直接借鉴 identity/slot/rank 契约测试；它仍是旧 SF/WF adapter，不能视为新 Wayformer/AutoBot 正式执行器。 |
| 日级聚合 / 三 seed | **可定位正式前置候选实现，但尚非六项排序分析** | `pretraining_readiness.../stat_inference.py:23-27,50-119` 固定 seeds `20261006/07/08`；逐 window **先平均三个 loss（不做动作/预测集成）**，再 window→recording 均值、同日 recording 等权；非有限 eligible 行 fatal。测试见 `test_stat_inference.py:19-40`。 | 现在可接“seed loss 平均、recording/day 权重、非有限 fatal”测试；输入 schema 只有单一 policy 的 `loss_policy_seed_*`，尚无 H/U/R_swap、ties/constant-NA、六配对 Spearman 或合法-swap敏感性。 |
| 零动作人口 / NA | **语义未闭合** | 旧 `make_actions.py:27-28` 对 `N<=K` 只写 abstain；`forward_eval.py:111,127` 以 S0 保留全部 N。旧 `selection.py:18-22` 声称 step 选择含 `N<=K` utility=0。新聚合器却在 `stat_inference.py:69-74` 直接丢弃 `eligible=false`，其测试明确“不转零”（`test_stat_inference.py:33-35`）。 | 必须在新结果 schema 中区分“监督合格但结构 no-op（H=U=0）”与“无合格窗口/日（NA）”；当前代码不能静态证明符合候选 estimand。 |

## 边界与明显风险

- **标签边界（旧链局部可核实）**：旧 `upstream/data.py:91,120-132` 用 future labels 枚举/评估 gain，但构造策略观察量时显式只保留 `pool, ego, present, history_times, ego_present, skill_eligible` 并断言无 `labels`；冻结 action 的 `make_actions.py:1,29-39` 只读缓存 observable features。就这些函数未发现 future label 直接进入推理打分。但这不覆盖尚不存在的 G_direct/新 signed-response 实现。
- **normalizer 边界（无法验证新链）**：旧训练 `upstream/train.py:95` 只登记 `LayerNorm only`；未定位新 B 线 normalizer fit/transform artifact、fit split 或 hash。因此不能确认它不会吸收 confirmation 信息。
- **action ID/slot 映射风险**：旧链把 feature cube 的平铺顺序与 `o*(N-K)+(i-K)` 强绑定，并在回放时用排序 ranks；新链若 agent/slot 排序不同，复用整数 ID 会静默换动作。必须以 token/slot 身份往返和 oracle 回放作硬门，不能只比较 action 数。
- **聚合接入风险**：现聚合器通过单个 `eligible` 布尔值过滤。若生成器把结构 no-op 写成 `eligible=false`，会把协议要求的零值人口删掉；若把真正无合格窗口写成零，又会把 NA 改为观测值。

## 下一步最小接入顺序

1. 现在即可复用旧 one-swap 的有限动作表、flat-index↔slot/token 往返、S0/no-op 和缓存回放夹具；复用新聚合器的三 seed loss 平均及 recording/day 权重测试。
2. signed-response、G_direct 与新 H_cv/R_swap 实现到位后，再把同一 action schema 接入上述夹具；静态检查 inference 输入不含 future/oracle 字段，并冻结 normalizer fit split/hash。
3. 最后新增六配对 H/U 日级排序层（midrank、零方差 NA、结构 no-op 与无合格日分离）。在此之前，真实路径 readiness 仍为 **PARTIAL / UNVERIFIED**，不是训练或 confirmation 准入。

## 文件指纹（本次读取）

- 旧 Q2：`selection.py` `f7b8abc7...de116`；`make_actions.py` `ba70c254...ce3c`；`forward_eval.py` `5b42f327...ff69`；`upstream/data.py` `ac7fe27e...13fb`；`upstream/train.py` `8be472b5...d0ed`。
- 新统计前置：`stat_inference.py` `f102a34b...89df`；`test_stat_inference.py` `98267360...1a20`。
- 正式协议清单本身未绑定新的 selector 源码；`FROZEN_MANIFEST_V1_2.json` 亦明确 `statistical_implementation_validated=false`。代码存在与旧测试记录均不等价于本轮正式通过。
