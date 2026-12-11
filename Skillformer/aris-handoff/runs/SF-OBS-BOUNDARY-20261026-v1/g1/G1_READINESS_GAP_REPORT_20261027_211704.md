# G1 Readiness Audit / 缺口报告

合同：`SF-OBS-BOUNDARY-20261026-v1`。审计时间：2026-10-27 21:17（+08:00）。入口：项目内固定版 `.agents/skills/experiment-bridge/SKILL.md`（ARIS `18bceb3c71c638bef58096274e1c9a6d323dbc0a`），`BASE_REPO=false`、`AUTO_DEPLOY=false`、`SANITY_FIRST=true`、`CODE_REVIEW=true`、`MAX_PARALLEL_RUNS=1`。

**结论：`G1_NOT_READY / PRECONDITION_BLOCKED`。** 14 项 G1 条件中只有 1 项满足（核心合同仍为 v1），3 项部分满足，10 项未满足。preregistration 的 25 个 `unresolved` 字段中有 21 个仍为 `null`，其余 4 个是部分完成、仅有提案或已过期的状态。本次没有写 `freeze_record.json`，没有开启、读取或枚举 B，也没有放宽任何授权。

本报告只是就绪审计，不是冻结记录，也不是实验结果。S1–S4、S6 的合成数据和 mini sanity 数值都不能当作研究证据。

## 0. 审计方式与边界

- 只做本地只读检查：读取合同、计划、tracker、preregistration、execution policy、安全审计、代码审查记录、S2/S4/S6 验证 JSON、P0 账本和 ARIS trace 元数据；对 Windows 与 WSL 源码做 SHA-256 比对；在 WSL 源码目录执行 `GIT_OPTIONAL_LOCKS=0 git rev-parse HEAD` 和 `git status --porcelain`。
- 没有访问实验室服务器、nuPlan DB/cache、future/label、B，也没有使用 GPU、启动训练、使用 queue 或访问外部 API。
- 本次没有调用 reviewer。G1 审计不涉及新增实验代码或部署，所以 ARIS Phase 2.5 不适用。Codex 专用的 `spawn_agent` 机制没有被替换成其它自动调用；所有检查都在本地按清单手工完成，记为 `[local-only]`。
- 执行前复核 `config/execution_policy.json`：SHA-256 `f03215a7ba24b243c22a7b7117baa6a97e98ab381f74d66a9177bf258c7ceb9a`，与封存一致。当前 `formal_training_authorized=false`、`formal_B_access_authorized=false`、`formal_experiment_budget=null`、`formal_test_unlock=false`。

## 1. 现有状态核验（不重复 S1–S6）

| 项 | 核验结果 | 证据 |
|---|---|---|
| 核心合同 | `research_contract.md` SHA-256 `7889bf9a…` 与 `CONTRACT_SEAL.json` 一致；`EXPERIMENT_PLAN.md`、`preregistration.json`、`execution_policy.json`、安全审计、`FINAL_PROPOSAL.md` 均与封存一致 | 本次重算 |
| 封存覆盖 | 137 项中 134 项一致；3 项按预期在封存后更新（`MANIFEST.md`、`EXPERIMENT_CODE_REVIEW.md`、`EXPERIMENT_TRACKER.md`）；`implementation/` 与 `runs/.../s2,s4,s6/` **不在**封存范围 | 本次重算 |
| AMENDMENT | 不存在 `AMENDMENT_REQUEST.md`，也没有新合同版本 | 目录检查 |
| S1 | 本地工程 patch gate PASS（trace 005，same-family provisional）；Windows/WSL 28/28；`formal_ready=false` | tracker、trace 005 meta |
| S2 | PASS（trace 008）；21/21；EarlyFusion CPU 7/7；4 个源文件哈希与验证 JSON 一致 | `s2_local_engineering_verification.json` |
| S3 | PASS（trace 010）；14/14 | tracker、trace 010 meta |
| S4 | PASS（trace 013）；15/15；冻结 VAE CPU smoke；3 个源文件哈希一致 | `s4_local_engineering_verification.json` |
| S6 | BLOCK → PASS（trace 014/015）；11/11；合成 9/9 arm 各 1 次 update；5 个源文件哈希一致，`B_accessed=false` | `s6_local_engineering_verification.json` |
| Windows↔WSL | S1–S4 包、4 个 overlay 文件、S6 包逐文件 SHA-256 一致 | 本次比对 |
| WSL 源码 | HEAD 仍为 `f963a8d0…`，工作区 dirty（porcelain 65 行）；新增了 `analysis/` overlay、`s1–s4` 包、`s6_training/`、`s6_engineering_outputs/` | 只读 git 查询 |
| B 隔离 | `aris-handoff/` 中没有 `B_accessed / formal_B_access / formal_test_unlock / formal_evidence / confirmation_eligible / unseen_b_eligible` 为 `true` 的记录；不存在 S5/S7/S8 产物 | grep |

所有 reviewer 都是 Codex native fresh agent（requested `gpt-6-astra`），实际服务模型身份未返回，属于 **same-family provisional**；reviewer 分数不解锁 G1 或 B。

## 2. G1 条件逐项判定

依据 `EXPERIMENT_PLAN.md` 的 G1 小节和执行顺序第 4 条。依赖类别：**[L]** 本地可做，使用现有授权；**[U]** 需要用户做科学或资源决定，不依赖数据；**[S]** 需要单独、事前、明确的服务器批准；**[F]** 需要正式训练/运行授权与预算；**[T]** G1 之后的 formal-test unlock。

| # | G1 条件 | 判定 | 现有证据 | 具体缺口 → 所需证据 | 类别 |
|---|---|---|---|---|---|
| G1-01 | preregistration `unresolved` 全部有测试前依据 | **未满足** | 25 项中 21 项为 null | 逐项依据见 §3 | U/S/F |
| G1-02 | core 合同仍为 v1 | **满足** | 封存哈希一致，无 amendment | 冻结时重新核对哈希即可 | — |
| G1-03 | 四角色父日志 manifest 冻结 | **未满足** | 容量提案：V0 候选 133 条/36 日；train-side 候选 356 条/94 日；只有提案，没有冻结 | 需要 X-only 预检得到 anchor/window/mask/记录数；用户确认 D0/A/B 比例和 V0 来源；记录级 manifest 及其哈希 | S+U |
| G1-04 | 历史接触范围冻结 | **部分** | 100 条全角色排除和 17 条 B 排除（并集 117）已登记，状态为 `PARTIAL_REQUIRES_FULL_DATASET_HISTORY_AUDIT` | 需要确认旧 VAE、scene ckpt、`z_stats.pt`、cache 在 710 条 recording 上的训练/选择接触范围。无记录时登记为 unknown，旧资产只作探索用途 | U |
| G1-05 | common population 与排除规则 | **未满足** | `common_population_and_exclusion_rule=null` | 规则文本可以先起草 [L]；计数依赖正式 D0/A/B 输入和所有 arm 的预测有效性 | L+F |
| G1-06 | 减少观测 q 的目标对比与多重比较 | **未满足** | `reduced_q_confirmatory_contrasts_and_multiplicity=null` | 合同 C1 明确要求测试前登记。这是不依赖数据的用户决定，最好尽早冻结 | U |
| G1-07 | seed / codec / 网格 / 训练量 | **未满足** | seed、codec 复核、搜索网格、优化器/调度、SmoothL1 beta、joint λ/use_z_norm 全为 null；工程 config 中 `beta=1.0`、`λ=2.0`、`use_z_norm=false` 只是工程示例 | 需要用户决定数值和网格，并以登记的吞吐与预算为依据 | U+F |
| G1-08 | solver 设置 | **未满足** | 算法、超参、Gaussian R、几何中位数容差、强化阶梯共 5 项均为 null；工程实现已有 Adam/L-BFGS 和 Weiszfeld | 合同要求在 V0 上固定，需要合格 codec 和 V0 | F |
| G1-09 | 统计方案 | **未满足** | bootstrap/区间/置信水平/seed-codec 汇总为 null；G 分位与 V/R 分层为 null；S8 代码不存在 | 用户决定区间算法、水平和重复数 [U]；实现并测试 S8 [L]；G 分位数值来自 A [F] | U+L+F |
| G1-10 | 预算 | **未满足** | `budget.json` 的 formal 字段全为 null；`formal_experiment_budget=null`；探测时 5090 已占用 29,625 MiB；`production_training_environment_ready=false` | 需要用户登记 job 数、GPU-hours、单任务/总时限、存储、重试、费用、并发和后端 | U+S |
| G1-11 | 来源合格 | **未满足** | 资产账本中 codec、scene、normalization、cache 的来源均为 unknown | 合同的确认性路线是在 D0/V0 上重建 codec/native/normalization（需要 [F]），或补齐足够的旧资产来源证据 [U] | F/U |
| G1-12 | 必需模块验证通过 | **部分** | S1–S4、S6 本地工程 patch gate 已通过 | ① 正式 S1–S4、S6 尚未在 D0/V0/A 上运行 [F]；② S5 `evaluate_cell_arms`、S7 runner、S8 report、S9 判定代码都不存在 [L]；③ queue 的项目专用 manifest/validator 不存在 [L]；④ S1/S3 patch gate 没有绑定源文件哈希，只能由 mtime 早于 review 时间间接推断 [L] | L+F |
| G1-13 | 原始预测产生过程不依赖 B 未来 | **部分（仅设计层）** | S1 拒绝 future/label 字段；S4 native 起点不含 Y_B（已测）；S6 强制 D0 训练、V0 选择 | 还没有正式 B 推理入口和冻结预测产物，目前无法认证；需要“预测与投影冻结后才读 Y”的实现与测试 | L+F |
| G1-14 | `freeze_record.json`（锁定版本/时间/实际授权/测试数据开放方式） | **未满足** | 文件不存在；`formal_test_unlock=false`；没有按角色的技术读取隔离（合同 §14） | 只能在 G1-01…13 全部满足后写入，并由用户明确授权 B 开放方式 | T |

G1 还需要冻结计划第 4 条列出的对象。目前状态如下：数据清单无；代码快照已过期（见 §4）；选择规则只实现了 V0 记录加权 ADE 规则，数值未定；没有正式 checkpoint；没有 A 动作；投影设置未冻结；统计方案无。

## 3. preregistration `unresolved` 逐项（25 项）

“允许依据”取自合同 §1、§5–§10。任何一项都不得依据 B 指标、B 未来或历史结果中的成功子集。

| 字段 | 当前 | 允许依据 / 所需证据 | 类别 |
|---|---|---|---|
| formal_dataset_manifest | 登记抽取已核验，角色 manifest 待定 | 记录级四角色清单与哈希 | S+U |
| historical_exposure_and_exclusions | 部分 | 旧资产训练数据记录或明确的 unknown 登记 | U |
| D0_V0_A_B_parent_log_manifests | 仅容量提案 | X-only 预检后按整 vehicle-day 确定性分配 | S+U |
| anchor_identity_and_nonoverlap_rule | null | 已捕获 schema 加 X-only 预检；包括 anchor 步长、窗口不重叠、同 recording 多 DB 合并、重复记录处理 | S+U |
| source_snapshot_with_local_changes | 已核验但**过期** | 冻结时重新抓取包含 overlay/s1–s6 的 tree digest | L |
| codec_training_and_selection_provenance | null | D0/V0 重训记录，或有足够来源的独立资产 | F/U |
| normalization_provenance | null | 仅在 D0 上估计的统计量及来源账本 | F |
| codec_ids_and_replication_design | null | 主 codec 与预登记稳健性 codec 的数量和训练方式 | U |
| seed_list | null | 用户决定；数量受预算约束 | U |
| search_grid_each_head_and_equal_budget | null | 预算和实测吞吐；三 head 的网格与等预算口径 | U+F |
| training_updates_optimizer_scheduler_precision | null | 历史事实只能作参考（bs 16、lr 3e-4、70 epochs、AdamW、OneCycle、clip 5、fp32），需按目标 GPU 吞吐登记 | U+F |
| effective_agent_budget_and_masks | null | D0 输入结构（X-only） | S |
| smoothl1_beta_and_reduction | null | reduction 已由计划定为 mean；beta 待用户登记 | U |
| joint_lambda_and_use_z_norm_grid | null | 用户登记，并保留 `use_z_norm=False` 默认 | U |
| K_E_K_M_K_N_n_min_and_input_only_selection | null | D0 的 X 和 A 的输入占用（不含 Y） | F |
| common_population_and_exclusion_rule | null | 规则可以先起草；计数来自正式数据 | L+F |
| G_quantiles_and_V_R_strata | null | 分位水平可先定 [U]；数值来自 A [F] | U+F |
| reduced_q_confirmatory_contrasts_and_multiplicity | null | 纯测试前决定 | U |
| solver_algorithms_hyperparameters_tolerances | null | V0 | F |
| gaussian_R_distribution_and_seed | null | V0 | F |
| geometric_median_solver_and_tolerances | null | 数值精度依据，可用合成数据 [L]，最终在 V0 上确认 [F] | L+F |
| solver_strength_ladder_and_indeterminate_rule | null | V0 | F |
| log_bootstrap_confidence_replicates_and_seed_codec_aggregation | null | 纯测试前决定，另需 S8 实现 | U+L |
| formal_compute_job_time_storage_retry_limits | null | 用户预算和服务器可用性 | U+S |
| test_freeze_record | null | G1 最终产物 | T |

## 4. 本次新发现的工程与登记缺口

这些都不改动核心合同，只记录事实，不自动修复。

1. **代码快照过期。** P0 的 tree digest `406696be…`（2089 项）早于 S1–S6，WSL 工作区现在多了 overlay、s1–s4、`s6_training/` 和 `s6_engineering_outputs/`。G1 必须在冻结时重新抓取快照。
2. **封存范围不足。** `CONTRACT_SEAL.json` 没有覆盖 `implementation/` 和 `runs/.../s2,s4,s6/`，所以这些产物目前没有变更检测。
3. **S1/S3 review 没有绑定哈希。** S2/S4/S6 的验证 JSON 记录了源文件 SHA-256；S1/S3 没有。当前 S1/S3 文件 mtime（22:53–23:04、23:33）早于对应 review 响应（23:07、23:36），与“审过的就是当前版本”相符，但不构成证明。当前哈希：`interface_protocol.py e285a886…`、`mini_adapter.py a4d84ea8…`、`conditional_interface.py b305e851…`。
4. **S6 formal 模式缺少门禁。** `TrainingSpec.validate()` 接受 `mode="formal"`，但不检查 `execution_policy` 授权、角色 manifest 摘要或 codec 来源。目前没有正式 runner，所以还不可触发；正式 S6 之前必须加上 fail-closed 检查。
5. **preregistration schema 尚未覆盖、但 G1 需要的字段。** 以下只是提议，没有写入 preregistration：
   - history 长度：S1 代码已硬编码 2 s past/3 s future，3 s 是合同规定，2 s 尚未登记；
   - 是否使用 cross-fitting 及其 folds（合同 §5 要求测试前登记）；
   - S5 “改善”方向的符号约定（合同 §10）；
   - 参数量/FLOPs/训练用量的记账口径；
   - B 开放方式与读取隔离手段（合同 §14）。
6. **queue 生产路径仍关闭。** F01/F02 补丁自检已通过，但项目专用 manifest/validator 尚未实现，不能作为正式阶段验收。

## 5. 关键路径

G1 不能只靠本地工作通过。它位于正式 S2–S4、S6 之后，而这些步骤依赖 P0 缺口先关闭：

```
P0 缺口 ──► [S] X-only 预检(需单独批准) ──► [U] 角色比例/V0 来源/预算/codec 路线
        ──► 正式 S1 manifest 冻结 ──► [F] D0/V0 上 codec+normalization 重训、S2 cell 拟合、S6 训练与 V0 选择
        ──► [F] A 上 S3 动作、V0 上 S4 solver 设置 ──► S5/S7/S8 代码冻结 ──► G1 freeze_record ──► [T] B 开放
```

与数据无关的 [U] 决定（q 对比与多重比较、bootstrap 方案、seed 列表、beta/λ/use_z_norm、history 长度、codec 复核设计）可以现在提出、由用户决定，越早冻结越能避免分叉路径问题。

## 6. 安全的本地后续步骤

这些都在现有 `local_implementation / local_review_and_planning` 范围内，不访问服务器、不读 B、不用 GPU。每次启动进程前仍需复核 execution policy。

1. **G1 freeze 校验器（fail-closed）。** 定义 `freeze_record.json` schema 和校验器：任一 preregistration 字段为 null、证据路径缺失或哈希不符就拒绝；它永远不能自己置 `formal_test_unlock`。只用合成测试，并走 patch gate。
2. **S6 formal 门禁。** 让 `mode="formal"` 必须同时满足 `formal_training_authorized=true`、角色 manifest 摘要和 codec 来源 ID，否则 fail closed。
3. **按计划补齐 S5/S7/S8 的工程实现。** 包括 `evaluate_cell_arms`（含符号约定测试）、native 配对投影 runner（含“冻结后才读 Y”的测试）、父日志 bootstrap 的记录加权报告。只用合成数据，走 patch gate。这些是计划内模块，不是新增实验。
4. **补哈希绑定。** 为 S1/S3 补写与 S2/S4/S6 同格式的本地验证 JSON，注明哈希是事后记录；扩展 `tools/Update-ContractSeal.ps1` 的封存范围并重新生成封存（变更检测，不是强制）。
5. **queue 项目专用 manifest/validator。** 为 S6 网格编写，只用合成 job 做自检。
6. **只准备、不执行 X-only 内容预检。** 编写有界探针、本地测试和 review，向用户逐字呈现命令、I/O 上限、是否可能生成 map/cache 以及输出位置，等待单独批准。
7. **[U] 决策工作表。** 列出 §5 中不依赖数据的选项，由用户逐项决定；执行者不得代填。

## 7. 保留的约束与负记录

- B 从未为本线正式评分开放，也没有被读取；100 条全角色和 17 条 B 排除继续有效；已反序列化的 pilot cache 不能当作未观察 B。
- 历次初审失败都保留在 trace 中：S1 003 `BLOCK`、004 `INCOMPLETE`；S2 006 `BLOCK`、007 `PASS_WITH_NITS`；S3 009 `BLOCK`；S4 011/012 `BLOCK`；S6 014 `BLOCK`。最终 PASS 分别见 005/008/010/013/015。
- 合成和 mini sanity 的数值（如 S6 的 9/9 有限、S4 objective 0.0）只证明工程连通，不构成 C1/C2 证据。
- schema-only 预检观察到的 DB atime 更新一次，继续如实登记。

## 8. 本次未做

没有修改合同、确认性假设、preregistration 数值或 execution policy；没有新增实验、消融或论文写作；没有访问服务器或 B；没有启动 GPU、训练或 queue；没有更新或重装 ARIS；没有对 WSL 源码 reset、覆盖、commit 或 push。
