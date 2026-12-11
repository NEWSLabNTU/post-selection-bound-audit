# CL417 R6 CPU 验收和 GPU 观察绑定

Tier 2 - 241 共享资源。
Action: none

## 现场结果

- F5 #2903 和 F6 #2906 均返回远端 `rc=0`。F6 的 PID 1、命名空间包装进程、监督器和见证进程各连续两次读回 `ABSENT`。F6 落位摘要见 C03 的 `deploy_inputs_sha256`。R6 是另一个独占新根，落位与实锁由 C06 和 C07 各自生成与核读。[C01][C02][C03][C06][C07]
- 241 宿主首查返回物理 GPU1，BDF `00000000:04:00.0`，UUID `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`。隔离内全卡枚举与按 UUID 查验各返回唯一相同 BDF/UUID，ordinal 均为 `0`。NSS 验收读取到 `thsxw`、UID `1000090`、组 `users`。源代码和夹具继续按只读视图核验。[C02][C03]
- R2 独立读回 #2905 在 03:39 两次观察到三个原进程身份，且 `attempt_started.json`、终态、hold 和退出记录均缺失。该回执表明 R2 当时仍存活，未消费 GPU 尝试。R2 保持原样留证，待独立退出确认后才执行已签的新身份准备。[C04]

## 观察链

- R6 相对 R5 的路由差异限于自动观察入口、捕获和验收三份程序。已从 R6 角色表核对 `host_evidence.py` 所钉观察器 SHA，两份路径的取证由实际 mount namespace 匹配现场签认。自动观察在投影视图匹配 ordinal `0`，相同 entry 的宿主 NVML PID/UUID 行和原生 `gpu_bus_checked` 事件仍须匹配。独立宿主观察按物理索引 `1` 读取真实 NVML。生产随后须在其实际宿主启动门禁验证索引 `1` 与 BDF/UUID，并以该正式 entry 发出的 `gpu_bus_checked` 验证逻辑设备。影子证据的范围是已绑定的隔离执行路径。[C05][C08]
- 512 条合成成员、H5、首个前向及停止程序沿用原件。离线逐件比较覆盖程序和负载差异，允许的负载变化是影子 ordinal 与同一物理 UUID，训练口径沿用原签认。GPU handoff 和 release 仍需分别绑定实际 R6 现场状态。R6 消费端在合成锁上已覆盖独占写入、重复保护、watcher release、观察和独立读回。[C05][C08][C09][C10][C11]

```claims
C01 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2903_10.4.42.241/stdout.txt | 73338a6019caf988a97697b0de623a09eca4392b93b1214bd1934a67e4ec7cb9
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2906_10.4.42.241/meta.json | 0767fbf3b2185e72839cfe0d52c923db40c6b58aaa63e3c5afe27d00381a7f35
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2906_10.4.42.241/stdout.txt | 6446e410d2c5f9337c7f66d37e4087834eb4bd1d8245d9d314b2ac0970645d68
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2905_10.4.42.241/stdout.txt | 233f4d25d7081ca942bc9f3227bc80cc911c3ee201dea7282b0991eb5a25917c
C05 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/FROZEN_CL417_SHADOW_ORDINAL_R6.json | 8a1670defd62ef96bc7fa58657ce3a7de361cd838620e6dc0297755c436dc81b
C06 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_CPU_LIVE_PREP_R6.sh | d3232b4bee3d3b692ee4ba18cecde7a62803192390319f7a615997e0e7be71d6
C07 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_CPU_LIVE_READBACK_R6.sh | 144babe965dc95bfb4dede3a335aa91ba440bbcfd9b38f042bdf0809de9ed9e3
C08 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/verify_shadow_observation_r6.py | cfac2cf4b4188e6a5d8ddc9f70caf5f7ffce8af042f0860c9b67e093cdf34ed3
C09 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/site_handoff_consumer_r6_template.py | 982163b74bf4263da8930ba229d126133e570869267455d55134dcef4ae42708
C10 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/freeze_reviewed_handoff_request_r6.py | 9dc0ae91607a65b4010419d4e201b0edbdc8d584911f0d3140d3951c21b31694
C11 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/verify_handoff_synthetic_r6.py | 5a90a439209357054e16ec774534a544d0f2227c2ff1b45cabb5af7a225b70f0
```
