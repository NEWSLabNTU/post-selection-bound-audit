# Codex 复审（fix2）：意见核实记录

- **复审：** `CODEX_FIX2_REVIEW_RESPONSE_V1.md`（SHA-256 `86297d66…`）
- **复审者：** Codex（GPT-6 家族），已知跨家族；在现有会话中执行，非 fresh。
- **结论：** BLOCK，3 项 blocking。三组 WSL 测试 22/22 通过；B2、B3 另由只读内存探针复现。
- **核实人：** Claude（实现者）。只核实意见是否属实，不改变 blocking 的判定。之后未做任何修改。

## 逐条核实（全部属实）

1. **provenance 超出回读的批准范围。**
   - `LOG_SCOPE`（`stabilization_artifacts_v3.py` 第 46 行）只列了日志、曲线和失败记录三项；remote v12 却会在失败时回传 `training/provenance.json`。
   - provenance 中含有 D0、V0 的 record ID 和数据元数据，必须单独列入回读范围。
   - 这个问题是 Claude 在 fix2 中自行推广"同类缺口"时引入的。
2. **`validate_failure_provenance` 校验过浅。** 只检查了步号序列和长度：没有检查 loss 字段、V0 ADE 是否有限、`best_update` 是否对应最早最小值、事件步号是否越界；与曲线、失败记录同时返回时，也没有交叉核对。
   - 同样是 fix2 新增功能带来的问题。
3. **"已尝试但未写入日志"的重缩放事件会使整组证据无效。**
   - trainer v5 先把事件加入内存（第 147 行），再调用 `record_rescaled`。run v12 的 `record_rescaled` 在写入前先执行 `check()` 和预算检查（第 183–187 行）。
   - 如果截止时间、预算或写入在这一刻失败，失败记录的计数会比日志多 1，`events_match_log` 为假，连已提交的曲线也被一起标成 INVALID。
   - 这是一个合法的中间状态：与"曲线落后 1 个验证点"同属一类，即在途的那一项尚未持久化。

## 自查：同一类问题还有没有别处

逐项排查 trainer 中"已经进入内存、尚未持久化"的在途状态：

- **loss 行：** 在 optimizer 更新之后才加入，失败时不会多出来。
- **验证值：** 在 `on_validation` 之前加入；曲线落后 1 个验证点的情况已处理。
- **普通裁剪计数：** 可能包含正在进行的那一步；上界 last + 1 已覆盖。
- **重缩放事件：** 本条 B3，尚未处理。

结论：B3 是这一类中唯一未覆盖的情形。
