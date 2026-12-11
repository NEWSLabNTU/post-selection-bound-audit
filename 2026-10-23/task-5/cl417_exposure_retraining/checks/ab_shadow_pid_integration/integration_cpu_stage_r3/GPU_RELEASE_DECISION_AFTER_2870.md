# CL417 一次 GPU A/B 放行决策

Tier 1 - 本页供负责人决定后续工程验收，不改变 GPU 尝试权限。
Action: none

**决定仍为 HOLD。** #2870 已证明实际 r3 私有 PID 1 可创建，并证明原子发布、关停与已绑定出生退出。客户端在严格的 `/proc` 挂载断言处返回 2，整体 CPU 准备为 UNKNOWN。该次现场结果尚不足以签一次 GPU 放行。[C01][C02][C03][C04]

| 顺序 | 负责人与须闭合项 |
|---|---|
| 1. 完成 CPU 工程实证 | 负责人另审一份有界请求和全新 CPU 兄弟根。先补采断言前的 `/proc` 同挂载点记录、当前有效挂载与 PID 视角的对应，保留原始内容和判断。核清 #2870 触发的是行数条件还是文件系统类型条件，再验证限字段 hello、私有 scope 的启动锁 inode 和 CPU 模式拒绝 GPU rows。关闭同轮原范围进程，不复用 #2870 的已止 namespace。[C01][C02][C03][C04] |
| 2. 合成材料及正式部署前提 | 由研究线负责人或其书面指定代理签独立合成材料依据和正式形状的影子应用。使用 35 个已本地绑定实件及 14 个现行 `code_pins`，补六个动态 staged 文件、前序合成双状态和同 boot 退出证明、部署实 SHA、实际 H5/索引/link/mtime、保护边界与磁盘证据。拟用 GPU 根 `cl417-ab-rehearsal-20261125-exit-r1` 的未占用状态仍须按真实场地确认。[C05][C06][C07][C08] |
| 3. 现场短时绑定与一次授权 | 在新 GPU 根获得本次活 host/boot/UID、pid/mnt/net、cgroup、控制器及 private PID 1 出生、socket、门锁、`controller_ready` 及前序回执。真实 site lock 与独立 `LAB_AB_ONE_ATTEMPT` 批准绑定同一身份、精确脚本和截止；拥有启停权的负责人或书面代理签认完成才提交 scoped handoff。watcher 真实启动后另发本次 release。消费点为原 `start_shared.py` 排他创建并持久化 `records/attempt_started.json`。[C06][C07][C08][C09][C10] |

既定条件为 241 GPU1、BDF `00000000:04:00.0`、UUID `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`，至少 16,384 MiB、原 MPS／属主判断和 `free_enough:A`。前置 900 秒、运行最多 2,580 秒、退出 120 秒，总计不超过 3,600 秒。写入 6 GiB，候选输出盘至少 154,294,967,296 字节可用，回执盘至少 256 MiB。真实 CUDA 对照、首次前向、训练内披露及退出后 NVML 留在另批的一次尝试内。回执或身份不明即 UNKNOWN，保全现场、零重发，待独立读回。生产继续 HOLD。[C01][C02][C05][C08][C10]

```claims
C01 | sha | DISPATCH_CL417_241_CPU_STAGE_ONCE.md | 29d47a13da4cc9bbe9312e50df8f845d18c5ee70ab3aafc19ac787599d3d6b36
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2870_10.4.42.241/stdout.txt | b5f69c55f49ac30ba22f95778a98d7fe581662b9b1e743e83d2323d198a03a78
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/cpu_client.py | 71563f1952827cc8fdff6bb758d7170a64e1a66e6e26e834571c36b449c7085e
C04 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/records/read_saved_2870.jsonl | ccd14e26ce21ac0d2de90e40246f44eee4d6b5f62a24a1280ec663184d2b4585
C05 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/DECISION_ONE_PAGE_CL417_GPU_AB.md | 2cfc34ae70374d1d61f0d10dce9d87f3e6a4116ac761f82bf29a9d882322dad6
C06 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/DRAFT_SYNTHETIC_ACCEPTANCE.md | 8a566a3585ae28b2506e34092953aa1483481afc960fda38108a480902408a91
C07 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/DRAFT_DEPLOYMENT_INVENTORY.json | 34a115c755bf65a50d548e974adaf707708fa580eea6466015ff1bd7e5131cfd
C08 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/REPORT_CL417_SITE_AND_SUPERVISOR_R3.md | 92ce6336da2dbcbc38dc231f5f8a87b044464d95af320f4decbce28def3a15d6
C09 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/start_shared.py | ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310
C10 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/AUTHORIZATION_MATRIX_AND_UNSIGNED_DRAFT_R2.md | e9451dbc6aba64fde1212195f27c2cf2f09101d1b00887979c6df5d7053976e0
```
