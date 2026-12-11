# CL417 现场只读核查与监督接入
Tier 1 - 现场事实误判会影响影子落位，可由原始回执纠正。本轮 GPU 消费为零。
Action: read-only CL417_AB_SITE_READONLY_241.sh

按 cl635 active、核查纪律 v4。接收本地未知 session 分支的消费端结果。可在既有 241 日志包装器内执行一次 C01，使用原账户，CPU 前台只读。请求内容须与 C01 一致。脚本检查点名目录及其祖先、本进程视图，对绑定的启动脚本字节只作语法解析。返回的挂载信息按其实际查询路径解释。SSH 请求、退出码与输出保存在原本地日志。占用、权限不明或失联时记录原状，暂停相应现场步骤。[C01][C02][C03]

同轮完成本地外层监督接线。沿用已实测的 CPU 收容与退出逻辑，向影子 job 提供按需、限字段的宿主身份记录。不要把整个宿主 proc 或进程环境交给训练进程。自身视图的只读观测不能证明实际隔离成立；把必须在落位后核实的项留到相应时点。既有七项与 CPU 断线结案沿用。针对新入口先固定验收计划，核一次正常交接及身份缺失、断线或停止时无法越过启动锁。实现方式由执行方选择，达到既定门槛便交件。[C02][C03][C04]

本地只在 integration_r2 的同级新目录 integration_site_r3 写入。提交实际监督入口、逐件 SHA、原始现场回执、下一次最小落位申请。远端零文件写入，不启动监督进程、watcher、训练或 CUDA，不签署、不消费尝试。现场读回有疑问保全记录，不重发，不阻断独立的本地工作。输入限本派发逐名文件、报告逐件引用的工程文件和既有 CPU 退出回执中点名的工程源。禁止目录发现及读取保护资料。生产维持 HOLD。[C01][C02][C04]

```claims
C01 | exec | CL417_AB_SITE_READONLY_241.sh | f077340510c0b98f0bb9bd368d98d39a0e0cebc7d062ad6b3309052d2a7e5837
C02 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/REPORT_CL417_SHADOW_UNKNOWN_SESSION_R2.md | 5e3753b2fc3ee586688d74bd525c6a35ab6050755357d3b4abb58e5c62128c95
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/records/verify_consumers_loader_r2.jsonl | f852684f625cb0f873288a8923b0ccec66d91cc5182bbc321f80c74042d44bf6
C04 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_r2/PACKAGE_ROLES_UNSIGNED_R2.json | c62e4623e9552875f35b31f95ecc77fb48ace3b107835c4ad8740f6fda042cf4
```
