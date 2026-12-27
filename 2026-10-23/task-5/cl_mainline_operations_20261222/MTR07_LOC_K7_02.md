# MTR nuPlan 07 开发检查 K7 的一次无标签定位

Tier 2 - 仅定位原生首选、保留查询与全概率的数值变化。误作通过会改变原判据。〔[C01]–[C06][C15]〕
Action: launch run118.py [C07] request.sh [C06]

**MT07NU118_20261222_A01_LOC_K7_02**。本次另号只读定位，依据原 118 岗本人会话 01a2374b-9adf-7122-8e4f-82852e1ca366 的直接授权。主线已独核原问题 call_38c45634aa864feab7c7a7b759a4d2c4 与紧随的本人原答 01a29c3b-724c-7952-a0dd-6fad6f601a63“我授权”。原问题和原答逐字见 [C29]。须由获直接授权的原岗本人用该会话核实并执行。第一次 MT07NU118_20261222_A01_LOC_K7_01 的命令在创建进程前被自动审批拒绝，未接站，旧决定 [C30][C31] 终止。原岗与协调岗的发前本机证据见 [C32]–[C35]。若先前已发或在途，或发现撤回，立即停。本次唯一许可不叠加其他会话对同一事项的问答。原 [C06] 第四行旧号为注释，仅复用经审的同一程序，运行号和记录独立。〔[C04][C06][C29]–[C35]〕

自本单填时核准交付起两小时内可受理，受理后通道超时 3600 秒。只交科研（10）和原 118 岗按本单办理。S005 已在全部查询的判据上停止。原 A01 保持停止。不得发余项、生产、重做比较作业、调参、接标签或扩至其他账。与已办结的首次诊断逐件区分。〔[C01]–[C06][C17]–[C23][C27][C28]〕

1. 两岗先核本件、回执、原申请及其回执，原岗确认现场时段、原身份、无在途、未受理、无撤回。核同件的构造与模拟证据，原 12 窗合成及 10 类错误已留证。对齐本次原字节 908379f7b10d3f1a3df2287e56283f7632aef4cff019d301f6553c62c35e2450。只用 [C07] 经 [C08] 发 [C06] 一次，独占留本次新记录名 mt07_MT07NU118_20261222_A01_LOC_K7_02.txt。禁卡，首条只取帮助。〔[C04]–[C14][C25][C27]〕
2. 只读 S004 的 gpu1_originals_s07，限其 HEADER.json、LEDGER.jsonl 和逐项绑定的 2915 件 w 分片。原字节同缓冲各一次，拒绝链接，按原作业、输入旁注、顺序、首选和保留、张量、第一轮诊断汇总逐项核验。不得枚举、读取任何原输入或真值，不取其他结果、权重或站点日志，不写站点。〔[C04][C06][C13][C17]–[C22]〕
3. 仅按 [C06] 的成功结构回传 match、windows、原三组 comparisons、counts、upper。超线查询与并列帧只在原机内存查，首选差和保留差分开。概率不重归一。质量不等时保留乘未知参考误差的项，不将常数误称完整上界。禁止回传明细、键、坐标、标签或路径。只取原生 S0，不外推到编辑、算子原因或正式验收。〔[C02][C04][C06][C13][C15]–[C17][C19][C22][C23]〕
4. 唯一正常退出且完整对账才收上述汇总。失败仅报类别或未取得，意外、拒绝、断链、超时、缺失、冲突均停并保全原件，不补发、不换口。〔[C04]–[C08][C26]〕

PC 端原站路径仅作文字核对，传输用原客户端既有身份。〔[C06]–[C08][C25]〕

```access
READ | pc | T5\cl_mainline_operations_20261222\MTR07_DEV_CHECK_A01_r2.md
READ | pc | T5\cl_mainline_operations_20261222\MTR07_K7_OBSERVED_20261222_r3.md
READ | pc | T5\cl_mainline_operations_20261222\CLAIMS_MTR07_K7_OBSERVED_20261222_r3.txt
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\REQUEST_K7_S004_PC_r2.md
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\CLAIMS_REQUEST_K7_S004_PC_r2.txt
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\request.sh
READ | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\PRE_BUILD.sha256
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\PRE_SIM.sha256
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\records\simulate01.txt
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\simulate.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\audit.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\build.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\K7_S0_PC_r2.md
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\s0_bounds.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S004.txt
READ | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S005.txt
READ | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_DIAG_K7_01.txt
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_originals_s07.json
READ | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md
READ | pc | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv
READ | pc | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519
READ | pc | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\PLAN.txt
READ | pc | T5\cl_mainline_operations_20261222\MT07_DIAG_01_DIRECTIVE.txt
READ | pc | T5\cl_mainline_operations_20261222\OWNER_K7_S004_20261222.json
READ | pc | T5\cl_mainline_operations_20261222\MTR07_LOC_K7_01.md
READ | pc | T5\cl_mainline_operations_20261222\CLAIMS_MTR07_LOC_K7_01.txt
READ | pc | T5\cl1330_keyan10\mt\loc_k7_review01\check_loc_pc01.py
READ | pc | T5\cl1330_keyan10\mt\loc_k7_review01\records\check_loc01.txt
READ | pc | T5\cl1330_keyan10\mt\loc_k7_review01\records\parser_note.txt
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\records\pre_loc01.txt
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
RUN | 118 | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\request.sh
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_LOC_K7_02.txt
READ | 118 | /home/thsxw/cl820/cl823/venv/bin/python
NOWRITE | 118 | /home/thsxw/cl820/cl823/venv/bin/python # [C06] request.sh:1–8,325–345. Interpreter, isolated mode.
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_originals_s07
NOWRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_originals_s07 # [C06] request.sh:259–345. Original S004 read-only CPU diagnosis.
READ | pc | /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_originals_s07
NOWRITE | pc | /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_originals_s07 # [C06] request.sh:5–9. PC string only.
READ | pc | /home/thsxw/cl820/cl823/venv/bin/python
NOWRITE | pc | /home/thsxw/cl820/cl823/venv/bin/python # [C06] request.sh:5–9. PC string only.
```

CL635。适用版本据 [C24]。核准时间 2026-12-22 13:32。〔[C26]〕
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
C01 | sha | T5\cl_mainline_operations_20261222\MTR07_DEV_CHECK_A01_r2.md | 4be8622918b785073b5d5c4c6e38ca20a7997949f3b60ad0272d484a0737a3b5
C02 | sha | T5\cl_mainline_operations_20261222\MTR07_K7_OBSERVED_20261222_r3.md | f1382317a88a9b1e8102e720e914e282d7bb2a3146b4266a9c550b88fdade5f5
C03 | sha | T5\cl_mainline_operations_20261222\CLAIMS_MTR07_K7_OBSERVED_20261222_r3.txt | 1478d1627e6b994c397ed90b8b03d7d1d8e6a0df180878d915871f009521ab7c
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\REQUEST_K7_S004_PC_r2.md | 163eaf59b2ce5595a8ae22f79fb9f195670a9206ee3637c4c81fb9d7de1faee1
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\CLAIMS_REQUEST_K7_S004_PC_r2.txt | 0386b56a1a05b257c171ddc637dbcb05b777060edb239b0d75f5a86decf699eb
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\request.sh | 908379f7b10d3f1a3df2287e56283f7632aef4cff019d301f6553c62c35e2450
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C08 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\PRE_BUILD.sha256 | 641b0cb3c82eea43292513c56ba61e78e59f0c8c142490ceaf6239a88415ebeb
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\PRE_SIM.sha256 | 98b609e7f8ab5861baa38b1ffcc1beefb8ed883f46e62a532ed9c7f2cc4e0ff4
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\records\simulate01.txt | de5bf63bc4344e78927e3338716ec3b34f1b41173002912984f85464771898f6
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\simulate.py | eab22c7e39bfb9cff85e0750e3bc7a811203716f619d509831612be5bfcd649b
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\audit.py | 0b9c87e5efbb42f95837d050cd3fce6293e8f6f330156e6a58497fd04d38da98
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\build.py | 099b626bff4223e806c7f9ca8d2421eecd0902d9eed306403891b454f282f9cc
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\K7_S0_PC_r2.md | 0ffb6240b11b814d6d013d225a4326395052706db9a55b5947d71c77aab97ba9
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\s0_bounds.py | 547568a19bf54bcb8192aaf07c0418acba59ae758a804cfdbc9f1b61c6836f25
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S004.txt | bd8d963a2160b3aae7eac31cc365e72ad622963c7e03a613c255a132abeaeb43
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S005.txt | 767ea1a5041dd7500ac83a8d732f0e13be0b5d6eaa53e3ab27e47c38a2454bc0
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_DIAG_K7_01.txt | 6f5ec7117a90db0ba6ef59151d4c05d5a542d0d5e9bd872fc0182f380c399ec0
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_originals_s07.json | 99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 686611e57ed7168b177ff736f152e0ba97e05a42be0717f327ffd8dadc924846
C24 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C25 | sha | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519 | af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb
C26 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\PLAN.txt | 578abf3a885c1b08f3b75d62f5e99f5b3c83a133b1357906a1b78d0062eeac54
C28 | sha | T5\cl_mainline_operations_20261222\MT07_DIAG_01_DIRECTIVE.txt | 157a27b8f959e194b044a6e6f4cec2ece12c5013d28dfb0fdd6b7f759d58df64
C29 | sha | T5\cl_mainline_operations_20261222\OWNER_K7_S004_20261222.json | 97e5b5444974834c58de4d210b3a65f0346a2da06ba82215ebac39b4cc02f2f5
C30 | sha | T5\cl_mainline_operations_20261222\MTR07_LOC_K7_01.md | 39172f02c574142b97f539c408603791af687b82b1cf42d42f5900bdaa6ccb3b
C31 | sha | T5\cl_mainline_operations_20261222\CLAIMS_MTR07_LOC_K7_01.txt | 84715c763d6b6878f92eb6f58ed20d5d924202a1f9c60a57e1c43edb716a162d
C32 | sha | T5\cl1330_keyan10\mt\loc_k7_review01\check_loc_pc01.py | 48c0e7798763db96facd45f6ba957d00b1d83b73e3752d2df9459acaf37095de
C33 | sha | T5\cl1330_keyan10\mt\loc_k7_review01\records\check_loc01.txt | 343f6292269cd981177b027cf879ab57cf15812c2ad6eb4f57873071d4d632be
C34 | sha | T5\cl1330_keyan10\mt\loc_k7_review01\records\parser_note.txt | 4f342eb2e6229b558c7b0537d595fa36aa569e06ffade1c002578383d645d835
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\records\pre_loc01.txt | e0c92c68c5f85a0ee60a20eae43ae1c1bcbd2646f5d3286092c0b961659c8b97
```
