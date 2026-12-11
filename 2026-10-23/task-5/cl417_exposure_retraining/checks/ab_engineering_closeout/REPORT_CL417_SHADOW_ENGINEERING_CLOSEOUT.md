# CL417 影子演练三项工程收尾
Tier 1 - 本地工程交付和既有现场证据。单次 GPU A/B 与生产保持 HOLD。
Action: none

## 第 0 步

按精确路径核对派发、配套回执与 v4 纪律。派发实算与收到值相同，回执最后一行为 `RESULT: PASS`。五个派发前提文件的 SHA 均相符。CPU loader 的验收维持已关闭状态，科学基线沿用 S1–S6。设备判定矛盾及退出缺证正是本轮任务，无证据与该派发的理由冲突。[C01][C02][C03][C04][C05][C06][C07][C08]

| 工程项 | 本轮结论与证据 | 剩余影响 |
|---|---|---|
| 1. 设备判定 | 另存 checker/observer r2。保留 index 1，要求真实 entry 的逻辑 0→BDF、同宿主视角 NVML 的 BDF→UUID、同一 entry 启动身份及首批状态。离线冻结的五案全部符合预期。[C05][C09][C10][C11][C12][C13] | 观察器和原生事件的现场正例留在获准尝试内。PID 视角、同一进程和完整时间窗口仍要实际取证。 |
| 2. 授权来源 | 逐项对照正式形状的应用 schema、素材接受依据、研究裁定、独立启动批准和影子工具的签署文件字段。签署依据有前次派发出处，已阅资料缺指定第三方签名人的条款。提交未签负责人草稿及机器绑定形式。[C06][C07][C08][C14][C15][C16][C17] | 统筹只需确认有权负责人可否分别签署影子素材依据和本次批准。第三方若为另有强制条款，补精确引用。实际签署、应用与锁仍未成立。 |
| 3. 退出能力 | 既有记录可抵扣正常结束、同 PID 指纹构成与 CPU 四命名空间能力。分离后代收容、SSH 失联和独立观察者完成结案仍无 241 原生正例。提交最小 CPU 替身和冻结待审判据。[C18][C19][C20][C21][C22][C23][C24] | 建议的下一项裁定是仅批准 CPU 替身，无 GPU 身份和费用。成功后才有该收容实现的现场证据。 |

## 1. 设备判定和观察器的字段闭合

修订保留旧有 attempt/lock、同 UID/cgroup、stdout、原生初态/首次前向和预算/步骤检查。候选的 `CUDA_VISIBLE_DEVICES=1` 只作配置检查。设备证据由同一 run 的 native `gpu_bus_checked` 事件（逻辑 0、实际与绑定 PCI BDF）、实际 index/BDF/UUID 查询、NVML 计算进程表中的宿主 entry PID，以及初态条目的 `cuda:0` 组成。observer 在捕捉 NVML 与原生文件证据前后分别读取 job/entry，checker 比较两次 start ticks、PPid、UID、PID 命名空间及 NSpid、cgroup 和 argv。初态的 PID 对应 entry 的内层 PID，NVML 对应宿主 PID。observer 的宿主 PID 视角在 site lock 另绑，boot ID 由现场读取。[C05][C09][C10][C25]

原观察器的证据路径以 `mx_shadow/runtime/<attempt>/` 为根。候选入口实际把记录写到 `mx_shadow/runtime/<attempt>/runs/<run UUID>/`。r2 新增精确 `--run-id`，按该目录读取 run_record、run_events、首批状态、预算和首步；用同一配置路径与 SHA 连接宿主 argv、job 的 `step_start` 及 run_record。启动批准前须让观察器在获审的宿主 PID 视角可读该树，给出确切 UUID 来源及锁参数 `observer_host_pid_ns`、`gpu_index`、`gpu_bdf`、`gpu_uuid`。如 120 秒观察窗口前已自然终止，保留缺件和 UNKNOWN，原 A3 继续待证。[C04][C10][C18][C25][C26]

| 现场字段 | 原始来源和缺件处置 |
|---|---|
| boot、PID 起点、内外 PID、父子、视角 | 内核 `boot_id`、`/proc/<PID>/{stat,status,ns/pid,cgroup,cmdline,environ}` 与前后时间片。读取权限、PID 改变或失联导致无法取证时保持 UNKNOWN。[C10][C19][C20] |
| 逻辑设备、BDF、首批 | 冻结 run_events 的 `gpu_bus_checked` 与首批事件、原始 run_record/初态记录。此事件由原候选读取 `torch.cuda.get_device_properties(0)` 的 PCI 字段产生。字节与 PID/UUID 证据必须归并到同一个 run。[C09][C10][C25] |
| 物理 GPU 与进程归属 | 同一观察器的两个有界 NVIDIA 查询，真实板卡表为 index/BDF/UUID，计算表为 PID/UUID。设备与进程两表需同时有唯一对应。[C09][C10][C13] |

验收计划、输入、测试脚本和检查器 SHA 在第一次本地运行前保存，结束后重算相同。索引选卡正例 MATCH，只改原生 BDF、只改 NVML UUID、只改末次 entry start ticks 分别 MISMATCH，拿掉证据是 UNKNOWN。原始输出逐检查项保存，另存 checker 与 observer 的新旧差异。离线只使用合成记录，现场观察器未执行。[C11][C12][C13][C27][C28][C29]

## 2. 授权与未签草稿

正式分支要求指定应用 JSON 的 SHA、schema、阶段/额度与唯一配置行。原代码要求冻结的输入为已接受状态，核素材接受依据和实际 H5/索引内容。软件段落检查身份、路径和字节。独立签署依据见前次派发，影子 deploy 工具额外要求动态签署文件名和非空。用户批准的 S1–S6 与正式启动另行决定，前次派发还明确本次影子必须另行批准。两类权限分别以实际影子数据接受依据和单次 `approval.json` 挂钩真实 site lock SHA 落档；草稿附正确格式及最小字段。已阅管辖文本未定位到必须由第三方签署的条款。必要时由统筹补精确文档及相应责任人。[C06][C07][C08][C14][C15][C16][C17]

## 3. 退出证据和最小下一步

| 性质 | 已有证据 | 仍需证明 |
|---|---|---|
| 正常结束 | 原 v2 双字段终态与 job、entry 后查退出可抵扣。原程序的 exit 0/12 有各自原生记录；受控停止只在 epoch checkpoint 发布并登记后检查。SSH 2845 同步 CPU 四 worker 均为 0。[C18][C21][C22][C24][C30] | 新影子能在 120 秒退出留量内完成，须现场证明。边界太迟、进程卡住时按待审的同身份收容机制。 |
| SSH 失联 | 原 job 等待超时会留下“进程可能仍在运行”的状态，现有 wrapper 回执无法代替后代退出。已有正常结束记录不能补这一缺件。[C04][C18][C20][C22] | 用独立账与第二观察从实测 boot、UID、PID/父子、start ticks、argv、SID、命名空间、进程成员及终态关闭。含糊则 UNKNOWN，零重发。 |
| PID 复用 | ledger 已用 boot/PID namespace/PID/start ticks 读 worker 身份，设备离线反例单改 ticks 已拒绝。[C06][C12][C13] | 安全定向停止仍需对实际 scope 证明。 |
| 分离后代 | 241 的 CPU user/mount/net/PID 命名空间成功，仍在 SSH cgroup。既查两个 cgroup 和控制文件都对本账户不可写；候选运行时没有 `os.pidfd_open`。该两项排除了目前点名路径及 Python API 的现成证明。[C19][C20][C21] | 其他可委托域与全树退出能力仍未证。可以先验证独占 PID 命名空间中两级分离后代能被有界收容并被宿主独立核实。 |
| 观察者自身退出 | 已有正常 CPU wrapper 结束与工作进程退出证据。未见影子 watcher/SSH 观察者退出后有独立控制者检查残留。[C20][C21][C30] | 替身须见证短观察者退出后同 leaf 仍在、第二观察者随后能只读审计同次退出。 |

**下一项可裁定动作**是允许 UID 1000090 在 241 的新私有目录 `/home/thsxw/cl417_exposure/ab_exit_cpu_closeout` 执行一回 CPU 退出见证。入口为 `cpu_exit_probe_pending.py --role controller`，同一冻结字节以 `--role verify` 从宿主读回。只使用私有命名空间和该目录的受控退出请求。待审批同时冻结发起方式、脱离 SSH 的监督方式和完整请求，controller 最多 23 秒，独立确认最多 7 秒，CPU 写入上限 1 MiB。若不能在该账户建立可审的独占范围、定向停止并从宿主独立确认，请维护方只提供这三项能力。明确缺口是本账户现有候选 API/路径不足，不把某一个实现工具写成可选机制的唯一门槛。[C01][C19][C20][C23][C24]

## 前提文件及扫描

| 角色 | 依据及使用范围 |
|---|---|
| 前提 | 派发、回执、v4 纪律、原 GPU 决策包、旧 checker、ledger、S1–S6 与 CPU gate 绑定三项结论。[C01][C02][C03][C04][C05][C06][C07][C08] |
| 前提 | 候选原入口字段、原 observer 与修订后的两个文件、冻结计划、首次五案及差异支持第 1 项。原件摘要复核相同。[C09][C10][C11][C12][C13][C25][C27][C28][C29] |
| 前提 | 正式配置、应用及素材读取保护、裁定与影子工具支持第 2 项。已点名但精确相对路径缺失的 `LEDGER_ADAPTATION_PLAN_A.md`、`RULINGS_2026-11-02_1423.md` 仅查根下这两个文件名，未遍历。CL v0.99 原条款位置待补。[C06][C07][C08][C14][C15][C16][C17][C31] |
| 前提 | 既有 SSH 2824 取回 v2 终态，2026-11-24 22:49:15–22:49:16。SSH 2845，2026-11-25 00:08:06–00:08:14，stdout 第 1–86 行。SSH 2847，2026-11-25 00:13:56–00:13:57，stdout 第 1–8 行。三项均为 UTC+08:00 既有记录，支持第 3 项。[C19][C20][C21][C24][C30][C31] |
| 工具 | 根下点名原件读、冻结一致性及离线 tester、序列/判定差分、文档本地回执、CPU 探针语法编译与本机 Codex 操作扫描。[C11][C12][C13][C23][C27][C28][C29][C31][C32] |

本次无新增 SSH。原始扫描的本轮远端写入、现场信号、启动入口执行、CPU loader 重跑与 GPU 尝试均为零。扫描覆盖本会话点名读、新目录本地写、首次五案和本地语法检查，其他会话及运行中的 poll4 独立。审批草稿及 CPU 计划的首版回执因行内引用位置或缺标签退回，保留首版、回执和差分，r2 只修文档引用及去重，冻结程序与判据相同。另一次早期 PowerShell 摘要输出命令因管道语法在执行前被解析拒绝；之后分开保存 SHA 和输出，首次测试前锁已落地。生产与 GPU 均 HOLD，C 留在 M_Y。[C01][C11][C13][C14][C23][C31][C32]

```claims
C01 | sha | DISPATCH_CL417_SHADOW_ENGINEERING_CLOSEOUT.md | ec7e913c7803bb049d5c4fb015958107356cca72b1efd86db82d22e8d88b3dfa
C02 | sha | CLAIMS_DISPATCH_CL417_SHADOW_ENGINEERING_CLOSEOUT.txt | 738051277b3c28e728d877da49bba8dd7d0a838704369e03cc76cbd1ee39aff5
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/DECISION_CL417_241_GPU_AB_REVIEW.md | aa4222c69562c83384d11796328902979dd2e7b925a2bd26267c0a079337c42a
C05 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/check_shared.py | 193f7871a14d974b6dea2c8cd43a2f745df4738dbb1cf49887358b9db3f541ca
C06 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_ledger.py | 5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c
C07 | sha | cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md | 7caabbe24641469d95040415129c82c63165fef758a444625d9a67a4d794308f
C08 | sha | GATE_CL417_241_CPU_ACCEPT_AND_GPU_PREREQUISITES.md | 2dadccf739c43868cf9c17eeb8921d8b3f4caa9f9688161ea02cb4b6145e6662
C09 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/check_shared_r2.py | 0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32
C10 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/observe_shared_r2.py | e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34
C11 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/records/device_pre.sha256 | 49556d76cd83156b9b884a2b2ecc232a5d5eb6ea17444e53d790dc53f8b54074
C12 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/test_device_closeout.py | 4eff16dd0ccd92682f0fc5aee55686bc84d25c3191e331e408cc9c491fd5e889
C13 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/records/device_tests.jsonl | 127a2475f2d11a2dd6bd6102bd9ca6dc5c9aa50cdece1da3f0472a42d24416a9
C14 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/AUTHORIZATION_MATRIX_AND_UNSIGNED_DRAFT_R2.md | e9451dbc6aba64fde1212195f27c2cf2f09101d1b00887979c6df5d7053976e0
C15 | sha | cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C16 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C17 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/verify_deploy.py | 901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c
C18 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/PLAN_CL417_V3_AB_REHEARSAL_r2.md | c26d53670947a67c8a7ef2fb15890e618777447a933aec21b4ec3fb0be6e1ec6
C19 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2847_10.4.42.241/stdout.txt | 5dcb9d738a4ecc9e441da544256e30f592e391a798ab6e995154f03e3d66323c
C20 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2845_10.4.42.241/stdout.txt | 7c44a2934d9c839fcdcfdeeb943ac93065240dd7a3f2ed50c0afa2d5cc536fc1
C21 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/REPORT_CL417_V2_TERMINAL_READONLY_r2.md | 2bbbe3efbc93ba039d233e1f34c019efa6d1999ff9f07ab8179863bf29f13a94
C22 | sha | cl417_exposure_retraining/launch/job_formal_local.py | a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533
C23 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/CPU_EXIT_PROBE_REVIEW_PLAN_R2.md | de0f64e27adc2994be113b36787e73b8e962f697f7b68aed2e17a66c97d11e0c
C24 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/cpu_exit_probe_pending.py | 7d3824dc2c009bc8bd517d7d16516b280fe52faee91d627c9b89b673f8ad616f
C25 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/train_entry.py | c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25
C26 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/watch_shared.py | 5991ba697ffa5a960342a86b620c74f52d980ed65db962bafba8f23a9726cfc9
C27 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/DEVICE_ACCEPTANCE_PLAN.md | 5a62a56917b7f42370fcfaec1ef84912109ad7f975ab2f12ddc36bf5005159cb
C28 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/records/checker.diff | b486ccac8828019c1dd80774f8fdc5ca57e3f47d9661e8ca2b7ab826bb5b4675
C29 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/records/observer.diff | b6850f94899418a117b5a6185d4c88e01ef7dc5b61cce3998bcdf03788c2b66d
C30 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C31 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/records/closeout_audit.txt | 2b8cfe0fe77d0dc66f3ce123ea1cc4c097c6c307ee48aa1553e3ff6671d33091
C32 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/records/document_review_delta.txt | 876a573ff4244c01bccaa0e66c75bcd17a4513681e0e43611b8ab458a117f03a
```
