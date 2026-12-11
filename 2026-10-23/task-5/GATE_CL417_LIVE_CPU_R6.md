# CL417 R6 现场准备签认
Tier 2 - 共享现场专用新根，异常锁存并保全。
Action: run CL417_241_CPU_LIVE_PREP_R6.sh

cl635 active / v4。签认 C01 观察器绑定修订，承接 C05。依据 C06 前台结果，确认 R2 已退出及 R6 绑定自检通过后，经 C04 发送 C02 一次，超时 3540 秒。独立连接执行 C03，只读核验超时 45 秒。R2 未消费且无训练入口，准用其既有受控停止机制结束已失效的 R2 监督等待并独立确认退出。原文件保留。回传 R6 的真实锁、部署、候选审批绑定及剩余时间，单次演练与生产另签。[C01][C02][C03][C04][C05][C06][C07]
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/FROZEN_CL417_SHADOW_ORDINAL_R6.json | 8a1670defd62ef96bc7fa58657ce3a7de361cd838620e6dc0297755c436dc81b
C02 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_CPU_LIVE_PREP_R6.sh | d3232b4bee3d3b692ee4ba18cecde7a62803192390319f7a615997e0e7be71d6
C03 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_CPU_LIVE_READBACK_R6.sh | 144babe965dc95bfb4dede3a335aa91ba440bbcfd9b38f042bdf0809de9ed9e3
C04 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C05 | sha | GATE_CL417_LIVE_CPU_R5.md | 82c9a47729406da75792c0a1985b4aa67afa8e9122bef7b09b1894453c4ea906
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2903_10.4.42.241/stdout.txt | 73338a6019caf988a97697b0de623a09eca4392b93b1214bd1934a67e4ec7cb9
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2905_10.4.42.241/stdout.txt | 233f4d25d7081ca942bc9f3227bc80cc911c3ee201dea7282b0991eb5a25917c
```
