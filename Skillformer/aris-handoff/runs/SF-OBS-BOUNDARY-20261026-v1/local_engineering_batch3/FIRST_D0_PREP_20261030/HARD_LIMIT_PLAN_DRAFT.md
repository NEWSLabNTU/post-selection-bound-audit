# 首个 D0 父日志真实提取硬上限方案（草案，不授权执行）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
父日志：`2021.05.14.00.01.18_veh-30`（D0，`train_vegas_1`，4 个分片，248 个网格点）  
状态：`LOCAL_DESIGN_ONLY / NO_SERVER_OR_REAL_DATA_AUTHORIZATION`

本方案落实用户 2026-10-30 的决定：内存、输出字节和读盘字节的硬上限是首次真实提取前的必选门槛。本文只规定方法、数值与失败语义；任何服务器连接、stat、地图复查或提取仍须以确切命令和 SHA 单独批准。

## 1. 输入与限额的生成顺序

1. 用经复审的 `stat_first_d0_shards_v1.py` 对下面四个固定路径执行一次 metadata-only stat；不列目录、不打开 DB：
   - `data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_00016_00095.db`
   - `data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_00106_00508.db`
   - `data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_00519_01041.db`
   - `data/cache/train_vegas_1/2021.05.14.00.01.18_veh-30_01052_01259.db`
2. 要求 4 个路径、普通文件类型、父日志前缀和路径规范化检查全部通过；从输出取每个文件的 `size_bytes`、`mtime_ns`，令 `S=sum(size_bytes)`。
3. 若实际 `S`、任一文件名或分片数与已登记证据不一致，停止，不生成提取命令。历史证据给出的示例值为 `S=765,145,088 B`（729.699 MiB），但它不是本次执行依据。
4. 用实际 `S` 计算下列读盘限额，把具体整数写入提取请求和命令记录，再向用户申请执行。

## 2. 内存与输出字节

### 2.1 地址空间

- 系统工具：`/usr/bin/prlimit --as=8589934592`（8 GiB）。
- 同时使用 `/usr/bin/choom -n 1000`，在服务器内存压力下优先回收本线进程，而不是提高其生存优先级。
- 依据：mini 冒烟子进程的 `VmHWM` 为 700,692 KiB（约 684 MiB）；2026-10-30 又在本机同版本 WSL 环境中以 `RLIMIT_AS=8 GiB` 仅导入正式 v5 提取入口，成功时 `VmPeak=1,026,260 kB`、`VmHWM=33,036 kB`。8 GiB 分别约为这两个已观测峰值的 8 倍和 12 倍，容纳完整父日志时间线与地图初始化，同时比先前部署测试使用的通用 20 GiB 上限更严格。导入探针不是完整提取，不能证明峰值；`RLIMIT_AS` 也不等同于 RSS，因此正式运行仍用 GNU `time -v` 记录 `Maximum resident set size`，一旦 8 GiB 不够就失败、保留证据并重新申请，而不是现场放宽。
- 服务器预检仍要求 `load1<=24`、`MemAvailable>=8 GiB`、PSI I/O some avg60<=10、full avg60<=5。预检不满足即不启动。

### 2.2 单文件与累计输出

- 系统工具：`/usr/bin/prlimit --fsize=50331648`（48 MiB，单个普通文件）。
- v5 固定结构下，248 条记录的最大 `matrix.npy` 纯数据为 38,092,800 B；48 MiB 留出 12,238,848 B 的头部与保守余量。
- 请求同时固定 `max_records=248`。按 v5 dtype/shape，248 条输入数组的纯数据为 42,217,536 B，目标数组为 242,048 B；加 `.npy` 头、exclusions、manifest 和 summary 后仍应显著低于 64 MiB。
- 累计输出硬上限：67,108,864 B（64 MiB）。`RLIMIT_FSIZE` 只能限制单文件，不能限制目录总量；因此读盘监督程序同时只遍历本线的新输出目录并累计普通文件 `st_size`，超过 64 MiB 就按第 4 节终止。该目录监控不读取文件内容，也不触碰另一主线目录。
- GNU `time -v` 记录 `File system outputs`；监督回执记录观测到的最大累计输出字节。

## 3. 无 root 的读盘字节监督

新增标准库脚本 `proc_io_supervisor_v1.py`，必须先通过合成测试和 fresh 复审。它不需要 root。正式命令只传入经 stat 得到的 `--input-size-bytes S`；监督程序内部固定推导 `3*S`、`8*S` 和 64 MiB，不接受三个可由调用者随意改写的限额：

1. 以新 session/process group 启动提取命令；提取命令内部仍按顺序使用 `nice -n 19`、`timeout -k 5 900`（15 分钟）、干净 `env -i`、`choom`、`prlimit`、GNU `time -v` 和本线 Python。mini 的 3 条记录总墙钟约 10.3 秒、稳态单条约 0.12–0.20 秒；首个父日志最多 248 条，因此 900 秒是约一个数量级以上的保护余量，不是预期耗时。
2. 每 0.1 秒从 `/proc/<pid>/stat` 找出该 process group 的进程，再读同 UID 可见的 `/proc/<pid>/io`。
3. 以 `(pid,starttime)` 区分 PID 复用；对每个进程保存见过的最大单调计数，再跨父子进程求和。记录 `rchar`、`read_bytes`、`wchar`、`write_bytes`。
4. 两个读上限都必须满足：
   - 物理块 I/O：`read_bytes <= 3*S`；
   - 逻辑读取：`rchar <= 8*S`。
5. 示例（只基于历史 `S`，不得直接执行）：
   - `read_bytes_limit = 2,295,435,264 B`；
   - `rchar_limit = 6,121,160,704 B`。

选择 `3*S` 的物理读盘限额，是给“一遍四个 DB + 一遍本线 Las Vegas 地图/环境按需页 + 约一遍 S 的保守余量”；选择 `8*S` 的逻辑限额，是允许 SQLite/地图库从页缓存重复取页，但仍阻断无界重复扫描。两者任一超额都停止。`read_bytes`更接近对机械盘的直接影响，`rchar`防止缓存命中掩盖失控的重复逻辑读取。

正式包装顺序固定为：`proc_io_supervisor_v1.py --input-size-bytes S ... -- /usr/bin/nice -n 19 /usr/bin/timeout -k 5 900 /usr/bin/env -i ... /usr/bin/choom -n 1000 -- /usr/bin/prlimit --as=8589934592 --fsize=50331648 -- /usr/bin/time -v ... python -E -s -B formal_data_extract_v5.py ...`。省略号中的环境、控制文件 SHA、输出目录和 v5 参数必须在 stat 后固化为一份不可编辑的执行请求再审批；本草案不是可运行命令。

限制：`/proc` 是轮询计量，完全在两个 0.1 秒采样之间启动并退出的极短子进程可能漏计；触发也可能有最多一个采样周期的超量。正式回执必须披露 `poll_seconds=0.1` 和实际超量值，不宣称内核级精确配额。提取的主要父/子进程持续时间远长于采样周期；不用 root 时，这是比只看 GNU time 事后报告更强的可执行门槛。

## 4. 触发与停止语义

- 任一 `read_bytes`、`rchar` 或累计输出上限被超过：监督程序向整个 process group 发 `SIGTERM`，继续计量并等待 5 秒；仍未退出则发 `SIGKILL`。监督程序返回码 3。
- `/proc` 计量失效、输出路径出现符号链接、计量器内部异常：同样先 TERM 后 KILL，返回码 4，按 fail-closed 处理。
- `RLIMIT_AS` 触发通常表现为分配失败/非零退出；`RLIMIT_FSIZE` 触发通常为 `SIGXFSZ` 或 `EFBIG`。任何非零退出都不是完成。
- 不重试、不放宽、不删除。唯一输出目录中的不完整文件原样保留；没有 exit 0、完整 supervisor 回执、正式 v5 `summary.json` 和相符 manifest，就不能认定成功。
- 执行结束后立即把 policy 重新置为 false；若失败，下一次尝试需要新决定和新批准。

## 5. 必须留下的记录

1. 本机 SSH 调用的确切命令记录与退出码（私钥及其路径不记录）。
2. 服务器监督回执 JSON：全部限额、实际 `S`、开始/结束时间、子命令、process group、子进程退出码、触发项、TERM/KILL 时间、最大 `rchar/read_bytes/write_bytes/wchar`、最大累计输出字节、采样次数和 0.1 秒采样局限。
3. GNU `time -v` 原始输出：墙钟、最大 RSS、文件系统输入/输出。
4. 提取 stdout/stderr、v5 `summary.json`/manifests/exclusions 的 SHA；失败时保留已有 partial 文件及目录清单，但不打开数值产物作科学分析。
5. 运行前/运行后的压力检查；运行后仅对本线输出按另行批准的命令处理页缓存，不操作数据集文件。

## 6. 不属于本授权的后续动作

- stat、地图对齐复查、监督程序和正式提取均未获执行授权。
- `verify_server_parent_map_v1.py` 与 stat 脚本虽不套上述提取硬上限，也必须先复审，并在以后以精确 SHA/命令单独批准。
- 首个父日志成功并验收后，按用户决定，由 Codex 对 Claude 编写且 Claude 复审的规模化 v5 与部署路径做一次 fresh 复审；只有实际模型身份确认不同家族时才登记为 `cross-family`。
