# T7 共存 gate、时钟请求与首批约束：Claude 跨模型核对请求 v1

请做一次只读跨模型代码／请求核对，结论只给 `PASS` 或 `BLOCK`，列出 blocking 与
non-blocking。不要连接服务器，不要读取真实数据、mini、数组、T7 的 `terminal.json`、`ps`
或 T7 目录，不要修改文件或真实 policy。

## 1. 用户决定与固定外部依据

用户决定原文中的共存句为：

> 我决定接受 SkillFormer 的 CPU 提取和时钟测量与另一主线 T7 重叠，并接受这些代价：T7 运行期的吞吐读数会被污染，内存争用无法排除。

另一主线回复文件：
`POST_20261101_T7_COEXISTENCE/OTHER_MAINLINE_T7_COEXISTENCE_REPLY_20261101.md`，固定 SHA-256
`a70a32f1bb99aedfbf26bf891551d74d59b68e9387f410bd078474a507ad0b5c`。

本次要求：false 分支完全沿用旧规则；true 分支只有同时携带上述逐字原文和回复 SHA 才可
打开。占用只禁止用户再给另一主线新批准行，既有 T7 可继续并可能自行进入训练；T7 以外的
新动作仍需另行确认。其余门槛不得变化。

## 2. 请审文件

### 2.1 实现

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/update_execution_policy_gate_v9.py` | `79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` |
| `aris-handoff/tools/update_scaleout_clock_gate_v2.py` | `267e905579d6ead7864013ac5524b23806d111731180090c89bc37a91d5c1e96` |
| `aris-handoff/tools/scaleout_clock_runner_v3.py` | `2cb8c8ec6a4d5750437d8d05de60793253803f8d8f02930d92a35ac23f47ab33` |

请核对三个薄包装是否精确 pin 旧版本，是否可能通过模块全局替换绕过旧状态机，runner 是否
独立 fail-closed 核对 approval，共存字段是否可伪造、夹带或用 false/true 类型混淆绕过。

### 2.2 请求与待审 init

| 文件 | SHA-256 |
|---|---|
| `SERVER_CLOCK_REMEASURE_REQUEST_V4.md` | `1c1d9a30986fc5ca8cee02359f36de81788088c46ac493490a580062c7e7121e` |
| `CLOCK_POLICY_INIT_V3.json` | `1cc74c3fa563bd1ef745c71b00be2f061c17fe049f2ea25c454662271a30b197` |
| `FIRST_8_D0_T7_COEXISTENCE_EXECUTION_REQUEST_DRAFT_V1.md` | `b9b3dad8870460ce2d5f662cfc212f87dfe4b51d7b2376eee04606bf1b925bd9` |
| `LOCAL_PREPARATION_AND_TEST_REPORT_V1.md` | `5d11561584fbe3072ae87b9189d18a6cadc8ea8271192e0a34742094955e12ed` |

请重点核对：

1. 时钟请求是否保持原 20 分钟占用、40+10 秒、时钟公式、24 小时年龄和失败停止规则；
2. 两份请求是否都准确表达新的占用含义；
3. 三个 Asia/Shanghai 禁入时刻是否被保守地落实，首批 `23,040 s` 上界是否足以支持当前
   “整窗装入，否则拆批”的文字；
4. 首批文档是否明确只是约束草案而不是 runtime bundle 或执行授权；
5. 是否确实没有读取或建议读取 T7 状态文件、ps 或目录。

## 3. `CUDA_VISIBLE_DEVICES=` 请明确判定

用户要求把空 CUDA 可见集写入验收并逐条核对 `worker_argv`。当前代码事实是：driver 的
`worker_argv.json` 记录外层 SSH argv，不直接含该 token；固定 worker request 的
`extraction_argv` 才恰好含一次 `CUDA_VISIBLE_DEVICES=`，并由 remote worker v12 对 SHA 和
完整 argv 逐项验证。草案把验收写成逐父日志核对完整绑定链，并明确不得虚称外层含 token。

请明确回答：这是否满足用户要求的实质目的和可审计性？若不满足，必须判 `BLOCK`，并指出
应该改 driver/证据文件还是验收器；不要把当前外层文件说成含 token。

## 4. 测试证据

基础测试 v2（SHA
`53df372b3a51552190d4fb32a64ac40de2506ea10387d0d62b7f9ce754ef00dd`）最终 13/13 PASS。
真实提取边界主体 v3 SHA
`73a52462e7d3569e7c23afcfdf498fbcf8396cd40562fc6c4f641354ee7dba43`；最终隔离入口 v6 SHA
`a2d4e80a4847f0787475d9587b0bce1322ea65ae0c355470a0b6363cf8c123e1`。

最终 attempt 6：3/3 PASS，120.749 秒；stdout/stderr/exit-code SHA 分别为：

- `8c0db6d5652be8c64ea3e1d63def9b135f77f9bd2585d11ff2b13f0c7ee3c032`；
- `985609618032145265fb0ec21ef68fa7acf2f9f7eeeb7f9c5ebed8b8bd79e2b7`；
- `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`。

请核对测试是否真正使用真实 gate、真实 clock/batch runner、真实 driver v12 与真实 policy 字节
副本，且只在 SSH `Popen` 边界替换；请区分 attempt 3–5 的测试基础设施失败与 attempt 6 的
有效结论。attempt 6 是真实格式合成 plan，不是首批 8 个 D0 的未来 runtime bundle；不得把它
写成真实批次验证。

## 5. 结论边界

真实 policy SHA 仍为
`13ca123c9cff482109459da5e381218961468627ac2c5a1bd93b238ddfe54bfd`；没有初始化新条目、连接
服务器或发起 SSH。请记录 reviewer 身份、模型家族、会话是否 fresh，以及是否运行了检查函数
或读取了已存工程证据。任何 blocking 都使新条目继续禁止初始化。
