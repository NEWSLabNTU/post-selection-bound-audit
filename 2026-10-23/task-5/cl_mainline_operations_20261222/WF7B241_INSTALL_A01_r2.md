# Wayformer nuPlan 7b 原 241 单号软件安装与核验

Tier 3 - 误投旧包或变动先前收讫将破坏后续确认。本次仅软件，异常即停。〔[C01]–[C08]〕
Action: launch desk_install.py [C09] ssh_log.py [C13] put241.py [C10] s05_241.py [C17]

SUPERSEDED-OK ssh_log.py 沿原入口 [C13]，同名前缀 [C30] 有本任务以外的扩展，本次不用。〔[C14] 21、46–54 [C30] 12〕

本版替代未发初稿。原稿漏列两处只读说明，现据 [C10] 53–105、111 和 [C19] 55–63、214–249 补明，软件环境与依赖无写权限。〔[C17] 25–69〕

**WF7B241_INSTALL_A01**。依主线受托决定和已签版本，准原 5 岗在原同一 241 根一次安装核验。科研（10）统筹和单次终收。自本批填时交付至本次退出、撤回或任何异常为止，限原有账号及时段。不得重建根、读保管内容、发构建票、打开任何确认输入或标签、取权重、作前向或传输研究资料。本号不触及 142 或 243。〔[C01][C02][C04] 49–64、80–83 [C06]–[C10]〕

**核过的对象。** [C15][C16] 内原封包 [C20][C21] 的 64 件逐件相同，另加原软件表、配置、父端、服务、受托核验、软件检查和一份模型管理文件，共 71 件。软件检查总计 796 份依赖源码含原 E 七件，另核 166 份包记录及原解释器。新增的类型、可视化和可选初始化源码只记本次身份。部署包不含后续共同配置、阶段许可或签署正文。实际软件以本次核验为准。〔[C09]–[C12][C15]–[C23][C25][C29][C32][C35]–[C41]〕

1. 两岗各核填时正文、相邻回执、全部执行件、原岗位和无撤回、无同号既发或在途。先由 5 岗以 python -IBS -X utf8 对 [C09] verify，核未用后 prepare GRANT SHA 一次。GRANT 是本页原址，SHA 是本件填时摘要。只调用 [C14] 的原行政校验辅助函数，不重新取参照。用 [C11] 重建字节核对，旧 kit 的路径分隔错误已按 Linux 路径改正。已核本地替身成功和 16 项拒绝、临时目录写回、重复拒绝与失败留存，不代替现场。〔[C08]–[C16][C27][C28][C31][C33][C34][C42]〕
2. 仅用 [C13] 10.4.42.241 --script 本号 issue_WF7B241_INSTALL_A01/request.sh --timeout 600 发一次。原解释器隔离、禁卡。核 #10444 两个目录身份及无 STOP，原根排他锁，写 authority/install.reserved.json，按 [C15][C16] 独占写入、回读。用 [C17] 的 verify_software 核配置、原父绑定、本机软件和环境。只取软件身份及本次程序名录，无其他目录扫描。真机仅软件检查，严禁调用阶段入口。仅按实际安装增量核盘，不重复预留后续任务。〔[C08]–[C10][C13][C15]–[C19][C23][C25][C33]–[C36][C41]〕
3. 仅本号私存 install.done.json 或原位留 install.hold.json，外传限原行政回执。原端真实退出 0，标准错误空，核对登记、起止、原请求、清单、状态和摘要后，科研（10）用 [C09] accept GRANT SHA 编号 stdoutSHA 独占终收，交主线复核。故障、未知、断链、校验不符均原地停止保全，不重发、清理、扩大访问或继续构建。〔[C08]–[C10][C13][C14][C17]〕

## 精确访问边界

下列目录仅限 [C09]–[C23] 的实际程序、配置和原身份链，日志按本号及 #10444 核，另核 [C37] 既有行政依据。PC 栏 Unix 路径仅作文本匹配。241 根仅核原目录身份、停止标志、安装件及本号收据，禁止触及 custody_before 内部原件。环境限 [C41] 名录、原解释器及包记录、上述三件软件和系统身份。仅用原通道。〔[C08]–[C23][C37][C41]〕

```access
NOWRITE | pc | /home/thsxw/wf_nuplan_7b_241_a01 # [C10] put241.py:5–10, [C12] peer13.py:13,90–115, [C13] ssh_log.py:8,12,37–43, [C14] desk33.py:22,46–54. PC literals only.
READ | pc | /home/thsxw/wf_nuplan_7b_241_a01
NOWRITE | pc | /home/thsxw/cl131/ # [C10] put241.py:5–10, [C12] peer13.py:13,90–115, [C13] ssh_log.py:8,12,37–43, [C14] desk33.py:22,46–54. PC literals only.
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # [C10] put241.py:5–10, [C12] peer13.py:13,90–115, [C13] ssh_log.py:8,12,37–43, [C14] desk33.py:22,46–54. PC literals only.
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /tmp3/thsxw_wf/wf1206 # [C10] put241.py:5–10, [C12] peer13.py:13,90–115, [C13] ssh_log.py:8,12,37–43, [C14] desk33.py:22,46–54. PC literals only.
READ | pc | /tmp3/thsxw_wf/wf1206
NOWRITE | pc | /home/thsxw/cl464/venv310/bin/python # [C10] put241.py:5–10, [C12] peer13.py:13,90–115, [C13] ssh_log.py:8,12,37–43, [C14] desk33.py:22,46–54. PC literals only.
READ | pc | /home/thsxw/cl464/venv310/bin/python
NOWRITE | pc | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python # [C10] put241.py:5–10, [C12] peer13.py:13,90–115, [C13] ssh_log.py:8,12,37–43, [C14] desk33.py:22,46–54. PC literals only.
READ | pc | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | pc | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch # [C10] put241.py:5–10, [C12] peer13.py:13,90–115, [C13] ssh_log.py:8,12,37–43, [C14] desk33.py:22,46–54. PC literals only.
READ | pc | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
READ | pc | T5\cl_mainline_operations_20261222
READ | pc | T5\cl1330_keyan10\wf\approval22
READ | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b
READ | pc | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\inputs41
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\10444_10.4.42.241
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*_10.4.42.241
READ | pc | T5\cl471_wayformer_training\remote\ssh142_log\3263_10.2.15.142\stdout.txt
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\install01\desk_install.py
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\install01\put241.py
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\install01\kit02.py
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\peer13.py
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\desk33.py
CHECK | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\s05_pc01\s05_241.py
CHECK | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\trust241.py
CHECK | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\r2\parent241.py
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\install01\INSTALL71.zip
CHECK | pc | T5\cl1330_keyan10\wf\approval22\preflight13\install01\INSTALL71.json
CHECK | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.zip
CHECK | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.tsv
CHECK | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\RECIPE.json
CHECK | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\admin241_pc01\first_service241.py
CHECK | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9\models.review.json
RUN | pc | T5\cl1330_keyan10\wf\approval22\preflight13\install01\desk_install.py
RUN | pc | T5\cl1330_keyan10\wf\approval22\preflight13\install01\put241.py
RUN | pc | T5\cl1330_keyan10\wf\approval22\preflight13\install01\kit02.py
RUN | pc | T5\cl1330_keyan10\wf\approval22\preflight13\peer13.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
RUN | pc | T5\cl1330_keyan10\wf\approval22\preflight13\desk33.py
WRITE | pc | T5\cl1330_keyan10\wf\approval22\preflight13\install01\issue_WF7B241_INSTALL_A01
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
RUN | 241 | T5\cl1330_keyan10\wf\approval22\preflight13\install01\put241.py
RUN | 241 | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\s05_pc01\s05_241.py
RUN | 241 | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\trust241.py
RUN | 241 | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\r2\parent241.py
READ | 241 | /home/thsxw/wf_nuplan_7b_241_a01
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /usr/bin/lscpu
READ | 241 | /home/thsxw/cl133/E
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj
READ | 241 | /home/thsxw/cl133/src/ScenarioNet/scenarionet
READ | 241 | /home/thsxw/cl133/src/MetaDrive/metadrive
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/types.py
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/visualization.py
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/__init__.py
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python # [C10] put241.py:53–105,111 and [C19] parent241.py:55–63,214–249,261. Interpreter identity only. Writes under this project root only. No stage call.
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch # [C10] put241.py:6,53–105,131. Read-only unitraj checks. All writes use the fixed installation root.
WRITE | 241 | /home/thsxw/wf_nuplan_7b_241_a01
```

CL635。research-core 与 research-analysis 原件指纹见 [C24]。本次核准时间 2026-12-22 12:29。下列核对纪律沿用 [C26]。

---

**核对纪律 v4（必须遵守）**

核对的价值在于发现问题，不在于让流程继续。

**A 停下的类别。** 下列情形是**派发没有授权的、或意料之外的**时，保存第一次的原始输出，列出具体项，停下报告，不自己绕过。派发明确授权的动作（例如批准的一次启动、批准的真值读取）照派发执行；验收计划里预先写明、本该失败的反例按预期失败，不算停下的理由。验收计划里专门用来触发某个守卫拒绝的反例，其预期拒绝不算停下；执行方自己的操作被拒绝，才算第 6 类。但工具或守卫的拒绝（第 6 类）、看过结果后改判据（第 5 类）、有证据的科学约束违反（第 1 类），无论由哪个测试暴露、无论是否在授权动作之中，一律优先停下。〔[C26]〕
1. 触及派发写明的科学约束（不读真值、数值与判据不变、登记的计数相等等）。
2. 涉及真值：读取、打开、列出受保护的真值或封存文件。
3. 一次性步骤：读真值、封存、正式预测、推送、删除、无人值守的启动入口；任何做了就不能原样重来的步骤。
4. 远端状态：本任务自己目录之外的写入、正在运行的进程（启动、停止、发信号）、或不可恢复的改动。
5. 看过结果之后，改动已冻结的检查脚本、阈值、容差、预期值或输入。〔[C26]〕
6. 任何工具、守卫或检查拒绝执行（报错、`unsafe`、`refused`、权限不足、校验失败）。先查清它为什么拒绝，不删目标、不换参数、不缩范围、不换工具或路径去绕过。
7. 检索越出点名范围（见 D）。
8. 已交付文件或绑定文件的摘要与派发不符。
9. 审查方理由与证据矛盾（见 C 第 0 步）。

**拿不准**是否触及上面某一类：停下问。**其他拿不准**：选一个做法，把备选写进记录，继续，并在交付里单列。

**B 核对本身。**
- 核对脚本先定后跑：运行前给出 SHA-256，跑完 SHA 不变。确需修改：另存新文件名，先写原因和比较范围，新旧输出都保留。
- 写出核对范围：实际比较了多少项、哪些项、哪些没比、原始输出路径。
- 只报告核实过的事：“已启动”“已通过”“已完成”“不存在”以当场查过的进程状态、退出码或输出文件为据。
- 核对与审计一律先存成脚本文件再运行，输出写入 `records\`；不用内联代码做要写进报告的核对。为生成脚本本身做的编辑不算核对。〔[C26]〕
- 每条检查打印观察值与预期值。〔[C26]〕
- 已交付的文件不原地改，另存新文件名并写明取代关系。
- 不删除、不覆盖：`rm`、`rmdir`、覆盖写、`mv` 覆盖，只对派发点名授权的路径做。本会话新建、尚未交付的工作草稿不在此限。失败后重来用新目录名，旧的原样留着。
- 读真值的步骤一次通过：读取前全部比较代码先在已存结果上跑通；读取中失败就停，不修复、不重跑，由用户裁定是否重读；参照值一律由脚本从原文件读取。
- 一次性步骤只运行派发点名、审查方已审过 SHA 的脚本，开跑前先在替身数据或已存结果上完整跑通一次；执行中出现任何意外，停下，不修复。

**C 每份交付或提问都带的三节。**
- **第 0 步（收到派发时）：**先核对派发旁的 CLAIMS 文件：存在、最后一行是 `RESULT: PASS`、记录的摘要等于你收到的派发的摘要；任何一项不符就停下。然后对派发里审查方的每条理由，指出与之矛盾的文件或观察到的状态。只有能给出具体文件或原始输出的矛盾才停下；意见不构成停下的理由。〔[C26]〕
- **验收计划**（审查方列了性质时）：每条性质一行，写明检查脚本（路径、SHA-256）、预期值及其来源（管辖文本；或观察输出，只限格式）、一个必须通过的用例和一个只改一个字段、必须失败的用例；第一次运行前记下计划的摘要。可以另加最多三行“未列的性质”，写明它防止什么损失。没要求的测试算你自己的工具，失败不停下工作。〔[C26]〕
- **前提文件节：**用下一条所列的扫描脚本从本会话记录生成底单（打开、执行、写入过的文件；服务器命令及其 SSH 记录的文件与行范围），逐行标“前提 / 背景 / 工具”。前提行写明支撑交付里第几条陈述（“如果它不同，第 N 条就不成立”）；“应有却不存在”的文件单列，附列目录命令；服务器读数写明观察时间。
- **破坏性命令扫描：**Claude Code 会话用共用扫描脚本（`reviewer_tools\scan_session.py`）输出；Codex 会话用自己的扫描并写明来源，直到共用版本在真实 Codex 记录上核过。原样附上，写明扫描范围；脚本报告的未覆盖项，在前提节里手工补齐或写明为何不需要。〔[C26]〕

**D 检索范围。** 内容检索（`grep -r`、`find` 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。

**E 可以自己处理、不必等裁定的工程问题。** 四条同时满足：
1. 不符的一项只判断你自己的工具（自检、冒烟、替身环境、核对脚本能否运行、解析已存原始输出的脚本），不判断交付物、远端状态、真值或已冻结的数值，也不是任何一次性步骤发送之前的检查；
2. 原因由一份只打印原始值的诊断查明；
3. 修正另存新文件：先写原因，比较项一项不减，预期值不动，只再跑一次，新旧输出都保留；修的是解析已存服务器输出的脚本时，只在**同一份已存输出**上重跑，不再向服务器发送；〔[C26]〕
4. 下一次交付里单列：第一次输出、诊断输出、查明的原因、新旧脚本的 diff。

修正后仍不符，或要改动任何预期值的含义：按 A 第 5 类停下。〔[C26]〕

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
C09 | exec | T5\cl1330_keyan10\wf\approval22\preflight13\install01\desk_install.py | 8809de3726d2a5205749c1dffb56a029ce1b8033a262720fce73521f225a4d42
C10 | exec | T5\cl1330_keyan10\wf\approval22\preflight13\install01\put241.py | fd9c4d57b26c80663ef57aa3271a34e41ff7f3cf036c50996d20ad2dc374260c
C11 | exec | T5\cl1330_keyan10\wf\approval22\preflight13\install01\kit02.py | 926c4966f376bcfa8503f892a9fa71fff004d7595b79218f8318a04e0db0ed7a
C12 | exec | T5\cl1330_keyan10\wf\approval22\preflight13\peer13.py | 909bf26f799ebac4ec927f08f27dfca53de2507f9b5fd39ee7346cd798ef8f31
C13 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C14 | exec | T5\cl1330_keyan10\wf\approval22\preflight13\desk33.py | 053f4793b80770ca31a5f3fbf5ec3a0e199da1331870deff45e29e07a030f94e
C15 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\install01\INSTALL71.zip | dea62f66c96a35556edba8fdab0fb03a7455dbaac3769a1a68c24c3c60b10f79
C16 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\install01\INSTALL71.json | 02cc1f199772c5ceceaf79c20c35430ba3e8293bc4067abc09be9200a55fca95
C17 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\s05_pc01\s05_241.py | a830a9803654692fe452c592c7b65b411bf14ee8ca0e51c245fb4ff06d63d490
C18 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\trust241.py | 42a41923761c37c087e8a79e63b2dc8aa7fa3c93360c62409540f0d79decc300
C19 | exec | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\r2\parent241.py | b4ddf7520d5e1427bcc016de0a8710e0d227b0f2a80dfef0fa2c4eedfbf9f6f5
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.zip | 14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.tsv | e1a8b04ed614d90db36fd7a383ac9d6b26063f495bbdff44ea31421bdf63ee4c
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\RECIPE.json | e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\admin241_pc01\first_service241.py | 0f531580f2317e49ae00c9c07f88fb69ab3afaf61b66cf2715c0d47286733d33
C24 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C25 | sha | T5\cl_mainline_operations_20261222\records\install71_01.txt | 7c31d4177d42650437d19fdfa309529dc0769158c48d53d441d3a5defd12952f
C26 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\install01\fixture01.py | 348ad2720a35a6c5dc35aab66fc2489a9b49a7453769782f4f18d5765ec4fe7b
C28 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\records\install_sim01.txt | ede5cf4cbfcd0de2b4c5b0cd18f89f773e6bfa7d21cc75bb7c456d1319d817c0
C29 | sha | T5\cl_mainline_operations_20261222\audit_install_71_pc.py | 04418ac626f97c98c0ec036b4505ded13890de6b8236749859a43e957dc5348d
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
C31 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\records\install_kit02.txt | 69422cec72cfe62efea8aa26babf285dcb6053b9ada0f2d3f8233ef865eb6785
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9\models.review.json | 002c5073e7a1b858f34be8bbdf193909068650d7e54722b9a945f0f270ad968c
C33 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10444_10.4.42.241\meta.json | 1b96ce9e4fd805ff5fd510be6c42ee6bdce56a7056dac59a1d7914c2148a733a
C34 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10444_10.4.42.241\stdout.txt | bdcb69ddcc5059f1b7fdd7b1fd69bdf990f78bec114c272cbe98cadf314c70d0
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10436_10.4.42.241\stdout.txt | d131e556fee52b64d4cbbbc7ae6f4754fe153127ba5a0257b37801a5cf8a6669
C36 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10437_10.4.42.241\stdout.txt | 3140d89af389239a5acb4a94184583edc050c36c01f52762bf9cf08d953d53d2
C37 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3263_10.2.15.142\stdout.txt | a2371c6536def745cf2267deb98cfa298a273f8803a6f37a56b77bcb7e1c7833
C38 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\PAIR_UNBOUND.json | c9586c8161a0a11ad7c3009444cf02c02fff6f76b3acb2874aad41d38967a4d7
C39 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\ORIGINS142.json | fbccba660ec7513097f100ced1a753321970d7644c31276b2dffcdee1d90fc10
C40 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\install01\FUTURE_INVENTORY.proposal.json | 7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\environment.json | 4b9861a3094ad87cebe940c8b568619f31cac9816f8eb0950251a81c151c8160
C42 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\records\install_linux01.txt | 4189695bc0935965eef5c223e254eee0dcb78d3f100971ef41324b8c701fcfa8
```
