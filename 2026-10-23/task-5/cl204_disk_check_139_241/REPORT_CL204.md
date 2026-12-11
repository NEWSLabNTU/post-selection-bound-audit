# CL204 只读核查报告

139 主副本的 40 个文件全部通过 SHA-256 逐字节重算校验（40 OK / 0 FAILED / 0 缺失）。

## 输入与范围

- brief SHA-256：`2d4f011e7c5df52305c9b20e77e9bca442892e3bb8b166ec9a0929cbcba49fd0`，本机核对一致。
- `expected_h5.sha256` SHA-256：`5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db`，40 行，本机与 139 核对一致。
- 引用裁定 SHA-256：`22eaf3f11f7143794c6aed67665a7afa41fb716a35ade6db5401794bc9824789`，本机核对一致。
- `T5` 对应本机 `D:\Codex\2026-10-23\task-5`。
- 139 校验工作目录：`/mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/`；原始清单以 base64 无损传入新建 `/mnt/wd/thsxw/cl204_check/expected_h5.sha256`，内容及相对路径未改写。
- 139 仅在新建 `/mnt/wd/thsxw/cl204_check/` 写入清单、后台包装程序、日志与状态；未删除、移动、修改数据文件。241 仅执行 `df`、`ls`、一级目录 `du -sb` 及 shell 控制语句，未读取文件内容。
- 每次 SSH 前均执行本机 `nvidia-smi` 并保存；139 首次成功 SSH 也记录一次。SSH 使用 `BatchMode=yes`，禁用密码及键盘交互认证；未连接 243，未用 sudo，未操作他人进程或已有终端；未调用 VPN。
- 首次 SSH 被本机网络沙箱拒绝（`Permission denied`，未到达远端），随后经工具权限放行成功连接。
- 139 远端时钟与本机记录有约 3 分钟差异；用时以远端 monotonic 计时，SSH 间隔以本机 epoch 计时。

## 139 完整性核查

后台包装程序通过 `setsid nohup` 脱离 SSH；实际校验命令为：

```sh
setsid nohup ionice -c2 -n7 nice -n 19 sha256sum -c /mnt/wd/thsxw/cl204_check/expected_h5.sha256 > /mnt/wd/thsxw/cl204_check/sha256sum.out 2>&1 < /dev/null
```

包装程序先检查 40 个文件存在，再启动该命令；每秒只检查自身输出，若出现 FAILED/缺失则终止本次校验子进程，不重试、不修复。远端进度仅经间隔至少 20 分钟的短只读 SSH 取得。

- 开始（UTC）：`2026-11-15T03:13:26.581127+00:00`。
- 结束（UTC）：`2026-11-15T04:09:52.211703+00:00`。
- 用时：**3385.631 秒**（56.427 分钟），含存在性预检与最多约 1 秒状态轮询延迟。
- 退出码：`0`；最终状态：`PASS`。

| 序号 | 相对路径 | 结果 |
|---:|---|---|
| 1 | `train-s02-batch-0001-autobot-full/0.h5` | OK |
| 2 | `train-s02-batch-0001-autobot-full/file_list.pkl` | OK |
| 3 | `train-s02-batch-0002-autobot-full/0.h5` | OK |
| 4 | `train-s02-batch-0002-autobot-full/file_list.pkl` | OK |
| 5 | `train-s02-batch-0003-autobot-full-r2/0.h5` | OK |
| 6 | `train-s02-batch-0003-autobot-full-r2/file_list.pkl` | OK |
| 7 | `train-s02-batch-0004-autobot-full/0.h5` | OK |
| 8 | `train-s02-batch-0004-autobot-full/file_list.pkl` | OK |
| 9 | `train-s02-batch-0005-autobot-full/0.h5` | OK |
| 10 | `train-s02-batch-0005-autobot-full/file_list.pkl` | OK |
| 11 | `train-s02-batch-0006-autobot-full-r2/0.h5` | OK |
| 12 | `train-s02-batch-0006-autobot-full-r2/file_list.pkl` | OK |
| 13 | `train-s02-batch-0007-autobot-full/0.h5` | OK |
| 14 | `train-s02-batch-0007-autobot-full/file_list.pkl` | OK |
| 15 | `train-s02-batch-0008-autobot-full/0.h5` | OK |
| 16 | `train-s02-batch-0008-autobot-full/file_list.pkl` | OK |
| 17 | `train-s02-batch-0009-autobot-full/0.h5` | OK |
| 18 | `train-s02-batch-0009-autobot-full/file_list.pkl` | OK |
| 19 | `train-s02-batch-0010-autobot-full/0.h5` | OK |
| 20 | `train-s02-batch-0010-autobot-full/file_list.pkl` | OK |
| 21 | `train-s02-batch-0011-autobot-full/0.h5` | OK |
| 22 | `train-s02-batch-0011-autobot-full/file_list.pkl` | OK |
| 23 | `train-s02-batch-0012-autobot-full/0.h5` | OK |
| 24 | `train-s02-batch-0012-autobot-full/file_list.pkl` | OK |
| 25 | `train-s02-batch-0013-autobot-full/0.h5` | OK |
| 26 | `train-s02-batch-0013-autobot-full/file_list.pkl` | OK |
| 27 | `train-s02-batch-0014-autobot-full/0.h5` | OK |
| 28 | `train-s02-batch-0014-autobot-full/file_list.pkl` | OK |
| 29 | `train-s02-batch-0015-autobot-full/0.h5` | OK |
| 30 | `train-s02-batch-0015-autobot-full/file_list.pkl` | OK |
| 31 | `train-s02-batch-0016-autobot-full/0.h5` | OK |
| 32 | `train-s02-batch-0016-autobot-full/file_list.pkl` | OK |
| 33 | `train-s02-batch-0017-autobot-full/0.h5` | OK |
| 34 | `train-s02-batch-0017-autobot-full/file_list.pkl` | OK |
| 35 | `train-s02-batch-0018-autobot-full/0.h5` | OK |
| 36 | `train-s02-batch-0018-autobot-full/file_list.pkl` | OK |
| 37 | `train-s02-batch-0019-autobot-full/0.h5` | OK |
| 38 | `train-s02-batch-0019-autobot-full/file_list.pkl` | OK |
| 39 | `train-s02-batch-0020-autobot-full/0.h5` | OK |
| 40 | `train-s02-batch-0020-autobot-full/file_list.pkl` | OK |

## 241 磁盘空间账

本机采集时间：`2026-11-15T03:16:30.088045+00:00` 至 `2026-11-15T03:16:34.347215+00:00`（UTC；台北时间为 UTC+08:00）。以下均为 bytes。

### `df -B1 /mnt/evo` 原文

```text
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1781490835456 166334480384  92% /mnt/evo
```

### `/mnt/evo/thsxw/` 每个一级子目录 `du -sb`

| 一级子目录 | 字节数 |
|---|---:|
| `/mnt/evo/thsxw/cl116_transfer` | 17435 |
| `/mnt/evo/thsxw/cl117_dev` | 87447346 |
| `/mnt/evo/thsxw/cl119_readbench` | 8469 |
| `/mnt/evo/thsxw/cl121_trainspeed` | 10334 |
| `/mnt/evo/thsxw/cl125_transfer` | 6402728 |
| `/mnt/evo/thsxw/skillformer_obs_boundary_v1_data` | 23897293009 |
| `/mnt/evo/thsxw/tools` | 564896651 |
| `/mnt/evo/thsxw/unitraj_av2_v1` | 547929852124 |
| `/mnt/evo/thsxw/womd_probe` | 59910928752 |
| `/mnt/evo/thsxw/womd_train` | 43399798188 |
| **合计（上述 10 个子目录）** | **675796655036** |

### `unitraj_av2_v1/data/h5_trainorder/` 下 20 个根目录

| 根目录 | 字节数 |
|---|---:|
| `train-s02-batch-0001-autobot-full` | 10756517963 |
| `train-s02-batch-0002-autobot-full` | 25432609735 |
| `train-s02-batch-0003-autobot-full-r2` | 25365146051 |
| `train-s02-batch-0004-autobot-full` | 23117447086 |
| `train-s02-batch-0005-autobot-full` | 23382779254 |
| `train-s02-batch-0006-autobot-full-r2` | 28371771695 |
| `train-s02-batch-0007-autobot-full` | 25958161657 |
| `train-s02-batch-0008-autobot-full` | 22905286082 |
| `train-s02-batch-0009-autobot-full` | 24198595603 |
| `train-s02-batch-0010-autobot-full` | 23990835962 |
| `train-s02-batch-0011-autobot-full` | 23800245542 |
| `train-s02-batch-0012-autobot-full` | 23871191285 |
| `train-s02-batch-0013-autobot-full` | 23149345779 |
| `train-s02-batch-0014-autobot-full` | 24158132578 |
| `train-s02-batch-0015-autobot-full` | 29847071750 |
| `train-s02-batch-0016-autobot-full` | 21455094419 |
| `train-s02-batch-0017-autobot-full` | 29031788573 |
| `train-s02-batch-0018-autobot-full` | 25748577348 |
| `train-s02-batch-0019-autobot-full` | 25360021879 |
| `train-s02-batch-0020-autobot-full` | 21454840497 |
| **合计（20 个根目录）** | **481355460738** |

`du -sb` 为目录递归汇总的 apparent size，输出只列指定一级目录；合计不额外计入父目录自身及父目录下独立文件，也不等同于 `df` 的实际文件系统块占用。

## 证据

- `evidence/20261115T031553Z_139_launch/`：SSH `2026-11-15T03:15:53.818445+00:00` 至 `2026-11-15T03:15:54.261817+00:00`，退出码 `255`；含原始 stdout/stderr、脚本、本机 GPU 记录及调用记录。
- `evidence/20261115T031610Z_139_launch/`：SSH `2026-11-15T03:16:10.543624+00:00` 至 `2026-11-15T03:16:15.580839+00:00`，退出码 `0`；含原始 stdout/stderr、脚本、本机 GPU 记录及调用记录。
- `evidence/20261115T031629Z_241_disk/`：SSH `2026-11-15T03:16:30.088045+00:00` 至 `2026-11-15T03:16:34.347215+00:00`，退出码 `0`；含原始 stdout/stderr、脚本、本机 GPU 记录及调用记录。
- 本次 139 进度 SSH 距上次 139 SSH 结束：`1201.602` 秒（≥1200 秒）。
- `evidence/20261115T033616Z_139_status/`：SSH `2026-11-15T03:36:17.182794+00:00` 至 `2026-11-15T03:36:19.818362+00:00`，退出码 `0`；含原始 stdout/stderr、脚本、本机 GPU 记录及调用记录。
- 本次 139 进度 SSH 距上次 139 SSH 结束：`1201.398` 秒（≥1200 秒）。
- `evidence/20261115T035621Z_139_status/`：SSH `2026-11-15T03:56:21.216426+00:00` 至 `2026-11-15T03:56:25.491759+00:00`，退出码 `0`；含原始 stdout/stderr、脚本、本机 GPU 记录及调用记录。
- 本次 139 进度 SSH 距上次 139 SSH 结束：`1201.371` 秒（≥1200 秒）。
- `evidence/20261115T041626Z_139_status/`：SSH `2026-11-15T04:16:26.862944+00:00` 至 `2026-11-15T04:16:30.298894+00:00`，退出码 `0`；含原始 stdout/stderr、脚本、本机 GPU 记录及调用记录。

最终 139 stdout SHA-256：`0ca952ea261911b5881d39e973e6e52b65668bf233cfb0dc7222aeb631f9eb7f`。

241 stdout SHA-256：`451b4b980e488891c2f81a76ac657a024544b4a79e088b8ec182977e905513fa`。
