唯一总判定：BLOCK

本地合成覆盖门还没有通过。真实 A 仍受两道门约束：这份复审的 BLOCK 要关闭，用户也要对缺 `ego_pose` 行的路径作出决定。这个判定不授权、也不禁止本地修复；没有发生真实 A 读取。

被审文件和证据的 SHA 都已核对，相符：两份测试、报告、ATTEMPT2、补测 ATTEMPT1、提取器 v5、source v3、sql v3、time grid v3，以及请求 `ae6a56d7…4368`。

## BLOCKING

### B1：读取探针跑的不是真实 nuPlan 查询，决定第 7 条要的证明还没有

`test_02` 用 `probe_nuplan_modules()` 把三个查询函数全换成了测试自己写的 `probe_ego_state`、`probe_objects`、`probe_traffic_lights`（`test_first_real_a_chain_coverage_v2.py:133-168`）。所以日志里的 170 条记录，除 timeline 那条以外，SQL 都是测试作者写的。真实的只有 `readonly_queries()` 的绑定和 `execute_one`、`execute_many` 执行器。

- **这个测试证明了什么：** `read_inputs` 只用 anchor 和历史帧的 token 去调用查询（我读了保存的记录：84 个 token，含 anchor 和历史 token，59 个未来专用 token 一个都没有）。这部分有效，也不是空转。
- **它没有证明什么：** 真实查询函数按 token 只读那一帧。决定要求的是“记录实际 SQL 和读取的行”。
- **报告说得过头：** 第 3.2 节写“探针记录真实 `formal_nuplan_sql_v3` 执行的每条 SQL”，没有说明这些 SQL 是替身。

静态上我查了 `audit/source-text/batch1_nuplan_api_20261028_2314.txt`：ego 和物体两个查询都是 `WHERE lp.token = ?`，方向是好的。但交通灯那个函数不在这份摘录里，这也不是运行证据。

最小修复：用真实 nuPlan 查询函数跑同样的探针。`test_formal_nuplan_compat_v3.py` 的 `NativeCompatibilityTests` 已有真实函数加合成 DB 的夹具。如果环境里跑不了，要如实写成替身边界，由用户决定是否接受。

### B2：不变性测试的扰动太小，检测不出它要防的问题

两个测试都只给 59 个时间戳加 17 ms（`test_..._v2.py:272`、`test_..._invariance_v1.py:49`）。时间规则的容差是 150 ms。如果某段代码真的在检查未来位姿的时间或间隔，17 ms 也不会触发它，输出照样不变，测试照样通过。所以它现在证明不了“未来位姿时间戳不影响结果”。

静态上，A 路径传 `future=None`，`validate_times` 跳过未来这一侧，我没有发现使用这些值的路径。但决定要的是测试证据。

最小修复：加大扰动，比如让这些值偏移数秒，并破坏单调性（仍保持整数和跨分片一致），再比较全部产物。

## NON-BLOCKING

- **N1：只测了第一个 anchor 之后的窗口。** 决定只要求明确边界，这可以接受；加大扰动时可以顺便覆盖多个窗口。
- **N2：`FakeProcessor` 不是真实处理器。** `InputScenario` 只暴露当前和过去的方法，这是结构性保护，静态上足够。
- **N3：补测的 `_parent_worker` 是 `v4_worker`。** 报告如实写了这一点。

## 其余必查问题

| 问题 | 结论 |
|---|---|
| 1. 变更范围 | 成立：范围是 anchor 之后到下一 anchor 历史窗口之前，并断言这些 token 不属于任何已接受的 anchor 或历史窗口 |
| 2. 是否足以支持不变性 | 不足，见 B2。比较的范围本身是对的（summary、记录、排除、全部字节），也没有外推到 lidar |
| 3. 探针覆盖 | 部分，见 B1 |
| 4. 两个例外 | 成立：都走真实 `timeline()`，报告也写明不是“没有影响” |
| 5. 缺行路径 | 成立：真实 SQLite 内连接确实让帧消失；报告写的是待用户决定，没有写成 PASS |
| 6. 披露 | 字段含义、时间戳读取和完整性例外都写了，只差 B1 那句 |
| 7. 替身边界 | 链路边界如实：test_06 的提取器是替身，没有声称完整链。driver 的 role A 运行循环和首次 A 账本转换这次没有测，也没有说测了 |

## 范围和未验证内容

只读审查，没有运行被审测试，没有连接服务器，没有读真实或 mini 数据或数组，没有改 policy、tracker 或 AMENDMENT。除这份回复外没有写项目文件。我读了保存的测试输出和 nuPlan 源码摘录；测试结果来自保存的日志。

## 审查者身份

模型 Claude Opus 5.5（`claude-opus-5-5`），Anthropic 家族。测试作者是 Codex，所以是 cross-family。**会话不是 fresh，并且有直接利益关系：** 这个会话写了被收窄的原文，也建议了收窄方案。
