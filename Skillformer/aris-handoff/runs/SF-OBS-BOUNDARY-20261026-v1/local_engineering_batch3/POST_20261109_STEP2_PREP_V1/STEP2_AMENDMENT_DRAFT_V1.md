# 第 2 步修订草案：诊断批次之后的正式训练定义（L / Q 两个分支）

**状态：草案，未经用户批准，未经复审。** 本文件不修改合同、预注册或任何 policy 条目，不授权训练或服务器动作。只有用户明确决定之后，才会生成预注册写入包（diff、写入审计、复审），再按既有流程写入。

- 起草：Claude Opus 5.5（Anthropic），2026-11-09。
- 用户指示（2026-11-09，原话）："按顺序开始吧！有需要复审的由我发给codex"。
- 起草时所依据文件的 SHA-256：
  - 预注册 `config/preregistration.json`：`0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524`
  - `AMENDMENT_REQUEST.md`：`8136909d2a4604196032320eea8abe5b8748b260cbff72fb8ad7a88c67235443`，其中 2026-11-08 条目第四节"对第 2 步的已知约束"是本草案的出发点
  - native 模型 v4（含 qk_rms）：`e8b1650681a159e7e76404d704808ab67d386b4a9af0273980a30c871b49a9f5`
  - 训练器 v6：`ad201622a9b3ddc80cde93352b66191831f4dd92865e4f26995eb4ceddf0d922`
- **以原文为准。** 下文引用的登记值都摘自上述文件。凡转述与原文不一致之处，一律以原文为准。

## 一、起草时已经看到的诊断结果（尚未 readback，来自只读监控）

批次 `a4_diagb_task_1109`，截至 2026-11-09 18:44（本地）：

| run | 变体 | head | seed | 结果 | 最佳 V0 ADE（步） |
|---|---|---|---|---|---|
| braw1001 | B | raw | 1001 | 第 10,570 步非有限梯度 | 0.454（7,680） |
| braw1002 | B | raw | 1002 | 第 7,517 步非有限梯度（第 2 次准入；第 1 次在训练前因显存不足退出） | 0.377（6,720） |
| braw1003 | B | raw | 1003 | 第 7,739 步非有限梯度 | 0.515（5,760） |
| bout1001 | B | output_only | 1001 | 第 7,973 步非有限梯度 | 0.405（5,760） |
| bout1002 | B | output_only | 1002 | 第 9,574 步非有限梯度 | 0.387（7,680） |
| bout1003 | B | output_only | 1003 | 运行中 | — |
| L、Q 共 12 条 | | | | 未开始 | — |

- **非有限梯度的位置**：在 raw 的三条中都包括 roadgraph 编码器第 0 层自注意力（in_proj、out_proj、linear1/2、norm1/2）、roadgraph.projection、projection2 和主 encoder blocks.0 的自注意力。braw1001 失败前，注意力 logit 的最大绝对值约为 44，最小熵约为 7e-8。
- **readback 之后才算正式证据。** 上表只是监控时读到的数据。正式的分类、门槛判定和选择以 readback 的验收结果为准（accept v14，第 3.4 节）。
- **第 3.4 节的选择只看 L 和 Q 本身。** B 是对照，不参与选择。

## 二、两个分支共用的事项

1. **U。** 按已登记的 U 规则（`updates_U`，原文不变），用 readback 机械选出的候选中 seed 1001 的 raw 与 output_only 两条前缀计算（工具 `compute_u_v1.py`）。规则中的"stage-2 预算内"由用户的预算决定确定。
2. **规模与预算。** 用户 2026-11-03 的决定（原话）："按目前的路线来吧，不做任何缩减，已保证实验结果和结论的支撑力"。据此保留 codec-2 和完整的三点学习率网格，不启用预注册的预算回退。
   - stage-2 规则（`formal_compute_job_time_storage_retry_limits.decision.stage_2_rule`）要求校准后用实测运行时间估算全网格天数，并由用户确认一次。估算工具见本目录后续交付。
   - 按登记设计，网格规模如下：
     - 主两臂：3 q × 2 head × 3 LR × 3 seed = 54 条；
     - joint_original：3 q × 1 LR × 3 seed = 9 条；
     - codec-2 output_only：3 q × 3 seed = 9 条，使用 codec-1 在 V0 上选出的 LR；
     - 共 72 条 S6 run，另加 codec-2 训练 1 次，需单独批准。
3. **S6 冻结。** formal gate（boundary v15）要求下列 10 项均为 FROZEN 且带 value：
   - `codec_training_and_selection_provenance`
   - `normalization_provenance`
   - `codec_ids_and_replication_design`
   - `seed_list`
   - `search_grid_each_head_and_equal_budget`
   - `training_updates_optimizer_scheduler_precision`
   - `effective_agent_budget_and_masks`
   - `smoothl1_beta_and_reduction`
   - `joint_lambda_and_use_z_norm_grid`
   - `formal_compute_job_time_storage_retry_limits`

   冻结写入单独成包，需要用户批准。其中 codec-1 的值来自 A4 codec-1，前提是已登记复用决定中的五个条件逐条核验通过（清单 `A4_CODEC1_REUSE_FIVE_CONDITION_CHECKLIST_V1.md`）。U 和网格的值来自本修订。
4. **测试集。** 开始 S6 训练不需要解锁 B。B 在 G1 冻结记录（`test_freeze_record`，由用户签署）之后才打开，评分时才用到。
5. **训练器。** A4 运行使用的是训练器 v6（带诊断记录器）。v6 的测试证明，加不加观测，同一 seed 的训练轨迹逐位一致。正式网格沿用 v6 与 native v4，与 A4 的运行定义一致，记录器的节奏也照旧。这一点需要在冻结包中写明。

## 三、分支 L（第 3.4 节选出 L 时）

**训练定义不变。** L 就是已登记的 v5 定义，峰值 LR 为 1e-4，标准注意力，原登记网格本身就包含 1e-4。因此不需要改变 `training_updates_optimizer_scheduler_precision.decision` 中的任何规则。

**需要用户决定：网格。** 诊断结果显示，峰值 3e-4 在两种 head 上都不稳定（B 6 条中已有 5 条失败），1e-3 没有被测过。以下选项供选择：

| 选项 | 主两臂网格 | 依据 | 风险 |
|---|---|---|---|
| **L-a** | [1e-5, 3e-5, 1e-4] | 修订申请第四节举的例子；与原网格同为约 ×3 的间隔；上端是唯一经过验证的点 | 低端两点在同一个 U 下可能欠训练（U 由 1e-4 的 A4 运行决定）；规则 2b 要求反转模式至少在 2 个实际运行的 LR 上成立，欠训练的点可能拉低这一检验的效力 |
| **L-b** | 保持 [1e-4, 3e-4, 1e-3] | 不改网格 | 3e-4 预计大部分失败，1e-3 没有证据；按登记规则，失败的 trial 计入预算；选择基本只会落在 1e-4，敏感性检验 2a/2b 的可用点也会减少。**不推荐** |
| **L-c** | 上端高于 1e-4 的任何组合，例如 [3e-5, 1e-4, 2e-4] | — | 2e-4 等值没有诊断证据；如果要用，需要先做稳定性检查，经用户另行批准，需另算算力 |

- **D2 检查（修订申请第四节）。** 担心的情形是：output_only 在被删掉的高学习率上稳定，而且 V0 明显更好，这时就不能为了救 raw 删掉这些设置。readback 之后，要用 bout 三条的完整结果核对这一条件。按目前监控看到的数据（bout 已有 2/2 失败），output_only 在 3e-4 下同样不稳定，该情形不成立；最终以 readback 结果为准。
- **需要同步的登记值（选 L-a 时；选其他网格时按同样的方式替换）：**
  1. `search_grid...decision.learning_rates`：raw_waypoint 与 output_only_frozen_D 都改为 [1e-5, 3e-5, 1e-4]。
  2. `search_grid...decision.learning_rates.joint_original`：[3e-4] → [1e-4]。理由：joint 与两臂共用同一个 backbone，失稳位置在 backbone，而 3e-4 已经在两种 head 上失稳。joint 在 1e-4 下没有直接证据，见下方"未覆盖的检查"。
  3. `search_grid...decision.budget_fallback_order` 第 2 步："shrink both main-arm grids to [3e-4, 1e-3]" → 网格的上端两点 [3e-5, 1e-4]，规则形式不变。按用户 11-03 的决定，回退不启用，这里只是为了保持一致。
  4. `execution_plan.A4_calibration_pilot` 中的 "(seed 1001, lr 3e-4)"：改为注明 A4 运行就是 L 的 seed 1001 两条（lr 1e-4，事先登记的复用）。
  5. 代码白名单：boundary v15 第 234–237 行目前只接受 [1e-4, 3e-4, 1e-3] 或 [3e-4, 1e-3]，以及 joint == [3e-4]。新的 formal 链需要改为接受新网格，并经过复审。
- **未覆盖的检查（修订申请第四节已经点名）。** 诊断只覆盖 q=full 的 raw 和 output_only。joint_original，以及 ego_map、ego_only 的两臂，在 1e-4 下都没有直接的稳定性证据。可选做法：
  - **(i)** 不另做检查。按登记规则，失败的 trial 记为失败、计入预算并披露。但如果某个 q 的主两臂失败，该 q 的确证对比就算不出来。
  - **(ii)** 网格开始之前，做一次小规模稳定性检查，需要用户另行批准：例如 joint/full、raw/ego_only、output_only/ego_only 各跑 1 个种子，lr 1e-4，跑完 U 步，约 3–4 条，按实测每条 1–1.5 小时。检查结果只作诊断观察，不进入选择。
- **披露。** 修订申请第五节的全部内容，另加：网格下移及其理由（B 对照 6 条的结果）、被删除的调参范围（3e-4、1e-3），以及 A4 运行来自诊断批次的事先登记复用。

## 四、分支 Q（L 未通过、Q 通过时）

- **训练定义改变（架构偏离，必须披露）。** 6 个主场景 encoder 自注意力层改用固定的 QK RMS 归一化：
  - 对每个头的 Q 和 K 做非 affine 归一化，eps 1e-6（`formal_native_model_v4.QK_RMS_EPS`），保留 1/√d_h 缩放，不加可学习温度；
  - roadgraph、decoder、Fourier 嵌入、state encoder 和 dropout 都不改；
  - 所有 head、所有 q（包括 joint_original）一律使用同一定义；
  - 预注册需要新增一个键（例如 `decision.attention`），写明这一定义，以及它与原版架构的偏离。
- **已知的风险。** 失稳位置包括 roadgraph 第 0 层，而 Q 不改 roadgraph。如果 Q 的 6 条全部通过，这一点只是事实记录，不影响选择规则。
- **需要用户决定：网格。** 修订申请第四节写明："正式网格的 1e-3 上端还要另行检查，不能直接认可原网格"。
  - **Q-a**：保持 [1e-4, 3e-4, 1e-3]，网格开始之前先检查 Q 在 1e-3 下的稳定性（两种 head、seed 1001，需另行批准）。
  - **Q-b**：下移为 [3e-5, 1e-4, 3e-4]，上端是经过验证的 3e-4。
- **同步项。** 与分支 L 的同步项 1–5 相同：joint 保持 [3e-4] 并使用 qk_rms，回退第 2 步改为网格的上端两点，A4 描述改为 Q 的 seed 1001 两条（lr 3e-4、qk_rms），白名单同时固定 attention=qk_rms。
- **披露。** 除修订申请第五节外，还要写明：Q 的注意力 dropout 走显式路径，在 GPU 上与融合路径消耗随机流的方式不同（native v4 模块说明已写明）。

## 五、L 和 Q 都未通过

按第 3.4 节的规则：**停止**，向用户报告，不自动增加候选。roadgraph 的失稳证据只作为事实提供，任何新的候选都需要另立修订条目。

## 六、请用户决定（readback 之后）

1. 分支 L：网格选 L-a、L-b 还是 L-c；未覆盖的检查选 (i) 还是 (ii)。
2. 分支 Q：网格选 Q-a 还是 Q-b。
3. 确认规模估算（stage-2 规则），以及按此确定的 U。
4. 批准生成预注册写入包与 S6 冻结包，复审由用户转发给 Codex。

本草案不改变：合同、确证性假设、数据角色、B 的访问规则、种子、U 规则、选择规则、失败记账规则、codec-1 复用条件。
