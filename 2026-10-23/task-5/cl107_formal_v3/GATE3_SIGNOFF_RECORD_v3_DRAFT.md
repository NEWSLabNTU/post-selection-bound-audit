# 门 3 签结记录 v3（草稿，2026-11-08，未签字，启动未授权）

本记录列出正式 v3 运行（`formal-s20261006-v3`）的全部取值，每项都附出处，供用户签结门 3。签结门 3 不等于批准启动：启动还需要第 4 节列出的全部前提，并另行批准。

**本记录主要依据的文件：**
| 文件 | SHA-256 |
|---|---|
| `cl107_formal_v3/FORMAL_CONFIG_v3_DRAFT.json`（v3 入口配置，由原规则生成） | `b0822be1e99fb0ea86dba1551d7e5060951b62a18a714d1357171d20a50e2f4d` |
| `cl107_formal_v3/run_formal_v3.py`（启动 runner，`EXPECTED_STDIN_SHA` 已写入） | `4699149ac6b976a89f05876abbd67e6cceffac84ac634b8ccd8c9ffee176d2db` |
| 正式 v3 启动 stdin（`runner_common_cl98.prepare` 本地算出，916,933 B） | `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf` |
| `cl107_formal_v3/T8_ROOTS_V3.json`（根表，20 根 `basis` 已回填，`FINAL_V3`） | `243a50ae0dab46e89e02ba4467e9c69f021c4a09578e5c36753a2ba55f9ebd25` |
| `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`（已签字的冻结等价补充） | `d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6` |
| `cl107_formal_v3/CONFIG_DIFF_v2_TO_v3.json`（v2→v3 共 96 处差异，全部在允许范围内） | `d2607af4d1d56ebb1385f679b23dd7934e894cbf063d7fd8517409e3b2bfdf44` |
| `cl107_formal_v3/LAUNCH_CHECK_VS_PRERUN_S02.json`（启动材料与预跑 s02 的核对结果，`passed: true`） | `a9ca005b1fe22a8fa60b2fcf9a7f8a6b909951a8a7179ff67a30f9ee0451cac9` |
| `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3.md`（正式申请 v3 终稿，待用户批准） | `76c9d2b7bec542fe16eda6aae121794d7b5aa0ffa8833438ea8468d15fdb2480` |
| `cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`（v2 申请，下文简称「v2 申请」） | `943b222c44dcd980ab211456584a2e6970cb4f155de421428c3e92f317cea9a3` |

## 1. 训练取值

| 项 | 值 | 出处 |
|---|---|---|
| seed | 20261006（后续种子 20261007、20261008 另行运行） | v3 配置 `seed`、`seed_policy`；v2 申请 a2 |
| epoch 数 | 100 | `max_epochs`；`autobot.yaml:15`；v2 申请 a1 `target_epochs` |
| batch | 128；每个 epoch 5515 步，最后一批 40 个样本 | `train_batch_size`；v2 申请 a1；`batch_count_audit.json`（`steps_128`、`tail_128`） |
| 学习率 | 0.00075，不随 batch 缩放 | `learning_rate`、`lr_scale_with_batch=false`；`autobot.yaml:16` |
| 学习率调度 | `MultiStepLR`，gamma 0.5，milestones `[10,20,30,40,50]`；适配器 `drop_verbose_keyword_v1` | `autobot.py:388`、`autobot.yaml:17`；`multistep_lr_adapter` |
| 梯度累积 | 1 | `accumulate_grad_batches` |
| 精度 | `32-true`；matmul `medium` | `precision`、`float32_matmul_precision` |
| 确定性 | 严格确定性：`enable_strict_determinism`、`deterministic=True`、`benchmark=False`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、`PYTHONHASHSEED=20261006` | `train_entry.py:663`、`:343`（rev10）；`required_process_env` |
| 验证 | 不做验证：训练期不构建 dev loader，`num_sanity_val_steps=0`，没有依赖验证指标的调度、早停或模型选择 | `cl86_training_gate_prep/RULINGS_2026-10-30_1357_training_config.md`（`23f4994a…`）第 10 行；v3 配置 |
| 主检查点 | 最后一个 epoch（第 100 个） | 1357 裁定第 11 行 |
| checkpoint 保存 | 每个完成的 epoch 都保存，共 100 个；`checkpoint_monitor=null`，不按 dev 指标淘汰 | 1357 裁定第 14 行；`checkpoint_monitor` |
| 读取顺序 | `train_shuffle=false`，`drop_last=false`；顺序 A（固定、按根分块、每个 epoch 相同），manifest `3ffda6be…` | `RULINGS_2026-11-08_1100_order_D1.md`（`a808ae18…`）；`DEVIATION_TRAINING_ORDER_A.md`（`39b04247…`） |
| 运行方式 | `strategy=auto`，单卡 `devices=[0]`，`accelerator=gpu` | v3 配置 |
| `load_num_workers` | 4 | `RULINGS_2026-11-08_1104_workers4.md`（`281c3d77535a396822410f2980fd00bbe33b44783c327d10ec24dc180dbfe6f1`）；`WORKERS4_RULING_BINDING.json` |
| 数据 | 20 个重排后的新根，705,832 个样本；根表 `T8_ROOTS_V3.json`（`243a50ae…`） | 冻结等价补充 v1 签字版（`d847c1c5…`）；申请 v3 a3 |
| 运行身份与路径 | run `formal-s20261006-v3`，exp_name `cl107-formal-v3-s20261006`；部署目录 `…/code/task_CL107_formal_v3`，写入域 `…/runtime/task_CL107_formal_v3` | B.2 裁定；`run_formal_v3.py` |
| 运行性质 | 从头运行，不设 parent，不做 F8② 续跑，不使用旧运行的 checkpoint | 申请 v3 开头 |

## 2. 预算与运行策略（与 v2 逐项对照）

| 项 | v2 | v3 | 是否相同 |
|---|---|---|---|
| 预占 `budget_reservation_bytes` | 4,294,967,296 | 4,294,967,296 | 相同 |
| 子预留（log 1,342,177,280 / save 134,217,728 / recovery 134,217,728 / failure 67,108,864 / verification 16,777,216） | 同左 | 同左 | 相同 |
| 阶段额度 `formal_stage_cap_bytes`（`autobot_training`） | 17,179,869,184 | 17,179,869,184 | 相同 |
| `run_wait_s` | 1,814,400 | 1,814,400 | 相同 |
| F8③ 内存约束 | 无主机内存 cgroup 硬限，内存只作观测，OOM 或非零退出按失败处理 | 同左（受控停止例外见表后说明） | 相同 |
| F10 `gpu_allocator_limit_mib` | null | null | 相同 |
| 他人进程策略 `others_on_card_policy` | `continue_disclose` | `continue_disclose` | 相同 |
| 等卡 `wait.interval` / `wait.limit` | 1800 / 86400 | 1800 / 86400 | 相同 |
| 启动 SSH 限时 | 900 s | 900 s | 相同 |
| `load_num_workers` | 2 | **4** | 不同（1104 裁定） |
| 运行身份、exp_name、部署目录、写入域、控制路径 | v2 的值 | v3 的值 | 不同（新运行） |
| 根表与 `train_roots` 的 `h5_dir` / `train_data_path` / `artifact_sha256` | 旧根 | 新根 | 不同（重排） |
| 批准行 | `批准 CL v0.99：正式运行等卡脱离启动` | `批准 CL107：正式运行 v3 等卡脱离启动` | 不同 |

出处：`run_formal_v3.py` 的 `DECISIONS`（第 23–29 行）和常量；v2 申请 a1；`CONFIG_DIFF_v2_TO_v3.json`。

**F8③ 说明：** 受控停止是「非零即失败」的唯一例外：退出码 12，且状态、完成 epoch、停止事件、checkpoint、lineage、预算核对全部通过（`cl99_formal/job_formal.py` `de7f8d0d…` 第 758 行 `TERMINAL_BY_RC = {0: 'finished', 12: 'controlled_stopped'}`，核对见同文件 `acceptance()`）。受控停止不等于完成 100 epoch，不提供主检查点，也不授权续训。`run_formal_v3.py` 第 29 行记录的内存策略字符串仍写「非零退出按失败处理」，是沿用的历史记录，未改写；以本说明为准。

## 3. 偏离清单

| 偏离 | 内容 | 登记文件 |
|---|---|---|
| 顺序 A | 固定、按根分块、每个 epoch 相同的训练顺序，不同于上游单路径一次全局打乱 | `DEVIATION_TRAINING_ORDER_A.md`（`39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146`）；诊断的日期分段和诊断总体已选定 D-b + P-a（2026-11-08），见 `DEVIATION_TRAINING_ORDER_A.md` |
| H5 重排及等价补充 | 20 个根按训练读取顺序重排；整文件 SHA 改变，内容等价 | `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`（`d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6`，已签字；签字对象为 v1.1 `8e2839f9…`） |
| workers 4 裁定 | 两次预跑的 workers 判定都是 `inconclusive`，由用户裁定采用 workers 4 | `RULINGS_2026-11-08_1104_workers4.md`；`WORKERS4_RULING_BINDING.json` |
| 单卡 `auto` | 上游 `train.py:58` 在非 debug 时用 `strategy="ddp"`（`0deb418f…`）；本次是单卡 `strategy=auto` | v3 配置；`DEVIATION_TRAINING_ORDER_A.md` 第 3 节 |

## 4. 执行启动的前提

1. 冻结等价补充已签字，并以 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 的文件名存档；（已满足，`d847c1c5…`）
2. 20 根的 `basis.sha256` 已回填，并已重跑 `make_roots_v3.py`、`make_run_formal_v3.py`、`make_config_diff_v3.py`；（已满足，根表 `243a50ae…`，stdin `726d2f36…`）
3. `check_launch_vs_prerun.py` 已用 s02 的预跑文件、`WORKERS4_RULING_BINDING.json` 和最终的启动材料运行通过，输出附在批准材料里；（已满足，`LAUNCH_CHECK_VS_PRERUN_S02.json` `a9ca005b…`）
4. 门 3 已由用户签字（本记录）；
5. 正式申请 v3（`FORMAL_RUN_APPLICATION_v3.md`，`76c9d2b7…`）已获批准。

**退出与验收：** 受控停止是「非零即失败」的唯一例外：退出码 12，且状态、完成 epoch、停止事件、checkpoint、lineage、预算核对全部通过（`cl99_formal/job_formal.py` `de7f8d0d…` 第 758 行 `TERMINAL_BY_RC = {0: 'finished', 12: 'controlled_stopped'}`，核对见同文件 `acceptance()`）。受控停止不等于完成 100 epoch，不提供主检查点，也不授权续训。

## 5. 执行义务

1. **顺序核对（第 1、2 个 epoch 完成后执行）：**
   - 把实际运行的「索引 → 身份」manifest 与预先登记的 `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e` 逐行比对，必须一致；
   - 两个 epoch 的曝光行（`exposure_rank0.jsonl`）按这一映射核对，必须一致；只核对两个 epoch 都包含索引 0…N−1 不够；
   - 记录 Trainer 实际使用的 sampler。
2. **随机状态核对：** 核对运行事件中，设种子之后（`seeded` 事件的 `numpy_state_sha256`）与建数据集之前（`shuffle_trace` 的 `numpy_state_before_build`，以及第一次 shuffle 的 `state_before`）的 NumPy 状态相等（`job_formal.py` 第 635–636 行在收尾验收时也查这一项）。预跑省略了模型构建，所以预跑不能代替这项核对。
3. **不一致即停下报告：** 以上任一项不一致，立即停下并报告，不自行处理，不替换顺序，也不更换检查点。

依据：CL111 复审 `cl111_launch_review/response_01/response.md`（`57a331733b8eaeae84c9d219388e7f043934a0d0b7780061e1dcc76ec7b64e6a`）L4。收尾验收的 `identity_problems()` 和 `exposure_problems()` 只确认成员和顺序遍历，不把本次数据集的行顺序与 `3ffda6be…` 比对，所以上面第 1 项是独立的义务，不会被收尾验收代为完成。

## 6. 签字

| 项 | 由用户填写 |
|---|---|
| 签字人 | |
| 日期时间（含时区） | |
| 签字原文 | |
