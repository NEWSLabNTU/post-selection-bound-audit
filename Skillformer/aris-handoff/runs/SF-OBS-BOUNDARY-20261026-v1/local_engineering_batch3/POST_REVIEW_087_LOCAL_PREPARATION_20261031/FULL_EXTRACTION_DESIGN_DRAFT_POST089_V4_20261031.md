# D0/V0 与 A 输入全量提取设计草案 v4（089 后，不可执行）

状态：`DOCUMENT_ONLY / NOT_AN_EXECUTION_REQUEST / LOCAL_IMPLEMENTATION_PENDING_CROSS_FAMILY_REVIEW`。

本稿保留 v3（SHA-256 `b456b2dd3ee6be519bfe09aef70cb2a9cedc3ad579427341216f131370e9cd40`），新增 Claude 复审 089 的两项 P2，并落实用户随后授权的本地实现边界。复审 089 的回复 SHA-256 为 `c2c5586c84c98be126efb6f4de3c01d0e663a39476953af3902f1e9def2176b8`；复审者 Claude Opus 5.5，cross-family，但同一 Claude 会话、非 fresh。

本稿没有服务器命令、执行器或真实数据授权。它不授权 stat、地图复查、DB/GPKG 内容读取、提取、mini、安装、GPU、loader、K、训练或科学分析。首个 D0 已验收目录不得修改。

## 1. v3 中继续有效且不改变的部分

以下内容完整沿用 v3：冻结角色和 352 个 D0/V0/A 父日志；3,295 个分片的 capture 来源；禁止目录扫描、glob 和隐式补路径；四项资源预检；逐父日志 `max_records`、`RLIMIT_FSIZE`、输出上限；物理读盘和 `rchar` 公式；单父日志并发 1；保守 I/O PSI 启动闸和至少 60 秒冷却；另一主线动作前至少 30 分钟全部退出；失败不重试、不放宽、不清理；50 GiB 初始预留；标定后按实测重新估算全网格天数并交用户确认。

硬限额公式仍是：

```text
physical_read_limit_i = S_i + M_i + 2,147,483,648 B
logical_rchar_limit_i = 4 * (S_i + M_i) + 536,870,912 B
max_records_i = grid_points_i + max(8, ceil(0.05 * grid_points_i))
```

089 的 P3-1 已披露：`rchar` 公式对低 `S_i`、高记录数父日志可能偏紧。当前不改公式；标定中超限就失败关闭，不能现场放宽。任何公式修改都须另写决定、复审并由用户批准。

## 2. 通用 metadata-only stat 工具

本地实现新增 `stat_parent_shards_v2.py`，替代只写死首个 D0 四分片的 v1，但不改变读取边界：

- 输入必须是 SHA-256 锁定的 canonical JSON；列出每个父日志的角色、父日志、archive、城市、冻结分片数、历史总大小和每个完整绝对路径；地图同样逐项列出 location、version、绝对路径、历史大小和部署 SHA；
- 只允许 D0/V0/A，明确拒绝 B；所有父日志、分片和地图行必须排序、唯一且完整；
- DB 绝对路径只能位于冻结数据根的 `data/cache/<archive>/`，文件名必须属于指定父日志；地图只能位于本线工作根的 `maps/`；
- 只做 `realpath/lstat`，核对普通文件、非符号链接、单硬链接、size、mtime、ctime、device、inode；不打开 DB/GPKG 内容，不列目录、不 glob、不初始化 nuPlan/cache；
- 历史大小不一致、路径越界、分片缺失、符号链接、非普通文件或硬链接数不为 1，立即拒绝；
- 报告明确写 `data_opened=false`、`map_content_opened=false`、`directory_listed=false`。

未来真正的 3,295 个 DB 和 4 个 GPKG stat 仍须单独生成固定请求、完整复审并由用户单独批准；通用工具本身通过本地测试不构成执行授权。

## 3. 通用地图复查工具与不变白名单

本地实现新增 `verify_server_parent_map_v3.py`。它将父日志、archive、location、map version、分片数和路径从 SHA 锁定请求中取得，不再写死 Las Vegas 首个 D0；但以下规则与 v2 完全相同：

- 角色必须是 D0；A、V0、B 都拒绝；
- 固定抽取 50 个覆盖整段父日志 ego timeline 的样本；
- 阈值仍为 median ≤ 1.0 m、p95 ≤ 3.0 m、5 m 内比例 ≥ 0.95；
- 实际坐标必须通过，east/north 50 m 两个负对照必须不通过；5 m 与 50 m 平移的原始指标均保留；
- SQLite authorizer 的唯一 DB 内容白名单仍为先读 `log.logfile`、`log.map_version` 做身份门禁，再读 `ego_pose.timestamp/x/y`；
- 地图只读 SHA 锁定的 metadata JSON，以及固定 GPKG 的 `meta`、`baseline_paths`；
- 不读 future、target、label、box、token，不列目录，不创建 sidecar，不写服务器。

地图复查前仍须用通用 stat 的当前 path/size/mtime 身份。任一城市 `aligned_by_precommitted_rule=false` 或任何工程失败，都停止并交用户决定；不得临时换父日志、降低阈值或改负对照。

## 4. 四城市 D0 中等规模候选

候选只来自冻结 `parents.csv` 中该城市的 D0。确定规则在读取任何新真实内容前固定：按 `(grid_points, recording_id)` 升序；奇数个取正中名次，偶数个取两个中央名次中的较低名次作为主候选；同时列出相邻名次供主候选身份失效时由用户重新决定，不能自动替换。历史 `S_i` 来自四份已保存 capture，只用于规划，服务器当前 stat 才能成为执行依据。

| 城市 | 用途 | D0 排名 | 父日志 | archive | grid | provisional valid | 分片 | 历史 `S_i` |
|---|---|---:|---|---|---:|---:|---:|---:|
| boston | 相邻候选 | 20/41 | `2021.09.02.15.02.56_veh-40` | train_boston | 311 | 131 | 5 | 140,288,000 B |
| boston | **主候选** | **21/41** | **`2021.09.07.15.28.24_veh-40`** | **train_boston** | **311** | **228** | **6** | **278,966,272 B** |
| boston | 相邻候选 | 22/41 | `2021.09.02.19.27.43_veh-40` | train_boston | 312 | 187 | 8 | 194,203,648 B |
| las_vegas | 相邻候选 | 12/25 | `2021.05.20.19.10.19_veh-24` | train_vegas_1 | 962 | 797 | 25 | 2,867,867,648 B |
| las_vegas | **主候选** | **13/25** | **`2021.05.14.18.15.19_veh-35`** | **train_vegas_1** | **1,006** | **855** | **27** | **2,883,121,152 B** |
| las_vegas | 相邻候选 | 14/25 | `2021.05.20.16.52.07_veh-35` | train_vegas_1 | 1,013 | 785 | 24 | 2,752,909,312 B |
| pittsburgh | 相邻候选 | 25/52 | `2021.09.15.17.01.41_veh-45` | train_pittsburgh | 384 | 318 | 6 | 228,552,704 B |
| pittsburgh | **主候选** | **26/52** | **`2021.09.03.17.40.20_veh-42`** | **train_pittsburgh** | **385** | **364** | **3** | **313,593,856 B** |
| pittsburgh | 相邻候选 | 27/52 | `2021.08.23.14.02.02_veh-42` | train_pittsburgh | 386 | 142 | 9 | 96,288,768 B |
| singapore | 相邻候选 | 27/56 | `2021.10.05.08.44.14_veh-53` | val | 356 | 343 | 3 | 168,595,456 B |
| singapore | **主候选** | **28/56** | **`2021.09.10.07.07.06_veh-49`** | **train_singapore** | **357** | **285** | **6** | **154,406,912 B** |
| singapore | 相邻候选 | 29/56 | `2021.10.08.02.40.29_veh-50` | train_singapore | 357 | 298 | 5 | 151,539,712 B |

因此，全量阶段的四城市地图门禁一律重新使用上表主候选。Las Vegas 先前首个 D0 `2021.05.14.00.01.18_veh-30` 的 PASS 仍是历史工程证据，但它不是中等规模父日志，不替代本设计的 Las Vegas 门禁。地图复查候选与提取标定候选彼此独立；地图工具只验证坐标/地图对齐，不产生可训练记录。

## 5. 父级回执、不可变账本和 finalizer

本地实现分为三层：

1. `formal_parent_receipt_v1.py`：要求 SHA 锁定的验收 spec 和显式 PASS 决定；核对 supervisor v4 最终计量、exit 0、group clear、无超限、summary/manifests/exclusions 的 canonical 绑定、request/policy/freeze/parents/contract SHA、stat/map 报告 SHA。它只 `lstat` 数值数组并记录 manifest 中的内容 SHA，不打开 `.npy`；非空 stderr 必须由决定记录标成 `REVIEWED_NONFATAL`。
2. `formal_extraction_ledger_v1.py`：每次写一个新 canonical ledger，不原地改写。唯一迁移是 `NOT_STARTED → RUNNING → ENGINEERING_ACCEPTED` 或 `FAILED_PRESERVED`；终态不能静默重试。`ENGINEERING_ACCEPTED` 必须绑定父级回执 SHA，失败必须绑定保留的失败记录。
3. `formal_extraction_finalizer_v1.py`：只有当请求列出的全部父日志都为 `ENGINEERING_ACCEPTED` 时才运行。它重新核对数组的 size/mtime/device/inode，然后在同一文件系统的新 pending 目录创建硬链接，不读、不复制数值数组；聚合 v5 manifests、summary、父级回执清单、标定报告和 finalization receipt。summary 最后写入，成功后原子改名；失败保留 pending，不自动清理。

finalizer 产生 loader v6 兼容的角色目录，但它不自动授权 loader。将来 loader 请求仍须显式锁定聚合 manifest、summary、finalization receipt、ledger 和 finalizer SHA。

## 6. 标定 I/O 报告与启动项分离

每个父级回执都必须原样保存：记录数、最终 `rchar`、物理 `read_bytes`、输出字节、三个限额比例、`rchar/record`、`read_bytes/record`、leader 和其他最终进程各自的 `rchar/read_bytes`、所有进程最终计量、最大 RSS 和 GNU wall clock。

finalizer 的 `calibration_report.json` 按父日志逐行列出上述量，不只给总平均。为“尽量”分离启动/地图固定部分，报告同时提供两种旁证：

- 直接把 leader 与其他短暂进程的最终计量分开；
- 至少两个不同记录数的父日志后，对 `total_bytes = intercept + slope × records` 做未截断 OLS，分别报告 `rchar` 和物理读的原始 intercept/slope。

intercept 只标为规划估计，不称为真实因果分解；少于两个不同记录数时写 `estimable=false`。负 intercept 也原样保留，不静默截零。任何这些估计都不能现场修改已登记限额。

## 7. 后续顺序和门槛

1. 本稿与五个新工具先用合成 SQLite/GPKG/数组和合成 supervisor 证据测试，stdout、stderr、exit code 直接落盘；不自审，交 Claude cross-family 复审。
2. 复审 PASS 后，才可起草 3,295 个 DB 与 4 个 GPKG 的通用 stat 请求；服务器执行仍须单独批准。
3. stat PASS 后，按四个主候选分别起草地图复查请求；四城每个动作分别复审、分别批准。
4. 四城地图门禁 PASS 后，才起草 10 项标定提取请求；从小到大、先覆盖城市、每角色大父日志和最大父日志最后的 v3 顺序不变。
5. 标定完成后，用逐父日志实测的 active/cooling/RSS/output/I/O 重新估算全网格天数、容量和批大小，交用户确认一次；此前不生成全量执行请求。

