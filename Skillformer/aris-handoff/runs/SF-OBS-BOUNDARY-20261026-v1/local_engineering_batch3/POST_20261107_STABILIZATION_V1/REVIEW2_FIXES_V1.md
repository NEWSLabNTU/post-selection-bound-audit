# 第二次跨家族复审的处理记录（用户选择 A）

- **复审：** `API_REVIEW_ATTEMPT2/RESPONSE_TEXT.md`（`caf3fc6d…`）。gpt-6-astra 确认第一次复审提出的两项核心修复（前缀原子提交、CUDA 随机状态）正确，但仍有 3 项 blocking。
- **处理依据：** 按 ARIS 规则，修复后的重审只做一次，之后仍有 blocking 时停下来交用户决定。用户选择 A（原文摘录见 `USER_REVIEW2_DECISION_VERBATIM_20261107_V1.md`，SHA-256 `49ff6bc7…`）：修复本地部分，不再单独复审；这些修复并入部署包，在任何服务器动作之前随部署包一起接受完整的跨家族复审。
- **实现：** Claude Opus 5.5。每条意见都先核实属实，再动手修复。

## Blocking

1. **失败记账覆盖整个生命周期（已修）。** 参数校验之后的所有阶段（setup、FLOPs 测量、训练循环、验证持久化、收尾）都放进同一个异常边界。失败记录写明以下内容：
   - 失败所在阶段；
   - `last_completed_update`（最后完成的更新步，不再写成"失败步"）；
   - loss、LR、β1 的已有序列，已有的验证结果；
   - 重缩放事件的完整明细与计数，普通裁剪的计数；
   - FLOPs 记账（若已完成）；
   - 训练耗时与整体作业耗时。

   如果写失败记录本身出错，原始异常保持不变，写入错误只打印到 stderr。测试中在 5 个阶段分别注入失败，每一次都产生失败记录，阶段标记正确。
2. **失败时保留重缩放事件明细（本地部分已修）。** 失败记录中包含完整的 `rescaled_steps`。测试构造了"先发生一次 FP32 总范数溢出并被重缩放，之后再失败"的情形：事件的 FP64 范数、top 参数、β1 序列和 FLOPs 记账都被保留。
   - **SIGKILL 不在本地范围内。** 进程被直接 kill 时 Python 回调无法执行，必须由部署链的 supervisor/readback 保留最后一次提交的前缀，并单独报告"最后已知的更新步"。这一点已写入模块文档，交部署阶段落实。
3. **认证与部署接线（仍待完成，与此前声明一致）。** 部署阶段要做到：
   - 两个输入都必须经过带预期 identity 的 `read_prefix` 校验；
   - 区分 raw 和 output_only 两臂，并核对 q、seed、lr、codec、H、节奏和配方；
   - 把三个回调设为必需；
   - 改造 boundary、run、stage、supervisor、readback。

## Non-blocking

1. **`ordinary_clip_count` 的口径已修正。** 改为严格 `before > 5`，并新增恰好等于阈值的测试：5.0 和 4.99 不计入，5.01 计入。
2. **临时文件与孤儿 checkpoint 的清理已补上。**
   - 写入失败时，会删除自己留下的 `.pending` 文件（测试中注入 `os.replace` 失败来验证）。
   - 提交被中断后可能留下孤儿 checkpoint。下一次成功提交之后，会清理所有不属于已提交曲线的 checkpoint（测试验证"已提交 + 孤儿"的情形最终只剩一个文件）。
   - 模块文档已写明存储预算要按"两个 checkpoint + 曲线 + 失败记录"计算。
3. **证据范围保持不变。** 现有测试只覆盖 CPU，使用 TinyModel，不等于原版 Lightning 轨迹的复现，也没有在 GPU 上验证。

## 测试

在 WSL 中用服务器同款 conda Python 3.9.25、torch 2.7.1+cu128 运行，16 项全部 PASS。证据为 `test-evidence/WSL_STABILIZATION_TESTS_V3.json`，SHA-256 `b03522e3…`。

## 文件当前 SHA

| 文件 | SHA-256 |
|---|---|
| `formal_native_model_v3.py` | `d4a9a698…`（本轮未改） |
| `formal_s6_train_v5.py` | `ef23c13b…` |
| `formal_prefix_artifacts_v1.py` | `05236583…` |
| `test_stabilization_wsl_v1.py` | `6d79b4d3…` |
