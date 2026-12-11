# 首个 D0 loader 往返数值工程验收

- 日期：2026-10-31（Asia/Shanghai）
- 范围：仅工程核对；不计算误差、不运行模型、不作科学分析。
- 请求：`FIRST_D0_LOADER_ROUNDTRIP_NUMERIC_CHECK_REQUEST_V1.md`
- 请求 SHA-256：`6294f283080acd15dc2bda83d22aadac4da38f11fd5dc2013c7b8bfb6f6c41ca`
- 执行器 SHA-256：`3b42347199b592ce92f5c780ee13c5e03b87e42790b2a0fb2de7c521d90cb7dc`
- 脚本 SHA-256：`81300972cee2dcd617f50a17e70ce25ea6d98e485087c84056bc47ab81212f1e`
- loader v6 SHA-256：`fad526dd182859e6d8b64a95b4ff10d08fc3977329372cb929aa4da54893e5c2`
- 复审依据：088；本次启动前另登记 089 已通过（回复 SHA-256 `c2c5586c84c98be126efb6f4de3c01d0e663a39476953af3902f1e9def2176b8`）。
- 执行次数：1；重试：无；清理：无。

## 结论

按请求第 5 节逐项核对，结论为 **ENGINEERING ROUNDTRIP PASS**。input 与 target 都是 239 条，标识集合及顺序对齐；loader 完成门禁、加载后复核和时间校验均通过；所有数值字段的 NaN、`+Inf`、`-Inf` 计数均为 0；shape 与 dtype 均符合 `formal_data_store_v5.py` 的固定规格。该结论不是科学结论，未计算误差、未运行模型，也未授权其他父日志、K、训练或正式实验。

## 传输、绑定与范围

| 检查项 | 结果 |
|---|---:|
| runner 外层退出码 | 0 |
| SSH 子进程 returncode | 0 |
| `stream_complete` | true |
| `transport_error` | null |
| stdin 字节数 | 15,553 |
| stdin SHA-256 与批准脚本一致 | 是 |
| stdout 是单个 UTF-8 JSON，尾部只有空白 | 是 |
| stdout 去尾空白后与排序紧凑 canonical JSON 完全一致 | 是 |
| request SHA-256 绑定 | `d1ea06487e1fe718d2e08b1976e2e324745f8653dfe60c10dbbaebfad245f7ef` |
| control policy SHA-256 绑定 | `76d220eb4605de21354701a95dc2b1faa00bf14c56d4f3a7ffc0982aa5e8fd53` |
| loader SHA-256 绑定 | `fad526dd182859e6d8b64a95b4ff10d08fc3977329372cb929aa4da54893e5c2` |
| role / parents / records | D0 / 1 / 239 |
| input / target 记录数 | 239 / 239 |
| record identity 对齐 | true（两侧 239 个均唯一；排序值摘要一致） |
| loader completion gate | true |
| loader recheck | true |
| time validation | true |
| server write / GPU | false / false |
| model / error metric / scientific analysis | false / false / false |

## stderr 完整内容

原始证据文件为 `001_loader_numeric_check.stderr.bin`，86 B，SHA-256 `9739139fc31ab7c000e045360d24791b56e6055cefa7b37626f46942b0cfa547`。其完整文本（末尾含换行）逐字如下：

```text
PREFLIGHT load1=5.19 mem_available_kib=46544916 io_some_avg60=0.09 io_full_avg60=0.05
```

工程判断：这是一行预检读数，不是 traceback、warning 或工具错误；命令 returncode 为 0，且 stdout 报告完整，故 stderr 非空不构成失败。

## input 字段

| 字段 | shape | dtype | min | max | NaN | +Inf | -Inf | mask 比例/备注 |
|---|---|---|---:|---:|---:|---:|---:|---|
| `agent_count` | `[239]` | `int64` | 4 | 20 | 0 | 0 | 0 | — |
| `agent_valid_mask` | `[239,20,20]` | `bool` | false | true | 0 | 0 | 0 | true=93,060；0.9734309623430962 |
| `agents` | `[239,20,20,9]` | `float32` | -74.25699615478516 | 76.17933654785156 | 0 | 0 | 0 | — |
| `anchor_pose_timestamp_us` | `[239]` | `int64` | 1620950637504209 | 1620951872505011 | 0 | 0 | 0 | — |
| `anchor_timestamp_us` | `[239]` | `int64` | 1620950637500678 | 1620951872499968 | 0 | 0 | 0 | — |
| `ego_global_pose` | `[239,3]` | `float64` | -2.3267219056040367 | 3999660.346745337 | 0 | 0 | 0 | 汇总范围跨三个分量；不作科学解释 |
| `history_lidar_timestamps_us` | `[239,20]` | `int64` | 1620950635499744 | 1620951872400016 | 0 | 0 | 0 | — |
| `history_pose_timestamps_us` | `[239,20]` | `int64` | 1620950635504455 | 1620951872404899 | 0 | 0 | 0 | — |
| `lane_count` | `[239]` | `int64` | 53 | 60 | 0 | 0 | 0 | — |
| `map_valid_mask` | `[239,60,20]` | `bool` | false | true | 0 | 0 | 0 | true=286,160；0.997768479776848 |
| `matrix` | `[239,60,20,32]` | `float32` | -194.30328369140625 | 205.1099090576172 | 0 | 0 | 0 | — |
| `record_id` | `[239]` | `<U64` | withheld | withheld | n/a | n/a | n/a | unique=239；排序值 SHA-256 `db1ce5cf38deca1f32bb38836fdbeb094d5b53a7a46245017c8ab3c4cc1d6075` |

## target 字段

| 字段 | shape | dtype | min | max | NaN | +Inf | -Inf | 备注 |
|---|---|---|---:|---:|---:|---:|---:|---|
| `lidar_timestamps_us` | `[239,30]` | `int64` | 1620950637600677 | 1620951875500684 | 0 | 0 | 0 | — |
| `pose_timestamps_us` | `[239,30]` | `int64` | 1620950637604477 | 1620951875505182 | 0 | 0 | 0 | — |
| `record_id` | `[239]` | `<U64` | withheld | withheld | n/a | n/a | n/a | unique=239；排序值摘要与 input 相同 |
| `xy` | `[239,30,2]` | `float32` | -8.913139343261719 | 42.365875244140625 | 0 | 0 | 0 | loader 返回 shape `[239,30,2]`、dtype `float32` |

总计：`nan_total=0`、`posinf_total=0`、`neginf_total=0`。两个 mask 比例均在 `[0,1]`；计数上限、shape、dtype、时间检查及完成状态均通过。上述范围只作原样工程披露；没有发现非有限值、shape/dtype 偏离、非法 mask 比例或违反固定容量上限的范围，因此本次不触发“异常范围即停止”。

## 证据文件

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `001_loader_numeric_check.command.json` | 1,104 | `419eb0653730491d9b7d7b06ca954103d6751191790b4dc5de8d50300b457858` |
| `001_loader_numeric_check.receipt.json` | 1,275 | `e74035da00ea1f1c0832fd5367d76005bbf4793164afae10b27322118b91f035` |
| `001_loader_numeric_check.stderr.bin` | 86 | `9739139fc31ab7c000e045360d24791b56e6055cefa7b37626f46942b0cfa547` |
| `001_loader_numeric_check.stdout.bin` | 3,487 | `5e1679e9868467f175d489bb192af967959562736355b5bed29dc4892efe772f` |
| `SUMMARY.json` | 9,691 | `b5c2910f4e4ab311f4312355b68fd14af12d7d363b01c823a490a39cb7493c2e` |

