# CL417 活体 CPU 准备与独立读回
Tier 2 - witness 守候现场，仅在同一影子根准备本次身份；失去绑定则保全现场并终止继续操作。
Action: run CL417_AB_241_CPU_LIVE_PREP_r4c.sh

cl635 active / v4。按负责人今晚推进到 M_X v3 启动的委托，由统筹专人执行，不向其他线程重复派发发送权。静态落位 #2879 成功，部署与合成前序现场值见 C01，场地工具、设备与目录已于 #2882 定点核实。CPU 工程验收、WALK 及原 A/B 计划继续有效。[C01][C02][C03][C04][C05]

只发送冻结 C06 一次，在同一专用 witness 保持期间另用 C07 读回。C08 上的 241 使用 --script；前者 --timeout 3540，后者 --timeout 45，准备窗 810 秒，原 GPU/退出总预算继续生效。overlay 保留静态包原件，核 C09。启用前核新根实件、已批准素材、同 boot、账户，校验私有只读挂载和生产路径不可见、socket/门锁、最新出生和部署摘要。CPU 准备本身无训练、尝试账或一次许可。若准备已退出，先收原始回执，避免无意义的重复读回。准备或身份不明即停止重发。GPU handoff 由统筹看到有效实锁后再单独签发。生产仍 HOLD。[C01][C03][C06][C07][C08][C09]
```claims
C01 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2879_10.4.42.241/stdout.txt | 79204fb94a85df8b4d060f64809227f243225bec73027cca3f6132dafa5e7009
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2882_10.4.42.241/stdout.txt | b24ae83dbd1604bfa5ed3fdf44b4fdcac00a437d0f87c1d211d73fad0d12772e
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/REPORT_CPU_REPAIR_1_AND_GPU_DECISION_2874.md | fd1204d3f15350ff39716f7180586ecf45435c252f279a03c61835c91e087c78
C04 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/WALK_EVIDENCE_CL417_GPU_AB_AFTER_CPU_EXIT.md | 888b4f35df255c6d235671bc1e418a54ffb9c4b35c083ed42542361906faeec9
C05 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/PLAN_CL417_V3_AB_REHEARSAL_r2.md | c26d53670947a67c8a7ef2fb15890e618777447a933aec21b4ec3fb0be6e1ec6
C06 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/CL417_AB_241_CPU_LIVE_PREP_r4c.sh | d7654a4bf2010da7d74a1c1bf6978d03f012b01db1d2ae3becf23480a571182d
C07 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/CL417_AB_241_CPU_LIVE_READBACK_r4c.sh | 89ad56edd715ffd7afb16725b1e996f55e6b4087cdcdaac5e224f58fca681029
C08 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C09 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/FROZEN_LIVE_SCOPE_REPAIR_R4C.json | fb15838256f7cb7aac734bc47d1b8d21832b8fe16d46b686d286439376e12bbe
```
