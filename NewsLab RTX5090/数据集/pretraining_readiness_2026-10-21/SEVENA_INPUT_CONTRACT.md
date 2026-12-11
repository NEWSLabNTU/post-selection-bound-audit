# 7a 数据侧工具输入契约

`code/seven_a_tools.py` 只消费 pilot/转换后形成的窗口清单，不加载 checkpoint、不做模型前向。

## 必需列

| 列 | 含义 |
|---|---|
| `model` | 仅 `wayformer` 或 `autobot`；MTR 的 K 尚未冻结，故拒绝 |
| `window_id` | 模型内唯一、冻结的窗口身份 |
| `vehicle_day` | split v2 的 canonical vehicle-day |
| `recording_id` | 原 recording ID |
| `city` | 登记层；test 保持“未认证” |
| `split` | 至少区分 `development_v2_full` / train |
| `eligible` | 只由冻结的历史/监督完整性规则决定 |
| `N` | 原生 Top-K 截断之前、历史至少一帧有效的非目标候选数 |

可选 `exclusion_reason`，但不合格窗必须有机器可读原因。

## 机械输出

- Wayformer `K=31`，AutoBot `K=14`。
- `L=max(N-K,0)`；不合格窗口强制 `L=A=0`。
- `A=K×L`，`N<=K` 时无合法 swap。
- 按模型报告 N/L/A 分位数、合法窗口/recording/vehicle-day 和动作总数。
- development full 合法窗按 `(L, window_id UTF-8)` 排序切成 4 个连续层；令 `q,r=divmod(n,4)`，前 r 层各 `q+1` 个、其余各 q 个。每层再按 `SHA256("swap-throughput-v1|"+window_id)` 取前 25 个，最多 100 窗。

## 停止条件

- 重复 `(model, window_id)`、负 N、缺列、未知模型或非法布尔值立即失败。
- 工具不接受 MTR；不得用 Wayformer/AutoBot 的 K 代替 MTR 实际接口值。
- 7a 结果不能称为 confirmation 真实动作量，只能从 matched development 外推并披露假设。
