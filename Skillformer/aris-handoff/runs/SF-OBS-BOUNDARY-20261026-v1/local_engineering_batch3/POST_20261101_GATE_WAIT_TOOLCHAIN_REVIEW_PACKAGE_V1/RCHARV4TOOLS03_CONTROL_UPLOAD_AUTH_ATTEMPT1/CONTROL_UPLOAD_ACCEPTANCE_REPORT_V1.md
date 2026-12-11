# rcharv4tools03 control-upload 工程验收

结论：**FAILED**。本次固定 runner 只启动一次；没有重试、清理或自动重连。`tools03-t7-coexist-hold` 尚未释放。

## 1. 时间与锁状态

- 批准记录完成：2026-11-01 21:26:34.6714346 +08:00。
- gate 打开：2026-11-01 21:26:43.750465 +08:00。
- SSH runner 开始：2026-11-01 21:26:54.005471 +08:00；距批准记录约 19.33 秒，满足 4 分钟限制且早于 21:50。
- SSH runner 结束：2026-11-01 21:56:54.744240 +08:00。
- 实际墙钟：1,800.75 秒。
- gate 关闭：2026-11-01 21:57:04.649940 +08:00；close audit SHA-256 `692bb43316c72020834e565b110cef99971bde5a834a74ddc8cb9b574d29280b`。
- close 后 policy SHA-256 `a8f9a84ff5c72d1cd7b23500738fb7c5babd8a00f1860291ba68260d4b3427b2`；授权开关全 false、`execution_forbidden=true`、`active_action=null`。

## 2. runner 结果

- runner 退出码：1。
- summary 状态：`CONTROL_UPLOAD_FAILED_PARTIAL_PRESERVED_NO_RETRY`。
- transport error：null；stream complete：true；stderr 50 B。
- stdout SHA-256：`9c5ec7c1e3f938c561da1ae1221543ff35235b0a4cdebde3a71036a5253d9b63`。
- stderr SHA-256：`ed4bce0f029dfc45edc1eb760928d800a3c1d8dd5c841b534f69379d53790dfe`。
- summary SHA-256：`a8966a5235d2c327faee0cd2049627f844c47c20b00880fce1c2b0419e76293e`。

stderr 完整内容：

```text
PREFLIGHT_TIMEOUT samples=60 elapsed_seconds=1800
```

stderr 非空，因此不满足验收门槛。

## 3. 四项硬门槛与等待

共记录 60 个样本，约每 30 秒一次；全部 `hard_pass=false`。完整逐样本读数保存在 `PREFLIGHT_SAMPLES.json`，SHA-256 `ef677107d26f723879dac13ce570932d10e4cdd0e456aeb12d90f15e54c4b8be`。

- load1：60/60 超过 24；最小 39.73，最大 222.20。
- MemAvailable：0/60 低于 8,388,608 KiB；最小 18,792,500 KiB，最大 26,152,968 KiB。
- I/O some avg60：6/60 超过 10；最小 0.00，最大 42.69。
- I/O full avg60：0/60 超过 5；最小 0.00，最大 2.72。

因此决定性阻塞项是每次都超限的 load1；部分时刻 I/O some 也超限。门槛没有放宽。

## 4. 八条 FINAL 核对

stdout 中 `FINAL` 行数量为 **0**。下列 8 个固定对象均没有 FINAL 回读证据，所以路径、SHA、mode 400、nlink 1 均不能认定通过：

| 固定远端路径 | 预期 SHA-256 | FINAL 证据 |
|---|---|---|
| `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2/formal_rchar_formula_v4.py` | `ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6` | 缺失 |
| `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2/formal_scaleout_remote_worker_v13.py` | `0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0` | 缺失 |
| `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2/formal_scaleout_remote_worker_v12.py` | `e385043cf21801c6e35f3db2cc7b64e9fe52d3ce82f937ba4dbc80a43e154132` | 缺失 |
| `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2/formal_scaleout_remote_worker_v11.py` | `f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4` | 缺失 |
| `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2/proc_io_supervisor_v10.py` | `8c4061c13b21385075d5c70f4a7b7aa7af7146513554ef4ab9419500133ad154` | 缺失 |
| `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2/proc_io_supervisor_v9.py` | `16b4fb056aedcc2d3e8b1d9a34d8d97f048a84bf70aa53a617fbed57569f8ffe` | 缺失 |
| `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2/formal_parent_receipt_v4.py` | `4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863` | 缺失 |
| `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2/formal_parent_receipt_v3.py` | `8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab` | 缺失 |

脚本固定控制流只有在四闸放行后才首次 `mkdir`；本次 60 个样本均未放行，stdout 也没有任何 FINAL。由现有证据可判定上传没有获得验收、不能登记 PASS。没有获批新的服务器连接去独立 stat 远端目录，因此不把“远端目录不存在”写成额外实测事实。

## 5. 范围

没有执行 batch-extract、没有读取 DB、地图、数组或 GPU，没有读取 T7 的 `terminal.json`、`ps` 或其目录。请求、plan、控制脚本和 manifest 均未修改。占用继续保持，等待用户决定是否释放。
