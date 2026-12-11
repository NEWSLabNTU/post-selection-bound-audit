# calib08 control-upload attempt 1 工程验收报告

结论：`ENGINEERING PASS`。本结论只覆盖三个 calib08 控制 JSON 的一次上传，不是提取结果、
科学结论或后续动作授权。

## 1. 批准与时限

- 用户批准绑定 combined 请求 v2 SHA
  `192fa631119443c41e28a9599316744fcc2a24664f84b541a56f36645d204492` 和起始 policy SHA
  `f6d6d08f5a09200b67a4fff12ad41f08a705a8d9665967ee0a23788da1420fa5`。
- 批准原文 SHA `1b07802a33f61257698f9bd4f29a07cc19d856fbb5e6366d272fe24d52b78524`；
  gate approval SHA `6873d8cf17db7db85604049f4f6dc7469cf7d2b5929745e352c961872b8a1d4e`；
  combined binding SHA `3a7c67a3cde2ec617167995d4eb1e8665b6f39a105cb67e38243086862cd729f`。
- 批准记录文件完成到 runner SSH 开始相差 12.459 秒，满足 4 分钟门槛；启动时间早于
  20:30、driver cutoff 20:25 和时钟记录 23:06:26 到期时间。

## 2. 本机执行与重新上锁

- runner 只启动一次，外层 exit 0；唯一 SSH returncode 0，耗时 0.860 秒。
- command/outcome 证明 `shell=false`、payload 26,127 B、stream complete、无 stream/transport
  error；stderr 完整长度为 0 B。
- runner 返回后先 close 再读证据。open / close audit SHA 为
  `379bf1005594760fdd8bd96594e5e7968bb1e1d725cf1f66bdb404e0fe3639d1` /
  `18a2e3ce2ba3f543931be13f9a579ae2afce19596055741ff26fdf210a0e8f40`；close 后 policy SHA
  `109a44e2ddac31cb489f325aeadcf4a57c517167ae4b7d8bb18b6b9d3936ce9a`，calib08 entry 全锁。

## 3. 四项预检

服务器 stdout 的唯一 preflight 样本为：load1 `7.70`、MemAvailable `38,890,408 KiB`、
I/O PSI some/full avg60 `0.01/0.01`。分别满足 `≤24`、`≥8,388,608 KiB`、`≤10/≤5`。

## 4. 上传文件验收

stdout 完整给出三条 `FINAL`，均为普通最终路径、mode 400、nlink 1，SHA 与本地锁定相符：

1. `extraction_request.json`：
   `a8a08c14ac262fc27831f30ac0f1a5f407b7e6add7c936fc86916b9d938005d9`
2. `control_policy.json`：
   `30344d2bf24a7c4dab3ab8cc5f36161e4eef6340375b6e9f3493092d8a548ecb`
3. `worker_request.json`：
   `2bd6ffdbc420de8d13074f232d9be4b856f88bf1a830838ec38b5d4e3bf97a48`

末行是 `CONTROL_UPLOAD_COMPLETE files=3`；SUMMARY 的文件集合和 SHA 与三条 FINAL 完全一致，
状态为 `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`。没有 partial、额外文件、重试或清理证据；
private key path 未写入记录。

## 5. 边界与后续条件

本动作只写本线 requests/calib08 控制目录，没有读取 DB、地图、数组、B、`data/h5` 或
`runtime`，没有用 GPU。用户担保的占用继续，动作一后不释放。只有本报告登记 PASS 后，
才能按同一批准原文单独打开并运行一次 `batch-extract`。
