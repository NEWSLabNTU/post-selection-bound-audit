# 给科研（11）｜CL1329 五项裁定与下一轮执行指令

Tier 3 - 误用冻结程序或一次性权限会损害正式证据。保留原件和原号，异常只停受影响步骤。
Action: none
Kind: supplement

**本轮第一目标是拿到第三个模型的正式论文数字。** DenseTNT 优先争取，MTR WOMD 同步推进。AutoBot 留出按实际可用时段接入。谁先达到主读条件谁先送，获准即执行。正式结果一到就先报，无需等其他线。[C01] 46–53 [C06] 7–13 [C50]

以下五项已裁定，自收到起按本件衔接上一轮指令。结论和方法不重复送审。原端在原权限内直接落实，新增一次性操作按下文合送。对照[主线独立复核](../cl_mainline_review_k6_20261219/REVIEW_CL1329_K6_MTR.md)及[相邻回执](../cl_mainline_review_k6_20261219/CLAIMS_REVIEW_CL1329_K6_MTR.txt)。[C01][C02][C06][C49][C50][C51]

| 已定事项 | 收件后并行推进 | 下一次要看什么 |
|---|---|---|
| ① DenseTNT 采用修订甲案 | 科研（11）和原端完成 E 的限项修改，保留独立距离复算，核准最终读取路径 | 新号合并申请，获准后交 241 实际首组、预算决定及正控结果 |
| ② HP07 解除对 MTR 科学验收的依赖 | 科研（10）与原端改用独立的资源交还依据 | 实际可受理、预记、开 H、三颗 CPU 通过及 GPU 前向分别报告 |
| ③ 241 调序 | 有确定合格时段则 HP07 优先。无确定时段则 DenseTNT 可先送、获准先跑 | 说明本次真实顺序、预计占用和下一项可接时间 |
| ④ MTR 查因与首读准备 | 原执行端核全窗差异、N4 和 F/C 收货，推进训练校正。139 继续 07，按真实判断接 08 | 无标签查因结论、读前计数、校正及 08 实际进度 |
| ⑤ AutoBot 接受旧表补算 | 科研（11）更正 u、v 释义，复用原汇总 | 不重读，不占卡，不延后任何主读 |

## 数值环境是科学条件，所有执行端遵守

**不得自行更换 Torch、NumPy、Python 解释器或数值构建。** 不因速度、包可用性、内存或其他机器空闲，另选一个“能跑”的环境。版本不同、同版本不同构建、实际加载库或数值设置变化，均可能改变近似并列的首选、对象选择、重拟合结果及论文增量。[C38] 13–15 [C50][C52]

- 逐任务沿用原批准的主机、解释器和构建。复用原启动记录，核实际进程加载的 Torch、NumPy、相关 BLAS 或 CUDA/cuDNN、设备、精度、TF32、确定性、benchmark、线程及批摆放。只核本任务涉及的项，缺什么补什么。对配对两臂明确唯一预定差别。保留原版本路径和证据，单独起一个 Python 打印版本不能证明生产进程实载。[C01] 10–17、30–41 [C15] 45–47 [C39] 19–30 [C40] 1–18
- DenseTNT 的 241 原号记录为 unitraj_cu128、Python 3.10.22，118 合成计时是 Python 3.10.12。[N91]两端记录的 NumPy 2.2.6、Torch 2.11.0+cu128 相同，OMP、MKL、OPENBLAS 线程变量均为 1。[N92]118 的证据只支持该机计时与合成核对。不得据此替代 241 实测，也不要把这套版本套到其他模型。[C39] 19–30 [C40] 1–18 [C41] 3–4
- 路径误指可直接恢复到已核定的原环境。若确需改变数值环境、内核、精度、硬件或摆放，且超出已批准差异，使用前一次报明原值、拟改值、影响的配对与最小验证方案。不能自行认定等价、调容差或混入正式表。只暂停受影响的计算，其他线继续。[C50][C52]

## ① DenseTNT WOMD　把修订甲案推进到实际正控

**原 a02 已完成首组计时，按预算停止并交还。** G 为 51848.73 秒。[C73]保留原号与全部记录，科学正控尚未通过。118 上 A、B、E 的 107 个合成组逐组摘要一致，连续 E 已退出 0。已有成果直接沿用，连续 A 有终态就收，不以等待它或继续优化为由拖延准备。[C01] 10–12 [C03] 8–18 [C08] 1 [C44] 367–479 [C48] 9–22

1. **按 E 修订，撤回 D3。** 保留 E 其余已核提速，将 `k6r3/refit19.py` 的 `_menu_cost` 恢复为 A 的独立 NumPy 分块计算。主算与独立重拟合不能共同依赖同一 `cl240_core.ade_mm` 来证明一致。复用原合成样例检查独算、选择及结果差异，确保单侧算错可检出。原 E 的摘要只代表原 E。[C09] 49–62、98–110 [C13] 9–36、143–154 [C37] 2–6 [C53][C54]
2. **修实际入口。** 保留原冻结件，在本次专版准确绑定 `cl240_core.py`、`draws.py`、相关主读与适配文件、编译选项及实际加载的 `menu28.so`。核成员表、发布绑定及实际 `consume241 → main.bind`，用无研究数据的原入口检查确认新件受理、错件拒绝。禁止跳过摘要检查。原 E 在旧成员表上只匹配 35/37，单独调用 `one` 不能证明正式入口可用。[C14] 8–32 [C37] 2–6 [C45] 112–135 [C46] 20–44 [C56]
3. **正控必须检验最终读取器。** 优先让 K6 与 T1 候选共用经审的生产计算路径，列清剩余差异和覆盖。若只能 E9 改动而 T1 留用旧核心，将具体差异、等价证据、未覆盖风险与新号合送，我在同一单内裁定。未经确认不得把两套实现认作同一套。保留原植入、打断、同抽衰减、四格交叉评分、独算、故障检出和 CV 双分支。M 仅描述，19 次零档极差仅作经验筛查。不得根据非零结果改判据。[C10] 76 [C11] 31–45 [C12] 20–57 [C47] 52–55 [C55]
4. **差异核清即合送实际新号。** 一次包含最终构建、原域全扫、三颗私表各一次、CPU 与主存预算、241 时段、自动停续及交还。只核本次变化，不重办 B5 和切源。旧入口仍写有 a02 和 48 小时，新号核对实际生效的号次、有效期、预算与资源，保留原号不动。方案与调度已定，新号实发和私表新用途仍按原约定一次确认，不含 T1。[C06] 23–28 [C35] 21–46、122–135 [C42] 9–12、58–118 [C57][C58]
5. **获准即跑，由 241 自主判定。** 用新号实际初始化 I、含回执的首组 G，按 `ceil(I + 133.5 × G) + 7200 ≤ 230400` 秒及有效资源判断。[C74]首组计入 107 组。条件满足即续余下 106 组，超限按原规则收计时并交还。报真实 I、G、峰值、决定及首个后续进度。区分预算停止、技术故障、信号不足和科学通过。T1 的父端、私表用途和收表同步备齐，科学验收通过即合送正式首读。[C06] 25–28 [C11] 35–43 [C42] 93–127

恢复独立复算后约 55.10–56.29 小时，仅为替换分段耗时的情景。[C75][C76] 1667.30 秒的 G 上限也仅适用于旧 I。[C77]以新号实际回执为准，无须另做一次 241 全规模计时。[C01] 19–26 [C03] 13–18

## ②、③　241 交卡与 HP07 受理

**仅对 HP07-a01，解除 MTR 06 全窗和原 32 窗科学通过的前置要求。** MTR 科学判读继续待查。科研（10）负责受理、逐件预记和对账，原保管端执行，CL253 供核，科研（11）协调。角色已确认，直接补实际调用对象及订单，避免反复请我询问。受理端没有常驻进程，不能把口头承接报成已受理。[C01] 48–50 [C07] 5–13 [C50]

- 由原端同步改 `supply25.py` 的证据绑定、现场控制项和 `hp25.py` 的消费路径。用 F/C 各自原回读、真实退出、GPU 实际交还和共性故障排除依据替代科学通过条件。保留原证据和真实科学状态。不得伪填 `full_accept`、`accept32` 或 `mtr06_accepted`。核实科学待查但资源确已交还时可以受理，缺退出、卡仍被占或发现关联设备、输入和环境异常时必须拒绝。只复核和重绑相关差异。[C26] 34–93 [C27] 52–87 [C59][C60][C61]
- 12 月 19 日台北 10:54，241 可用主存 114.94 GiB，GPU0 空闲显存 27,565 MiB，另有其他账号计算进程，利用率 100%。[C78][C79]不干预他人任务。临近接卡刷新原条件，净主存至少 107,045,211,160 B、空卡且可用显存至少 19,327,352,833 B、净盘至少 2 GiB，按更高的实际峰值、有效额度及连续时段核算。隔离、唯一计次、逐件实际字节核验照旧。三颗 H 全过后接权重及 GPU，不含 Q6。[C03] 21 [C04] 29–38、59–62 [C06] 32–35 [C28] 22
- **调度当场决定。** 若已落实首个合格 HP07 时段，优先保留。若 GPU 仍被占、HP07 无确定时段，允许 DenseTNT 的 241 CPU 新号优先合送，写明对 HP07 的影响，获准即启动，无须再问顺序。K6 在跑不登记 HP07，HP07 自登记至关闭排除新 K6。先行者实际交还后，立即重核接续条件。不能中断正控去抢瞬时空档。[C06] 32–37 [C27] 52–75 [C50]

## ④ MTR WOMD　查因、训练校正、139 接续和主读并行

**06 的行政终态已补证。** 241 的 C 自身 `EXIT.txt` 为 12 月 19 日 02:09:02 退出 0。F/C 各回读 5,858 窗、3,150,786 动作。最高精度下，首选、六路按位、共同保留同编号和全部 64 路同编号超 1 mm 分别为 12、125、97、1,615 个动作，首选、次序、集合改变分别为 3、29、13。原 32 窗完全复现。F 保持正式账，C 限固定选择敏感性，禁止替代或重拟合。[C04] 39–58 [C16] 8 [C17] 263–267 [C18] 293–298 [C20] 112–164

1. **查因先用已有无标签证据。** 由原端按现有权限区分同编号漂移、NMS 换序、换集合和首选切换。至少 9 个首选超线动作未换编号，至少 96 个六路按位超线动作未换序。结合原批位置、尾批、断点前后和运行环境查分布，保留各组分母。对三次切换核两臂前二概率差和 64 路最大概率差，F 间距大于后者两倍按完整性异常处置。已有明细仅对 64 路同号超线生成，缺项不得填零。先报证据能排除什么、仍不能解释什么。现权不足时合报最小无标签核查，不启动全量重算。[C01] 37–41 [C18] 294–298 [C19] 9、20 [C20] 131–152、282–295 [C62][C63]
2. **首读前解决 N4。** 复用已许可的正式 F 无标签完整性流，逐颗交 `S0_replaceable_outside`、`outside_unique_max`、可替换窗基数和来源。已有颗先核，未完成的随原验收收取。当前过门颗存在可替换窗首选在六路外时，可能读完整颗后才抛错。非零先处理定义和实现的冲突，无证保留未知。不得删窗、改首选或改变六路。坐标超线原因未厘清前，受影响的科学读取暂停，其他准备照常。[C17] 64、263–267 [C18] 298 [C21] 13–25、41–51 [C22] 16–25 [C23] 48–59、87–89、126–144 [C64][C65]
3. **原 MTR 执行端负责有权限的父进程，科研（11）负责接缝及合成核对。** 将正式 F 原始统计与摘要先落稳，C 单独记录。复用合成输入让 C 在 `collect` 内失败，确认 F 回执仍可取、异常可追溯、不会重读。核实际安装的新版 `three.py`，保留双基线八列、同颗同窗同折同支持、配对带、独算和补表传递。仅补充量缺失就留缺，不连带丢掉主表。[C19] 58 [C21] 76–109 [C22] 73–101 [C24] 68–94 [C36] 28–55 [C66][C67][C71][C72]
4. **立即做训练校正无卡准备。** 复用 MT-CL1308-a02 已收的 CPU 起源和 36,854 条名单，核 407 项实际映射、隔离导入、构建、朝向、容量以及实载证据。预测代理约 0.94 卡时。[C80]原许可内有可完整跑完且不挤占 HP07 的时段即用。交三颗预测、独立配对及校正表的真实状态。[C06] 36 [C07] 14–21
5. **139 继续 07，按证据接 08。** 科研（11）编制 `facts06` 和 `common`，如实记 06 科学待查。07 正常终收后用本次挑战与实际人工判断，查 06 的问题是否同样影响 07、08。不得预填共性通过，也不把 06 待查本身当成永久阻塞。原执行端按 science07、common、facts06、resource 顺序提交，由 139 原保管端唯一签发。分别核 08 发令、实际启动、首个有效进度。07 保留 a0008，08 保留 a0004。[C06] 39–46 [C07] 22–25 [C15] 45 [C25] 67–80

## ⑤ AutoBot WOMD　接受补算，纠正公式和正文解释

接受 #9813 三颗旧表同次补算，保留原回执和原表，只更正派生表头及文稿。`TOFF_READ_01.txt` 第 8 行 u、v 标记对调，沿用 `paper29.py` 的既定定义，不改 T_off，不重读旧表。[C29] 1 [C30] 8–12 [C33] 38–51 [C34] 48–53 [C68][C69][C70]

以同窗 `D = L(N6) − L(S)`、实际换对象标志 A、全体窗口分母逐颗计算，再三颗等权。以下单位均为 mm。[C03] 23–27 [C31] 2–5 [C32] 2–5

| 量 | 定义与复算 |
|---|---|
| 出手净贡献 | D_A = E[A·D] = +1.140733 [C81] |
| 未出手净贡献及绝对贡献 | D_off = W2 − D_A = +0.067885，T_off = E[(1−A)·\|D\|] = 0.877513 [C82][C83] |
| 未出手时错过的 N6 改善 | u = (T_off − D_off)/2 = 0.404814 [C84] |
| 未出手时避开的 N6 损失 | v = (T_off + D_off)/2 = 0.472699 [C85] |
| 实际出手对全体的两项贡献 | 净多改善 a_A = a + u = 0.602526，净少损失 b_A = b − v = 0.538207 [C86][C87] |

正文同时报全体与出手贡献。全体净少损失大于净多改善，实际出手的两项贡献接近，三颗构成不同。D_A 描述带跨零，W2 为 +1.209 mm，方向未定，两项原判均为丁。[C88]不能据此认定主导机制或纯对象身份效应。Wayformer 缺失项保持缺失。后续各模型在获批正式流内同次补算，不为补表追加读取。[C01] 55–68 [C32] 2–9 [C34] 86–90 [C50]

## 执行与交付

- 优先复用服务器已有自主运行、回读、预算停续和交还机制。跨网必要的在线密文交接一次完成后由服务器接管。电脑关机、VPN 断线或本机未唤醒不应阻断已授权的自动步骤。人工判断与独立受理仍由原角色负责，失联先查原号，不重发。不再新增本机定时签发或必需的唤醒任务。[C06] 54–60 [C07] 5–25 [C38] 5–11
- 自有资源内普通工程问题直接解决。只核差异，复用已验收原件。各线见到确实改变科学定义、数值环境、冻结范围或一次性权限的问题才集中报我，不等全轮结束。其他主线沿原许可。已出正式结果立即报点值、区间、原判和适用范围。[C50]
- 以台北时间更新实际进度。10:54 的 139 样本为 4,319 窗、2,353,693 动作。同速假设下 07 约 12 月 20 日 04:25 完算，若可立即接续，08 约 12 月 23 日 08:12 完算，另计验收。第三模型争取 12 月 23 日，12 月 23–25 日是工作估计。用新回执滚动替换，分开报计算完成、科学验收和正式出数。[C01] 51–53 [C03] 22 [C05] 20–40 [C38] 10–11
- **只交一份简短 Markdown 给我，不做 PDF，不自行转发。** 首行写新增正式数字。尚未取得时，写清哪个实际条件还缺、谁在办、最早何时能交。附关键原件路径、行号和摘要。优先报 241 实际启动或准确停因、MTR 差异证据与 08 状态、HP07 是否开 H、三颗校正是否收齐。文档或静态核对通过不能代替这些结果。[C06] 60 [C50]

## 附录　原件和权限

本次只用 r2，首稿缺逐项数值引用，已补齐。CL635 核对纪律 v4、文档校验 v6。[C43] 本件记录上述裁定和执行顺序，不是服务器操作票。工作目录 T5 为 `D:\Codex\2026-10-23\task-5`。复用原令的任务目录、访问范围和执行角色。下列现场路径只列既有状态与行政凭据。受限明细由原端按已有权限处理，协调端只收许可范围内的汇总。原号权限不得复制给新号。本轮不新增真值、标签、封存件或正式评分访问。

```access
READ | pc | T5\cl_mainline_review_k6_20261219
READ | pc | T5\cl_mainline_next_keyan11_k6_20261219
READ | pc | T5\cl_mainline_next_keyan11_timing_20261219
READ | pc | T5\cl1329_keyan11
WRITE | pc | T5\cl1329_keyan11
READ | 118 | /home/thsxw/k11_k6sim/runs
READ | 241 | /home/thsxw/cl1284_mtr06_gpu0/EXIT.txt
READ | 241 | /home/thsxw/cl1284_mtr06_gpu0/run.log
READ | 241 | /home/thsxw/cl1286_mtr06_gpu0/EXIT.txt
READ | 241 | /home/thsxw/cl1286_mtr06_gpu0/run.log
READ | 139 | /home/thsxw/MT139-CL1311-07-a01
```

```claims
C01 | sha | T5\cl_mainline_review_k6_20261219\REVIEW_CL1329_K6_MTR.md | df81612410924ead6c0506216ca2db8971b873d60160923690a0545a3dccf75b
C02 | sha | T5\cl_mainline_review_k6_20261219\CLAIMS_REVIEW_CL1329_K6_MTR.txt | aaffb0df6247a2136acc7bc86d04d60f1064b1d0db9323d0dad206950c8e014f
C03 | sha | T5\cl_mainline_review_k6_20261219\verify.txt | c863c00ad5e971598fb79f1adb26a251384613fae333e07fb400b840a1bd6295
C04 | sha | T5\cl_mainline_review_k6_20261219\live241.txt | 9ddd0c5b546e9a7e7bd218dc2dbc9b42006153cc878ca925b90d41c8ddecba02
C05 | sha | T5\cl_mainline_review_k6_20261219\live139.txt | 239d385bd2f00fafbe5591490dea640e4fd77f982fcdbf01b6bdd1c69fadb581
C06 | sha | T5\cl_mainline_next_keyan11_timing_20261219\NEXT_KEYAN11_TIMING_20261219.md | 49c911f5bb52b654479288155d5c6fd6edd1cc8b0e4dc45ac8061c2d9a2704bb
C07 | sha | T5\cl1329_keyan11\OWNER_PASTE_KEYAN10_20261219_0144.txt | 3e4fa549caf3f7d326338373b5afef79950cdeed78eff34b69213fdc9b0a36e3
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9820_10.4.42.241\stdout.txt | b675386dfbb1ed6c18c7884bb0347506241f16a85a5f13108029bdd50cdaaaa7
C09 | sha | T5\cl1329_keyan11\k6sim\equiv\DIFF_A_TO_E_01.diff | b0ed494cdfe49aadb6dece602075a06164edfa1d1aa9a5d238f93d06dde09e12
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C11 | sha | T5\cl1318_keyan10\OWNER_CL1318.txt | 07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3
C12 | sha | T5\cl1329_keyan11\t1_29\out_01\LAYOUT29.tsv | ee8b8a69e561627264c3752a95e56b695e84041cd4cdb2d9f82503a698d361d9
C13 | sha | T5\cl1327_keyan10\dense\k6r3\refit19.py | 0bb0052d5991b0137100177c2dcd852166afe0fc6dc9acf44629cdfba52e325e
C14 | sha | T5\cl1329_keyan11\newnum\CORE_GATE_CHECK_01.txt | 1543a80f3c4e484fe4a59da3f15266b482df301b6a2a6f5d0a6b22dd8bd08782
C15 | sha | T5\cl1311_keyan10\SUMMARY_CL1311_r3.md | 29d70fa91c259e9326094dc6139eb3c6873fac790a27273599e59d388ad41a49
C16 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C17 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C18 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C19 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C20 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C21 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\main.py | a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609
C22 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\three.py | 15cf2fb29227097c4f6fd5262216238165016e89d2202029e4cdf3d96b3de052
C23 | sha | T5\cl1329_keyan11\da29\r2\parent_02\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C24 | sha | T5\cl1329_keyan11\da29\r2\mtr_sink29.py | ca16e6a9ea7e2506a272c64840975d28721f5084d78e2409d71d6639cc9026d7
C25 | sha | T5\cl1329_keyan11\mt139\docs139_r2.py | 8ceeebf3385a4d5483fdfb3e6061ec711c71da1645bf7ff340b95db4101761f7
C26 | sha | T5\cl1326_keyan10\hp\supply25.py | d5893c678e3f2217601e8dc20bdd5c5a8c2b393de38ad1a3aad3cf59c548e07a
C27 | sha | T5\cl1326_keyan10\hp\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C28 | sha | T5\cl_handoff_keyan11\HANDOFF_KEYAN11_r2.md | c490a93556ff765ebb77a92f0cbfb1c734f8f5845c8ac60cfb7078278ce34985
C29 | sha | T5\cl1329_keyan11\arm_toff\RECEIPT_TOFF_9813.json | 1124d9f0801b6e25e51dbff88d839dd6416a378b5477e18c54d61c520c9dc20d
C30 | sha | T5\cl1329_keyan11\arm_toff\TOFF_READ_01.txt | c503cb3673294d325b582c318e729853f1363dd95a8526c1897ab463d43fa83a
C31 | sha | T5\cl1323_keyan10\AUTOBOT_WOMD.tsv | 4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701
C32 | sha | T5\cl1329_keyan11\supp_w2\r2\DA_EXISTING.tsv | 6f206bbf0e42be80b0e007f13e7cb42d0197f967e7cb0bb6b10d5aa091bd3f32
C33 | sha | T5\cl1329_keyan11\da29\r2\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
C34 | sha | T5\cl_mainline_next_keyan11_active_20261218\NEXT_KEYAN11_DA_TOFF_r2.md | d6520e8cd7fa22d976a62c8cb487c05d0938c106f10afe140f6beeb476be923d
C35 | sha | T5\cl1327_keyan10\dense\authority24.py | 8794e667913cb0d9a7e02830b20781c35e4d8dda0c6e6bcbb106671da5bc1211
C36 | sha | T5\cl1329_keyan11\REPORT_SUPP03_K6_107_MTR_SEAM_KEYAN11_20261219.md | 080945591fafa451076285b967d41a896a06d37528d6c27a1218b86b339b2c33
C37 | sha | T5\cl1329_keyan11\k6sim\equiv\DIFF_A_TO_E_01.tsv | c0110e86926e49273229ede1aef788f4e58b660882b177977bd464b0a0123e98
C38 | sha | T5\cl1329_keyan11\OWNER_20261218_2315.txt | 6b3fff5a196ff482cbab980d89391504683be7becb08bbb988473aabd0957e2c
C39 | sha | T5\cl1329_keyan11\REPORT_TIMING_SUCCESSION_KEYAN11_20261219.md | 88a5d3e5a6c9682ef7102de5816ef3af18b0139047dbe834b2a2e6ef6ae18920
C40 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9796_10.4.42.241\stdout.txt | 5d07a6bd1ad5ca06cb29fa7566a8dcad24e49ada6d82c16f3c3c01acc5873a00
C41 | sha | T5\cl1329_keyan11\k6sim\records\site118_03b.out | 4a78de98325f468a22a91ef3b4e25cd874dec93580179ac345f2bb532aadc6cb
C42 | sha | T5\cl1327_keyan10\dense\budget21_r2.py | 0ea94553938f88a2fa7472746fd1f2a8dac0078709ea4ea6af9e5e61d12c3319
C43 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C44 | sha | T5\cl_mainline_review_k6_20261219\live118.txt | 16d03764f68eb3a56216f3895dba06d814c0aa7bec6beaedddfe60e7315896aa
C45 | sha | T5\cl1327_keyan10\dense\k6r3\series19.py | 2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f
C46 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c
C47 | sha | T5\cl1329_keyan11\REPORT_SUPP01_K6_ENTRY_CORE_DIGEST_KEYAN11_20261219.md | f58ed42cd25901ddc4dd8b70c693f1f615008c358e51106d704093a73ae3a880
C48 | sha | T5\cl1329_keyan11\REPORT_E_REVIEW_SUCCESSION_KEYAN11_20261219.md | 96757966a029ab9c185d8d1f8afa63c6faf8f18aa6aa97f4e2b10f0f1de041ae
C49 | sha | T5\cl_mainline_next_keyan11_timing_20261219\CLAIMS_NEXT_KEYAN11_TIMING_20261219.txt | 6aefb5ec36a5cecc05bcdc1cf8e44208b5a2bfd9effac53b202c6b024d28efa6
C50 | sha | T5\cl_mainline_next_keyan11_k6_20261219\OWNER_MESSAGE_20261219.txt | c31c0bfa124b754c96b8771080b69ac2004e9d18e90d1dc92d12e3257378b7a3
C51 | ruling | T5\cl_mainline_next_keyan11_k6_20261219\OWNER_MESSAGE_20261219.txt | 1 | contains "你建议我裁定的5项都按照你的建议来裁定。"
C52 | ruling | T5\cl_mainline_next_keyan11_k6_20261219\OWNER_MESSAGE_20261219.txt | 1 | contains "不同的torch或者numpy算出来是有差异的"
C53 | line | T5\cl1329_keyan11\k6sim\equiv\DIFF_A_TO_E_01.diff | 104 | contains "sys.modules['cl240_core'].ade_mm"
C54 | line | T5\cl1327_keyan10\dense\k6r3\refit19.py | 148 | contains "_menu_cost(take,target,cost)"
C55 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 76 | contains "Bind that model’s final reader, adapters and configuration"
C56 | line | T5\cl1327_keyan10\dense\k6r3\series19.py | 135 | contains "main.bind(cfg,stack,dense=link)"
C57 | line | T5\cl1327_keyan10\dense\authority24.py | 31 | contains "DenseTNT-CL1324-E9-a02"
C58 | line | T5\cl1327_keyan10\dense\budget21_r2.py | 11 | contains "LIMIT=48*3600"
C59 | line | T5\cl1326_keyan10\hp\supply25.py | 72 | contains "'full_accept','accept32','release'"
C60 | line | T5\cl1326_keyan10\hp\supply25.py | 91 | contains "site['controls']['mtr06_accepted']"
C61 | line | T5\cl1326_keyan10\hp\hp25.py | 66 | contains "supply.bind(terminal,decisions,authenticate)"
C62 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 298 | contains "until the cause is found"
C63 | line | T5\cl1286_mtr06_highest_certificate\produce86.py | 134 | contains "flips="
C64 | line | T5\cl1329_keyan11\da29\r2\cand\mtr\main.py | 25 | contains "S0_replaceable_outside"
C65 | line | T5\cl1329_keyan11\da29\r2\parent_02\fit29\native.py | 141 | contains "if any(a['k0'] is None"
C66 | line | T5\cl1329_keyan11\da29\r2\cand\mtr\three.py | 81 | contains "sens[s]=core.frozen_C"
C67 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "A certificate-side failure never blocks the formal receipt."
C68 | line | T5\cl1329_keyan11\da29\r2\paper29.py | 41 | contains "u, v = (t_off - off) / 2, (t_off + off) / 2"
C69 | line | T5\cl1329_keyan11\da29\r2\paper29.py | 46 | contains "a_on, b_on = a + u, b - v"
C70 | line | T5\cl1329_keyan11\arm_toff\TOFF_READ_01.txt | 8 | contains "u=(T_off+D_off)/2"
C71 | line | T5\cl1329_keyan11\da29\r2\cand\mtr\main.py | 81 | contains "z.executed29=executed_share"
C72 | line | T5\cl1329_keyan11\da29\r2\cand\mtr\three.py | 100 | contains "attach_executed(report,products,executed)"
C73 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 12 | ^241 a02 actual \S+ (\S+)  | 51848.73 | point | single
C74 | value | T5\cl1327_keyan10\dense\budget21_r2.py | 58 | ceil\(I\+(133\.5)G\) | 133.5 | exact | single
C75 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 16 | refit time \S+ (\S+)$ | 55.10 | point | single
C76 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 17 | refit time \S+ (\S+)$ | 56.29 | point | single
C77 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 18 | old I (\S+)$ | 1667.30 | point | single
C78 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 21 | available GiB (\S+)$ | 114.94 | point | single
C79 | value | T5\cl_mainline_review_k6_20261219\live241.txt | 31 | , (\d+) %$ | 100% | exact | single
C80 | value | T5\cl1329_keyan11\OWNER_PASTE_KEYAN10_20261219_0144.txt | 21 | 约 (\d+\.\d+) 卡时 | 0.94 | exact | single
C81 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 27 | ^mean (?:\S+ ){1}(\S+)  | +1.140733 | point | pooled
C82 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 27 | ^mean (?:\S+ ){2}(\S+)  | +0.067885 | point | pooled
C83 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 27 | ^mean (?:\S+ ){3}(\S+)  | 0.877513 | point | pooled
C84 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 27 | ^mean (?:\S+ ){4}(\S+)  | 0.404814 | point | pooled
C85 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 27 | ^mean (?:\S+ ){5}(\S+)  | 0.472699 | point | pooled
C86 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 27 | ^mean (?:\S+ ){6}(\S+)  | 0.602526 | point | pooled
C87 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 27 | ^mean (?:\S+ ){7}(\S+)  | 0.538207 | point | pooled
C88 | value | T5\cl_mainline_review_k6_20261219\verify.txt | 27 | ^mean (?:\S+ ){0}(\S+)  | +1.209 | point | pooled
N91 | nonvalue | 3.10,.22,.12 | Python 的小版本和补丁号，来源见 C40 与 C41
N92 | nonvalue | 2.2,.6,2.11,.0 | NumPy 与 Torch 软件版本构建标识，来源见 C40 与 C41
```
