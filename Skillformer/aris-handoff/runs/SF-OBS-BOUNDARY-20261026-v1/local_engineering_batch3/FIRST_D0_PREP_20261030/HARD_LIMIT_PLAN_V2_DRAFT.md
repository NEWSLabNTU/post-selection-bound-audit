# 首个 D0 父日志真实提取硬上限方案 v2（草案，不授权执行）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
父日志：`2021.05.14.00.01.18_veh-30`（D0，`train_vegas_1`，4 个分片，248 个网格点）  
状态：`LOCAL_DESIGN_ONLY / NO_SERVER_OR_REAL_DATA_AUTHORIZATION`

本方案落实用户 2026-10-30 的决定：内存、单文件输出、累计可见输出和读盘监督必须在首次真实提取前启用。本文只规定方法、数值与失败语义；任何服务器连接、stat、地图复查或提取仍须以确切命令和 SHA 单独批准。v1 保留；v2 修复复审 073 指出的进程组、计量和地图身份门禁问题。

## 1. 输入与限额生成顺序

1. 用经复审的 `stat_first_d0_shards_v1.py` 对四个固定路径执行 metadata-only stat；不列目录、不打开 DB。
2. 必须得到 4 个普通文件，父日志、archive、规范路径全部匹配。令 `S=sum(size_bytes)`，把每个文件的 size/mtime/ctime/device/inode/hard-links 以及 `S` 固化到下一份执行请求。
3. 若实际 `S`、文件名、分片数或身份与登记证据不一致，停止，不生成提取命令。历史 `S=765,145,088 B` 只用于示例，不是执行依据。
4. 正式命令只向监督器传 `--input-size-bytes S`；监督器内部固定推导 `read_bytes=3*S`、`rchar=8*S`、累计可见输出 64 MiB，调用者不能分别改写。

## 2. 内存、时间和输出

- 地址空间：`/usr/bin/prlimit --as=8589934592`（8 GiB）。mini 冒烟 `VmHWM=700,692 KiB`；本机同版本环境在该上限下仅导入 v5 入口成功，`VmPeak=1,026,260 kB`、`VmHWM=33,036 kB`。导入探针不是完整提取；若 8 GiB 不足就失败并重新申请，不现场放宽。GNU `time -v` 另记最大 RSS。
- 单文件：`/usr/bin/prlimit --fsize=50331648`（48 MiB）。248 条记录的最大 `matrix.npy` 纯数据估算为 38,092,800 B；48 MiB 留出 12,238,848 B 余量。
- 记录数：请求固定 `max_records=248`。v5 已登记 shape/dtype 下，输入数组纯数据估算 42,217,536 B、目标数组 242,048 B。
- 累计可见输出阈值：67,108,864 B（64 MiB），监督器只遍历本线新输出目录并累计普通、单硬链接文件的当前 `st_size`。持久枚举错误、符号链接、硬链接或非普通文件均 fail-closed。
- 时间：`/usr/bin/timeout -k 5 900`。mini 总墙钟约 10.3 秒、稳态每条约 0.12–0.20 秒；900 秒是保护余量，不是预期耗时。
- 进程优先级：`nice -n 19` 与 `choom -n 1000`。服务器预检仍要求 `load1<=24`、`MemAvailable>=8 GiB`、PSI I/O some avg60<=10、full avg60<=5；不满足不启动。

`RLIMIT_AS` 是每进程地址空间限制，不是进程组 RSS；`RLIMIT_FSIZE` 是每文件限制，不覆盖目录累计，也不覆盖目录外日志。累计输出由轮询监督，因此与读盘监督一样是“观察到越界即强制停止”，不是内核保证的零超量配额。

## 3. 无 root 的读盘监督 v2

使用经复审的标准库脚本 `proc_io_supervisor_v2.py`：

1. `start_new_session=True` 启动唯一命令，固定原 session ID 与 process group ID；所有正式包装程序必须留在该组内。
2. 每次扫描 `/proc` 时只计 `pgrp==session==原 pgid` 的进程。读取 `/proc/<pid>/stat` 得到 `(pid,starttime,pgrp,session)`，读取 `/proc/<pid>/io` 后再次核对身份，避免把 PID 复用后的进程错计。
3. 对每次采样做“当前组成员计数器的瞬时和”，再跨采样取最大值。不能永久累加每个 PID 的最大值，因为 Linux 会在父进程 `wait()` 后把已回收子进程 I/O 纳入父进程，永久相加会重复计数。
4. 已确认组成员的 `/proc` 权限丢失、输出枚举失败、leader 退出但组成员残留、leader 仍存活而原组消失，全部视为监督错误，终止并返回 4。
5. 阈值：物理块读取 `read_bytes > 3*S` 触发；逻辑读取 `rchar > 8*S` 触发。历史 S 的示例分别为 2,295,435,264 B 与 6,121,160,704 B。
6. 触发或监督错误后向整个原进程组发 TERM；在 5 秒宽限期内继续尽可能采样 `/proc` 与输出目录；组仍存在或终止期计量失败则发 KILL。leader 退出不代表组已清空。回执记录终止期计量错误与清理后剩余成员数。

`3*S` 给“一遍四个 DB + 本线地图/环境按需页 + 约一遍 S 余量”；`8*S` 允许 SQLite/地图库从页缓存重复取页，同时阻断明显失控的重复扫描。两者是首次父日志的保守工程预算，尚未经真实父日志验证；超限即失败，不重试、不放宽。

### 无 root 情形的不可消除局限

- `/proc` 与目录大小都是轮询。采样间隔还包含扫描耗时和调度延迟，不能承诺只超一个 0.1 秒周期，也不能承诺零超量。
- 完全在两次扫描之间启动并退出、且未被仍存活父进程计数吸收的极短进程可能漏计。
- 未建立过组成员身份的 hidepid 条目无法分类；同 UID、同 session/group 的已建立成员一旦不可计量则 fail-closed。
- 累计输出记录当前可见 `st_size`；采样间隙内创建后删除的短暂文件可能漏计。正式 v5 不以删除临时大文件作为流程步骤，但监督器不能把这一事实升级成内核保证。

因此，本方案把 `3*S/8*S/64MiB`称为“强制停止阈值”，不称为“不可越过的内核字节配额”。在无 root、又不能引入内核 eBPF/cgroup 管理权限时，无法提供后者。用户给出的 `/proc/<pid>/io` 示例属于前一种机制。

## 4. 固定包装顺序

stat 后生成的不可编辑执行请求必须展开所有省略项，并再次审批。顺序固定为：

`proc_io_supervisor_v2.py --input-size-bytes S ... -- /usr/bin/nice -n 19 /usr/bin/timeout -k 5 900 /usr/bin/env -i ... /usr/bin/choom -n 1000 -- /usr/bin/prlimit --as=8589934592 --fsize=50331648 -- /usr/bin/time -v ... python -E -s -B formal_data_extract_v5.py ...`

环境、控制文件 SHA、v5 代码 SHA、唯一输出目录、`max_records=248` 和全部参数必须写入请求；本草案本身不是可运行命令。

## 5. 停止和完成语义

- 读盘或累计输出越界：TERM→持续计量→必要时 KILL；正常且计量完整时返回 3。
- 计量/枚举/身份/清理异常：同样 TERM/KILL，返回 4；若终止阶段计量不完整，状态升级为 `supervisor_error`，不冒充普通限额触发。
- `RLIMIT_AS`、`RLIMIT_FSIZE` 或 `timeout` 触发导致非零退出，均不是完成。
- 不重试、不放宽、不删除。唯一输出目录里的 partial 原样保留。
- 只有 exit 0、完整 v2 supervisor 回执、v5 `summary.json`、相符 manifests 与所有硬门禁同时成立，才能认定父日志提取成功。
- 执行后立即重新上锁；失败后的任何再次尝试都需要新决定和新批准。

## 6. 必须留下的记录

1. 本机 SSH 的确切命令与退出码；不记录私钥或私钥路径。
2. stat 输出与 SHA，实际 `S`，由其固定推导的整数阈值。
3. supervisor v2 回执：session/group、全部限额、开始结束时间、子进程退出码、触发项、TERM/KILL 时间、终止期计量错误、最大瞬时组和、最大累计可见输出、采样次数、清理后成员数及全部轮询局限。
4. GNU `time -v`：墙钟、最大 RSS、文件系统输入/输出。
5. 提取 stdout/stderr、v5 summary/manifests/exclusions 的 SHA；失败时保留 partial 与只读目录清单，不打开数值产物作科学分析。
6. 运行前后压力检查。任何页缓存处理只限本线输出，且须另行批准；绝不操作数据集或另一主线目录。

## 7. 两个只读前置脚本

- `stat_first_d0_shards_v1.py`：四个固定路径，只做 realpath/lstat，不开 DB、不列目录。
- `verify_server_parent_map_v2.py`：请求锁死为首个 D0 父日志；先验证 DB 内唯一 logfile/location，再读取全父日志 ego_pose 的 timestamp/x/y；只读 GPKG meta/baseline_paths；CRS 必须为米制投影，阈值对未舍入值判断。它不读 target/label/box/token，但会读取整个父日志的 ego 时间线，不能表述成“完全不接触采样点之后的 ego 行”。地图 `approved_sha256` 来自已核实部署记录，本次为降低额外读盘不重算全 GPKG 哈希，报告必须继续注明这一点。

两者不套提取硬上限，但执行前仍须各自以精确 SHA、输入/输出和命令单独获批。

## 8. 后续复审

首个父日志成功并验收后，再按用户决定对 Claude 编写且 Claude 复审的规模化 v5 与部署路径做 fresh Codex 复审。只有实际模型身份可核实为不同家族时才登记 `cross-family`；本地 v1/v2 审查均为 same-family provisional。
