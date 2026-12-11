# 时间线预检（阶段 A pilot）执行与影响报告

执行时间：2026-10-28 08:40（Asia/Shanghai）。依据：用户对 `TIMELINE_PILOT_CONTRACT.md` 第 7 节命令的单次批准，记录在 `config/execution_policy_20261028_083842.json`。执行后，服务器动作已重新上锁（`config/execution_policy_20261028_084148.json`）。

## 执行

- 命令按合同原文执行一次，没有重试；退出码 0。本地墙钟约 5 s，探针自测 3.3 s。
- 结果文件：
  - stdout 共 99,343 字节，SHA-256 `ec17efb0…`；
  - stderr 为空。
- 没有启动后台任务，没有使用 GPU，没有导入 nuPlan 或项目代码，没有在服务器上写结果文件。
- 执行后没有做任何额外的服务器检查。

## 本地验收

`validate_timeline_probe_v1.py --expected-stage pilot --approved-max-read-mib 2048` 返回 **VALID**，问题列表为空。退出码为 0、stdout 是完整 JSON、校验通过，三项同时满足，证据被接受。

- 候选池与登记容量一致：储备池 356 条 / 94 个 vehicle-day，V0 133 条 / 36 个 vehicle-day。
- 选样与固定规则一致，4 条为：
  - `2021.06.02.14.43.48_veh-38`（V0，las_vegas）
  - `2021.09.02.03.44.09_veh-49`（V0，singapore）
  - `2021.09.03.17.02.10_veh-42`（储备池，pittsburgh）
  - `2021.10.12.17.43.00_veh-28`（储备池，boston）

## 发现

| recording | 分片 | 帧 | 段 | 网格点 | 有效 anchor（暂定） | `log.location` | 元数据核验 |
|---|---|---|---|---|---|---|---|
| veh-38 las_vegas | 21 | 97,640 | 21 | 1,076 | 955 | `las_vegas` | 通过 |
| veh-49 singapore | 8 | 28,560 | 8 | 337 | 276 | `sg-one-north` | 未通过（仅 location） |
| veh-42 pittsburgh | 9 | 33,380 | 9 | 386 | 322 | `us-pa-pittsburgh-hazelwood` | 未通过（仅 location） |
| veh-28 boston | 6 | 22,940 | 6 | 339 | 225 | `us-ma-boston` | 未通过（仅 location） |

1. **TP-F1 元数据格式与规则不符。**
   - `log.location` 只在 las_vegas 写的是城市标签；其余三个城市写的是 nuPlan 地图名，与 `map_version` 完全相同。
   - 其他各项检查 4 条全部通过：每个分片 1 行 `log`、logfile 前缀、`map_version` 属于该城市、车号。
   - 按登记规则，只有 1/4 的父日志算“已核验”。规则没有被放宽，修订见下节。
   - 复审 024 依据 devkit 文档，判定 `location` 存的是城市名。实际数据说明，这一列在不同城市写法不同。
2. **TP-F2 车号写法。** `vehicle_name` 写作 `veh-NN`，不是文档示例里的纯数字；按整数比较，4 条全部一致。
3. **TP-F3 时间线结构。**
   - 4 条 recording 的段数都等于分片数：每个分片内部没有超过 0.15 s 的 lidar 帧间隔。
   - 超限间隔全部位于分片之间，长度约 10 s 至 361 s。
4. **TP-F4 暂定窗口数。**
   - 2,138 个网格点中 1,778 个有效（83%）。
   - 这些计数以 lidar 时间戳代替位姿间隔，属于暂定工程证据，不是研究结果。
5. **TP-F5 成本。**
   - 44 个分片在盘上共 3.81 GB，实际磁盘读取 42.2 MB，rchar 30.0 MB，耗时 3.3 s，其中约 2.2 s 是每个 DB 50 ms 的停顿。
   - 已在 page cache 中的页不计入 `read_bytes`，所以冷缓存时的读盘量可能更高。

## 影响

- **atime：** 44 个被打开的 DB 的 atime 都更新了，与合同 §5 的事先披露一致。五个登记 CSV 的 atime 没有测量，很可能也更新了。
- **文件身份：** 每个 DB 打开前后，探针都核对了 device、inode、size、mtime 和 ctime；任何变化都会以退出码 2 中止。本次退出码为 0，说明这些属性没有变化。
- **写入：** 探针的 `write_bytes` 为 0，`wchar` 为 0。
- **page cache：** `lidar_pc` 和 `log` 的页，以及可能被预读带入的相邻页，进入了内核缓存。没有执行 drop 或 fadvise。
- **其他：** 留下一次普通的 SSH 登录记录。

## 待决定：元数据规则修订（阶段 B 之前，需要用户批准）

**建议：** 把 location 检查改为“`log.location` 等于登记的城市标签，或等于该城市的 nuPlan 地图名”。其他四项检查不变。

**理由：**
- 两种写法都把父日志绑定到同一个城市。修订后，别的城市的标签或地图名仍会被拒绝。
- `map_version` 本来就要单独核对。修订只承认观测到的格式，不放宽城市归属。

**备选方案：** 完全去掉 location 检查，只依靠 `map_version`。这样少了一道独立核对，不推荐。

**落地方式：** 规则写在探针和校验器里，修订会产生新的探针版本 `v2`，届时要更新哈希，补测试、复审和新合同，再与阶段 B 的读盘预算一起提交审批。阶段 A 的这份证据保持原样，不重写。
