# REPORT CL131 阶段 A：种子 2 结束后要跑的工具（本机写好、测好）

- 派发文本 `PROMPT_CL131_post_seed2_tools.md` 的 SHA-256 实测为 `2282c1dfc5b14b625363b7741578110dc06ee6d26c6e738a0392fa96ad619975`，与用户消息一致。
- 本阶段**只在本机工作**：没有连接任何服务器，没有读取 dev、confirmation 或 sealed 的任何内容（也没有列这些目录），没有碰种子 1/2/3。只读了本机已有的报告、代码副本和元数据。
- **阶段 A 已完成，停在这里，等待批准阶段 B**（计划见 `PLAN_PHASE_B.md`）。
- 本机只写了 `T5\cl131_post_seed2_tools\`。
- 标注：【估计】表示推算值；"未找到"表示在本机找过但没有。

## 0. 结论

1. 7 项工具都已写好，位置在 `tools/cl131/`。
   - 用合成夹具做的本机测试 **30/30 通过，连续跑 3 次结果相同**（`test_results/run1–3.txt`）。
   - 夹具不是模仿品：测试直接运行与种子 2 绑定 SHA 完全一致的原生代码，包括 `base_dataset_provenance.py` 8eb457b6…、`common_utils.py` f26f3866…、`types.py` ba698386…、`autobot.py` ab3e1f1e… 和 `base_model.py` 86ff41e6…。本机缺少的 h5py、metadrive、scenarionet、pytorch_lightning、wandb、hydra 只用替身补上了导入，见 `tests/harness.py`。
2. **盲态边界已做成代码里的硬限制，并都有测试**：
   - **H5 白名单**：label-free 步骤只能打开输入字段。请求 `center_gt_*`、`obj_trajs_future_*`、`kalman_difficulty`、`trajectory_type` 时直接抛出 `BlindRefused`。
   - **场景文件**：读入后立刻把每条轨迹锚点之后的帧清零，并且不调用依赖未来的 `postprocess`。测试把场景文件中锚点之后的所有帧随机打乱后，缓存逐字节不变。
   - **dev 打分默认拒绝**：解锁必须同时满足三项——用途一致、短语一致、登记文件 SHA 一致。confirmation 和 sealed 没有任何解锁途径；路径中只要出现这两个名字，工具就拒绝打开。
   - **AutoBot 前向**：只调用 `_forward`，不经过读取真值的 `get_loss`。测试证明它的输出与原生 `forward(batch)[0]` 逐位相同。
3. **有 3 件事阻塞正式运行，需要用户定**（详见第 4 节）：
   - D1：dev 数据只在 243 上，不在 241 上；
   - C5：dev 总体是 2,915 个窗口，但 H5 只有 2,132 个，783 个缺口还没有补齐；
   - D2：eval 前向用哪种 matmul 精度。
   另有几处定义冲突或没写清楚的地方，列在第 4 节。我**没有自己定**，工具都做成了显式参数或照派发文本执行，并在报告中写明。

## 1. 盘点

### 1.1 可复用的已有工具（都按 SHA 引用，没有重写已验证的部分）

| 来源 | SHA | 复用方式 |
|---|---|---|
| `cl100_f3_scorer\ego_scorer.py` | `2c422b83…31c7bb5` | 打分步按 SHA 加载，直接用其中的 `multimodal_metrics`、`ade`、`aggregate`（窗口 → recording → vehicle-day 等权） |
| `cl100_f3_scorer\reference_predictors.py` | `c742eae5…dc6d9bb` | ego_scorer 的依赖，同样按 SHA 核对 |
| `cl61…\base_dataset_provenance.py`（dev H5 的写入器） | `8eb457b6…427b6` | 缓存构建器在服务器上按 SHA 加载它，重算候选行 |
| `cl101_eval_entry\FIELD_MAP_REPORT.md` | — | 确定字段、形状和坐标约定；也据此确认公开的 `forward` 会读取真值，所以要绕开 |
| rev11 `train_entry.py`（种子 2 实际使用，CL128 payload 记为 rev11） | `a93c6010…` | 照它 `install_route_packages` 的做法导入 unitraj，不执行 `__init__`；checkpoint 路径规则见 `entry_checkpoint.py:289`（`epoch=%03d-<branch>.ckpt`）和 `train_entry.py:679` |
| `h5_native_baseline_inputs_draft_v0_5`、`real_candidate_v0_7`、`autobot_native_baseline_h5_candidate_v0_3`、`cl81_dev_v1` | — | 看过；只用了 `real_candidate_v0_7\comparison\autobot_read_config.json`（c99862…，与 dev 构建绑定的读取配置相同）。其余是 H5 生成或合同工具，与本任务无关 |

### 1.2 dev 数据在哪里（全部在 243 上，241 上没有）

| 对象 | 路径（243） | SHA / 体积 | 来源 |
|---|---|---|---|
| dev H5 | `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full/0.h5` | `3b1639a8…944c`，22,508,087,979 B，32,895 条记录，其中 ego 记录 2,132 条 | CL82 §5.1、§6 |
| provenance | 同目录 `provenance.jsonl` | `3ee3a65e…968a` | CL82 §5.1 |
| dev 场景 | `…/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/`（2,915 个 pkl） | 账本提交 11,130,961,920 B | `task_D\config\dev_conversion.actual.json` |
| 场景清单 | `…/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json` | `31a32838…5e75`，本机有副本 | CL82 |
| 窗口清单 | `…/inputs/dev_targets_ego.csv.gz` | `b8437ddb…8b28`，2,915 行，40 个 vehicle-day，146 个 recording，本机有副本 | v4 配置 |
| 241 | 只有训练 H5、环境和 UniTraj 绑定源码树（CL116/CL125 的传输清单里没有 dev） | — | CL116、CL125 |

### 1.3 种子 2 的中间 checkpoint

- 写域：`/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007`（CL128 §6）。
- 文件名：`<output>/checkpoints/epoch=NNN-<branch>.ckpt`，每个 epoch 都会发布一个，SHA 记在 `RUN_LINEAGE.jsonl` 的 `checkpoint_complete` 行里。
- `<output>` 的实际名字本机无法确认，会在 B0 只读看一次。

### 1.4 补充盘点三项（用户补充要求）

**(1) 最终 dev H5 由哪个工具、哪个版本构建**

- 驱动：CL75 driver v4。
  - `serial_driver.py` 567968a6…；
  - 绑定配置 `T5\cl75_driver_v4\stage_b\SERIAL_CONFIG_v4_BOUND.json`，SHA `0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3`；
  - 合同修订 v0.74，SHA `b1022060…f005`。
- 写入脚本：`run_full_autobot_h5.py`，SHA `e7f999e0…3e0f`（本机副本 `cl61_h5_contract\stage0\code\`）。
- 写入代码：`base_dataset_provenance.py`，SHA `8eb457b6…427b6`（服务器路径 `P/code/task_CL75_h5_serial_v4/`），基于 c190bd89 并加了 provenance 旁路记录。
- 配置里的 dev 项：`batch_id dev-v1`、`judgement DEV_EGO_SUBSET`，输出 `…/dev-v1-autobot-full`。
- 读取配置 `autobot_read_config.json`，SHA `c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103`，内容（本机副本已核对）：
  - `masked_attributes = ["z_axis","size"]`
  - `remove_outliers = false`
  - `only_train_on_ego = false`
  - `max_num_agents 15`、`past_len 21`、`future_len 60`、`object_type ["VEHICLE"]`
- **ego 运动过滤：没有豁免。**
  - 8eb457b6 中 `trajectory_filter` 的第 1015 行 `moving_distance < 2.0 and type=='VEHICLE'` 对 ego 同样生效。
  - v4 配置里的 `a_ego_exclusions.json`（069876ae…）登记的是**训练侧**因 `trajectory_filter_vehicle_moving_distance_lt_2m` 被排除的 ego 锚点（69,149 个锚点的清单），它是记录，不是豁免。
  - "ego 豁免"只出现在 `cl81_dev_v1\SUPPLEMENT_WRITER_FEASIBILITY_DRAFT.md`，该文件第 3 行写明"没有实现 ego 豁免"。
  - CL82 §7.3 的计数与此一致：783 个缺 ego 记录的窗口，移动距离全部 < 2.0 m。
  - CL132 把"最终 dev writer 配置"记为本机未找到；上面这份 v4 绑定配置就是它，补充在此。

**(2) 783 个缺失 ego 的处理，dev 评估总体实际有多少个窗口**

- 裁定：`RULINGS_2026-11-03_1640_gates_signoff.md`（ef6b3b19…），落实在 `GATES_SIGNOFF_RECORD_v1.md` 第二节 "A5 甲层"：
  - 评估总体 = 冻结的 **2,915** 个合格 ego 对象，不改成现有 H5 的 2,132 个；783 个记为覆盖缺口；
  - B1 补齐是实施方向，"配置开关不算正确性证明"；
  - 乙层（B1 实现验证、783 项独立确认、dev-v1 残留验收）要在正式评分、dev-best、D2、headroom 之前闭合。
- 现状：在本机 cl1xx 各目录里**没有找到** B1 已实现或已验收的记录。所以截至本地记录：
  - 登记的总体是 2,915；
  - 实际能构造 S0 张量的只有 2,132 个。
- 工具的处理：对全部 2,915 个窗口都给出 N_w 和 L_w（只用场景历史就能算）；其中 783 个标为 `no_h5_record`，不生成张量，也不进入账本。

**(3) dev 场景的航向来源和构建入口是否与训练相同**

- dev 场景由 `task_D\config\dev_conversion.actual.json`（3321a2cb…，10-23 16:35–17:31）记录的转换任务生成，入口是 `task_C_cross_stage_ledger_v1_0/production_entry.py`，SHA `550cc8e0…bfae`。本机副本在 `NewsLab…\research_execution_2026-10-23\task_C\code\`，与 `task_C\SHA256SUMS.txt` 一致。
- 这个入口的转换路径是：
  1. `anchor_81_adapter.build_converted_anchor`，同目录 SHA `96e58bc6…0076`；
  2. 它调用 `anchor_backward_velocity_adapter.convert_nuplan_scenario`，SHA `d1f1f2fb…b7d7`；
  3. 结果字段记 `velocity: backward_difference_actual_sdk_timestamps_v3`（入口第 130 行）。
- 训练用的是 `task_D_v0_27` 的 `production_entry.py`（75451919…）加上**同一对适配器**：`anchor_81_adapter` 96e58bc6、`anchor_backward_velocity_adapter` d1f1f2fb（CL132 G、F 行）。
- 两个入口的差异（本机 diff）只涉及账本、预占和发布记录的接线，`build_converted_anchor` 的调用相同。
- 航向在两个适配器里都没有改写，都来自同一个 `convert_nuplan_scenario`；UniTraj 一侧直接读 `state.heading`。
- **结论：部分确认。** 入口和本机同目录的适配器 SHA 一致，所以航向来源相同。但有两点没有核实：
  - dev 转换记录只绑定了入口 SHA，**没有绑定服务器上当时那两个适配器文件的 SHA**；
  - `convert_nuplan_scenario` 内部调用的上游 ScenarioNet 转换器版本，本机**未找到**。
- 找过的位置：`T5` 全目录（按文件名和 SHA）、`NewsLab…\research_execution_2026-10-23\task_C`、`task_D\config`、`task_D\scripts`、`server_audits\anchor_81_trial`（其中有一个不同的 velocity 适配器 dfd4b3b6，属于试验版本，不是上面两个入口用的）。

## 2. 交付的工具（`tools/cl131/`，`tools_sha256 = 4c4e772b…6c58`，绑定进每个缓存和账本的头部）

| 项 | 文件 | 要点 |
|---|---|---|
| 1 dev 动作输入缓存 | `cache_build.py`、`native_rows.py` | **S0**：直接取 H5 张量（只读白名单字段）。<br>**E_w**：按 SHA 加载 dev 写入器 8eb457b6，把 `max_num_agents` 提到场景的轨迹数，让原生的 `get_agent_data` 输出全部历史有效对象的行，由 `_cl61_slot_rows` 给出对象 ID。这样每一行都经过与 S0 相同的截断后变换，工具不重新 argsort。<br>**T1**：用这些行按 provenance 槽位拼出 S0，与 H5 逐位比较 10 个字段。默认只以 ego 为中心；不一致时退回原生中心集合再比。<br>**N_w** = 历史 21 帧内至少有一帧有效的非目标对象数，**L_w** = max(N_w − 14, 0)；锚点帧无效的候选单独计数。<br>**逐候选特征**（只依赖历史）：锚点帧到 ego 的距离、历史有效帧数、锚点帧是否有效、类型。<br>**ego 运动特征**：锚点速度、历史路程。<br>按窗口分片，每片带 SHA，可续跑。 |
| 2 L_w 计数 | `lw_report.py` | 按窗口、按 vehicle-day 汇总：分布、L_w=0 的份额、Σ K·L_w、按 v0.70 §11 公式的 Σ(1+K+K·L_w)、引擎实际要做的 Σ(1+n_occ+K·L_w)、锚点帧无效候选数。`--counts-only` 只读场景，不需要 H5，种子 2 结束前就能跑。 |
| 3 动作账本 | `ledger.py`、`model_adapter.py`、`semantics.py` | **动作**：S0；每个已占用的非目标槽位一个 D(o)；完整 K×L_w 网格的 R(o,i)。<br>**每个动作存完整输出**：6 个模态 × 60 帧 × 5 个参数（μx, μy, σx, σy, ρ）、模态概率、Top-1（并列时取最小索引）。<br>**动作身份**：窗口、类型、o 的槽位和对象 ID、i 的对象 ID。<br>**动作后输入身份**：槽位 ID 列表的 SHA，加上张量的 SHA。<br>**每个窗口写入前检查**：T1（S0 路径）、T2（每个 D(o) 写回原位后恢复 S0）、T4（身份集合）。<br>**批次**不跨窗口，按固定偏移切分，所以续跑结果与一次跑完逐字节相同（有测试）。<br>**头部**绑定 checkpoint SHA、缓存头、batch、工具 SHA；换了其中任何一项就拒绝写入同一目录。<br>**写入前估体积**，超过剩余空间 10% 就停止。<br>`align()`：校验跨种子的动作身份逐行一致。 |
| 4 打分步 | `scoring.py` | J 取 Top-1 ADE（+0.1–3.0 s，前 30 帧，mm）和 minADE。<br>逐动作输出：D_w(a)、零扩展所需的 G_del / G_swap / G_fill、T6 残差、V1.2 §5.2 的 R_geom / R_switch（及恒等式自检）、模态切换标记。<br>逐窗口输出：H_w（L_w=0 时为 0）、最好的 swap、最大删除收益。<br>按日等权汇总。**dev 默认拒绝。** |
| 5 不变量 | `invariants.py`（T3、T5、置换、批次翻转）；T1、T2、T4 内建在 1 和 3 | 结果无论如何都记录。T6 在打分步里自检。 |
| 6 7b-T 测速 | `speed.py` | 走与账本完全相同的每窗路径；有预热、CUDA 同步、峰值显存；遇到 OOM 即停。外推 dev 用已知的前向总数，confirmation 用 dev 每个 recording 的平均前向数 × 243【估计】。必须给 `--label`（阶段 B 填"与种子 2/3 同机，不作正式测速"）。 |
| 7 预测器质量 | `predictor_quality.py` | ego 部分用账本中的 S0 行；非 ego 部分先对同场景的非 ego H5 记录做 label-free 前向，打分时再连接真值，同样受 dev 开关约束（用途 `predictor_quality`）。按日等权（非 ego 先在窗口内平均）。 |

## 3. 测试（`tests/`，`python -B -m unittest test_cache_semantics test_model_ledger test_scoring_gate`）

只写了能发现真实错误的测试，共 30 项：

- **语义**：删除后压紧、保持原有顺序、尾部补零；替换放进最后一个占用槽；ego 永不被删除；T4 拒绝重复对象或以中心为候选；T2 写回能恢复 S0，写错槽位时能检出；L_w=0 的窗口只有删除动作。
- **缓存**：T1 全部通过；E_w = 候选池 − S0（排除只在未来出现的对象）；S0 里含锚点帧无效的对象；无 ego 记录的窗口只给计数；**打乱未来帧后缓存逐字节相同**；H5 某个元素改动 1e-3 时 T1 能检出；只打开了白名单字段；续跑会跳过已校验的分片、修复损坏的分片，头部不同则拒绝；confirmation 和 sealed 路径被拒绝。
- **模型与账本**：label-free 前向与原生 `forward` 逐位相同；动作数等于 1+n_occ+K·L_w；中断后续跑与一次跑完逐字节相同；续跑会跳过和修复；换 checkpoint 时拒绝写入；体积超限时停止；跨种子对齐。
- **不变量工具能检出真实问题**：依赖槽位顺序的玩具模型会被置换测试标出；有随机噪声的玩具模型会被 T5 标出。
- **打分与开关**：dev 默认拒绝；三种错误的解锁方式都被拒绝；confirmation 和 sealed 没有解锁途径；dev 账本配上非解锁的真值来源时拒绝；在合成数据上 T6 残差 ≤ 1e-6 mm、L_w=0 时 H_w=0、H_w = max(0, max G_swap)；S0 的 J 与 cl100 的 `ade` 独立复算一致；D = R_geom + R_switch；30 帧不全有效的窗口不打分。
- **计数与测速**：从缓存和从场景算出的计数一致，与账本实际的前向数一致；测速外推的算术正确。

**附带观察（不是结果）**：在随机初始化的 AutoBot 上用 CPU 跑合成窗口（`test_results/invariants_cpu_random_init.json`）：

| 测试 | 结果 |
|---|---|
| T5 | 通过 |
| T3（只改完全无效槽位的数值） | 逐位不变 |
| 置换、批次翻转 | **不逐位一致**；xy 差 2.7e-6 至 5.3e-6 m，在 T5 容差 1e-5 以内，Top-1 不变 |

置换和批次翻转的差值离 T5 容差只差约两倍。训练后的权重和 GPU 上的数值，要在阶段 B 实测。

## 4. 需要用户裁定或注意的事项（我没有自己定）

| # | 事项 | 依据 | 工具的当前做法 |
|---|---|---|---|
| D1 | dev 数据只在 243，241 上没有；241 `/mnt/evo` 空间紧，派发文本又禁止往 `/home` 复制大型数据集 | §1.2；CL128 待裁定 1 | 计划建议缓存在 243 上用 CPU 构建，只把小缓存传到 241，见 PLAN D1 |
| C5 | 登记总体 2,915，可用张量 2,132；B1 补齐没有完成 | GATES_SIGNOFF_RECORD 第二节 | 783 个窗口只给 N_w 和 L_w，不进入账本。**正式评分前必须先闭合乙层** |
| D2 | eval 前向的 `float32_matmul_precision`（训练用 `medium`，即 GPU 上 TF32）和确定性设置 | 种子 2 payload `common` | 必填参数，没有默认值；阶段 B 两种都测 |
| C1 | **定义冲突**：V1.2 §4.2 要求在 o 的原槽位原位换入 i；v0.70 §3 要求删除压紧后把 i 放进最后一个占用槽 | V1.2 第 171 行；v0.70 第 32–33 行、§12.3 | 按派发文本要求的 v0.70 §3 执行。v0.70 §12.3 本身注明这是须单独登记的修订项，尚未登记 |
| C2 | **定义冲突**：V1.2 §4.3 规定完整轨迹和 scores 只长期保留 S0、oracle、策略动作和审计样本；派发文本要求存每个动作的完整输出 | V1.2 第 190 行；派发第 1.3 项 | 默认存完整输出（`--store full`），可选只存前 30 帧 xy（`xy30`）。长期保留的规则请裁定 |
| C3 | **没写清楚**：§11 的公式 Σ(1+K+K·L_w) 对每个窗口都算 K 个删除；但 S0 少于 K 个对象的窗口只有 n_occ 个可删；L_w=0 的窗口里删除是不是"动作"，§1 只说"合法动作只有弃权" | v0.70 §1、§11 | 对每个已占用槽位都算 D(o)（取超集，计算便宜）；两种计数都报告。P_del 能否在 L_w=0 的窗口里删除，会影响 Del 的零扩展，请裁定 |
| C4 | R(o,i) 中"最后一个占用槽"的解读 | v0.70 §3 | 有替换的窗口一定满足 N_w > K，所以 S0 是满的；压紧后空出来的是第 14 槽，i 放进这里，成为新的最后一个占用槽。不存在别的合理读法，这里只是注明 |
| C6 | 按 ego 运动状态分层的变量定义没有登记 | 裁定 1306 | 缓存存了锚点速度（obj_trajs 第 35–36 列）、历史路程和有效帧数，分层方式等登记 |
| C7 | 数值上的置换和批次依赖（见 §3），离容差余量小 | — | 账本把批大小绑定进头部，批次不跨窗口，所以同一配置下结果可以复现。同一窗口内不同动作落在不同的批次位置，D 值会带约 1e-6 m 量级的数值噪声 |
| C8 | 航向的服务器端绑定不完整（§1.4(3)） | — | 不影响工具；只影响 ego 训练与评估预处理一致性的证据强度 |

## 5. 交付文件

| 文件 | SHA-256 |
|---|---|
| `tools/cl131/__init__.py` | `989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126` |
| `tools/cl131/cache_build.py` | `fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2` |
| `tools/cl131/common.py` | `26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa` |
| `tools/cl131/invariants.py` | `d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0` |
| `tools/cl131/ledger.py` | `45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5` |
| `tools/cl131/lw_report.py` | `c32f8edd15fe70b4b780a50a6822c97f696490a7e4f06e4dab229d608b601952` |
| `tools/cl131/model_adapter.py` | `24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb` |
| `tools/cl131/native_rows.py` | `a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa` |
| `tools/cl131/predictor_quality.py` | `e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e` |
| `tools/cl131/scoring.py` | `3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231` |
| `tools/cl131/semantics.py` | `ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289` |
| `tools/cl131/speed.py` | `795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2` |
| `tests/harness.py` | `dee6b067d951a4c212b1e780c38ecafc7aadcd3181767918b1e807fe057aeaea` |
| `tests/fx.py` | `dff156bffb52c5777af99f46496038c1e1704712452ebdb27570f177b374b06a` |
| `tests/test_cache_semantics.py` | `6f1b0529611f000ea56a37854bcac85421fcdea3838b7143b44beb23395675cf` |
| `tests/test_model_ledger.py` | `acbe02cf89c334ed35a76f97e7d210535f96431c28f99030191fb221e89ab21d` |
| `tests/test_scoring_gate.py` | `8df83f79f804662fab5f4976afbe2b5e92138e9e9c495accc483f50db5fd6f83` |
| `phase_b/bound_seed2.json`（取自种子 2 payload 的 `bound_source_sha256`） | `f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6` |
| `phase_b/probe_windows.txt`（16 个有 H5 记录的窗口 + 2 个缺口窗口） | `57b54b8225741cfefce7ac1f8b43d303ed57f2355b3ec891521012658d87ae19` |
| `phase_b/probe_windows_h5.txt` | `661562fb786805c3e03b1d077c302a19e1330213aac6d190c311a4542c100c01` |

- `tests/fixtures/` 是绑定源码的本机副本，SHA 与第 1.1 节和第 0 节所列相同。
- 测试运行记录在 `test_results/run1.txt`–`run3.txt`。
- 本报告、`PLAN_PHASE_B.md` 和全部文件的 SHA 汇总在 `SHA256SUMS_CL131_A.txt`。
