# CL417 241 静态落位回执及活体 CPU-only 送签

Tier 1 - 静态部署回执与第 2/2 次修补供复核。候选远端动作须由各自签认授权。
Action: none

**静态落位 #2879 已通过，活体准备 #2884 未通过。** 统筹的只读诊断 #2885 确认私有 PID 1 未就绪，hold 已锁存，尝试账缺席。第 2/2 次修补已用，现场保全。GPU handoff、GPU A/B 和生产维持 HOLD。[C01][C05][C06][C08][C26][C27][C28][C29]

## 静态落位

先按确切路径核研究技能、签认文件、CLAIMS 与 v4。签认 SHA 与收到值一致，回执末行 `RESULT: PASS`，八项原件摘要均匹配。本机索引未见冻结请求摘要，下一 241 日志位置未占用，已存离线记录显示同一冻结输入及包装器通过本地检查。经签认命令发一次，未重发。[C01][C02][C03][C04][C05][C24]

- 观察时点为台北 2026-11-25 02:40:38 至 02:40:51。#2879 的 meta `rc=0`，冻结请求、归档归一字节及 meta 的请求 SHA 一致。第 1 行为 GPU1 设备身份，第 2 行为原始 `CPU_STATIC_STAGE` JSON。stderr 为空。主机 UID 1000090、boot `f109deb2-a488-4e80-afaa-480cf6c65d59`、宿主 pid 视图 `pid:[4026531836]`。[C03][C05][C06][C07][C08]
- 唯一新根为 `/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1`。42 个角色、13,052,405 字节与冻结清单逐件一致，H5 与影子别名设备 2065、inode 37964625，大小 12,311,325，mtime ns 为 1795545644962093842。输出、回执卷均实测可用 4,416,597,975,040 字节。实际外层挂载为 `/home /dev/sdb1 ext4 rw,relatime`。[C06][C08]
- 现场文件 `control/deploy_inputs.json` 以原请求内的 manifest 和实测 mtime 在本地重算，摘要与第 2 行的 `deploy_inputs_sha256` 一致。`records/predecessor_exit.json` 摘要来自同一原始行的 `predecessor_exit_sha256`，冻结脚本在合成 CPU 子进程正常退出且同一 boot 两次检查 PID 目录缺失后才产出。静态回执没有输出该退出文件的原始 JSON，活体回读会重核其原始字节及状态、PID、两个旁件摘要。未另发读取。[C03][C05][C06][C08][C12]

## 第 2/2 次修补与防护

- `start_shared.py` 增加显式 `json` 导入。将兄弟 `shared_common.py` 按原 SHA 从精确字节加载，避免依赖隐式 `sys.path`。桥接 `start_shadow_r3.py` 只更新内层入口 SHA。#2884 把新版本落在 `control/live_r4/`，仅在外层私有 mount namespace 用只读文件 bind 到原角色路径。#2879 的宿主实件保持可复核。候选锁曾规划将 `shadow_pid_integration_r3.role_sha256` 两项绑定 C15、C16，余下角色、部署摘要、14 程序表、watcher 及其 start 表沿用原字节。实际现场锁未生成。[C08][C11][C13][C14][C15][C16][C19][C20][C22][C27][C29]
- 离线隔离子进程用 `-I -B -S`。旧入口复现 `shared_common` 无法导入，提供绑定兄弟模块后复现 watcher 摘要表处的 `NameError: json`。修复后的实际 r3 桥接经 `runpy.run_path` 执行内层入口、读取真实 watcher 摘要表并命中唯一 `attempt_started.json` 写入调用。用例在写入前故意拦截，锁、namespace、磁盘等站点操作数为替身。未改的 watcher 在同样隔离解释器内通过实际按路径导入、桥接类装载并到达首个 `watch_start` 写入前，Linux socket 与 `fcntl` 在 Windows 用测试接缝隔离。[C15][C16][C17][C19][C20][C22]
- 新准备方案通过 `bwrap` 只投影点名系统、运行环境和候选源，并使源、夹具、索引、staged 和新版本角色挂载只读。只读探针在真正 private PID 1 的 user/mnt/net/pid 和 root 视图中按打开 FD 的 mount ID 验证有效挂载、合成 alias、同门锁、限定 broker、cgroup 及点名生产入口 `ENOENT`。隔离 tmpfs 根允许为只读，写入只要求点名控制、回执和输出目录可写。非符号链接系统目录按实际 `lstat` 的属主条件检查。离线用例证实有效 RW 叠层、可见生产替身和不合法 mount ID 被拒，两份请求在原包装器检查及 Git Bash 语法解析通过。实际 241 priv namespace 尚待测。[C11][C12][C17][C18][C21]
- 独立现场 #2882 在台北 02:50:47 至 02:50:48 确认 bwrap、nsenter、unshare、三个 NVIDIA 设备节点及三个源码路径存在，四个系统路径的符号链接符合候选，五个点名生产入口在该宿主快照为 ABSENT。GPU1 的 27,901 MiB 是该时点的空闲快照。#2884 随后证实外层挂载，内层活身份和持卡资格仍未验收。[C09][C10][C13][C27][C29]

## #2884 活体准备及 #2885 只读诊断

- 统筹于台北 02:53:50–02:53:52 执行一次 C11，#2884 的请求摘要与冻结件相同。外层输出 `OUTER_PROJECTION`，证明源、夹具与修补角色为只读，H5 别名仍为设备 2065、inode 37964625，13 个点名路径均为 `ENOENT`。见证发出两次心跳后提前结束。包装器的 `rc=0` 只证明 transport 完整回传，现场活体准备未达到 ready。[C11][C21][C26][C27][C29]
- 台北 02:54:21，统筹的 #2885 读回 `controller.stdout` 原文 `unshare: cannot open /proc/self/uid_map: Read-only file system`，随后记录 Broken pipe。R4C 外层将 `/proc` 只读投影，嵌套 `unshare --user --map-current-user` 写 UID 映射时因此失败。只读复核见 `records/witness_origin.json`，`control/launch_hold.json` 已因 private PID 1 或传输缺失锁存。`controller_ready.json`、`controller_terminal.json`、`transport_lost.json` 与 `attempt_started.json` 均为 ABSENT。没有可供 GPU 批准的活身份或 site lock。[C21][C22][C28][C29]

C12 与 C13 保留原回读契约和 handoff 参数作为历史证据。原验收需在 810 秒窗内拿到 `LIVE_SITE_READY_FOR_GPU_SIGNOFF`、现场挂载证据和活体锁摘要，本次没有该事件。按统筹最新停止决定，关闭修补轮次，现场原样保留。[C12][C13][C26][C27][C28][C29]

## 前提与操作审计

| 角色 | 实件与结论 |
|---|---|
| 前提 | C01–C08 支撑唯一已执行的 #2879、远端 `CPU_STATIC_STAGED` 和两个摘要。C09–C10 是另一执行方的既有只读快照，只支撑现场可用依赖。[C01][C05][C06][C08][C09][C10] |
| 前提 | C11–C22、C25 绑定两份本地候选、两项差异与离线隔离检查。C26–C29 绑定现场 R4C 准备和后续只读诊断。已签作业参数继续依据 C01。 |
| 核对与偏差 | 首轮本机把 Windows 路径字符串与 POSIX 根直接比较，保存首次输出后按 POSIX 路径重建。启动用例的 argv 断言引用错变量名，随后处理 Python 3.9 的 `NameError` 属性和 Windows 无 `fcntl` 的接缝。原始失败与通过的输出均在本交付 records 下。WSL 枚举返回 `WSL_E_ACCESSDENIED`，本地夹具未覆盖实际嵌套 user namespace 的 UID 映射写入。[C08][C17][C18][C25][C29] |
| 工具 | C23 是本次 Codex 审计原样，覆盖会话第 4343 行至第 4603 行前，共 29 条工具输入。一处 `RM` 命中为包装器正则键。第 4363 行是唯一远端发送，另两次提升均为本机 Bash 语法核对。未覆盖的后续操作限本交付记录、摘要和回执。[C23] |
| 终止 | #2884 为统筹执行的活体请求，#2885 为统筹执行的独立只读回查。新私有 PID 1 未就绪，第 2/2 次修补已用，本轮停止。GPU/生产 HOLD。[C26][C27][C28][C29] |

```claims
C01 | sha | GATE_CL417_JOB_AND_CPU_STATIC_STAGE_R2.md | feddf8cf7641f236fb52c68444503d4181cf0a8f3e1dfa5acfbc2a3b0b901875
C02 | sha | CLAIMS_GATE_CL417_JOB_AND_CPU_STATIC_STAGE_R2.txt | 45764e65d4654e00f798b44fb22068c5e24963078566501235764ca260f502d9
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/CL417_AB_GPU_CPU_STATIC_STAGE_241_r2.sh | f2b0f65ec0f794b6fc69f5a95fd49aa3de7f512962bb85511287d2a520a7eca3
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2879_10.4.42.241/meta.json | 7393493fca60d06e46da33cdb5bef08103c08e3e1a3906ab21223c69e69a07e9
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2879_10.4.42.241/stdout.txt | 79204fb94a85df8b4d060f64809227f243225bec73027cca3f6132dafa5e7009
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2879_10.4.42.241/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C08 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/records/static_2879_readback_r4c.json | 2641dad55003016e9139ee894b6af5e78e440c2141d7c6495b3ebb612db6aec9
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2882_10.4.42.241/meta.json | 2621fc8116f9b521c45e03508cad790707867d4c430db6eac729b315ada87108
C10 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2882_10.4.42.241/stdout.txt | b24ae83dbd1604bfa5ed3fdf44b4fdcac00a437d0f87c1d211d73fad0d12772e
C11 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/CL417_AB_241_CPU_LIVE_PREP_r4c.sh | d7654a4bf2010da7d74a1c1bf6978d03f012b01db1d2ae3becf23480a571182d
C12 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/CL417_AB_241_CPU_LIVE_READBACK_r4c.sh | 89ad56edd715ffd7afb16725b1e996f55e6b4087cdcdaac5e224f58fca681029
C13 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/FROZEN_LIVE_SCOPE_REPAIR_R4C.json | fb15838256f7cb7aac734bc47d1b8d21832b8fe16d46b686d286439376e12bbe
C14 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/PREPARE_SCOPE_LIVE_R4C.json | 2e5eda14018c0c65511265a86c11d746af215817d2b33de6098e52acf0045914
C15 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/start_shared.py | 938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0
C16 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/start_shadow_r3.py | 15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d
C17 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/records/launch_chain_r4.jsonl | a6f708b4a13fe2d6e384d973935b1e506d783c6e4e9b6c2828d02fa976169075
C18 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/records/live_requests_offline_r4c.jsonl | 30eaa53f29fb3c01ea7a7ab8bacd2d3e130afb1fa93f255e815f21a698d1e47e
C19 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/start_shared.py.diff | 1d2dd33f8b5149a89f3c4070d3bc37ccfdba7a4f5b3c9b44515f770284d01a44
C20 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/start_shadow_r3.py.diff | 156a1b3b7c53403a96c52cf2f53024110e274f21addcdb44067ea1ab81adc7b6
C21 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/live_cpu_scope_241_r4c.py | 322b57db99c2b2b13ecb07b4fe4d051725fc04c5d1b7953c832b12aa28083517
C22 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/supervise_private_scope.py | 34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b
C23 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/records/audit_codex_static_and_live.jsonl | 33af47959dbb91eea47464e4621053520e0805b64827625f549372c611952a34
C24 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C25 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/records/live_build_posix_r4c.jsonl | aedaac65fe056016d568881c8faa1f938c36d6377ebe3173f6fbef667467fb5d
C26 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2884_10.4.42.241/meta.json | d61099ab8dbe4c6dff9146d5ac2af87fbbe473fafbf5e69a35f3de4d71cc49a9
C27 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2884_10.4.42.241/stdout.txt | 93710d402a54e2187d65a08511c2a0ba528718a9bcb1a4c3bc835324ea310648
C28 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2885_10.4.42.241/meta.json | 2c25bbf546b7043fec3d43616299c3380b986c13d3e12650268f10821666a5f8
C29 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2885_10.4.42.241/stdout.txt | e389cbca6f99268f2fc338bf108d163db9e6ce12709aedf6904ff65876c0a71b
```
