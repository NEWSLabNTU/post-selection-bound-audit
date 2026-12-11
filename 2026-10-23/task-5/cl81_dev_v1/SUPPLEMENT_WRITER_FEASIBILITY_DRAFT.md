# CL v0.81 P4：dev 专用 ego 补充产物的可行性审查（A5 候选 (ii′)）

状态：**DRAFT_NOT_FROZEN**。只读审查，只给评估。没有改生产代码，没有实现 ego 豁免，没有运行任何写入器。

缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`。

## 依据

所有行号都对下表中的文件。

| 文件 | SHA-256 |
|---|---|
| 绑定原生 `base_dataset.py`（`T5\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\`） | `c190bd89…` |
| 实际执行的插入式 provenance 副本 `base_dataset_provenance.py` | `8eb457b6…` |
| E 写入器 `run_dynamic_autobot_sample.py`（W） | `74afc0e0…` |
| 写入器适配层 `run_full_autobot_h5.py` | `e7f999e0…` |
| `serial_driver.py` | `567968a6…` |
| `d_parent.py` | `1f6d777b…` |
| A5 登记稿 `T5\cl68_training_gates\REGISTRATION_DRAFT_2_2_AND_CLARIFICATIONS_v0_68.md` | 第 14、16 行 |
| `T5\cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md`（`cdf34063…`） | 第 17 行 |
| 评分器草案 `T5\cl80_local_prep\ego_scorer.py` | `af461db3…` |

## 1. 问题

候选 (ii′) 的问题是：在冻结 filter 丢弃 ego 的锚点上，生产写入器（适配层 + 补丁版 base_dataset）能否**只产出 ego 记录、不改其他记录**。

**结论（评估）**：生产写入器**原样不能**做到。冻结 CONFIG 与读取配置都被 SHA 和逐键比较锁住，ego 进入 `tracks_to_predict` 的唯一入口是过滤器或 CONFIG 开关。

做到这一点需要一个新的写入器变体（新 CONFIG 或新入口），属于预处理例外。

已登记的原则（v0.68 A5、v0.79.1 第 17 行）：
- 训练数据不动；
- 须重查样本门控；
- 只补写缺失 ego 的小产物。

## 2. `tracks_to_predict` 的构造处与"ego 豁免"会触及的全部代码点

| # | 位置（c190bd89） | 现状 | 豁免会怎样触及 |
|---|---|---|---|
| 1 | `trajectory_filter` 第 993–1033 行 | 按 summary 逐对象判断，四个条件见下方 | 方案 X：对 sdc 跳过第 1006/1008 行。改的是冻结函数本身，影响所有目标。不只补 ego，不符合"不改其他记录" |
| 2 | `preprocess` 第 318–343 行 | `only_train_on_ego` 为真时（第 318–323 行）`tracks_to_predict = [sdc_track_index]`，不调用过滤器；否则（第 324–332 行）取 `trajectory_filter(ret)` 的返回 | 方案 Y：用上游已有分支，以 `only_train_on_ego=True` 只产 ego。不改源码，但改 CONFIG |
| 3 | W.CONFIG（E 第 40–45 行，`only_train_on_ego: False` 在第 44 行） | 冻结，写入器 SHA `74afc0e0` 锁定 | 方案 Y 需要另一份 CONFIG。`run_full_autobot_h5.py` 第 222–223 行要求读取配置等于 `W.CONFIG`，否则拒绝，所以需要新入口或新写入器版本 |
| 4 | `get_interested_agents` 第 652–680 行 | 锚点步无效（第 660 行）或类型不选中（第 663 行）→ 跳过；空 → `None, []`（第 669–671 行） | 豁免**绕不过**这里。ego 在锚点步无效时仍无记录。这正是 P1(e) 确认外壳要单独记录 `anchor_step` 的原因 |
| 5 | `process` 第 350–461 行 | 每个中心对象一条记录；槽位与 `obj_trajs` 来自全部历史有效对象，不依赖其他目标 | 方案 Y 下 ego 记录的内容，预期与"过滤器保留 ego 时"的同一条记录相同。这是推断，须验证，见 §5 V1 |
| 6 | `postprocess` 第 462–468 行 | `get_kalman_difficulty`、`get_trajectory_type`，逐记录 | 不变 |
| 7 | `process_data_chunk` 第 138 行 | 组名 = `dataset_name-worker-cnt-i`；`dataset_name = batch_id + '_sample'`（E 第 414 行） | 新批号会产生新组名，即新的命名轨迹（`serial_driver.py` 第 51 行 NAMING_TRACE 口径） |
| 8 | provenance 插入（8eb457b6 第 117、124、138、152、156、365、631 行及文末） | 每组一行 provenance：中心 id、槽位 id | 不变；补充产物照样产 `provenance.jsonl`，`slot0_eq_center` 可照查 |
| 9 | 写入器期望（`run_full_autobot_h5.py` 第 256–259 行 `W.build_expectations`；dev 期望 `dev_write_accept` 第 380–383 行：`anchor_count = target_count = expected_ego_training_targets = n`） | dev 期望 = 每锚点 1 个 ego | 补充产物的锚点数改为补写清单的长度，期望为同一份清单。需新的 A / 期望文件与 manifest 子集 |
| 10 | checker `corrected_target_gate.py`（`dee55254…`） | 按期望 A 与身份表核对 | 原样可用，前提是喂入子集期望与子集 manifest（`expected_scene_count` = 子集长度） |
| 11 | `dev_judgement`（`serial_driver.py` 第 417–529 行） | 判定口径：期望 ego ⊆ 实际 | 补充产物需要新的判定：子集内每个 ego 恰一条；非 ego 记录为 0（方案 Y 下应为 0） |

**`trajectory_filter` 的四个条件**（c190bd89）

| 行 | 条件 |
|---|---|
| 1004 | 类型 ∈ {VEHICLE, PEDESTRIAN, CYCLIST} |
| 1006 | valid_ratio ≥ 0.5 |
| 1008 | VEHICLE 的 moving_distance ≥ 2.0 |
| 1010 | 锚点步有效 |

**方案 X 与方案 Y 的比较**
- 方案 X：改冻结过滤器，会让所有场景的目标集合都变。不满足"不改其他记录"。**不建议**。
- 方案 Y：对补写清单中的场景，用 `only_train_on_ego=True` 的 CONFIG 单独跑一遍原生链路，产物只有 ego 记录。
  - 原 dev-v1 产物不动；
  - 训练批不动。

## 3. 输出身份与评分器 H5 映射是否兼容

| 维度 | 评估 |
|---|---|
| 锚点 | `current_time_index = past_len − 1 = 20`（第 315 行），81 帧窗口不变。dev manifest 的 `(recording_id, actual_anchor_timestamp_us)` 可原样用；补充产物 manifest 取其子集（同一场景文件，同一 SHA） |
| track id | `center_objects_id = sdc_id`（dev 中为 `ego`）。回执中 783 项的 `sdc_id` 均为 `ego` |
| slot 0 中心 | provenance 槽位按原生 top-k，中心在 slot 0（dev-v1 回执 `slot0_eq_center_all = true`）。方案 Y 不改槽位逻辑，兼容 |
| 评分器映射 | `ego_scorer.py` 按 `(recording_id, actual_anchor_timestamp_us, model_timestamps_sha256)` 取记录（第 44–46 行），但"真实 H5 字段到输入的映射未实现"（第 8–9 行） |

**评分器需要补的接口**
- 允许两个 H5 来源合并：dev-v1 + 补充产物；
- 同一身份在两源中都出现 → 报错停止；
- 覆盖报告标明每条记录的来源产物。

**掩码核对不变**：权威掩码对 H5 `center_gt_trajs_mask` 前 30 帧（v0.79.1 §5）。

**结论**：身份层面兼容。评分器需加"多源、不得重复"的接口。

## 4. 需要的新产物根、账本任务、合同与审批

### 补写清单

只能是经 P1(e) 确认外壳确认 `EGO_DROPPED`、且 `anchor_step.valid_at_anchor = true` 的 ego。数量未知，在确认外壳运行之前不可知。

- 769 项 `FILTER_SILENT` 不默认属于清单；
- 14 项须先经 R14（待裁定）与确认。

### 产物根（示例名，待裁定）

`P/data/h5/dev-v1-ego-supplement-<版本>`（新目录）。

- 不得落在 `dev-v1-autobot-full`（残留 `c9257f7b…`，不改）；
- 也不得落在任何训练批根。

### 账本任务

- 新 `task_id`（示例 `cl81-dev-v1-ego-supplement`）、`stage=autobot_h5`、新 `component`；
- 走一次 reserve → authorize_write → commit；失败时 hold → close_held（同 `run_dev_batch` 的结构）。

**预占**（`d_parent.batch_reservation`，第 24–30 行，本地计算）

| 目标数 | 预占 |
|---:|---:|
| 783（上界） | 1,206,587,392 B |
| 769 | 1,194,610,688 B |
| 14 | 548,847,616 B |

以上只是上界。**四闸须以实时值复核**，不用 09:07:41 快照。

### 合同

在 v0.74（`b1022060…`，不改）之外另立 dev 专用例外条款，写明：
- 豁免方式：方案 Y；
- 适用清单与其 SHA；
- 不改训练数据；
- 评估总体口径：按 v0.79.1 第 17 行，属覆盖修复而非总体修订。

还须加样本门控重查（v0.68 A5 (ii)）：
- 选一组已在 dev-v1 中有 ego 记录的锚点，以方案 Y 重跑；
- ego 记录须逐字节相等，或按登记容差相等。

### 代码与配置

- 新写入器入口：接受另一份冻结 CONFIG，并绑定其 SHA，只改 `only_train_on_ego`；
- 新驱动子命令或新工具：只跑这一个补充批，不进入串行序列；
- 新配置与部署集。均需另批。

### 审批（各自另批）

1. 补写清单（确认外壳结果）；
2. 合同例外；
3. 代码与配置；
4. 部署与运行；
5. 评分器多源接口。

## 5. 未做而必须先做的验证（只列，不做）

- **V1**：在本地真实场景上比较两条路径的 ego 记录逐字段是否相等：方案 Y（`only_train_on_ego=True`），与原 CONFIG 中过滤器保留 ego 的情形。
  - 本地可用 v0.75 演练用的 6 个 mini-export 场景，补到 81 帧；
  - 是否算"实现"、是否允许在本地做：**待裁定**。
- **V2**：方案 Y 对 `tracks_to_predict.object_type` 写入 `[MetaDriveType.VEHICLE]`（第 322 行）。
  - 需核对 `get_interested_agents` 用的是 `track_infos.object_type`（第 663 行），不是这个字段，因此对 ego 的类型判断不变；
  - 已从源码读到，未测试。
- **V3**：补充产物的 `kalman_difficulty` / `trajectory_type` 由逐记录计算得出，与其他记录无关（第 465、468 行）。已从源码读到，未测试。

## 6. 待裁定

1. 采用方案 Y 还是其他方式；方案 X 不建议。
2. 产物根与 task_id 命名。
3. 补写清单的构成，以及 `anchor_step` 无效的 ego 如何报告（豁免对它们无效）。
4. V1 是否在本地做。
5. 评分器多源接口的形态。
