# CL417 影子归属与实际接点 r2 回报

Tier 1 - 错配会影响影子归属及披露，当前为本地复审。
Action: none

**未知 session 裁定已进入影子 job 的实际卡门、采样和终态披露。新增消费端 7 项断言匹配。** 本地包内有拟用的 `start_shadow_r2.py`、改后的 watcher/start/job、宿主 r2 观察和独立读回入口。入口仍缺已绑定的私有 PID 1 监督者、限域宿主数据视图和现场证明，现场启动维持 HOLD。原 CPU 断线结案沿用。[C01][C03][C04][C05][C06][C07][C08][C09][C10][C11]

## 第 0 步

按确切文件先核 `research-core`、派发、配套 CLAIMS 和 v4。派发 SHA `8e0d5a468d67caf5e1b8a581d844f8eac2a291c1dc7cc9f2e7ca1e84068cd1b3` 与通知和回执相符，回执末行为 `RESULT: PASS`。逐项核前次报告、原 job、前次离线原记录和原派发摘要。未发现阻止本地实现新裁定的来源冲突。原 job 的未知归入本树行为由这次裁定取代，仅用于影子副本。[C01][C02][C03][C04][C05][C06][C12]

## 1. 已接入的代码和差异

| 接点 | 实际代码与范围 |
|---|---|
| Watcher 共享卡属主 | `watch_shared.py` 仍用原 GPU 卡表、MPS、显存和等待条件。真实表的 PID 由 `shadow_proc.py` 取获准宿主视角的前后身份样本，并调用前次 `watcher_owner` 得原目录 UID。未证仍为 `None`，按 watcher 的原 `others` 处理。另一个未改的私有 `/proc` 用于原进程控制。前序外部 PID 不能仅凭在私有 `/proc` 消失认作已结案，外层入口现在在消费前要求绑定宿主前序退出回执与双状态原件。[C03][C08][C09][C10][C20][C21][C22] |
| 原作业资源门 | `py39/job_formal_local.py` 的前置门继续读取原 GPU 查询，供参考的第一份查询只用来取进程身份，第二份的原行用于卡门和采样。保留本账户前置阻塞、属主未知、GPU 表与计算模式、MPS、可用 `16,384` MiB 和 `free_enough:A`。后置门对已证本树仍走 `own_process`。对需要判树且 session 缺失、没有其它充分证据者，分类 `UNKNOWN` 并记录 `ownership_unknown` 阻塞。已证其他账户沿用资源门，即使缺 session。[C01][C04][C10][C11][C21][C22] |
| 采样与披露 | 按目标卡原查询计算。同次 host/inner PID、boot、私有 namespace、出生、UID/cgroup/attempt 和 session 交叉对照成立才认本树。采样只取已证 entry 的显存，`VmHWM` 仍用 inner PID。对每次未归属目击出 `gpu_unattributed`，保留原始 NVML 行、该采样的两个时点、观测到的前后身份和原因。`step_result` 与终态同范围汇总单列 `unattributed_sightings`。已确认共同运行计数为零时保留 `co_run_evidence_incomplete` 证据，输出不推断独占。该未知行不构成停止 PID 的依据。[C01][C07][C10][C11][C21][C22] |
| 启动与读回边界 | `start_241.sh` 分离 job 和 job 的 entry `Popen` 共用 `control/launch_gate.lock`，在锁内核 hold。`start_shadow_r2.py` 在原 `start_shared.py` 消费一次账前核角色摘要、现场私有命名空间、监督与前序回执、宿主 witness 和互锁。`host_evidence.py` 的 `observe` 调用原 r2 观察器并比对同 boot/出生，`independent-readback` 要求另一个 SSH transport，复用原退出身份程序并读目标 UUID 的 GPU 表。两个宿主动作分别依赖外层实际发布 `records/host_entry.json` 或 `records/exit_births.json`。交付本地入口未启动这些动作。[C08][C09][C13][C14][C19][C21] |

本地拟用入口 `start_shadow_r2.py` SHA `68ba571f891d9d217d8719034f2e18b88de4f12ef067eb860699e3d2b297d91a`。16 个角色及逐件 SHA 在 `PACKAGE_ROLES_UNSIGNED_R2.json`。该表绑定 3.9 兼容 job，生成了拟议身份使用的单条未签 watcher 表。三份原工程差异及兼容调整差异都随包。拟用身份和根沿用上一轮，site lock、独立批准、deployment manifest 与主任务原材料沿各自原顺序另行绑定。[C03][C08][C13][C14][C15][C20][C22][C23][C24][C25]

## 2. 还缺的现场依赖与最小准备范围

1. **只读准备。** 需另批对 241 上拟议根 `/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1` 和父路径的定点 CPU-only 核查。确认根未占用、挂载/容量和 UID 映射。确定可提供 `control/host_proc` 所需的限域只读视图或等效宿主代理。必需数据仅为本次已绑定 witness 和私有树的出生/namespace/cgroup/attempt、目标卡已观察 PID 的必要属主与 session 字段。须现场确证不会让 loader/entry/worker 获得广读宿主 `/proc` 或生产进程环境的能力。当前双视角代码在合成快照上通过，限域视图这个前提尚未成立。[C03][C08][C09][C10][C11][C15]
2. **退出监督接线和实证。** 仍缺 `control/supervise_private_scope.py` 及本次私有 PID 1、身份/出生/归属记录和监督回执的真实绑定。`start_shared.py` 在消费前核 PID/mnt/net 的实际标识，活 namespace 与对应宿主 witness 必须先在准备范围内形成，再以现场实值作审批。实接线须在 watcher 返回后继续收容 job、entry、workers，观察本次 SSH 断线，锁内发布 hold，按已有停止材料与退出预算处置，留下真实 `controller_ready`、`host_entry`、`exit_births` 和独立读回约定。当前代码只要求这些前提并接好持证观察/读回的调用；未实现和验收能持续运行的外层监督控制器。前序必须有同 boot 的隔离出口和成功两字段证据，不能拿假数据填补。[C03][C06][C08][C09][C13][C14][C15][C21]
3. **后续分开的落位与批准。** 只读准备核清后，最小落位仅在该影子新根内以排他方式写入 16 个角色及其既有静态依赖、合成输入与必要的空目录，准备关闭的前序、真实受限视图和监督合同按精确范围再审。素材接受、实 site lock、一次批准、真实 watcher 启动后 release 按原顺序。磁盘、共享卡、MPS、行动与退出预算沿既有边界。实际 CUDA、首次前向和退出后 GPU 观测仍属获准尝试内。回执不明保存原现场，零重发。[C01][C03][C13][C15]

## 3. 验收、原始记录及前提范围

验收计划在首次运行前冻结。Python 3.9 首次在导入时报注解不兼容，失败未到达消费端。`py39` 另存兼容件并保留注解和 `zip` 的等长守卫语义。兼容核对器首次装载真实函数定义时又漏选原 `TEXT_CAP` 及其 `KIB` 常量，原值诊断后仅补核对器装载列表，兼容候选及期望均未动。新旧核对器差异、两次首次输出和原诊断均保留。最终 7 项均达到计划期望。没有重跑既有 CPU 断线验证。[C05][C07][C11][C16][C17][C18][C26][C27][C28][C29]

| 角色 | 源及对应节 |
|---|---|
| 前提 | 本派发、回执、v4 和前次报告/原任务对应第 0、1 节。原 job、已核 CPU 结案与前次结果分别支撑语义对照和复用范围。[C01][C02][C03][C04][C05][C06][C12] |
| 前提 | 影子实际副本、完整角色表、三个原副本差异、兼容件和宿主入口分别对应第 1 节。角色表由 `describe_r2.py` 对各角色逐一取 SHA，并对脚本仅做解析。回执在 `records/describe.json`。[C08][C09][C10][C13][C14][C15][C19][C20][C21][C22][C23][C24][C25][C30][C31] |
| 工具 | 冻结计划、装载诊断与首次回执、兼容和装载差异、最终断言输出。Git Bash 的 Windows 进程初始化返回 `-1073741502`，`-n` 未取到通过结果，脚本语法现场复核留待准备。[C07][C11][C16][C17][C18][C26][C27][C28][C29] |
| 应有待交 | 第 2 节列出的限域宿主视角、私有 PID 1 现场和程序、实际监督及退出记录、完整审批和部署输入。GPU 现场记录及保护资料保持未读。 |

Codex 操作范围按本轮工具记录复核。读取均指向派发、报告逐名工程文件或本轮生成文件。写入仅在 `integration_r2` 内。执行为本地生成、离线验收及报告核对。远端操作、签署、生产动作、GPU 尝试及创建尝试标志计数均为 0。GPU A/B 与生产 HOLD。[C01][C06][C11][C15][C30]

```claims
C01 | sha | DISPATCH_CL417_SHADOW_UNKNOWN_SESSION.md | 8e0d5a468d67caf5e1b8a581d844f8eac2a291c1dc7cc9f2e7ca1e84068cd1b3
C02 | sha | CLAIMS_DISPATCH_CL417_SHADOW_UNKNOWN_SESSION.txt | 95f4bb03304317c41dd73bbd598a90c333444720f282d84d69534239dbf285bf
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/REPORT_CL417_AB_SHADOW_PID_INTEGRATION.md | 7a1b18668b5f8f2fa26d98afb41450bb76ee88dc1825fe6e378d3601946a60a9
C04 | sha | cl417_exposure_retraining/launch/job_formal_local.py | a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533
C05 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/records/verify_links.jsonl | d2bfa38ed7b603159762b04ffd05c891ec9dfd17aea565c405d6deccf200b3e0
C06 | sha | DISPATCH_CL417_AB_SHADOW_PID_INTEGRATION.md | 0dc3cb619cd92b91a18f000031ece8f6befb8b31adc582a9233f2c9896c8d974
C07 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/ACCEPTANCE_PLAN.md | 4ef3748afef7412bf035f39ba5e616eae0036defca19eafac31a6eefe98ce592
C08 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/start_shadow_r2.py | 68ba571f891d9d217d8719034f2e18b88de4f12ef067eb860699e3d2b297d91a
C09 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/watch_shared.py | cbe5d5f14d85cb89d14a29d9ce31ab2d2bab48dc9ed87fa3e993d8044f1fa8fe
C10 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/py39/job_formal_local.py | 35665ab8bdf7baf1e921d16b10ac8ea0bdbfeb6b8c6d52f54b741151dedadd7c
C11 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/records/verify_consumers_loader_r2.jsonl | f852684f625cb0f873288a8923b0ccec66d91cc5182bbc321f80c74042d44bf6
C12 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/host_evidence.py | 1dd935cd3d9e3f6b39d5e5957551bf25f59c4bfe6849be1e7da28bf2ab4ff6da
C14 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/start_241.sh | 05f6940312203f27f25ad1ea181d51cdc92c2513f98f05ac2c899a0d75d9e9b6
C15 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/PACKAGE_ROLES_UNSIGNED_R2.json | c62e4623e9552875f35b31f95ecc77fb48ace3b107835c4ad8740f6fda042cf4
C16 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/records/verify_consumers.jsonl | ceb818a7fdce31e5d9d8e90a5d633a063bc5fa16f31d6f0fd8706e53d57da9ff
C17 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/records/verify_consumers_py39.jsonl | 31340e9ad027a0824a5ab4fabd41c2b8f32fb52079de4167ee46c0218551f9be
C18 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/records/diagnose_loader.jsonl | 8a0fd4912ddd215bd1c8c38f17d737a888d1be7f88e102e75a66cccd1cec8055
C19 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/SCRIPT_SHA256_UNSIGNED_R2.json | 0d6d16c66a89c6d769f431901adce800729977049bd8146f8ce244a2a73acedc
C20 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/watch_shared.py.diff | 2269bc6289ce52e4e0cf6df259de8a263a075e80134709ccaa295fa6860996d7
C21 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/py39/shadow_proc.py | 9f6fd99299e45afc0ea5e73ca3404f964cae649228842e3058791846d5cc540b
C22 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/job_formal_local.py.diff | 092081b5c073451a00eb0669763fb4de7e2857150f84890e05e6676c3bf46592
C23 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/start_241.sh.diff | fc2fcf9e5989a0da3b403731c7ffd4df868ca98a3c8e33cb12c9d1a0817cff86
C24 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/py39/job_formal_local.py.diff | fb8927129d9fac3d5d6279e4e2339842c58911dd8d149f89d72d3b56ab8ff786
C25 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/py39/shadow_proc.py.diff | 3447afe72f74ec7543abcc2796949620e636719c2771d41ec19fe5c36eec7805
C26 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/records/local_python.json | 9a1beebb576c7d82f9128bdc30b1d65ee5e3d51724bd8260acb95fbbc7655f36
C27 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/py39/verify_consumers_loader_r2.diff | b5ec81c096743fe0f91aff5bb50b73ad88d6026052258ce8df15b2abe5bb7e5f
C28 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/records/loader_r2_pre.sha256 | 7e1cb3ec2b59921640ec2de1d8c05a0873ba53842c44cdbe8bbe4ca604659a00
C29 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/records/start_bash_syntax.txt | d5fc45a17bd7c5549369569cc97784a3abaf931ad1996dd54001010c563470db
C30 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/records/describe.json | c07e1144f7793e738d755478e344df3c8187de49c143694e486b8c6843f95893
C31 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/describe_r2.py | 0db891ee72af3910c6fa8e4973bae9e968bada2a1bc9e0a1a460bb4bc98989e4
```
