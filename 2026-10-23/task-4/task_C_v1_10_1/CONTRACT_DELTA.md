# C v1.10.1 — 受控 writer 退出域

仅替换 C 客户端包，不升级 v1.2 ledger，不改 token 例外、预算、runtime cap、index/historical binding。本文件替代 BASE_CONTRACT_V1_10.md 的全 UID cwd/fd 检查描述；其他常规入口参数沿用。D 重绑全部 16 个代码 SHA；runtime 候选仍 logical 67,108,864 B、reservation 67,174,400 B，initial=max。

## 主证明与扫描范围

父以 `start_new_session=True` 启动唯一 worker，在给 stdin 请求前从真实 `/proc/PID/stat` 读取 PID/start-ticks/PPID/SID/PGID；要求 SID=PGID=PID、PPID=父 PID。worker 自报完整身份必须相同。父在 `Popen.communicate()` 实际返回后记录该实例的 wait 机制、退出码和时间。成功退出才进入 fence，不把读取 `/proc` 返回 None 当退出证明。

fence 只读同 UID 进程的 owner/stat 身份，不读无关 argv/cwd/fd、不读名称。精确 worker 身份、同 SID/PGID 或可追溯 live parent chain 的任何成员都拒绝；孤儿若仍在 session 中仍被发现。早于 worker 且不同 SID/PGID 的旧进程可证不是其后代，不访问其 cwd/fd。身份读取权限错误或不稳定仍 fail-closed。未引入 PID/名称白名单，不修改 sd-pam 或任何人的权限。

回执明确 `proof_scope=CONTROLLED_WRITER_DOMAIN_ONLY`、`unrelated_cwd_fd_reads=0`。旧 v1.2 的路径引用扫描仍作为补充工程检查，原行为不变，不能充当主身份退出证明。

## 不逃逸的受控调用边界

C 自有实际代码只有 `recording_lifecycle.run_recording` 一处 Popen；转换 adapter 串行调用 NuPlanScenario/ScenarioNet converter，没有 multiprocessing/daemon/setsid 路径。worker 在 SDK 导入前保留原创建进程审计 hook，并显式阻止 Python os/posix 的 setsid/setpgid/setpgrp/fork/forkpty/posix_spawn/posix_spawnp，以及 `_posixsubprocess.fork_exec`。若 SDK 试用这些入口会失败停止，不是允许创建后假设它不逃逸。父正常创建独立 session 发生在新 worker 安装这些限制之前。

不增加 subreaper。SID/PGID 本身不能捕获已经脱离并重父化的任意 native 子进程；这里不作此普遍安全保证。任意 native 直接 syscall 不由 Python hook/shim 证明覆盖。C 未获得实际安装 SDK 的完整相关源码，**不能标记其 native 无逃逸静态审查已通过**。D/根仍应核对真实 NuPlan scenario/scenario-utils、ScenarioNet nuplan converter 的调用相关源码/完整 SHA，及其中发现的私有/native 子进程入口；若发现无法纳入本边界的实际执行路径，暂停真实转换并报告，不把它忽略。该缺口不阻止下面纯 Python 的两项责任域隔离对照。

## D 的两项真实 Linux 对照（一个命令，零 ledger 调用）

使用已批准的同一解释器、一个新末级目录；写入仅几十字节文件，纳入 D 的测试 fixed-overhead。不要上传/执行 Windows fixture_dispatch/fixture_worker 来冒充真实 SDK。

```text
<同一解释器> -B <本包>/tests/test_process_fence.py --linux-controls --isolation-root <D已有本次隔离根> --output-root <其下新的process-fence末级目录>
```

1. 负例：测试专用 worker（故意不安装生产禁止创建边界）留下一个新建、同 session、持有自己新文件的 descendant。父捕获真实身份并等待 worker 退出；fence 必须拒绝。descendant 6 秒后正常退出；测试最多观察其自然消亡 15 秒，不发信号、不删文件、不碰其他进程。未能观察消亡就报错保留证据，不伪造退出。
2. 正例：新受控 worker 验证 setsid/setpgid/fork/private fork 入口确实拒绝，然后正常退出；真实 fence 应通过。既有无关 sd-pam 的可读身份可被纳入判断，但其 cwd/fd 从未访问；无需再碰不可读路径证明 EACCES。

命令 stdout 给出实际 PID/start-ticks/PPID/SID/PGID、父 wait、拒绝/通过和自然退出结果。D 将 stdout 保存到已计费证据目录。只允许上述新测试进程，生产仍未授权。

本机 Windows 已执行 8 项身份夹具对照和完整本机 RPC/串行合成 worker 回归；Linux 两项真实对照、真实 SDK 151+1 和实际 native 调用检查均由 D 执行，不能用本机 PASS 替代。
