# 波士顿报告回传（readback attempt 2）：验收报告（请求 v2 第 4 节）

结论：工程 PASS。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

## 请求条件

| 条件 | 结果 |
|---|---|
| 三方 SHA | 服务器、传输字节、本地重算都是 `4ae0a60f…e30e`，与 policy 固定值相同 |
| 字节数 | 6,089 |
| schema | `skillformer_server_parent_map_report_v4` |
| 城市、角色、父日志 | boston、D0、`2021.09.07.15.28.24_veh-40` |
| `aligned_by_precommitted_rule` | true |
| `future_target_or_label_read`、`directory_listing` | false、false |
| transport | returncode 0，stderr 0 B，流式完整，没有重试 |

`SUMMARY.json` SHA `45440a3df39be0e9ad97913fd2235f5c81d9cbccea4ec9935bd5d9b884eb62ad`。

## 我对报告数值的检查（不在请求条件内）

| 项目 | 中位数（m） | p95（m） | 最大（m） | 5 m 内比例 | 是否过门槛 |
|---|---:|---:|---:|---:|---|
| 实际 | 0.328 | 1.520 | 1.904 | 1.00 | 是 |
| 东移 5 m | 1.204 | 4.263 | 5.211 | 0.96 | 否 |
| 北移 5 m | 1.524 | 5.096 | 5.429 | 0.92 | 否 |
| 东移 50 m | 14.644 | 32.390 | 42.407 | 0.38 | 否 |
| 北移 50 m | 23.839 | 46.457 | 50.049 | 0.20 | 否 |

门槛：中位数 ≤ 1.0 m，p95 ≤ 3.0 m，5 m 内比例 ≥ 0.95。规则要求实际过、50 m 对照不过，都满足。

- 6 个分片的 ego_pose 数之和是 118,098，与总数相同；分片字节数之和是 278,966,272，等于请求里的 S。
- 6 个分片的 `map_version` 都是 `us-ma-boston`；地图版本 9.12.1817；投影 EPSG:32619（UTM 19N，米），符合波士顿；`baseline_paths` 3,019 条。

## 限制

- 只取了 50 个等距样本，这是预先固定的工程设计。
- 地图 SHA 这次没有重算，来自部署时的记录。
- 这是一个父日志的工程门，不是科学结论，也不授权提取。

## 执行方式

- 执行者 Claude Opus 5.5。gate open、close 是普通本机调用。runner 只运行一次，命令与请求 v2 第 3 节逐字相同，只对这一条命令用 `dangerouslyDisableSandbox=true`（对应 Codex 的 `require_escalated`）。
- 宿主确认：我这边没有看到提示。用户那边是否看到：无法确定。本机当时是否真的有沙箱限制：无法确定。
- `SUMMARY.json` 的 `private_key_path_recorded=false`。
- policy：open 前 `a25804ad…59fd`，open 后 `0bea6fdb…d0fb`，close 后 `8d6397b5…bb73`，全部开关关闭，其他 46 个条目聚合值 `f1be3f47…ec97` 不变。
