# CL417 GPU A/B 启动路径与证据补充

Tier 1 - 供单次影子演练裁定。
Action: none

**241 CPU 真实断线与受控退出已闭合，GPU A/B 维持 HOLD。** 本补充沿用已接受的 loader 验收、WALK 与 A/B 判据，将 CPU 退出证明和真实 GPU 影子入口的缺口分别落到具体环节。派发、回执和 v4 纪律已按精确路径核读，派发 SHA 与通知值相同，回执为 PASS。[C01][C02][C03][C04][C05][C06][C07][C08]

## 退出证据与实际启动链

| 环节 | 核到的事实 | 下一步需固化或取证 |
|---|---|---|
| CPU 启动与真实断线 | 第一条专用 SSH 确实关闭。服务器观察到 `EPIPE`，随后观察到同 boot、PID 命名空间与出生时钟的树仍活。分离的 job 和 leaf 各有 SID，仍受私有 PID 1 收容。观察者发出这一次的专用退出请求，PID 1 接收时原 job 仍活。[C06][C09][C10] | 该证据可用于选择监督机制。CPU 替身的 23 秒执行与 7 秒独立读回属于该 CPU 请求。GPU 监督须绑定下游的实际 watcher、job、entry 和 workers。 |
| CPU 独立读回 | 第二条 SSH 的客户端端口不同，返回码 0。宿主同 boot/PID 视角连续两次确认第一观察者、timeout、controller、PID 1、job 与 leaf 六个目录消失。缺任何一个身份须保持 UNKNOWN。本地核对中仅改 job 为 UNKNOWN 即拒绝闭合。[C06][C09][C10][C25] | GPU 须另收同一运行身份及其进程的独立宿主读回，并在尝试内核目标 UUID 的计算进程表无本尝试 PID。共享卡上的其他进程可正常存在。 |
| 宿主入口 → 序列 | `start_shared.py` 校验身份、lock、approval、PID/mnt/net、cgroup、空间、序列与固定六个角色文件。独占创建并持久化 `records/attempt_started.json` 后消费一次。它只给前台 Bash 序列计时。当前 `shadow_sequence.sh` 直接 `exec` watcher，前台结束或超时后的序列回执单独无法证明分离 job 退出。[C11][C12][C13] | 冻结实际监督入口、运行身份、调用参数、截止时间与全部消费前字节绑定。现入口的六角色集合是精确匹配。额外的监督代码及采证助手须通过获审的外层清单或评审后的角色绑定核验，再允许触及尝试账。 |
| watcher → start → job → entry/workers | watcher 先核合成前序双状态及前序已退出，再等本 watcher 启动后的影子 release，再进行卡门。影子 `start_241.sh` 核部署并用 `nohup setsid` 分离 job，持久记录 PID。watcher 保留原 120 秒存活门后才记录 `arm_launched`。job 用 `Popen` 起 native entry，entry 带起 loader workers。现序列中无 CPU 监督器或 r2 观察器调用。[C12][C13][C14][C15][C16][C21][C25] | 监督者须留到后台 job 与所有后代有结案，即使 watcher 已返回。捕获宿主和内层 PID 对、boot ID、start ticks、UID、PPid、PGID/SID、argv、namespace/cgroup、attempt/config 及 native run UUID，关联 `job.pid`、start stdout、job/entry 原始事件。120 秒前退出则 A3 待证。 |
| GPU 断线与停止调用 | 现有 `entry_stop.py` 按请求 `schema`、`run_identity`、`run_id`、`branch_id`、`request_id` 做身份绑定，在原 epoch checkpoint 发布和校验后受理。CPU 退出入口绑定的是替身自己的退出信号。[C06][C10][C17] | 待评审的实际监督者持有本次专用传输的断线和截止事件。未起臂时撤去本次继续条件并保全原账，已起臂时只向已核身份写 shadow 专用 stop 请求，并记录原接收、终态和 checkpoint。行动上限 2,580 秒后最多 120 秒退出，剩余时间不足或原边界停止不成时使用已批准的专属收容处置。按同 boot、同宿主视角和原出生时钟独立复核进程及目标 UUID，保留原始回执。身份、权限或回执不清则 UNKNOWN，保全现场，零重发，交负责人处置。[C05][C07] |

### PID 视角与 r2 判定接入

- watcher 以 NVML 行中的 PID 查自己视角的 `/proc`，无法确认属主时按其保守规则处理。原 job 的卡门也需要可信属主与 session，采样器直接用 `Popen` 得到的 PID 数值等值匹配 NVML 行。本次 CPU 树中同一 job 的宿主 PID 为 `1677243`、私有视角为 `2`。本地单项反例保持进程身份只切换 PID 视角，直接等值匹配即失败。单独更新后置观察器无法使这些启动时调用获得相同 PID 视角。最小裁定是选择兼容原 native PID 语义的独占收容，或允许另审只限影子的身份适配。保留原属主未知时的处理和共享调度边界。[C06][C07][C13][C16][C25]
- `observe_shared_r2.py` 从宿主 PID 视角采集，以同站点、同 UID/cgroup 及采集前后出生标识夹住 job、entry、NVML、watcher/job/entry 与状态文件。`check_shared_r2.py` 复核 `CUDA_VISIBLE_DEVICES=1`、板卡索引/BDF/UUID、entry `gpu_bus_checked` 的逻辑 0、NVML 的宿主 entry PID 和同一状态文件中的 `cuda:0`。已有五项离线用例为 `MATCH/MISMATCH/MISMATCH/MISMATCH/UNKNOWN`。[C08][C18][C19][C20]
- 需冻结实际调用和时点。拟由宿主采集者用绑定解释器 `-B`、与 `shared_common.py` 同目录的落位观察器，传 `lab_root --lock-sha256 --approval-sha256 --job-pid <host> --entry-pid <host> --run-id <native UUID>`。从本次确切 launch/运行记录取得 PID 与 UUID，只读 `mx_shadow/runtime/<attempt>/runs/<native UUID>/` 和观察器点名的启动账与日志。r2 完整判定用同一份 JSON，要求取到 `arm_launched`、单个 native launch、同一配置摘要和首批状态，同时 job/entry 仍能做前后两次身份核对。若 120 秒门与 entry 存活区间没有交叠，保留已取原证，r2 的完整绑定待证，不拼接现场 JSON。独立退出读回另绑定脚本、捕获目标与宿主回执。现有 r2 两文件都没有接入启动链，旧 pending lock 的嵌套 GPU 快照及空字段也不足以提供 r2 所读平面 `gpu_index/gpu_bdf/gpu_uuid`、`observer_host_pid_ns`、`nvidia_smi` 与确切 `cgroup_record`。[C11][C12][C18][C19][C21][C24][C25]

## A1–A4 / B1–B3 对照

| 条目 | 已有证据及对应版本 | 启动前固定 | 获准尝试内取证 |
|---|---|---|---|
| A1 隔离与身份 | `PLAN…_r2`、共享 `start_shared.py`/`verify_deploy.py`。原 native CPU 验收及此次替身收容已闭合。候选 14 个原程序逐字节复核。[C04][C05][C06][C11][C15][C22][C25] | 最终场地、只读源/保护边界、PID 视角/cgroup、文件配额、安装及 pth/import 来源、真实 lock/approval/部署、停止读回入口。 | 同一影子身份、实际 mount/进程收容、输入输出约束及原 preflight 记录。单改链接越出影子根应被拒。 |
| A2 动态卡门 | 共享 `watch_shared.py` → `start_241.sh` → `job_formal_local.py`。r2 观察/判定离线通过其既定用例。既有现场快照是背景。[C05][C07][C13][C14][C16][C18][C19][C20] | 绑定 GPU1 和最小资源条件、PID 属主查询视角及日志/采集助手。合成前序及其归属结案单独落位。 | 按原顺序保留 watcher 资格、start 复查和 job 同卡 `free_enough:A` 后的 launcher。至少 16,384 MiB，低一档应等待，MPS 或属主异常按原门处置。 |
| A3 分离与原 120 秒窗口 | CPU 分离后同树仍活已有实测。共享 start/watcher 的 detach 和 120 秒静态核对。[C05][C06][C13][C14][C25] | 冻结真实树接入和双视角身份捕获、候选配置和生成规则。 | 一次分离且 stdout、PID 文件、自报、出生标识、配置及归属一致。120 秒后同 job 仍活且有原 `arm_launched`。提前退出保留待证。 |
| A4 断线、一次账与退出 | CPU 的实际断线、定向退出、六个身份独立读回通过。宿主入口持久账与原停止模块已核。[C06][C10][C11][C17][C25] | 绑定断线/限时事件、停止发布者、独立宿主读回及失败处置版本。 | 核尝试账、状态和退出链，观察真实 entry/workers 的最终 PID 以及目标 UUID 的 NVML 行。错配出生标识或回执不明保持 UNKNOWN。 |
| B1 同一 Lightning 实例首批 | 原 WALK、A/B r2、候选 `train_entry.py` 及 CPU loader。模型规格 H5/键/成员本地归档。[C04][C05][C15][C22][C25][C26] | 冻结模型和输入 bytes、影子配置与 r2 采证链，保持 GPU1 索引选卡。 | CPU build → 真 CUDA 策略和同一实例，epoch 1、batch 0、step 0、training mode；张量/缓冲区及 NVML 绑定一致。 |
| B2 首批快照、采集不扰动 | 原判据和 v5r3 的入口/验证原程序均在 14 文件摘要内。[C04][C05][C15][C22] | 绑定同一入口、状态文件上限、保存与重算路径。 | `before_save` → 有界快照 → `after_save` → 单一事件，核文件及条目 SHA。Python、NumPy、torch、CUDA、loader 五项 RNG 前后一致，三个 CUDA allocation 值相等且非负。 |
| B3 首次前向早于更新 | 原 WALK、A/B r2 和 v5r3 冻结字节。正式 I6/X1、S1–S6 继续按原证据链。[C04][C05][C15][C22] | 绑定前向记录、复审顺序和 I7 比较器。 | 同 entry/run 目录中实际子模块 pre-hook 于 epoch 1/step 0 命中，晚于首批状态且早于首个批末步记录。核文件、条目、非持久缓冲区和 allocator，再单列 I7 跨点 RNG，一旦不等留两端摘要并按原判据报告。 |

## 实件、前置顺序和缺口

1. **本地可交字节。** 模型规格纯合成 H5 为 12,311,325 字节，带 60 步真值字段、`dataset_name`，512 样本、batch 128、四 worker 配置沿用原计划。本地重核 H5、键表和 512 条未签成员源，未读取保护数据。`prepared_non_authority/PROPOSED_ASSET_INDEX.json` 列出 14 个与候选精确相同的原程序、实际生成的两份 `file_list.pkl` 和一条 watcher 表，含逐件字节数与 SHA。为生成可审 POSIX 索引，本地选用拟议身份 `cl417-ab-rehearsal-20261125-exit-r1` 和拟议根 `/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1`。源 H5 相对根为 `fixtures/cl417-ab-pure-synthetic/train/0.h5`，arm 为 `inputs/cache/cl417-ab-pure-synthetic/train/0.h5`，索引中的名义 `train_data_path` 在 `inputs/nominal/train/`。统筹若选别处，须按实际值重生成和重算。[C07][C15][C22][C25][C26]
2. **场地与监督合同。** 选择兼容 PID 的收容，确定可运作的启动监督、停止发布、宿主观察与独立读回原件、权限、摘要和验收方法。再确认新根未占用和实际 canonical path、UID/mount/RO、写入上限、独立 cgroup 或获审等效边界、解释器及 import/`.pth`。影子落位涉及拟议根下 `fixtures/`、`inputs/`、`control/` 及 `records/`、`mx_shadow/` 预留目录。任何真实落位须经另外的场地准备范围批准，可先限合成件和配置准备，禁止制造许可、release 或尝试账。[C07][C08][C11][C23][C24][C26]
3. **输入、应用、job。** 场地确定后实测 H5 size/mtime/SHA、源/arm 索引和 canonical symlink 覆盖，冻结根、成员、合成前序双状态及退出身份。负责人分别确认该纯合成输入的接受/等价依据和一次 A/B 启动权限。依工作流提供实际影子 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 及其摘要，备齐 `cl99-formal-run-application-v1`（`autobot_training`、唯一影子配置行）。另冻结 `job/job` 与 `job/job_payload`、YAML 和确切环境、stop 路径、受权文件与拟产生配置的规则。真实 native 生成的 config/hash 在 job 运行时采集。随后组装 `verify_deploy.py` 所需六个动态成员与精确代码，核原阶段/额度/输入条件。现有草稿规定影子依据及启动授权分开绑定，第三方签名未列为额外条件。草稿中引用但未定位的 CL v0.99 条文和旧规则由前项继续记缺。[C07][C08][C15][C16][C23][C26]
4. **最终 lock、单次批准与 release。** 生成真实 `control/deploy_inputs.json`、现场证据和涵盖外层监督与旁路采证的完整锁定清单，核 `site_lock.json` 的运行字段、部署、序列与观察器关联。负责人对该实锁与确切入口作一次批准，再分立绑定 `approval.json`（`LAB_AB_ONE_ATTEMPT`、真实 attempt、lock SHA）。watcher 启动并核本次前序后，方按原时序为本 watcher 发影子 release。现阶段的 `site_lock.shared.pending.json` 与未签材料没有填入实值，正常 launcher 起动及退出读回均留给获准尝试。[C07][C11][C13][C15][C18][C23][C24][C26]

## 执行与复核记录

本地验收计划先冻结。最初本地构建脚本遇到变量名错误，修正后发现预期回执 SHA 转录少一个字符。留存两次前置失败、诊断以及各版脚本与差异，第三版按原回执摘要复核，生成 17 件实际非授权文件。局部反例覆盖 CPU job UNKNOWN、PID 视角切换、程序摘要和两个索引路径单字段错配。记录列出逐条来源和作用域。GPU 放行准备限于本地，无新增 SSH、CPU 行为重跑、部署、签署和尝试账。poll4 照原安排独立，M_Y 的 C 与生产 HOLD 照原裁定。[C01][C03][C25][C26][C27][C28]

```claims
C01 | sha | DISPATCH_CL417_GPU_AB_RELEASE_READINESS_AFTER_CPU_EXIT.md | fcf385ceab927c8b597c48bc38de83addfb67c26cebfac3e3da7797563e45876
C02 | sha | CLAIMS_DISPATCH_CL417_GPU_AB_RELEASE_READINESS_AFTER_CPU_EXIT.txt | 81d8bb62d7677284b5714026d29ecc1d84e7bcc8bcb6d51cc5d761295be3c65f
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl613_cl417_cl612_gate/WALK_CL417_v3_MY_20261124.md | 411471eaf101cc5f474808bb532034a4d4cb59decdddc6859fd0617c7a017ae3
C05 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/PLAN_CL417_V3_AB_REHEARSAL_r2.md | c26d53670947a67c8a7ef2fb15890e618777447a933aec21b4ec3fb0be6e1ec6
C06 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/execution_records/disposition.json | ab080c6ae770dba31c407f74f77b183b7a4a1c190dff26154e35dc56ac01762b
C07 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/DECISION_CL417_241_GPU_AB_REVIEW.md | aa4222c69562c83384d11796328902979dd2e7b925a2bd26267c0a079337c42a
C08 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/REPORT_CL417_SHADOW_ENGINEERING_CLOSEOUT.md | b0d8b86036fb834837e72c4e3bb20a1fce1365ca9c03261a4e4d6621d4cc66f1
C09 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/REPORT_CL417_CPU_EXIT_ONCE.md | 6d6c756ec9a7c68b4b86aace1f4c4b82a89873de937f078ed83f40f84a9f69f0
C10 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/cpu_exit_probe_r2.py | 698df6e5534b5b3262439ec9d135a133c33eabecc1ebb896a340a62ad477d20b
C11 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/start_shared.py | ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310
C12 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/shadow_sequence.sh | b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec
C13 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/watch_shared.py | 5991ba697ffa5a960342a86b620c74f52d980ed65db962bafba8f23a9726cfc9
C14 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/start_241.sh | e758393f7b08f44d5b9d8a94007033e2a7c0719c84c1da303b34de1a526a7365
C15 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/verify_deploy.py | 901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c
C16 | sha | cl417_exposure_retraining/launch/job_formal_local.py | a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533
C17 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C18 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/observe_shared_r2.py | e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34
C19 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/check_shared_r2.py | 0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32
C20 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/records/device_tests.jsonl | 127a2475f2d11a2dd6bd6102bd9ca6dc5c9aa50cdece1da3f0472a42d24416a9
C21 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/shared_common.py | bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a
C22 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/code_pins.json | 1c6c70dc9007af25cbb14e64c94c885f08f22fa9e45166db84c5877a26b1f742
C23 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/AUTHORIZATION_MATRIX_AND_UNSIGNED_DRAFT_R2.md | e9451dbc6aba64fde1212195f27c2cf2f09101d1b00887979c6df5d7053976e0
C24 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/site_lock.shared.pending.json | 0284ec4e529bf735bb2d6d059f3b97ae03915ebc9d66c636e88efcdac358c0f4
C25 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/records/local_evidence_r3.jsonl | ed0bf47ede374cea90175f33c0f3618484d9945e239db689a9adfd01e48b0e57
C26 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/prepared_non_authority/PROPOSED_ASSET_INDEX.json | 70d351dba008e2742e28d8757aae1c13cc22841671ad42d396f4b023e618b3c8
C27 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/ACCEPTANCE_PLAN_LOCAL.md | 715895800154e307ad477ed948566d6afae14239be31eab9e115318d86a22fd4
C28 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/records/local_r3_pre.sha256 | ea1998d7468f54fdaf1eb9f1b43af96345245d2d108c74618a3821645f09822e
```
