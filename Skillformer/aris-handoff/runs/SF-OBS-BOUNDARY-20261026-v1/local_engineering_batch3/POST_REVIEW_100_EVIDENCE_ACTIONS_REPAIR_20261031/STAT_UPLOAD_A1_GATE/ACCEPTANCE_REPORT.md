# stat-report-upload 第 1 次：验收报告（请求 v2 第 4 节）

结论：工程 PASS（尚未用 `record-result` 登记）。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

| 条件 | 结果 |
|---|---|
| 三步 returncode | 0、0、0 |
| 三步 transport error | 全部 null |
| raw stdin `stream_complete` | prepare、finalize 都是 true；流入字节的 SHA 与批准的脚本相同 |
| stderr | 三步都是 0 B |
| 服务器回读：尝试编号 | `attempt=1` |
| 服务器回读：SHA | `b2de1b37…19d6`，与本地重算一致 |
| 服务器回读：字节数 | 1,093,148 |
| 服务器回读：类型 | finalize 脚本的 `test -f`、`test ! -L`、`realpath` 全部通过（`set -e` 下任一失败都会退出非零） |
| 服务器回读：硬链接和 mode | `nlink=1`，`mode=400` |
| `SUMMARY.json` | `TRANSPORT_PASS_PENDING_REQUEST_ACCEPTANCE`，SHA `8fdf05ed0647bda2068d2626b9d6848718ad842ce050b2b3c2cbef0aceebd8fd` |
| 重试、清理 | 都没有 |

服务器文件：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/evidence/full_stat_v3_attempt3_upload_attempt1/stat_report.json`

## 边界

- 服务器预检读数：prepare 时 load1=3.63、可用内存 44,768,540 KiB、I/O PSI 0.00/0.00；finalize 时 load1=3.50、可用内存 44,767,128 KiB、I/O PSI 0.00/0.00。全部在门槛内。
- 命令记录里没有另一主线的路径（搜索 `unitraj`、`data/h5`、`runtime/`，0 处匹配）。脚本也只访问本线目录和 `/proc`。
- 服务器上的 SHA 由 finalize 脚本的 `sha256sum` 比对保证，输出行打印的是脚本内的固定值。这次没有另外连接服务器复读。
- policy：open 前 `4ebbf78e…19e2`，open 后 `60460df1…3182`，close 后 `6ae812cf…c0fb`。全部开关关闭，`execution_forbidden=true`，其他 46 个条目聚合值仍是 `f1be3f47…ec97`。
- 本次没有读取 DB、GPKG、数组、标签或地图，也没有运行 stat。
