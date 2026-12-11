# stat v3 第 5 节独立验收

- 验收时间：2026-10-31 08:59:44（北京时间）
- 结论：`PASS`
- 执行次数：1；未重试、未清理
- 服务器连接：仅申请内的一次 stat SSH；命令返回后已先重新上锁

## 回执与传输

- 外层退出码：`0`
- `SUMMARY.json`：schema `skillformer_first_d0_stat_v3_summary`，status `PASS`，returncode `0`，transport_error `null`
- `001_stat.receipt.json`：returncode `0`，transport_error `null`，`stream_complete=true`
- payload：`6,843 B`，SHA-256 `ca1643fd6ccd870b81a4ec67ca9f183fd6eaea36ba5291ea9bd656d99aa1293c`
- streamed bytes/SHA 与 payload 完全一致
- stderr：`0 B`
- retry/automatic cleanup：均为 `false`

本地证据 SHA-256：

- `001_stat.command.json`：`5b1e3b491203c57320359819e671c051cf72e210a568feaf3e12ef3a0ff31396`
- `001_stat.receipt.json`：`5421a9b032332ad4589ee5e4d41a325a06f9d28c67ce98524eaacd226dba8c59`
- `001_stat.stdout.bin`：`0d4b55524abcf35d1d480f93a1249a70bb7559bd8a690738607b0f45fdabe4dd`
- `001_stat.stderr.bin`：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `SUMMARY.json`：`d2e027d8398d3778fe84eeb520a61c11e46634a0a06c0eb70fc2c15acce8abdb`

## 资源门槛

- load1：`2.26 <= 24.0`
- MemAvailable：`44,392,592 KiB >= 8,388,608 KiB`
- I/O PSI some avg60：`0.00 <= 10.0`
- I/O PSI full avg60：`0.00 <= 5.0`
- pid_max：`4,194,304`

## 身份与历史值核对

- 合同、角色、父日志和 archive 分别为 `SF-OBS-BOUNDARY-20261026-v1`、D0、`2021.05.14.00.01.18_veh-30`、`train_vegas_1`。
- 四个文件名及顺序与申请完全一致；分片数为 4；全部为普通单硬链接。
- `data_opened=false`、`directory_listed=false`。
- 实际 `S = 765,145,088 B`，与历史值 `765,145,088 B` 完全相同。
- GPKG 路径、location、version 与申请一致，为普通单硬链接，`content_opened=false`。
- 实际 `M = 523,767,808 B`，与历史值 `523,767,808 B` 完全相同。
- 工具 SHA-256：`ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32`。
- 服务器回读 `result.json` SHA-256：`ffece2399a51953d7c20bfc000dbaae21b91f035ef34e650d0f097b3dd8962ba`；从 stdout 中提取的原始 JSON 字节重算后相同。

## 后续边界

验收通过只允许在本地生成地图复查最终请求，不授权地图执行或提取。地图请求 JSON SHA-256 为 `64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653`；最终请求 SHA-256 为 `65ab06732e162126c37e3baa209d8b68a29d7773bb5bf568347482d35ab10c0b`。地图与提取仍须等用户确认 CL90 P2 和 CL92 已读完，并分别明确批准。
