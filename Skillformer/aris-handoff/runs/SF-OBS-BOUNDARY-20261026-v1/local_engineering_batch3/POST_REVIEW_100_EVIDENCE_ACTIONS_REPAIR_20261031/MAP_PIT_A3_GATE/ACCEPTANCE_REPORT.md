# 匹兹堡地图复查（map-recheck attempt 3）：验收报告（请求 v2 第 5 节）

结论：工程 PASS。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

| 条件 | 结果 | 依据 |
|---|---|---|
| transport 三步 | returncode 0、0、0；transport error null；stderr 0 B | 本地记录 |
| 报告 schema、城市、角色 | v4、pittsburgh、D0 | execute 脚本内的断言（失败会非零退出） |
| 固定父日志 | `2021.09.03.17.40.20_veh-42` | runner 本地解析 |
| `aligned_by_precommitted_rule` | true | 脚本断言、runner 解析 |
| `future_target_or_label_read`、`directory_listing` | false、false | 脚本断言 |
| 监督器 | completed，leader exit 0，group clear，最终计量完整，无错误、无触发 | 脚本断言 |
| read_bytes | 41,422,848 ≤ 2,647,838,720 | runner 解析 |
| rchar | 50,550,349 ≤ 2,538,291,200 | runner 解析 |
| `final_output_bytes` | 0，`visible_output` 不存在 | 脚本断言、runner 解析 |
| report、stdout、stderr 大小 | 4,649、83、0 B，都不超过 48 MiB | runner 解析 |
| 重试、清理 | 都没有 | `SUMMARY.json` |

服务器报告：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/map_recheck_v4_pittsburgh_attempt3/report.json`

- report SHA `e65d63eb4b50652f23cb91728e8941604adb9a4f295a05ebdc905f0bd8f2801d`
- receipt SHA `9c2fd58ca13302fa93780d17cc479ab611934b026b6a9674e4da09c1ad3b425c`
- `SUMMARY.json` SHA `8c342303ee92e4e0115cc6ee9382d087d354702f92f1f5942646e7d640d775fe`

## 边界

- execute 全程约 2.4 秒。
- 预检读数：prepare 时 load1=7.47、可用内存 40,572,612 KiB、I/O PSI some 1.56、full 1.50。都在门槛内，但 I/O 压力比前几次（0.00）高，可用内存也少了约 3 GB。这些读数是在我们的工具启动之前取的，所以来自服务器上别的进程；是谁我不知道。
- 报告正文还在服务器上，对齐的具体数值没有看过，等跑完四城后一起回传。
- 这是一个父日志的工程门，不是科学结论。
- policy：open 前 `f7109c81…260f`，open 后 `c1607cd1…8db6`，close 后 `c1b518c9…0c6f`，全部开关关闭，其他 46 个条目聚合值 `f1be3f47…ec97` 不变。

## 执行方式

- 执行者 Claude Opus 5.5。gate open、close 是普通本机调用。runner 只运行一次，命令与请求 v2 第 4 节逐字相同，后台运行，只对这一条命令用 `dangerouslyDisableSandbox=true`（对应 Codex 的 `require_escalated`）。
- 宿主确认：我这边没有看到提示。用户那边是否看到：无法确定。本机当时是否真的有沙箱限制：无法确定。
- `SUMMARY.json` 的 `private_key_path_recorded=false`。
