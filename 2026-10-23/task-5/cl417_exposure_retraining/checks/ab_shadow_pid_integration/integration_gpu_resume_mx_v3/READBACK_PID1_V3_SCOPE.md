# CL417 同一 R2 活体的 PID 1 cgroup 独立回读

Tier 1 - 对已启动 R2 的进程和点名文件作只读复核。[C01][C04]
Action: run CL417_241_CPU_LIVE_READBACK_R2_PID1_v3.sh

#2891 的独立 SSH 探针在比较自己的 cgroup 与原 SSH 私有 PID 1 的 ready 时失败。统筹授权固定后对同一 R2 活体只读复核一次。原 witness 不重启。命令和精确脚本见声明项。[C01][C02][C03][C04][C05]

要求真实 PID 1 的 /proc/1/cgroup、宿主按该 PID 的实测 cgroup 和 ready 三方一致，boot、出生 ticks 和 pid/mnt/net 视图也须匹配。探针 cgroup 单列，只与 broker hello 的该探针 peer 对比。命名空间内通过 stdin 运行固定只读探针，原落位训练代码保持既有字节。复用原包装器，超时 45 秒，结果不明零重发。[C01][C02][C03][C04][C05]

```claims
C01 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2891_10.4.42.241/stdout.txt | 752d4dc75baeb9de191aa049a2157576317fb17f51a4d369027663ce837dd772
C02 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_CPU_LIVE_READBACK_R2_PID1_v3.sh | be87d12f9e201c1c805acb409b69079bf0cecdac21022e11582dd5ec9814570b
C03 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | sha | GATE_CL417_NEW_LIVE_CPU_2888.md | 4ecbb8aa127389207a9d8e7f422c5adc1c5aeb0c5ebdffab1dfe92b75380bc86
C05 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/readback_pid1_child_v3.py | 99c23bfd2ab81317554d246b8724a5c211265b4bc322854be95aaafa3f37b1b1
```
