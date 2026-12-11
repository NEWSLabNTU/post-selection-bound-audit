# 旧 first-D0 transport 两个残留 true 字段：只读可达性审计

状态：`READ_ONLY_STATIC_AUDIT / REAL_POLICY_UNCHANGED / NO SERVER CONNECTION`。

## 1. 当前事实

真实 policy SHA：
`c2b581871c3d50834d1c22e02e4c1f9a059eb79ff99573d1c0908b9873218f4a`。

条目 `first_D0_transport_fix_v2_20261030` 中：

| 字段 | 当前值 |
|---|---|
| `upload_attempt2_explicitly_authorized` | `true` |
| `stat_only_server_connection_authorized` | `true` |
| `upload_authorized` | `false` |
| `stat_execution_authorized` | `false` |
| `server_connection_authorized` | `false` |
| `server_write_authorized` | `false` |
| `map_execution_authorized` | `false` |
| `formal_extraction_authorized` | `false` |

前两个 true 是历史叙事/批准事实字段，不是当前 runner 的动作开关。

## 2. 现有 runner 是否能只凭它们连接

结论：**不能。** 在当前项目已保存的 Python runner 中，没有代码读取这两个字段。对
`aris-handoff` 和 `.aris` 的 `*.py` 精确搜索，两个字段名均为 0 命中。

- `first_d0_server_request_runner_v2.py` 和 v3 的 `require_policy()` 只允许 upload/stat：
  upload 必须同时满足 `upload_authorized=true`、`server_connection_authorized=true`、
  `server_write_authorized=true`；stat 必须同时满足 `stat_execution_authorized=true`、两个
  server 开关为 true 和 `upload_status=PASS`。当前前述动作/连接/写入开关均为 false，
  所以会在 `Popen` 前拒绝。
- 即使有人越权手工把这些主开关改成 true，v2/v3 的固定记录目录
  `UPLOAD_V2_ATTEMPT1`、`STAT_V2_ATTEMPT1`、`STAT_V3_ATTEMPT1` 当前都已存在；
  `make_record()` 要求目录不存在，仍会在 SSH 前拒绝。这个事实不是授权替代品，只是第二
  层静态阻断。
- v4/v5/v6 虽读取同一旧条目，但只把 `stat_v3_status` 和固定 S/M 当作已完成元数据前置；
  它们的连接权由各自不同 policy 条目的动作开关控制，不读取这两个残留字段。
- `scaleout_light_runner_v4.py`、批次 runners、通用 GPU runner 和新时钟 runner 都使用
  自己的 policy 条目，不使用这两个字段。

因此，两个残留 true 字段本身不能让任何已检查的项目 runner 建立服务器连接。没有运行
runner 或网络探针来验证，因为用户只授权只读报告。结论限于当前工作区保存并检索到的
代码；无法对项目外、未保存或未来新写的脚本作保证。

## 3. 处理边界

按用户要求，本轮不修改这两个历史字段，也不修改真实 policy。若以后要清理，只能作为
单独、按键修改且保留历史语义的 policy 维护动作，不应与时钟或批次批准混在一起。

