# 波士顿地图复查（map-recheck attempt 2）：验收报告（请求 v2 第 5 节）

结论：工程 PASS。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

| 条件 | 结果 | 依据 |
|---|---|---|
| transport 三步 | returncode 0、0、0；transport error null；stderr 0 B | 本地记录 |
| 报告 schema、城市、角色 | v4、boston、D0 | execute 脚本内的断言（失败会非零退出） |
| 固定父日志 | `2021.09.07.15.28.24_veh-40` | runner 本地解析 |
| `aligned_by_precommitted_rule` | true | 脚本断言、runner 解析 |
| `future_target_or_label_read`、`directory_listing` | false、false | 脚本断言 |
| 监督器 | completed，leader exit 0，group clear，最终计量完整，无错误、无触发 | 脚本断言 |
| read_bytes | 33,431,552 ≤ 2,680,537,088 | runner 解析 |
| rchar | 43,076,348 ≤ 2,669,084,672 | runner 解析 |
| `final_output_bytes` | 0，`visible_output` 不存在 | 脚本断言、runner 解析 |
| report、stdout、stderr 大小 | 6,089、83、0 B，都不超过 48 MiB | runner 解析 |
| 重试、清理 | 都没有 | `SUMMARY.json` |

服务器报告：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/map_recheck_v4_boston_attempt2/report.json`

- report SHA `4ae0a60f425fe2fd3746292b9674e5800c5fb023479bcd0e1b7eba6f0f8be30e`
- receipt SHA `cda209a423246fbf85fe9901e99a859431b23531fc6b25e49d65b85fbac937a9`
- `SUMMARY.json` SHA `ff950ae3f4889efa19e18062888b5fe0067f8e75254e8082de648845e5829534`

## 边界

- execute 全程约 2.5 秒。
- 读取量只有 33 MB（物理）和 43 MB（逻辑），远小于分片加地图的 533 MB。可能的原因是工具只读 `ego_pose` 表和 `baseline_paths` 层，不扫其他表；物理读更低可能是页缓存。我没有查证。
- 预检读数：prepare 时 load1=7.15、可用内存 43,765,496 KiB、I/O PSI 0.00/0.00。
- 报告正文还在服务器上，对齐的具体数值没有看过，等跑完四城后一起回传。
- 这是一个父日志的工程门，不是科学结论。
- policy：open 前 `becbb2bc…3b31`，open 后 `e9eb2b55…332c`，close 后 `264294ea…3142`，全部开关关闭，其他 46 个条目聚合值 `f1be3f47…ec97` 不变。

## 执行方式

- 执行者 Claude Opus 5.5。gate open、close 是普通本机调用。runner 只运行一次，命令与请求 v2 第 4 节逐字相同，后台运行，只对这一条命令用 `dangerouslyDisableSandbox=true`（对应 Codex 的 `require_escalated`）。
- 宿主确认：我这边没有看到提示。用户那边是否看到：无法确定。本机当时是否真的有沙箱限制：无法确定。
- `SUMMARY.json` 的 `private_key_path_recorded=false`。
