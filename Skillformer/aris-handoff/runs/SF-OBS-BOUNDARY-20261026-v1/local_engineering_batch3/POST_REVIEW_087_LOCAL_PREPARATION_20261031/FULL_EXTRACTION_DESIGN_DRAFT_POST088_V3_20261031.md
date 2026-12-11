# D0/V0 与 A 输入全量提取设计草案 v3（088 后，不可执行）

状态：`DOCUMENT_ONLY / NOT_AN_EXECUTION_REQUEST / PENDING_CROSS_FAMILY_REVIEW`。

本稿在保留 v2（SHA-256 `f0adb29250a92a9291206f3990564c0abc15aa2665bd18a0f1713b1d6d7f4b86`）的前提下，新建版本修复 Claude 复审 088 的三项 P2。复审回复 SHA-256 为 `b7bfe830bce044cc2585c22df1f9711913d82e56e049e419ec6ea4a231d16ead`，meta SHA-256 为 `7604b885e189e5fb14ef4faa6405aeee80eba7a0e117eb8d614a4d5f9144ce07`；复审者为 Claude Opus 5.5、cross-family，但同一 Claude 会话、非 fresh。

本稿没有命令、执行器或服务器授权。它不授权 stat、地图复查、DB/GPKG 内容读取、提取、loader 数值检查、mini、安装、GPU 或模型运行。首个 D0 已验收目录不得修改。

## 1. 088 第 3 节决定的登记

用户授权 Claude 在复审 088 第 3 节代为采纳、并在本稿中登记以下决定；这些不再列作待决项，但用户仍可用新决定推翻：

1. 采用逐父日志 `max_records`、`RLIMIT_FSIZE` 和可见输出上限公式；
2. 采用 I/O PSI `full avg60 <= 1.0`、`some avg60 <= 2.0` 连续两次，以及至少 60 秒、按读数延长的冷却规则；
3. 采用 50 GiB 初始预留，并在每批开始前核对剩余空间；
4. 三项 P2 补齐并通过复审后，可以进入父级回执、账本和 finalizer 的**本地实现**；这不等于服务器、真实数据或提取授权；
5. 标定候选改为四城市覆盖、从小到大、最大父日志最后，具体执行白名单仍须另批批准。

## 2. 冻结角色、现有元数据和精确路径来源

角色唯一依据仍是冻结 `role_allocation_run03/parents.csv`，SHA-256 `ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca`。范围只含 D0、V0 和 A，共 352 个父日志、3,295 个 DB 分片；B 不在提取范围。

每个 DB 分片的**候选相对路径和历史大小**不从服务器临时列目录推断，而来自已保存的 P0 full timeline capture：

| 本地元数据文件 | SHA-256 |
|---|---|
| `preflight/timeline_full_run01_b1of4/stdout.json` | `9188c1516e122c675e8316bce16dab208bba5ff6f16dc84da47bb2e5be108f67` |
| `preflight/timeline_full_run01_b2of4/stdout.json` | `8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba` |
| `preflight/timeline_full_run01_b3of4/stdout.json` | `d79eda1069980a6ff8f0a2b9ffb8d70f8f421649cb23a94589e110bcb50ee5da` |
| `preflight/timeline_full_run01_b4of4/stdout.json` | `b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8` |

本地交叉核对结果为：四份 capture 共 489 个父日志、父日志无重复；冻结的 352 个 D0/V0/A 父日志均恰好命中一次，`recording_id`、`archive`、`city` 和分片数均一致，合计恰为 3,295 个分片。绝对路径只允许按下式构造：

```text
/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/
    + capture 中的 member_path
```

因此未来的 stat 输入应在本地先生成 3,295 个完整固定路径并冻结哈希；服务器端不得用 glob、`find`、目录扫描或 DB 查询补路径。capture 中的 `size_bytes` 只是历史预期值，不替代当前服务器身份核验。

## 3. 必需但尚未申请的只读 stat 动作

第一次扩展到其他父日志之前，须为固定 3,295 个 DB 路径和四个本线 GPKG 准备单独复审、单独批准的 metadata-only stat 动作。该动作只做 `realpath/lstat`，不打开 DB/GPKG 内容，不初始化 nuPlan/cache，不读取轨迹、future、target 或 label，不列目录，不访问 `data/h5` 或 `runtime`，不用 GPU；它仍须经过四项资源预检。

每个 DB 至少固定并回读：绝对路径、父日志、archive、城市、文件名、`size_bytes`、`mtime_ns`、device、inode、hard-links、普通文件标志和非符号链接标志。每个父日志的分片集合和数量必须与冻结表及 capture 完全一致。任一缺失、越出固定根、符号链接、非普通文件、硬链接数不为 1、历史大小不符或身份不符，都停止并交用户决定，不自动重试、不放宽、不清理。

地图的候选路径、历史大小和已部署 SHA 来自本地 `mini_compat/MAP_VERIFY_20261029.json`（SHA-256 `6d153b1032fd603884385a137c4e53f949f8818a7dfa617812ef5059f9efa30d`）及服务器部署 `server_deploy/DEPLOY_20261029_201753/SUMMARY.json`（SHA-256 `742779b28c5bb29e31f2d77cd1342efcdb4376279fef1775a16455affd20e000`）：

| 冻结城市 | 本线服务器 GPKG | 历史 `M_i`（B） | 已部署 SHA-256 |
|---|---|---:|---|
| boston | `maps/us-ma-boston/9.12.1817/map.gpkg` | 254,087,168 | `77d457235c0aa569ae69b5c257e975d99bac589cbaad142b8f869ac61cb0d81a` |
| las_vegas | `maps/us-nv-las-vegas-strip/9.15.1915/map.gpkg` | 523,767,808 | `f1509eeed9c1c96e1cddf1c5f6d71f7ab9eed8f895de59ab36132308708e8937` |
| pittsburgh | `maps/us-pa-pittsburgh-hazelwood/9.17.1937/map.gpkg` | 186,761,216 | `d04464f98175934cb2445f86959356583841a22c3d5b219314e561e0072e816a` |
| singapore | `maps/sg-one-north/9.17.1964/map.gpkg` | 317,575,168 | `4062b83dda3e616897a0378fa61b91122ae6f0343187e871adb92f74426dc9a3` |

stat 必须得到服务器当前的大小和 `mtime_ns`；历史大小或已部署身份记录不相符就停止。为降低额外读盘，metadata-only stat 不重新哈希 GPKG；后续请求同时绑定部署 SHA 证据、stat 回执 SHA 和当前路径身份。每个父日志启动前还要重新 `lstat` 它自己的分片与对应 GPKG，并拒绝 path/size/mtime 与获批 stat 清单不一致的输入。

定义当前 stat 后的：

```text
S_i = 父日志 i 所有获批 DB 分片 size_bytes 之和
M_i = 该父日志所在城市获批 GPKG 的 size_bytes
physical_read_limit_i = S_i + M_i + 2,147,483,648 B
logical_rchar_limit_i = 4 * (S_i + M_i) + 536,870,912 B
```

公式沿用 `HARD_LIMIT_PLAN_V4_DRAFT.md`，固定的 2 GiB 是解释器、共享库、torch、nuPlan、pyogrio/GDAL、投影库和 spawn 环境的物理额度；512 MiB 是额外逻辑读取额度。每个请求必须绑定分片 path/size/mtime、当前 `S_i`、城市地图 path/size/mtime、当前 `M_i`、stat 回执 SHA、request SHA 和 policy SHA。监督器仍只接受由 `S_i/M_i` 推导的限额，超限即失败。

## 4. 四城市范围和规模

| 城市 | D0 | V0 | A | 合计父日志 | DB 分片 |
|---|---:|---:|---:|---:|---:|
| boston | 41 | 18 | 12 | 71 | 478 |
| las_vegas | 25 | 71 | 8 | 104 | 1,599 |
| pittsburgh | 52 | 21 | 12 | 85 | 598 |
| singapore | 56 | 23 | 13 | 92 | 620 |
| **合计** | **174** | **133** | **45** | **352** | **3,295** |

基于已保存 capture 的历史 `size_bytes`，当前规划用的 `S_i` 分布和硬限额总和为：

| 角色 | 历史分片总量 | `S_i` P50/P90/P95/max | physical cap 求和 | rchar cap 求和 |
|---|---:|---|---:|---:|
| D0 | 88.280 GiB | 221.89 / 1,967.41 / 2,791.94 / 3,515.55 MiB | 483.78 GiB | 630.13 GiB |
| V0 | 195.380 GiB | 936.52 / 3,335.70 / 3,557.20 / 4,836.10 MiB | 510.73 GiB | 1,045.41 GiB |
| A | 28.680 GiB | 262.26 / 2,979.81 / 3,079.36 / 3,295.74 MiB | 131.35 GiB | 187.91 GiB |
| **合计** | **312.340 GiB** | — | **1,125.86 GiB** | **1,863.45 GiB** |

这些是历史元数据推导的**限额规划**，不是预计实际读量，更不是已批准预算；当前 stat 结果才是执行依据。v2 的 666.388 GB 物理读和 1,936.678 GB `rchar` 仍只保留为按首个 D0/分片数外推的弱规划值，不再用于任何父日志的硬限额。

## 5. 记录数、单文件、输出和容量决定

每个父日志继续使用：

```text
max_records_i = grid_points_i + max(8, ceil(0.05 * grid_points_i))
fsize_i = ceil_MiB(1 MiB + 153600 * max_records_i)
output_cap_i = ceil_MiB(2 MiB + 1.25 * max_records_i * per_record_bytes_role)
```

其中 D0/V0 的 `per_record_bytes_role=171208`，A 输入为 `170232`。超过任一限额就失败关闭，不放宽、不重试。A 不读 future；靠近结尾、在 D0/V0 会因 future 不足而排除的 anchor 可能在 A 成为输入，因此 A 也使用上述 5%/至少 8 条余量，但仍不得超过 `max_records_i`。

冻结表合计 188,916 个 grid、155,951 个 provisional valid、198,546 条 max-record 预算。逐父日志 output cap 求和为 40.417 GiB；50 GiB 初始预留已采纳。每批启动前须验证：当前可用空间至少覆盖“所有本批父日志 output cap 之和 + 已存在失败 attempt + 8 GiB”；不足即不启动。50 GiB 不授权创建或清理任何目录。

## 6. 压力、冷却、时间窗口和另一主线

单父日志、并发 1。服务器设备为 mq-deadline，不依赖无特权 `ionice` 或 idle I/O 隔离。每次准备启动须同时满足：

- 硬闸：load1 <= 24、MemAvailable >= 8 GiB、I/O PSI some avg60 <= 10、full avg60 <= 5；
- 保守启动闸：full avg60 <= 1.0 且 some avg60 <= 2.0，间隔 30 秒连续两次；
- 上一父日志结束后至少 60 秒，随后继续按读数冷却，未达标就每 30 秒复查。

v2 的 active 规划 6.638 小时、120 秒冷却下墙钟 18.371 小时、180 秒下 24.238 小时、300 秒下 35.971 小时继续保留为规划值。标定完成后，必须用实测 active、冷却、RSS、输出和读盘比例重新估算全网格天数并交用户确认一次，才能开跑。

已知另一主线下一次 preflight 或 launch 时：

```text
latest_parent_start = next_mainline_action - 30 min - 18 min
```

即不足 48 分钟不启动新父日志；另一主线动作前至少 30 分钟，本线全部服务器进程必须退出。时间未知也不启动。不得访问另一主线 `data/h5` 或 `runtime`，不得解压、移动、清理或改写共享数据。

## 7. 四城市地图前置门禁

在某城市第一次提取任何新父日志之前，必须先用该城市的一个 D0 或 V0 父日志完成地图复查，结果须为 `aligned_by_precommitted_rule=true`，并绑定当次分片 stat、地图 stat、工具/request/policy SHA。**A 父日志不得用于地图复查**，因为工具会读取整个父日志的 ego 时间线，而 A 的未来不可读。

Las Vegas 已有 `2021.05.14.00.01.18_veh-30` 的地图复查 PASS（服务器报告 SHA-256 `bf725af6b60fdee9d4264764fbffd140674ca357b9c6314b154b369e877656f2`）；仅在 GPKG SHA、path/size/mtime 和工具规则未变时可作为该城市前置证据。Boston、Pittsburgh 和 Singapore 尚须各自用下节的 D0/V0 小父日志先做地图复查。任一城市复查未通过，不得提取该城市的 D0/V0/A，也不得换用 A 复查。

## 8. 从小到大、先覆盖城市、最后跑最大：10 项标定顺序

下表是基于冻结 grid 与历史 capture 大小的**设计候选和固定顺序**，不是执行白名单。当前 stat 必须先确认每项 `S_i`；任一身份或大小不符即停止，不用新日志静默替换。

| 顺序 | 阶段 | 角色 | 父日志 | 城市 | grid | provisional valid | 分片 | 历史 `S_i` |
|---:|---|---|---|---|---:|---:|---:|---:|
| 1 | 城市小日志 | D0 | `2021.08.25.18.10.09_veh-28` | boston | 34 | 29 | 2 | 44,654,592 B |
| 2 | 城市小日志 | V0 | `2021.06.14.13.29.49_veh-16` | las_vegas | 44 | 44 | 1 | 107,790,336 B |
| 3 | 城市小日志 | V0 | `2021.09.30.07.54.03_veh-50` | singapore | 156 | 149 | 2 | 89,489,408 B |
| 4 | 城市小日志 | D0 | `2021.09.30.20.55.20_veh-44` | pittsburgh | 181 | 58 | 3 | 22,495,232 B |
| 5 | 中等/P90 | D0 | `2021.09.13.13.20.43_veh-45` | pittsburgh | 683 | 527 | 12 | 344,297,472 B |
| 6 | 中等/P90 | A | `2021.05.24.16.02.47_veh-35` | las_vegas | 974 | 872 | 18 | 3,228,942,336 B |
| 7 | 中等/P90 | V0 | `2021.06.12.11.48.53_veh-35` | las_vegas | 1,140 | 1,013 | 24 | 3,168,514,048 B |
| 8 | 角色最大 | A | `2021.05.24.17.57.11_veh-35` | las_vegas | 1,155 | 977 | 28 | 3,455,832,064 B |
| 9 | 角色最大 | D0 | `2021.05.21.11.47.54_veh-27` | las_vegas | 1,307 | 1,084 | 33 | 3,622,297,600 B |
| 10 | 角色最大/全表最大 grid | V0 | `2021.06.30.20.54.27_veh-38` | las_vegas | 1,405 | 1,365 | 9 | 5,071,015,936 B |

顺序按 grid/记录规模递增；前四项先覆盖四城市，后三项为每个角色的最大 grid，最大父日志最后。Boston/Pittsburgh/Singapore 的第 1/4/3 项必须先各自完成地图复查，再允许同城市提取；Las Vegas 使用上节已有 PASS，身份变化则先重做 D0/V0 复查。A 只在 Las Vegas 前置地图证据有效后出现。

每项都记录实际 `S_i/M_i`、read_bytes/physical limit、rchar/logical limit、输出/cap、RSS、VmPeak、active、冷却时长和前后 PSI。首个 D0 的比例 23.5412%（物理）和 41.3007%（rchar）只是比较基线；不得把它当成新阈值。城市小日志阶段完成后先汇报地图、内存和 PSI；最大三项完成后再汇报大父日志的限额比例。任何超限、超时或工程验收失败都停止当前批，不继续下一项、不自动重试。

## 9. 断点、失败、账本和发布

每个父日志使用唯一 attempt，状态仅为 `NOT_STARTED`、`RUNNING`、`ENGINEERING_ACCEPTED` 或 `FAILED_PRESERVED`。预检/冷却未达标不启动；运行失败、超限或 timeout 保留证据并结束本批；SSH 断线按硬包络等待，再另批申请只读核查。恢复只从下一个 `NOT_STARTED` 继续，既有成功和失败目录均不得覆盖。

后续获准的本地实现须让父级回执绑定：固定路径身份、stat 回执、request/policy/tool SHA、监督器最终计量、summary/manifests/exclusions 和工程验收状态。finalizer 只汇总 `ENGINEERING_ACCEPTED`；summary 存在或 loader 可加载都不等于工程验收成功。角色级 aggregate 发布失败时，父级证据保留，但 loader、K 和训练不得消费角色级目录。

## 10. 下一步门槛

1. 本稿先送 cross-family 复审；不自审。
2. 复审通过后，才可按 088 已采纳决定做父级回执、账本和 finalizer 的本地实现、合成测试与新复审。
3. 3,295 个固定 DB 路径和四个 GPKG 的 metadata-only stat 必须另写请求、复审并由用户单独批准。
4. Boston、Pittsburgh、Singapore 地图复查以及任何提取都分别申请；每批仍须给出固定父日志白名单、当次窗口和下一次另一主线动作时间。
5. 标定后按实测重新估算全网格所需天数、容量和批大小，交用户确认一次，才可生成全量提取执行请求。
6. 首个 D0 的 loader 数值检查是另一个未授权动作，不因 loader v6 已上传而自动开放。

