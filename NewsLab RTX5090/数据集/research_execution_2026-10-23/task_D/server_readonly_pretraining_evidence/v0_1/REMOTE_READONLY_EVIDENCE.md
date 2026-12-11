# Task D 训练转换前最小只读补证（v0.1）

服务器取样时间：2026-10-23 20:31:16–20:39:18 +08:00  
执行边界：新开 BatchMode SSH；首条远端命令为 `nvidia-smi`；未停止或通知进程，未改账本、配置、代码或已有文件，未释放预占，未删除残留，未重跑场景。

## 决策摘要

1. **当前运行态的单 scheduler 写者条件通过。** 取样时只有 PID `4087028` 运行生产 `serve`；SQLite 主库、WAL、SHM 和 Unix socket 的打开者均只有该 PID。dev worker `4092049` 已不存在。
2. **实现没有独立的生命周期排他 lockfile。** 同一路径的 `scheduler.sock` 阻止同 endpoint 的第二实例，SQLite 写操作由 `BEGIN IMMEDIATE` 串行化；但若人为改用另一 endpoint 指向同一 SQLite，源码没有额外 `flock` 阻止第二 scheduler。因此本次证据能确认“当前只有一个实际打开者/写者”，不能把它提升为任意未来时点的静态保证。正式训练转换启动前仍须做一次同样的即时 `pgrep/fuser` 核对。
3. **61 次 route-correction 失败不改变当前 UniTraj 的模型输入。** 失败后 ScenarioNet 保留原始 route roadblock 列表并继续轨迹、交通灯、地图提取；route 列表只写入 lane 的 `is_sdc_route` 布尔字段。实际 UniTraj `base_dataset.py` 不读取该字段，而按地图几何类型、范围和距离生成 `map_polylines`、mask、center。
4. **61 条日志对应 61 个不同 dev 锚点，但完整身份集合无法从现有日志恢复。** 单 worker 按锁定名单顺序，每行只转换一次且无重试；每次转换最多进入一次该 route 分支。日志行没有时间戳或身份。利用最终 stderr mtime 与相邻产物 mtime，只能把 61 个锚点收紧到锁定名单前 2855 项中的 61 项；不能编造具体 61 项。

## 1. Scheduler、SQLite 与锁

### 当前快照

- `nvidia-smi`：2026-10-23 20:31:16 +08:00；GPU 0 利用率 0%，仅桌面图形进程。
- 进程：`4087028`，PPID 1，启动于 16:25:43 +08:00，无 TTY，命令为：
  `python3 -B .../task_C_cross_stage_ledger_v1_0/production_entry.py --config .../production.json serve`
- `pgrep -af production_entry.py` 只有 PID `4087028`（另一个短暂条目是本次 `pgrep` 自身的 shell）。
- `fuser -v` 对下列四个对象均只返回 PID `4087028`：
  - `cross_stage_ledger.sqlite3`
  - `cross_stage_ledger.sqlite3-wal`
  - `cross_stage_ledger.sqlite3-shm`
  - `scheduler.sock`
- `/proc/4087028/fd` 显示 FD 3/4/5 分别打开 SQLite/WAL/SHM，FD 6 是服务 socket；stdin 为 `/dev/null`。
- `lslocks -p 4087028` 在空闲快照显示该 PID 持有 SQLite/SHM 的 POSIX READ locks；没有第二 PID。

实际配置：

- SQLite：`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/cross_stage_ledger.sqlite3`
- endpoint：`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/scheduler.sock`
- config SHA-256：`1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3`

实现边界：

- `LedgerScheduler` 是正常路径中唯一打开 SQLite 的组件（`cross_stage_ledger.py:151`）。
- 每次账本修改使用 `BEGIN IMMEDIATE`（`:231`），写锁只在事务期间取得，不是进程生命周期内永久持有的排他锁。
- Unix socket 已存在时拒绝启动同 endpoint 的新实例（`:438-445`）。
- 运行目录中不存在独立 `.lock`/PID 排他锁；`scheduler.sock` 是 endpoint/同路径实例卫兵，SQLite `-shm` 是 SQLite 锁状态载体。

**可关闭：** 当前快照只有一个 scheduler 实际打开并写该账本；当前训练转换前置的单写者条件满足。  
**仍需：** 若训练转换不是在本快照后立即启动，启动前重取 `pgrep` 与四对象 `fuser`；这是时效性复核，不是代码修改。

## 2. Route-correction 对实际模型输入的影响

实际源版本：

- ScenarioNet commit `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`，工作树无已报告修改。
- `scenarionet/converter/nuplan/utils.py` SHA-256 `70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e`。
- UniTraj commit `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`，工作树无已报告修改。
- `unitraj/datasets/base_dataset.py` SHA-256 `dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907`。

实际调用链：

1. ScenarioNet 先完成 `extract_traffic` 和 `extract_traffic_light`。
2. `route_block_ids = scenario.get_route_roadblock_ids()`（`utils.py:520`）。
3. 修正调用位于 `try` 内；异常只记录日志，没有清空或覆盖原列表（`:521-524`）。
4. 无论修正是否成功，都继续调用 `extract_map_features(..., route_block_ids)`（`:527`）。
5. `extract_map_features` 查询半径内全部近邻地图对象；route 列表只用于 `"is_sdc_route": lane_meta_data.get_roadblock_id() in route_block_ids`（`:179-240`），不参与地图对象筛选。
6. UniTraj `preprocess` 读取 `scenario['map_features']`，按 lane/road-line/stop-sign/crosswalk 等几何类型拼接 polyline（`base_dataset.py:152-280`）；整个实际 UniTraj 源树没有 `is_sdc_route` 引用。
7. `process` 调用 `get_map_data` 或 `get_manually_split_map_data`，再产出模型记录中的 `map_polylines`、`map_polylines_mask`、`map_polylines_center`（`:405-418`）。`get_map_data` 仅按 `line_type`、`map_range`、中心偏置、距离 top-k 与 `max_num_roads` 选择和编码（`:708-817`）。

因此失败与成功修正之间唯一可能不同的 route 派生字段是 `is_sdc_route`；该字段在当前 UniTraj 管线进入张量前被丢弃。轨迹提取发生在异常之前，地图几何集合也不按 route 过滤。

**可关闭：** 对上述精确 commit/hash 和现有 AutoBot/Wayformer 配置，61 次 route-correction 失败不改变当前模型输入张量，不阻塞训练转换。  
**仍需：** 若更换 ScenarioNet/UniTraj commit，或未来模型开始消费 `is_sdc_route`，需重新核对；本结论不外推到未来版本。

## 3. 61 条日志的归属范围

已核事实：

- 远端 `dev.stderr.log` 恰为 61 行，全部是同一 route-correction 错误；文件不含逐行时间、recording id、anchor timestamp、token 或 traceback。
- 文件 birth：16:35:45.860 +08:00；最终 mtime：17:29:15.446 +08:00。
- 生产入口 `production_entry.py:110-111` 按锁定名单精确顺序、无替换地对每行调用一次 `build_converted_anchor`。
- ScenarioNet route 分支每次转换最多执行并记录一次。因此 61 行是 **61 个不同锚点**，不是“1–61 个”或简单把日志条数当未经证明的身份数。
- 但没有逐行时间/身份，不能恢复具体 61 项。

最终日志写入时刻附近：

- 名单 index 2853（第 2854 项）：start token `da76703d9ee25cf4`，产物 mtime 17:29:15.133。
- stderr 最终 mtime：17:29:15.446。
- 名单 index 2854（第 2855 项）：start token `264909e9afd45c59`，产物 mtime 17:29:15.583；身份 `(2021.10.13.17.44.34_veh-28, 1634149094999685)`。

由于 route 日志在该锚点产物写入前发出，若按 logging 的即时 flush 解释，最后一次错误强候选为 index 2854。但按用户要求保留输出缓冲不确定性，不能把它定为唯一归属：日志写入可能晚于异常发生。能安全声明的候选范围是：**61 个不同错误锚点均位于锁定名单 index 0–2854（前 2855 项）内；具体 61 项未知。** index 2855 及以后在该时间之后才开始，排除。

**可关闭：** 唯一锚点数为 61；候选上界收紧到前 2855 项；最后事件有一个强候选但不唯一确认。  
**仍缺：** 带 anchor/token 的结构化日志，或保存了每条 stderr 写入时间的外部采集记录。现有 inode 只保留最终 mtime，不能事后恢复 61 个逐行时刻。

## 4. 本轮未执行的动作

- 未调用账本写接口或 `close-held`。
- 未发送信号、停止/重启/热部署 scheduler 或 worker。
- 未修改服务器或既有本地交付文件。
- 未释放失败冒烟 HELD 预占，未删除残留或 H5。
- 未重跑任何转换或模型预处理。

