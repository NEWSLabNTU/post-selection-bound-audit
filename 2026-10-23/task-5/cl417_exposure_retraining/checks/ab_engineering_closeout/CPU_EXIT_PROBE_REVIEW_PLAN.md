# CL417 241 退出能力的最小 CPU 替身待审计划
Tier 1 - 本地待审材料。测试会仅为本账户建立三层短命替身，实际执行需另行批准。
Action: none

申请的下一动作是仅对 `thsxw@10.4.42.241`、UID 1000090 执行一次无 GPU、无训练的 CPU 退出见证。在独占新目录 `/home/thsxw/cl417_exposure/ab_exit_cpu_closeout` 内放置一份被逐字节核过的探针，无任何正式或 GPU 尝试身份。探针为 `cpu_exit_probe_pending.py`，只读复核入口也为该文件。SHA 经本地语法编译确认后冻结在下方声明。未执行此次行为测试。[C01][C02][C03]

在批准的包装器内先只读查询 GPU 身份、核账户和路径，再用独占目录、空的 CUDA/NVIDIA 可见性、专用临时区及不出网的边界。以原候选解释器 `-I -B -S` 启动探针 `--role controller`。在受审监督机制里使 controller 独立于发起者连接，单次启动。controller 只为本次探针用 `unshare` 创建私有 PID 1、分离 job 和分离 leaf。两者调用 `start_new_session=True`，没有模型、GPU、动态来源安装、共享 cgroup 修改和训练。controller 在专用根写一个本次范围限定的退出请求，PID 1 自愿退出；Linux PID 命名空间清理由独立宿主视角复核。该候选退出方案还需要证明 GPU 观察器能从受审宿主视角关联实际 CUDA PID。[C01][C02][C03]

| 性质 | 冻结正例与观察 | 单项改变或缺件及处置 |
|---|---|---|
| 本次身份 | `host_owned_tree.json` 中同 boot、UID、私有 PID 命名空间、双 PID、身份 argv、PPid、SID、start ticks 归并为三层自己的树。 | 增一个 start tick，拒绝认领该身份，探针有离线式单字段身份反例。 |
| 分离与观察者退出 | job 和 leaf 各有自己的 SID，短命 `observer` 退出后，对同 leaf 的现存指纹仍匹配。另安排在启动回执窗口断开首次 SSH，以第二次只读观察核监督过程与退出。 | 只见 SSH 或观察器退出时，保持 UNKNOWN。需要真正断线复核，探针自己的短观察者不替代断线证据。 |
| 正常受控退出与时限 | 证明自己的 job 在 PID 1 读取精确作用域的退出请求时还活着。PID 1 自愿结束后 wrapper 返回 0，controller 预留不超过 23 秒，PID 1 另有 18 秒本地止限，叶子自己最多等 25 秒。 | 把退出请求的 scope 改为另外路径，预期拒绝，不能算受控退出；持久记录缺失或超时保留首次结果与 UNKNOWN。反例不新开现场树。 |
| 独立结案 | 第二连接用同解释器与同已核字节 `--role verify` 只读对照实际 boot、退出账和宿主已知三 PID。每个必须 gone 或已换成不同指纹，零同身份残留。实际终止过程只覆盖绑定的私有进程树。 | 单改 boot ID 或留存一个同身份进程，禁止结案；无可信匹配时留给负责人，无重发。 |

申请的观察预算是远端 controller 最多 23 秒，另留最多 7 秒读回处置，所有 CPU 写入只在专用根且上限 1 MiB，GPU 尝试耗用为零。最终包装器的前后台接续、精确请求摘要和监督启动方式须随批准冻结。若现有系统不准私有 PID 1、无法独立复查或无法留下可核证据，再请环境维护方提供本账户专属的持久范围、可定向停止接口及外部只读成员视角。先验不存在使用其他账户的理由。[C01][C02][C03]

```claims
C01 | sha | DISPATCH_CL417_SHADOW_ENGINEERING_CLOSEOUT.md | ec7e913c7803bb049d5c4fb015958107356cca72b1efd86db82d22e8d88b3dfa
C02 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/cpu_exit_probe_pending.py | 7d3824dc2c009bc8bd517d7d16516b280fe52faee91d627c9b89b673f8ad616f
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2847_10.4.42.241/stdout.txt | 5dcb9d738a4ecc9e441da544256e30f592e391a798ab6e995154f03e3d66323c
```
