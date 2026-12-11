# CL417 M_X v3 正式启动验收

Tier 2 - 本次记录绑定实际训练入口和物理卡。
Action: none

## 正式训练

- 241 已安装正式 v5r3 watcher，六个安装摘要和 dry run 均通过。watcher PID 为 3927280，出生 ticks 为 591511026，优先级为 0。正式令牌单独签认并写入。watcher 于 04:08:19 台北时间接收 M_X 的令牌，04:08:34 记录启动脚本成功，随后进入 `launched`。[C01][C02][C03][C04][C05]
- 正式实例为 `cl417-mx-s20261007-v3`，原生 run ID `a93dde243a8a4fddbdc3ff9f5bb9387b`。job 为 PID 4027908、ticks 591541702，训练 entry 为 PID 4028019、ticks 591541730。同一 entry 采用 `CUDA_VISIBLE_DEVICES=1`，宿主 NVML 在 GPU1 上看到该 PID。GPU1 的 BDF 为 `00000000:04:00.0`，UUID 为 `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`。原生 `gpu_bus_checked` 确认逻辑设备 `cuda:0` 对应同一 BDF。[C04][C05][C06]
- 首个前向在 epoch 1、step 0，参数与该 batch 开始时一致。04:15:28 至 04:16:10，原生步数从 3 增至 61。两次观察的 watcher、job、entry、配置和首个前向摘要一致，M_X 无告警，M_Y 仍在等待前序且没有令牌。[C04][C05][C06]

## 影子演练和监控

- R6 自动观察器要求从 `run_record.json` 取 `run_id`，现场 ID 实际见于 `RUN_LINEAGE.jsonl`。用已签 r2 观察器对同一运行补采宿主进程和目标 GPU 证据，离线 46 项全部 MATCH。独立退出确认 436 个登记进程身份均已消失，GPU 无本次遗留。该工程缺口和补证路径均保留在验收记录中。[C07][C08][C09][C10]
- 原 CL574 poll4 在 04:14 仍正常留档，它的 watcher 路径为 `ctl/watch4`。本次正式启动使用 C04 至 C06 的独立 `watch5` 读回验收。[C04][C05][C06][C11][C12]

```claims
C01 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2926_10.4.42.241/stdout.txt | cc21369fc8afdf8b72ff109c481c59f13c320263e49355ce7b1e41b14c658e24
C02 | sha | GATE_CL417_RELEASE_PRODUCTION_MX_2927_R2.md | 463b6973a44a9a571d5f43823a3584164eb71eb4208f092064e0f3f35fc3d39c
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2929_10.4.42.241/stdout.txt | b0f349d2c0dc72d50cfd5d9665f59ae7b3af3b063822708363531c36ca25b321
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2936_10.4.42.241/stdout.txt | 5f77fea7c3c1f1d72a775a269a4da779fb5780d64d5466e73041c5261ddcd1ce
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2937_10.4.42.241/stdout.txt | 54d4887ddb04669faf7f633afb58bd2ecb40f09776a44ed2283fe2cd290a9aca
C06 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/FORMAL_MX_V3_START_VERIFIED.json | a1da9bc77dd902c71fabf93115587588fae30e204a3ce86b94ba62bb7cad6a14
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2919_10.4.42.241/stdout.txt | 9ad935d2f318261e1a360d59a08b2c634c8d4373b36f5a9dee196f851b14f596
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2920_10.4.42.241/stdout.txt | b7092ed90b417e420cd1d2936df351ef9c850c8438123739d27e723ed9a94876
C09 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/R6_INDEPENDENT_OBSERVATION_2920_EVALUATION.json | ed66d4585a7f0d4c127bddaca47e559f150eab4eef558b088e2aad5d68ccde98
C10 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2922_10.4.42.241/stdout.txt | f0e4e988d04210ce70e4757d548bb864bc01162264746c50999faef3eeb76d40
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2935_10.4.42.241/stdout.txt | edfecf1e270676edfd7c16ee92ecb3bbcca72a7545476905250a806fda2540fe
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2935_10.4.42.241/request.txt | c50be80cf03964fcd382e389e1c5291e0742004f9781b278d036596a4ce9295d
```
