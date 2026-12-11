# calib02 control-upload 第 1 次：验收报告（执行请求 v4 第 4 节）

结论：工程 PASS。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

| 条件 | 结果 |
|---|---|
| returncode | 0 |
| transport error | 空 |
| stdin 完整送出 | 是，37,763 字节，`stream_errors` 为空 |
| stderr | 0 字节 |
| 用时 | 1.08 秒（上限 120 秒） |
| 重试、清理 | 都没有 |
| 服务器回读 | 6 个文件都有 `FINAL … mode=400 nlink=1` 行，随后是 `CONTROL_UPLOAD_COMPLETE files=6` |
| 回读 SHA 与本机 bundle | 逐个相同 |

| 父日志 | 文件 | SHA-256 |
|---|---|---|
| `2021.06.14.13.29.49_veh-16` | `extraction_request.json` | `ef46da2830eaeef6ee4027f53afc3118063fe32303957baf5c931250f16bbeb0` |
| `2021.06.14.13.29.49_veh-16` | `control_policy.json` | `68a8abfff55b4006b76ead7e980497bf8d907238b461554db4f17c338ac84edf` |
| `2021.06.14.13.29.49_veh-16` | `worker_request.json` | `0d8589b36ebb2cd897aecd0389a6343d881fb81b4d3a2e5f7d3a166322332bc2` |
| `2021.09.30.07.54.03_veh-50` | `extraction_request.json` | `d0c35eb360ba4dd8b0df72cbf228e8d564e2f490af52556deaa85d180acefa0d` |
| `2021.09.30.07.54.03_veh-50` | `control_policy.json` | `50130d1f14596e479dcda3aa0d5a85f30ddfd7945984069b571a373c518e1eaf` |
| `2021.09.30.07.54.03_veh-50` | `worker_request.json` | `0cbd3c2a13b0cf034827e3106d4944902fda45e5cd7673f27080bf148dea5d80` |

服务器目录：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/calib02/`。

`SUMMARY.json` SHA `152dff223b084fc9466d9366c6b6164bf90ef6d77dd4818920e1da68b318b50e`，状态 `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。

## 预检读数：比 calib01 高，要记下来

| 读数 | calib02 | calib01 | 上传硬门槛 | 提取开始的保守门槛 |
|---|---|---|---|---|
| load1 | 7.42 | 3.04 | ≤ 24 | 无 |
| 可用内存 KiB | 41,858,860 | 43,490,908 | ≥ 8,388,608 | 无 |
| I/O some avg60 | 2.69 | 0.00 | ≤ 10 | ≤ 2 |
| I/O full avg60 | 2.41 | 0.00 | ≤ 5 | ≤ 1 |

上传的硬门槛都满足。I/O 两项高于提取开始用的保守门槛。提取开始前，worker 会自己采样，要连续两个样本通过保守门槛才开始；等不到就拒绝，不放宽。

这些读数说明当时服务器上有别的 I/O。来源未查：这个动作没有列进程，作者也没有另外连接去看。所以这份记录不能确认也不能否定“另一主线没有服务器动作”，那一条的依据仍然只是用户本人的担保。

## 边界

- 服务器上的 SHA 由脚本里的 `sha256sum` 比对保证，输出行打印的是脚本内的固定值。这次没有另外连接服务器复读。worker 启动时会再次比对这些文件的 SHA。
- 命令记录里没有另一主线的路径。`extraction_request.json` 的内容里有 DB 路径，这个动作不打开它们。
- 没有读取 DB、GPKG、数组、标签或地图。

## 连接是否正常结束

ssh 退出码 0，没有传输错误，没有超时。这条连接属于本次占用，释放时计入。作者没有连接服务器去看 sshd 是否已退出。

## 批准和执行方式

- 用户回复“批准上传和提取”，回答的是列明全部条件的问题，问题原文保存在批准记录里。作者看到回复后记录的时刻是 09:35:14，这不是回复发出的时刻。
- 占用由用户本人担保，另一主线这次没有自己确认，这与执行请求 v4 第 2 节写的“另一主线明确确认”不同。`HOLD_TEXT.txt` 如实记录了这一点。
- gate open 09:35:24，runner 只运行一次，09:36:40 启动，命令与执行请求 v4 第 3 节的形式相同，只对这一条命令用 `dangerouslyDisableSandbox=true`；gate close 09:36:49。
- policy：open 前 `63ad7fc1…3df0`，open 后 `2846eaaa…9d77`，close 后 `72a6ce54…edaa`，全部开关关闭。
