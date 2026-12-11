# CL829 GPU v4 r2：接受本机审计修订，补齐当前包的发送与收尾入口

Tier 1 - 若把本机审计通过误当作目标运行许可，会发送错误候选或留下无法归属的运行；以保留的精确包和本机发送演练恢复。
Action: none
采用 cl635 发布、research-core 现行快照、核对纪律 v4、提交检查 v5。输入为本次交付、实际包及上一轮裁定；本轮输出为本机验收裁定和准入封装要求，不产生 GPU 支出。[C01][C02][C03][C04][N01]

## 本机审计裁定

**接受 v4 r2，关闭上一轮并发归属 MUST。** 直接绑定核对、13 项包成员、嵌入载荷与渲染请求重建通过；独立复跑 42 项继承回归、2 项 v2 对照和 20 项并发用例，均符合原期望。20 项中含 2 项 v3 对照，不另算为新增通过项。[C03][C05][C06][C07]

有序及交错的原审查轨迹在当前包均通过；缺继承返回、错 PID／FD／对象世代、会影响复制表判定的共享 close 竞态均拒绝，单行 fork 与尚未结束的共享 close 重叠也被覆盖。实现没有以无条件放行未知子进程代替继承证明。[C05][C07][C08]

运行端请求、内外参数和科学配置相对 v3 逐字节相同。本轮没有发现需要继续改动审计器的新问题；不派发新一轮通用审计器测试，也不重跑已接受的 CPU 成员、聚类和种子次序成果。[C05][C09][C10][N01]

## 118 实测准入：收窄为发送与收尾集成

**本文件尚不放行 118 实测。** 当前交付给出了远端程序及参数，尚未给出绑定本包的完整本机发送／回收调用。现存 run_scope_validation_118_candidate.py 选择 prepared_recovery_v1，并读取旧 supervise_scope_validation_118.py；它不能作为 v4 r2 的发送入口。这是发送绑定缺口，不是 v4 审计器再次不合格。[C03][C05][C11][C12][C13]

继续既有本机准备权限，交一份紧凑的发送与收尾集成材料。可复用现有 transport，也可交明确、可复放的调用封装，不要求重造传输层。不得在本轮连接 118、部署或试跑。[C04][C14][N01]

| 性质 | 沿用的约束及必须失败的情形 |
|---|---|
| 发送的是已审包 | 将当前清单、外层 argv、远端程序原始字节、配置和收尾审计器绑定到实际调用。替身传输接收的字节应与包一致；换成旧包、改一个字节或改变参数应在发出前拒绝。不得只校验一个未被发送的副本。[C07][C09][C11][N01] |
| 第一次写入前完成目标事实核对 | 沿用首命令 nvidia-smi、主机和卡别、工具非特权、源文件摘要、两根不存在及真实 NAS 挂载证明。当前目标程序检查父路径的规范化后即创建两根；不能把稍后的训练入口挂载检查当成第一次写入前证明。准入封装应明确在哪一步拒绝错误／缺失挂载；无安装、降级或改用本地同名目录。[C02][C15][N01] |
| 有界执行及证据收回 | 沿用候选的 400 秒子运行、TERM 20 秒／KILL 10 秒收尾，不延长预算。绑定退出回执、policy、原始 trace/stdout、实际 GPU 归属和残留、私有 IPC 清理、设备设置前后证据及本机审计输入。缺任一必要证据、非零／超时／失联不能报告成功，不能自动重试或批量清理共享资源。[C04][C15][N01] |
| 审计通过与设备证据复核分开 | 当前运行回执的 ready_for_offline_scope_audit 是进入离线审计的条件，不是设备副作用已获接受。保留实际 ioctl 与进程／卡别证据，交回复核；不将本次范围验证转换成正式训练或科学数值验收。[C04][C08][C15][N01] |

执行方把上述性质并入既有目标验收计划，每行给实际检查脚本和摘要、正常例、单字段反例、预期来源，先记录计划摘要再做本机替身发送／回收演练。未改的审计器与 CPU 证据直接引用本裁定，不重复整套验收。若已有匹配材料，按第 0 步交其路径和原始回执即可，不重做。[C01][C02][C05][N01]

停点来自 research-core 的明确要求：Tier 2–3 “read everything”，且验收计划是 “part of the existing pre-launch delivery”。本轮尚未闭合实际发送链，也未完成原训练入口全依赖的 Tier 2 阅读，不能签发启动许可。待上述集成交付，下一轮直接审具体入口、配置、支出和收尾，目标是一次有人值守的有界验证，不回到已经接受的本机审计器分支。[C01][C04][N01]

## 阅读与证据限界

前提已闭合：当前交付与直接声明、计划与检查回执、生产器、完整审计差异及实际源码、包清单／嵌入载荷／配置／请求、运行端控制器、隔离布局和探针、旧发送客户端及其传输实现。当前计划回执与版本一致；没有独立会话时序证据，不把文件时间推断成事前登记的证明。[C03][C05][C07][C08][C11][C14][C15][N01]

背景复读旧 GPU 资源边界裁定；附带闭合复查上一轮的两条原并发轨迹及 v2 对照。交付未附按角色排序的完整前提底单，不能声称做过全表最低摘要抽样。未核：当前目标事实、Linux/CUDA 实际行为和真实设备副作用，以及上述 Tier 2 依赖；本轮没有远端执行。[C03][C04][C05][N01]

审查方首版工具在所有执行方用例通过后，误把一个输出前缀应包含的记录数写为 42；实际上它含 23 项，其中 2 项是旧版对照，另 21 项回归使用不同前缀。另存 audit_r2.py 核两类前缀，合计仍为 42 项当前回归与 2 项对照，未修改被审测试或其期望。首稿、首输出和错误输出原样保留；这是本机汇总工具错误。[C05][C06][C16][N01]

第 0 步核相邻 CLAIMS 的 PASS 和收到字节摘要；如有证据反驳本文件理由，先列出。保留旧失败与旧版本；外部 .nv 和 ComputeCache 继续原样留置，禁止读内容、删除、改名、修改权限。CPU 接受裁定继续有效；本文件不改变其他会话的门。[C02][C04][C10][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl801_reviewer_tools_v5
READ | pc | T5\cl823_118_mtr_short_test\exec\remote_io_r2.py
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
FORBID | 118 | /home/thsxw/.nv
```

SUPERSEDED-OK run_scope_validation_118_candidate.py 历史发送入口作为缺口证据，不授予执行权限。

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\research-core_read_snapshot.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_GPU_BOUNDARY_V4_R2.md | 58ac53808c73d2f3af774b8e6cea040275d03f1f084e08526a2fd9b58a1c42f7
C04 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\SUPPLEMENT_CL829_GPU_RUNTIME_BOUNDARY.md | 03f77bc4ce5387086acc9e2f72a4197f1e0737d1dc978e92013a751f50c50a80
C05 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v4\audit_r2.stdout.txt | 198087596ce440078a5f262141846728f359b4c7e3d9f1bd3be03dc276a8a9dd
C06 | exec | T5\cl858_handoff_wayformer_review_4\gate_cl829_v4\audit_r2.py | 44e692c956c91651dab11b1b62523ed9f906ed4110a6ef4ea9ad193e3c16edb0
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\manifest.json | b95cfae9670a0328a177108798be5a882097d6ff47dd7f4fd04705f3588a680d
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\audit_gpu_boundary_v4_r2.py | 9cba6abdd215246482e1481773674eaf002ba263ab74097003170bf2e84518c4
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\candidate_remote_program.py | 33cfabf822a9354d6a5a1b064a89084d91f7dc9114e2d446803dda990bfc674f
C10 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\RULING_CL829_CPU_ACCEPT_GPU_V2_REVISE.md | fc4c117f8596e1dd3c98fe36ccaf9be78dbab0605474190d31e299f9c7fdbf1a
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\run_scope_validation_118_candidate.py | ea854f302109182baaa197b85e20017041d0303371a0ff26b7ebb73f1679b619
C12 | line | T5\cl829_mtr_formal_training_entry\exec\run_scope_validation_118_candidate.py | 22 | contains "directory = HERE / 'prepared_recovery_v1'"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\run_scope_validation_118_candidate.py | 29 | contains "supervise_scope_validation_118.py"
C14 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu_boundary_v2_target.py | f962d3e9d1feb5540761586dfd8c1e9d5a088356ec5144663f0f2dbffb70f56f
C16 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v4\audit.stdout.txt | fce9225f5e2842bb907d7dc6b417a3aa54fa9712290cc1060477545d52e6e2fd
N01 | nocode | 审查范围、后续集成性质与开放项，不声称已完成目标验证或授予远端执行
```
