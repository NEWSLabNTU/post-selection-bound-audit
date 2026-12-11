# d0b09 batch-extract attempt 1 工程验收报告 v1

结论：`PASS`。41 个计划 D0 父日志全部完成工程提取并通过固定 validator v4；这是工程验收，不是科学结论，不授权 loader、下一批、K、A4 或训练。

## 固定绑定和状态

- request / runtime plan / runner v4 / gate v10 SHA：`134750a4c957198c6b4fc654391445ebcf2c634ca21bde4baec511604a4fce32` / `e8b027f376da00b091bd2ac81a059e2f0ac6e44e854a1b03708311ca7a5ba898` / `a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b`。
- Claude 有限核对回复 SHA：`99cc92f0d646f2f60dbfae27e1fd17b1a7d2c84425ed5ce50a256bce8099551e`；审查者 Claude Opus 5.5、Anthropic、cross-family、会话不是 fresh。
- runner 只运行一次，returncode `0`；batch summary 状态为 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，`reason=null`、`unclosed_running_parent=null`。
- runner 返回后已先 close。close audit SHA `310475a27813ddab63a353a9215a9f557f63d799e8c2f5980d2c31e8ab5a6353`；close 后 policy SHA `8c093ec282af24fd6dedc57c8d113f76ee1b6a45af0357fa84197fde461f4d19`，全部授权开关关闭。

## 固定完整验收

- validator：`validate_full_batch_acceptance_v4.py`，SHA `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`；运行退出码 `0`。
- validator 结果 SHA：`19563978f34dff9bf65efc6c2814e4e1828cf7959d381199b3bdebda1aea46bd`，状态 `BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY`。
- runtime 计划、batch summary、events、41 个 evidence 目录、worker request、worker argv、extraction argv 和 receipt 按实际顺序一致；每个 extraction argv 中 `CUDA_VISIBLE_DEVICES=` 恰好一次且值为空。
- 41 个本机 `worker.stderr.bin` 均为 `0 B`。提取器自身的固定已知警告仅按 receipt 的 `REVIEWED_NONFATAL` 白名单处理；没有放宽或新增 stderr 白名单。
- pre-ledger revision 264 SHA `4224a3351c146d8d0ff5b6daddbc8ba501dc90a493c38876233b2f659473310f`；post-ledger revision 346 SHA `006e2b7ce396db3a60eeba3b1d27bfa3081ccfe1b455475e06ec3d107b1dee49`。
- 41/41 父日志为 `ENGINEERING_ACCEPTED`；总记录 `12,077`，正式排除 `3,087`，两者之和 `15,164`，逐父日志均等于固定 SHA 时间线重算的提取器网格。
- deferred 列表从 pre-run ledger revision 264 直接投影，只含历史首个 D0 `2021.05.14.00.01.18_veh-30`，仍为 `NOT_STARTED`；本批未读取或调度它。
- 未打开数值数组，未运行 loader，未连接服务器做验收，未读取 B、mini、`data/h5`、`runtime` 或另一主线路径。

## 资源、门禁和时间

- 合计物理读 `13,637,640,192 B`，rchar `73,040,300,776 B`，输出 `2,068,471,795 B`；最大 RSS `1,023,176 KiB`。
- 单父日志最大限额比例：物理读 `0.314393`、rchar `0.504404`、输出 `0.739300`，均低于 1。
- 共保留 `118` 个门禁样本；等待期的 `20` 个 hard-fail 和 `27` 个 conservative-fail 样本均如实保留。load1 范围 `2.88–159.00`，MemAvailable 最低 `39,173,556 KiB`，I/O PSI some/full avg60 最大 `38.79/25.21`。只有满足既定放行规则后才启动提取；门槛未改、未放宽。
- 41 条 SSH 本机时间从 `2026-11-03T11:42:30.881754+08:00` 到 `2026-11-03T13:21:44.290746+08:00`；固定 offset 换算的服务器时钟从 `11:38:28.881754+08:00` 到 `13:17:42.290746+08:00`。逐条本机、UTC、服务器换算时间及门禁读数在 timing report 中。
- timing report SHA：`0321293daf94c7dd1942eaf12f72f79b7bd3cd868b9c7c5c5f7e1cc6afbcea9a`。

## 收尾判断

- runner 正常结束；所有 41 个已启动父日志均验收通过；没有未关闭父日志或状态不明项。
- 满足用户设定的自动释放条件。依用户规定，先执行 batch-extract `record-result PASS` 并确认 policy 全锁，再登记 `d0b09-hold` 的实际释放时刻。
