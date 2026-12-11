# stat v2 第一次尝试：资源预检失败并停止

- 合同：`SF-OBS-BOUNDARY-20261026-v1`
- 执行时间：2026-10-30 20:14:10–20:14:11（北京时间）
- 申请 SHA-256：`20a8d57fa7a46223bc6ae02c473c24154fd2481ac641861af3c87b94b96243c7`
- 执行器 SHA-256：`14964b6479bddcc1d54b89297bf26155a22dca94170888313c98ade6e88fb6f5`
- 命令记录 SHA-256：`ca1643fd6ccd870b81a4ec67ca9f183fd6eaea36ba5291ea9bd656d99aa1293c`
- 复审 077 回复 SHA-256：`29990fe77967899f1614f78df062162a03e7bccf9baed16b9f81fbe9d544d813`
- 结论：`FAILED_PREFLIGHT_LOAD1_GT_24 / NO RETRY`

## 传输回执

- PowerShell `&` 直接 argv 启动；外层 exit code 1。
- SSH 步骤 returncode 1，`transport_error=null`，`stream_complete=true`。
- 原始命令记录发送 6,843 B，streamed SHA 与批准 SHA 完全一致。
- stderr 为 0 B。
- `retry_performed=false`，`automatic_cleanup_performed=false`。

## 失败门槛

stdout 只有一行：

```text
PREFLIGHT load1=26.18 mem_available_kib=33603240 io_some_avg60=4.65 io_full_avg60=3.30
```

与冻结门槛比较：

| 指标 | 实际 | 门槛 | 判定 |
|---|---:|---:|---|
| load1 | 26.18 | <= 24.0 | FAIL |
| MemAvailable | 33,603,240 KiB | >= 8,388,608 KiB | PASS |
| I/O PSI some avg60 | 4.65 | <= 10.0 | PASS |
| I/O PSI full avg60 | 3.30 | <= 5.0 | PASS |

`stat_execute_v1.sh` 在打印预检后立即执行四项联合门槛，失败点位于任何工作目录/工具/DB/GPKG 检查及输出目录创建之前。因此根据已冻结脚本控制流和本次 stdout，stat 工具没有启动，四个 DB 与 GPKG 的身份没有读取，S/M 没有产生。没有对历史 `S=765,145,088 B`、`M=523,767,808 B` 进行实际值比较。

本次唯一服务器连接只到上述 stat 申请的预检；命令记录不含 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5` 或 `runtime`。没有发起任何额外服务器连接。

## 止损与后续

- stat、server connection、server write 已在查看回执前重新关闭；upload、地图和提取保持关闭。
- 不重试、不清理。
- 不生成地图复查最终请求。
- 是否以后重新执行 stat，须由用户另作明确决定。

## 本地证据 SHA-256

- `SUMMARY.json`：`912ecad0f4a19aa603730c25ee16843fd072db463966576af77302706b6d460a`
- `001_stat.command.json`：`5b1e3b491203c57320359819e671c051cf72e210a568feaf3e12ef3a0ff31396`
- `001_stat.receipt.json`：`9df9fb81ee27258a00fb9bdef28d0a26e356144c89b9de738f1c0a5eb25461a9`
- `001_stat.stdout.bin`：`8142d77ad56d1ff0381092fa2b0509f910cbb665fb0d5a2d25129e3f1e5186e5`
- `001_stat.stderr.bin`：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
