# CL417 GPU 演练新身份活体 CPU 准备签认
Tier 2 - 专用 SSH 维持有界现场身份，失去身份或准备期限后锁存并退出。
Action: run CL417_241_CPU_LIVE_PREP_R2_v2.sh

cl635 active / v4。#2888 实测经相同隔离入口得到真实私有 PID 1、UID 映射与只读训练源，宿主读回退出。签认 C02 所列新影子身份及程序和作业参数相应路径绑定。经 C05 向 241 执行 C03 一次，专用 witness 保持，--timeout 3540。取得准备状态后用独立连接运行 C04，--timeout 45。使用原共享卡门、修正的准备入口及此前签认的合成材料；原现场不动。执行方持本次发送权。提交活体回执原件（ready、site lock、到期时钟、部署及前序摘要），同步用真实待签锁生成消费请求实件及其 SHA 供统筹审签。GPU 尝试、watcher release、生产启动仍另行办理。证据不明保全现场，无自动重发。[C01][C02][C03][C04][C05][C06]
```claims
C01 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2888_10.4.42.241/stdout.txt | 6fe7771a9742cc3c8acfe25a12eff2c3f10894d0648e46aef46da13edcc2f70f
C02 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/FROZEN_CL417_RESUME_CPU_REQUESTS_v2.json | a2083e591a07c332a7f911826ed9cf4c9eee2a5294ac7e1a0c0a22a016a5db4c
C03 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_CPU_LIVE_PREP_R2_v2.sh | 82da3b952d7b87acd740f327468cb4f6597fe3e7d5c2e9141cb9089b8f75f671
C04 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_CPU_LIVE_READBACK_R2_v2.sh | dae0786432ac1e653bbeda28277cca2ba6556cf3d8aa63fc80a564a084a28215
C05 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C06 | sha | GATE_CL417_JOB_AND_CPU_STATIC_STAGE_R2.md | feddf8cf7641f236fb52c68444503d4181cf0a8f3e1dfa5acfbc2a3b0b901875
```
