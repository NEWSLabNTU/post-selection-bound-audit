# CL107 r8：正式 v3 启动前的本地准备（分两段，只在本地做）

工作目录：`D:\Codex\2026-10-23\task-5\cl107_formal_v3\`。

开工前：
- 核清单 `FINAL_SHA_CL107.txt` 应为 `a6d794b1…`，核下列三份裁定文件的 SHA；
- 整目录备份。

规则：
- 不连服务器；
- rev10、`cl104_repack\`、`cl98_server_test_d0_tools\` 只读；
- s01、s02 的部署目录和证据只读；
- 评估侧登记草稿本轮不动。

本轮依据的裁定（都在 `plan_2026-10-31_first_training\`）：
- `RULINGS_2026-11-08_1100_order_D1.md`（`a808ae189617fa7602243e065a4fb72665aa140fcc7b36ceee7a32b91fac9061`）：三个种子统一用固定的、按根分块的顺序（方案 A）。
- `RULINGS_2026-11-08_1104_workers4.md`（`281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1`）：依据 s01、s02 两次预跑的合并证据，采用 workers 4。
- `RULINGS_2026-10-30_1357_training_config.md`（在 `cl86_training_gate_prep\`，`23f4994a…`）：第 11 行规定主检查点为最后一个 epoch。

## 第一段：现在就做（不依赖签字）

1. **workers 裁定的绑定**
   - 新写 `WORKERS4_RULING_BINDING.json`，字段如下：
     - 裁定文件的路径和 SHA；
     - 被覆盖的两次预跑，每次写 run_id、判定文件路径与完整 SHA、identity 文件完整 SHA。完整 SHA 从 `evidence\prerun_status\read_01\…` 和 `evidence\prerun_status_s02\read_01\…` 读出，并核对与两份读取报告一致；
     - 启动核对以哪一次预跑为准：s02。
   - 改 `check_launch_vs_prerun.py`：判定文件的 state 不是 `workers4_confirmed` 时，只有同时满足以下三条才放行：
     - 传入了 `--workers-ruling PATH SHA`；
     - 该 JSON 点名的 run_id、判定文件 SHA、identity SHA 与当前传入的预跑文件**完全一致**；
     - JSON 里裁定文件的 SHA 与磁盘上的裁定文件一致。

     其余核对一律不变：身份、来源链、根表、配置、冻结标记。
   - 补测试：
     - 有裁定且绑定一致 → 通过；
     - 裁定点名的是另一次预跑 → 失败；
     - 裁定文件内容被改动 → 失败；
     - 不带裁定、state 为 inconclusive → 失败。
2. **顺序偏离登记**：新写 `DEVIATION_TRAINING_ORDER_A.md`。
   - 正文以 CL110 复审 Q4 的建议措辞为底稿（`cl110_order_review\response_01\response.md` 第 260–268 行），把方括号处填成我们的事实：
     - 根内顺序由 `base_dataset.py:528` 生成，使用种子 20261006（`seed_all` 位于 `train_entry.py:665`），已冻结为 manifest `3ffda6be…`；
     - 实际 sampler 为 `SequentialSampler`，`in_order=True`，torch 2.11.0+cu128；
     - 附逐根构成表 `cl110_order_review\ROOT_COMPOSITION.md`（`cfbc99b4…`）；
     - 学习率按 `autobot.py:388` 用 `MultiStepLR`（gamma 0.5），milestones [10,20,30,40,50]，取自 `autobot.yaml:17`；
     - 主检查点依据上面列出的 1357 裁定第 11 行；
     - 705,832 与 705,826 的差异，引用 `plan_2026-10-31_first_training\count_audit\batch_count_audit.json`：`sum_S`、`sum_A`、6 个 class I、`N_match`。
   - 写明以下三点：
     - 上游在 DDP 下是否每个 epoch 重新打乱未核实，本次是单卡 `strategy=auto`；
     - D2（另外两个种子的数据顺序）尚未裁定；
     - 研究结论限定于所用的冻结预测器。
   - **预先写定的诊断**（训练前冻结；结果出来后不得增删，也不得挑选）：
     1. 跑完第 1、2 个 epoch 后，用入口记录的曝光表核对实际取样顺序与 manifest `3ffda6be…` 逐项一致，两个 epoch 的顺序相同，并记录 Trainer 实际使用的 sampler；
     2. 训练结束后，主检查点按 §3.3 最低可用性门判定，参照和阈值都不改；同时按城市和预先定好的日期分段报告 Top-1 ADE 与 minADE@6，附样本数和 vehicle-day 数；
     3. 固定在第 10、50、100 个 epoch 的 checkpoint 上，用同一个诊断总体报告质量，三者全部报告，不拿表现最好的替代主检查点；
     4. 主检查点未通过最低门时，照实报告为失败或弱模型，不用其他 checkpoint 顶替。
     日期分段和诊断总体的具体定义如果需要选择，列出候选后停下报告，不要自行选定。
3. **门 3 签结记录草稿**：新写 `GATE3_SIGNOFF_RECORD_v3_DRAFT.md`。
   - 列出正式 v3 的全部取值，每一项附出处，内容至少包括：
     - seed 20261006；100 个 epoch；batch 128；lr 0.00075，不随 batch 缩放；accumulate 1；32-true；matmul medium；
     - 严格确定性；不做验证；主检查点为最后一个 epoch；保存全部 100 个 checkpoint；
     - `train_shuffle=false`，`drop_last=false`，`strategy=auto`，单卡；`load_num_workers=4`（依据 1104 裁定）；
     - 预算、预占、`run_wait_s`、F8③、F10，以及他人进程策略，与 v2 的差异逐项列出。
   - 偏离清单至少包括：顺序 A、H5 重排及等价补充、workers 4 裁定、单卡 `auto`（相对上游 `ddp`）。
   - 写明以下五项为启动前提：
     - 等价补充已签字；
     - basis 已回填；
     - `check_launch_vs_prerun.py` 已通过；
     - 门 3 已由用户签字；
     - 正式申请 v3 已获批准。
   - 签字栏留空。
4. 测试：只新增第 1 条点名的 4 项，原有 35 项全部重跑。

## 第二段：等用户签字后再做（本轮先不做，只在报告中列出步骤）

用户签好等价补充后：
1. 以 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 的名称存入签字版；
2. 依次重跑 `make_roots_v3.py`、`make_run_formal_v3.py`、`make_config_diff_v3.py`，生成正式 v3 的启动 stdin；
3. 用 s02 的预跑文件、`WORKERS4_RULING_BINDING.json` 和新的启动材料运行 `check_launch_vs_prerun.py`，保存输出；
4. 更新门 3 草稿和正式申请 v3 中的 SHA；
5. 交回审查方。

## 交回
- 新清单的 SHA；
- 本轮 diff；
- `WORKERS4_RULING_BINDING.json` 全文；
- 顺序偏离登记全文；
- 门 3 草稿全文；
- 测试末尾输出；
- 第二段的执行清单。

不申请启动。遇到以下情况先停下报告：需要改 rev10；需要改 `run_formal_v3.py` 的检查逻辑；需要替用户做选择。
