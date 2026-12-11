# 部署链重审（ARIS 规则下唯一一次）：意见核实记录

- **重审：** `API_DEPLOY_REVIEW_ATTEMPT2/RESPONSE_TEXT.md`（SHA-256 `a2467625…`）
  - 模型 gpt-6-astra，xhigh 档
  - 输入 55,126 token，输出 15,276 token，HTTP 200
- **结论：** 保持 hold，有 2 项 blocking。
- **核实人：** Claude（实现者）。只核实意见是否属实，不改变 blocking 的判定。
- **ARIS 规则：** 重审后仍有 blocking，停下，交用户决定。本记录之后没有做任何修复。

## 确认已修好的部分

- **B1：** 所有实际写入路径在写入前都受存储上限约束；110,100,480 字节的算式正确；common v17 要求批准文本包含存储原文。
- **B2 中 worker 一侧：** `train_s6` 返回后的各步骤都在异常边界内；4 种故障注入覆盖了原先指出的缺口。
- **成功校验：** 两个计数的交叉核对已加上。
- **链版本引用：** 一致，没有破坏上一轮已确认的 stage 绑定。

## Blocking 逐条核实（都属实）

1. **B3 仍有漏拒：**
   - A：有失败记录时，不再比较曲线的 `rescaled_count` 和 `ordinary_clip_count`。限定条件在 `stabilization_artifacts_v2.py` 第 255 行，只有 `record is None` 才比较。
   - B：只核对了日志的总条数，没有核对曲线最后一个验证点之前的事件条数。曲线声称已有 1 次重缩放，日志里唯一的事件却在第 11 步，这种情况会被接受。
   - C：第 208 行接受 accounting 为 None 或 `{}`；worker_finalization 阶段也接受 training_seconds 为 None；`ordinary_clip_count` 没有按进度设上界。
   - D：第 193 行允许最后一个验证点为非有限值，但没有要求它正好落在 last_completed_update。
2. **父进程验收阶段仍有记账缺口：**
   - worker 只检查 artifact_bytes ≤ C；`accept_candidate`（第 312 行）检查的是 artifact_bytes + 回执 ≤ C。
   - 当 A ≤ C < A + R（R 为回执字节数，约 500 字节）时，worker 成功返回，父进程却拒绝，而且不写失败记录。
   - 回执写入失败时也是同样的情况。
   - 这条路径在逻辑上可达；真实运行会不会恰好落在这么窄的区间，要看实际产物大小。

## Non-blocking（属实）

1. 写失败记录时只捕获 `Exception`（第 293 行），文档却声称"不掩盖原异常"，两者不一致。
2. 测试中 `assertEqual` 的第三个参数是失败提示信息，并没有断言常量 110100480。
3. 存储原文中的"never returned"不准确：曲线和失败记录是可以回传的，真正不回传的只有前缀 checkpoint。
4. 证据范围仍只有 CPU 加 TinyModel；U 冻结工具尚未实现。
