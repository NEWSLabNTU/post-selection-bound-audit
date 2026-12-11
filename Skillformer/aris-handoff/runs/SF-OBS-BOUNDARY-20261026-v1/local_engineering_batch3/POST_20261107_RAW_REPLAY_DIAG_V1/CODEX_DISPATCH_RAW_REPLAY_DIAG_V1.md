# 派发：raw 发散的定点重放诊断工具 v1（本地开发；不含服务器动作）

日期：2026-11-07

## 依据

- 诊断回读（FAILED，`progress.jsonl` `399dc4ad…`，`nonfinite.json` `8afa0912…`）。
- batch 重放已通过：第 14,676 步的 32 个 record 与日志逐项一致（`REPLAY_SUMMARY_V1.json` `9cd8f925…`，`D0_BATCH_REPLAY_14401_14676_V1.jsonl` `af58078f…`）。

## 已观察到的事实（`RAW_DIVERGENCE_PROGRESS_V1.csv`）

- 第 12,200 步之前训练基本正常，最佳 V0 ADE 约 0.30 m（第 8,640–10,560 步）。
- 之后出现三次梯度爆发：
  1. 第 12,300–12,500 步：梯度范数 1.7e3 至 7.5e3，第 12,480 步的 V0 ADE 升到 1.92 m；
  2. 第 13,300–13,440 步：梯度范数 1.7e8 至 8.4e15，V0 ADE 达到 12.1 m，到第 14,000 步时又恢复；
  3. 第 14,500–14,676 步：梯度范数 200、1.3e9，最后变为 inf，按 `error_if_nonfinite` 规则终止。
- 这三次都发生在 OneCycle 学习率的下降段，loss 只是温和上升，`nonfinite_gradient_parameters` 为空。

## 目标

从第 14,400 步保存的状态出发，按已复现的 batch 顺序重放第 14,401–14,676 步，**只做观测，不改变计算本身**，找出：
1. 梯度最先在哪个模块、哪个参数上爆炸；
2. 是否由个别样本触发；
3. 是否与数值精度有关。

## 要求

1. **代码。** 新建 `formal_training_run_v7.py` 和 `formal_s6_replay_diag_v1.py`，boundary 和 calibration 按需新建版本，旧文件全部保留。训练请求新增 `diag_replay` 声明，其中写明：snapshot 路径与 SHA（服务器上 `a4_raw_diag_task_20261106_v2/progress/last_validation_state.pt`，只读）、start_step=14400、end_step=14676、batch 索引文件的 SHA。数据仍走真实 loader 与已认证的 D0 角色，只读取这 276 个 batch 用到的 record。scheduler 用 OneCycleLR(total_steps=19200) 推进到第 14,400 步重建，并核对每一步的 lr 与 progress 日志一致（误差 < 1e-12）。
2. **观测内容（每一步记录，只写诊断文件）：**
   - 裁剪前总范数；
   - 每个参数的梯度范数取前 10 名；
   - 各 LayerNorm 输入在每个 token 上的方差最小值，以及方差 < 1e-6 的 token 数；
   - 各注意力模块的 logit 最大绝对值，以及 softmax 输出中的最小 entropy（无法直接 hook 的模块写明不可观测）；
   - loss；
   - 对总范数 > 100 的那些步，再逐样本单独做 backward，记录 32 个样本各自的梯度范数及其 record_id。
3. **运行方式（同一次运行内依次完成）：**
   - (a) 训练模式，dropout 开启，seed 固定；
   - (b) dropout 关闭，即 eval 模式下的 forward 加 backward，只用于定位，不代表登记的训练方式；
   - (c) 从第 14,400 步状态出发，fp64 下单独计算若干关键步（总范数最大的 5 步）的梯度，并与 fp32 结果对比。
   - (a) 和 (b) 都**照常执行 optimizer step**，以重现动态过程；遇到非有限值时写下诊断后结束该模式，然后继续下一个模式。
4. **输出与上限。** 诊断输出写成 `replay/diag.json`，再加一份逐步的 `replay/steps.jsonl`，总计不超过 8 MiB。不保存任何模型状态。readback 白名单为这两个文件新增可选回传项，前提是请求中声明了 `diag_replay`。
5. **资源。** GPU 共卡规则不变，cap 为 7168 MiB；时限 3600 s；产物 8 MiB。通过脱离式 launch 执行，诊断结束后用另行批准的 readback 取回结果。
6. **测试。** 用合成数据在 CPU 上验证以下几点（在 CPU 单线程、固定种子下，逐位一致的要求成立）：
   - 关闭观测时，重放的数值与原训练逐位一致；
   - 开启观测后，loss 与参数仍逐位一致（证明观测不改变计算）；
   - lr 重建与日志一致；
   - 逐样本梯度之和与 batch 梯度一致（mean 归约，误差 1e-5 以内）；
   - 输出上限与白名单生效。

   WSL 测试使用服务器同款 conda Python。在 policy 副本上用真实 gate/runner 走到 SSH Popen。
7. **交付。** 提交 `RAW_REPLAY_DIAG_DELIVERY_REQUEST_V1.md`，附上 launch 与 readback 两份草案和批准文本，交 Claude 复审。

## 已知限制（Claude 核对训练源码后补充）

`last_validation_state.pt` 只保存了 `step`、`model`、`optimizer` 三项，没有保存 CUDA RNG 状态，也没有保存 scheduler 状态。因此：

1. scheduler 必须按要求 1 重建，并逐步核对 lr。
2. dropout 的掩码、以及 GPU 上可能存在的非确定性 kernel，都会使重放结果与原运行**不能逐位一致**。爆炸可能复现，也可能不复现。
3. 重放必须把第 14,500、14,600 步的 loss 与裁剪前范数同日志对照，写入 `diag.json` 的 `reproduction` 字段，取值为 `REPRODUCED`、`PARTIAL` 或 `NOT_REPRODUCED`，并给出判定阈值。即便不复现，也是有效的负面证据，**不得为了追求复现而重复运行**。
4. 新增模式 (d)：同一份快照下，将 CUDA RNG 依次设为 3 个固定种子，只对第 14,401–14,676 步记录总范数轨迹与 loss，用来区分"确定性爆炸"和"随机触发"。(a)–(d) 合计仍受 3600 s 时限约束；若时间不够，按 (a)、(c)、(b)、(d) 的优先级截断，并记录截断位置。

## 禁止

连接服务器、启动任务；改动登记的科学参数、训练代码中的计算逻辑；把诊断结果用于 U 或 output_only；释放 `read2-final-20261105-hold`。
