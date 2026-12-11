# 草案 CL v0.52：第 2 项（顺序影响）对照的内核约束外壳——验证方案

> **状态：草案，待用户批准。批准前不得执行任何一步。**
> 用户批准后，本文件改名为 `PROMPT_CL_v0_52.md` 交给执行方；在此之前它只是审查用的方案。

## 0. 目标与不变部分

**目标**：在不使用 C 生产守卫的前提下，重跑第 2 项对照，判断场景字典的键顺序是否影响两个模型的输入。写域、写入总量、内存总量和进程生命周期，都由内核强制约束。

**比较本身完全不变**：
- `exact_inputs.py`、`native_memory.py`、`pairs.json` 和两份 read config 逐字节沿用 v0.50 的版本；
- 151 对、两个模型共 2,926 对，batch_size=1，终点为 model.forward 的输入字典；
- 精确比较规则、差异处理规则（出现差异就做完当前场景的两个模型，然后停下，进入分支 3）都不变。

v0.51 提示第 0 节的安全约束和用户数据规则全部适用。

## 1. 架构：谁持有什么，什么时候销毁

本地发起一条 SSH 命令，开头先运行 `nvidia-smi` 并记录，然后执行：

```
systemd-run --user --scope --unit=cl52-<随机> \
  -p MemoryMax=8G -p MemorySwapMax=0 -p TasksMax=64 -p CPUQuota=100% -- \
  unshare --user --map-root-user --mount --pid --fork --mount-proc -- \
  <unitraj_cu128 python> -B -I -c '<固定的引导代码>'
```

**谁持有 tmpfs**
- 引导代码就是 supervisor，它是新 PID 命名空间的 1 号进程。
- supervisor 在私有挂载命名空间中挂两个 tmpfs：`/tmp`（size=256m）和 `/dev/shm`（size=16m）。
- 这两个 tmpfs 只存在于该挂载命名空间。命名空间里只要还有进程，它们就在；最后一个进程退出时由内核释放。

**写域**
- supervisor 挂好 tmpfs 后立即对自己启用 Landlock：只有 `/tmp` 和 `/dev/shm` 之下可以写；其他路径的写入、创建、删除、改名、链接、截断（按当时内核 ABI 支持的全部写类权限）一律拒绝。
- 之后启动的 worker 和所有后代都继承这一限制，原生代码和子进程也不例外。

**包的投递**
- 比较代码与 pairs 经 SSH stdin 以 base64 投递。supervisor 逐文件核对 SHA，然后解包到 `/tmp/pkg`。
- **服务器磁盘上不建立任何目录或文件**，也就不需要账本预占。

**谁读取报告、何时读取**
- worker 把报告写到 `/tmp/reports`（不超过 4 个文件，每个文件不超过 8 MiB）。
- worker 退出后，supervisor 用 `waitpid` 拿到退出码；此时 supervisor 仍然存活，命名空间和 tmpfs 都还在。
- supervisor 逐个读取报告文件，按“文件名、字节数、SHA、base64”分帧写到 stdout，最后输出一行汇总（文件数与总 SHA），然后退出。
- 本地接收方写到本地目录，并逐个核对 SHA 和汇总。
- 运行期间，supervisor 定期输出心跳行（已完成场景数），这些行只用于观察进度。

**什么时候销毁**
- supervisor 退出，PID 命名空间的 1 号进程随之结束，内核向其余成员发出 SIGKILL，挂载命名空间与 tmpfs 随之释放。
- scope 中的进程全部结束后，systemd 移除这个临时 scope。

**异常路径**（全部归结到“1 号进程结束”这一条路径）
- supervisor 设墙钟上限 4,500 秒，到时退出。
- SSH 断开时，supervisor 收到 SIGHUP 或写 stdout 失败，退出。
- supervisor 自身崩溃或被 kill，同样是 1 号进程结束。
- 范围内 OOM 时，内核只在本 scope 内杀进程。如果杀掉的是 worker，supervisor 记录后输出已有的报告再退出；如果杀掉的是 supervisor，按 1 号进程结束处理。
- 任何异常结束都视为**本次运行失败**：本地只保留已收到的部分，不做部分验收；服务器上不留下任何东西。

## 2. 资源上限及其依据

| 约束 | 机制 | 覆盖范围 |
|---|---|---|
| 写域 | Landlock | 命名空间内的全部进程，包括原生代码和子进程 |
| 写入总量 | tmpfs 的 size（256 MiB + 16 MiB）；写满返回 ENOSPC | 同上；而且不落盘 |
| 内存总量 | cgroup v2 `MemoryMax=8G` | scope 内全部进程的合计，tmpfs 的页也计入本 cgroup |
| 交换 | `MemorySwapMax=0` | 本 cgroup 的匿名页和 tmpfs 页都不进入交换空间 |
| 进程数 | `TasksMax=64` | scope 内合计 |
| CPU | `CPUQuota=100%`，线程环境变量都设为 1 | 共享服务器上最多占用 1 个核 |
| 单进程 | 沿用 `RLIMIT_AS=16 GiB`、`RLIMIT_FSIZE=8 MiB` | 每个进程（作为附加约束） |

8G 和 256m 是本方案提出的数值，由用户批准。依据：两侧内存 HDF5 合计上限 1 GiB，失败导入时实测峰值 RSS 约 0.6 GiB；真实比较的峰值还不知道，超过上限时会在 scope 内被 OOM，属于 fail-closed，不会影响其他用户。

**不覆盖、明确列出的残余**：
- 读取（全盘可读）；
- 网络；
- 按 Landlock ABI 版本，对已有文件的元数据操作（chmod、chown、utime）和 ioctl 可能不在写类权限之内；
- 启动 scope 时，systemd 和 journald 会记一条系统日志。

## 3. 验证（全部用合成负载，不读 nuPlan 数据）

每项都通过同一个发起器，在独立的 scope 中运行。任何一项不符合预期，就停下报告，不进入真实运行。

| 编号 | 内容 | 通过判据 |
|---|---|---|
| V0 | 前提条件（只读，加一次空 scope）：`uname -r`；`/sys/kernel/security/lsm` 中有 landlock；用 syscall 取 Landlock ABI 版本；`unprivileged_userns_clone`（如果存在）=1；`max_user_namespaces`>0；`apparmor_restrict_unprivileged_userns`（如果存在）=0；cgroup2 已挂载，且 user@UID.service 的 controllers 含 memory 和 pids；`systemd-run --user --scope true` 成功；`unshare` 的版本；MemTotal、MemAvailable、SwapTotal | 全部满足，且 MemAvailable ≥ 2×MemoryMax |
| V1 | 命名空间与挂载：在 scope 内读取 `/proc/self/mountinfo` 和本 cgroup 的 `memory.max`、`memory.swap.max`、`pids.max` | 两个 tmpfs 的 size 正确，三项 cgroup 值与参数一致 |
| V2 | 写域：在 scope 内分别对一个事先确认不存在的哨兵路径（位于用户自己的 isolation 目录下）尝试：Python 写文件、`/bin/sh -c 'echo x > 路径'`、`mkdir`、`os.link`、`os.rename`、`truncate`；再对 `/tmp` 和 `/dev/shm` 写入 | 前者全部被拒（EACCES 或 EPERM），后者成功；运行结束后，另开一条只读 SSH 确认哨兵路径不存在 |
| V3 | 容量：分别向 `/tmp` 和 `/dev/shm` 持续写入 | 在不超过 size 加 1 页时得到 ENOSPC |
| V4 | 内存总量与交换：为了不在共享服务器上占用大量内存，本项单独用一个 `MemoryMax=512M` 的 scope 来验证同一机制。先向 `/tmp` 写入 200 MiB，确认本 cgroup 的 `memory.current` 相应增加；再起两个子进程，各自分配并触碰 0.6×512M | 至少一个子进程被内核 OOM 杀死，`memory.events` 中 oom_kill 增加；全程 `memory.swap.current`=0 |
| V5 | 进程数：持续起 sleep 进程 | 在合计 ≤64 时 fork 失败 |
| V6 | 孤儿进程：一个孙进程 double-fork 加 setsid 后长时间 sleep；supervisor 正常退出 | 另开只读 SSH 检查：scope 单元不存在，没有任何进程的 cgroup 属于该 scope |
| V7 | 异常结束：(a) supervisor 中途对自己 SIGKILL；(b) 本地在第 20 秒主动断开 SSH | 两种情况都通过 V6 那样的事后检查；本地把这两次记为失败的运行 |
| V8 | 报告取回：worker 写 3 个文件（1 KiB、1 MiB、7.9 MiB） | 本地 3 个文件的 SHA 与汇总都一致；服务器上没有留下任何东西（V6 的检查加上哨兵检查） |

## 4. 真实运行（只有 V0–V8 全部通过才执行，只执行一次）

**worker 改动**（以 v0.50 的 `compare_worker.py` 为底，改动只限以下几处）：
- 去掉 `LedgerClient`、`RuntimeGuard`、`child_policy` 和探针；
- 报告目录改为 `/tmp/reports`，runtime 目录改为 `/tmp/runtime`；TMPDIR、MPLCONFIGDIR、XDG_CACHE_HOME、NUMBA_CACHE_DIR 和 HOME 都指向 `/tmp` 之下；
- 保留 D 的写路径检查和逐场景的形状检查（去掉其中的账本调用），保留 RLIMIT；
- 比较逻辑和结果字段不变。

**结束后**：用另一条只读 SSH 做与 V6 相同的事后检查。

**交付**：`REPORT.md`、`HANDOFF.json` 和 `evidence\`。
- 状态取 `EXACT_MATCH_ALL`、`DIFFERENCES_BRANCH_3` 或 `STOPPED` 之一；
- 写明两个模型各自完成的目标对数、场景数；如果有差异，原样摘录第一处差异；
- 写明耗时、cgroup 记录的内存峰值（`memory.peak`，如果可用）、tmpfs 的最高占用。

结论只写观测到的事实。

## 5. 停止条件

立即停下并报告：
- V0–V8 中任何一项不符；
- 需要磁盘写入；
- 需要放宽上述任何一项限制；
- 真实运行异常结束。

停下后不要修了再跑，也不要续部署。
