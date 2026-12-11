# CL417 241 CPU 第 1/2 次补测与 GPU 放行决策

Tier 1 - 误判会导致错误关闭隔离工程项，可从冻结请求和原始 SSH 回执复核。
Action: none

**CPU 工程项结案。** 241 的 #2874 为 PASS，远端返回 0，同一宿主视角确认五个绑定进程均已退出。#2870 仍为 UNKNOWN。第 2 次机会未使用。GPU A/B 和生产均为 HOLD。[C01][C08][C09][C11][C12][C13]

## 第 0 步与现场验收

1. **派发与验收。** 按确切路径核对派发 SHA、回执摘要和末行 `RESULT: PASS`，8 个声明的实件 SHA 全部匹配。#2870 的原始证据与派发的隔离待证判断相符。跑前固定验收计划、合成客户端和 runner 等输入，再固定实际请求。20 项本机核对通过，覆盖单行和叠加挂载、ID 缺失或无法唯一匹配、类型与挂载点不符、实际客户端输出交实际 runner 处置及保留失败和超时前已证出生身份。作用范围是测量客户端、runner 和打包，七个既有监督与身份角色逐字节复用，另绑定本次准备范围。计划、原始本机输出、冻结件与两份差异见附件。[C01][C02][C03][C04][C05][C06][C07][C12][C21][C22]
2. **单次执行。** 在 T5 由通用日志包装器向 `10.4.42.241` 发送 `CL417_AB_CPU_REPAIR_1_241.sh` 一次，参数为 `--timeout 175`，准备和远端界限分别为 90 秒、150 秒。2026-11-25 02:15:18 至 02:15:22（台北），原始 `meta.json` 绑定冻结请求的逐字节 SHA，`rc=0`，SSH 顶层 stderr 为空。stdout 第 1 行先查 GPU1 BDF/UUID，第 2 行证明 CPU 专用新根 `/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-cpu-fix1` 排他新建，第 3–12 行的 10 个角色 SHA 与冻结角色表逐个相同，第 13 行实测 `/home` ext4、UID 1000090、可用 4,417,133,940,736 字节。归档的 `request.txt` 是 CRLF 文本副本，发送字节以 meta 中的 SHA 与本地原件为准。[C06][C07][C08][C09][C10][C11]
3. **有效私有挂载。** stdout 第 17 行保存客户端原始 stdout 和诊断 stderr，第 18–35 行保留逐项解析结果。目录 FD 的 fdinfo 实测 `pos=0`、`flags=02700000`、`mnt_id=5195`、`ino=1`。以下是该视角的两条原始候选行。[C09][C11]

   ```text
   5043 2563 0:23 / /proc rw,nosuid,nodev,noexec,relatime - proc proc rw
   5195 5043 0:66 / /proc rw,nosuid,nodev,noexec,relatime - proc proc rw
   ```

   ID 存在、唯一命中、挂载点为 `/proc`、有效类型为 `proc`，四项均真。分别代入旧判据，`row_count == 1` 为假，首候选行类型为 `proc` 为真，旧合取式在行数处短路。#2870 缺当时的原始操作数，原次触发原因仍待证。[C09][C11][C12]
4. **身份、范围与退出。** 私有客户端 `/proc/self → 2`，宿主出生 `2412796/590863317`。客户端、PID 1 和 ready 的 PID、mount、net namespace 相同且均与宿主不同，cgroup 同为 `0::/user.slice/user-1000090.slice/session-30283.scope`。hello 限定字段，宿主同 UID peer 被拒，CPU 模式拒绝 GPU rows 后同一 broker hello 仍成功。原子发布拒绝第二次写入，跨视角门锁设备及 inode 为 `2065:37768024`。stdout 第 14–42 行保存前述事实及锁存关停。第 43–44 行在同一连接中独立从宿主视角读回，boot `f109deb2-a488-4e80-afaa-480cf6c65d59` 下两次观察均无对应 PID 目录，五个原生出生如下，broker socket 拒接。第 45–47 行给出原始 scope 日志和最终 PASS。监督终局 `attempt_handoff=false`、observer 为 null。现场准备阶段 1.234 秒，落位常规文件 90,201 字节，七个计量运行件合计 1,451 字节。此次 GPU 查询限首查设备身份，未运行 CUDA、未落位 GPU 根、未消费 GPU 尝试。[C06][C08][C09][C11]

| 已确认退出的角色 | 宿主 PID / start ticks |
|---|---|
| witness | 2411369 / 590863256 |
| controller | 2411702 / 590863272 |
| namespace wrapper | 2411808 / 590863276 |
| private PID 1 | 2411820 / 590863277 |
| CPU client | 2412796 / 590863317 |

## 最短 GPU 放行顺序

| 顺序 | 责任人及须绑定的实件 |
|---|---|
| 1. 签合成材料和正式作业决策 | 研究负责人或书面代理签独立合成材料依据及正式形状影子应用，确定模型配置、种子、停止方式、预算和共享卡策略。复用 35 个已绑定的部署角色、14 个代码 SHA 及原未签素材稿。已本地产出 512 条纯合成成员清单（91,648 字节），两份索引及冻结顺序一致，供输入与 staged 目录使用同一字节。另交应用、roots、job、payload 和部署输入的可审字段。六个动态 staged 文件中成员清单已定，另五个依赖签认、应用决策或现场值。[C13][C14][C15][C16][C17][C18] |
| 2. 单批批准 GPU 根的 CPU-only 准备 | 由有启停权的负责人或书面代理批准后，现场执行方先核新 GPU 根 `/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1` 未占用。绑定实际部署 SHA、r3 监督与启动角色、H5/索引/链接目标/mtime、保护边界、实际容量以及合成前序双状态和同 boot 退出回执。在 900 秒准备窗内取得当前 UID、boot、pid/mnt/net、cgroup、控制器/PID 1/peer 出生、socket、门锁和 `controller_ready`，冻结真实 site lock。#2874 的 CPU 现场身份已退出，GPU 根需取得其本次活值。[C09][C13][C14][C17] |
| 3. 单独批准一次 GPU handoff | 有启停权的负责人或书面代理签 `LAB_AB_ONE_ATTEMPT`，绑定该锁、实例、精确入口和期限；执行方按现有入口提交 scoped handoff，watcher 实际启动后另发该次 release。消费点为 `start_shared.py` 排他创建并持久化 `records/attempt_started.json`。真实 CUDA PID/UUID、首次前向及退出 NVML 归本次另批演练。身份或回执不明则 UNKNOWN，保全现场，零重发。[C13][C17][C20] |

保留既定门槛。241 GPU1 BDF `00000000:04:00.0`、UUID `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`、至少 16,384 MiB，沿用原 MPS／属主检查与 `free_enough:A`。准备、运行、退出限 900/2,580/120 秒，总计不超过 3,600 秒。写入上限 6 GiB，候选输出盘至少 154,294,967,296 字节，回执盘至少 256 MiB。待现场复证空闲、实际 GPU 根和新身份，待负责人批准范围见上表。[C09][C13][C17]

## 前提文件、记录和命令扫描

| 类别 | 记录及支撑的结论 |
|---|---|
| 前提 | C01–C07 及 C21–C22 支撑第 1–2 条。包内 `records/prebuild.sha256`、`records/presend.sha256` 固定本地派生件，`cpu_stage_roles.json` 给出十个角色及字节数，`prepare_scope.json` 给出本次 CPU 根与限额。 |
| 前提 | C08–C11 支撑第 2–4 条。原始 stdout 第 1–47 行及空的 stderr 对应 02:15:18–02:15:22 台北。C11 用实际保存的流重新解析，未发送第二次 SSH。[C08][C09][C10][C11] |
| 背景 | C12 保存本次之前的 UNKNOWN，C13 保存既定 GPU 门槛和场地流程。 |
| 前提 | C14–C18、C20 支撑 GPU 放行顺序。GPU 真实部署、签认文件和现场证据在本轮范围之外，表中按取得时点列明。 |
| 工具 | 用户指定的本机 `research-core`、v4、通用 SSH 包装器、验收检查及保存回执核对器。本轮精确文件和命令底单、破坏性命令扫描原样见 C19。 |

扫描读取本会话 Codex rollout 第 3714 行至第 3924 行前的工具调用输入，共 28 条。唯一命中为第 3769 行本地验收脚本里的正则字典键 `RM`，无删除执行。第 3802 行为唯一现场请求。嵌入程序、变量路径及扫描之后的本地收尾由上述冻结请求、原始回执、显式文件映射和门禁回执补证。研究流程路由给出的 `delivery-gate-procedure` 独立本机 SKILL.md 未在标准精确路径找到，本件按已核的 `research-core` 与 v4 交付。GPU 及生产授权件保持待签。[C03][C06][C08][C09][C19]

```claims
C01 | sha | DISPATCH_CL417_CPU_REPAIR_1_OF_2.md | 3a8fedbce44f39d8bb302de8dd686bd5c306e218fcc93c92c54602d31f8c6eab
C02 | sha | CLAIMS_DISPATCH_CL417_CPU_REPAIR_1_OF_2.txt | 9314dba0bca31094a4157c1ab8222eb5288d8b32c677c5b777256f3809e5b06a
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/ACCEPTANCE_PLAN_CPU_REPAIR_1.md | b5813b710c6bfa635810260a1b62df1cfee206a6196d9e3d2295c6cd895d09fe
C05 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/records/verify_repair_request.jsonl | 81dbc6e2f30a535271711ee5b90eab19b1e388471992194819963ee247d02af3
C06 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/FROZEN_CPU_REPAIR_1.json | 6bdb27e470476c0eaf61ceb55bc9be82918f7fd9d52319d7e8bdb858be55bc69
C07 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/CL417_AB_CPU_REPAIR_1_241.sh | e2bcf54f76dee1ea713ef3b1fc0d7e76fd4a4599ae414dfe555dc669ad3b24eb
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2874_10.4.42.241/meta.json | b2fd8460ab5c270322c5ae21921a593ed6df97e0d55c50d66b7ff8c5ef720c88
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2874_10.4.42.241/stdout.txt | 9a963080e91e5863e1e376b61fb8e89f9df6acb06519f12acc621d799ed6c502
C10 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2874_10.4.42.241/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C11 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/records/read_saved_2874.jsonl | a689403ad07fbb9b76088d889eab9d40be88dea1526b81c22719d958d7ccd51f
C12 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/REPORT_CL417_241_CPU_STAGE_2870.md | 1a8e056270efc5fa4160dc3767776b613ac48fa1cce8db4485d88c6786bc2fda
C13 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/GPU_RELEASE_DECISION_AFTER_2870.md | b9149689d3d984ec43b842b2d9219f7a9170baf47db07f947b98670d0974691f
C14 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/DRAFT_DEPLOYMENT_INVENTORY.json | 34a115c755bf65a50d548e974adaf707708fa580eea6466015ff1bd7e5131cfd
C15 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/DRAFT_SYNTHETIC_ACCEPTANCE.md | 8a566a3585ae28b2506e34092953aa1483481afc960fda38108a480902408a91
C16 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/frozen_h_manifest.jsonl | fd5e630eaf7190d4296c9f8ca4822111422f7a61555945d6a39612a71a35088a
C17 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/DRAFT_GPU_DYNAMIC_BINDINGS.json | 97d9bc58d26b3aadf21d0b55a41746c3727660b164a358217c7f06d945d32260
C18 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/records/gpu_dynamic_build.json | c0a8ec40be7eb467f2352b1a6a0b556d3addc88f246dfb8a17dc57ea11299fa5
C19 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/records/codex_session_audit.jsonl | 38ae0da775e278534d1627b133fc9a0cc6a92118bd4d3883d60596b5db12e276
C20 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/start_shared.py | ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310
C21 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/cpu_client.py.diff | 3cd3ef50ad08c909581c580dac4e40645a5b1a8f655eb1d90804cb22b7d03feb
C22 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/site_runner.py.diff | a4d9f9756d80352f4c88399c9698d002694e6838573067b75675ac90ccee32f7
```
