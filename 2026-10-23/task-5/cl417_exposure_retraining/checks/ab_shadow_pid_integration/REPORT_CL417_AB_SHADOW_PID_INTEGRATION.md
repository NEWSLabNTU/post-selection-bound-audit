# CL417 影子启动链接入本地回报

Tier 1 - 误认 PID 会使 GPU 采样和退出证据失效，当前在影子接点冻结前补齐。
Action: none

**实际启动链停在原 job 的未知 session 分支，GPU A/B 维持 HOLD。** 已交付无副作用的影子身份、停止材料、r2 参数和读回辅助模块，24 项新增离线断言全部匹配。当前可复审的是这些接点及其测试入口。现网启动链、签署和尝试仍按原放行分开办理。原 CPU 断线替身维持结案。[C01][C03][C04][C05][C17][C18][C21]

## 第 0 步

先逐件读 `research-core`、本派发、指定的 `_2` 回执和 v4 纪律。派发实测 SHA `0dc3cb619cd92b91a18f000031ece8f6befb8b31adc582a9233f2c9896c8d974`，与回执内记录及派发通知一致，末行为 `RESULT: PASS`。C01–C04 前提摘要均匹配。CPU 已实测私有 PID 收容与独立退出，当前 GPU 进程对照仍是新工作。已核到的原 job 分类冲突只阻塞依赖该语义的实际接入。[C01][C02][C03][C04][C05][C06][C07][C08]

## 1. 实际调用点与本地差异

| 调用点 | 原调用与证据 | 本轮处理及实际阻塞 |
|---|---|---|
| watcher 的卡门 | `cards` 用 NVML PID 直接访问本地 `/proc`。它以目录 UID 比较，OSError 归 `None` 并走 `others`。另有 `gate` 与 `own_pids_naming`，用它自己的 `/proc` 判断前序是否结案。[C07] | `watcher_owner` 保留目录 UID / `None`，用稳定的宿主快照解释真实 GPU 行。无真实宿主采集源接入。前序必须绑定确切的旧 view 和退出出生标识，不能把私有 `/proc` 看不到外部前序当作已退出。 |
| job 的前置卡门和采样 | `card_check` 调 `gpu_owner` 取四个 UID，读不到进 `owner_unknown`。`start_wait` 把 `Popen` 的 inner PID 传给 `Sampler.sample`，后者按数值找 NVML 行。`read_vm_hwm` 同一 inner PID 读取本地 RSS 峰值。[C08] | `job_owner` 保留四 UID 和缺失即 ValueError，`active_entry_on_gpu` 用同 boot/namespace/birth、两端 PID、尝试标记、UID/cgroup 及原 UUID/PID 行联结。原 GPU 行原样返回。`VmHWM` 应继续用 inner PID。GPU 前置阈值、MPS、UUID 及 `free_enough:A` 条件均沿原链。[C06][C17][C21] |
| **阻塞：未知 session 的归类** | `job_formal_local.py` 的 `run_tree_pids`（第 226–235 行）在 `/proc` session 不可读时仍执行 `tree.add(pid)`。`Sampler.sample`（第 437–441 行）将它记录为本树并移出 `others`。后置 `card_check`（第 290–298 行）也借该集合标为 `run_leftover`。此外相同数值 PID 的快捷分支不验证出生身份。[C01][C08] | **暂停此调用点的写接入。** 保留未知仍作保守阻塞这一资源处置需要裁定其证据/统计标签。最小候选是增加单独 `UNKNOWN` 分支。保留后置卡门阻塞，把缺 session 的原始行另存为未归属。明确该行在采样和 co-run 披露如何结算后再接入。无法通过单改 PID 数字或伪造 session 值满足两项原要求。[C01][C08] |
| watcher → start → job 的字节链 | 原 `start_shared.py` 核实序列和精确六角色，先持久化一次账再启动。`shadow_sequence.sh` 前台交给 watcher。`start_241.sh` 用 `nohup setsid` 分离原 job。`verify_deploy.py` 强制原程序表精确匹配。[C09][C10][C11][C12][C13] | 适配须另行绑定影子副本和部署摘要。候选外层监督持有 PID 1，内层仍按已核顺序运行。待绑定实际的私有 PID 1 接口、只读的宿主快照传递，以及实际 start 与 `Popen` 的断线互锁。 |
| 分离存活、r2 与退出 | 原 watcher 在 `time.sleep(120)` 后核 terminal，未单独再读 job 的出生标识。当前 `start_shared.py` 在前台序列返回以后才写 `sequence_result.json`。r2 要求该回执、同次 `arm_launched` 与活 job/entry，故不能把等待分离 job 结束放进该前台序列。[C07][C09][C14][C15] | 候选时序保留原 120 秒，并以宿主同出生身份证明存活。监督者在序列之外存活，等真实回执后调用 r2，保留原 CUDA 输入和输出。若有效窗口无交叠，r2 留待证。`supervisor_step`、`r2_capture_argv`、`stop_document` 和 `independent_exit` 已用纯内存试件接好协议形状。实际采集、发布、独立连接、退出处置及调用者仍待上述阻塞解除。[C14][C15][C16][C17][C20][C21] |

## 2. 当前提交与待接入口

`shadow_links.py` SHA `5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f`，声明身份联结、属主分支、动作时序、r2 观察参数、原 stop 请求形状与退出读回判定。`verify_links.py` SHA `f4bfe3ac787aea5b280fcd8c7e898bc3cde8c6b34e28fd69a8d825762cb445c2`，以 `python -B verify_links.py` 从本交付目录运行，全部使用合成内存对象。两个文件都是本轮新增，现场候选各原件摘要保持。现场启动、已消耗账和原始采集未作为离线验证的一部分。[C07][C08][C09][C14][C15][C16][C17][C18][C19][C20][C21]

A4 的拟接线顺序为专用连接观察真实断线 → 外层监督发出 hold 与已绑定的原 entry stop → 保留检查点边界与核准的退出预留 → 仅对已确证本次的私有 PID 1 收容触发结案 → 另一宿主连接按同 boot、未过滤视角核 `gone` 并查目标 UUID 的 NVML 行。回执不明保全现场、零重发。恢复实施前须锁住 `watcher` 和 `Popen` 两处新起动作，防止 hold 写入时恰好越过启动门。退出窗口仍为总计 120 秒，离线示例的 90 秒仅是测试输入，现场应在锁中确定停止与读回的分配。[C01][C03][C04][C08][C09][C11][C16][C17][C20][C21]

**下次最小准备请求。** 请负责人先裁定未知 session 的结果标签和 co-run 统计规则。随后可另行批准一项 241 CPU-only 定点准备，限只读确认拟议根 `/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1` 未占用及 canonical 父路径，核本账户的 UID 映射、宿主可用的按确切 PID 只读采集接口、隔离挂载和空间。实际落位只在这个根内，待可运行影子包与排他创建范围绑定后单批。素材接受先行，现场实锁与一次批准分立，watcher 启动后再按原时序释放；真实 CUDA、首次前向、真实分离和退出后 GPU 读回留在获准尝试内。[C01][C03][C05][C06]

## 3. 验收计划、前提与范围

运行前固定 `ACCEPTANCE_PLAN.md`、核对器和被检文件，运行后复算一致。`records/verify_links.jsonl` 含 24 条原始期望与观察值，第一次运行退出码 0。只验证新增接点。覆盖稳定 host/inner PID 关联，单字段身份与 UUID 错配，PID 重用与缺记录，原 watcher/job 两种属主分支，断线/限时事件与回执缺失，r2 和 stop 参数来源，以及独立读回。复用 CPU 与既有 GPU 文档证据，未启动新行为测试。[C04][C06][C17][C18][C19][C21][C22]

| 角色 | 与正文的对应 |
|---|---|
| 前提 | 派发、匹配回执和 v4 纪律支撑第 0 节，CPU 退出原回执与既有决策/WALK 支撑第 0、1、2 节。[C01][C02][C03][C04][C05][C06] |
| 前提 | watcher、job、start/原序列、部署器和代码表支撑第 1 节对实际调用和阻塞的逐行说明。r2 的采集器、判定器、原停止模块及 CPU 独立 PID 判定支撑第 1、2 节的接线顺序。[C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C20] |
| 工具 | 新模块和测试器的 SHA、验收计划、首次运行原始记录和运行前锁定记录支撑第 2、3 节。命令、路径与写入范围来自本 Codex 本轮工具记录。[C17][C18][C19][C21][C22] |
| 应有待交 | 拟落位入口、现场锁、分立的批准、启动后 release、现场监督器及独立读回接口。本轮只核逐件点名的工程文件。属主/生命周期实际调用和先前 CPU/GPU 行为原件的间接依赖保留未读。 |

Codex 本轮工具记录的人工操作审计如下。范围为派发核读后至本交付，本机文件动作限精确打开、`rg` 对列定文件、创建本任务新目录下的脚本、计划和记录，以及本地 Python 验收与文件复核。远端命令、目录发现、破坏性命令、保护资料访问、GPU 和尝试账动作计数均为 0。既有运行状态和 poll4 由原安排独立处理。生产 HOLD。[C01][C05][C19][C21]

```claims
C01 | sha | DISPATCH_CL417_AB_SHADOW_PID_INTEGRATION.md | 0dc3cb619cd92b91a18f000031ece8f6befb8b31adc582a9233f2c9896c8d974
C02 | sha | CLAIMS_DISPATCH_CL417_AB_SHADOW_PID_INTEGRATION_2.txt | e17a886be8354cc298c7895b098f47d1e687b3623e7887841b0ec2f8ffe6cd6c
C03 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/DECISION_ONE_PAGE_CL417_GPU_AB.md | 2cfc34ae70374d1d61f0d10dce9d87f3e6a4116ac761f82bf29a9d882322dad6
C04 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/execution_records/disposition.json | ab080c6ae770dba31c407f74f77b183b7a4a1c190dff26154e35dc56ac01762b
C05 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/WALK_EVIDENCE_CL417_GPU_AB_AFTER_CPU_EXIT.md | 888b4f35df255c6d235671bc1e418a54ffb9c4b35c083ed42542361906faeec9
C07 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/watch_shared.py | 5991ba697ffa5a960342a86b620c74f52d980ed65db962bafba8f23a9726cfc9
C08 | sha | cl417_exposure_retraining/launch/job_formal_local.py | a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533
C09 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/start_shared.py | ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310
C10 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/shadow_sequence.sh | b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec
C11 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/start_241.sh | e758393f7b08f44d5b9d8a94007033e2a7c0719c84c1da303b34de1a526a7365
C12 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/verify_deploy.py | 901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c
C13 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/code_pins.json | 1c6c70dc9007af25cbb14e64c94c885f08f22fa9e45166db84c5877a26b1f742
C14 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/observe_shared_r2.py | e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34
C15 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/check_shared_r2.py | 0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32
C16 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C17 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/shadow_links.py | 5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f
C18 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/verify_links.py | f4bfe3ac787aea5b280fcd8c7e898bc3cde8c6b34e28fd69a8d825762cb445c2
C19 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/ACCEPTANCE_PLAN.md | df851d961be580dd389aaa4014340f2fa66427161bb62f4939024ceef9f22bc5
C20 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/exit_identity_r2.py | 0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4
C21 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/records/verify_links.jsonl | d2bfa38ed7b603159762b04ffd05c891ec9dfd17aea565c405d6deccf200b3e0
C22 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/records/planned.sha256 | efc19d31864010cb7525dd7901774b80c7511505c1534e3e2297874674fcb0a3
```
