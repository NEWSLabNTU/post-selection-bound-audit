# CL722 补充 12：WOMD r3 切换放行；nuPlan 正常结束后有条件续传

Tier 2 - 本次放行可持续的任务上传与条件续传；错误会干扰共享资源或损害落地完整性，以身份守卫、限速、独占锁、逐文件证书及保留首次失败恢复。
Action: release [stage_womd_r3_241.sh, switch_and_trial_womd_r3_241.sh, launch_full_womd_r3_241.sh, stage_relay_r3_142.sh, launch_relay_r3.ps1]
写于 2026-12-01 23:52。适用 cl635 发布、research-core、纪律 v4、提交检查 v5；读取技能底单见 C01。收件：CL722 补充 11 执行会话。该交付 r2 已核，以下授权取代补充 11 的远端切换／续跑停点，其他科学、数据、共享作业和首次失败约束继续有效。[C01][C02][C03][C04][N01]

## 1 裁定

**WOMD：允许现在部署 r3，按已绑定入口结束本任务旧试传并启动新试传；新试传成功后允许继续全量上传，无须另等一次裁示。** 不能向 CL739 控制或计算进程发信号。[C05][C06][C07][C08][N01]

**nuPlan：接受候选，可部署 r3，但数据续传须等绑定的第三颗训练正常结束。** 保存的最后 mark 仍为 active，不是现在启动传输的依据。执行方取得当时的 normal_completion 证据且源、配置、PID 绑定一致后，可直接运行已绑定启动器，不必再请负责人批准；active、异常结束或身份变化均不能通过。不得另建后台轮询或不断启动失败的控制器等待。[C02][C09][C10][C11][C12][N01]

这是既定训练输入的工程搬运，未改变训练人群、次序、科学比较或登记设计，不开展新的昂贵科学实验。两条搬运线独立，不以 nuPlan 等待拖住 WOMD。[N01]

## 2 WALK：执行次序与精确入口

下列文件均在本机 cl722_mtr_trial_dispatch/records/supp11_20261201；执行前核 claims 中对应摘要。脚本经现有受控包装器发送；保留 LF 请求字节，首条远端命令为 nvidia-smi。入口被占用、部分部署或摘要变化时保存证据并按原纪律处理，不删旧文件以强行重跑。[C02][N01]

| 顺序 | 主机／入口 | 准入和截止 |
|---|---|---|
| W1 | 241 stage_womd_r3_241.sh | 新建 r3 上传器、控制链绑定及切换程序，读回摘要；保留 r2。[C05] |
| W2 | 241 switch_and_trial_womd_r3_241.sh | 允许切换程序按命令、父包装器、任务清单及 pidfd 识别旧上传者，向该任务上传者发 SIGTERM 并确认退出；不得扩大信号对象。之后启动 r3 单分片试传。[C06][C08][C13][N01] |
| W3 | 241 launch_full_womd_r3_241.sh | 试传退出 0、存在完成标记、该分片三个文件证书相符且挂载仍正确后启动 full。提交试传速率与分类读数，保留两阶段各自退出回执。[C07][C14][N01] |
| N1 | 142 stage_relay_r3_142.sh | 可先部署独立新接收器与恢复清单；部署不是数据续传。保存启动器要求的 142_stage_r3_meta.json 与 142_stage_r3_stdout.txt，须来自实际同一次请求。[C09][C10][N01] |
| N2 | PC launch_relay_r3.ps1 | 当次只读 mark 证实原绑定正常结束后运行一次。控制器再次核接收器摘要／恢复摘要／normal_completion，再消费既有证书并从首个未完成批次续传。[C10][C11][C12][N01] |

WOMD 每个阶段保留原 36h 时限、48 MiB/s 上限、nice 19 与 idle I/O；超时不是自动重启许可。控制链身份变更、未知计算、早期抽次或无法归类时照守卫等待／拒绝，禁止手改绑定或放宽分类。正常工作交接可按同一启动身份下的既有后期证明处理。[C08][C15][C16][N01]

nuPlan 保持单路总上限 12 MiB/s、原 1 MiB/s 底线和 +10% 判据及正常完成例外；原 0012 基线不改。恢复前确认旧 PC 控制器和旧远端 verifier 已退出，不得并行发送旧入口；r3 的 Linux 锁不被解释为会约束不使用它的旧程序。保留共有 PC 锁及 r3 数据操作锁，争用失败不绕过。[C11][C12][N01]

已验收 0001–0011 复核证书身份和文件元数据，不重传；0012 复用现有块并在组装时核摘要，旧残留保留，新建输出完成整文件回读。其后至 0020 逐批完成；最终交付每批三个实际物理路径和源端摘要。空间检查继续计入原残留、缺块及新副本，不能以已有目录为由跳过。[C11][C12][C17][N01]

网络短流等沿既有有限重试和纪律 E；摘要反复不符、源／范围变化、空间不足、守卫拒绝、锁争用和状态不明依原停点处理。断链或包装器超时不得推断远端已经退出；先核本任务进程和回执，再决定原授权范围内的接续，不擅自增加一次后台运行。[C03][N01]

## 3 EVIDENCE：本轮核实及实际运行仍须确认的事项

报告的 33 项摘要绑定与相邻 PASS 回执相符；五组只读 SSH 输出与各自回执一致。独立重算旧日志为 29 个可见窗口、9 次降速，原基线和偏移与恢复清单一致；十一批／33 文件以及第十二批 115 条块回执与输入清单一致。历史组装触线窗口仍缺失，未改写。[C02][C18]

独立调用同一检查器的四组函数，在临时小文件上复跑 19 项，逐项结果与交付一致，没有重写执行方验收文件。两份部署脚本的五份嵌入载荷逐字节匹配其点名候选，部署外壳为独占新建与读回摘要。19 项是本机分类／小流／合成窗口检查，不声称 Linux 争用或真实切换已通过。[C18][C19][N01]

生产者 prepare_candidates.py、r2 源、各新片段及完整生成源码／差异、部署包与消费入口已追读；核了切换信号对象、旧退出／新锁、正常完成门槛、端点及整个文件摘要、失败窗口先持久化。继承导入的四份旧模块本轮再读并绑定，下述旧模块不是另获运行授权。[C08][C11][C12][C20][C21][C22][C23][N01]

本轮无新增科学判据。读过原验收计划、修复计划及首败／一行加载器差异；本轮复跑不代替执行方关于事前计划时序的记录。Linux pidfd 可用性、进程当前身份、旧作业退出、实际锁、现有挂载和剩余空间是执行第 1 步及实际入口的现场前提。任何不符不能临时去掉检查。实际传输尚未由本审查运行。[C02][C24][N01]

## 4 访问边界与交付

读取原始训练产物仅为搬运字节／身份与摘要，不解析新标签；CL739 命令行中的路径只是元数据，不打开其内容。241 的源文件只读，写范围为既有 task runtime 和 NAS 本任务目的目录；142 写范围为既有 CL722 任务根。[C03][C11][C15][N01]

不得修改训练状态、计时、环境、挂载、口令或主机密钥；不启动 118 或任何训练。[N01]

```access
READ | pc | T5\cl722_mtr_trial_dispatch
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl801_reviewer_tools_v5
READ | pc | T5\cl447_wayformer_train_h5_build\remote
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log.py
READ | pc | C:\Users\12254\.ssh\known_hosts
WRITE | pc | T5\cl722_mtr_trial_dispatch\records
RUN | 241 | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\stage_womd_r3_241.sh
RUN | 241 | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\switch_and_trial_womd_r3_241.sh
RUN | 241 | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\launch_full_womd_r3_241.sh
RUN | 142 | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\stage_relay_r3_142.sh
RUN | pc | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\launch_relay_r3.ps1
READ | 241 | /home/thsxw/cl722_supp06_20261129
WRITE | 241 | /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
NOWRITE | 241 | /home/thsxw/cl722_supp06_20261129/products
READ | 241 | /home/thsxw/labdrive_home/mtr_womd_lzf_v1
WRITE | 241 | /home/thsxw/labdrive_home/mtr_womd_lzf_v1
READ | 241 | /proc
READ | 142 | /proc
READ | 142 | /tmp3/thsxw_cl722_supp06_20261129
WRITE | 142 | /tmp3/thsxw_cl722_supp06_20261129
READ | 142 | /tmp3/thsxw_wf/formal_v3_2/daemon_state.json
NOWRITE | 142 | /tmp3/thsxw_wf/formal_v3_2/daemon_state.json
READ | 142 | /tmp3/thsxw_wf/train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl
NOWRITE | 142 | /tmp3/thsxw_wf/train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl
READ | 243 | /mnt/disk1/thsxw/cl722_supp06_20261129
NOWRITE | 243 | /mnt/disk1/thsxw/cl722_supp06_20261129
READ | 243 | /proc
```

原补充 11 的只读状态入口仍可用；本轮不要求新检查项目或新的远端探测实验。第 0 步核本文件 PASS 回执和已填时间后的摘要，提出证据支持的矛盾。两线可分交，成功交付各自落地证书后停，不自动进入模型训练。若 nuPlan 仍 active，报告等待即可，不影响 WOMD 按本令执行。[C03][N01]

阅读角色：管辖补充 08–11及前一 gate；本次全部前提／工具、生成依赖、验收／修复证据和未来入口。未验证实时状态、Linux 竞争与切换、未来数据回读和最终全量证书。无单列 context 行；旧源码同摘要闭合项按本轮依赖重读，不据未验证项宣称生产通过。[C02][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope\skill_reading.json | e156c2971fe89dcaa31039dfa765f61dae5e5fd02991e5f0b02970f5bb87c612
C02 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_11_LOCAL_REPAIRS_20261201_r2.md | 68e299b1e4cb530bd0cd25315071a446f5c88525d62c8e8f01b6ff5337955a08
C03 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl722_s10\SUPPLEMENT_11_CL722_CONTROLLER_AND_GUARD_REPAIR.md | e667f74f944431d1be5cfb5caef23cdd83688c07281db52452c4d395dc2f44e5
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | exec | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\stage_womd_r3_241.sh | d80575cb48083e7db5db37dbcbf96f581ae93ba6ef36fad0bf2e23b9684933db
C06 | exec | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\switch_and_trial_womd_r3_241.sh | 92954186c4d73484191253e0c1679f4cad59eb71bc161f52e2e13459cac4684c
C07 | exec | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\launch_full_womd_r3_241.sh | 5fb096ed7e0013796578e06cecdeb4308a9743e1d3b18374ae0e5139a9c45a93
C08 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_switch_r3_241.py | 3805e0e1dbc83f940c114a5498eb5dfcfa6f0a913fa14c05edc7ab923522efbf
C09 | exec | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\stage_relay_r3_142.sh | 0c3bcf00b8bc3d91f2921a389977b6f23759bbbb17943da5bbd458a39ac600ae
C10 | exec | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\launch_relay_r3.ps1 | 4689d7b03273b29f1ace3273dc54c072edced613d334d5d276363f0840bd55c0
C11 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\relay_receipt_142_r3.py | 69bcc30f60cf838aa8cdedced6278511bd87410271fb555a56ccef329f45792f
C12 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\relay_pc_r3.py | 97524eac8ebb7df94d6249691ad1d00a28e1901a00f1c12252485a82441db55b
C13 | line | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_switch_r3_241.py | 59 | contains "signal.pidfd_send_signal(descriptor, signal.SIGTERM)"
C14 | line | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_switch_r3_241.py | 80 | contains "trial_run03.exit"
C15 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_owner_mount_241_r3.py | fac8dfd06f73d235fcfbf5342f9791023cdfd2efb1cb1152528616f534ace3b8
C16 | line | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_owner_mount_241_r3.py | 280 | contains "if continuous and self.proven_late and not unsafe_descendant:"
C17 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\resume_binding_r3.json | 6244b8e0a7f16cb384c9bae20f332db1171a7cf1b0f616371819ee081c1b9dd0
C18 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl722_s11\audit.stdout.txt | b8085ebe250789a6a7fcd6be3272465785f6027ace7f5a64887a941b9df983fa
C19 | exec | T5\cl858_handoff_wayformer_review_4\gate_cl722_s11\audit.py | f388182b9f216e59f087b2c826d0ae888d023b426fb21d6a5afb2e87f40e8f21
C20 | sha | T5\cl722_mtr_trial_dispatch\supp06_relay_pc_r2.py | d58c9f1d8ca2e671ab07ccc83c4236bf918fec698196d3b47314e3a18ebb3c4d
C21 | sha | T5\cl722_mtr_trial_dispatch\supp04_relay_subset.py | af4e0111f64228ead7b8035ffe137b6a64d8a8ec84391fa943c5283cdd098aae
C22 | sha | T5\cl722_mtr_trial_dispatch\relay_transfer_r3.py | 49408287d903414d9d501ade2877343f314cee47070f2d29b0cf06617b15601d
C23 | sha | T5\cl722_mtr_trial_dispatch\relay_io.py | f6718be3aeaa08e898f17beddd795022f3adb47e6d5f18c0d2c77068446e26ff
C24 | server | 当前主机、进程、挂载、空间、内核及运行状态符合点名入口条件 | executor verifies in step 1
N01 | nocode | 本轮执行授权、条件和验收要求，不把本机检查称为生产验收
```
