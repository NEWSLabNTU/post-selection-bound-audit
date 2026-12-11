# CL829：写入隔离修复准备及新的运行时边界停点

Tier 1 - 若把局部本机检查当作目标机修复通过，会掩盖旧失败或引入新的外部命名空间操作；保留候选与证据，运行时边界裁定后另绑修订。
Action: none
写于 2026-12-01 20:58。本次依据受限恢复补充，采用 research-core、核对纪律 v4 和提交检查 v5。[C01][C02]

## 1 决定与第 0 步

**GPU 候选尚不具备目标机执行条件，未发送到服务器。** 本机准备与规定反例已完成；完整旧轨迹清单进一步显示具名 IPC、字符设备打开与自身线程名称接口的依赖。当前候选没有放行这些资源，不能凭本机 PASS 申请直接继续 GPU 冒烟。[C03][C04][C05][C06][N01]

恢复补充的收到字节、相邻 PASS 回执和九项直接摘要绑定相符。旧的两个成功目录创建仍保留为失败，未清理或访问外部目录，未扩大环境例外表。恢复文本关于新范围问题按 A 停的要求适用于本次发现，故新增修复步骤到此停止，既有 CPU 作业按原请求自然收尾。[C01][C02][C07][N01]

## 2 本机修复材料与实际验证范围

候选把 HOME、CUDA 缓存及其他缓存/临时位置绑定到新的任务子目录；外层解释器在正常 site 初始化之前启动标准库 guard，再进入原有入口。另有继承到子孙进程的 Linux Landlock 写入限制候选，要求 ABI 至少为 3，不提供关闭限制后的继续分支。[C08][C09][N01]

这套源、配置、策略、完整传输 packet、渲染后的远端程序和命令均已保存。它们是审查材料，没有部署或运行。`prepared_recovery_v1/config.diff` 的变化限于运行身份、输出、副本和记录位置；投影去掉这些明确列出的簿记字段后，科学配置与原原核子集冒烟相等，包含原入口摘要、模型/算子、样本与次序、种子、精度、批量及段长。[C03][C10][C11][N01]

已存本机检查为 29 项 PASS，另有缺一份轨迹与重复一份轨迹的两个反例均按计划拒绝。实际 PC 子进程和孙进程验证了启动环境继承；Linux 系统调用只测了接线与拒绝分支的替身，未测真实内核执行或 CUDA。目标机支持情况仍是开放前提。[C04][C12][C13][N01]

验收计划在上述新检查执行之前记录并提交通过；首次提交拒绝属于缺少句内标注，原回执保留，修正的是表格与预期来源段的 C/N 标签，性质、输入与预期不变。[C08][C14][N01]

## 3 九份轨迹清单与发现机制

机器清单对照保存的监督器请求/退出标记，纳入九份失败、重试与成功轨迹，逐份绑定原字节、大小、子进程退出、已见 PID、未解析调用与覆盖限界。旧轨迹只有文件类事件，不能补造完整父子关系；清单明确保留“历史范围不通过”和父子树未证明。修复后的新运行将单独判定。[C05][C15][N01]

首次清单工具依赖监督器文件名，只找到六项。原始头部诊断确认其余三项写成通用 request 文件名，退出标记仍在同一批日志内。r2 只修复发现规则，复用原九份清单与检查函数，在同一批本机日志上重跑一次；未重新导出或启动 GPU。首次失败、诊断、修复理由和差异均保留。[C15][C16][C17][C18][N01]

新检查器还原 unfinished/resumed 调用，保留未知调用、未闭合进程、失败退出及相对路径未解析状态；外部成功写入拒绝。旧缓存目录即使返回 EEXIST 也不被算作新修复通过。旧记录缺少 fd 路径注释而产生的未解析项继续列出，不通过删除项目减少它们。[C04][C05][C19][N01]

## 4 新停点：需要界定的运行时资源

五份原本成功的 GPU 片段各有具名信号量的创建、链接及删除，合计 20 个去重系统调用行；这不是本轮新增远端操作。一个具体实例是原原核 A 片段：[C06][C20][N01]

```text
105496  openat(..., "/dev/shm/sem.p3S75T", O_RDWR|O_CREAT|O_EXCL, 0600) = 46
105497  link("/dev/shm/sem.p3S75T", "/dev/shm/sem.mp-e6xcqemx") = 0
105499  unlink("/dev/shm/sem.p3S75T") = 0
105500  unlink("/dev/shm/sem.mp-e6xcqemx") = 0
```

原始完整行、PID、轨迹摘要和其他四个片段在 IPC 证据中逐项保存。旧范围解析器将整个 `/dev`、`/proc`、`/sys` 排除；这一做法没有把具名共享内存条目单独报出。新增候选保持原任务写根，所以这些命名空间操作会与其限制冲突，不能自动加白名单后报告成功。[C06][C20][C21][N01]

此外，原轨迹成功打开了 `/dev/nvidia0` 的读写设备句柄，以及 `/proc/self/task/<tid>/comm` 的写句柄。前者不能仅凭打开标志等同于在该卡启动计算，后者的文件类轨迹没有记录后续写数据。它们与新建普通文件不同，但也不能由执行方自行把整个伪文件系统排除。当前候选的字符设备表没有 nvidia0，线程接口也没有单列放行。[C06][C09][N01]

**需要裁定的是运行时资源边界。** 建议维持原普通文件写根，先明确具名 IPC 的隔离方式，以及本进程线程命名、设备枚举 I/O 的准入范围，再另存和复核候选；当前不请求直接运行这套候选。不触碰现有外部缓存，也不把既有目录或已清理的 IPC 条目现状当作证据。[C01][C02][C06][N02]

## 5 CPU 后续与 GPU 验证分开处置

WOMD 原归因已自然结束并只读取回；独立交付绑定完整结果。它支持 100 分片、486,484 对 486,991、参照缺失零和 507 条描述性关联；不等同于正式物理成员冻结。nuPlan 状态以独立的最新收尾记录为准，不从中间进度宣称全量通过。[C22][C23][N01]

| 可以独立审查的后续项 | 既定脚本与输入 | 当前处置 |
|---|---|---|
| WOMD 正式成员映射及三种次序 | `prepare_womd_membership_241.py`、`run_womd_membership_241.py`；本次完整归因汇总与原 v2 参照 | 需要另行恢复新增 CPU 步骤；本轮没有发送 [C24][C25][N01] |
| 数据集各两次聚类及比较 | `prepare_cluster_cpu_job.py`、`run_cluster_cpu_stage.py`；各自完整物理成员与指定次序 | 成员产物通过后可独立于 GPU 修复审查；本轮未接续 [C26][C27][N01] |
| 118 的隔离验证 | 本次 guard、配置、packet、监督器及计划 | 资源边界未决，候选 NOT_READY_FOR_TARGET_EXECUTION；先修订材料再作目标机许可 [C03][C06][C08][N01] |

正式训练、守护进程、S1 单精度误差、数据专属准入和原完整数值验收继续受原条件约束，本次没有解除这些条件。[C01][N01]

## 6 前提、命令扫描与未读项

底单由已保存的 `collect_recovery_delivery.py` 从本任务的实际候选与记录生成，含生产者、源和产物摘要及读取限界。角色按本报告实际用途解释：配置 diff、监督器 diff 与原/新清单代码也升级为第 2–4 节前提，不能只按工具关闭。所有原件均保留。[C10][C18][C28][N01]

| 角色 | 已关闭的文件或记录 | 支撑项 |
|---|---|---|
| 前提 | 恢复补充及相邻回执、第 0 步输出、v4 纪律 | 第 1 节的受限范围 [C01][C02][C07] |
| 前提 | 计划、本机测试输出、原配置、候选配置 diff、代码/策略/packet 与渲染字节 | 第 2 节的候选和本机限界 [C03][C04][C08][C09][C10][C11] |
| 前提 | 原九轨迹、机器清单、首错/诊断/修订差异、原始资源调用与 IPC 提取 | 第 3–4 节的保留和新问题 [C05][C06][C15][C16][C17][C18][C20] |
| 前提 | 两项既有请求、只读快照、WOMD 原结果与退出回执 | 第 5 节的收尾；未把候选当正式启动 [C22][C23] |
| 背景 | 已读同摘要的聚类缓存计划；PC 副本计划 | 后续工作背景，不作为本轮运行许可 [N01] |
| 工具 | 本机生成器、检查器、底单及请求扫描源 | 保存实际比较范围；有结果才作事实依据 [C10][C28][C29] |

本次请求扫描覆盖初始两次 CPU 查询轮的八份源/SSH 请求文本，词法风险候选为零；118 查询的源通过原 INPUT_SCRIPT 摘要另绑。随后 241 收尾查询、WOMD 文件取回、nuPlan 收尾查询有各自不可变的新目录，未虚称已被这份较早扫描覆盖；其原始请求另列为前提。扫描未覆盖的本地编辑、读取、摘要和合成子进程均限于自身任务目录；渲染的 GPU 请求未发送。[C07][C22][C23][C29][N01]

背景抽读沿用已读同摘要的聚类缓存计划；本次偶然关闭抽读为清单发现修复理由。原 long-trace 字节经程序完整读取与摘要核对，未把机器扫描说成人工逐行通读。当前未读或未验证：真实 Linux guard 支持、目标机 CUDA 下的执行、外部目录内容、实时 IPC 状态、新聚类或正式训练产物；本报告不依据这些项作通过决定。[C05][C16][C28][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope\SUPPLEMENT_CL829_WRITE_SCOPE_RECOVERY.md | 2c2ee158faee4a880092000789e474323dcdf9ffe2be9e528056f3ee6127bfd0
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_recovery_v1\candidate_remote_program.py | 6355aa6d0bcbfba0c0dd8bc9f062e2c9cb14a9ad19c6916b9c952df298c4fbf9
C04 | output | T5\cl829_mtr_formal_training_entry\exec\records\scope_recovery_local_tests_v1.txt | regex "cases": 29 | exactly 1
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\recovery_trace_inventory_r2.json | 7f8e56d98db1d9b94d815195f62e81c1aa4120c91dfa2c528b6212f62be98e83
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\records\scope_recovery_history_candidates_raw.txt | 03345c21f75493748aae967c0a615a4849311689f3eae941eaf91b5ac4d56ba0
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step0_scope_recovery.txt | 2579eb382eac89ab3f86d6235c795cf366eac1c8efe91ff011c6a6ab9a642f43
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\RECOVERY_ACCEPTANCE_PLAN_CL829.md | 73b5e5488f91600fe26520bbcb0ec6809a04291af119186b1b5d84d93f63e09c
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_recovery_v1\policy.json | a1aae783e4caab401803df5d5401bbe1de0998f080e52baad18aa3649d1aa9a6
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\records\recovery_delivery_index.json | bdd1e035fcf3c399e1536264511aeb64e8a885de0b61bffb706f421edc6d57c0
C11 | output | T5\cl829_mtr_formal_training_entry\exec\records\scope_recovery_preparation_v1.txt | regex "science_equal_after_bookkeeping_projection": true | exactly 1
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\records\scope_recovery_inventory_negative_cases.txt | 5d19a5bb53275fbd100144a627fa00b9b54f768ecf28c2ed1435fd760a430262
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\test_scope_recovery_local.py | 40768cb9980167d0d791180810d9bae400cfe281177bf2e1ae05b3e99e82bba9
C14 | output | T5\cl829_mtr_formal_training_entry\exec\CLAIMS_RECOVERY_ACCEPTANCE_PLAN_CL829_2.txt | regex RESULT: PASS | exactly 1
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\records\scope_recovery_trace_inventory_v1.txt | 9a409e601d7ab139a5dac8a9795dbe71173ab003b46a9886fa4fb7cedcdec58a
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\records\scope_recovery_inventory_repair_reason.md | 7323bca955169eabfe5b541059d5656f448135833a869199adf57c374ed6a0a7
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\records\scope_recovery_inventory_diagnostic.txt | eff1659c0c002d16f99be8c449e0238cfcadfc73c4267c934813b6340f3134d0
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\records\scope_recovery_inventory_repair.diff | 9cc46e089e98720434e0772fb15ce80c79af4b000196234f0bfaff9d271c6e5e
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\check_recovery_trace.py | 820a4e0792a76c561b6afc518e5282622138f83e6818c5b584b5041ce6795548
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\records\scope_recovery_ipc_evidence.json | a05035d432264ce29037ae5c963bcb53c108141ebab2b9c1beab090c3133e86d
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\check_pre_supp05_trace_scope.py | 9bfd4b8050bd941e1af58e4dfb22c21605ae1464ba659eed009dbac93212858d
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_ATTRIBUTION_RECOVERY.md | 81c0241303391ce9aabfa76b9a9894492d87981b5da31a73b1798e7679737733
C23 | output | T5\cl829_mtr_formal_training_entry\exec\records\cpu_durable_243_recover03\ssh_log\0001_10.4.42.243\stdout.txt | regex "progress_rows": 19 | exactly 1
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\prepare_womd_membership_241.py | 31bdc9c05a4b259dce1b8ada456bdf8df7b490d4b4f653aefe7bb137399c2b6b
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\run_womd_membership_241.py | c125f46b127f398bc0b9f26e51f9f4ffcc448c3472fc9b311bd76f6cd0876383
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\prepare_cluster_cpu_job.py | c31423e6a39f46f9268e238e529423a7858db666ecd8cda31d4458110db639e3
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\run_cluster_cpu_stage.py | 1072d03f4c2d3aba97638db569328692d76d63be770930cf4db6fe4022bbe021
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\collect_recovery_delivery.py | d98ef7c4a16ccad3cf906639963823f639734667d5277f51db50d8d4f0c573b7
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\records\recovery_request_scan.json | 4e711b4402759ed12cb17764411726184fd94f3441d033a72b144d1dfb1d2625
N01 | nocode | 已存观察、候选意图、文件范围与未作项目，不把本机结果扩张为目标机代码通过
N02 | nocode | 新运行时边界问题的处置请求，当前不批准或执行候选
```
