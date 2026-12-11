唯一总判定：PASS

这个 PASS 只表示**本地合成覆盖门通过**。它不授权真实 A、服务器动作、K 或训练；真实 A 批次仍要准备请求，并由用户批准。缺 `ego_pose` 行的处理用户已决定（允许并披露），这里不重新开放。K 冻结前的真实缺行计数还没做。

请求里的文件 SHA 已核对，相符（两份测试、捕获器、提取器 v5、source v3、sql v3、time grid v3）。

## 上轮阻塞

**B1 已关闭。** `test_02` 不再替换查询函数，也没有 `fake_nuplan_modules`。我读了保存的探针记录，实际 SQL 是 nuPlan 的文本：

- ego：`FROM ego_pose AS ep INNER JOIN lidar_pc AS lp ... WHERE lp.token = ?`，84 次；
- 物体：`FROM lidar_box AS lb ... WHERE lp.token = ?`，80 次；
- 交通灯：`... INNER JOIN traffic_light_status AS tl ... WHERE lp.token = ?`，4 次。

59 个未来专用 token 没有进入任何一条，日志里也没有目标表的 SQL。这三条查询都按单个 token 限定，再加上 token 集合不含未来帧，足以支持“未来坐标、朝向、物体、目标没有被读”这个限定结论。这条结论也解决了上轮交通灯函数不在源码摘录里的问题。

**B2 已关闭。** 扰动改成交替 ±4 秒，断言了结果是整数、两个分片一致、序列非单调。这个幅度足以触发任何使用这些值的时间检查，所以现在的“不变”才有意义。比较范围是 summary、记录、排除和全部字节。范围限定在 anchor 之后、下一 anchor 历史窗口之前，且 token 不属于任何已接受窗口。

披露也改了：报告和审计都写明 v2 的 SQL 是测试作者写的替身。

## BLOCKING

无。

## NON-BLOCKING

- **N1：第一个真实 A 批次会是几段代码第一次走 role A。** 真实 worker 调真实提取器的 A 路径、driver 的 A 运行循环和首次 A 账本转换，都没有测试覆盖。报告写明了完整链没串起来，但没有单独点出 driver 的 role A 运行循环，也没有说明 worker 和真实提取器为什么没串起来。D0/V0 已经走过这条链，A 的差别主要是 `targets=None`，而且失败是关闭的，所以我不判阻塞。A 批次的请求和验收要把这一点写明，并把第一批当作这几段的首次验证。
- **N2：探针里物体和交通灯的结果都是空行。** 合成库没放物体和交通灯数据。SQL 和 token 证据已够用，但这不是对行内容的测试。
- **N3：审计标签过时。** `missing_pose_inner_join.status` 还写着 `OBSERVED_REQUIRES_USER_DECISION_NOT_AUTOMATIC_PASS`，用户已决定。报告第 4 节写对了。旧证据不必改，以后复用时更新。
- **N4：补测仍用 `v4_worker` 替身。** 报告如实写明。

## 范围和未验证内容

只读审查，没有运行被审测试。我用自己的脚本读了保存的测试输出（合成数据）；6/6 和 1/1 来自保存的日志。没有连接服务器，没有读真实或 mini 数据或数组。除这份回复外没有写项目文件。

## 审查者身份

模型 Claude Opus 5.5（`claude-opus-5-5`），Anthropic 家族。测试作者是 Codex，所以是 cross-family。**会话不是 fresh，并且有直接利益关系：** 这个会话写了被收窄的原文，建议了收窄方案和“允许并披露”，也做了上一轮复审，所以可能偏向让这条路径通过。决定文本的独立审查由 fresh Codex 完成（复审 150）。
