# 本地硬上限与只读辅助脚本 v2 合成测试记录

时间：2026-10-30 15:36–15:42（北京时间）  
授权：仅本地准备、合成测试和 fresh 复审；未连接服务器、未读真实数据、未安装依赖、未使用 GPU。

## 环境

- Windows：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python 3.9.13。
- 本机 WSL：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，Python 3.9.25；numpy 2.0.2；torch 2.7.1+cu128；nuplan-devkit 1.2.2；pyogrio 0.11.1；geopandas 1.0.1；shapely 2.0.7；pyproj 3.6.1；GDAL 3.10.3。
- 测试时 `CUDA_VISIBLE_DEVICES=`；没有 GPU 调用。

## 失败证据（保留）

v2 第一次 WSL 全量运行：17 项中 13 PASS、4 FAIL。失败集中在信号终止后 `/proc/<pid>/io` 对刚退出进程返回权限错误，以及 zombie 尚未清理导致组成员计数残留；不是科学计算或地图判定失败。随后只修改 v2：stat v1、所有 v1 文件均未改。

诊断重跑仍有 3 FAIL，完整 unittest 回显在本次会话工具记录；对应回执均标为 `supervisor_error`，没有把失败冒充成功。修复方式：身份记录加入进程状态；zombie 不作为可继续 I/O 的活成员；信号竞态下短暂复核身份和状态；仍存活且持续无权计量的成员继续 fail-closed。

## 最终结果

命令：`python -B -m unittest -v test_stat_first_d0_shards_v1 test_proc_io_supervisor_v2 test_verify_server_parent_map_v2`

- WSL：19/19 PASS，0 skip，3.182 秒。
- Windows：2 PASS、17 个按平台/依赖条件 skip，0 FAIL；Windows 不是 `/proc` 与 GPKG 端到端的判定环境。

新增覆盖包括：

- leader 先退出且后代忽略 TERM，必须升级 KILL 且不得按 completed；
- TERM 宽限期内继续读写，最大观测值继续增长；
- 已确认组成员计量权限失败、输出枚举失败均 fail-closed；
- PID 在 stat/io 间身份变化时不归入旧进程；
- 子进程读取后被父进程 wait 回收，瞬时组和不重复累计；
- 错误 logfile、错误 location、多行 log 都在 ego 查询前拒绝；
- 请求锁死首个 D0 父日志、CRS 必须为米制投影、阈值不先舍入。

## 送审版本 SHA-256

- `HARD_LIMIT_PLAN_V2_DRAFT.md`: `10ed0bb03d1cad858ef2e473dc42c4b8ba127968ae4e52cf6948100a3f01f5da`
- `stat_first_d0_shards_v1.py`: `ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32`
- `test_stat_first_d0_shards_v1.py`: `2e35ab7798094fb96cc07e53964538eb8b692df05afbca4259b0a7a9b3c5730e`
- `proc_io_supervisor_v2.py`: `a128ebb4569337514a556c8819022456c1f812627a82d3e34e4029d2d2e62f34`
- `test_proc_io_supervisor_v2.py`: `de71591e294daf0ce1bff869311ae2ccfafe852234b65f6e3e4705923de90140`
- `verify_server_parent_map_v2.py`: `c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294`
- `test_verify_server_parent_map_v2.py`: `ef69a1d1f672eb821a280e6dcfa6fa33207361aff82ea18f64b2806a4ce1a91c`

本记录不是 stat、地图复查或首次真实提取的执行授权。
