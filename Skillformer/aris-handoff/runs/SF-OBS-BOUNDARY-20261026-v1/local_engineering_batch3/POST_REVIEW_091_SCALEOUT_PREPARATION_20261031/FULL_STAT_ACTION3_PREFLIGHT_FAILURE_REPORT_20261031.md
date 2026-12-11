# full-stat 动作三预检失败报告

日期：2026-10-31（北京时间）  
结论：`FAILED_CLOSED_AT_SERVER_PREFLIGHT / NO_STAT_TOOL_EXECUTION / NO_RETRY`。

## 执行与锁定

用户绑定请求文档 `136686305e130ad7f8f1d3b8d3a806df88fb311b03a99b8b138f12e1a53ad1f8`、runner `eec570b62df6d6bb7795f113f4b6eb22fd233de57519d34c114d99f3f78f9930`、脚本 `114d7d687a47ca1cf666f69e4f0e066f55caf87766f73245e658c7487cc8bffe` 和 request JSON `098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647`，只批准一次 metadata-only full-stat。

启动前静态核对 runner `require_policy` 的 32 个键和值、四份文件 SHA，并确认固定记录目录不存在。唯一执行返回非零后，在读取任何证据前已经关闭 runner、server connection、full-stat 和 metadata read 授权，恢复 `execution_forbidden=true`。

首次静态核对发现本次 `runner_action_execution_authorized` 尚未打开；未启动进程。随后一次缺少上下文的本地 policy patch 短暂命中了旧的地图准备历史条目，立即在任何执行前还原，并用带上下文的 patch 只打开本次 post-091 条目。第二次完整静态核对确认 policy 32 项全部匹配，且全文件中唯一为 true 的 runner action 位属于本次 post-091 条目。该过程没有服务器连接或 runner 试跑。

## 失败证据

- 本机 runner 外层 exit：`1`
- SSH step returncode：`1`
- transport error：`null`
- stdin stream complete：`true`
- 传输脚本字节：2,553 B，SHA 与批准脚本一致
- 远端步骤耗时：`1.000 s`
- stdout：0 B，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- stderr：90 B，SHA `cdcf31c3bdb6e28d4f96b8473241a8e6005e94d107747aed3042f17a4ab2065d`
- summary SHA：`3698ac317c79d52e1ba30cc4bdf3a3345cd6665dbd35497561239138e01e2232`
- step receipt SHA：`9f6e76dfc462f9088a1a15af5d22c126592f7b78ef87b35a80badfa17fa47f9e`

完整 stderr：

```text
PREFLIGHT load1=162.72 mem_available_kib=40458544 io_some_avg60=31.81 io_full_avg60=17.38
```

固定门槛为 load1≤24、MemAvailable≥8,388,608 KiB、I/O PSI some avg60≤10、full avg60≤5。实际内存通过，但 load1、some 和 full 均超限。因此脚本在第一个 `read_pressure` 后的 awk 门禁 exit 1；尚未执行路径身份核对或 Python stat 工具。

没有 postflight：脚本在 preflight 即终止。没有重试、清理、阈值放宽或第二次服务器连接。

## 大小与历史值

固定请求中的历史/规划值为：

- DB：3,295 文件，`335,370,305,536 B`
- 地图：4 文件，`1,282,191,360 B`
- 合计：`336,652,496,896 B`
- 分角色 DB：D0 `94,788,993,024 B`，V0 `209,787,736,064 B`，A `30,793,576,448 B`

本次没有产生 stat 报告，故**实际总大小未知，不能与历史值判定一致或不一致**。不得用固定请求中的 expected 值冒充本次实际读取。

## 边界与后续

- 未执行 `stat_parent_shards_v3.py`，没有对 3,295 个 DB 或 4 个 GPKG 做 `realpath/lstat`。
- 没有打开 DB/GPKG 内容，没有访问 `data/h5` 或 `runtime`，服务器没有写入。
- 按用户指令，本次不重试、不清理、不放宽；full-stat 不登记 PASS。
- 因“full-stat 验收 PASS”条件未满足，不生成四城市地图复查、stat 报告上传、首个 D0 导入请求，也不修改设计 v7。
- 下一步必须由用户另行决定；本报告不构成再次执行授权。
