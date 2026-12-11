# 首个 D0 父日志真实提取硬上限方案 v4（草案，不授权执行）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
首个父日志：`2021.05.14.00.01.18_veh-30`（D0，`train_vegas_1`，4 个登记分片，248 个网格点）  
状态：`V4_DRAFT_ONLY / NO_SERVER_OR_REAL_DATA_AUTHORIZATION`

本稿把 v3 监督器替换为通过 Claude Opus 5.5 cross-family 复审 076 的 `proc_io_supervisor_v4.py`。v4 SHA-256 为 `cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f`；076 回复 SHA-256 为 `f49581ee081f4d898ed48c058b83f06d8c66a9c1e717b652886413b4b13cb0a8`。复审要求的旧空 `live` 路径补测已 5/5 PASS：测试 SHA `220cf64a74b82d2fd657337edb59ce560b8ceb67e5a7f875701c0effd7a3eb92`，日志 SHA `ed864f90661bd29d85526de25607600279e3e0137adf80035163daad33713cd3`。v1-v3 方案和负面证据全部保留。

## 1. 生成真实提取命令前的顺序门槛

1. 上传并回读验收 stat v1、地图 v2、监督器 v4；三者 SHA 必须逐字匹配。
2. 对四个固定分片只做 `realpath/lstat`，取得实际总大小 `S`；同一 metadata-only 动作对固定 Las Vegas GPKG 做 `lstat`，取得 `M`，并记录服务器 `/proc/sys/kernel/pid_max`。不得打开 DB/GPKG 或列目录。
3. 用绑定当次 size/mtime 和请求 SHA 的 `verify_server_parent_map_v2.py` 做地图对齐复查。地图身份、版本、四个 DB 身份、对齐门槛或输出 schema 任一不符即停止。
4. 只有 stat 和地图复查都 PASS，才把当次 `S`、`M` 作为十进制整数展开到首个 D0 提取命令。不得用历史数值、shell substitution、环境变量或调用者输入替代。

历史示例 `S=765,145,088 B`、`M=523,767,808 B` 只用于估算，不是执行值。当前不生成首个 D0 的确切提取命令。

## 2. 每次服务器动作的资源预检

每次上传、stat、地图复查和未来提取都必须在动作自己的第一步重新检查，且四项同时满足：

- `load1 <= 24.0`；
- `MemAvailable >= 8,388,608 KiB`；
- I/O PSI `some avg60 <= 10.0`；
- I/O PSI `full avg60 <= 5.0`。

任一字段缺失、不可解析或超限即不启动。每批任务单独批准；不清服务器 page cache，不写数据集，不碰另一主线，不抢 GPU。首个提取为 CPU 数据准备，`CUDA_VISIBLE_DEVICES=`。

## 3. 固定硬上限

- 每进程地址空间：`/usr/bin/prlimit --as=8589934592`（8 GiB）。spawn 子进程继承；这不是进程组总 RSS 上限。
- 单文件大小：`/usr/bin/prlimit --fsize=50331648`（48 MiB）。
- 累计可见输出：`67,108,864 B`（64 MiB），由 v4 在唯一新输出目录中对普通单硬链接文件求和；链接、特殊文件或枚举错误失败关闭。
- 墙钟：`/usr/bin/timeout -k 5 900`；v4 自己的 TERM、残留和 KILL 等待各有界。
- 固定记录上限：`max_records=248`。
- 调度：`nice -n 19`、`choom -n 1000`、CPU 数学库单线程。

8 GiB 依据不变：本机在同一上限和 CUDA 屏蔽下真实导入 torch 2.7.1+cu128、nuPlan 1.2.2、pyogrio/GDAL 3.10.3，并以 spawn 子进程重复导入；最大 `VmPeak=4,550,828 KiB`，余量约 3.66 GiB。证据 `RUNTIME_IMPORT_SPAWN_PROBE_8G_20261030.json`，SHA `ed3da3ffb8232b34faeb619b24b316dfad9847a387a200c6d25839545d1002cd`。真实任务若不足，失败并保留回执，不现场放宽或重试。

## 4. 读盘公式

v4 从命令行固定的 `S`、`M` 推导：

```text
physical_read_limit = S + M + 2,147,483,648 B
logical_rchar_limit = 4 * (S + M) + 536,870,912 B
```

2 GiB 是解释器、共享库、torch、nuPlan、pyogrio/GDAL、投影库和 spawn 环境的物理额度；512 MiB 是额外逻辑读取额度。历史示例对应物理阈值 `3,436,396,544 B`、逻辑阈值 `5,692,522,496 B`。超阈值立即失败；不重试、不放宽。轮询只用于提前停止，最终判定不得依赖轮询。

## 5. v4 最终计量和清理语义

1. v4 设为 child subreaper，以新 session 启动唯一 leader；为每个观察到的 `(pid,starttime)` 预开 `/proc/PID/io`。
2. 进程退出时先 `waitid(WNOWAIT)`，在回收前读预开 io FD，再用 `wait4` 取得 rusage。`ru_inblock` 与 `/proc read_bytes` 只门禁同时为零或同时非零，不做数值相等比较。
3. `group_clear` 只有在一次成功的进程组采样确认零存活成员时才为 true；任何采样失败都不算清空。
4. 首次或残留采样失败立即 TERM；有界等待后无条件 KILL。`signal_group` 的 `PermissionError` 等 OSError 必须进入 errors/actions，不能绕过回执和句柄关闭。
5. `final_measurement_complete` 只有在 `group_clear=true`、存在最终记录且没有最终计量错误时才为 true。缺预开 FD、zombie 最终 io 不可读、waitid/wait4 不一致、残留未清或最终计量错误都返回 `supervisor_error`。
6. TERM 5 秒、残留自然退出 2 秒、KILL 2 秒；所有等待有硬截止。partial 不删除、不覆盖，`retry_performed=false`。
7. 回执必须记录服务器实际 `pid_max`；读取失败可为 null 并记录错误，但不单独作门禁。必须披露：采样失败后的强制 `killpg` 使用数字 PGID，可能与组清空及后续 PGID 复用竞态；记录 pid_max 不能消除此残余风险。

本地 v4 完整包装链回执 schema 为 `skillformer_proc_io_supervisor_receipt_v4`，状态 `completed`，`group_clear=true`、`final_measurement_complete=true`、`pid_max=4,194,304`（仅 WSL 值），最终 `read_bytes=74,997,997 B`、`rchar=14,854,555 B`、输出 `999,799 B`；回执 SHA `8ea1df21cc52a8d520d26b7a7f742ed8abc9cb8cbe737de93f66cfe81b5d6681`。这不是服务器或真实数据证据。

## 6. 未来固定包装顺序

```text
proc_io_supervisor_v4.py
  -> /usr/bin/nice -n 19
  -> /usr/bin/timeout -k 5 900
  -> /usr/bin/env -i ... CUDA_VISIBLE_DEVICES=
  -> /usr/bin/choom -n 1000 --
  -> /usr/bin/prlimit --as=8589934592 --fsize=50331648 --
  -> /usr/bin/time -v ...
  -> env/sf_server_cu128/bin/python -E -s -B formal_data_extract_v5.py ...
```

确切命令还必须展开：全部控制文件/工具 SHA、当次 `S`/`M`、固定四分片、唯一输出目录、`max_records=248`、D0 权限和环境路径。不得用旧资产或宽松工程模式。

## 7. 正式回执必须满足

未来首次 D0 只有同时满足以下条件才可称任务完成：

- supervisor SHA 正是 v4；回执 schema 正是 v4；`status=completed`；leader exit 0；
- `group_clear=true`、`final_measurement_complete=true`、`final_measurement_error=false`；
- `early_stop_trigger=null`、`final_limit_trigger=null`、`monitor_error=null`、`errors=[]`；
- 每个最终进程均有 waitid/proc-io/wait4 记录及物理 I/O 零/非零一致性；
- `final_cumulative.read_bytes`、`rchar` 与 `final_output_bytes` 均未超按实际 `S/M` 推导的限额；
- `partial_output_deleted=false`、`retry_performed=false`；pid_max 和 PID 复用风险披露存在；
- GNU time、stdout/stderr、v5 summary/manifests/exclusions、监督器回执及所有输入/输出 SHA 完整记录；
- 运行前后压力指标均记录。任一条件不满足即失败，不静默重试。

## 8. 当前边界

本稿只更新文档，不授权服务器连接、上传、stat、地图复查、真实数据、mini、安装、GPU 或提取。上传、stat、地图复查各需独立批准；首个 D0 的确切提取命令须等当次 `S`、`M` 和地图 PASS 后另行生成并批准。首个父日志成功验收后，再按用户决定安排对 Claude 编写/复审的规模化 v5 与部署脚本的 Codex cross-family 复审。
