# 派发：raw 发散的诊断与恢复（今晚开始；只在本地，不含服务器动作）

日期：2026-11-06（晚）
用户原文：“现在马上安排，别明天了”

## 已知事实（来自用户在服务器上的只读手动查看，仅供参考，不作为验收证据）

- `a4_raw_task_20261106_v1`：19:18 写入 task 文件，19:21 两次 GPU 检查通过（`gpu_checks/startup.json`、`post_load.json`）。21:15 时 stderr.bin 为 783 B，进程已退出；没有 `training/`，stdout.bin 为空。
- stderr 有两部分：
  - (a) nested-tensor 告警，**服务器原文比本机的长**：在 `…in the near future.` 和 `(Triggered internally at /pytorch/aten/src/ATen/NestedTensorImpl.cpp:178.)` 之间多出一句：`We recommend specifying layout=torch.jagged when constructing a nested tensor, as this layout receives active development, has better operator coverage, and works with torch.compile.`；第二行是 `  output = torch._nested_tensor_from_mask(`。
  - (b) `extraction child failed: RuntimeError: The total norm of order 2.0 for gradients from \`parameters\` is non-finite, so it cannot be clipped. …`
- 由此判断：loss 是有限值（`formal_s6_train_v2` 会先检查 loss），但反传后梯度非有限，`clip_grad_norm_(…, error_if_nonfinite=True)` 抛出异常。从 19:21 到 21:15 约 114 分钟，按本机实测速度粗算（训练约 0.6 s/步，每 960 步验证一次约 6 分钟），发散大约发生在**第 6,500–7,500 步**，正好在 OneCycle 学习率峰值（第 5,760 步）之后不久。这个推算有待验证。
- 当前训练代码只在成功时写 provenance，所以这次发散前的 loss、验证曲线都没有留下来。

## A. 立即做（只在本地，做完先交 Claude，不必等 B、C）

1. **失败步数估计**：用 `gpu_checks` 的时间、本机测得的每步耗时和验证耗时，给出失败步数的区间，并写明依据和不确定性。
2. **静态排查与合成复现**：在本机 CPU 上，用合成数据加 `torch.autograd.detect_anomaly`，针对 raw 头（`formal_native_model_v2` 的 `SceneModel.loss`）逐项测试下面这些情况：
   - 某个 agent 全部时间步被 mask；
   - 某帧所有 neighbor 都无效；
   - 所有 lane 为空、部分 lane 为空；
   - 坐标极大或极小；
   - target 与 prediction 完全相等（smooth_l1 的分支边界）；
   - Fourier 位置编码输入很大；
   - LayerNorm 输入方差为 0。
   
   对每种情况报告：loss 是否有限、梯度是否有限、第一个出现非有限值的算子是哪个。目的是区分两类原因：**代码里存在确定性的 NaN 路径**，还是**优化过程发散**。不读真实数据，不用 GPU。
3. **E2 白名单更新**：把服务器上的真实原文加进去。那句 `We recommend specifying layout=torch.jagged … works with torch.compile.` 作为可选部分，必须完全一致；`(Triggered …)` 尾缀的规则不变。测试要用服务器真实的两行原文（加 exit 0 应当 PASS），以及之前那 8 个用例。新版本为 `a4_action_remote_v7`，runner、gate、common 只改版本名。

## B. 诊断版训练（只观测，不改变计算）

新建 `formal_training_run_v6.py` 和 `formal_s6_train_v3.py`（不改动 v5/v2），只增加以下观测：
- 每 100 步和每次验证时，向 task 根目录下的 `progress/progress.jsonl` 追加一行，内容包括 step、loss、裁剪前梯度范数、学习率、验证 ADE（如有），并及时 flush。梯度范数这样取：调用 `clip_grad_norm_(…, error_if_nonfinite=False)` 并使用它的返回值；如果返回值非有限，**先**写入诊断信息，**再**抛出与原来完全相同的 RuntimeError。返回值有限时，裁剪结果与原代码逐位相同。
- 一旦出现非有限值，写入 `progress/nonfinite.json`，内容包括：该 batch 的 record_id 列表、loss 值、梯度非有限的参数名列表，以及这些参数权重的最大绝对值。
- 每次验证后，把当前模型和优化器的 state 写到 `progress/last_validation_state.pt`（原子覆盖），供离线重放。
- **等价性测试**：在 CPU、固定 seed、合成数据上，诊断版与原版各跑 50 步，比较每一步的 loss、每个参数和优化器状态，必须逐位相同。

这些改动属于训练代码层的观测变更（第 2 级）。交付后由 Claude 复审；之后诊断重跑要不要用诊断版，由用户批准。

## C. 脱离式 launch 与 readback（按设计 `DETACHED_LAUNCH_AND_READBACK_DESIGN_V1.md`，SHA `53ea523f…`）

1. 先找一个 fresh Codex 审查设计；如果是 BLOCK，停下交给 Claude。
2. 实现 launch、readback，以及“收养断线同步任务”这三项。收养功能要能处理今晚 raw 的情形：远端只有 stderr、gpu_checks 和 task 文件，没有 `training/`。这种情况下应按失败验收并登记为 `FAILED_CONFIRMED_BY_READBACK`，失败现场的文件都要取回。
3. 测试按设计文件执行，包括在 WSL 上做真实 setsid 测试。

## 交付顺序

先交 A（`RAW_DIVERGENCE_A_REPORT_V1.md`），之后再交 B 和 C。每一项都交 Claude 复审。

## 禁止

- 连接服务器、读取服务器文件（readback 须单独批准后才能执行）。
- 启动任何任务。
- 改动登记过的科学参数（lr、优化器、调度器、裁剪阈值、batch、H）。如果诊断显示问题出在协议上，交由用户决定。
- 释放 `read2-final-20261105-hold`。
- 冻结 U。
- 删除或覆盖任何失败证据。
