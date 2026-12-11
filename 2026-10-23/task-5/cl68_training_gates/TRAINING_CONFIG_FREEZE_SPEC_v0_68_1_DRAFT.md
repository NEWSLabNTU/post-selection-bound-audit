# AutoBot 训练配置冻结规格 v0.68.1（DRAFT_NOT_FROZEN，待用户批准后由执行方落成登记文件）

状态：**DRAFT_NOT_FROZEN**。由 CL v0.80 P2 按 v0.79.1（`INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md`，SHA `cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6`）§9 改写。

- 原文件 `TRAINING_CONFIG_FREEZE_SPEC_v0_68_DRAFT.md` 保留不动（SHA `2c0da0f756b15fbf47b1e9711cb002382da6c224424109411ecc02947a5b1605`）。
- 对应协议第 152 行与 §3.3。
- 本稿只定规则和来源；每个具体数值由执行方从绑定源码与配置中抄录并附 SHA，**不得凭记忆填写**。
- 产出的登记文件（§6）经用户批准后才冻结。生成后不自动视为已冻结。

## 1. 原则（未改）

- 与 10/26 的"冻结原生基线"一致：训练超参数采用 UniTraj commit dea7c744 中 AutoBot 的上游默认配置，逐项抄录登记。只在必须时偏离（§2.3），每处偏离单独登记理由。
- 输入：CL v0.61 合同产出的 H5 + provenance（各批 SHA 在 H5 回执中）。读取用绑定的 `base_dataset.py` c190bd89…；不重排、不重算排序。
- GPU：只在单独授权且 `nvidia-smi` 确认无他人占用时使用。批准前不运行任何 GPU 作业。

## 2. 模型与训练超参数

### 2.1 抄录项（按 v0.79.1 §9 改写）

**登记内容**：对上游 `unitraj/configs/method/autobot.yaml` 与 `configs/config.yaml` 在 commit dea7c744 的**全部项**逐项登记：
- **最终解析值**，即运行入口实际使用的值；
- **来源文件 SHA 与行号**；
- **覆盖项**：哪一项被谁覆盖、覆盖前后的值。

**类别**：每项标注三类之一：
- **"上游默认"**；
- **"协议要求"**：past_len 21 / future_len 60、max_num_agents 15 / roads 256 / points 20、`remove_outliers=False`（协议 §2.2 第 4 条）；
- **"偏离-待裁定"**。

**涵盖范围**：模型结构参数（d_k、层数、头数、模态数 6 等）、optimizer、学习率、scheduler、warmup、weight decay、梯度裁剪、max_epochs、precision 等。

**草稿状态**：YAML 抄录只是配置来源草稿，不等于"运行入口最终解析配置已核验"。最终解析值须在入口实现后以实际解析结果核对；核对前该栏标"待核"。

### 2.2 停止规则（按 v0.79.1 §3 改写）

- 固定 epoch 数 = 绑定 commit（dea7c744）上游 AutoBot 默认值（抄录登记）；不做 early stopping。
- 每 epoch 保存 checkpoint。
- **主检查点 = 最后一个 epoch。**
- **dev matched 最优 epoch 作为预登记的补充报告**：密封，其结果与主检查点同时报告，不用于放行。
- B\* 的选择只按协议 7b 的规则做，本阶段不选优。

### 2.3 允许的偏离（未改；各自登记，均待裁定或待试跑）

- **batch size**：按单卡显存实测取能跑的最大 2 的幂。先用 ≤100 步的 GPU 试跑确定，试跑另批。
- **学习率**：不随 batch 缩放，登记为偏离并说明。
- **`load_data_workers`**：走 worker patch（已登记）。
- **日志**：关闭 wandb 等外联。

### 2.4 种子（按 v0.79.1 §3 改写）

- 三个锁定种子 20261006 / 20261007 / 20261008 是研究要求（协议第 267 行）。
- 执行顺序：20261006 先行，用来验证训练、评估与恢复链路；20261007、20261008 为明确的待完成项。
- 三种子层面的结论在三者跑完前不写。
- 各种子分别评估后平均；不集成，不选优。

## 3. 最低可用性参照（协议 §3.3 第 3 条；按 v0.79.1 §4 改写）

**原则**：§3.1–3.2 的旧文字口径作废，改按 v0.79.1 §4 的公式口径，由执行方起草实现并附手算测试，再审后冻结。

**本地实现草稿**：CL v0.80 P4 已起草 `cl80_local_prep\reference_predictors.py` 及其手算单测，状态 DRAFT_NOT_FROZEN。

**公式口径**（v0.79.1 §4 原样摘要；锚点帧 t0 = 历史索引 20，Δ = 0.1 s，评分帧 k = 1…30）：
- **CV**：p0 = p(t0)。
  - 两帧均有效时，v0 = (p(t0) − p(t0−Δ))/Δ。
  - 否则取历史窗内最近的一对连续有效帧，并登记 t0 − t_j。
  - 没有任何一对连续有效帧 → 该窗口"参照不可用"，从模型与参照的**共同评估集合**中剔除并计数。
- **K=6**：
  - 模态 1 = CV。
  - 模态 2–5：ω ∈ {+0.1, −0.1, +0.3, −0.3} rad/s 的闭式圆弧，速度大小不变。
  - 模态 6：a = −2 m/s² 直线减速，在 t = s0/2 停止，之后保持 d = s0²/4。
  - s0 = 0：六个模态全为 p0，单独计数。
  - 六模态概率均匀。
- **参照不可用只定义配对比较子集，不缩小评估总体**。不得经由参照实现暗中完成 A5 的总体修订。
- **最低可用性门使用哪个集合**：在最终评分规则中写明，**待裁定**。审查方建议用参照可用的共同子集，同时报告全名单的覆盖与排除。
- **判据原文**（协议第 147 行）：dev matched 上 Top-1 ADE 优于 CV；minADE@6 优于 K=6 参照；配对 vehicle-day bootstrap 95% 区间上界 < 0。bootstrap 复用 `stat_inference.py`（f102a34b…）的日级配对流程。
- 冻结后不得按 dev 结果调整任何参数。最终冻结仍待坐标 / 时间单位核对与手算测试审查。

## 4. 评分器（+0.1–3.0 s，ego；按 v0.79.1 §5 改写）

### 4.1 接口

旧文"评估总体 = dev H5 中 `center_objects_id == metadata.sdc_id` 的记录"**已删除**。改为：

**输入**
- 输入为登记的评估目标名单，按锚点身份逐条：recording_id、actual_anchor_timestamp_us、model_timestamps_sha256。
- 逐条报告 H5 覆盖（有 / 无记录）。缺失计为覆盖缺口：不静默丢弃，不改变名单。

**权威掩码**
- 按锚点身份从 A 的 `ego_evaluation_eligibility`（`eligibility_v1_0_1.py` 第 217–253 行）取 30 帧 `future_mask`。
- 与 H5 记录的 `center_gt_trajs_mask` 前 30 帧核对。
- 不一致 → 报告并停。不取交集，不退回 H5。

### 4.2 指标与聚合

- **比较口径**：模型与参照在同一目标、同一有效帧上比较。
- **指标**：Top-1 ADE、minADE@6、末有效帧 FDE。
- **聚合**：按协议第 227–229 行照做。
  1. 窗口差值先在 recording 内平均；
  2. 同一 vehicle-day 的 recording 均值再平均；
  3. vehicle-day 等权。
- **最低可用性门的 bootstrap**：配对 vehicle-day bootstrap 复用 `stat_inference.py` 的日级配对流程。
- **配对比较的范围**：只在参照可用子集上进行，报告排除数量与涉及的 recording / day。

### 4.3 实现

- 独立模块 `ego_scorer.py`：只截取前 30 帧；不改原生 base_model 的 60 帧 ADE（它仍作为训练日志指标）。
- 本地实现草稿：CL v0.80 P4 已起草 `cl80_local_prep\ego_scorer.py` 及手算单测，含聚合的不等权与等权对照，用小夹具，状态 DRAFT_NOT_FROZEN。

### 4.4 确定性检查（§3.3 第 2 条；文字未改，补一句语义）

- 同一输入重复前向 2 次：轨迹最大差 ≤1e-5 m，模态分数差 ≤1e-6，Top-1 槽位相同。在评估入口实现。
- 该检查只证明固定评估条件下的重复性，不证明训练或断点恢复能重复得到同一结果（v0.79.1 §5）。

## 5. 导入策略、checkpoint 与输出目录（登记草稿；按 v0.79.1 §3、§9 改写）

### 5.1 导入（未改）

- 沿用自写入口加非目标模型占位模块（TRAINING_CONFIG_DRAFT 第 17 行方案）。
- 登记 `ENTRYPOINT_DEVIATION_REGISTER`：列出相对上游 `train.py` 的每一处偏离与零访问证据。
- 草稿见 `cl80_local_prep\ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md`。

### 5.2 checkpoint

**保存内容**
- model / optimizer / scheduler / RNG / epoch / global_step；
- 每 epoch 一个文件，加最近一次原子进度。

**检查点的使用**
- 主检查点 = 最后一个 epoch；dev 最优为密封补充（§2.2）。
- 恢复只接受同一 config / data / code hash。
- 输出目录固定为 `P/runtime/train_autobot_v1/<seed>/`，不用 Hydra 自动目录。
- 长期保留按协议第 111 行。

### 5.3 执行外壳

- 沿用 H5 的内核约束外壳；Landlock 写域加入输出目录与 `/dev/nvidia*` 设备节点；cgroup 内存上限另定。

### 5.4 需实现证据的项

以下四项现在都没有实现证据，均标"需实现证据"：

| 项 | 状态 |
|---|---|
| SIGTERM 时保存 | 需实现证据 |
| GPU 外壳：容器内可见 GPU 且只能写输出目录（外壳验证 V） | 需实现证据（GPU 外壳 V 测试另批） |
| 输出预算 | 需实现证据 |
| 恢复测试：同一 hash 才接受、断点后继续 | 需实现证据 |

草稿见 `cl80_local_prep\CHECKPOINT_AND_OUTPUT_RULES_DRAFT.md`。

## 6. 产出的登记文件（执行方生成；状态 DRAFT_NOT_FROZEN；用户批准后才冻结）

| 文件 | 草稿位置 |
|---|---|
| `RESOLVED_MODEL_CONFIG.json`：全部数值、来源 SHA、类别 | `cl80_local_prep\RESOLVED_MODEL_CONFIG_DRAFT.json` |
| `REPO_LOCK.json`：三个仓库 commit 与 patch 清单 | `cl80_local_prep\REPO_LOCK_DRAFT.json` |
| `ENTRYPOINT_DEVIATION_REGISTER.md` | `cl80_local_prep\ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md` |
| `REFERENCE_DEFINITIONS`（§3） | 以 `reference_predictors.py` 与手算单测为实现草稿 |
| `CHECKPOINT_AND_OUTPUT_RULES.md`（§5.2） | `cl80_local_prep\CHECKPOINT_AND_OUTPUT_RULES_DRAFT.md` |
| `ego_scorer.py` + 单测结果 | `cl80_local_prep\ego_scorer.py` |
| `CONFIG_LOCK_AUDIT.md`：汇总 SHA | 未生成，待上列各项批准后汇总 |

## 7. 待用户决定（五项，仍待用户签）

- [ ] 超参数沿用上游默认（§2.1，含"协议要求 / 上游默认 / 偏离"三类登记）与固定 epoch、主检查点 = 最后 epoch（§2.2）
- [ ] 种子执行顺序：20261006 先行，另两种子为明确待完成项（§2.4）
- [ ] 参照的公式口径与手算测试（§3），以及最低可用性门使用的集合
- [ ] 评分器接口：名单输入、覆盖报告、权威掩码核对、协议聚合（§4）
- [ ] 导入与 checkpoint 规则（§5），含四项"需实现证据"

---

## 附：改动对照（旧文 → 新文）

旧文件：`TRAINING_CONFIG_FREEZE_SPEC_v0_68_DRAFT.md`，SHA `2c0da0f756b15fbf47b1e9711cb002382da6c224424109411ecc02947a5b1605`（未改）。

| 位置 | 旧文（v0.68） | 新文（v0.68.1） | 依据 |
|---|---|---|---|
| 首部 | "草案，待用户批准后由执行方落成登记文件" | DRAFT_NOT_FROZEN；原文件保留；生成后不自动视为冻结 | v0.80 总规则；v0.79.1 §11 |
| §2.1 | 列出抄录项并"附文件 SHA" | 全部项逐项登记最终解析值、来源 SHA 与行号、覆盖项；区分"上游默认 / 协议要求 / 偏离-待裁定"；YAML 抄录不等于入口最终解析已核验 | v0.79.1 §9；v0.80 派发说明 |
| §2.2 | "最终评估用最后一个 epoch 与 dev matched Top-1 ADE 最优的 epoch 各报告一次" | "主检查点 = 最后一个 epoch；dev 最优为预登记的密封补充，不用于放行" | v0.79.1 §3、§9 |
| §2.3 | — | 未改（加注：均待裁定或待试跑） | — |
| §2.4 | "三种子各训练一次 … 若用户决定本阶段只跑一个种子，登记为'单种子先行，三种子待补'" | 三种子为研究要求；20261006 先行验证链路，另两种子为明确待完成项；三种子结论在三者跑完前不写 | v0.79.1 §3、§9 |
| §3.1 | CV 的文字口径（最后两帧差 / 0.1 s …） | 作废，改按 v0.79.1 §4 公式口径（含最近帧对、登记 t0 − t_j、不可用只定义配对子集），执行方起草实现与手算测试，再审后冻结 | v0.79.1 §4、§9 |
| §3.2 | "ω 四个与 a = −2 m/s² 一个，速度降到 0 后保持 0" | 闭式圆弧公式与减速位移 d(t)，停后 d = s0²/4，s0 = 0 时六模态为 p0 | v0.79.1 §4 |
| §3.3 | 判据原文 | 判据原文未改；另加"最低可用性门使用哪个集合待裁定" | v0.79.1 §4 |
| §4.1 | "评估总体：dev H5 中 `center_objects_id == metadata.sdc_id` 的记录 … 掩码来自 `eligibility_v1_0_1.py` 第 217–253 行" | 删除"评估总体 = dev H5 中存在的 ego"；改为名单输入、覆盖报告、权威掩码与 H5 前 30 帧核对、不一致即停 | v0.79.1 §5、§9 |
| §4.2 | "按 vehicle-day 等权汇总（协议第 231 行 …）" | 按协议第 227–229 行三级聚合；配对比较只在参照可用子集上，报告排除数量与 recording / day | v0.79.1 §5 |
| §4.3 | "输入为模型输出 … H5 记录的 `center_gt_trajs`/`center_gt_trajs_mask` … 单测含手算用例" | 实现草稿位置；单测含聚合的不等权与等权对照 | v0.80 P4 |
| §4.4 | 确定性检查 | 文字未改；补"只证明固定评估条件下的重复性" | v0.79.1 §5 |
| §5.2 | "SIGTERM 时保存；恢复只接受同一 hash；输出目录固定" | 保留为登记草稿；主检查点规则写入；SIGTERM 保存、GPU 外壳、输出预算、恢复测试列为"需实现证据"（§5.4） | v0.79.1 §9 |
| §6 | 产出文件清单 | 同一清单，标 DRAFT 位置与"未生成"项 | v0.80 P3 |
| §7 | 五项待用户决定 | 仍为五项、仍待用户签，措辞随上文调整 | v0.79.1 §9 |
