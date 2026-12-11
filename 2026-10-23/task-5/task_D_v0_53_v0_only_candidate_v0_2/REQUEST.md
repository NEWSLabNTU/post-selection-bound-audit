# 待单独审批的 V0 v0_2 精确请求（单逻辑CPU亲和性；本轮不执行）

唯一候选 scope：`cl52-v0-42bda41b87864b2bac199ff79276d6ef.scope`。若现场已有同名，停止，不自动换名重试。
模式：V0 only。server_execution_approved=false；V1–V8=false；real_comparison=false；production=false。

## 连接与投递

既有连接边界来自 CL50 deploy_once.py：thsxw@10.4.42.243，BatchMode=yes、StrictHostKeyChecking=yes、HostKeyAlgorithms=ssh-ed25519、ConnectTimeout=15；已登记主机指纹 SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc。
复用操作者既有密钥/known_hosts引用，不读取、复制或嵌入凭据。候选不附私钥、口令、token或SSH自动执行代码。
远端命令固定：
```
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -
```
stdin 为本目录 V0_STDIN.py 的精确字节；它由 prepare_stdin.py 从同一 v0_collect.py 序列化，文件清单绑定全部 SHA。不在服务器创建脚本或目录。
仅本机打印/构造候选的命令（不会连接）：
```
python -B prepare_stdin.py --unit cl52-v0-42bda41b87864b2bac199ff79276d6ef.scope
python -B v0_collect.py --request --unit cl52-v0-42bda41b87864b2bac199ff79276d6ef.scope
```
未来经单独批准才可由既有SSH通道把已核stdin送入上述远端Python；标准输出与错误仅本机新增证据文件。不在本轮打开连接。

## 远端精确顺序

1. 第一项外部命令 nvidia-smi；然后读取允许的系统元数据，不导入科研库。
2. x86_64 上仅 `landlock_create_ruleset(NULL,0,VERSION)` 查询；其他架构不猜 syscall 号，停止。ABI<3拒绝。
3. 读取 /sys/kernel/security/lsm；三项命名空间sysctl；/proc/meminfo；/proc/self/mountinfo；systemd-run和unshare版本；本UID user@UID.service的ControlGroup及cgroup.controllers。UNKNOWN如实输出；必要能力未知即停止。MemAvailable需至少16GiB。cgroup.controllers仅强制要求memory与pids，不要求cpu。
4. 只读查询本次精确scope，确认不存在。轻量父进程仍未导入科研库时，读取自己的/proc/self/task确认恰一任务；从自己的os.sched_getaffinity(0)实际允许集合选最小编号，只对自己os.sched_setaffinity(0,{该CPU})，读回必须恰为同一单元素集合。不得猜CPU0、操作其他进程、独占或预留CPU。元数据与亲和性准备超过15秒不再创建scope。
5. 一次 `systemd-run --user --scope --collect --quiet --unit=<上列唯一名>`，属性精确为：MemoryMax=8589934592、MemorySwapMax=0、TasksMax=64、RuntimeMaxSec=30s、TimeoutStopSec=5s、KillMode=control-group、SendSIGKILL=yes。只运行 `python -B -I -S -c <固定标准库body> <scope名> <选定CPU>`。不设置CPUQuota。
6. body先读回自己的实际CPU掩码，必须为父进程选定的同一CPU；核自身0::cgroup成员以及memory.max=8GiB、memory.swap.max=0、pids.max=64三项实际限制，核本次scope的ControlGroup与寿命/收尾属性。必要项未知/不符即退出，不进入namespace。cpu.max仅只读记录READ/ABSENT/UNKNOWN，不再要求有限值或配额等于1CPU，不据此声称CPU硬配额受控。
7. 一次 `unshare --user --map-root-user --mount --pid --fork <同解释器> -B -I -S -c <固定空PID1> <选定CPU>`。无--mount-proc、无tmpfs挂载。PID1仅安装信号/3秒闹钟、读回亲和性并要求恰为同一CPU，输出PID/UID/namespace链接及实际掩码后退出；无数据处理。scope与父进程分别核返回帧中的所选CPU和scope/namespace实际掩码，任何不符停止。
8. 同步取得退出码；仅再查一次本scope的LoadState/ActiveState/SubState/ControlGroup。不得systemctl stop/kill/reset-failed或操作其他scope。
9. 只发送一条CL52_V0 JSON终帧，单次总stdout上限256KiB，非阻塞发送期限2秒。退出SSH，不连接V1–V8或比较器。

## CPU边界说明

这里是程序可自行更改的单逻辑CPU亲和性，不等价于不可突破的cgroup CPU硬配额；没有CPU总额硬控制承诺。本候选仅检查父进程、scope程序、空namespace程序在所列观察点的实际掩码一致，不证明未来科研库线程/后代永远不会修改亲和性。TasksMax含线程；8GiB内存、swap0、64任务及原时限仍为候选硬限制，是否现场成立仍待单独执行。
沿用CUDA_VISIBLE_DEVICES为空及OMP/MKL/OPENBLAS/NUMEXPR/VECLIB线程1环境；V0无科研worker，后续单worker约定不改变。本轮不增加seccomp或任何新限制机制，不修改系统配置。

## 时限及异常收尾

最外采集器闹钟55秒，总预算60秒；标准命令2秒，nvidia-smi3秒；scope运行上限30秒、停止期5秒；内部body15秒，unshare调用5秒，PID1闹钟3秒。
唯一允许的超时进程控制是采集器对其刚Popen得到的直接子进程句柄结束/有限wait，以及systemd对本次新scope按声明时限的收尾。不会按名字或扫描PID杀进程，不操作历史任务。没有手动scope清理、失败预占关闭或重试。
HUP/TERM/INT/ALRM有显式处理；输出不阻塞无限期。SSH断线后结果取回可能丢失；只记录观察缺口，不据此称scope已消失。
实际服务管理器是否接受这些属性、实际user namespace是否允许、退出终态是否可读，本机未验证。若未来属性拒绝/终态未知则STOPPED，不能把此候选称已经保证现场收尾。极端内核不可中断状态不能由本机静态检查证明可终止，也不申请扩大权限。

## 不包含

不创建业务目录/磁盘文件、不挂tmpfs、不Landlock restrict_self、不写域负例、不压力负载、不安装修改设置、不SDK、不H5、不训练、不生产账本、无凭据内容。无持久业务产物不等于全机无变化；SSH/systemd等系统日志或审计残余可能存在。其余阶段边界沿v0_1草案第6节不变，仅本文CPU方式替换。
本次申请仅V0前提观察，不是完整隔离通过。全部实际Linux字段及结束证据仍待单独批准后取得。
