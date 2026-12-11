# V0R02H timing-fix fresh Opus 5.5 重审 BLOCK 记录

## 调用事实

- provider/model：Anthropic `claude-opus-5-5`
- fresh / independence：fresh single-turn / cross-family relative to Codex
- HTTP / stop reason：`200` / `end_turn`
- request id：`req_011CgjhPcrYDv2e31XitHN6Q`
- verdict / scope / blocking：`BLOCK / yes / 1`
- response SHA-256：`f3dcb703cf5070447a5c8ebed2e612d959f274d0a8cffd8524cada544d5a0222`
- raw response SHA-256：`0e0826672f7f31c59fa298e188cde0d48ce2d04185c2cb82c2cad8612e5aa6d7`
- retry：无

## 用量和费用

- input/output/thinking：`48,722 / 8,234 / 3,543`
- 按既定费率 input US$4/M、output US$20/M：`US$0.359568`

## 唯一 blocking

虽然 `20:00 + 18 min = 20:18 = 21:06 - 48 min`，worker request 仍绑定 `true_start_deadline=20:05`。复审者认为 worker 可能在 driver 启动后继续等待门禁样本，且允许最晚到 20:05 开始；此时 `20:05 + 18 min = 20:23`，比保护边界 20:18 晚 5 分钟，尚未关闭 B1。

复审给出三个关闭途径：

1. 提供固定 SHA worker v14 源码语义，证明它会拒绝任何 `corrected_now + parent_timeout > mainline - stop_before_mainline` 的开始，并覆盖门禁采样延迟；
2. 用户把下一主线确认延后到至少 `21:11`，还应为门禁采样/握手留额外余量；
3. 用户把 `true_start_deadline` 提前，使 deadline + 18 分钟不晚于保护边界；如 cutoff 由 deadline−5分钟派生，则需同时更改 cutoff。

## 当前状态

- `v0r02h` 本地严格 validator PASS，但 cross-family review BLOCK，禁止执行。
- `scaleout_batch_v0r02h` 未 init/open；真实 policy 未为其修改。
- `v0r02g-clock-hold` 继续 ACTIVE。
- 按修一轮仍 BLOCK 的止损规则，停止，不再自动重建或调用 API。
