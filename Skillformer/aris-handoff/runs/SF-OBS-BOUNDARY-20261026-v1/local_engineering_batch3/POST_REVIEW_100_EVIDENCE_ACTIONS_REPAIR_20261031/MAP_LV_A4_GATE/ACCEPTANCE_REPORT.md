# 拉斯维加斯地图复查（map-recheck attempt 4）：验收报告（请求 v2 第 5 节）

结论：工程 PASS。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

| 条件 | 结果 | 依据 |
|---|---|---|
| transport 三步 | returncode 0、0、0；transport error null；stderr 0 B | 本地记录 |
| 报告 schema、城市、角色 | v4、las_vegas、D0 | execute 脚本内的断言（失败会非零退出） |
| 固定父日志 | `2021.05.14.18.15.19_veh-35` | runner 本地解析 |
| `aligned_by_precommitted_rule` | true | 脚本断言、runner 解析 |
| `future_target_or_label_read`、`directory_listing` | false、false | 脚本断言 |
| 监督器 | completed，leader exit 0，group clear，最终计量完整，无错误、无触发 | 脚本断言 |
| read_bytes | 110,526,464 ≤ 5,554,372,608 | runner 解析 |
| rchar | 110,332,582 ≤ 14,164,426,752 | runner 解析 |
| `final_output_bytes` | 0，`visible_output` 不存在 | 脚本断言、runner 解析 |
| report、stdout、stderr 大小 | 17,090、83、0 B，都不超过 48 MiB | runner 解析 |
| 重试、清理 | 都没有 | `SUMMARY.json` |

服务器报告：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/map_recheck_v4_las_vegas_attempt4/report.json`

- report SHA `9cb106840284f3f2ad5a1236b6f66cb40a1d8931e841f94bfc13683034f876ff`
- receipt SHA `17b9d4e4af3fb8e2853d0a5e22f86a62923458410119c31eb58bd096539858db`
- `SUMMARY.json` SHA `523a2d575a1ab73da94020137d91648548a852984c7e658c43a5d88cf4209d7a`

## 边界

- execute 全程约 3.8 秒。
- 预检读数：prepare 时 load1=9.98、可用内存 42,400,168 KiB、I/O PSI 0.26/0.25，都在门槛内。
- 报告正文还在服务器上，对齐的具体数值没有看过，等回传。
- 这是一个父日志的工程门，不是科学结论。
- policy：open 前 `24438520…90c0`，open 后 `f313ba9b…d87d`，close 后 `fb27259e…cdf9`，全部开关关闭，其他 46 个条目聚合值 `f1be3f47…ec97` 不变。

## 执行方式

- 执行者 Claude Opus 5.5。gate open、close 是普通本机调用。runner 只运行一次，命令与请求 v2 第 4 节逐字相同，后台运行，只对这一条命令用 `dangerouslyDisableSandbox=true`（对应 Codex 的 `require_escalated`）。
- 宿主确认：我这边没有看到提示。用户那边是否看到：无法确定。本机当时是否真的有沙箱限制：无法确定。
- `SUMMARY.json` 的 `private_key_path_recorded=false`。
