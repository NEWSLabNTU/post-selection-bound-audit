# tool-upload 第 1 次：验收报告（执行请求 v5 第 4 节）

结论：工程 PASS。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

| 条件 | 结果 |
|---|---|
| returncode | 0 |
| transport error | 空 |
| stdin 完整送出 | 是，126,893 字节，`stream_errors` 为空 |
| stderr | 0 字节 |
| 用时 | 0.75 秒（上限 120 秒） |
| 重试、清理 | 都没有 |
| 服务器回读 | 4 个文件都有 `FINAL … mode=400 nlink=1` 行，随后是 `TOOL_UPLOAD_COMPLETE files=4` |
| 回读 SHA 与本机文件 | 逐个相同（见下） |

| 文件 | SHA-256 |
|---|---|
| `formal_scaleout_remote_worker_v11.py` | `f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4` |
| `proc_io_supervisor_v9.py` | `16b4fb056aedcc2d3e8b1d9a34d8d97f048a84bf70aa53a617fbed57569f8ffe` |
| `formal_parent_receipt_v3.py` | `8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab` |
| `scaleout_handshake_probe_v2.py` | `7481252a207cf673826befa4a668bc89186bf7a452b3adc984be81ee6dd549d1` |

服务器目录：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_v2`。

`SUMMARY.json` SHA `db3ed0c681dd314b07977a76fc8c917aedfb32b2ca61f1250563696c9da57b32`，状态 `TOOL_UPLOAD_PASS_PENDING_ACCEPTANCE`。

## 边界

- 预检读数：load1=12.65、可用内存 38,484,844 KiB、I/O PSI 0.00/0.00，都在门槛内。load1 比之前的动作高，来源没有查；门槛是 24。
- 命令记录里没有另一主线的路径。脚本只访问本线目录和 `/proc`。
- 服务器上的 SHA 由脚本里的 `sha256sum` 比对保证，输出行打印的是脚本内的固定值。任何一步失败，脚本在 `set -e` 下退出，不会走到 `TOOL_UPLOAD_COMPLETE`。这次没有另外连接服务器复读。
- 没有读取 DB、GPKG、数组、标签或地图。

## 连接是否正常结束

ssh 退出码 0，没有传输错误，没有超时。按占用约定第 2 节，这个动作的连接正常结束。作者没有连接服务器去看 sshd 是否已退出。

## 执行方式

- 执行者 Claude Opus 5.5。gate open、close 是普通本机调用。runner 只运行一次，命令与请求 v5 第 3 节逐字相同，只对这一条命令用 `dangerouslyDisableSandbox=true`。
- 用户确认到 gate open 在同一分钟内（gate open 23:03:59），runner 启动 23:04:11，符合 4 分钟的要求。用户批准的确切时刻没有记录，以另一主线 23:02 的核对和 gate open 时间为界。
- `SUMMARY.json` 的 `private_key_path_recorded=false`。
- policy：open 前 `4c4eeacb…b564`，open 后 `a4846d19…55c2`，close 后 `2698dc18…1684`，全部开关关闭。
