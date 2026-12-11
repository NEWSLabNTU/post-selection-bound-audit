# calib01 control-upload 第 1 次：验收报告（执行请求 v4 第 4 节）

结论：工程 PASS。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

| 条件 | 结果 |
|---|---|
| returncode | 0 |
| transport error | 空 |
| stdin 完整送出 | 是，20,073 字节，`stream_errors` 为空 |
| stderr | 0 字节 |
| 用时 | 1.09 秒（上限 120 秒） |
| 重试、清理 | 都没有 |
| 服务器回读 | 3 个文件都有 `FINAL … mode=400 nlink=1` 行，随后是 `CONTROL_UPLOAD_COMPLETE files=3` |
| 回读 SHA 与本机 bundle | 逐个相同 |

| 文件 | SHA-256 |
|---|---|
| `extraction_request.json` | `44bfa5bb08bdb07a6ee2154c4f9f81a9429137a1c36aff111a79e091f33c01a9` |
| `control_policy.json` | `dedbbaa5e0a544b4eeaf67f0f77d5ed7f6894d52395e4ea0895775d2fe94f0e3` |
| `worker_request.json` | `3ea471f774a0378e8060a8f98bb259e89ee605eed34f73cd8372963150c0796d` |

服务器目录：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/calib01/2021.08.25.18.10.09_veh-28/`。

`SUMMARY.json` SHA `63834d989242717181fdb33b77aec782391b38ef975f87d231410e0627a17f91`，状态 `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。

## 边界

- 预检读数：load1=3.04、可用内存 43,490,908 KiB、I/O PSI 0.00/0.00，都在门槛内。
- 服务器上的 SHA 由脚本里的 `sha256sum` 比对保证，输出行打印的是脚本内的固定值。这次没有另外连接服务器复读。worker 启动时会再次比对这些文件的 SHA。
- 命令记录里没有另一主线的路径。`extraction_request.json` 的内容里有 DB 路径，这个动作不打开它们。
- 没有读取 DB、GPKG、数组、标签或地图。

## 连接是否正常结束

ssh 退出码 0，没有传输错误，没有超时。这条连接属于本次占用，释放时计入。作者没有连接服务器去看 sshd 是否已退出。

## 批准和执行方式

- 用户回复“批准”，回答的是列明全部条件的问题，问题原文保存在批准记录里。
- gate open 09:14:43，runner 只运行一次，命令与执行请求 v4 第 3 节的形式相同，只对这一条命令用 `dangerouslyDisableSandbox=true`；gate close 09:14:55。
- policy：open 前 `638af4a8…375f`，open 后 `539bfdc9…334a`，close 后 `b82fc3e3…823e`，全部开关关闭。
