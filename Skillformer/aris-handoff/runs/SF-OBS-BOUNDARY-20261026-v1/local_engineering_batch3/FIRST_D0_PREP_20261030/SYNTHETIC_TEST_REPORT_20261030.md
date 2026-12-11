# 本地硬上限与只读辅助脚本合成测试记录

时间：2026-10-30 15:17–15:29（北京时间）  
授权：仅本地准备、合成测试和 fresh 复审；未连接服务器、未读真实数据、未安装依赖、未使用 GPU。

## 环境

- Windows：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python 3.9.13。
- 本机 WSL：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，Python 3.9.25；numpy 2.0.2；torch 2.7.1+cu128；nuplan-devkit 1.2.2；pyogrio 0.11.1；geopandas 1.0.1；shapely 2.0.7；GDAL 3.10.3。
- 测试时 `CUDA_VISIBLE_DEVICES=`，没有 GPU 调用。

## 最终测试结果

命令：`python -B -m unittest -v test_stat_first_d0_shards_v1 test_proc_io_supervisor_v1 test_verify_server_parent_map_v1`

- WSL：9/9 PASS，0 skip，1.302 秒。
  - 固定四分片 metadata-only stat、错误父日志/数量拒绝、符号链接拒绝；
  - `3*S`/`8*S`/64 MiB 推导及物理读盘触发判定；
  - 累计输出超限终止、子进程组逻辑读取计量、成功回执；
  - 合成 SQLite/GPKG 地图对齐与 50 m 东/北负对照；
  - DB 身份不符时在 `sqlite3.connect` 前拒绝。
- Windows：2 PASS、7 个按平台/依赖条件 skip，0 FAIL；Windows 不是 `/proc` 与 GPKG 端到端的判定环境。
- 第一轮 WSL 测试也全部通过，但测试夹具有两个未关闭的读取句柄告警；测试文件修正后得到上述无告警的最终结果。

## 地址空间导入探针

在本机 WSL 的同一 v5 环境中执行 `prlimit --as=8589934592`，只导入 `formal_data_extract_v5`，不加载数据：成功；`VmPeak=1,026,260 kB`、`VmSize=1,026,260 kB`、`VmHWM=33,036 kB`、`VmRSS=33,036 kB`。它只证明 8 GiB 能容纳入口和依赖导入，不证明完整父日志提取峰值；正式运行仍须由 `prlimit` 硬停并以 GNU `time -v` 记录峰值。

## 送审版本 SHA-256

- `HARD_LIMIT_PLAN_DRAFT.md`: `64c928c684b02cb2219ed2b5c8600fe5072eb5b6f15c97d25bf8862deb3f07f5`
- `stat_first_d0_shards_v1.py`: `ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32`
- `test_stat_first_d0_shards_v1.py`: `2e35ab7798094fb96cc07e53964538eb8b692df05afbca4259b0a7a9b3c5730e`
- `proc_io_supervisor_v1.py`: `f609e9a1b5ea64916ea15d9ce9f704c68e82a21ec2bf0524635939d4cf583b45`
- `test_proc_io_supervisor_v1.py`: `a83fae9b4b80a877fd29ee6999dfc5d49fbc044b5a22186ace1e017ead1eddcc`
- `verify_server_parent_map_v1.py`: `ba30b446dc05149b4e6a50b91185d2eb6d51948bf273b114415a2e973ca6f02e`
- `test_verify_server_parent_map_v1.py`: `828cf8b66b494c8998600d55352ae3d7f677e0b02d068c1f47aef0705bb0c437`

本记录不是 stat、地图复查或首次真实提取的执行授权。
