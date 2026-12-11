# V0 v0_2 本机准备结果

状态：LOCAL_CANDIDATE_FROZEN_PENDING_SEPARATE_SERVER_APPROVAL。未执行SSH、Linux探测、namespace、SDK、H5或训练；未修改原v0_1或其execution_01。

## 变更边界

仅CPU控制方式更换：不再要求user-manager cpu controller，不设置CPUQuota，不要求cpu.max为有限一CPU配额。cpu.max仅作为只读观察项，ABSENT/UNKNOWN记录不阻断CPU前提。
父进程在创建scope前检查自己的/proc/self/task为1，从自身sched_getaffinity(0)允许集合选最小编号，仅sched_setaffinity(0,{cpu})并读回。scope和空namespace程序分别读回，scope和父进程均核相同CPU；不猜CPU0、不触他人亲和性、不独占CPU。
这是可由程序自行改动的亲和性，不是不可突破的cgroup CPU硬配额。不承诺未来科研库线程/后代不会改动；只观察本次三个程序。
memory/pids、8GiB、swap0、64tasks、55秒采集器/60秒总预算、30秒scope/5秒停止期、内部15秒/namespace5秒/PID1 3秒、信号/输出/异常收尾和阶段边界保持。prepare_stdin.py逐字节未变。
新scope：cl52-v0-42bda41b87864b2bac199ff79276d6ef.scope。现场已有同名即停止，不换名重试。

## 本机测试原始记录

命令：C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -B D:\Codex\2026-10-23\task-5\task_D_v0_53_v0_only_candidate_v0_2\test_local.py
LOCAL_TEST_RAW.json保留工具原始stdout、退出码0。16用例、0失败、0错误，测试运行0.049秒；4个Python文件测试前后SHA一致。
仅AST/compile、构造但不执行stdin/scope/namespace代码、纯参数/输出帧及伪造读取异常。未调用collect/scope_probe、sched_getaffinity/sched_setaffinity、Landlock syscall、systemd-run或unshare；没有本机进程亲和性变更。
覆盖：memory/pids不降、cpu可缺且不限cpu.max；实际允许集合[19,7,11]选择7而非0；错误/空/多CPU掩码及scope/namespace不一致拒绝；自身PID参数0且设置早于scope；新scope命令与原收尾参数；原解析/未知读取/禁止下一阶段。
LOCAL_BUILD_RAW.json是本机序列化/--request输出捕获，不是运行远端候选。

## 交付与剩余未测

REQUEST.md全文为精确候选请求；KEY_FUNCTIONS.md含真实函数原文和行号；FINAL.diff为源/测试/请求精确差异，DERIVED_STDIN.diff为序列化payload差异；生成器未变。
SOURCE_BINDINGS.json核原15项SHA不变及原执行证据manifest未变。FILES.json包含本候选全部交付文件（除自身）。
尚未实测：Linux实际允许CPU/亲和性设置与三处读回、scope属性是否被接受、namespace启动退出及终态。这些需单独服务器批准，本轮不执行。starting_frame/原比较器及V1–V8实现均未触碰。
无额外接口/生命周期/账本/数据定义修改；不作服务器放行或路线裁定。
