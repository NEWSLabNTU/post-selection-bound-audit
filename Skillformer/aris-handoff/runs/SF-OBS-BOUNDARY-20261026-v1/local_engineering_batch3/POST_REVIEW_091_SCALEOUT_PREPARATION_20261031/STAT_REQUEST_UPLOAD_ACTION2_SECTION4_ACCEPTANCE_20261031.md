# 动作二 stat-request-upload 第 4 节验收

日期：2026-10-31（北京时间）  
范围：`SCALEOUT_TOOLS_AND_FULL_STAT_EXECUTION_REQUEST_V1.md` 动作二；不包含动作三 full-stat。

## 结论

`PASS`。固定 argv 只执行一次；外层返回 0 后先重新关闭全部服务器和动作授权，再读取本地证据。三步均满足 returncode 0、`transport_error=null`、`stream_complete=true`，所有 stderr 均为空。没有重试或清理。

## 固定绑定

- 请求文档 SHA-256：`136686305e130ad7f8f1d3b8d3a806df88fb311b03a99b8b138f12e1a53ad1f8`
- runner SHA-256：`eec570b62df6d6bb7795f113f4b6eb22fd233de57519d34c114d99f3f78f9930`
- prepare SHA-256：`b26847054555c85b22b35ae4a41baa09c31b0434a9ec9ef1f244ebd13401794f`
- finalize SHA-256：`b317e84ad0a69bc0e6dae97791bb76a77e591b068aa3da5618874b86e9390972`
- canonical request SHA-256：`098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647`
- canonical request 字节数：`650308`

## 步骤证据

1. `001_request_prepare`：returncode 0；原始 stdin 1,577 B，SHA 与 prepare 文件一致；预检 `load1=21.90`、`MemAvailable=39,574,756 KiB`、I/O PSI some/full avg60=`0.06/0.04`。
2. `002_scp_request`：returncode 0；stdout/stderr 均为 0 B。
3. `003_request_finalize`：returncode 0；原始 stdin 2,161 B，SHA 与 finalize 文件一致；预检 `load1=21.51`、`MemAvailable=38,808,464 KiB`、I/O PSI some/full avg60=`0.05/0.04`。

finalize 回读：

```text
path=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/full_stat_v3_20261031/request.json
sha256=098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647
size=650308
hard_links=1
mode=400
```

以上路径、完整 SHA、字节数、单硬链接和 mode 400 与第 4 节全部一致。

## 边界

- 动作三 full-stat 未执行；没有读取 DB、GPKG、`data/h5` 或 `runtime`。
- 未运行提取、loader、模型或 GPU；未作科学分析。
- `stat_request_upload_status` 可登记为 `PASS`，但不构成动作三授权。
