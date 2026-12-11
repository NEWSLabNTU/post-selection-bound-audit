# calib08：control-upload → batch-extract 合并批准执行请求 v2

状态：`UNAPPROVED_DO_NOT_EXECUTE`。本文件只准备请求，不授权服务器连接、真实数据读取或写入。

## 1. 固定目标与本地锁定

- batch / role / parent：`calib08` / A / `2021.05.24.16.02.47_veh-35`。
- 这是第一个真实 A 批次；A 账本首次建立为 revision 0，SHA `d95fb5d0d24e1e74fe37fe21e4f706c0312076cfc009385aea441849a317e5b5`，45 个 A 父日志均为 `NOT_STARTED`，无 active attempt。
- plan：`b1e17fd244451128e65dade09c7212fefdd541e6ce6f74e0ba13d6990d5c3010`。
- control-upload script / manifest：`f48d71b51c846ad901bf30162261235336e18710c227f6d4bcec3a2ef54741fe` / `ae5dbf620de2aa709c177cf9bf64449b05b1bf3a027d495d641d5d2b0485c3b7`。
- extraction request / control policy / worker request：`a8a08c14ac262fc27831f30ac0f1a5f407b7e6add7c936fc86916b9d938005d9` / `30344d2bf24a7c4dab3ab8cc5f36161e4eef6340375b6e9f3493092d8a548ecb` / `2bd6ffdbc420de8d13074f232d9be4b856f88bf1a830838ec38b5d4e3bf97a48`。
- runner v1 / driver v11 / remote worker v11 / supervisor v9：`8ef4cc3ac1dc127a236ea346d0335b6d29fd6e153fab027584bfc9f404d87226` / `49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d` / `f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4` / `16b4fb056aedcc2d3e8b1d9a34d8d97f048a84bf70aa53a617fbed57569f8ffe`。
- gate v8 / receipt v3：`febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6` / `8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab`。
- 通用执行请求 v4 / cross-family 复审 131：`6afd0ce54bedf2817dc53f34df371c0b1ade6b84bd4224cd800024dbb075e56d` / `3474a7030d6a40af4c0f84085091cddadc09f9b23bca6b23ec8b7008c832b9d3`。
- A 合成覆盖重审 154：`9235d424b005d9947b710f93dbdf69e3be7e6b90151756d5512f22945bcbaf86`，`PASS`、0 blocking；会话不是 fresh，范围仅为本地合成覆盖。
- policy 已只增加全锁 `scaleout_batch_calib08`；所有授权开关仍为 false，`execution_forbidden=true`。
- 验收用的已存固定时间线：`aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/timeline_full_run01_b4of4/stdout.json`，SHA-256 `b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8`。其中本父日志 `origin_us=1621886666750983`、`last_frame_us=1621891538700967`。

## 2. 一条批准覆盖的顺序

用户的一条明确批准可以同时覆盖本批唯一一次 `control-upload` 和唯一一次 `batch-extract`，但执行顺序不可改变：

1. gate 只打开 `control-upload`，运行一次上传 runner，立即 close；
2. 完整验收并 `record-result PASS`；上传失败、证据不完整或未登记 PASS，立即停止，**不得打开提取 gate**；
3. 只有上传已 PASS，才用同一条用户批准原文生成 action=`batch-extract` 的独立 gate approval，打开后运行一次提取 runner并立即 close；
4. 提取验收和 release 判断完成后停止。

同一批准不等于同时打开两个 gate，也不授权任何重试、清理、自动重连、时钟重测、GPU 状态读取或其他父日志。

## 3. 唯一真实数据范围

只读 Las Vegas `train_vegas_1` 的下列 18 个 DB（合计 `3,228,942,336 B`）：

1. `2021.05.24.16.02.47_veh-35_00036_00138.db`（98,746,368 B）
2. `2021.05.24.16.02.47_veh-35_00225_00336.db`（75,223,040 B）
3. `2021.05.24.16.02.47_veh-35_00347_00433.db`（64,958,464 B）
4. `2021.05.24.16.02.47_veh-35_00496_00861.db`（364,376,064 B）
5. `2021.05.24.16.02.47_veh-35_00898_01165.db`（115,884,032 B）
6. `2021.05.24.16.02.47_veh-35_01176_01268.db`（76,800,000 B）
7. `2021.05.24.16.02.47_veh-35_01291_01905.db`（449,146,880 B）
8. `2021.05.24.16.02.47_veh-35_01916_02143.db`（185,909,248 B）
9. `2021.05.24.16.02.47_veh-35_02154_02289.db`（43,495,424 B）
10. `2021.05.24.16.02.47_veh-35_02300_02418.db`（49,463,296 B）
11. `2021.05.24.16.02.47_veh-35_02429_02671.db`（179,523,584 B）
12. `2021.05.24.16.02.47_veh-35_02747_03030.db`（207,958,016 B）
13. `2021.05.24.16.02.47_veh-35_03041_03301.db`（219,418,624 B）
14. `2021.05.24.16.02.47_veh-35_03312_04244.db`（716,697,600 B）
15. `2021.05.24.16.02.47_veh-35_04255_04473.db`（113,942,528 B）
16. `2021.05.24.16.02.47_veh-35_04484_04615.db`（96,460,800 B）
17. `2021.05.24.16.02.47_veh-35_04626_04734.db`（72,036,352 B）
18. `2021.05.24.16.02.47_veh-35_04745_04910.db`（98,902,016 B）

地图只读 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/maps/us-nv-las-vegas-strip/9.15.1915/map.gpkg`（`523,767,808 B`）。控制文件只写 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/calib08/...`，运行输出只写 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/calib08/...`。不得访问 B、其他父日志、`data/h5`、`runtime`、GPU 或外部服务。

## 4. 资源门槛与规划值

- 冻结表/探针资源字段 `grid_points=974`，`max_records=1023`；974 不是本批验收总数。验收时必须从上节固定 SHA 时间线重算提取器网格：`len(range(origin_us, last_frame_us + 1, 5_000_000)) = 975`。记录数约 `884` 只作核对，不作门槛。
- **当前实际工具仍使用旧 rchar 公式**：上限 `15,547,711,488 B`。用户已采纳的新公式尚未接入生产，本批不得自行替换。
- 物理读上限 `5,900,193,792 B`；单文件 fsize `158,334,976 B`；总输出 cap `220,200,960 B`；地址空间 8 GiB。
- 本地工程估算：物理读中心约 `1.26 GB`、宽规划带 `0.9–2.5 GB`（cap 的约 `15%–42%`）；活跃提取约 `180–300 s`；最大 RSS 约 `1.2–1.6 GiB`；输出约 `150.49 MB`（cap 的 `68.34%`）；rchar 约 `6.99–8.48 GB`（cap 的约 `45%–55%`）。这些都不是安全保证。
- 闸门等待最多 1,800 s，父任务上限 1,080 s，总最坏窗口 2,880 s。四项硬预检仍为 load1 ≤ 24、MemAvailable ≥ 8 GiB、I/O PSI some ≤ 10.0、full ≤ 5.0；启动还需连续两次 some ≤ 2.0、full ≤ 1.0。

## 5. A 首次真实链路风险

这是下列路径的首次真实 role A 验证，现有测试没有覆盖：

1. driver v11 的 role A 运行循环；
2. remote worker v11 调用真实 `formal_data_extract_v5.py` 的 A 路径；
3. A ledger 首次 `NOT_STARTED→RUNNING→ENGINEERING_ACCEPTED` 转换。

本地合成证据只分层覆盖真实 A extractor，以及使用 extractor stub 的 worker/supervisor/receipt 链；不能冒充完整生产链。任何失败均关闭并停止，不因 D0/V0 已成功而放宽。

## 6. 批准前必须逐项确认

1. 另一主线当前没有服务器动作；本批占用的担保来源按本次事实逐字记录，不沿用旧批次。
2. 从启动 control-upload 到提取结束并按通用请求 v4 第 5 节作出释放判断，用户不给另一主线新的服务器批准行；时间到不自动释放。
3. 距离另一主线下一次 preflight/launch 至少 60 分钟。
4. VPN 已连接，本机保持唤醒；用户已阅读第 4、5 节风险。
5. 批准记录完成后 4 分钟内启动 control-upload；超时则整条批准不再启动，须重新确认。
6. 接受最晚开始 `2026-11-01 20:30:00+08:00`、driver 截止 `20:25:00+08:00`；plan 的 `21:30` 只是占位，不代表另一主线真实安排。
7. 时钟记录 SHA `5f711ef40d3d561151bcfcd441e4659d005130f23fc69560ed729d05fdaa9bb9` 于今晚 `23:06:26+08:00` 过期。若不能在有效窗口内按计划完成，不得启动，须另行申请重测时钟。

## 7. 两条确切 runner 命令

gate open/close/record-result 均在本地、不提权。只对下列每一条 runner 命令分别请求 `sandbox_permissions=require_escalated`；用户的一条批准原文同时覆盖二者，但第二条只在第一条验收 PASS 并登记后运行：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib08' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib08' 'batch-extract'
```

每条 runner 返回后，不论结果先 close 再读证据，并分别写执行方式记录。任何提权/网络拒绝、预检超限、SSH 断线、超时、身份或 SHA 不符均停止，不重试、不清理、不放宽。

## 8. A 工程验收与严重停止条件

除通用请求 v4 第 4 节外，必须同时满足：

- 回执明确 `A_future_read=false`；其含义只排除未来坐标、朝向、物体数据和目标，不否认已披露的时间戳元数据读取。
- `future_validity=UNCHECKED_A_INPUT_ONLY`。
- 不存在 `targets/` 目录和 targets manifest；不得以空 targets 文件代替“不存在”。
- `records + formal exclusions = 975`。975 必须在验收脚本中从第 1 节固定 SHA 时间线的本父日志行按 `range(origin_us, last_frame_us + 1, 5_000_000)` 重新计算，不得直接信任文档常量；探针 `grid_points=974` 不作此门槛。不读取排除文件内容，只使用正式计数。若实际总数或重算值不符，立即停止并只报告差异，不据数量推断哪些点被排除。
- 实际记录数与约 `884` 只作核对；差异只报告，不据数量推断具体 anchor。
- 报告实际物理读、rchar、输出、RSS、墙钟和前后门禁，并与第 4 节估算并列。

若任何证据显示读取了 A 未来坐标、朝向、物体数据或目标，立即按严重问题停止；不登记工程 PASS、不运行过滤器、不做 K 占用、不打开数组、不自行解释或修改实现。

## 9. 释放与不授权事项

提取后只按通用请求 v4 第 5 节判断能否释放；不做残留查询、不自动连接服务器。失败、断线或状态不明继续占用并报告。

本请求不授权：只读 GPU 状态动作（另有独立请求）、时钟重测、重试、loader、数组、过滤器、K、A4、首个 D0 导入、全量批次、训练或 B 的任何访问。

