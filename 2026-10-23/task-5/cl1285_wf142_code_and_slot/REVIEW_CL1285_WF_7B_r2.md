# CL1285 | Wayformer 7b 读前核查与隔离演练设计 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 17:43 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 1　先分清开发拟合、受保护构建和 GPU 前向 [C01][C02][C03][C13][C51]

本轮仅查历史文件和卡位，未改 142 入口或判据，未读留出内容、未计分、未做演练，开发拟合和第 13 项都未签启动 [C01][C07][C13][C14][C41][C44][C51][C67][C68]。

12/16 02:51 是保护 12/17 17:51 前经第 13 项批准开始受保护构建的临界时刻。负责人原话见 C02:25，倒排解释见 C03:35–48。每颗开发盲终拟合按 28,800 秒上限算，三颗加两次半小时交接是 25 小时，再加合并核验 10 小时、负责人审签 4 小时，合计 39 小时。严格“前”须更早。此预算没有把 142 建账、等卡、前向、封存、连接或读后验收放进去 [C02][C03][C04][C13]。若保护到 GPU 已启动，单算额外构建和比较 2–5 小时，06 就需早于 12/16 00:51 至 12/15 21:51，仍未扣卡位等待。241 的 06 替身 900.923 秒含等槽，07、08 仅载入，均不能替代真实上限预算 [C03][C04][C07][C13]。

### 台北时刻，情景推算，未排产 [C03][C04][C06][C68][C74]

下表从边界而非原计划 12/15 21:00 起延。C74 第 2–4 行另列按原计划起延的三行。假设所有前置条件已满足，审核窗口能等量平移，无重试和等卡。末列按 12/20、12/29 当日 00:00 这一保守比较点近似到小时，仅指到可申请连接后剩余的时间 [C03][C04][C06][C68][C74][C75][N01]。

|06 起|06 终|07 终|08 终|可建|可上 GPU|可申请连接|两比较点余量|据|
|---|---|---|---|---|---|---|---|---|
|16 日 02:51|16 日 10:51|16 日 19:21|17 日 03:51|17 日 17:51|17 日 19:51–22:51|18 日 10–15 时|33–38 / 249–254 小时|[C74]|
|晚 12 小时|16 日 22:51|17 日 07:21|17 日 15:51|18 日 05:51|18 日 07:51–10:51|18 日 22 时至 19 日 03 时|21–26 / 237–242 小时|[C74]|
|晚 24 小时|17 日 10:51|17 日 19:21|18 日 03:51|18 日 17:51|18 日 19:51–22:51|19 日 10–15 时|9–14 / 225–230 小时|[C74]|

依据 C04:29–32、C06:36–44、C26:10、C46、C47。以三颗开发墙钟秒数之和 26,471.0123 乘外线窗数代理 4,817/2,915 约 12.15 小时，其中 06、07、08 依次约 2.31、2.81、7.04 小时。卡一旦可用，逐颗前向终点为实际上卡后约 2.31、5.12、12.15 小时。全按 06 和全按 08 的速率分别为 6.92、21.11 小时，均非上下界。再给套用和封存 2–4 小时。连接需另签，实际读数完成时刻还要加等批、唯一连接与读后验收时长，C04:32 明列未知。每一小时额外等待或读数都从两项余量各扣一小时，不能声称能赶上 [C03][C04][C06][C26][C46][C47][C68][C72][C74]。

## 2　逐文件、标志和签署原文 [C09][C10][C14][C16][C51][C52][C53][C54]

### 字节证据的范围 [C14][C18][C19][C20][C22][C68][C69][C70][C71][C72]

C68 在本机只读拆查 C19 的成员，依 C20:2、13–15、23 与部署件核对。C69 逐文件列开发包与 142 拟用版本的 SHA-256。C70 给出开发包没有的文件逐行 diff，C71 另将开发驱动与留出驱动作功能对照。完全相同的 13 份共用文件详见 C69:2–14，其中 project_r2 属投影支撑，不算 GPU 网络。模型构造、历史缓存、适配器、原控制、写账与读取函数可以沿用对应路径的开发证据。三颗模型头均与 C16:58–59 的完整期望相符，含终态权重、配置、源码、epoch 150、Torch 2.11.0+cu128、确定性、float32/highest。这里只证明历史头与静态要求相符，不证明拟用环境已装好或每条分支都执行过 [C14][C16][C18][C19][C20][C21][C22][C23][C24][C25][C26][C27][C28][C29][C30][C31][C32][C33][C34][C35][C36][C37][C38][C39][C40][C68][C69][C70][C71][C72]。

开发包的 wfledger 还含 packing.py、radii.py、scoring.py。按 C38:21–24 与 C39:23–25 对目录内全部 Python 源码计算，开发头为 2225b8a1…，若只放拟用清单的六件则为 1deeabc8…。二者是文件集合差，不能把后者称为实机摘要。C18 仍 UNBOUND [C18][C19][C24][C25][C27][C38][C39][C68][C72]。

没有开发包的同文件运行证据的行按文件列清。此处用未覆盖表示没有该驱动作为原文件执行的证据，不声称测过逐行覆盖率 [C15][C16][C17][C19][C23][C49][C68][C69][C70][C71]。

- forward142.py 整体 1–82 行。1–10 依赖和三套锁，12–27 复验全窗压紧和速度名单，29–44 整卡、比较摘要、运行环境和源导入，45–59 共同键、三颗身份与 08 的终态分支，60–69 控制至表头，70–82 核每窗 6×60×5、概率、首选、总数与 COMPLETE，再出凭据。开发驱动 C23:103–126 的模型、控制、写账是部分功能对应 [C16][C17][C23][C28][C31][C32][C68][C69][C70][C71]。
- phase.py 整体 1–138 行，重点是 26–33 独占创建、43–58 路径、60–98 阶段与包准入、99–112 锁和前序、113–128 构建到终态、129–138 异常。census.py 的 require 在 7–9 行；build142.py 是上游新件。C69:15–18 与 C70 列出全部文件行，演练范围限前向衔接，不替真实 DB、行政签发或新阶段的实测 [C14][C15][C16][C17][C49][C69][C70]。

### fixed_permutation_hold 到底做什么 [C31][C32][C33][C40][C51]

1. 生成。C32:91–101、104–134 先重复推理做 T5，再取逆序和三次固定乱序。C40:65–77 只换原生输入里已占非目标槽行，模型和位置参数不动。比较六路前 30 帧的最大平面欧氏距离及首选，旧线为 1 mm 且首选相同。任一重复或置换失败，先写 hold 再抛异常 [C32][C40]。
2. 归因和记录。C33:23–61、64–74 独立验证模型、窗序、全部顺序和数值。重复超 0.00001 m、概率超 0.000001 或首选不同就拒绝；合规记录中仅余旧置换未过才返回 True。C31:14–25 将返回值记入表头。True 表示至少一项旧置换失败，False 表示所有适用项通过，若无适用项也可能为 False [C31][C32][C33][C34][C40]。
3. 开发。C56:157–163、171–188、274–283 只接受已核对的特定置换异常及对应返回码、守护状态和末句。C31:27–51 正常预测按原输入、原模型与正式分批写出，两种标志均不改变张量、权重、打包或推理精度。06、07 的正式头实际为 True，08 的 model_check.step 也为 True 且正式账已成，08 这里不冒称直接摘读了同一字段的正式头 [C23][C24][C25][C26][C27][C30][C31][C33][C56][C72]。
4. 留出。C16:62 直接调用 C32:104–134，未接住旧异常，因此发生同类 hold 时会先退出、连 C16:65 写账都到不了。即使另有合法路径走到写完，C16:67–69 仍明确要求表头为 False。False 仅解除这一项阻断，其余身份、回读和阶段门仍在。留出未运行，不能填实测 False [C14][C15][C16][C18][C31][C32][C51]。

### 哪条是签过的规则 [C09][C52][C53][C54][C55]

C09:71–72、318 是早先的固定置换规定，327 是开发测速，331–349 为 7b。修订 04 r5 文件名保留 DRAFT，C53:9、13 签署的摘要 b3c1b3b3… 与 C54:13–15 推送件一致。C52:14 明文替换 B10 固定置换、旧数值门和修订 03 引入的该置换首选条件，T5、改批等不随之取消。C52:16–20 把正式检查改为锁定速度名单上有相应占位的输入与独立副本位置参数同步置换，要求有信息、位移不超过 1 mm 且首选相同。未同步部分原文为 “They are not compared with any headroom, carry no threshold and are not scored.” 全账名次检查写的是开发标签访问前 [C09][C52][C53][C54][C55]。

开发与留出都未查到冻结条文指定这个历史布尔字段必须取哪一值。开发实际另有门，C64:187–196、231–246 核同步证据并把未同步量另存。06 见 C61:10，07 见 C62:19，08 见 C63:13，三颗 B10 和 RANK 均报通过。C55:7、86–87 要求留出沿用开发正式摆放，留出证书另议。C09:349 还规定前向前独立键和 30 位掩码。没有找到把旧 False 升为留出条件的签字条款，也没有把开发名单的核验域自动扩大到留出窗 [C09][C10][C52][C53][C54][C55][C61][C62][C63][C64]。

**引入时间。** 在可核链条上，最早留存的 host142 初稿已有同样的第 67–69 行，12/14 21:00:20。补充 C r2 为 21:04，host142r2 为 21:09:51，二者的 forward142.py 摘要完全相同，均为 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b。可定位的交付是 CL1206C，REPORT_CL1206C_142.md 第 9、22、27、49 行及其回执；报告文件时间 21:14:40。上述秒数均为本机文件修改时间，不能证明首次键入时刻。原目录仅用于追溯，实际审查目录是 host142r2 [C14][C16][C59][C65][C66][C68][C73]。

**可比性与可选处置，未选择。** 若预测对象、槽序和批次不变，仅标志值不同不会直接改变预测。现入口会阻止整阶段交付，不能把它当作域间数值差，更不能以筛窗口、筛种子求过门。历史开发卡为 142 GPU0 MIG，拟用为同机 GPU1 整卡；同配置头也不能证明跨卡逐位一致。单颗留出前向设计只生成一份原生动作账，各臂共用，分到的行号与末批可不同。量化卡位影响可预先固定同一开发子集、动作键、输入字节、顺序与批长，对读两卡 6 路坐标、概率、首选、每窗最大首选轨迹帧均位移的窗均值，另报旧置换与同步置换结果。此项没有实测，不能借 243 替代 [C06][C09][C14][C16][C24][C25][C26][C31][C36][C38][C45][C52][C55][C72][C75][N01]。

- 保持当前额外准入限制和整链暂停。若将来把旧门作为研究条件，须明确新增条件与依据，不能称它来自修订 04 [C09][C16][C32][C52][C53][C75][N01]。
- 在审查方和负责人明确认可适用口径后，另立版本让两端按同一签署语义办理。T5 独立硬门，旧置换仅记录，核实同步置换证据适用域。两处控制须一起审，保留原异常记录，禁止直接把历史 True 改成 False [C16][C31][C32][C33][C52][C56][C61][C62][C63][C75][N01]。
- 若另要求新域的同步证明，事前单独定义输入范围、资源、次数、见证与失败规则，再审新版本。原有三颗开发结果不能担保新域通过 [C09][C52][C55][C64][C75][N01]。

## 3　隔离演练设计，尚未执行 [C01][C14][C15][C16][C51][C67][C75][N01]

142 GPU1 A100-PCIE-40GB，UUID GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe，驱动 570.124.06。17:38:10 只读快照仍有 07 的 PID 2751054，余 16,772 MiB。C42:39 的独跑情景约 12/20 12:27 至 12/21 11:47 结束，是既有预算，未获新的实测终点。最早只能在允许的独占窗口且补齐演练绑定后排入；若仅等待自然结束，12/16 02:51 前无法保证，12/17 也面临断档。C43:19–22 对完整正式就绪的条件暂停不能自行扩为演练，不抢卡 [C01][C03][C14][C16][C41][C42][C43][C44][C51][C67]。

- 只在另批的全新草稿根复制入口。阶段、锁、记录、临时件、控制、终态及停止回执全部指向草稿，草稿身份显式区别正式签发，仅在副本绑定根、演练权限及开发或合成输入身份，逐行审差。无正式权限文件、无真实留出路径、无真实评估字段、无 241 阶段调用。失败只留下演练证据，不消耗正式尝试 [C01][C12][C14][C15][C16][C51][C75][N01]。
- 先处理旧检查适用性。按现有代码推演，若旧置换仍失败，预期 C16:62 中断，保留失败和声明未到达 65–82 行，不能声称成功。演练不改判断、不挑能过的窗、不改控制回执。涉及第 69 行的另一重拒绝按静态分支记录；现行链路不保证可以自然到达，不能跳过第 62 行去制造覆盖 [C15][C16][C32][C33][C51][C56][C75][N01]。
- 最小结构样本提案为三颗共用 101 个预先固定的合成历史窗。按 L 为 1、2、3、4 各 25 窗，另 1 窗只有一个非目标对象且 L 为 0。保留真实键结构和互异历史，触发四层各 25 的速度名单、未满槽、删除、替换、满批 128 和真尾批。按 C37:55–77、C40:80–92，每颗 25×(63+94+125+156)+2=10,952 动作。这是覆盖所列分支的设计，不证明全量 I/O、独立枚举或实际通过。若要验证开发卡到整卡的数值可比性，另需同一开发历史子集和原账配对，不能用合成差替代 [C16][C31][C32][C34][C37][C38][C40][C51][C75][N01]。
- 由独立演练前序在隔离根产生合成键、掩码、比较和投影，不伪造正式成功。按阶段顺序核主机、解释器、包、源码、锁及前序，比较过后再锁速度名单。三颗各起一新进程，覆盖 08 单独的终态权重分支，依 C16:30–59 核 CUDA 设备、环境、模型、输入和比较摘要，执行控制后才写账并回读到完成。拟用 Python 3.10.12、Torch 2.11.0+cu128、NumPy 2.2.6、最高精度 float32、确定性、CUBLAS_WORKSPACE_CONFIG=:4096:8，按窗 F128 实尾。C18 的运行环境留空，版本取自 C45:11，需届时实测绑定。若上游为合成件，真实提取与转换行仍无覆盖 [C14][C15][C16][C18][C28][C31][C32][C34][C36][C38][C45][C49][C51][C75][N01]。
- 按开发窗数比例 101×26,471.0123/2,915 约 15.3 分钟；按动作比例仅约 1.9 分钟，因 100 窗控制不随动作数缩短，不拿后者排程。参照 08 模型控制约 100.59 秒，三份同量约 5.0 分钟，前向与控制先按约 20 分钟做量级估计，另留载入和回读，拟占 30 分钟，非保证。全规模对照为上节约 12.15 卡时的外线情景 [C06][C26][C46][C47][C68][C72][C75][N01]。
- 崩溃处置仅在独立草稿以既有事件顺序分别核对访问前拒绝、访问后已记录失败、访问后没有终态三种状态，最后一种按未知隔离。禁止对正式进程注入故障，任何实际异常停报，不重发 [C01][C14][C15][C51][C75][N01]。

## 4　冻结原文与实现分列 [C09][C10][C12][C14][C15]

**原登记。** C10 第 343 行原文节录 [C10]。

> 标签连接前有故障则停下记录，只修不涉及标签的构建故障，并在同一台机器上整份重建，不局部修补；连接后不得通过重建改变总体，如实报告故障。 [C10]

**Wayformer 同机重建。** C09 第 349 行原文节录 [C09]。

> 完整构建可按登记在同机续跑；连接前构建故障停止记录，修复后同机整份重建。唯一连接后维持总体和分母，披露故障。 [C09]

C10 第 339 行另有“整次构建只用一台机器，允许在同机按录制续跑。”上述范围区分正常续跑与故障重建。未见“尚未连接标签的前向失败一律永久作废整颗”的条款 [C09][C10]。

**现行入口。** C15:26–33、55–58、60–73、99–111、124–138 使用非阻塞独占锁，要求 attempt 为 1 且 truth_join 为 False。写独占 access 后才调用前向。正常返回写 done，可捕获异常在已开始时尝试写 stop 并返回 2；进程硬中断可能无终态。旧 access 已存在会使同根同阶段再次独占建档失败。C14:22 将缺终态等列为停止事项，同机重建仍需适用的新授权。访问已记、原地禁止重发、标签连接、开发盲拟合 O4 是四个不同事实 [C09][C10][C12][C14][C15][C16]。

SUPERSEDED-OK host142 的 forward142.py 只作历史追溯，审查对象取 host142r2 [C14][C16][C59][C73]。
SUPERSEDED-OK prechecks_r2.py、production_ledger_r3.py、controls_r5.py、production_ledger_r6.py、r6_scope.py、project_r2.py 和 run_stage_b_r6.py 按 C18、C19 的实用版本逐项核对，各自作用不由同名其他版本替换 [C18][C19][C23][C29][C30][C31][C32][C33][C34]。

SUPERSEDED-OK run_full_ledger02.py 为 C56 实际开发控制路径，run_full_ledger02_r7.py 第 22 行仍导入它 [C56][C76]。
SUPERSEDED-OK cl807_gpu.py 为同步置换核验源码，cl807_gpu_admission.py 处理资源准入而不替代 b10_checkpoint [C64][C77]。

```claims
C01 | sha | T5\cl1284_mtr06_highest_full\OWNER_CL1284.txt | f9395f6a659d5db8835dfedf55f2b8eb97d128ea1d0d0e09c06d279c917019bb
C02 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C03 | sha | T5\cl1267_wayformer_b_live_and_issuance\GATE_CL1267_B_FINAL_AND_7B_SCHEDULE.md | 1abfc93b116d9cbc6f108140af7fb3ac9e81bede1c78d41d004024518aeea0a0
C04 | sha | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 49f7a086e4b3bc82d6ea1c3d26994ca02192c22382e57e05c8aad35b4381ced1
C05 | sha | T5\cl1113_mainline_five_blocks_backward_plan\PLAN_CL1113_FIVE_BLOCKS_BACKWARD_TABLE_CARDS_SIGNOFFS.md | 242b24b62134fdcf67c4e654ba564b753644b4fb40739b4b9b48f62774950984
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md | 2d11cedd7ed3f195ed6b182097709a07fcac7f66795b83b6d386d9ed368c9501
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\REPORT_CL1273_STANDIN.md | b81acca94257216f3c00b2e48ec34a1778d44263be31a68944cfbcf1cb099fd1
C08 | sha | T5\cl1273_wayformer_full_standin\DRAFT_CL1271_THREE_B_LAUNCH_ORDERS_r2_cited.md | 2857560f2037e832ff020848787c2377f4ca52e36ee64df05af3900b003a1297
C09 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C10 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C11 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C12 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C13 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | efd45f939fda0b44edea719443f7e6a4ba08b071ea4aac946980095d29dc30e1
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\phase.py | 43a2ee41efa82fc7412bb6078a106d0e5505ee0a45cf74ee84bda898bb5a3b78
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\forward142.py | 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\census.py | 234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\inventory.review.json | 27c19cd9613da37cc873073dc7bbb5524ddf3a771ff4e71c0766a9a83943039a
C19 | sha | T5\cl788_wayformer_ledger_stage_b\records\full02_r6_package\CL788_FULL02_R6.tar | 6934865bbc312877016188100590bf1b928591e6e5b2bfd2e211f690f6c2ee71
C20 | sha | T5\cl788_wayformer_ledger_stage_b\records\FULL02_DEPLOY_AND_LAUNCH_06_RAW.txt | d7f1b9bf9c27413258bb414982fc912bfaacc10b818bd2c728c5d383066f42c5
C21 | sha | T5\cl788_wayformer_ledger_stage_b\records\FULL02_R7_SEQUENCE_LAUNCH_RAW.txt | 2b02f373aaf2fdc507428737d28d51c950ef5949ddad6d6d65eda51a3324a158
C22 | sha | T5\cl788_wayformer_ledger_stage_b\SHA256SUMS_CL788_CODE_r6.txt | 34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a
C23 | sha | T5\cl788_wayformer_ledger_stage_b\code\run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
C24 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | 147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b
C25 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_FOUR_FLIPS_READBACK_20261206_02_RAW.txt | 0f41b6a70858cbf531e8c19a04bf1f767edc8019b8cbbd2d5070be6b256b7887
C26 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_STATUS_20261205_03_RAW.txt | 1a8eb75d2782252776042048f6e5dc4bd01f2d5bfed9a6c5eceb0e10bbb10a1a
C27 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | dfdcc55274978afede858b1a4bbf8d627c05246726ad825db6bf726f141d36cb
C28 | sha | T5\cl788_wayformer_ledger_stage_b\code\model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C29 | sha | T5\cl788_wayformer_ledger_stage_b\code\project_r2.py | a9acbaafcb6ff716f1a30e249df312608f829e6e964702b0a14affcb278a3b07
C30 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r3.py | cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6
C31 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r6.py | dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9
C32 | sha | T5\cl788_wayformer_ledger_stage_b\code\prechecks_r2.py | 13b88bf6c610f2247997552a8a518219338ae4e9d10534d3415889388e05f5fc
C33 | sha | T5\cl788_wayformer_ledger_stage_b\code\controls_r5.py | 28b88390b3124c6d7364645d694321f2768764fadba247da333160481e120f82
C34 | sha | T5\cl788_wayformer_ledger_stage_b\code\r6_scope.py | f72a9229877913fbf15e6ec65cd66740110c74029c1c4df5d38ffce49071a5f7
C35 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\__init__.py | 1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782
C36 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C37 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C38 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C39 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C40 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\preflight.py | bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2
C41 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3038_10.2.15.142\stdout.txt | 96c0ccc46c59c1b83b513a0b433b6fcd82c9ce14d703fb5f4effcb56a0513f76
C42 | sha | T5\cl1250_mtr142_mig_io_readiness\GATE_CL1250_MIG_IO_AND_FINISH_r3.md | a93254c699595b9950c90fd1593f45343aa3c6a032b891c878dd196cd1940ac4
C43 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C44 | sha | T5\cl1283_142_slot_and_autobot_queue\occupancy142.sh | ab73a0b940554557558e3d1c224d4e6b5c3ca2df43a66a95d6e46120adf8b3b9
C45 | sha | T5\cl1281_241_gpu0_queue\ENV_7B_CL1281.tsv | 2615d49b8fba02ccc7eef45371ea98719e49bc4ebb896005626e7bab81e9c7a8
C46 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_gpu.json | 454abe58bee86252fa9da18dc5c5849aa22b258539d76b551051d8c9c76d866b
C47 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_FORMAL_AVAILABLE_BINDINGS_20261205.json | 37728d09cc86370983e06b2e290ffd05a2cf64e1bfae60f525df468472571722
C48 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_PROGRESS_20261205_03_RAW.txt | 5475605e17891f9a27a0751e1b27b39d7e3dcdf7d4930df766cc44299465869d
C49 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\build142.py | 88a3635d54fb426105d36ed4e039c74411d6ec3e73f0d013c32f1fc9f2217c13
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\models.template.json | 2fac349b4c94859421ce6b0dcf9e85bd8c8faa6402cb68260b3144e246ea5227
C51 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
C52 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C53 | sha | T5\cl805_wayformer_amendment_04\SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md | 80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b
C54 | sha | T5\cl806_push_amendment04\REPORT_CL806_PUSH.md | 87838428bbb2fd3f91524e628b38bbe992a435e246c9c2901443b08b0af309e8
C55 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C56 | sha | T5\cl788_wayformer_ledger_stage_b\records\run_full_ledger02.py | af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a
C57 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_FULL02_LAUNCH_20261130.md | 0659ef1958e6d8aefd5413dc667ca1d6fd8afec4eb455d1fde5731d033351906
C58 | sha | T5\cl788_wayformer_ledger_stage_b\ACCEPTANCE_PLAN_CL788_FULL02_R6.md | b4ef030da5ad3b5a3c891adc454b0dee1ffdcbed93b926df511b4a4a17fccd2d
C59 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142\forward142.py | 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
C60 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C61 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_COMPUTE_CHAIN_COMPLETED_20261203.md | c7add3330beeb89556e30872f237aed55c089eac5185df22debe6aee2dfbabbc
C62 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_S07_GATES_AND_STEP6_PREP_20261207.md | 5c74f268a5a057d493ce0ca7c63461cda4b6b0ba718be40a7266f3fb36930f20
C63 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_S08_GPU_SEGMENT_20261207.md | 422e14372a24f36722a58d27fd9ef0fd3a3111b2e4444b91ea48370e57c632a3
C64 | sha | T5\cl807_wayformer_noise_production\code\cl807_gpu.py | 95040b976ce95334e4af002abbb6440702356816bb4bcb5a4a8dfd5a8e0923e1
C65 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\SUPPLEMENT_CL1206C_CONVERSION_AND_LOG_r2.md | 4ef4fded8ce6f371e5489bf11e370ae7f8c3e94a00d3bd9a66f0592a27c858df
C66 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\CLAIMS_REPORT_CL1206C_142.txt | 1e3fe2aaba4ce22e0d81144769edea98677b68ad833ec21fd3df533532c3e180
C67 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3039_10.2.15.142\stdout.txt | 89ff96f593719e20e687583c6c4547df394ca3e3a45b850977e19f18eb9a5b92
C68 | sha | T5\cl1285_wf142_code_and_slot\audit85.py | 991627cf3575d3d56c721a9efb90de3b7db37c6a7562a27f7bc1bc517cf88c89
C69 | sha | T5\cl1285_wf142_code_and_slot\SOURCES_CL1285.tsv | 3031799f7c78c55c352a495e22a0edee17a5d411a472751a5db5afec84c3d3a5
C70 | sha | T5\cl1285_wf142_code_and_slot\CHANGES_CL1285.diff | ec5fbc98b7502db4a29916966da1326b81d91663f96c36361b913c4cde582af8
C71 | sha | T5\cl1285_wf142_code_and_slot\DRIVER_CL1285.diff | c76693b1679ad015c1337d3bde1575ae5367f5cba1d405253f4f143af66801fe
C72 | sha | T5\cl1285_wf142_code_and_slot\BINDINGS_CL1285.tsv | 25bca4931137ff91533c8db07fb75be4d5cdca097da97d10393b15aa5139d0e0
C73 | sha | T5\cl1285_wf142_code_and_slot\HISTORY_CL1285.tsv | 90525b8e2b572cd21866e8dad22dd68b67b6963709d1a94bc975ad2f6c32464d
C74 | sha | T5\cl1285_wf142_code_and_slot\SCHEDULE_CL1285.tsv | d77c6e8cd979960963a32f331a1bd62f73e038c1d2914104c818a3b0360dc5f6
C75 | plan | CL1285.only.design.no.operation.142.draft.preconditions-and-crash
C76 | sha | T5\cl788_wayformer_ledger_stage_b\records\run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C77 | sha | T5\cl807_wayformer_noise_production\code\cl807_gpu_admission.py | 2c11185d75f614c75baf27c9677149b8be6102068d242529fb684442b6b19a7b
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
