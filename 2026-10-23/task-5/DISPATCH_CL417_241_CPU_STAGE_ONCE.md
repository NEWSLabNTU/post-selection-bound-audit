# CL417 241 CPU 现场落位与 GPU 决策材料
Tier 1 - 前台受控 CPU 工程核验，错误可隔离在专用目录内；下游 GPU 启动须另批。
Action: run cl131_post_seed2_tools/phase_b/ssh_log.py

按 cl635 active / v4。接收 #2865、监督离线断言和角色表。此次批准一次 CPU-only 落位及有界前台验证。目标是一次带回 GPU 决策所需的现场工程证据。原件已证的语法、归属及 CPU 断线不再排演。科学结果不在本轮范围。[C01][C02][C03][C04]

**路径决定。** r3 排他发布 witness_origin 和门锁，准备超时还会锁存 hold。将一次性 CPU 见证留在专用兄弟根 /home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-cpu-r3；拟用 GPU 根保留给真实尝试。CPU 根符合 r3 的根名检查。在 #2865 已验的父目录下复核主机、GPU 身份、账户、祖先与链接；如 ab_shadow 缺失可排他创建，若已存在只接受同属主的真实目录。CPU 根须排他新建。遇占用保全原状。输出限 CPU 根，写入量在跑前按实际角色尺寸、合成探针和有限回执算定。GPU 根不写。[C01][C02][C03][C05]

**同轮实施。** 通用日志入口是 T5/cl131_post_seed2_tools/phase_b/ssh_log.py。使用 python cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script <本地固定的CPU请求文件> --timeout <覆盖核准预算及读回的秒数>。包装器原样传输；同一请求开头先按上次成功脚本查询 GPU 身份并核主机/账户，再写入。先在本地生成请求、合成 CPU 客户端、精确角色表与 prepare_scope 材料，锁定 SHA、命令、预算和验收计划，自核后直接执行。签认范围是此次 CPU 准备。必要模块从 C04 的逐名角色取原字节，核远端实件 SHA。授权范围内的生成和落位无需分轮请示。原包装器若拒绝请求，不绕过拒绝。若回执不明，保全现场，只读查本次确切记录，禁止重发有副作用的请求。[C01][C03][C04][C05][C06][C07]

**现场门槛。** 前台有界运行，沿用原 900 秒 CPU 总预算，内含退出及读回；所有替身、broker 和私有树随本轮收束。用实际 r3 组件与纯 CPU 客户端确认真实私有 PID 1、私有 proc 和 pid/mnt/net 标识、实际 cgroup 及目标盘；跨 namespace 的 Unix socket 用 SO_PEERCRED 鉴别，返回限字段；同一个启动锁在 hold 后拒绝无副作用替身，验证原子发布。提交现场身份、原始回执、实测停止及退出状态。允许临时有界进程，禁止遗留服务或等待后续批准的活进程。不可调用 request-launch、watcher、训练入口、CUDA 或创建 GPU 尝试标志。普通只读 GPU 身份查询沿用原流程。CPU 检验过期的 PID/namespace 不作后来 GPU 实锁。[C01][C03][C05][C07]

**交付即决策。** 达标直接带回现场回执、实际命令与 SHA、合成材料接受稿、拟部署清单及一次 GPU 启动决策页，列明当场才可绑定的活身份、剩余资格条件、放行者、消费点及 UNKNOWN 处置。以已有材料增补，不重写历史报告。遇失败给出失败调用、原始输出以及实际阻塞哪一步；继续其余独立项。本地写入新目录 integration_cpu_stage_r3，与 integration_site_r3 同级。输入限本派发点名文件及交付报告逐名引用的工程原件；禁目录发现、正式数据和封存资料。生产与 GPU 仍为 HOLD。[C01][C04][C05]

```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/REPORT_CL417_SITE_AND_SUPERVISOR_R3.md | 92ce6336da2dbcbc38dc231f5f8a87b044464d95af320f4decbce28def3a15d6
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2865_10.4.42.241/stdout.txt | a61fea2de628853504a48e0b655931b8c106e5eb5ee0a7851eb08d62d110c847
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/records/verify_supervisor.jsonl | 85b697662d9e66b33f098ad7637e9ff8ced18331b189cd323fa1f473782311ec
C04 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/PACKAGE_ROLES_UNSIGNED_R3.json | 1da7407a921752c5ec84e035a807cc87eebb1009b8cb627b493f8e1151310456
C05 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/supervise_private_scope.py | 34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b
C06 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C07 | sha | CL417_AB_SITE_TRANSPORT_241.sh | 282c0dc7438010807b25417a867f2b3c103f7f574da9bee04f0fe4ac961f1436
```
