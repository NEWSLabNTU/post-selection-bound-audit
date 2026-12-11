# G1 用户决策表

合同：`SF-OBS-BOUNDARY-20261026-v1`。日期：2026-10-27。状态：`DRAFT_FOR_USER_DECISION`（空白待填）。

本表只列需要你决定的事项和可选项，执行者没有替你选，也没有写入 `preregistration.json`。表中每个“事实”都来自现有账本、配置或本地工程运行；工程运行结果只说明数值可行性，不是研究证据。

**填写规则**
- 每项勾选一个选项，或写下你自己的方案，可以附一句理由。
- 依据只能是输入结构、V0、吞吐、预算或数值精度。不得依据 B 指标、B 未来，或历史结果中的成功子集（合同 §1）。
- 测试前补齐 preregistration 的空字段不算改题。但如果某个决定会改动冻结核心（研究问题、q、head、四角色、六动作、主指标、证伪规则），必须另走 `AMENDMENT_REQUEST.md` 和新版合同。
- 填完后，我把各项决定连同依据和日期写成新的带时间戳的 preregistration 版本。标为“需证据”的项，先登记规则，数值等证据到位后再填。

**类别标记**
- 【现在可定】不依赖数据，越早冻结越能避免分叉路径；
- 【规则现在可定，数值需证据】；
- 【需证据】依赖 X-only 预检、D0/V0 或吞吐实测；
- 【需批准】涉及服务器、算力或授权。

---

## A. 授权与资源（直接卡住 ARIS Phase 4）

### A1 服务器 X-only 只读预检
- 登记项：`D0_V0_A_B_parent_log_manifests`、`anchor_identity_and_nonoverlap_rule`、`effective_agent_budget_and_masks` 的前置条件｜【需批准】
- 事实：四角色、anchor/窗口、mask、记录数和 cell 占用，都需要读取输入结构；目前只做过一次 schema-only 预检。服务器同时支撑另一条主线。
- 选项：
  - [ ] a. 准备完整方案后交你审批：写清具体文件、查询、I/O 与时间上限、是否会生成 map/cache、输出位置，并附本地测试和复审；**仍不执行**。
  - [ ] b. 暂不准备，先只用 mini 做工程验证。代价：角色、anchor 和 K 都无法冻结。
  - [ ] c. 其他：
- 你的决定：

### A2 正式计算平台
- 登记项：`formal_compute_job_time_storage_retry_limits`｜【需批准】
- 事实：实验室有 1 张 RTX 5090（32,607 MiB），探测时已占用 29,625 MiB、利用率 89%，与另一主线共享；本机 RTX 4050 Laptop 有 6,141 MiB。GPU 租赁目前未授权。
- 选项：
  - [ ] a. 实验室 5090，需你事先协调可用时段。
  - [ ] b. 本机 4050，需先实测显存与吞吐是否够用。
  - [ ] c. 两者分工，例如 4050 做 codec/小 head，5090 做全网格。
  - [ ] d. 其他：
- 你的决定：

### A3 正式预算字段（对应 `preflight/budget.json` 中 formal 下全部为 null 的字段）
- 【需批准】请填写，或写“待吞吐实测后再定”：
  - 后端 `backend`：
  - 总 GPU 小时 `total_gpu_hours`：
  - 单 job 墙钟上限 `per_job_wall_seconds`：
  - 最大并发 `max_parallel_jobs`：（当前 ARIS 政策为 1）
  - job 数上限 `job_count`：
  - 存储上限 `storage_bytes`：（参考：合成 run02 的全量 per-start trace，43 条记录约占 83 MB）
  - 重试次数 `retry_limit`：
  - 费用上限 `cost_limit`：
- 你的决定：

### A4 正式训练的授权方式
- 登记项：`execution_policy.json` 中的 `P0.formal_training_authorized`｜【需批准】
- 选项：
  - [ ] a. 角色冻结、预算登记后，一次性授权整个 S6 网格。
  - [ ] b. 先授权一个最小正式 pilot（例如 1 个 q × 1 个 head × 1 个 seed，只在 D0/V0 上），复核后再授权全网格。
  - [ ] c. 其他：
- 你的决定：

---

## B. 数据角色

### B1 V0 来源
- 登记项：`D0_V0_A_B_parent_log_manifests`｜【现在可定】
- 事实：development 池与 train 池在 recording 和 vehicle-day 上都零交叉。
- 选项：
  - [ ] a. development 池隔离 `test` 命名空间后：133 条 recording / 36 个 vehicle-day。
  - [ ] b. development 池全部：146 / 40，需同时在 B3 放行 `test` 命名空间。
  - [ ] c. 从 train 侧蓄水池按 vehicle-day 划出。
- 你的决定：

### B2 已知暴露的隔离粒度（作用于 train 侧 D0/A/B 蓄水池）
- 登记项：`historical_exposure_and_exclusions`｜【现在可定】
- 事实：100 条全角色排除和 17 条 B 排除都在 train 池内，涉及 42 个 vehicle-day。
- 选项：
  - [ ] a. 只排除 recording（合同最低要求）：全角色可用 464 / 129 日；正式 B 还需再排除 17 条。
  - [ ] b. 只按 recording 排除全部 117 条：447 / 129 日。
  - [ ] c. 排除 117 条后再隔离 `test` 命名空间：419 / 122 日。
  - [ ] d. 排除含任一已知暴露的整个 vehicle-day，并隔离 `test`：356 / 94 日。这是此前提案的推荐方案，理由是降低同日相关风险。
  - [ ] e. 整日排除但放行 `test`：数量尚未计算，需本地重算。
- 你的决定：

### B3 `test` 来源命名空间（477 个 DB）
- 【现在可定】
- 选项：
  - [ ] a. 继续隔离。
  - [ ] b. 放行，并在 manifest 中显式保存来源语义，不从目录名推断用途。
- 你的决定：

### B4 D0 / A / B 的分配规则
- 登记项：`D0_V0_A_B_parent_log_manifests`｜【规则现在可定，数值需证据】
- 事实：此前提案的分配键为 `SHA256("SF-OBS-BOUNDARY-20261026-v1|role-split-v1|" + vehicle_day)`，按城市内 largest-remainder 分配、整 vehicle-day 进入同一角色。
- 比例选项：
  - [ ] a. 先冻结推导规则：由 A cell 最低占用、B 精度下界和 D0 吞吐预算推导比例；数值等 X-only 预检和吞吐数据到位后再算。
  - [ ] b. 现在固定比例，例如 D0:A:B = ___:___:___。提案提醒：这会把统计和计算约束当作已知事实。
  - [ ] c. 其他：
- 分配键与分层：[ ] 采用上述提案 [ ] 修改为：
- 你的决定：

### B5 anchor、窗口不重叠与去重规则
- 登记项：`anchor_identity_and_nonoverlap_rule`｜【规则现在可定，具体可行性需 X-only 预检】
- 事实：每条记录是 2 s 历史加 3 s 未来，10 Hz。mini 前 32 条记录里有 7 对窗口重叠。
- 窗口选项：
  - [ ] a. 整窗不重叠：同一 recording 内相邻 anchor 间隔不小于 5 s。
  - [ ] b. 只要求未来段不重叠：间隔不小于 3 s，历史可以重叠。
  - [ ] c. 允许重叠，只靠父日志 bootstrap 处理相关性。注意：合同规定重叠窗不得冒充独立样本，而且长日志在记录加权估计中的权重会变大。
- 去重：同一 recording 的多个 DB 片段合并后按 (recording, anchor 时间戳) 去重。[ ] 确认 [ ] 修改为：
- 你的决定：

### B6 历史长度（preregistration 尚无此字段，需新增）
- 【现在可定】
- 事实：现有配置 `PAST_TIME_HORIZON=2`、`NUM_PAST_POSES=20`；S1 代码已按 2 s 硬编码。
- 选项：
  - [ ] a. 2 s / 20 帧，与现有配置一致。
  - [ ] b. 其他长度：___。需要修改 S1 代码并重新复审。
- 你的决定：

### B7 cross-fitting（新增字段，合同 §5）
- 【现在可定】
- 选项：
  - [ ] a. 不使用：A/B 一次性划分。
  - [ ] b. 使用 k 折，k = ___。每折都要重新拟合 A 动作和校准统计，S3–S5 的算力约变为 k 倍。不得在看过 B 后互换 A/B。
- 你的决定：

### B8 旧资产的历史接触
- 登记项：`historical_exposure_and_exclusions`｜【现在可定】
- 事实：旧 VAE、scene checkpoint、`z_stats.pt` 和 cache 的训练与选择角色在资产账本中均为 unknown。
- 选项：
  - [ ] a. 接受“来源未知”，确认性路线全部重训，旧资产只用于探索或兼容性检查。
  - [ ] b. 先补查旧资产的训练清单（需要你或实验室提供记录），补齐后再决定。
- 你的决定：

---

## C. Codec 与归一化

### C1 Codec 与归一化路线
- 登记项：`codec_training_and_selection_provenance`、`normalization_provenance`｜【现在可定】
- 合同约束（§5）：无法补证时，确认性实验必须在 D0/V0 上重新建立可追溯的 codec，或找到来源足够的独立资产。
- 选项：
  - [ ] a. D0 上重训 VAE、V0 上选择，z 统计只在 D0 上估计。需要正式训练授权和预算。
  - [ ] b. 补齐旧 VAE 的来源证据后复用。
  - [ ] c. 旧 VAE 只做探索，确认性结论等待路线 a。
- 你的决定：

### C2 Codec 数量与稳健性复核
- 登记项：`codec_ids_and_replication_design`｜【现在可定】
- 合同约束：多个 codec 只能作为预登记的稳健性复核，每个 codec 内各 q 配对；不得从 B 挑最好的 codec；同一次训练的 last/best 不算独立复核。
- 选项：
  - [ ] a. 只用 1 个主 codec。
  - [ ] b. 1 个主 codec 加 k 个稳健性 codec（不同 seed 重训），k = ___。latent head 的 job 数约变为 (1+k) 倍；raw 可以复用。
- 你的决定：

### C3 Codec 训练配方
- 【规则现在可定】
- 事实：旧 VAE 为 latent 8 维、输出 30×2；旧训练脚本的超参尚未登记。
- 选项：
  - [ ] a. 沿用旧 VAE 架构，并从旧训练脚本登记超参（需我做只读核查后列出）。
  - [ ] b. 重新登记一套配方：
- 你的决定：

---

## D. S6 三 q × 三 head 训练

### D1 seed 列表
- 登记项：`seed_list`｜【现在可定，个数受预算约束】
- 事实：S6 已实现显式 seed，三个 head 使用相同的配对 seed。
- 个数：[ ] 3 [ ] 5 [ ] 其他：___
- 具体整数：___，___，___
- 你的决定：

### D2 各 head 的搜索网格与“等预算”定义
- 登记项：`search_grid_each_head_and_equal_budget`｜【现在可定，规模受预算约束】
- 合同约束：所有试验（包括失败的）都计入预算。证伪条件 2：如果合理且预先登记的 output-only 调参消除了反转，就不能保留正向结论。
- 选项：
  - [ ] a. 不搜索，三个 head 用同一组固定超参。
  - [ ] b. 每个 head 用同样大小的小网格（例如学习率 3 档：___），按 V0 记录加权 ADE 选择。
  - [ ] c. output-only 的网格不小于 raw 的网格，具体为：
- 等预算口径：[ ] 相同试验数 × 相同更新步数 [ ] 其他：
- 你的决定：

### D3 训练量、优化器与精度
- 登记项：`training_updates_optimizer_scheduler_precision`｜【规则现在可定，数值需吞吐】
- 历史事实（尚未批准为新协议参数）：batch 16，lr 3e-4，70 epoch，AdamW（weight_decay 1e-4、eps 1e-4），OneCycleLR，梯度裁剪 5，fp32。原入口用动态时间 seed，并按混合 `val_loss` 选 checkpoint；新入口已改为显式 seed 加 V0 记录加权 ADE。
- 选项：
  - [ ] a. 沿用上述历史设置。
  - [ ] b. 优化器沿用，更新步数按目标 GPU 的吞吐和预算换算（需实测）。
  - [ ] c. 其他：
- 你的决定：

### D4 SmoothL1
- 登记项：`smoothl1_beta_and_reduction`｜【现在可定】
- 事实：reduction 已由计划固定为 mean，两个主比较臂必须完全一致；历史默认 beta = 1.0。
- beta：[ ] 1.0 [ ] 其他：___
- 你的决定：

### D5 joint_original 头
- 登记项：`joint_lambda_and_use_z_norm_grid`｜【现在可定】
- 事实：历史 `traj_loss_weight` 为 2.0；`use_z_norm` 源码默认 False，但现有 JSON 为 True。合同要求显式记录，并保留 False 默认与归一化选项。
- λ：[ ] 2.0 [ ] 网格：___
- use_z_norm：
  - [ ] a. 只跑 False。
  - [ ] b. False 和 True 都跑，joint 的 job 数翻倍。
- 你的决定：

### D6 有效 agent 与地图预算
- 登记项：`effective_agent_budget_and_masks`｜【部分需证据】
- 事实：现有配置为 `NUM_AGENTS=19`（加 ego 共 20）、`LANE_NUM=60`、`ROUTE_LANES_NUM=10`、`CROSSWALKS_NUM=5`、`QUERY_RADIUS=100 m`。
- 选项：
  - [ ] a. 沿用现有配置。
  - [ ] b. 按 D0 输入结构调整（需 X-only 预检）。
- 你的决定：

### D7 参数量与 FLOPs 记账（新增字段）
- 【现在可定】
- 选项：
  - [ ] a. 参数量加每步解析 FLOPs。
  - [ ] b. 参数量加 profiler 实测 FLOPs。
  - [ ] c. 只报参数量和更新步数。
- 你的决定：

---

## E. Cell 与 S5 评分

### E1 K_E / K_M / K_N / n_min 的选择规则
- 登记项：`K_E_K_M_K_N_n_min_and_input_only_selection`｜【规则现在可定，数值需 D0/A 输入】
- 合同约束（§6）：只能依据输入结构、中心稳定性和测试前的校准占用；不得用 Y、V0 误差或 B 指标。
- K 的规则：
  - [ ] a. 在候选 K 中，按 D0 输入的多次重启中心稳定性选择。
  - [ ] b. 直接固定：K_E = ___，K_M = ___，K_N = ___。
- n_min：
  - [ ] a. 固定为 ___。
  - [ ] b. 由 B 精度下界推导（需 A/B 的输入计数）。
- 你的决定：

### E2 高/低 G 分组
- 登记项：`G_quantiles_and_V_R_strata`｜【现在可定】
- 事实：当前工程实现是每个有效 A cell 等权、numpy 线性分位，高 G 判定为 `G > 阈值`，G 全部并列时视为无信息。复审已指出这些规则必须登记。
- 分位点：[ ] 中位数 [ ] 上下三分位（中间组剔除） [ ] 其他：
- 范围：[ ] 全局 [ ] 在 V/R 层内
- 分位权重：[ ] 每个 cell 等权 [ ] 按 A 占用加权
- 并列与阈值规则：[ ] 确认现行规则 [ ] 修改为：
- 你的决定：

### E3 V/R 分层
- 【现在可定】
- 选项：
  - [ ] a. 不分层，只在连续回归中控制 V、R。
  - [ ] b. V、R 各按中位数二分，共 4 层。
  - [ ] c. V、R 各三分位，共 9 层。注意每层的有效 cell 数会变少。
- 你的决定：

### E4 层间合并权重
- 【现在可定】
- 选项：
  - [ ] a. 按层内记录数加权。
  - [ ] b. 各层等权。
  - [ ] c. 不合并，只报告各层结果。
- 你的决定：

### E5 共同总体与排除规则
- 登记项：`common_population_and_exclusion_rule`｜【现在可定】
- 合同约束（§6）：比较前冻结所有 q 和 arm 的公共有效记录及排除原因。
- 事实：当前 S8 用每个比较各自的交集，已标为未登记的工程选择。
- 选项：
  - [ ] a. 以全部 q × head × seed × codec，加上 S5 与 S7 都有效的记录交集作为唯一主总体。
  - [ ] b. 每个比较用各自的交集。
  - [ ] c. a 为主总体，b 作为补充报告（不替代主结论）。
- 你的决定：

### E6 “改善”的符号约定
- 新增字段，合同 §10｜【现在可定】
- 事实：已实现并测试的约定是 `x_minus_y = metric(x) − metric(y)`，负值表示 x 误差更小；C2 的恢复量 p−b 越大，越支持“b 相对 p 有更大恢复”。
- 选项：
  - [ ] a. 确认。
  - [ ] b. 改为：
- 你的决定：

---

## F. 求解器（合同 §8 要求在 V0 上固定，这里先定规则）

### F1 算法族
- 登记项：`solver_algorithms_hyperparameters_tolerances`｜【规则现在可定】
- 选项：
  - [ ] a. 在 V0 上比较 L-BFGS 与 Adam 后选定一个主算法。
  - [ ] b. 固定 L-BFGS，Adam 只做对照报告。
- 你的决定：

### F2 容差与步数的确定方式
- 【规则现在可定，数值需 V0】
- 工程事实（仅说明可行性）：合成 run01 用 25 步、容差 1e-9/1e-6，在 float32 下没有任何投影收敛；run02 用 150 步、1e-7/1e-4 时大多数投影收敛。
- 选项：
  - [ ] a. 在 V0 上按阶梯取“结论不再随加强而改变”的最小设置。
  - [ ] b. 直接固定：步数 ___，目标容差 ___，梯度容差 ___。
- 你的决定：

### F3 Gaussian 起点
- 登记项：`gaussian_R_distribution_and_seed`｜【规则现在可定】
- 合同约束：R 不是总起点数；cell 的总起点数为 n_c+R+2，native 为 R+2。
- 分布：[ ] N(0, I)，即 VAE 先验 [ ] N(μ_A, Σ_A)，由 A 的 posterior 估计
- R：[ ] 8 [ ] 32 [ ] 由 V0 阶梯决定
- seed：___
- 你的决定：

### F4 加强阶梯与 indeterminate 规则
- 登记项：`solver_strength_ladder_and_indeterminate_rule`｜【规则现在可定】
- 选项：
  - [ ] a. 两级阶梯（R ×4、步数 ×4）。在 V0 上，若较强一级使最好目标值变化超过 δ，或改变某个 cell 的 G 组别，则该 cell 标为 indeterminate；δ 按数值精度定为 ___。
  - [ ] b. 其他：
- 你的决定：

### F5 几何中位数
- 登记项：`geometric_median_solver_and_tolerances`｜【现在可定】
- 工程事实：S3 默认的 1e-9 / 1000 次在合成数据上每个 cell 有 2–5 个时间步不收敛；1e-7 / 20000 次时全部收敛。
- 容差 / 最大迭代：[ ] 1e-7 / 20000 [ ] 其他：___
- 非唯一（共线、偶数点）时：[ ] 取线段中点（当前实现）并计数 [ ] 标为 indeterminate
- 你的决定：

---

## G. 统计（越早冻结越好）

### G1 确认性对比与多重比较
- 登记项：`reduced_q_confirmatory_contrasts_and_multiplicity`｜【现在可定】
- 合同约束（C1）：预测是 Δ_full < 0，并且在预先指定的减少观测条件下 Δ_q > 0；三个 q 都必须运行和报告；不得在看过 B 后挑选发生反转的条件。
- 目标减少观测条件：[ ] 只 ego_only [ ] 只 ego_map [ ] 两者都作为目标
- Δ_full < 0 与 Δ_q > 0 的组合：
  - [ ] a. 两者都须成立（intersection-union，不需额外校正）。
  - [ ] b. 其他：
- 若两个 q 都是目标：
  - [ ] Bonferroni：任一成立即可，区间水平校正为 1 − α/2（已实现）。
  - [ ] intersection-union：两者都须成立（已实现）。
  - [ ] Holm（需补代码）。
- 区间：[ ] 双侧区间看是否排除 0 [ ] 单侧
- 你的决定：

### G2 Bootstrap
- 登记项：`log_bootstrap_confidence_replicates_and_seed_codec_aggregation`｜【现在可定】
- 已固定：重抽样单位是父日志，估计量是记录加权均值。
- 区间算法：[ ] percentile（已实现） [ ] BCa（需补代码） [ ] basic（需补代码）
- 置信水平：[ ] 0.95 [ ] 0.90 [ ] 其他：___
- 重抽样次数：[ ] 2000 [ ] 10000 [ ] 其他：___
- bootstrap seed：___
- 你的决定：

### G3 跨 seed / codec 汇总
- 【现在可定】
- 合同约束：不能只凭一个有利的 seed 或单个 checkpoint 下结论。
- 选项：
  - [ ] a. 先算各单元的记录加权均值，再取平均；所有单元共用同一次父日志重抽样（已实现）。
  - [ ] b. 按 seed 分别报告，并要求方向一致。
  - [ ] c. a 为主，b 必须同时报告。
- 你的决定：

---

## H. B 的开放与冻结

### H1 B 目标的开放方式（新增字段，合同 §14）
- 【现在可定】
- 事实：目前没有按角色的技术读取隔离；S5/S7/S8 的 formal 模式在代码中一律锁定。
- 选项：
  - [ ] a. G1 冻结记录写入之前，B 目标不进入执行环境；冻结后一次性导入，并记录哈希。
  - [ ] b. B 目标放在单独的只读位置，评分入口先校验冻结记录。
  - [ ] c. 冻结后由你本人执行 B 评分命令。
- 你的决定：

### H2 冻结记录的签署
- 登记项：`test_freeze_record`｜【现在可定】
- 选项：
  - [ ] a. 由你本人确认 `freeze_record.json` 后才开放 B。
  - [ ] b. 其他：
- 你的决定：

---

## 建议的填写顺序（只是排序，不是推荐选项）

1. **现在就能定、并直接影响证伪判定的**：G1、G2、G3、E5、E6。
2. **现在就能定的设计项**：B6、B7、B8、C1、C2、D1、D2、D4、D5、D7、E2、E3、E4、F1、F3、F5、H1、H2。
3. **授权与资源**：A1–A4，以及 B1–B3。
4. **证据到位后再填数值**：B4、B5、C3、D3、D6、E1、F2、F4。
