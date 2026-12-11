# CL417 R5 活体准备
Tier 2 - 241 共享资源。身份和原件保全，断线按既定程序退出。
Action: run CL417_241_CPU_LIVE_PREP_R5.sh

cl635 active / v4。C01 绑定 R5。按 C06 延续原授权。前台同口径验收通过、前序退出确认后，执行方经 C04 向 241 的新根交接一次 C02，保持专用 SSH，超时 3540 秒；从独立连接执行 C03 只读核验，超时 45 秒。核实宿主物理 GPU1 和私有 ordinal 0 所见同一 BDF/UUID，沿用共享资源门槛、已签素材和参数。将真实 ready、实锁、部署和期限、消费与观察绑定交统筹实时签认。GPU release 与生产另签。旧身份保全。[C01][C02][C03][C04][C05][C06]
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/FROZEN_CL417_SHADOW_ORDINAL_R5.json | ea5e191768776153ce1abf23dc4117b2c01eae6dc149be35ea1664a60ba340dd
C02 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_CPU_LIVE_PREP_R5.sh | 27157982af5cbad9e09abf6bbaf3f45719c411d844dbdc3ed962d398991326d8
C03 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_CPU_LIVE_READBACK_R5.sh | caf611d205a38f138f7439bc5da83cc80b17eb4f5068d0f5313177caa89e2842
C04 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2900_10.4.42.241/stdout.txt | 403471154c36e21f92a5a819eb34998483a8a4b5dc3846e6f0d5ab97edb603e4
C06 | sha | GATE_CL417_NEW_LIVE_CPU_2888.md | 4ecbb8aa127389207a9d8e7f422c5adc1c5aeb0c5ebdffab1dfe92b75380bc86
```
