# 首个 D0 地图复查执行请求 v2（阻塞中的定稿模板，不可批准执行）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
父日志：`2021.05.14.00.01.18_veh-30`  
状态：`BLOCKED_PENDING_STAT_RESULT_HASH / NOT AN EXECUTION REQUEST / NOT EXECUTED`

地图工具本身已经通过 075 单项复审：

- `verify_server_parent_map_v2.py`
- SHA-256 `c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294`
- 服务器拟用路径 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/verify_server_parent_map_v2.py`

## 为什么现在不能伪造“确切命令”

工具会在打开任何 DB 前强制核对请求 JSON 的完整 SHA，以及四个 DB 和 GPKG 的当次 `size_bytes/mtime_ns`。这些值只能来自前一项获批 stat 的新产物；当前只有历史大小示例，没有当次 mtime 和产物 SHA。用历史值或占位值写一条看似完整的命令会破坏预先绑定，因此本文件明确不可作为地图执行授权。

## stat PASS 后的机械定稿步骤

不再读取服务器或数据，仅用 stat 已回读到本地的 `result.json` 生成一份规范 JSON：

- 固定 schema：`skillformer_server_parent_map_request_v2`；
- 固定合同、D0 角色、父日志、archive、Las Vegas location；
- 按 path 排序的四条 DB `path/size_bytes/mtime_ns/parent_log`；
- 固定 metadata path `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/maps/nuplan-maps-v1.0.json`，SHA `b9c0a62335dded8b25e634bc63e3f271908b6f4f803398f0250ef7769facc504`；
- 固定 GPKG path、stat 返回的 `size_bytes/mtime_ns`、location `us-nv-las-vegas-strip`、version `9.15.1915`、部署 SHA `f1509eeed9c1c96e1cddf1c5f6d71f7ab9eed8f895de59ab36132308708e8937`；
- `samples=50`；门槛 `median_m<=1.0`、`p95_m<=3.0`、`fraction_within_5m>=0.95`。

生成后计算请求 JSON SHA，并把以下内容展开为新的、可批准的最终文件：

1. stat `result.json` 的完整 SHA 与 `S`、`M`；
2. 地图请求 JSON 的完整 SHA；
3. 唯一服务器请求路径和新输出路径；
4. 先上传请求 JSON，再运行地图工具的两条确切命令；
5. 每个服务器动作前相同的 load/MemAvailable/PSI 预检；
6. 服务器环境解释器固定为 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python`，版本必须仍为 Python 3.9.25、numpy 2.0.2、nuPlan 1.2.2、GDAL 3.10.3；
7. 地图报告、stdout/stderr、退出码和全部回读 SHA；失败即停，不重试。

## 预定读取边界（尚未授权）

最终动作只允许读取四个固定 DB 的 `log.logfile/log.map_version`，身份门禁通过后读取 `ego_pose.timestamp/x/y`；读取地图 metadata JSON 和 GPKG 的 `meta`、`baseline_paths`。不得读取 target、future、label、box、token，不列目录，不初始化 cache，不用 GPU。唯一写入必须在 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1` 内的新目录。

stat 完成前，本文件没有确切请求 SHA 和最终命令，故用户即使回复“批准”也不能据此执行；必须另发带完整 SHA 的最终地图请求。
