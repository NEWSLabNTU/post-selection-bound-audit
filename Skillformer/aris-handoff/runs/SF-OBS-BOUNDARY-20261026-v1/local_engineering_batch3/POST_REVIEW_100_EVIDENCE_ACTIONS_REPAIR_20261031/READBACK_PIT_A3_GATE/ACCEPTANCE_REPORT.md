# 匹兹堡报告回传（readback attempt 3）：验收报告（请求 v2 第 4 节）

结论：工程 PASS。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

## 请求条件

| 条件 | 结果 |
|---|---|
| 三方 SHA | 服务器、传输字节、本地重算都是 `e65d63eb…801d`，与 policy 固定值相同 |
| 字节数 | 4,649 |
| schema | `skillformer_server_parent_map_report_v4` |
| 城市、角色、父日志 | pittsburgh、D0、`2021.09.03.17.40.20_veh-42` |
| `aligned_by_precommitted_rule` | true |
| `future_target_or_label_read`、`directory_listing` | false、false |
| transport | returncode 0，stderr 0 B，流式完整，没有重试 |

`SUMMARY.json` SHA `a978d9038740a112c947b7b33c93e10f0a63b1873a5de6d6a645fd1490ccdbff`。

## 我对报告数值的检查（不在请求条件内）

| 项目 | 中位数（m） | p95（m） | 最大（m） | 5 m 内比例 | 是否过门槛 |
|---|---:|---:|---:|---:|---|
| 实际 | 0.227 | 1.114 | 3.212 | 1.00 | 是 |
| 东移 5 m | 1.250 | 4.526 | 5.058 | 0.98 | 否 |
| 北移 5 m | 1.596 | 3.785 | 4.620 | 1.00 | 否 |
| 东移 50 m | 28.976 | 45.446 | 49.039 | 0.20 | 否 |
| 北移 50 m | 22.910 | 41.030 | 42.360 | 0.06 | 否 |

门槛：中位数 ≤ 1.0 m，p95 ≤ 3.0 m，5 m 内比例 ≥ 0.95。规则要求实际过、50 m 对照不过，都满足。

- 3 个分片的 ego_pose 数之和是 183,771，与总数相同；分片字节数之和是 313,593,856，等于请求里的 S。
- 3 个分片的 `map_version` 都是 `us-pa-pittsburgh-hazelwood`；地图版本 9.17.1937；投影 EPSG:32617（UTM 17N，米），符合匹兹堡；`baseline_paths` 962 条。
- 实际最大距离 3.212 m，是目前四城里已看到的最大值。规则不限制最大值，这也不影响判定，但单个样本离车道中心线超过 3 m 的情况值得记下；原因没有查。

## 限制

- 只取了 50 个等距样本，这是预先固定的工程设计。
- 地图 SHA 这次没有重算，来自部署时的记录。
- 这是一个父日志的工程门，不是科学结论，也不授权提取。

## 执行方式

- 执行者 Claude Opus 5.5。gate open、close 是普通本机调用。runner 只运行一次，命令与请求 v2 第 3 节逐字相同，只对这一条命令用 `dangerouslyDisableSandbox=true`（对应 Codex 的 `require_escalated`）。
- 宿主确认：我这边没有看到提示。用户那边是否看到：无法确定。本机当时是否真的有沙箱限制：无法确定。
- `SUMMARY.json` 的 `private_key_path_recorded=false`。
- policy：open 前 `478829cb…2b12`，open 后 `4834ac14…6d28`，close 后 `cdae79ae…44c3`，全部开关关闭，其他 46 个条目聚合值 `f1be3f47…ec97` 不变。
