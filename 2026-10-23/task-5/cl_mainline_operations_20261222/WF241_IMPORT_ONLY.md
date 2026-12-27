# Wayformer nuPlan 7b　241 独立进程导入核对

Tier 3 - 本次仅核原环境能否同进程导入所需软件。尚无传输和研究访问权〔[C01]–[C08][C13]–[C21]〕。
Action: launch ssh_log.py [C12] request_r2.sh [C13]

SUPERSEDED-OK ssh_log.py [C12] 为本轮 241 原入口，同名前缀的 [C11] 是另一任务所用，绝不替代〔[C11][C12]〕。

**WF241_IMPORT_ONLY**。原 241 同号构建已收，另端导入核验只证另端。本单只核 241 原有数值环境下指定依赖及符号的可导性。与独立比对错开操作端口，不穿插另一岗的发送。站端检查禁止读取本号或其他研究根、凭证、模型、任何输入、日志文件、权重、封存件、研究结果或标签。不得生成密钥，不建端点、握手或传数据。无人为改动搜索路径、安装或变更系统的权限〔[C01]–[C06][C12]–[C23]〕。

科研（10）与原 5 岗分别核本单和相邻回执、同号未用、无在途和撤回及本单各项原字节。只用 [C13]。溯源件 [C15] 只作来源。受控替身一个正例、十二个反例以及原件语法核对已经完成，不能代替实站回执〔[C12]–[C18]〕。

自本岗明令起两小时内，限原 5 岗用 [C12] 10.4.42.241 --script 指向 [C13] --timeout 600 一次。本机受理后沿已建的 241 原作业通道前台运行，同一站点本次连续工作中不新取设备或其他进程信息。该项 CPU 范围只执行原文的隔离导入，不占卡，禁转储，限定单线程。核原主机、身份、解释器、ABI、NumPy 入口与核心扩展、系统六个明确绑定及原文正常导入、九个符号、路径不变等。限运行时确定软件身份并校验，禁止列研究目录或站点落件〔[C01][C12] 21–57 [C13] 1–107 [C15][C19]–[C26]〕。

仅收固定管理回执或终止类别、时间、原命令记录、出站编号、实际退出和摘要。须 SSH 真实成功、标准错误空、原件和结果符合才可采纳。失败、冲突、撤回或不明立即停报，不重发，不用本次推断其他环境、通信实测或研究阶段已通过〔[C12][C13][C16]–[C21]〕。

```access
CHECK | pc | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md
CHECK | pc | T5\cl_mainline_operations_20261222\CLAIMS_WF7B_ITEM13_20261222_r2.txt
CHECK | pc | T5\cl1330_keyan10\wf\approval22\issue13_r3\INDEX13.json
CHECK | pc | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md
CHECK | pc | T5\cl1330_keyan10\wf\approval22\service_pc01\FIT_TIMING.md
CHECK | pc | T5\cl_mainline_operations_20261222\WF7B_PREINPUT_SEAL_20261222.json
CHECK | pc | T5\cl_mainline_operations_20261222\WF7B_PREINPUT_RECEIPT_20261222_r2.md
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\issue_WF7B241_OWN33_A01\accepted.json
CHECK | pc | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv
CHECK | pc | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
CHECK | pc | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh
CHECK | pc | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\pc_only.py
CHECK | pc | T5\cl1328_wf_origin\nuplan_service241_import_pc01\verify241.py
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\records\241_import_precheck01.txt
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\records\241_import_syntax01.py
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\records\241_import_syntax01.txt
CHECK | pc | T5\cl_mainline_operations_20261222\WF142_DEPENDENCIES_20261222.md
CHECK | pc | T5\cl_mainline_operations_20261222\CLAIMS_WF142_DEPENDENCIES_20261222.txt
CHECK | pc | T5\cl_mainline_operations_20261222\WF7B241_BUILD_RECEIPT_20261222.md
CHECK | pc | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_BUILD_RECEIPT_20261222.txt
CHECK | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\environment.json
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\10445_10.4.42.241\meta.json
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\10445_10.4.42.241\stdout.txt
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\install01\FUTURE_INVENTORY.proposal.json
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
RUN | 241 | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # [C12] ssh_log.py:10–12. String constants only.
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # [C12] ssh_log.py:10–12. String constants only.
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python # [C13] request_r2.sh:1–7,18–20,28–106. Isolated imports and named software metadata only.
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128 # [C13] request_r2.sh:1–7,18–20,28–106. Isolated imports and named software metadata only.
READ | 241 | /usr/lib/python3/dist-packages
NOWRITE | 241 | /usr/lib/python3/dist-packages # [C13] request_r2.sh:1–7,18–20,28–106. Isolated imports and named software metadata only.
```

CL635。研究规范指纹见 [C09]。核准时点 2026-12-22 14:28。下列为核对纪律原件 [C10]。

---

**核对纪律 v4（必须遵守）**

核对的价值在于发现问题，不在于让流程继续。

**A 停下的类别。** 下列情形是**派发没有授权的、或意料之外的**时，保存第一次的原始输出，列出具体项，停下报告，不自己绕过。派发明确授权的动作（例如批准的一次启动、批准的真值读取）照派发执行；验收计划里预先写明、本该失败的反例按预期失败，不算停下的理由。验收计划里专门用来触发某个守卫拒绝的反例，其预期拒绝不算停下；执行方自己的操作被拒绝，才算第 6 类。但工具或守卫的拒绝（第 6 类）、看过结果后改判据（第 5 类）、有证据的科学约束违反（第 1 类），无论由哪个测试暴露、无论是否在授权动作之中，一律优先停下。〔[C10]〕
1. 触及派发写明的科学约束（不读真值、数值与判据不变、登记的计数相等等）。
2. 涉及真值：读取、打开、列出受保护的真值或封存文件。
3. 一次性步骤：读真值、封存、正式预测、推送、删除、无人值守的启动入口；任何做了就不能原样重来的步骤。
4. 远端状态：本任务自己目录之外的写入、正在运行的进程（启动、停止、发信号）、或不可恢复的改动。
5. 看过结果之后，改动已冻结的检查脚本、阈值、容差、预期值或输入。〔[C10]〕
6. 任何工具、守卫或检查拒绝执行（报错、`unsafe`、`refused`、权限不足、校验失败）。先查清它为什么拒绝，不删目标、不换参数、不缩范围、不换工具或路径去绕过。
7. 检索越出点名范围（见 D）。
8. 已交付文件或绑定文件的摘要与派发不符。
9. 审查方理由与证据矛盾（见 C 第 0 步）。

**拿不准**是否触及上面某一类：停下问。**其他拿不准**：选一个做法，把备选写进记录，继续，并在交付里单列。

**B 核对本身。**
- 核对脚本先定后跑：运行前给出 SHA-256，跑完 SHA 不变。确需修改：另存新文件名，先写原因和比较范围，新旧输出都保留。
- 写出核对范围：实际比较了多少项、哪些项、哪些没比、原始输出路径。
- 只报告核实过的事：“已启动”“已通过”“已完成”“不存在”以当场查过的进程状态、退出码或输出文件为据。
- 核对与审计一律先存成脚本文件再运行，输出写入 `records\`；不用内联代码做要写进报告的核对。为生成脚本本身做的编辑不算核对。〔[C10]〕
- 每条检查打印观察值与预期值。〔[C10]〕
- 已交付的文件不原地改，另存新文件名并写明取代关系。
- 不删除、不覆盖：`rm`、`rmdir`、覆盖写、`mv` 覆盖，只对派发点名授权的路径做。本会话新建、尚未交付的工作草稿不在此限。失败后重来用新目录名，旧的原样留着。
- 读真值的步骤一次通过：读取前全部比较代码先在已存结果上跑通；读取中失败就停，不修复、不重跑，由用户裁定是否重读；参照值一律由脚本从原文件读取。
- 一次性步骤只运行派发点名、审查方已审过 SHA 的脚本，开跑前先在替身数据或已存结果上完整跑通一次；执行中出现任何意外，停下，不修复。

**C 每份交付或提问都带的三节。**
- **第 0 步（收到派发时）：**先核对派发旁的 CLAIMS 文件：存在、最后一行是 `RESULT: PASS`、记录的摘要等于你收到的派发的摘要；任何一项不符就停下。然后对派发里审查方的每条理由，指出与之矛盾的文件或观察到的状态。只有能给出具体文件或原始输出的矛盾才停下；意见不构成停下的理由。〔[C10]〕
- **验收计划**（审查方列了性质时）：每条性质一行，写明检查脚本（路径、SHA-256）、预期值及其来源（管辖文本；或观察输出，只限格式）、一个必须通过的用例和一个只改一个字段、必须失败的用例；第一次运行前记下计划的摘要。可以另加最多三行“未列的性质”，写明它防止什么损失。没要求的测试算你自己的工具，失败不停下工作。〔[C10]〕
- **前提文件节：**用下一条所列的扫描脚本从本会话记录生成底单（打开、执行、写入过的文件；服务器命令及其 SSH 记录的文件与行范围），逐行标“前提 / 背景 / 工具”。前提行写明支撑交付里第几条陈述（“如果它不同，第 N 条就不成立”）；“应有却不存在”的文件单列，附列目录命令；服务器读数写明观察时间。
- **破坏性命令扫描：**Claude Code 会话用共用扫描脚本（`reviewer_tools\scan_session.py`）输出；Codex 会话用自己的扫描并写明来源，直到共用版本在真实 Codex 记录上核过。原样附上，写明扫描范围；脚本报告的未覆盖项，在前提节里手工补齐或写明为何不需要。〔[C10]〕

**D 检索范围。** 内容检索（`grep -r`、`find` 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。

**E 可以自己处理、不必等裁定的工程问题。** 四条同时满足：
1. 不符的一项只判断你自己的工具（自检、冒烟、替身环境、核对脚本能否运行、解析已存原始输出的脚本），不判断交付物、远端状态、真值或已冻结的数值，也不是任何一次性步骤发送之前的检查；
2. 原因由一份只打印原始值的诊断查明；
3. 修正另存新文件：先写原因，比较项一项不减，预期值不动，只再跑一次，新旧输出都保留；修的是解析已存服务器输出的脚本时，只在**同一份已存输出**上重跑，不再向服务器发送；〔[C10]〕
4. 下一次交付里单列：第一次输出、诊断输出、查明的原因、新旧脚本的 diff。

修正后仍不符，或要改动任何预期值的含义：按 A 第 5 类停下。〔[C10]〕

**F 在哪里跑。**
- 只读的诊断与探测，在目标服务器上做：只读文件与进程状态，不写、不发信号、不留进程，输出由本机 SSH 记录保存。
- 会启动模仿真实守护、监视、训练入口的替身进程的演练，留在本机。
- 命令行只含本任务自己路径的运行，可以在服务器上做。
- 本机得出的、依赖某条外部命令行为的结论，配一次在服务器上的只读确认。
- 服务器上首条命令是 `nvidia-smi`；不用 sudo；不碰别人的进程。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
C02 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B_ITEM13_20261222_r2.txt | c93e5fae3033f61d1859d2e8d1e9a2eeedc1b8120e6632a9d4948c9a000e29b7
C03 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\INDEX13.json | 383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4
C04 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C05 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\FIT_TIMING.md | 2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51
C06 | sha | T5\cl_mainline_operations_20261222\WF7B_PREINPUT_SEAL_20261222.json | ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761
C07 | sha | T5\cl_mainline_operations_20261222\WF7B_PREINPUT_RECEIPT_20261222_r2.md | 692c186c9da78cc1e76e255ae3673f9ba2d349c50f29770ba6e3024e22d93a48
C08 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\issue_WF7B241_OWN33_A01\accepted.json | 06716ab05517c2c0d8643d43a3695386d62aafeb3d604c74d79f1584e679d697
C09 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
C12 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C13 | exec | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C14 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\pc_only.py | f509a6fcbab9da0d4b83cb160ebd9178031c66c02e09276a3059b7655b335ef5
C15 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\verify241.py | c3bf407a717295f229a42cb0e6805d1d7cc4f2a300020e70025fcdca92607169
C16 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\records\241_import_precheck01.txt | 67b46fc5979f746e0ea73666cd0a491efe88b7ce8d1d7f8b5385311883b609ae
C17 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\records\241_import_syntax01.py | 1a95fbcdb3a902bca4b5438416dc48a2461b09ca083085f874351ddfa2ed5f91
C18 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\records\241_import_syntax01.txt | 0c408a4a57a872a0cb2d8fef1781a43107d948d49a39daee5455a2ffc2a96a85
C19 | sha | T5\cl_mainline_operations_20261222\WF142_DEPENDENCIES_20261222.md | cdde7f276d157efaba6711187b748596e4f8c127dfd6065e0c564453831030bc
C20 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF142_DEPENDENCIES_20261222.txt | f19fe9cc884d0cdc3962fafb881fecd5679f89137b9415de2b5186c2df68ef8d
C21 | sha | T5\cl_mainline_operations_20261222\WF7B241_BUILD_RECEIPT_20261222.md | 7217d511e7859c4bf1a2123eed93f58bca63e47ae3633a81a3e5defc909416b4
C22 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_BUILD_RECEIPT_20261222.txt | 8def1c510b978d1f703db93bfc1aa6b43503e35d949002aa99f16018e39c8c23
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\environment.json | 4b9861a3094ad87cebe940c8b568619f31cac9816f8eb0950251a81c151c8160
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10445_10.4.42.241\meta.json | 886b7cf54210a6b4762a13efcf288a11ffefdc6a8d30356deab90e417d5b4d51
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10445_10.4.42.241\stdout.txt | b88dfb7a33fa96a1f289b97a2b25fa73d60811d8fec2f8593faa18f2fe4f625e
C26 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\install01\FUTURE_INVENTORY.proposal.json | 7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502
```
