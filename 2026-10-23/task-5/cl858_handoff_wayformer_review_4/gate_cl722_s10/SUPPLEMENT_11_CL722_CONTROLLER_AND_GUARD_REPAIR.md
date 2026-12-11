# CL722 补充 11：解除控制父进程误挡的修订与 nuPlan 护栏停步处置

Tier 1 - 本轮只读诊断与本机修订；错误归类可能影响后续共享资源，修订源码与验收计划返回后再核具体启动。此次不批准重启或后台运行。
Action: read-only
写于 2026-12-01 23:18。适用 cl635 发布、research-core、核对纪律 v4 与提交检查 v5。收件：交出 Supplement 10 停步报告 r2 的 CL722 执行会话。技能及路由沿本审查会话已读记录；此文件是新的范围裁定，补充 08–10 未被明确改动的约束照旧。[C01][C02][C03][N01]

## 1 结论与责任

WOMD 要修的是分类规则，不是 NAS 路线。最新保存读回中，两个未带抽次号的进程是已识别的控制父进程，计算子进程为抽次 18；本机调用原分类函数复现了父进程被判 cl739_wait。原补充 10 一方面允许后期抽次并行，一方面要求无组名进程一律等待，遗漏了控制父进程的身份继承，执行方此次等待符合原文。审查方修正这个遗漏。[C04][C05][C06][C07][N01]

nuPlan 最低组装速率仍触线的停步成立，不放宽 +10%，不删护栏，也不把它当网络中断自动重试。接收端在抛异常后才会执行收集语句，因此该触线窗口没有进入结果，不能编造精确慢幅或断言必然由本次 I/O 引起。23:03 的 142 读回检查的是 0009，未证明 0012 已推进或第三颗训练当前正常结束。[C02][C08][C09][C10][N01]

接受进度证据但不扩大含义：本机复算十一批、33 文件的元数据共 164,166,381,440 字节；0012 的 115 条块回执共 15,175,490,804 字节，与 PC 日志相符。它们是可复用块证据，尚非整批验收。四舍五入速率及传输各路速率不替代组装阶段的总速率护栏。[C05][N01]

## 2 WOMD：改规则，不能豁免 PID

下一版允许把**经过身份与祖先链证明、属于同一后期 CL739 运行的非 GPU 控制进程**列为不阻挡项。要求：[N01]

- 记录本账户进程的命令、PID、PPID、启动身份以及其实际工作子进程；控制角色必须与已核命令相符，证明后期工作进程来自该控制链。不能把数字 1095933、1095936 写成永久白名单，也不能仅凭名字含 CL739 就跳过。[C04][N01]
- 后期依据沿补充 10：可识别的抽次 ≥ 2。控制进程本身不带组名不再单独成为阻挡理由；未知计算进程、抽次 00/01、身份变更、祖先链不明仍阻挡。对进程交接的短暂空窗，可以保留同一控制进程启动身份下已验证的后期状态；失去身份连续性则不继承。不能借空窗豁免新运行。[C07][N01]
- 不读 CL739 配置、结果、特征或登记内部文件；只用进程元数据。其他登记训练仍按自身计时护栏。48 MiB/s 上限、nice 19、idle I/O、挂载身份、任务写根、试传与逐文件摘要要求不变。[C07][C11][N01]
- 验收至少覆盖真实保存的父子链、抽次由 02 改成 01、父 PID 相同但启动身份变更、未知计算子进程、控制链断开及工作交接空窗。正常后期控制链不得永久等待；反例不得被允许上传。[N01]

当前 r2 等待进程不热改、不另起第二个上传者；本轮也不授权对控制进程发信号。交回 r3 工具、旧新差异、具体部署／切换／试传入口、源摘要和事前验收计划，审查按实际入口放行。切换方案只涉及本任务旧上传者，须先识别并确认退出，CL739 进程不动。[N01]

## 3 nuPlan：保留成果，先补诊断，再定续跑时机

现在可沿既有包装器做一次只读收尾，首条命令仍 nvidia-smi，输出写本机新记录目录；不创建远端监控循环：[N01]

1. 运行已绑定的 nuplan_readback_142.sh，复查完成回执；运行已绑定的 142_batch12_guard_stop_request.txt（作为 shell 请求，其前先执行 nvidia-smi），更新 0012 分块回执、部分组装大小和验证进程状态。这两项读取文件元数据与回执，不重读大块训练数据。[C12][C13][N01]
2. 核现有接收器摘要后，只调用它的 mark 子命令，参数为 train-s02-batch-0012、1、空 JSON 对象。保存完整返回或拒绝；这读取已绑定训练状态与计时，不调用 open、chunk、verify、prefix、retained。训练是否正常完成由既有配置／PID／终态约束判断，不以“GPU 没进程”或网络恢复代替。[C08][C14][N01]
3. 本机解析原 PC 日志：保存批次原基线、可见窗口、限速历史和偏移；可从已有计时／回执中确定的就重算，不能确定的触线窗口注明缺失。禁止为了重现旧停点先重新组装。不要以重新启动取得较慢的新基线来消除原违反。[C08][N01]

修订接收端的观测性质：每个组装／读回窗口的基线来源、计时文件身份、起止偏移、有效步数、中位数、变化、当前速率及决定，先持久化再退出；触线、正常和无新步数的窗口都要可追溯。无新计时数据不能视作护栏通过；已有历史缺口不得用合成值补写。此改动不放宽原判据。[N01]

后续默认路径：若绑定的第三颗训练仍活动，先保持大规模组装／续传暂停；没有足以解释旧触线的证据，不反复尝试最低速率。若核实正常完成，补充 08 原有的训练完成豁免可适用，提交精确续跑入口后恢复；异常结束或身份变化仍停。若希望训练活动期间恢复，先交原基线和时间窗口诊断以及不改变 +10% 判据的低干扰方案；不在本轮批准新的基线、阈值或 I/O 探测实验。[C07][C11][N01]

续跑候选从首个未完成批次处理：已验收 0001–0011 不重传；0012 先核现有块身份后复用，残留组装原样保留并用新输出名完成，不把块齐全当作整文件摘要通过。空间预检须计入保留块、残留组装和新副本，不能只在新建批目录时检查。两次调用互斥；最终证书仍须逐文件与 243 原证书相符。工程实现由执行方选择。[C05][N01]

## 4 当前范围与一次性交付

现在授权本机修订／合成检查及上述只读状态查询；**不授权修改远端入口、结束或重启旧上传者、恢复 relay、组装、上传或训练**。原因是 research-core 的“批准要点名可执行文件”与 Tier 2 事前验收要求：现有入口没有新分类与失败窗口留证行为，修订后的入口尚未交付。此处不再向负责人索取抽象许可；执行方一次交齐，下一轮按具体字节裁定。[C01][N01]

每条修订性质给出检查脚本与摘要、期望来源、正常案例和单字段失败案例；两线可分别交，WOMD 不等 nuPlan。保留首败、旧候选、停步和原始计时证据。交付后停在远端切换／续跑前。[N01]

```access
READ | pc | T5\cl722_mtr_trial_dispatch
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl801_reviewer_tools_v5
WRITE | pc | T5\cl722_mtr_trial_dispatch
RUN | 241 | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\status_womd_r2_241.sh
RUN | 142 | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\nuplan_readback_142.sh
RUN | 142 | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\142_batch12_guard_stop_request.txt
RUN | 142 | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py
READ | 241 | /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
READ | 241 | /proc
READ | 142 | /proc
READ | 142 | /tmp3/thsxw_cl722_supp06_20261129
READ | 142 | /tmp3/thsxw_wf/formal_v3_2/daemon_state.json
READ | 142 | /tmp3/thsxw_wf/train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl
NOWRITE | 142 | /tmp3/thsxw_cl722_supp06_20261129
NOWRITE | 142 | /tmp3/thsxw_wf/formal_v3_2/daemon_state.json
NOWRITE | 142 | /tmp3/thsxw_wf/train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl
```

RUN 接收器一行严格限本文件指定的 mark 子命令；已追过该分支，guard 读取状态、timing 以 rb 打开计时文件，均不调用写函数，NOWRITE 对应这三个路径的此次调用。任务根 READ 只限点名回执、程序摘要与元数据，不扩大到 H5 内容或其他数据；proc 仅限本账户任务识别。挂载只查 mountinfo/findmnt，不遍历 NAS。保持既有 CL739 内容禁读和其他主机／训练禁操作。此访问清单不撤销既有等待进程按原入口写自己的日志。[C14][N01]

已读角色：管辖补充 08–10 与前一 gate；本次报告及22项绑定、最新两机读回、原分类／控制／接收源码；本机复算完整回执／PC 块日志及父进程误挡。工具验收表均已读。未验证：当前实时训练状态、未存的触线窗口、远端新候选、数据块字节独立重验；不能据这些开放项放行。[C02][C05][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope\skill_reading.json | e156c2971fe89dcaa31039dfa765f61dae5e5fd02991e5f0b02970f5bb87c612
C02 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_SUPP10_NUPLAN_GUARD_AND_WOMD_WAIT_20261201_r2.md | 1c9abd67ac1e55c59509a094660cd155c0aad0ed7fab9aab51174d789b69759e
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\241_vpn_restored_status01_stdout.txt | 7ee5b2056b6480ace79b4cc6ad2bfeacedff9aba79e57bd2115edafb2bf4ec22
C05 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl722_s10\audit.stdout.txt | 111b9c2d861a1a04cf9c21ed367576ccccca3011c23219470dd1fdabb7a48366
C06 | line | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\womd_owner_mount_241_r2.py | 130 | contains "else 'cl739_wait'"
C07 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_10_CL722_RELAY_REBIND_AND_WOMD_PHASE2.md | f7e8b5d188e66b527696dc839801e99b5135b6d8cf9e1918bfe068c0bb73ddc1
C08 | exec | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | bf8d668c03e65fa0c691bc60917b7e4c87d6273eabf7e38cde2fe0030686da6d
C09 | line | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | 231 | contains "raise ValueError"
C10 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\142_vpn_restored_status01_stdout.txt | 509a510dd9395587d2a80133b67ba94dd7c98eb8dd6d6b5f319fd9bca8f65b54
C11 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md | a897290b63bb8bd45f73c404bcf084ca24bc905ccb4fa913c4ca94b87f83476d
C12 | exec | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\nuplan_readback_142.sh | c85b2d4bca0caa612541a4fabba0c4543e4dd580e703c7051d6ba417ed6a26c6
C13 | exec | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\142_batch12_guard_stop_request.txt | 2e6d5305e90e7434692f569d4f167a0bec8c534a370cdf24bd6d74d05dd2e9bf
C14 | line | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | 79 | contains "return {'mode': guard(), **timing()}"
C15 | exec | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\status_womd_r2_241.sh | fd92e132e5425d5e818957fe47f48e351034c03a6066d40ff4996f1be15a900b
C16 | line | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\womd_owner_mount_241_r2.py | 241 | contains "blocked.append(row['pid'])"
N01 | nocode | 前瞻性边界修订、诊断与交付要求，不宣称当前源码已经实现新行为
```
