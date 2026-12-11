# CL417 R6 演练 watcher 放行
Tier 2 - 单次影子尝试已消费。只在同一 watcher 出生身份及剩余预算内放行。
Action: launch site_handoff_consumer_r6_template.py

cl635 active / v4。核实 C02 的宿主 PID 3729915、出生时钟 591414112、私有 PID 8 和 waiting_release。准用 C01 经 C04/C05 单次发布 C02 所载完整 release_line，逐字含末尾换行，由绑定模板现场重算并核对。沿用 C03 原预算，自动观察并按既有规程停止及独立读回。回执丢失只读核验；生产另签。首版摘要引用缺口留档。[C01][C02][C03][C04][C05]
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/SIGNOFF_2911_RELEASE.json | cc29287eaf386b26403687a1fe99950c4d74c2df461aa9f241ee31efb263fe4a
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2913_10.4.42.241/stdout.txt | ca33070079cd9047cebaede56f11ee751c489746e770f17ce23ea47942041d09
C03 | sha | GATE_CL417_AB_GPU_HANDOFF_2911.md | d38c91603634f04a965a62097453562f9232594cd3144069fa9b2c2bb9484048
C04 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/freeze_reviewed_handoff_request_r6.py | 9dc0ae91607a65b4010419d4e201b0edbdc8d584911f0d3140d3951c21b31694
C05 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/site_handoff_consumer_r6_template.py | 982163b74bf4263da8930ba229d126133e570869267455d55134dcef4ae42708
```
