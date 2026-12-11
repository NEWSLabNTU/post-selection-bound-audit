# CL417 退出身份与真实断线见证本地交付
Tier 1 - 本地修订与冻结，现场 CPU 行为留待裁定。
Action: none

## 第 0 步

逐份核对裁定、同目录回执及 v4 纪律。裁定实算 SHA 与正本一致，回执末行 `RESULT: PASS`，五份绑定证据与冻结来源逐项复算相符。裁定点出的两个缺陷可在旧探针的 `absent_status`、`exact_identity`、`verify` 复核。旧字节保持不变；已接受的设备判定与授权草稿未重做。[C01][C02][C03][C04][C05][C14][C20]

## 1. 退出判定修订

认领仍要求完整指纹一致，包括 UID、argv、父进程、SID、NSpid 和 PID 命名空间。结案另走 `inspect_exit`，先核同一 boot 与可信无隐藏的宿主 `/proc` 视角，再区分以下结果。[C01][C06][C07][C13]

| 采样 | 结论 |
|---|---|
| 对父视角下原 PID 目录的两次点名访问均返回不存在，期间视角一致 | `gone`。[C07][C13] |
| PID 目录三个标记相同，原生 `stat` 两次 PID 和时钟相同，稳定时钟与原生日志不同 | `pid_reused`。[C07][C13] |
| 同 boot/PID/出生时钟仍可见，包括 argv、UID、命名空间外观变化或僵尸状态 | `original_still_present`。[C07][C13] |
| PID 子文件缺失或拒读、目录或出生时钟不稳定、boot/视角变化或视角过滤 | `UNKNOWN`，留样，不能凭该项结案。[C07][C13] |

计划、用例、测试脚本、修订程序、外层请求和清单在首轮离线检查前冻结。首轮 25 案全符合预期，17 项注入进程证据，8 项注入传输凭证。测试未访问真实服务器或启动替身。原探针到修订版的差异另存；冻结项在测试后复算一致。[C05][C09][C12][C13][C14][C19][C20]

## 2. 两个实际外层请求与独立监督

第一请求按原只读卡身份查询开头，绑定 241、`thsxw`/UID 1000090、原解释器和专用新路径 `/home/thsxw/cl417_exposure/ab_exit_cpu_disconnect_r2`。只在该路径独占建目录和写入两份已钉摘要的程序。controller 由专用的 `nohup setsid timeout` 会话启动，持久化自身、timeout 与私有 PID 1 下的分离 job/leaf 身份。前台 witness 与这条非 TTY 专用 SSH 关联。[C06][C08][C10][C11][C14]

Windows 端只在本次 SSH 报 READY 后结束它自己创建的单独 OpenSSH 客户端，保存客户端 PID、开始、READY、请求关断及实际退出记录。服务器必须在该连接 stdout 的 pipe/socket 上观察到 `EPIPE`，随后重新认领同一棵仍活的进程树。controller 只接受对得上连接和树指纹的见证，再让私有 PID 1 受控结束。没有观察到 EPIPE、没有存活树或身份换掉时，不能记成功。[C06][C08][C09][C10][C13][C16]

第二请求在第一客户端退出后只发一次。独立 SSH 四元组须与第一条不同；只读核已冻结的文件、同 boot/view、第一次 witness 及两监督进程和三层树的实际离场。最终成功需要本地关闭时间线和服务器断线、仍活、受控结束、六进程结案的时间线同时成立。无复用，host key 严格校验。OpenSSH exe 已固定并用本地 `-G` 验过配置展开，清单自身作过纯本地校验。[C06][C07][C08][C10][C11][C15][C16]

controller 总限 23 秒，私有 PID 1 自身上限 17 秒，第一客户端结束后留 7 秒独立读回，第二服务器读回子程序上限 6 秒。JSON 单件 8 KiB、有限文件数及 controller 日志上限将专用目录写入留在 1 MiB 以内。首个请求回执不明只收集既有证据，零重发。无断线证据时由私有 namespace 自行到时结束；超时、未能确认退出或读取不明均保持 UNKNOWN。实际写入与超时处置待批准后的原生见证。[C06][C08][C09][C10][C11]

## 3. 待裁定的动作

只裁定一次 case `cl417-ab-exit-cpu-disconnect-r2`。以 `FROZEN_REQUESTS.json` 的实际摘要绑定两份请求、探针、身份模块、Windows 监督器和原跑前计划，另行提供负责人批准及其精确路径与摘要。使用 `run_ssh_pair_pending.py` 的 `--execute` 模式、该清单摘要及单次批准文件；该命令的本地独占执行账防重。实际验证缺件是批准身份、服务器的实际认证与 EPIPE 可观测性、独立监督存活及第二连接确认。没有填写或代发实际批准。[C01][C08][C09][C15]

本地还请求了 WSL Bash 语法解析，宿主拒绝访问 WSL，两个 `bash -n` 均没有产生解析结果。请求结构检查和写入范围检查完成，未以本地构造当作 Bash 或 SSH 现场通过。冻结计划的首版回执因一条反例句缺出处退回，另存阅览版补引用后通过；清单仍绑定跑前实际原件。[C09][C14][C17][C18][C20]

## 前提与操作扫描

| 角色 | 精确证据与用途 |
|---|---|
| 前提 | 裁定、回执、v4 纪律、工程收尾、旧计划和旧探针，绑定范围及第 1 项的两处缺陷。[C01][C02][C03][C04][C05][C21] |
| 前提 | 新探针、结案判定、跑前计划、用例和原始输出，支持第 1 项及第 2 项可测试的合成约束。[C06][C07][C12][C13][C19][C22] |
| 前提 | 两份完整外层请求、Windows 配套程序、发布清单和本地 SSH 配置展开，支持第 2–3 项。没有新增 SSH 编号、服务器时间或服务器日志。[C08][C09][C10][C11][C15][C16] |
| 工具 | 本地组包程序、源码差异、冻结审计与阅览版勘误。核前后摘要一致，未以替代方式重跑被拒的 Bash 解析。[C14][C17][C18][C19][C20] |
| 缺件 | 本次 CPU 执行账、远端独占根及断线与退出结果都未生成。审计只查本地确切的执行账路径，现场未探测目录。[C09][C20] |

本会话自用 Codex 扫描覆盖点名本地读取、新包写入、注入数据测试、本机 SSH 配置解释及受拒的本地 Bash 语法检查。两份待执行请求分别 392 与 20 行，文本破坏性命令模式零项。实际本轮服务器连接、现场信号、替身运行、远端写入和 GPU 尝试均为零。扫描不覆盖其他会话、既有监控及服务器真实环境。生产与 GPU A/B 保持 HOLD。[C01][C14][C20]

```claims
C01 | sha | RULING_CL417_EXIT_PROBE_IDENTITY_AND_DISCONNECT_r2.md | 630cfb4f78ccfbd1d89320169ccc0de60512925a97632540ece890c639b3b741
C02 | sha | CLAIMS_RULING_CL417_EXIT_PROBE_IDENTITY_AND_DISCONNECT_r2.txt | 9b622271cf7b08681e31cab23fbb653a6b253983902d20ee4fc1abbb57401a6e
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/REPORT_CL417_SHADOW_ENGINEERING_CLOSEOUT.md | b0d8b86036fb834837e72c4e3bb20a1fce1365ca9c03261a4e4d6621d4cc66f1
C05 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/cpu_exit_probe_pending.py | 7d3824dc2c009bc8bd517d7d16516b280fe52faee91d627c9b89b673f8ad616f
C06 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/cpu_exit_probe_r2.py | 698df6e5534b5b3262439ec9d135a133c33eabecc1ebb896a340a62ad477d20b
C07 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/exit_identity_r2.py | 0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4
C08 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/run_ssh_pair_pending.py | 3ce0fd85b12fbe97939686c9e6eda89e6402f276d339de48fe986e0dc4b7de98
C09 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/FROZEN_REQUESTS.json | c28fe060d9bb4072846794605e92bfaf931f3df146dfb812c6d0b8b52e81546f
C10 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/request_01_frozen.sh | c462a431e367a6a970bb794275c215ab22d71fd9e8f0501d2c5c6343228b4ad9
C11 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/request_02_frozen.sh | 62bea86e7e0e010a3f1b4b87d66bf1e7a58fb1467914d6343ab642962170d90c
C12 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/records/offline_pre.sha256 | 7c27e3bee8b64440c4cc04c9baeef67e83639053ab6c90a091c7e3d83aecc446
C13 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/records/offline_exit_results.jsonl | 938e60f63c0d91f7825cfa4dc6fda9e8cc49722d79664548cf7da907e0b621a1
C14 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/records/freeze_requests.jsonl | f2b70c17c59e8136faa62fc1159d81d4f88885b4c1fa6cd67564ad928bb481f7
C15 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/records/manifest_check.txt | 532dabd892c9a1d4d9ba632406211cd8cc571b056cbe45d55ff2b36c8eafdc22
C16 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/records/openssh_config_selected.txt | 0cb2cc7393007232143b94d52faf3b549341b2de9d6760422fa55dd7ab13a217
C17 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/records/bash_parse_status.txt | 6fc6a71f578f1c351b1ee754ac9b07bf468880af5784dc3c80333682056c3e66
C18 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/REQUEST_AND_ACCEPTANCE_PLAN_REVIEW.md | 0f373d65f111ddc09d6b2787ab27d7357cda8499adb87633bd4f5c37a40c2cb7
C19 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/records/exit_probe.diff | d0d43231df84350c0881e5820363df43fbb845ecfa18c666db100e26f453a469
C20 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/records/closeout_audit.txt | 98a1787dcab93d22a9585583ed2952845707c5ddfceb3b26dd255c53a8fa8e0e
C21 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/CPU_EXIT_PROBE_REVIEW_PLAN_R2.md | de0f64e27adc2994be113b36787e73b8e962f697f7b68aed2e17a66c97d11e0c
C22 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/REQUEST_AND_ACCEPTANCE_PLAN.md | c4568ad56eee97654089f86f91a01d20a202b3e9e0ab42702efe5f1970b7aa02
```
