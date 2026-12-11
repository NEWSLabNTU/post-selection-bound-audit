# d0b08 batch-extract attempt 1 工程验收报告 v1

结论：`PASS`。40 个计划 D0 父日志全部完成工程提取并通过固定 validator v4；这是工程验收，不是科学结论，不授权 loader、下一批、K、A4 或训练。

## 固定绑定和状态

- request / runtime plan / runner v4 / gate v10 SHA：`165e210caf022eb99052d09ff5b160c4350e639d1a16dc57d65870f4c50d80f7` / `5b86fc9f973696bea284cb95a1fc0504cfcd7c4b63e0f21d1b125d4cf8732393` / `a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b`。
- Claude 有限核对回复 SHA：`027c914affeb00455bfb31a0711d4ded3b54f151bfe42d4fa2b2b7ff4a89d5a5`；审查者 Claude Opus 5.5、Anthropic、cross-family、会话不是 fresh。
- runner 只运行一次，returncode `0`；batch summary 状态为 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，`reason=null`、`unclosed_running_parent=null`。
- runner 返回后已先 close。close audit SHA `45bdccd6a82112756df814f7ee25e1bb6a5f1b0968ff511c8f9f57d380ef0d19`；close 后 policy SHA `b4c77b6803b32452f5660ca592c7486bdd9a83f8ded8e2a947970255b64792c5`，全部授权开关关闭。

## 固定完整验收

- validator：`validate_full_batch_acceptance_v4.py`，SHA `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`；V2 运行退出码 `0`。
- validator 结果 SHA：`f46278090899923364fc604befc0b7e1c4808afe5dcf6daba4b9c072b4ad2f06`，状态 `BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY`。
- runtime 计划、batch summary、events、40 个 evidence 目录、worker request、worker argv、extraction argv 和 receipt 按实际顺序一致；每个 extraction argv 中 `CUDA_VISIBLE_DEVICES=` 恰好一次且值为空。
- 40 个本机 `worker.stderr.bin` 均为 `0 B`。提取器自身的固定已知警告仅按 receipt 的 `REVIEWED_NONFATAL` 白名单处理；没有放宽或新增 stderr 白名单。
- pre-ledger revision 184 SHA `58395a29f5adff25804565e476dbe252d8b5c503f566a65732f95b6220bb9f64`；post-ledger revision 264 SHA `4224a3351c146d8d0ff5b6daddbc8ba501dc90a493c38876233b2f659473310f`。
- 40/40 父日志为 `ENGINEERING_ACCEPTED`；总记录 `13,462`，正式排除 `3,141`，两者之和 `16,603`，逐父日志均等于固定 SHA 时间线重算的提取器网格。
- 未打开数值数组，未运行 loader，未连接服务器做验收，未读取 B、mini、`data/h5`、`runtime` 或另一主线路径。

## 资源、门禁和时间

- 合计物理读 `12,739,235,840 B`，rchar `75,452,860,029 B`，输出 `2,305,590,035 B`；最大 RSS `1,053,052 KiB`。
- 单父日志最大限额比例：物理读 `0.318088`、rchar `0.423374`、输出 `0.732087`，均低于 1。
- 共保留 `153` 个门禁样本；等待期的 `63` 个 hard-fail 和 `42` 个 conservative-fail 样本均如实保留。load1 范围 `2.69–192.14`，MemAvailable 最低 `32,880,560 KiB`，I/O PSI some/full avg60 最大 `44.91/28.18`。只有满足既定放行规则后才启动提取；门槛未改、未放宽。
- 40 条 SSH 本机时间从 `2026-11-03T08:50:39.456264+08:00` 到 `2026-11-03T10:46:42.978742+08:00`；固定 offset 换算的服务器时钟从 `08:46:37.456264+08:00` 到 `10:42:40.978742+08:00`。逐条本机、UTC、服务器换算时间及门禁读数在 timing report 中。
- timing report SHA：`974dfe0670129c4ed7aa2e84aa819980ffed6c1a88a3d596eb19e1747e9ac24e`。

## V1 拒绝与 V2 更正

- 首次本地 validator 按规则拒绝：`deferred parent state differs from the authoritative ledger`。该失败记录和 `LOCAL_ACCEPTANCE_V1` 保留。
- 根因是本地验收输入继承 d0b05 基准计划中的旧 deferred 状态；不是提取、门槛、网络或数据失败。
- V2 仅以固定 pre-ledger revision 184 投影 deferred 状态并移除此前已验收父日志；没有修改真实运行目录、runtime plan、账本、receipt、门槛或任何服务器文件。V2 固定 validator 随后 PASS。

满足用户设定的自动释放条件：runner 正常结束、所有已启动父日志验收通过、证据核对无误。`d0b08-hold` 于 `2026-11-03T10:51:02.0777125+08:00` 自动释放。

