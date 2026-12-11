# CL417 实锁 GPU A/B 单次许可
Tier 2 - 运行将使用 241 GPU1，一次标志持久化后不能重试；回执不明保全现场并按同 boot 与出生身份独立读回。
Action: launch site_handoff_consumer_template.py

cl635 active / v4。负责人已经批准统筹按流程推进。独立 #2893 取到真实私有 PID 1、限域挂载、同一作业 cgroup 与设备身份。签发 C01 的 LAB_AB_ONE_ATTEMPT，绑定 C02 实锁及 C03 交接。真实核验为 C04，独立读回临时探针属于另一 SSH cgroup，此值不代表作业身份。身份、部署或期限不符则拒绝。[C01][C02][C03][C04]

执行方以 C07 转换 C03 和 C05 两份绑定，使用 C06 原模板及 C08 通用包装器。准予向冻结的 241 exit-r2 专用根一次交接，随后按需做只读 watcher 身份观测。持久化 attempt_started 标志即消费；回执不明保留原件并先核实，禁止重复 handoff。watcher 出生和 release 行现场确认后，统筹另签该行。只运行已签认参数与合成材料。预算为 2580 秒行动、120 秒退出、共享 GPU1 可用至少 16384 MiB、6 GiB 写入，原 MPS 与属主条件有效。现场证据、首批和退出按既有原计划取证。M_X 生产另行放行，M_Y 无授权。[C01][C02][C03][C04][C05][C06][C07][C08][C09]
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/SIGNOFF_2893_APPROVAL.json | c3784856fa54ae6c4e000f768e46667ad695fc737edf6e51f75ea310a3b9cb23
C02 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/site_lock_CANDIDATE.json | a53bc9932c226e51f82b62445a97d1a5f826f7f4b91d74699a0cf75b78ecf64f
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/SIGNOFF_2893_HANDOFF.json | 9bdc56a7b4a8ba1820d19c4dd3514c6b5097d05bf81bf9cce3a26239bc89a35d
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2893_10.4.42.241/stdout.txt | 9aef63b902a4690bde72d4b218b86929e287407af1db70d40bb8852e2f7620ce
C05 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/SIGNOFF_2893_WATCHER_READ.json | e180d204066ec00ae3051071273fff8a3d6446851c8aee187a28f6ba7e421994
C06 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/site_handoff_consumer_template.py | 32bc948f5e15ef4f880266ae52fd45225ca39d24e738cdbff2fff45a6104a4d6
C07 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/freeze_reviewed_handoff_request.py | a4d358e845af1eaad76d5147a874635699db977ad56272e2aeafd3633105f77f
C08 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C09 | sha | GATE_CL417_JOB_AND_CPU_STATIC_STAGE_R2.md | feddf8cf7641f236fb52c68444503d4181cf0a8f3e1dfa5acfbc2a3b0b901875
```
