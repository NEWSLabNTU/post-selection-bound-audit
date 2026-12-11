# CL417 合成演练 watcher 单次放行
Tier 2 - GPU 演练标志已消费。只向已验出生身份的影子 watcher 原子发布一行 mx 令牌。
Action: launch site_handoff_consumer_r6_template.py

cl635 active / v4。依据独立观测 C02，watcher 在等待签认，宿主 PID 3729915、出生时钟 591414112、内部 PID 8。批准 C01 使用 C04/C05 按 C03 已验同一实锁、签认、部署及原预算发出一次 release。核对现场行 RELEASE mx cl417-ab-rehearsal-20261125-exit-r6 fccb786c58ec7dde752f64321a4b52866b762f88bdd3846f4e8ff3d2043ccb65 后方可提交。保留实际写入摘要、设备、首批和首次前向、监督退出与独立读回。原有取证和退出操作依已经核定的程序进行。回执缺失只读核查，不重发；正式生产另签。[C01][C02][C03][C04][C05]
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/SIGNOFF_2911_RELEASE.json | cc29287eaf386b26403687a1fe99950c4d74c2df461aa9f241ee31efb263fe4a
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2913_10.4.42.241/stdout.txt | ca33070079cd9047cebaede56f11ee751c489746e770f17ce23ea47942041d09
C03 | sha | GATE_CL417_AB_GPU_HANDOFF_2911.md | d38c91603634f04a965a62097453562f9232594cd3144069fa9b2c2bb9484048
C04 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/freeze_reviewed_handoff_request_r6.py | 9dc0ae91607a65b4010419d4e201b0edbdc8d584911f0d3140d3951c21b31694
C05 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/site_handoff_consumer_r6_template.py | 982163b74bf4263da8930ba229d126133e570869267455d55134dcef4ae42708
```
