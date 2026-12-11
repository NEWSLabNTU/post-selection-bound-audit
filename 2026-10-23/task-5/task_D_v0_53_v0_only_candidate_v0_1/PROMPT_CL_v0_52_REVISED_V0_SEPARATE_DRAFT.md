# CL v0.52 修订草案：V0 单独审批；V1–V8 与真实比较均未获执行许可

状态：本机准备稿。原 PROMPT_CL_v0_52_DRAFT.md 保留不动。本目录不实现 V1–V8 或完整新外壳。
原稿 SHA256：81c71e06531bf8e43da2c8241eae51056a8dec1d618797dff9db8a01fb858356。
本轮只完成修订文档、待审批 V0 采集器及本机语法/参数/解析夹具。

## 0. 目标与不变部分

目标仍是判断场景字典键顺序是否影响两模型数据加载边界的输入。比较核心、151 对场景、两模型各 1463 目标对（共 2926 对、5852 次两侧处理）、batch_size=1 不变；不运行模型 forward、训练或预测。
exact_inputs.py、native_memory.py、pairs.json、两份 read config 保留 v0.50 原字节。该版本的 starting_frame 契约原文另附；本轮不修、不声称实际比较已经可执行。
出现差异的原规则：完成当前场景的两模型取证后停止，进入分支 3，不按一致放行。

## 1. 授权边界及唯一下一步

只申请 V0；批准 V0 不批准 V1–V8，不批准真实比较。V0 结束必须回传结果并停止，不自动衔接后续步骤。
V1–V8 分别需要后续明确许可与实现审阅。真实比较还需独立决定，不因准备稿、V0 或任一负例通过而自动启动。
本轮没有服务器执行权限；REQUEST.md 列出待批的精确 V0 请求。

## 2. 后续外壳设计约束（仅文档，未实现、未验证）

候选总体资源仍为 MemoryMax=8 GiB、MemorySwapMax=0、TasksMax=64（含线程）、CPUQuota=100%，线程环境变量为 1；每进程 RLIMIT_AS=16 GiB、RLIMIT_FSIZE=8 MiB。
私有 tmpfs 候选 /tmp=256 MiB、/dev/shm=16 MiB；tmpfs 内已有包、日志、目录元数据等占用均占此上限，不能把 size 当成测试可额外写入量。
Landlock 最低 ABI=3，必须实际支持 REFER（跨目录 link/rename）与 TRUNCATE。低于最低权能停止，不降级成只限制部分写操作。
启用 Landlock 前关闭不需要的继承 fd；明确保留的只有读包输入、报告输出及必要已审控制 fd，记录 fd 类型/用途。不能依靠 Landlock 撤销此前已打开 fd 的访问。
新写域仅私有 /tmp 与 /dev/shm；不增加共享地图、生产目录、历史隔离产物或账本写域。V0 不挂 tmpfs、不启用规则。

### PID 1、超时与断线

后续 supervisor 在新 PID namespace 中为 PID 1，必须显式安装 TERM、INT、HUP、CHLD 与墙钟到期处理。
等待子进程和输出报告必须有独立有限等待/非阻塞输出路径；即使 wait、stdout 下游或 SSH 输入停滞也能在期限到达时退出，不能只依赖 SSH 默认发送 HUP。
候选真实比较墙钟仍为 4500 秒；其外层 scope 自身也须有已核有限生命周期。具体实现与进程清理仅允许针对本次 scope/namespace，不终止其他用户或历史任务。
断线、自身崩溃、OOM、超时均记本次失败；只保留本机已收到的部分，不能部分验收，也不能自动重试。
若不能证明本次自身短寿命收尾，则标缺并不运行；不能以“PID 1 退出通常会处理”代替实际结束证据。

### 报告回收

输出最终报告前，先结束并 wait/reap 本次 worker 及其余本次成员，确认没有继续写报告的本次进程；不是回收其他用户任务。
仅 supervisor 保持存活，读取已关闭报告文件后发送，发送完成再退出。接收端固定白名单：result.json、checks.json、events.jsonl、native.log；最多 4 个、每个最多 8 MiB、合计最多 32 MiB。
逐文件验证名称、唯一性、声明大小、实际大小和 SHA256；拒绝绝对路径、路径分量、重复名、额外文件、超量和不完整终帧。不得按发送端提供的任意路径落盘。
心跳与最终报告帧分开，不把心跳当完成；异常只留部分并记失败。V0 仅一条有界 JSON stdout 结果，不实施这一四文件协议。

## 3. V0（单独待批，最小前提采集）

只读内核版本、命名空间政策、Landlock VERSION syscall ABI、cgroup2 能力、内存及工具版本。读不到记 UNKNOWN；不存在的可选 sysctl 记 ABSENT，不伪装值为 0 或已启用。
仅一次唯一命名 user scope，实际设置候选 8 GiB/0 swap/64 tasks/100% CPU。轻量标准库子进程读自身 cgroup 路径及 memory.max、memory.swap.max、pids.max、cpu.max；验证前者精确值和 CPU quota/period=1。
在此 scope 内仅做一次空 user/mount/PID namespace 启动及退出，不挂 tmpfs/proc、不施压、不读科研数据、不导入科研库、不写磁盘业务文件。
scope RuntimeMaxSec=30s、TimeoutStopSec=5s，scope 子进程闹钟 15s，空 PID 1 子进程闹钟 3s；采集器 55s 闹钟、总预算 60s。属性不支持或有效值无法核实则停止，不换启动方式。
退出后只查询本次精确 scope 状态。新请求不得复用已有同名单元；拒绝即停，不改 sysctl/AppArmor/systemd、不 sudo、不安装、不请求放权、不自动重试。
V0 不调用后续比较；V0 通过的含义仅为当次前提已观察，不是完整写域、孤儿回收、OOM 或报告协议验收。

## 4. V1–V8（仅保留后续待审规格，不在本轮实现）

| 编号 | 内容与判据 |
|---|---|
| V1 | 读取私有 mountinfo；核两个 tmpfs 的 size，实际 memory.max、memory.swap.max、pids.max、cpu.max；CPU quota/period=1；TasksMax 是线程与进程合计。 |
| V2 | 写域负例必须有合法前提：源文件存在且可读、父目录存在、权限/类型合法；link/rename 使用有效源与不同目录目标，truncate 使用已存在可写文件；在相应无 Landlock 的隔离正控证明操作本来可行。不存在源文件、EXDEV、普通权限失败不能算 Landlock 成功。仅本次合成目录，不能对共享地图或历史文件注入。 |
| V3 | tmpfs 容量使用多个各不超过 8 MiB 的文件，不突破 RLIMIT_FSIZE；先记录已有包/报告/目录占用和实际可用量，再逐块写至 ENOSPC。记录总已用/可用及页与元数据开销，不把某个文件 EFBIG 当总容量限制。分别验证 /tmp 与 /dev/shm。 |
| V4 | 另一个 512 MiB scope，仅标准库，不导入科研库。用多个各不超过 8 MiB 文件，累计目标最多 200 MiB，并将既有占用计入；不把此前 8 GiB scope 的运行或科研库装载放进此项。记录 memory.current、memory.events、memory.swap.current；两个轻量子进程各申请并触碰 0.6×512 MiB，核至少一个实际 OOM、oom_kill增加及swap=0，失败即停。 |
| V5 | 轻量 sleep 负载核 TasksMax=64，统计含线程、supervisor 和现有成员；不额外申请 64 个进程后才判断。 |
| V6 | 本次受控孙进程 double-fork/setsid，核 supervisor 退出后的本次精确 scope 终态；不能用进程名扫描/操作其他任务。 |
| V7 | 本次 supervisor 自身 SIGKILL 和第20秒断线两种失败；验证不依赖默认 HUP，核本次 scope 结束证据；不得在失败后现场补丁重跑。 |
| V8 | 固定报告名/4文件/每8MiB/总32MiB；三个示例大小1KiB、1MiB、7.9MiB；输出前本次其他成员已回收；核所有帧/SHA及本机文件；超额、额外名、重复名、截断须拒绝。 |

## 5. 后续真实运行（另批，未实现）

只有后续明确审批和 V1–V8 证据齐全才可另行决定一次真实比较。去除 C 生产 RuntimeGuard 等的具体改动尚不在本轮实现；不先做一套完整外壳。
保持真实 process_data_chunk、HDF5 fileobj、__getitem__、collate_fn 和精确比较，不能排序模型槽位或替换算法。starting_frame 与 Trainer 到 forward 之前的契约缺项须向主对话交原文，不在本草案默改。

## 6. 残余及停止

“无持久业务产物”不等于“全机无变化”：SSH/systemd/journald/audit等系统日志、进程与cgroup元数据可能变化；文件读取也可能有atime效果。方案不是全机零写承诺。
未约束任意读取和网络；Landlock不同ABI下元数据/ioctl权限也有边界。只读能力查询不能证明这些限制已实施。
V0拒绝、元数据未知、实际scope/namespace失败、资源不符、收尾无法核实均停止并原样报告。不修改系统配置、不放宽、不自动接V1、不部署比较器。

技术出处（仅核文档语义，不是本机/服务器能力证据）：
- https://docs.kernel.org/userspace-api/landlock.html （VERSION、REFER ABI2、TRUNCATE ABI3）
- https://www.freedesktop.org/software/systemd/man/latest/systemd.scope.html （scope RuntimeMaxSec）
- https://www.freedesktop.org/software/systemd/man/latest/systemd.kill.html （本unit的control-group收尾）
- https://www.freedesktop.org/software/systemd/man/latest/systemd-run.html （scope同步启动；不混用--wait）
