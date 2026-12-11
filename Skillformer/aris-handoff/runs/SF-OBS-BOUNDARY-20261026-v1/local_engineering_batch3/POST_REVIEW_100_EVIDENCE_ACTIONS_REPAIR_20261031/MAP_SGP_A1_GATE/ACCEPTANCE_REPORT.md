# 新加坡地图复查第 1 次：验收报告（请求 v2 第 5 节）

结论：工程 PASS。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。用户在批准这一步时已同意这种验收方式。

| 条件 | 结果 | 依据 |
|---|---|---|
| transport 三步 | returncode 0、0、0；transport error null；stderr 0 B | 本地记录 |
| 报告 schema、城市、角色 | v4、singapore、D0 | execute 脚本内的断言（失败会非零退出） |
| 固定父日志 | `2021.09.10.07.07.06_veh-49` | runner 本地解析 |
| `aligned_by_precommitted_rule` | true | 脚本断言、runner 解析 |
| `future_target_or_label_read`、`directory_listing` | false、false | 脚本断言 |
| 监督器 | completed，leader exit 0，group clear，最终计量完整，无错误、无触发 | 脚本断言 |
| read_bytes | 173,903,872 ≤ 2,619,465,728 | runner 解析 |
| rchar | 46,782,499 ≤ 2,424,799,232 | runner 解析 |
| `final_output_bytes` | 0，`visible_output` 不存在 | 脚本断言、runner 解析 |
| report、stdout、stderr 大小 | 6,113、83、0 B，都不超过 48 MiB | runner 解析 |
| 重试、清理 | 都没有 | `SUMMARY.json` |

服务器报告：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/map_recheck_v4_singapore_attempt1/report.json`

- report SHA `f93a8f18edd9c048088251f876fa31ec50ae0e8e585fb4fa4a43188054599e30`
- receipt SHA `f594b59f12c3dc2f8a2629b5df1e00e306b638d0ec4ce72eee6fd9fb53491b0e`
- `SUMMARY.json` SHA `31aa4758bd155c0a506a4aa1138091ccb3ac982d6c5f2697b24d0f40fb6e37f3`

## 边界

- 真实地图工具第一次在监督器下运行：这一次已验证。execute 全程约 8 秒，远低于 900 秒上限。
- 预检读数：prepare 时 load1=6.29、可用内存 43,885,676 KiB、I/O PSI 0.00/0.00。execute 的读数只在服务器上。
- 报告正文还在服务器上。上面的字段由服务器脚本断言，我没有看到报告正文，也没有检查对齐的具体数值。回读是另一个动作，需要单独批准。
- 这只验证新加坡一个父日志的地图对齐，是工程门，不是科学结论。
- 只读了这个父日志的白名单字段和城市地图，没有读 A、B、标签或另一主线的 `data/h5`、`runtime`。这一条依据工具代码和报告字段，不是服务器侧的独立监控。
- policy：open 前 `9b5466bd…34aa`，open 后 `909e53d3…52c4`，close 后 `6252c15a…34c7`，全部开关关闭，其他 46 个条目聚合值 `f1be3f47…ec97` 不变。
