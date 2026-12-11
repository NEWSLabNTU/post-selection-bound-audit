# CL417 单次现场只读与外层监督 r3 回报

Tier 1 - 现场与本地监督证据供落位审核，GPU 尝试为零。
Action: none

**241 单次定点只读通过。外层监督入口已完成本地接线，9 项新增离线断言匹配。** 活体 namespace 和受限 socket 尚待 CPU-only 落位复核。GPU A/B 与生产维持 HOLD。[C01][C03][C08][C09][C11][C12][C16]

## 第 0 步

先读点名 skill、原派发、回执与 v4，再核许可补充及回执，两份派发摘要与通知一致且末行为 `RESULT: PASS`。最初只读脚本以 `python3` 开始，旧 CPU 专用包装器只能发旧请求。依已核补充，使用新绑定的外层脚本和通用包装器，首条外部查询变为单独核 GPU 身份，原 C01 逐字节保持。发送前确认本轮未发，冻结本地核对器以外层、内层和语法输入的 SHA 复核，单字节破坏被拒。原 CPU 退出与 r2 消费端结案沿用。[C01][C02][C03][C04][C05][C06][C07][C10][C14][C18][C19][C20]

## 1. 241 单次只读结果

补充指定的包装器仅调用一次，日志 **#2865**，台北时间 2026-11-25 01:40:25–01:40:26，`meta.json` 记录 `rc=0` 和已批准的外层摘要。stdout/stderr 摘要与 meta 一致，stderr 为空。本机 `request.txt` 的 CRLF 归一后与发送字节一致。现场返回按已核真实位置解释。[C03][C05][C07][C08][C09][C15][C21]

| 直接观测 | 结果及边界 |
|---|---|
| 目标身份 | GPU1、BDF `00000000:04:00.0`、UUID `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`。外层主机与账户检查后才执行内层。[C05][C08][C09] |
| 路径与空间 | 从 `/` 到 `/home/thsxw/cl417_exposure` 均已验为目录。第一个缺失路径为 `/home/thsxw/cl417_exposure/ab_shadow`，因此拟议下级根未落位。`statvfs` 在现存祖先 `/home/thsxw/cl417_exposure` 读得可用 `4422961917952` 字节，设备 `2065`。`findmnt -T /home/thsxw` 得 `/home ext4 rw,relatime`。两组读数各对应自己的查询路径。[C08][C09][C15] |
| SSH 自身视图 | UID `1000090`，uid_map `0 0 4294967295`，self PID namespace `pid:[4026531836]`，SID `1084912`，cgroup `0::/user.slice/user-1000090.slice/session-30203.scope`。这些是本次 SSH 值。真实隔离、受限 socket、控制组关联及目标挂载在实际落位后核验。[C08][C09][C15] |
| Bash | 服务器仅对绑定摘要的原 `start_241.sh` 做语法解析，输出 `start_241 syntax passed`。r3 沿用该原样启动角色。[C06][C09][C12][C14][C19] |

## 2. 实际接线与验收

监督入口 `supervise_private_scope.py` SHA `34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b`。`start_shadow_r3.py` 为私有侧前置入口，经准备回执、精确角色、namespace、前序、既有批准及活宿主身份检查后才进入原 `start_shared.py`。19 个角色的尺寸、SHA 和落位名见未签角色表。本轮生成了两个相对 r2 的差异，并复核余下已绑定角色的实字节。[C11][C12][C16][C17][C22][C23][C24][C25][C26]

- **监督与退出。** 独立前台 SSH witness 保留 stdout `EPIPE` 见证。脱离该会话的宿主 controller 以已实测的私有 PID 1 方式容纳 watcher、job、entry 与 workers，后续凭真实准备摘要与分立批准才能发一帧启动。宿主与 PID 1 各在同一互锁内确认身份和无 hold。原 Bash 和影子 job 的两个实际 spawn 点共用此锁。断线或停止原子锁存 hold，已入临界区的动作线性化在锁存前，此后排队的动作拒绝。入口还核失联记录。已有运行优先按已绑定身份和原停止格式在检查点边界退出，到限则通过专属管道关闭本私有 PID 1，整个 scope 随其退出。没有对 NVML PID 的信号分支。[C01][C10][C11][C16][C22][C23][C26]
- **限字段宿主数据。** 只有外层宿主 broker 使用宿主 proc。目录内 0600 的 Unix socket 以 `SO_PEERCRED` 和当前私有 PID 1／客户端出生绑定约束 peer。按真实目标卡表独立筛掉未列 PID，调用方取回的是按需字段，同一私有 scope 才有内层身份与 cgroup。外部只保留归属所需字段，无 `argv` 或环境回传。训练侧无宿主 proc 映射，且将旧广读路径从继承模块中移除，五个归属消费方法保持 AST 相同。[C11][C12][C16][C17][C24][C25][C26]
- **原观察与独立读回。** 外层在 watcher 序列回执与仍可绑定的 entry 条件重叠时，按同一真实 run/配置出 `host_entry.json`，由原 r2 观察器取证。退出端生成 `exit_births.json` 记录已观察身份，独立 SSH 用原出生判定与目标 UUID GPU 读回。没有回执时留 UNKNOWN，零重发。24 项旧辅助检查和 7 项旧消费检查均沿用。[C10][C11][C16][C18][C22][C26]

**本地验收。** 执行前固定计划与脚本 SHA。一次正常在锁内发一帧。仅缺 witness 身份为 UNKNOWN，锁内触发断线和已提交停止各为 HELD，均零帧。其余用例验证了双 PID、未列 PID 不读取、外部字段脱敏、peer namespace 错配拒绝、after 快照缺失保留原 GPU 行，以及原归属 AST 不变。测试注入本地内存数据和锁替身，真实内核隔离及跨 namespace socket 尚待现场。未重跑任何 CPU 断线或 GPU 实验。[C10][C11][C12][C17][C18][C22][C23][C24]

## 3. 下一次最小落位申请

申请单独批准在 241 以 `thsxw` 做两阶段内的第一阶段 CPU 准备。先复核父路径仍空，排他创建 `/home/thsxw/cl417_exposure/ab_shadow` 和其下本包唯一根 `cl417-ab-rehearsal-20261125-exit-r1`，若出现占用保留现场。只在新根落位准备所需的 `supervise_private_scope.py`、`identity_broker.py`、私有客户端及归属副本、`shared_common.py`、`shadow_links.py`、`exit_identity_r2.py` 和必要空控制/回执目录。对这次准备另签精确角色和 CPU 时限，再在 900 秒原 CPU 预算内绑定纯 CPU 的会话 witness、门锁与私有 PID 1。以点名 CPU 替身验证私有 `/proc`、跨 `--net` Unix socket 与 `SO_PEERCRED`、锁住启动、原子 `renameat2`、活 `pid/mnt/net/cgroup` 与真实挂载/空间。将准备输出与时间记录留在该根。对实现场签认后才进入第二阶段的合成材料、部署和一次许可流程。当前只有普通 SSH 自身视图与已保存的语法证据。[C01][C08][C09][C10][C12][C16][C22][C26]

完整运行现场还需根、真实 namespace/挂载证据及 `controller_ready`，独立的合成前序 `predecessor_exit`、应用与素材依据、部署清单、最终 site lock、单次批准和原 watcher 运行后的 release。若准备范围结束前未形成可靠绑定，保留证据及 HOLD。实际 CUDA、首次前向和退出后 GPU 读回仍待另次获准演练。[C01][C12][C19][C22][C26]

## 前提与操作审计

| 角色 | 精确记录与对应陈述 |
|---|---|
| 前提 | 两份派发、两份 claims、v4 与已冻结的外层、内层和语法输入，支撑第 0、1 节。通用包装器原 `#2865` 日志中的 meta、请求全文、stdout 第 1–12 行和空 stderr 支撑第 1 节。目录空缺依据为该 stdout 明确的 `absent`，未遍历该目录。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C13][C14][C15][C21] |
| 前提 | 原 CPU 回报和 r2 消费记录仅支持原验收范围。新监督、宿主 broker 与客户端、生成绑定和差异支持第 2、3 节。[C10][C11][C12][C16][C17][C18][C22][C23][C24][C25][C26] |
| 工具 | 本地跑前计划与摘要、请求检查、现场回执复核、角色构建和 9 项测试原输出。早期局部 `rg` 命令把 `-m`、`20` 放在参数分隔符后，两个名字均返回找不到文件，成功输出只来自逐名工程源。[C13][C14][C15][C17][C20][C27][C28] |
| 留待现场 | 私有端实际视图和 RPC、实挂载与空间、真实准备及前序回执、分立批准和影子放行。保护资料未读。 |

按本 Codex 工具记录审计，远端只有补充指定的只读 SSH #2865，一次且未重发。脚本只查询 GPU 身份、点名路径、当前进程视图及语法。远端文件写入、启动监督／watcher／训练、消费、签署、生产操作计数为 0。除已授权通用包装器的原日志外，本轮写入均在 `integration_site_r3`。生产 HOLD。[C01][C03][C07][C08][C09][C14][C15][C27]

```claims
C01 | sha | DISPATCH_CL417_AB_SITE_AND_SUPERVISOR.md | 764f04ea6baa6e662eba94896b8b45dee32450703075f760d3b9f9b7d81ea49f
C02 | sha | CLAIMS_DISPATCH_CL417_AB_SITE_AND_SUPERVISOR.txt | b064753ad90bbfb1464eab30a9dee03f8db7fb71ad5e038d0ae5c82ebc79ea12
C03 | sha | SUPPLEMENT_CL417_SITE_TRANSPORT.md | c9cfeca6efeb37a44d50a7871677b70c107fcab4bbf1678572baae0ee70e51fb
C04 | sha | CLAIMS_SUPPLEMENT_CL417_SITE_TRANSPORT.txt | 6d443afa73c74385222d1116cde97470190e21f845f1b2244dd2152793b23da9
C05 | sha | CL417_AB_SITE_TRANSPORT_241.sh | 282c0dc7438010807b25417a867f2b3c103f7f574da9bee04f0fe4ac961f1436
C06 | sha | CL417_AB_SITE_READONLY_241.sh | f077340510c0b98f0bb9bd368d98d39a0e0cebc7d062ad6b3309052d2a7e5837
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2865_10.4.42.241/meta.json | babb89f8bf25a95c4c98d3c312e74bef117f395f7d5a3d13d1096cc43a9d4962
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2865_10.4.42.241/stdout.txt | a61fea2de628853504a48e0b655931b8c106e5eb5ee0a7851eb08d62d110c847
C10 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/REPORT_CL417_CPU_EXIT_ONCE.md | 6d6c756ec9a7c68b4b86aace1f4c4b82a89873de937f078ed83f40f84a9f69f0
C11 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/records/verify_supervisor.jsonl | 85b697662d9e66b33f098ad7637e9ff8ced18331b189cd323fa1f473782311ec
C12 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/PACKAGE_ROLES_UNSIGNED_R3.json | 1da7407a921752c5ec84e035a807cc87eebb1009b8cb627b493f8e1151310456
C13 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/records/site_pre.jsonl | 797c6ff7dff71f32e267e3b513a6cd3c59c171048f99d9fc3448d8b6e845a87d
C15 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/records/verify_site_receipt.jsonl | 38ebf6fc1e2e0bd2e378bec5362d75fce3b791f6fd6a89e1bdf123a118e730fd
C16 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/supervise_private_scope.py | 34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b
C17 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/ACCEPTANCE_PLAN.md | c1fe38860ea7a3a3b3eecfcf5d4c73641494a141c36260adc0141dd7feaa5251
C18 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/records/verify_consumers_loader_r2.jsonl | f852684f625cb0f873288a8923b0ccec66d91cc5182bbc321f80c74042d44bf6
C19 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/REPORT_CL417_SHADOW_UNKNOWN_SESSION_R2.md | 5e3753b2fc3ee586688d74bd525c6a35ab6050755357d3b4abb58e5c62128c95
C20 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/records/site_pre.sha256 | 840f834c482ee8973ec23658db02ae152eeb5bb2d0e829a1d7e629397af46808
C21 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2865_10.4.42.241/request.txt | 07fc699f897560e9fc099d3dd7410484b39a0450c884c726ffb0f10c4fe1d759
C22 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/start_shadow_r3.py | 7156a53f660213495e6df93c22108cdc637ba7be7ca326266ab8cd2c8d34b034
C23 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/start_shadow_r3.diff | 65761d46efee42256c624b9eb58a813856192f176dd632b953fa12d7d774dae3
C24 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/identity_broker.py | 4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1
C25 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/shadow_proc_base.diff | 2d4afc2b6d2a3a5694d30f24001675432522fb0eec18ff5a7ef208af398e692c
C26 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/shadow_proc.py | 78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916
C27 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/records/build_bindings.json | aa6c6fcee1efdc2a9e13c1ccdb5c3ab1bb68f1a002eed2b21f8887de520cc7b6
C28 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/records/supervisor_pre.sha256 | f622ff94f4ceccc543c74c063a87da5d559d4f94783f07088959b519630d8738
```
