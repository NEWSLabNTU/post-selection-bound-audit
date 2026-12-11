# rcharv4tools02 control-upload attempt 1 工程验收报告

结论：`ENGINEERING PASS / ALL OPERATIONAL SWITCHES LOCKED / OCCUPANCY HELD`。

本结论只覆盖用户批准的单次工具重新上传，不是科学结论，也不授权任何后续服务器动作。

## 1. 批准、复审与固定绑定

- 用户批准的重新上传请求 SHA：
  `07874aaac0dc8ed7bbbe536077a91885df8d5aa3152d491861d9c66c9d9a9795`。
- 复审 161：`PASS`；回复 SHA：
  `fcb7ac97e3fa4df2f34ba58e06e36385b2ce707f5b27088792e3d6a7c00cff5a`。
- Claude 有限差异核对：`PASS`；回复 SHA：
  `debb140673a93d6fc9707371c0a55e8b32d79ea303e943aa004ad7cb7348ccf9`。
- runner SHA：
  `e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f`。
- gate SHA：
  `febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6`。
- approval JSON SHA：
  `de7748f63d6b2f98f44a64757e749f62ea062def4a8090191ddeb9fd9be18bdf`。
- 只运行一次；没有重试、清理或自动重连。

## 2. runner 与传输证据

- runner 外层退出码：`0`。
- `SUMMARY.json` SHA：
  `e75112ffe497c3a50863b8d70aed3fc3fdd4df3c13ff62a9856c160dc928638b`。
- summary schema：`skillformer_scaleout_batch_control_summary_v1`。
- summary status：`CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。
- 运行时：CPython `3.9.13`。
- 唯一 SSH step：returncode `0`、`stream_complete=true`、
  `transport_error=null`、stderr `0 B`、stdout `1,544 B`、墙钟 `1.187 s`。
- stdout SHA：
  `11f1fb82ae771137da43cc7cbe8e52603df51948aab5f9a9ddaaf5be0f75df92`。
- stderr SHA：空文件标准 SHA
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- `retry_performed=false`、`automatic_cleanup_performed=false`、
  `private_key_path_recorded=false`、`shell=false`。

## 3. 四项预检

| 门槛 | 实际值 | 判定 |
|---|---:|---|
| load1 ≤ 24.0 | 14.80 | PASS |
| MemAvailable ≥ 8,388,608 KiB | 33,788,224 KiB | PASS |
| I/O PSI some avg60 ≤ 10.0 | 0.00 | PASS |
| I/O PSI full avg60 ≤ 5.0 | 0.00 | PASS |

四项均满足，脚本才进入目标目录创建和上传阶段。

## 4. 七个文件的服务器回读

stdout 完整内容为：

```text
PREFLIGHT load1=14.80 mem_available_kib=33788224 io_some_avg60=0.00 io_full_avg60=0.00
TOOL_UPLOAD_PREPARED target=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1
FINAL /mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1/formal_rchar_formula_v4.py ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6 mode=400 nlink=1
FINAL /mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1/formal_scaleout_remote_worker_v12.py e385043cf21801c6e35f3db2cc7b64e9fe52d3ce82f937ba4dbc80a43e154132 mode=400 nlink=1
FINAL /mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1/formal_scaleout_remote_worker_v11.py f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4 mode=400 nlink=1
FINAL /mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1/proc_io_supervisor_v10.py 8c4061c13b21385075d5c70f4a7b7aa7af7146513554ef4ab9419500133ad154 mode=400 nlink=1
FINAL /mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1/proc_io_supervisor_v9.py 16b4fb056aedcc2d3e8b1d9a34d8d97f048a84bf70aa53a617fbed57569f8ffe mode=400 nlink=1
FINAL /mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1/formal_parent_receipt_v4.py 4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863 mode=400 nlink=1
FINAL /mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v1/formal_parent_receipt_v3.py 8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab mode=400 nlink=1
TOOL_UPLOAD_COMPLETE files=7
```

七条 `FINAL` 的绝对路径和 SHA 与请求第 3 节逐项一致，均为普通单硬链接、
mode 400。锁定脚本先要求目标目录不存在，再新建该目录，并只执行上述七次
`receive_one`；随后打印 `TOOL_UPLOAD_COMPLETE files=7`。据此，本次新目录的最终
普通文件集合恰好是请求列出的七个文件。没有为此进行第二次服务器连接。

## 5. 关闭与工程判定

- runner 返回后先 close，再读取证据。
- open audit SHA：
  `56a3f3a9b5853458ca122cd160987937e40ffde945ceab4d4eaa75f13dce763a`。
- close audit SHA：
  `1e5312707ea199867c98ca9db7dd613835a6652975c8970559cc25fc41362293`。
- close 后 policy SHA：
  `7b38add86731b7010a10eec1a28a910bf813fcdd0d821c3b8fa789a48fb9c58b`。
- `scaleout_batch_rcharv4tools02` 的全部授权开关为 false、
  `execution_forbidden=true`、`active_action=null`。

请求第 5 节的工程 PASS 条件全部满足，因此本次 control-upload 判为工程 PASS。
这只证明固定工具文件成功上传并回读，不授权执行这些工具。

## 6. 占用状态

按用户原话，验收后不释放。本窗口的用户担保占用继续保持；是否恢复另一主线批准行
等待用户明确决定。
