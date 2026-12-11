# CL v0.99 正式训练入口适配与作业工具：本地开发提示（草稿 v0，待用户批准派发）

- 依据：PRETRAINING_DECISION_PACK_v6.md 第二节（F7、F8①②、F10、正式阶段、受控停止各行）；RULINGS_2026-11-02_1423_stop_F1facts.md 第一部分（受控停止原文）；RULINGS_2026-11-02_1410_decision_pack_v1.md；训练数据身份冻结 TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md（ea217f1d…）；T8 交付 tpack_t8r2（T8_ROOTS_FINAL.json 8b6c1a8a…）；rev9（tpack_t7r1/rev9/src）。
- 范围：只做本地开发、本地测试与本地列示，一次做完、集中交付；不连接服务器，不部署，不放置停止文件，不改账本。正式运行、停止请求、恢复、账本变更各自另批。
- 与 WK 并行：不依赖 WK 结果。`load_num_workers` 作为配置字段保留，取值由用户在 WK 之后裁定；本地测试覆盖 0 和至少一个大于 0 的值。

## 1. 入口 rev10（以 rev9 为底，改动最小、逐项登记）
[已核 rev9] `run_phase=formal` 一律拒绝（entry_config.py 第 495、519 行）；F 阶段字段 `first_seed_lineage_sha256`、`preregistered_recovery_reasons`、`formal_stage_cap_bytes` 保持 pending；`max_epochs` 固定 100 并核解析值；checkpoint 为 `save_top_k=-1`、`every_n_epochs=1`（entry_checkpoint.py 第 235–236 行）。

1. 开放 formal 分支，但只在配置绑定了一份正式运行申请（路径＋SHA）时开放；未绑定则仍按现行规则拒绝。server_test 分支行为与字节语义不变。
2. formal 必须填齐全部 F 阶段字段，任一 pending 即拒绝；`preregistered_recovery_reasons` 取 F7 的三类有证据恢复原因（原文照录，不扩写）。
3. 数据与顺序：20 个冻结根，身份以 T8_ROOTS_FINAL.json 与冻结记录为准；采样、乱序、曝光记录与 T8 相同路径。与 T8 配置的全部差异逐字段列表（预期只有 run_phase、max_epochs 100、F 字段、`load_num_workers`、身份与路径类字段）。
4. 终态三分（受控停止原文第 2、3 点）：达到 100 epoch 为 `finished`；有效停止请求导致提前结束为 `controlled_stopped`；没有有效请求而提前返回为失败。run_record 记录实际完成 epoch 与最后一个完整 checkpoint；COMMITTED 只表示账本结算，不写成训练完成；异常仍走原失败路径。
5. checkpoint：每 epoch 一份，主分支 100 份全留；不改 checkpoint 格式（F8②）。

## 2. 受控停止（14:23 第一部分，逐条实现）
1. 只在完整 checkpoint 发布后响应：保存、SHA 回读、lineage 登记全部完成后，才在该 epoch 边界停止。不新增批内停止、信号或守护进程。
2. 停止文件：本次运行专用、预先绑定的控制路径，位于训练产物根之外；内容绑定运行／分支身份与请求编号；限制大小、拒绝链接、记录内容 SHA；启动时若已有请求文件即拒绝启动。入口只读，不清理。
3. 停止授权不等于恢复授权；不承诺即时停止；报告中写为「有计划的提前中断」。
4. 四项针对性测试：没有请求正常完成；有效请求停在完整 epoch 边界；旧请求、错身份请求不生效；无请求提前结束不误报完成。

## 3. 作业工具（沿用 T8 的等卡脱离模式）
1. 只走空闲卡路径 A 启动；启动前 `nvidia-smi`；不发信号、不清理、不处置他人进程；状态不明不得第二次启动。
2. 运行中出现他人进程：记录并标注受影响的 epoch，**是否继续由用户在正式申请中裁定**（审查方建议：继续，只作计时披露）。工具两种行为都实现为同一个绑定参数，默认值留空，必须由申请写定。
3. F8②（恢复专用）：启动前核父运行配置——父配置须由已登记的父运行、checkpoint 与 lineage 绑定真实性和 SHA；父与当前 `entry_code_sha256` 相同，否则或证据缺失即停；跨入口恢复另批。每次恢复另批（F7）。
4. 作业内检查时限（单次运行时限）作为绑定参数，取值在正式申请中写定。
5. 状态读取工具同 T7/T8 模式，每次读取另批。

## 4. 预算（只算，不改账本）
- 以 T8 运行根实测为依据（A 的 RB_INPUTS.json 列出 12 个文件，共 175,679,203 B）：一次性部分（sample_manifest 142,838,099 B、initial_model_state 6,070,601 B 等），每 epoch 增量（checkpoint 18,228,455 B、exposure 5,208,029 B、step_log 2,534,682 B、timing 736,838 B 等）。执行方按入口实际写出的文件逐项核对哪些随 epoch 增长，再给出 100 epoch 主分支、日志、验证文件、失败残留、获批恢复分支的合计。
- 核清：rev10 的 formal 分支是否必须使用独立账本阶段（`formal_stage_cap_bytes`）；若必须，账本阶段部署属于账本变更，单列为待批事项，不在本次实现。
- 交付预算表与「是否需要账本变更」的结论及依据。

## 5. 交付后停
- 交付：rev10 差异（相对 rev9 逐文件）、作业与状态工具、测试与变异测试结果、完整 SHA 清单、读写清单、预算表、正式运行申请草稿（含待填参数清单：workers、他人进程策略、单次运行时限、F8③资源约束、F10 `gpu_allocator_limit_mib`、formal_stage_cap_bytes）。
- 本地无法验证的项（真实 GPU、真实 20 根、100 epoch 时长）逐条列出。交付后停止，不连接服务器。
