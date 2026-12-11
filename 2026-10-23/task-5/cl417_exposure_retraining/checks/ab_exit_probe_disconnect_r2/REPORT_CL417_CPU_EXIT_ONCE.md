# CL417 241 CPU 断线见证单次执行回报
Tier 1 - 已完成的 CPU 实测及持久回执。
Action: none

**单次 CPU 断线见证通过。** 241 在第一条专用 SSH 确实关闭后记录到 `EPIPE` 和同一棵仍存活的进程树。第二条独立 SSH 确认六个点名身份均已退出。同一裁定只调用冻结入口一次，GPU A/B 与生产保持 HOLD。[C01][C04][C10][C11][C13][C15]

## 第 0 步

先按精确路径核裁定、原回执与 v4 纪律，裁定 SHA 等于通知值，回执末行为 `RESULT: PASS`。批准 JSON、冻结清单和入口分别匹配其摘要，初次调用前 `execution_records` 不存在，由包装器独占创建。纯本地清单检查通过，未修改冻结代码或请求。源任务提供两份请求的 Git Bash 语法检查通过信息；本轮利用的是已冻结原件及此次实际执行回执。[C01][C02][C03][C04][C05][C06][C07][C09][C15][C16]

## 验收与原始证据

执行依据为冻结清单中的跑前计划与既有 25 项合成用例。固定的现场正向条件是在专用客户端实际关闭后见同一棵活树、第二连接不同、第二回执有六项结案。单字段错配及缺件用例已经在此前离线验证。现场仅执行一对批准的请求，保持原判据和 23 秒／7 秒预算。[C01][C04][C05][C06][C07][C08][C10][C11][C12][C13][C15]

| 观察项 | 当场值 |
|---|---|
| 第一条专用连接 | Windows 客户端 PID 10920，先收到 READY，发出关闭时该客户端仍存活。台北时间 2026-11-25 00:53:24.225688200 客户端退出，返回码 1，对应本次受控关闭。第一条 SSH 客户端端口 52197，stderr 空。[C10][C12][C15] |
| 服务器真实断线与原活树 | 服务端于 00:53:24.277804988 在该传输 stdout 观察到 `EPIPE`，于 00:53:24.278878535 确认同 boot、同出生时钟的 init/job/leaf 仍活。所在 PID 命名空间内对应 1/2/3。原账户 UID 1000090，job 与 leaf 各有自己的 SID。[C11][C13][C15] |
| 受控退出 | 00:53:24.565607628 私有 PID 1 收到本次专用退出请求，当时原 job 仍活。namespace wrapper 返回 0，记录 controller 用时约 1.084 秒，低于 23 秒上限。[C11][C13][C15] |
| 独立读回 | 第二条 SSH 客户端端口 52198，回执 0、stderr 空。第二连接耗时 0.734 秒，低于 7 秒上限。服务器独立核对在 00:53:24.898558110 返回结果。六个身份的 PID 目录各连续两次观察为缺失，且 host PID view 与 boot 一致。原始第二 JSON 与包装器最终证据相同。[C11][C13][C14][C15] |

| 结案角色 | 宿主 PID | 第二连接结论 |
|---|---:|---|
| 第一条 SSH 的观察者 | 1677044 | gone，两次 PID 目录缺失。[C11][C13][C15] |
| timeout | 1677142 | gone，两次 PID 目录缺失。[C11][C13][C15] |
| controller | 1677148 | gone，两次 PID 目录缺失。[C11][C13][C15] |
| 私有 PID 1 | 1677201 | gone，两次 PID 目录缺失。[C11][C13][C15] |
| job | 1677243 | gone，两次 PID 目录缺失。[C11][C13][C15] |
| leaf | 1677289 | gone，两次 PID 目录缺失。[C11][C13][C15] |

时间线分别用 Windows 与 241 各自的单调时钟复核，跨机墙钟仅用于台北时间标注。批准请求的远端文件与认证范围仅限本次新 CPU 根和精确回读；本轮没有另做远端实际写入字节计量或 GPU 进程审核。本次 CPU 结果留作影子包的退出能力证据，真实 GPU A/B 运行与其进程身份关联仍需另裁定。[C01][C05][C06][C07][C13][C15]

## 前提与操作扫描

| 角色 | 精确证据及范围 |
|---|---|
| 前提 | 裁定、回执、v4、批准 JSON、冻结清单、入口、两份外层请求与原跑前计划。第一次外层请求 392 行，第二次 20 行。[C01][C02][C03][C04][C05][C06][C07][C08][C15][C16] |
| 前提 | 首次专用客户端回执及第 1–5 行 stdout，独立客户端回执及第二 stdout 第 1–4 行、两份空 stderr，最终处置与独占执行账。观察区间为台北时间 2026-11-25 00:53:22.861985900–00:53:24.950212300。[C09][C10][C11][C12][C13][C14][C15][C17] |
| 工具 | 本次独立核对脚本只核签发后的固定请求与保存原输出，核实相同字节、两端时间线、各 PID 出生时间和结案。它未探测远端、不执行原包装器。[C15][C18] |

Codex 扫描覆盖本回合精确路径核对、一次带 `--execute` 的批准调用和本地回执核验。扫描记录两份固定请求的破坏性命令模式命中均为 0。首条 SSH 的主动关闭只作用于本次自建的客户端；随后仅有已批准的独立读回，没有重发或附加 SSH。本次没有发起 GPU 尝试，未查询或调整既有 poll4。缺证范围是设备算力实况、写入实际字节数及其他会话或进程。[C01][C05][C06][C07][C09][C10][C14][C15][C18]

```claims
C01 | sha | RULING_CL417_CPU_EXIT_ONCE.md | 82fb9f4d884e676310c378e93878b514616802f96ac216350eea378d9348e292
C02 | sha | CLAIMS_RULING_CL417_CPU_EXIT_ONCE.txt | dc7a6f567fb65ee23396fcd63c71ed345a52f0211e4c8a2eaff1f54efcf226c5
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/approval_cpu_exit_once.json | 6c938b2ba63504494d5efc4edb5a66347acd7046b002369a4bf729100c0e8203
C05 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/FROZEN_REQUESTS.json | c28fe060d9bb4072846794605e92bfaf931f3df146dfb812c6d0b8b52e81546f
C06 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/request_01_frozen.sh | c462a431e367a6a970bb794275c215ab22d71fd9e8f0501d2c5c6343228b4ad9
C07 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/request_02_frozen.sh | 62bea86e7e0e010a3f1b4b87d66bf1e7a58fb1467914d6343ab642962170d90c
C08 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/REQUEST_AND_ACCEPTANCE_PLAN.md | c4568ad56eee97654089f86f91a01d20a202b3e9e0ab42702efe5f1970b7aa02
C09 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/execution_records/one_cpu_dispatch.json | 49cae49328c076d1fae6f29c990057e50c4db36f57a9db5f5b8d4f31e382a038
C10 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/execution_records/first_connection.json | 920b664701e7ed3f97261566f1e2c0cb45575fd8c6678f79ec6c850c1342c41c
C11 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/execution_records/disposition.json | ab080c6ae770dba31c407f74f77b183b7a4a1c190dff26154e35dc56ac01762b
C12 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/execution_records/first_stdout.txt | 00b36313476bd9cdc9c51484b8e8b9d822c442df0e84f1cc0cbba9f5c78d06b9
C13 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/execution_records/second_stdout.txt | a51214077f0e6d6dfdda29265e1b48d412c9868198404e875fae8e6186b12caa
C14 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/execution_records/second_connection.json | 8102d83c4ab114448af9a326895d5d2c9abbbad11118482945671e7440ff825b
C15 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/records/verified_cpu_exit_once.jsonl | 2ca6a18cc67098edd40a4743bb49ffdec4fef5f265849059cb5aef23bfc0c7d3
C16 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/run_ssh_pair_pending.py | 3ce0fd85b12fbe97939686c9e6eda89e6402f276d339de48fe986e0dc4b7de98
C17 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/execution_records/first_stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C18 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/records/verify_cpu_exit_once.py | 2c927e4fe2421bb92399d01d8c549b02d4d2e6498dcb75d7a43c1ff723c2f215
```
