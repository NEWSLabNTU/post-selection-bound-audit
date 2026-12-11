# CL213 补充 01：停下两颗，改 data_order_seed，重开（用户 18:26 已批准）

审查方，2026-11-15。依据：`RULINGS_2026-11-15_1826_data_order_seed.md`（9016b8f1dc51db5a355977c937f12326e96dbe4cc5884789bffd771cd9593096）；登记稿补充说明 03（`cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_03.md`，5cbaf0a5bc2f73f9e79311bde239ad71f8a42a60cec7b55eec4ea2b97763ecca）。主派发其余内容不变。

## 1. 停下

- 先停调度进程（PID 180899），确保它不会再启动第三颗或重启任何一颗。
- 再停两个训练：只终止本任务的 job 与训练进程（20261006：182535 / 182999；20261007：357859 / 357949，以你启动记录为准，先核对命令行与运行目录确属本任务）。优先用入口自带的受控停止；若它只在 epoch 边界生效而第 1 个 epoch 尚未结束，直接 SIGTERM，等待退出，必要时 SIGKILL；不碰任何其他进程。
- 确认 GPU 上本任务进程全部退出，`nvidia-smi` 记录。
- 两次运行的目录、日志、step_log 原样保留（改名为 `*_VOID_data_order_seed` 或移入 `void/`），不删除，不用于任何分析。

## 2. 改配置

- 三颗配置都设 `data_order_seed = seed`（20261006、20261007、20261008）；`PYTHONHASHSEED` 也等于该种子（已是如此）。重新生成三份配置并逐键与 nuPlan 参考配置比较：与上次相比唯一新增的差异是 `data_order_seed` 改为各自种子。
- 运行身份、输出目录用新的（不复用作废运行的目录）。

## 3. 重做 64 步重复性检查

用 20261006 的新配置，照主派发的做法跑两次 64 步，未取整 loss 与第 64 步参数逐位相同才继续。

## 4. 重开

照主派发与原并行计划：20261006 在 GPU0、20261007 在 GPU1（各须 ≥ 12 GiB），20261008 在其中一颗完成后接续。开训后确认入口事件里**没有** `data_order_seeded` 事件（即走 `data_order_seed == seed` 的分支）。

## 交付

`REPORT_CL213_RESTART.md`：停止过程（各进程的终止方式与退出时间）、作废目录位置、新配置差异表、64 步结果、重开的 PID / 卡 / 启动时间、`data_order_seeded` 事件检查结果。
