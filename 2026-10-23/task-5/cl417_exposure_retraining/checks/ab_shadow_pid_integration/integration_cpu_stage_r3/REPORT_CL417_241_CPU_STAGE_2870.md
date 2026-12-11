# CL417 241 单次 CPU 落位与现场验收回报

Tier 1 - CPU 专用范围的原始现场回执与后续 GPU 决策附件。
Action: none

**CPU 专用落位已执行一次，现场整体验收 UNKNOWN。** #2870 建成实际私有 PID 1，并已关停收束。客户端在私有 `/proc` 挂载记录断言处退出，现场未形成完整通过的证据。GPU A/B 与生产维持 HOLD。[C01][C03][C04][C05][C09][C10]

## 第 0 步及冻结

先按指定四路径读取 skill、派发、PASS 回执和 v4，派发实 SHA `29d47a13da4cc9bbe9312e50df8f845d18c5ee70ab3aafc19ac787599d3d6b36` 与通知及回执一致。原 #2865、r3 角色表、已核原监督及旧离线记录按实 SHA 重核。未发现阻止依原裁定发送的源文件冲突。CPU 全新兄弟根、原七角色、两个本轮合成程序、准备文件、角色表和 SSH 请求均先绑定。跑前核验器确认实际解码角色逐件匹配、首查顺序沿用 #2865，且单字节破坏触发拒绝。保存两阶段冻结摘要。先前已证的语法、归属和 CPU 断线不重演。[C01][C02][C03][C06][C07][C08][C11][C12][C13][C14][C15]

## 一次实际请求和现场结果

实际调用由批准的通用日志包装器发出一次，台北时间 2026-11-25 02:01:40–02:01:44。实际传输 SHA `2ca2a87ad16630cda18a031f9799ce37a3bcbd3e2ab0bedd0dda3cadb66f25a2`，长度 111,799 字节。原 meta 记远端 rc 2，包装器本机返回 0。外层 stderr 为空，内层 CPU 客户端 stderr 作为结构化事件保存于原 stdout。原请求存档的 CRLF 归一后与实际传输摘要相同。原 request、stdout、stderr、meta 完整保留，未重发。[C04][C05][C07][C09][C10][C11][C15][C16][C17]

```text
python cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/CL417_AB_CPU_STAGE_241.sh --timeout 175
```

| 项目 | 当场实测与证据属性 |
|---|---|
| 身份、目录及盘 | 首查 GPU1、`00000000:04:00.0`、`GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`。再核主机与 UID `1000090`。排他创建 `ab_shadow` 父目录和 `cl417-ab-rehearsal-cpu-r3`，实件逐一 SHA。`findmnt` 直接针对本次 CPU 根为 `/home ext4 rw,relatime`，设备 2065，`statvfs` 可用 4,418,873,098,240 字节。拟用 GPU 根留待实际落位核对应挂载与可用空间。[C04][C05][C08][C10][C11] |
| 出生和 namespace | 宿主 r3 controller `1999547`，unshare wrapper `1999548`，私有 PID 1 为 `1999549`／内层 `1`、出生 `590781461`，SSH witness `1999459`。boot `f109deb2-a488-4e80-afaa-480cf6c65d59`。同轮宿主采样见私有 `pid:[4026533863]`、`mnt:[4026533862]`、`net:[4026533865]` 与宿主各不同，cgroup `0::/user.slice/user-1000090.slice/session-30251.scope`。由私有 init 的宿主元数据与 ready 交叉验证。CPU scope 已退出，字段已过期。[C04][C05][C10] |
| 前段接线与首个失败 | 原执行了 `nsenter --target 1999549 --user --mount --net --pid --preserve-credentials` 经候选固定 Python 运行 `control/cpu_client.py`，完整 argv 在 stdout 第 17 行。客户端 rc 2、stdout 空，stderr 原文为 `ValueError('private proc mount absent')`。从同一客户端字节的语句顺序可定位，前面的限字段 hello、host/inner PID 匹配、客户端与 `/proc/1` 的 namespace 关联，以及 `/proc/self` 的内层 PID 比对已走过。宿主未获授权的 socket peer 无返回值这一断言也先行。它们是到达后续错误位置的推断，本轮没有原样打印客户端 peer 或 mountinfo，未把这些提升为完整现场通过。[C04][C05][C10][C18][C19] |
| 精确阻塞 | `cpu_client.py` 第 33 行同时要求挂载点 `/proc` 只有一条，以及该条解出的文件系统类型开头为 `proc `。现有错误把两个条件共用一个消息，且我在断言前未输出对应的原始行，故仍无法区分哪一条件不满足。该失败停在实际私有 proc 确认，后续客户端 cgroup 对 ready、同锁 inode 的私有端正常进入、CPU 模式拒绝 GPU rows 均未执行。保留现有失败判据和原始材料。后续若另批新 CPU 准备，应先输出该精确挂载点的全部记录和当前实际打开的 `/proc` 所属挂载，再核对应 PID namespace 与功能，现场结果足够时由负责人确定守卫是否需修订。[C01][C04][C05][C10][C18] |
| 原子、停止、退出 | 同一 r3 `publish` 实测单链接 SHA，并拒绝覆盖。按本次原范围做 `request-stop`，rc 0，宿主侧同路径启动锁拒绝测试体，记录 `shadow launch hold latched`。witness rc 0；原 terminal `scope_wrapper_rc=0`、`attempt_handoff=false`、`observer_rc=null`。同一次 SSH 的独立宿主读回中，witness、controller、wrapper、PID 1 四个原出生对应目录各两次不存在，同 boot 及 PID 视角。socket 新连接被拒。没有发第二条 SSH，也没有 CPU client 原 PID 回执；其 `nsenter` 已返回，且所属私有 PID 1 已退出。[C04][C05][C10][C19] |
| 预算和副作用 | 本机冻结阶段为 90 秒准备、远端 150 秒、SSH 包装器 175 秒，均在批准的 900 秒内。现场 runner 用时约 2.09 秒。落位文件合计 81,245 字节，现场列出的运行时常规文件 1,537 字节，另有本轮最终结果文件、目录与锁。冻定的常规文件上限 867,677 字节。除允许建立父目录外，服务器写入都在 CPU 根。未写拟用 GPU 根，未启动 watcher、训练、CUDA 或实际 GPU 尝试。[C01][C04][C05][C08][C10][C11][C19] |

## GPU 负责人审阅材料

已另交合成材料接受稿、含 35 个已绑定文件及两件 provenance 侧车的未签部署清单，以及一次 GPU 启动决策页。清单沿用 r3 最新 observer、watcher 表及 shadow-only job，签认前须补真实现场、六个动态 staged 角色、合成输入接受依据、应用、对应的前序以及 site lock 和独立批准。当前合成材料许可未签。GPU 决策页记录活身份字段、放行者、消费点与回执不明处置。[C06][C20][C21][C22]

## 前提与本轮操作审计

前提为点名原派发、claims、r3 报告、原角色表和 CPU 现场两程序。冻结请求、准备书、角色表与跑前核对见第 0 节。本轮 SSH 原账为 #2870，stdout 第 1–16 行给身份、实件、盘、PID 1 与原子发布，第 17–18 行为首错，第 19–27 行给 stop、收束、原始监督记录和终局。离线复核原日志、原请求及角色，不重放。GPU 整合清单依据两份已指定的角色／材料索引逐件合并。[C01][C02][C03][C04][C05][C06][C08][C09][C10][C11][C13][C14][C15][C16][C17][C20][C23]

本 Codex 会话有一次本机 PowerShell 前置命令的管道语法输入错误，在执行创建与读文件前被解析器拒绝。修正后才写跑前摘要。破坏性命令核查由本机核对器使用原包装器的拒绝表达式完成，绑定发送请求匹配 0。一次服务器调用仅使用上述命令。同一个远端受控停止在原范围内关闭本轮实际 CPU scope，没有清除已留专用目录和记录。未做递归检索、保护资料访问及本轮外的远端操作。未取得私有客户端的实际 mountinfo 和后续断言，详见首个失败，本轮不重新采集。[C01][C09][C10][C13][C14][C15][C23]

```claims
C01 | sha | DISPATCH_CL417_241_CPU_STAGE_ONCE.md | 29d47a13da4cc9bbe9312e50df8f845d18c5ee70ab3aafc19ac787599d3d6b36
C02 | sha | CLAIMS_DISPATCH_CL417_241_CPU_STAGE_ONCE.txt | e72522b9bb35d3cc942e6f52995c15d1c0b31f510d80cae0f830a2667b474849
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/REPORT_CL417_SITE_AND_SUPERVISOR_R3.md | 92ce6336da2dbcbc38dc231f5f8a87b044464d95af320f4decbce28def3a15d6
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2870_10.4.42.241/stdout.txt | b5f69c55f49ac30ba22f95778a98d7fe581662b9b1e743e83d2323d198a03a78
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2870_10.4.42.241/meta.json | b916168d16262848e474ebb3b344a17fb214e179039bf68f45b03d23dcf60a38
C06 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/PACKAGE_ROLES_UNSIGNED_R3.json | 1da7407a921752c5ec84e035a807cc87eebb1009b8cb627b493f8e1151310456
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C08 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/cpu_stage_roles.json | b82f174c490c614fdb3688de3a231259191412b7cf29cf03f23984ed6d21b7f8
C09 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/CL417_AB_CPU_STAGE_241.sh | 2ca2a87ad16630cda18a031f9799ce37a3bcbd3e2ab0bedd0dda3cadb66f25a2
C10 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/records/read_saved_2870.jsonl | ccd14e26ce21ac0d2de90e40246f44eee4d6b5f62a24a1280ec663184d2b4585
C11 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/FROZEN_CPU_STAGE.json | 4cbdf55b423b1039b08c28e61561917ace7b07ef6027145c03382e016f41809b
C12 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/prepare_scope.json | 0c08d2a95155c3c210b453bd90d42f2df8b10f376a548f5933ee774adb6033ee
C13 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/ACCEPTANCE_PLAN_CPU_STAGE.md | ae7ed7621ecf9c1453f1403a28be1e85542b576bf0749feef3a5ee4256f4c07c
C14 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/records/verify_frozen_cpu.jsonl | 13edf51d571d598f53beb4639e6ba2a53469e3eb9672f935ba70ba983f2904d4
C15 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/records/presend.sha256 | f1a4b5032d5993283570a527078e61ed3525dc0320d8ab75c440a5cb8e41568d
C16 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2870_10.4.42.241/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C17 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2870_10.4.42.241/request.txt | cc02cd86e8a9c9eb19f90073bf4990736fc44d45e5dba2d914f4ea6336450a2d
C18 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/cpu_client.py | 71563f1952827cc8fdff6bb758d7170a64e1a66e6e26e834571c36b449c7085e
C19 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/site_runner.py | 6603345e779da38f4e92a3f77a9f5a08b106c35c40f46f9b37ff2a6002f817bc
C20 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/DRAFT_DEPLOYMENT_INVENTORY.json | 34a115c755bf65a50d548e974adaf707708fa580eea6466015ff1bd7e5131cfd
C21 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/DRAFT_SYNTHETIC_ACCEPTANCE.md | 8a566a3585ae28b2506e34092953aa1483481afc960fda38108a480902408a91
C22 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/GPU_RELEASE_DECISION_AFTER_2870.md | b9149689d3d984ec43b842b2d9219f7a9170baf47db07f947b98670d0974691f
C23 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_stage_r3/records/prebuild.sha256 | 8e38e83bcd53b3217abc9ee9eb4a08f3689c6cb87f600cce453762ba52b6826d
```
