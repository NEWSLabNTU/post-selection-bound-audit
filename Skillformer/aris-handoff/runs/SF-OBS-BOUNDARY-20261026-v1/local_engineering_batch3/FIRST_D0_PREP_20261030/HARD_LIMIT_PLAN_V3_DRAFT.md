# 首个 D0 父日志真实提取硬上限方案 v3（草案，不授权执行）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
首个父日志：`2021.05.14.00.01.18_veh-30`（D0，`train_vegas_1`，4 个登记分片，248 个网格点）  
状态：`ROUND3_LOCAL_DESIGN_ONLY / NO_SERVER_OR_REAL_DATA_AUTHORIZATION`

本稿落实用户 2026-10-30 对最终计量、所有有界等待、完整包装链、8 GiB 真实导入探针和读盘公式的决定。v1、v2 及其失败证据原样保留。本文只给出不执行的方案；stat、地图复查、真实提取仍须分别绑定确切 SHA、完整命令和唯一输出路径，逐项取得新批准。

## 1. 在真实提取前必须依次满足的门槛

1. 用 `stat_first_d0_shards_v1.py` 对四个固定 DB 路径只做 `realpath/lstat`，不打开 DB、不列目录。必须得到 4 个普通单硬链接文件，且路径、父日志和 archive 全部匹配。令实际总大小为 `S`。
2. 用 `verify_server_parent_map_v2.py` 核对同一父日志的数据库身份、Las Vegas 地图身份和几何对齐。令报告中已锁定 GPKG 的实际 `size_bytes` 为 `M`。该步骤会读取整条父日志的 ego pose 时间线及地图几何，但不读 target、label、box 或 token；它不是“只 stat”。
3. 任一步的文件身份、数量、位置、地图版本、对齐阈值或输出 schema 不满足即停止。不得生成真实提取命令。
4. stat、地图复查和提取必须使用三个不同的新输出；不得覆盖或删除 partial。历史数值只用于本稿估算，不能代替上述两次实际前置结果。

历史只读证据中的示例是：`S=765,145,088 B`，Las Vegas GPKG `M=523,767,808 B`。正式命令必须把当次报告里的整数展开，不能接受调用者另行改写各阈值。

## 2. 内存、时间和输出硬上限

- **每进程地址空间：** `/usr/bin/prlimit --as=8589934592`（8 GiB）。它由系统内核执行，不为此新写内存监督代码；spawn 子进程继承同一限制。它不是进程组总 RSS 限制。
- **单文件大小：** `/usr/bin/prlimit --fsize=50331648`（48 MiB）。已登记 shape/dtype 下，最大 `matrix.npy` 纯数据约 38,092,800 B，余量 12,238,848 B。
- **累计可见输出：** 67,108,864 B（64 MiB），由监督器只遍历本线唯一新输出目录，普通且单硬链接的当前 `st_size` 求和。符号链接、硬链接、非普通文件或枚举错误一律失败关闭。
- **墙钟：** `/usr/bin/timeout -k 5 900`。外层监督器所有 TERM、KILL 和残留等待另有固定短截止时间，不调用无 timeout 的 `Popen.wait()`。
- **记录数：** 固定 `max_records=248`；输入数组纯数据估算 42,217,536 B，目标数组 242,048 B。
- **调度：** `nice -n 19`、`choom -n 1000`；服务器启动前仍须通过另行批准的负载、内存和 I/O PSI 预检。

### 2.1 8 GiB 的真实依赖依据

本机 WSL 已在 `prlimit --as=8589934592`、`CUDA_VISIBLE_DEVICES=` 下实际导入 torch、nuplan-devkit、pyogrio/GDAL，以及 `formal_nuplan_processor_v3._load_dependencies`，随后用 `spawn` 再执行同样导入并启动 Python resource tracker；不是只导入提取入口。

- 解释器：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，Python 3.9.25。
- 版本：torch 2.7.1+cu128、nuplan-devkit 1.2.2、pyogrio 0.11.1、GDAL 3.10.3。
- parent：`VmPeak=4,550,828 KiB`，`VmHWM=576,216 KiB`。
- spawn child：`VmPeak=4,550,488 KiB`，`VmHWM=579,192 KiB`。
- 8 GiB 相对最大实测 VmPeak 尚有 3,837,780 KiB（约 3.66 GiB）地址空间余量，约为实测峰值的 1.84 倍。

证据：`RUNTIME_IMPORT_SPAWN_PROBE_8G_20261030.json`，SHA-256 `ed3da3ffb8232b34faeb619b24b316dfad9847a387a200c6d25839545d1002cd`。该探针没有读取数据集、调用 CUDA、连接服务器或安装依赖。8 GiB 若在正式任务中不足，任务失败并保留回执；不现场放宽或重试。

## 3. 无 root 的读盘阈值与冷缓存估算

监督器固定推导：

```text
physical_read_limit = S + M + 2,147,483,648 B
logical_rchar_limit = 4 * (S + M) + 536,870,912 B
```

含义：

- `S` 是当次只 stat 得到的四个 DB 分片总大小；
- `M` 是当次地图复查锁定的 GPKG 大小；
- 固定 2 GiB 是解释器、共享库、torch、nuPlan、pyogrio/GDAL、投影库和 spawn 环境的物理读盘额度；
- 固定 512 MiB 是上述环境的额外 syscall 逻辑读取额度；`4*(S+M)` 允许 SQLite/GPKG 在页缓存上的重复逻辑读取，但不允许无界重复扫描。

本机首次完整依赖探针（缓存状态未被 root 控制，因此只称“冷缓存工程估算”，不称受控冷缓存实验）实测 parent `read_bytes=1,164,421,173 B`。把 DB 和地图各按完整冷读一遍估算：

```text
S + M + observed_environment
= 765,145,088 + 523,767,808 + 1,164,421,173
= 2,453,334,069 B
```

按 v3 公式的示例物理阈值为 `3,436,396,544 B`，比该估算多 `983,062,475 B`；示例逻辑阈值为 `5,692,522,496 B`。不清理 page cache，不为“冷缓存”干扰本机或另一任务。若正式运行超阈值，立即失败，不重试、不放宽；需要调整只能另提决定。

## 4. 最终计量不依赖轮询

`proc_io_supervisor_v3.py` 的完成判定固定如下：

1. 以 `start_new_session=True` 启动唯一 leader，并把自己设为 Linux child subreaper。只监督固定 `pgrp==session==leader_pid` 的组成员。
2. leader 启动后立即预先打开它的 `/proc/<pid>/io`；轮询发现每个新身份 `(pid,starttime)` 时同样预先打开。每次读 io 后重读 stat，核对 PID、starttime、组和 session。已计量 PID 后续 stat/io 权限丢失即失败关闭。
3. 轮询和输出目录扫描**只用于中途提前叫停**；轮询和可能在扫描内双计或漏计的局限如实写入回执，不用于自然完成的最终结论。
4. leader 或被 subreaper 接管的后代退出时，先 `waitid(..., WNOWAIT|WNOHANG)` 确认其处于可等待状态；在尚未回收的 zombie 上通过预打开 FD 读取最终累计 `/proc/<pid>/io`；再用非阻塞 `wait4(..., WNOHANG)` 回收并取得 `ru_inblock/ru_oublock/ru_maxrss`。
5. `/proc read_bytes` 是字节，`ru_inblock` 是块输入操作次数，不能做数值相等比较；只门禁两者“同时为零或同时非零”。任何一方表示有物理输入而另一方为零，判监督错误。
6. 对所有成功最终计量的进程记录求和，才应用物理、逻辑和累计输出阈值。任一已退出进程没有预打开 FD、zombie 最终 io 读不到、waitid/wait4 不一致或残留未能有界清理，均返回 `supervisor_error`，不得记为 completed。

本机实测表明，zombie 后重新打开 `/proc/<pid>/io` 会得到 `EACCES`；但进程存活时预打开的 FD 在 `waitid(WNOWAIT)` 后仍能读到最终 `rchar=2,097,153`，随后 `wait4` 正常回收。证据：`ZOMBIE_FINAL_IO_PROBE_20261030.json`，SHA-256 `bb6a6bf5b997ffc32a54555faada78ea4544fa47905697bc39e58473624fb155`。因此 v3 不依赖 zombie 后重新打开文件。

## 5. 失败、信号和全部有界等待

- 首次采样就失败时也无条件向固定进程组发 TERM；在 `term_grace_seconds` 到期前只用 `waitid(...WNOHANG)` 轮询。leader 尚不可等待则无条件升级 KILL，再在 `kill_grace_seconds` 内轮询。
- 正常 leader 退出后给被接管的 resource tracker 等后代 `residual_grace_seconds=2.0` 自然退出；到期仍活跃即 TERM，最多再等 1 秒；仍活跃即 KILL，再最多等 2 秒。
- 正式参数固定为 TERM 5 秒、残留 2 秒、KILL 2 秒；外层任务 900 秒。没有无界 `wait()`。
- 完整合成包装链实际观察到 6 个进程身份；leader 和 resource tracker 都取得最终记录，残留自然退出阶段只用 `0.000201 s`，没有误判。2 秒宽限远大于本机观测，同时仍是硬截止时间；它不是无限等待。
- 一旦回执路径已通过安全边界校验并尝试启动子进程，启动失败、采样失败、最终计量失败、限额触发、子进程非零退出和清理失败都写 JSON 回执。若回执路径本身不可信或参数在建立可信回执路径前即被拒绝，则不启动任何子进程，只向 stderr 报 `REFUSED`；不能为满足“留回执”而向未获准路径写文件。
- partial 不删除、不覆盖；`retry_performed=false`。任何第二次真实运行都需要新批准。

## 6. 固定包装顺序

正式申请必须把全部环境、控制文件 SHA、v5 代码 SHA、`S`、`M`、唯一输出目录和 `max_records=248` 展开。顺序固定为：

```text
proc_io_supervisor_v3.py
  -> /usr/bin/nice -n 19
  -> /usr/bin/timeout -k 5 900
  -> /usr/bin/env -i ... CUDA_VISIBLE_DEVICES=
  -> /usr/bin/choom -n 1000 --
  -> /usr/bin/prlimit --as=8589934592 --fsize=50331648 --
  -> /usr/bin/time -v ...
  -> python -E -s -B formal_data_extract_v5.py ...
```

本地端到端测试已按这条完整链调用真实 `formal_data_extract_v5.main` 和真实 spawn/store/gate，仅把 nuPlan 原生数据源替换为项目既有合成 worker。回执状态 `completed`，最终 `read_bytes=74,997,997 B`、`rchar=14,854,555 B`、累计输出 `999,799 B`；leader 的 `/proc read_bytes>0` 与 `wait4 ru_inblock=146,478` 同为非零，resource tracker 两者同为零。回执：`ROUND3_FULL_WRAPPER_E2E_20261030/receipt.json`，SHA-256 `a377eb90cf23509ef0edb9efd940d81460356b326f4b9c7539331822a1b64c0f`。

## 7. 必须留下的真实执行记录

1. 每个获批命令的原文、开始/结束时间、退出码和绑定 SHA；不记录私钥或私钥路径。
2. stat 输出及 SHA、实际 `S`；地图复查报告及 SHA、实际 `M`。
3. v3 回执中的轮询最大值、最终累计值、逐进程 waitid/proc-io/wait4 记录、交叉核对、输出字节、全部信号、错误、残留宽限实耗和触发项。
4. GNU `time -v`、提取 stdout/stderr、v5 summary/manifests/exclusions 的 SHA。
5. 运行前后压力检查。不得清理数据集或另一主线缓存，不得删除 partial，不得静默重试。

## 8. 后续边界

- 本稿和本地测试不授权 stat、地图复查、服务器连接或真实提取。
- stat、地图复查、真实提取必须分别以各自确切 SHA 和命令申请批准。
- 首个父日志成功并验收后，按用户决定对 Claude 编写/复审的规模化 v5 与部署脚本做一次 Codex 跨家族复审安排；只有实际模型家族可核实时才登记为 `cross-family`。

