# A input-only 未来时间戳决定文本 fresh Codex 重审请求

## 审查角色

- 你是 fresh Codex 决定文本审查者。
- 被审文本由用户在 fresh Codex 复审 149 BLOCK 后亲自采纳并补充；早期文字由 Claude 提议/起草，因此本次按项目口径记录为 cross-model decision-text review。
- 只读审查，不修改任何文件，不运行代码或测试，不联网、不连接服务器，不读取真实数据、mini、数组，不安装，不使用 GPU。

## 唯一主对象

- `D:\Codex\Skillformer\aris-handoff\AMENDMENT_REQUEST.md`
- SHA-256：`b9656e93a55d1bc238e3708319ee906e6349a1c0e7f47bbc8ce589bc861c8884`
- 重点审查第 411–426 行“用户决定补充（2026-11-01）：A input-only 未来时间戳许可的精确定义”。

为理解边界，请只读核对：

1. `aris-handoff/idea-stage/docs/research_contract.md`
2. `aris-handoff/refine-logs/EXPERIMENT_PLAN.md`
3. `aris-handoff/config/preregistration.json`
4. `aris-handoff/tools/formal_nuplan_source_v3.py`
5. `aris-handoff/tools/formal_data_extract_v5.py`
6. trace 149 的 response：`.aris/traces/experiment-bridge/2026-10-27_run02/149-a-future-timestamp-decision-text-fresh-codex.response.md`

## 必答问题

1. 复审 149 的两个 blocking 是否均被当前文本关闭？
2. 当前文本是否清楚地区分：
   - lidar 时间戳作为结构性输入；
   - 正常一致且避开当前/下一历史窗口的 pose 时间戳不变性；
   - 跨分片冲突与非整数时间戳两个 fail-closed 例外；
   - 内连接缺位姿行必须测试、不能自动 PASS；
   - 禁止读取未来坐标、朝向、物体和目标；
   - 许可仅限 A input-only，K 冻结后仍需完整时间再筛？
3. “全部规定复审必须 PASS 且无未关闭 blocking”是否足以防止仅完成复审但忽略阻塞？
4. 是否仍存在会阻止开始本地合成测试的实质歧义？

## 输出格式

中文输出，第一行只能是 `verdict: PASS` 或 `verdict: BLOCK`。

- 若 BLOCK：列出所有 blocking，说明最小修订；不要自行改文件。
- 若 PASS：明确写“复审 149 的 blocking 已关闭，可以开始已授权的本地合成测试”，并列出任何 non-blocking 与 scope limits。
- 写明 reviewer 身份：fresh Codex；请求模型为 `gpt-6-astra/xhigh`；若实际 served model 不可验证，写未知。

无论 verdict 如何，本审查都不授权真实 A、服务器、GPU、时钟重测、过滤器、K、批次或训练。
