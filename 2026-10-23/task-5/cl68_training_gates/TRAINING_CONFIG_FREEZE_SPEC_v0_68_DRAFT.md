# AutoBot 训练配置冻结规格 v0.68（草案，待用户批准后由执行方落成登记文件）

对应协议第 152 行与 §3.3。本稿只定规则和来源；每个具体数值由执行方从绑定源码/配置中抄录并附 SHA，**不得凭记忆填写**。产出的六个登记文件（§6）经用户批准后冻结。

## 1. 原则
- 与 10/26 的“冻结原生基线”一致：训练超参数采用 UniTraj commit dea7c744 中 AutoBot 的上游默认配置，逐项抄录登记；只在必须时偏离（§2.3），每处偏离单独登记理由。
- 输入：CL v0.61 合同产出的 H5 + provenance（各批 SHA 在 H5 回执中）；读取用绑定的 `base_dataset.py` c190bd89…；不重排、不重算排序。
- GPU：只在单独授权且 `nvidia-smi` 确认无他人占用时使用；批准前不运行任何 GPU 作业。

## 2. 模型与训练超参数
2.1 抄录项（来自上游 `unitraj/configs/method/autobot.yaml` 与 `configs/config.yaml` 在 commit dea7c744 的值，附文件 SHA）：模型结构参数（d_k、层数、头数、模态数 6 等）、optimizer、学习率、scheduler、warmup、weight decay、梯度裁剪、max_epochs、precision、past_len 21 / future_len 60、max_num_agents 15 / roads 256 / points 20、`remove_outliers=False`（协议 §2.2 第 4 条）。
2.2 停止规则：固定 epoch 数 = 上游默认；不做 early stopping；每 epoch 保存 checkpoint，最终评估用最后一个 epoch 与 dev matched Top-1 ADE 最优的 epoch 各报告一次，**B\* 等选择只按协议 7b 的规则做，本阶段不选优**。
2.3 允许的偏离（各自登记）：batch size 按单卡显存实测取能跑的最大 2 的幂（先用 ≤100 步的 GPU 试跑确定，试跑另批），学习率不随 batch 缩放（登记为偏离并说明）；`load_data_workers` 走 worker patch（已登记）；日志关闭 wandb 等外联。
2.4 种子：三个锁定种子 20261006/20261007/20261008 各训练一次（协议第 267 行），分别评估后平均，不集成、不选优。若用户决定本阶段只跑一个种子，登记为“单种子先行，三种子待补”，结论相应限定。

## 3. 最低可用性参照（协议 §3.3 第 3 条）
3.1 **常速度参照（CV）**：对每个评估目标，取历史窗内最后两帧均有效的位置差除以 0.1 s 得速度 v0（若锚点帧或其前一帧无效，则取最近的两个连续有效帧，并登记其时间差），预测 p(t) = p0 + v0·t，t = 0.1…3.0 s，共 30 帧；Top-1 ADE 按 §4 的掩码计算。无两帧有效者记为参照不可用并计数。
3.2 **简单多模态参照（K=6）**：以 CV 为第 1 模态，其余 5 个模态为 CV 叠加固定的横摆角速度 ω ∈ {+0.1, −0.1, +0.3, −0.3} rad/s（四个）与纵向加速度 a = −2 m/s²（一个，速度降到 0 后保持 0）；概率均匀。minADE@6 按 §4 计算。参数在批准时冻结，之后不得按 dev 结果调整。
3.3 判据原文：dev matched 上 Top-1 ADE 优于 CV；minADE@6 优于 3.2；配对 vehicle-day bootstrap 95% 区间上界 < 0（协议第 147 行）。bootstrap 实现复用 `stat_inference.py`（f102a34b…）的日级配对流程。

## 4. 评分器（+0.1–3.0 s，ego）
4.1 评估总体：dev H5 中 `center_objects_id == metadata.sdc_id` 的记录；评分帧 = 锚点后第 1–30 帧；掩码来自 `eligibility_v1_0_1.py` 第 217–253 行 `ego_evaluation_eligibility` 的 30 帧 `future_mask`（登记为评分权威）。
4.2 指标：Top-1 ADE（模型最高概率模态与真值在有效帧上的平均 L2）、minADE@6、FDE 在最后有效帧；按 vehicle-day 等权汇总（协议第 231 行“多 recording 不得提高该日权重”）。
4.3 实现：独立模块 `ego_scorer.py`，输入为模型输出的 (6, 60, 2) 轨迹与概率、H5 记录的 `center_gt_trajs`/`center_gt_trajs_mask`、锚点身份；只截取前 30 帧；单测含手算用例（全有效、部分有效、末帧无效、模态并列按模态索引最小者）。不改原生 base_model 的 60 帧 ADE（它仍作为训练日志指标）。
4.4 确定性检查（§3.3 第 2 条）：同一输入重复前向 2 次，轨迹最大差 ≤1e-5 m、模态分数差 ≤1e-6、Top-1 槽位相同；在评估入口实现。

## 5. 导入策略、checkpoint 与输出目录
5.1 导入：沿用自写入口加非目标模型占位模块（TRAINING_CONFIG_DRAFT 第 17 行方案），登记 `ENTRYPOINT_DEVIATION_REGISTER.md`：列出相对上游 `train.py` 的每一处偏离与零访问证据。
5.2 checkpoint：保存 model/optimizer/scheduler/RNG/epoch/global_step；每 epoch 一个文件加最近一次原子进度；SIGTERM 时保存；恢复只接受同一 config/data/code hash；输出目录固定为 `P/runtime/train_autobot_v1/<seed>/`，不用 Hydra 自动目录。长期保留按协议第 111 行。
5.3 执行外壳：沿用 H5 的内核约束外壳，Landlock 写域加入输出目录与 `/dev/nvidia*` 设备节点，cgroup 内存上限另定；外壳验证增加一条“容器内可见 GPU 且只能写输出目录”。

## 6. 产出的登记文件（执行方生成，用户批准后冻结）
`RESOLVED_MODEL_CONFIG.json`（全部数值与来源 SHA）、`REPO_LOCK.json`（三个仓库 commit 与 patch 清单）、`ENTRYPOINT_DEVIATION_REGISTER.md`、`REFERENCE_DEFINITIONS.md`（§3）、`CHECKPOINT_AND_OUTPUT_RULES.md`（§5.2）、`ego_scorer.py` + 单测结果；外加 `CONFIG_LOCK_AUDIT.md` 汇总 SHA。

## 7. 待用户决定
- [ ] 超参数沿用上游默认（§2.1）与固定 epoch 不早停（§2.2）
- [ ] 三种子全跑，还是单种子先行（§2.4）
- [ ] CV 与简单多模态参照的定义（§3.1–3.2）
- [ ] 评分器与确定性检查的实现方式（§4）
- [ ] 导入与 checkpoint 规则（§5）
