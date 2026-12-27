# 给科研（10）｜恢复主线统筹，优先取得第三个模型的正式数字

Tier 3 - 一次性读取、原计算保全和跨会话接续。异常只停受影响的步骤，保留真实退出与原始证据。
Action: none
Kind: supplement

**2026 年 12 月 20 日，台北时间。收到后请立即恢复统筹，在既有授权内直接组织原执行端并行工作。** 我同意本轮[主线独立复核](../cl_mainline_review_handback_20261220/REVIEW_MAINLINE_20261220.md)的处置方向。科研（11）的交接遗漏了 139 锁停和 DenseTNT 首读两支代码的差异，按下文更正。目标是 **12 月 22–23 日争取拿到第三个模型的正式论文汇总**。谁先具备正式读取条件就先送、获准即做，不等全线齐备。[C01][C92] 9–34 [C93][N01]

| 收件后同时分派 | 负责端 | 下一次要交的实物 |
|---|---|---|
| 首要任务 · DenseTNT WOMD | 你统筹，原读取端做 T1，科研（11）只收完既有 K6 | 一套可签发的首读入口、合成贯通结果和合并申请，最后只补正控终态与现场变化 |
| 紧急保全 · MTR WOMD | 139 原端保 07，241 原端做训练校正，主读端并行查因 | 07 可采信范围和缺证、08 接续条件，三颗训练预测与配对的实收状态 |
| AutoBot 多对象留出 | 原留出端执行，CL253 供核，你协调 | Q6 最终入口、真实责任人及唯一一次追加评估申请 [C50] 12–17 [N01] |
| NDPNet 与两条 nuPlan | 原端沿原分工 | 收已有结果，纠正解释，不挤占前三项所需资源 |

你上次的 HP07 a04 已失败交还。此后 a05 已关闭，K6 a03 已由科研（11）代办。**同一执行号只由原受理端办理。** 科研（11）完成 a03 和 243 十窗原任务的收尾，结果由你汇入总报。沿用现有回执，不重发、不另起守候程序，不接管在跑进程。原端未恢复就报具体缺口，先做能办的部分。你直接在已有授权范围内联系各原端，日常调度不用我逐条转话。[C102] 5 [C75] 1–15 [C32] 10–16 [C06] 4–9 [C103] 3–12

## 调度裁定　资源足够就共卡，无须等到完全空闲

**今天先核 241 的 MTR 训练校正。** 11:29:00，GPU0 有 CarlaUE4 进程，占 2,831 MiB，空闲 29,215 MiB，当次利用率为 0。这是当时的快照。原号下未见三颗预测、配对目录和优先凭据。立刻办无卡部分，发令前只刷新会变的资源。不能只看一次利用率，也不能看见其他 PID 就放弃时段。[C106] 12–32

- 允许在原任务范围内共卡。用同构建、同批摆放的已有峰值和当时可用显存判断能否覆盖下一完整阶段，兼看主存、CPU、读盘、吞吐和在跑任务。保留 K6 的 70 GiB 作业安排及另留 24 GiB 的原要求，按新增峰值核算，已驻留内存不重复扣、两项不共用同一份预留。满足条件立即接续，资源不足只延后冲突阶段。K6 及其后 T1 优先，不能为了多开进程拖慢第三模型。[C78] 29–32 [C105] 23–31 [N01]
- **要改到真正拦截的位置。** 241 训练候选 `site241.py` 同时要求无计算进程和独占租约，`controller.py` 在发令和退出时查租约。139 的 08 候选父端和现场入口都查空卡。原端先核生效字节。纯调度限制按本裁定做最小差异，签发、入口和回执统一如实记录共卡，保留单号互斥、设备身份、有效期、原资源下限和失败锁。资源不足应在消耗次数前排队。以合成状态核够用、不够用及过期三支，按原权限对变更做一次独立差异复核并更新绑定。若空卡先到且原版满足条件，直接沿原版走，勿等改版。[C108] 101–125、202 [C109] 98–120 [C110] 92–103 [C111] 74–79
- 不伪填空卡或独占。若确有签署条款限定物理独占，列原行及最小例外，一次合送。共卡不改变主机、卡型、实际加载库、Python、Torch、NumPy、CUDA、精度、确定性、线程、批长、尾批及配对口径。不得靠减批、换库或换机挤出空间。只动本组资源，不干预其他进程。共卡不会解开 139 的 07 锁。[C30] 19–25 [C98] 12–18 [N01]

## 一　DenseTNT 现在就把 T1 做到可执行

241 于 10:43:33 选择 full107，首组 G 为 1225.92 秒 [C81]。11:33:39 进程在跑，有 3 个组文件，未见交还或故障标记。组数只报进度。按首组同速，正控约 12 月 21 日 22:49 完算，按预算公式推算约 12 月 22 日 09:50。T1 另有约 12–16 小时的训练成本代理，还需读写和验收。以上是排程推断，按实测更新。[C113] 3–19 [C03] 18–19、36–39 [C19] 20–24 [C20] 6–9

**今天先解三处缺口，勿等 107 组结束。**

1. **合并入口。** 以 a03 数值树和 `newnum/a03/t1_r1/main.py` 为底。第 379–380 行还调 tables21，另一支 76 件清单虽已调 tables29，却仍绑旧核心。仅移入 tables29、executed29、必要的调用、接收与摘要变更。沿实际 link18、site18、父端收表路径核到最终输出，a03 核心、menu28、抽样、过门和训练预算不回退。交一份最终差异及唯一版本，勿把两支各自通过当作合并通过。[C08] 5–14 [C09] 359–380 [C10] 1–11 [C11] 32–66 [C12] 1–27
2. **核真实供给路径的数值等价。** 搭建方对外审意见的处置只覆盖 K6 合成目标。读前用代码确认 T1 的 provider 如何生成数组及其类型、步幅、内存顺序与对齐。用同构合成数组对照原逐行式和批量式，覆盖正常布局、混合步幅、并列、首选及六路。无法保证快路径等价的输入走原式，核差异后合送。不得先开真实数据试探。[C06] 6–9 [C13] 7–19 [C14] 91–94、124–145
3. **把正控覆盖对到正式首读。** 列出实际共用和 T1 独有的调用。核 107 组覆盖、植入恢复、打乱、故障检出、独算、逐颗与联合分支、真实退出及峰值。明确精简路径对 G_direct、P_del、G_rank 等未覆盖的部分。对照合同第 76 行，仅用已有证据和获准合成输入补必要差异。实质缺口未解时明确列出，不能凭 full107 决定放行。K6 的合成 E9 不替代 T1 的真值安慰剂。[C07] 39、76、101 [C15] 92–146 [C16] 35–52、163–165 [C17] 143–160、289–307

**一次合送 T1。** 沿用已验统一 B，不重制或重转。提前备齐 E8、三颗来源、私表用途与次数、唯一入口、正控对应证据、时长资源、退出和失败处置。只待实际终态的字段标待填。正式读取另批，a03 的私表许可不顺延。获准后在 241 逐颗按合同同次完成应读各项、独算及收货，无须等噪声或曲线。先报过门颗、共同支持、八列双基线、原配对区间和判读，负值、未定和缺格如实保留。[C06] 5–9 [C07] 76、101–106 [C35] 53 [N01]

**补充分解随原流做。** 以正值代表改善，逐窗 D＝W2＝W1−W4，A 取真实出手标志并逐窗核合法动作索引。按全体原权重算 D_A＝ΣwAD、T_off＝Σw(1−A)|D|，保留正负部、事后二选一对照及原表。D_A 是出手窗口对总体的有符号贡献，T_off 是未出手部分的绝对差贡献，都不按子集重新归一，也不据此作择时与选对象的因果归因。核出手与未出手有符号和还原 W2，|W2−D_A|≤T_off。合成覆盖负值、全弃权、有菜单未出手及缺标志。补表单独失败时保主表、缺项留空，绝不为补表再读。[C95] 6–14、67–98 [C11] 40–66 [C12] 1–27

## 二　MTR WOMD 分三路走，139 先保全

**139 原端立即保住 07。** F 生产和原回读均退出 0。C 的 5,858 个窗文件和同数诊断已落盘，生产退出 1，缺末端环境、原回读与联合验收。保留原 HOLD、原退出、文件、索引、诊断、程序及环境证据。禁止清理、覆盖、续写、重发或把计数当成验收。08 尚未见启动。[C21] 24–30 [C22] 14–27、31–62 [C23] 11–33

1. **同意本号优先补验，绝不直接认收。** F 起止和 C 起始记录一致。C 起始的 336 条映射中，335 条现存摘要匹配，唯一变化是 `libnss_sss.so.2` [N02]，有系统升级旁证。原异常只证明末检发现带 `(deleted)` 的映射，未打印路径。不能证明就是该库、从启动一直映射旧版，或排除了数值影响。该库用途只能支持查因优先级。永久保留 C 末态未知，不用事后环境冒充。[C24] 31–38 [C25] 27–41 [C26] 23–27 [C27] 15–47 [C73] 16–21
2. 原端先用已有凭据和原许可尚可用的无标签核验，独立目录收证。核每臂 5,858 窗、3,150,786 动作的身份、顺序、完整性，核原 C 回读可否独立执行，按原式复算 F/C 和超线并集。限本号将缺证、替代证据、尚需的读取范围和可否接 08 合成一次例外申请。超出原令的访问、补发或承认不完整终态均须先获准。在例外决定前不解除 HOLD，不生成伪终态。若确实不能采信，先核仅重做 C 能否匹配旧 F，再报最小重算范围，不默认重算两臂。[C28] 131–139、176–183 [C29] 2–3 [C30] 11–25
3. 07 取得有效验收、排除共性风险后，按真实挑战值、science07 和有依据的共性判断生成 facts06、common，明确由谁签发，原端按已批条件自主接 08。不得预填通过。06 的独立问题不自动否决 08，也不得忽略共性风险。[C96] 1–24 [C29] 2–3

**241 训练原端立即恢复 MT-CL1308-a02。** 复用 #9537 已验的 407 项输入和 36,854 条起源名单，勿重做 CPU 起源。逐颗核当前映射、解释器、依赖实载、隔离、朝向、权重、容量和优先凭据，07 使用正式 a0008。按上文共卡安排，原条件齐即逐颗预测、独立配对、验校正表，不等 139 或 K6 全部结束。先回首颗实际进度和三颗排程，未启动就报第一项实际缺口。只交许可内的行政汇总。[C32] 14–16 [C97] 7–19 [C98] 14–20 [C112] 9–16 [C35] 54

**主读原端同步准备。** 06 的 64 同号超线与首选、六路换序、换集合分开查，比较批位置、断点及概率间隙。沿各颗获准的 F 无标签流给出 `S0_replaceable_outside`、`outside_unique_max` 及分母。非零先核 N4，不能删窗或改首选。保护 F 正式结果，C 只按 F 固定选择作敏感性对照，不重拟合。用合成流核从 summarize_one 到 collect 的提交、独算和 C 故障后仍能保住 F。未解的数值问题只挡受影响的科学读取。[C35] 49–53 [C33] 15–29 [C34] 16–25 [C77] 53–57

## 三　AutoBot 留出结束摆放核查，直接推进 Q6

**a05 结项，不重开 H、联合汇总或逐颗件。** 144 格复算吻合。H→U 同真值点值变动上界，k＝5 时三颗均值对 N6 为 0.01414 mm [C82]，约占 Δ 的 0.44% [C84]，对 S 为 0.01418 mm [C83]。单颗最大在 08、k＝5、对 S，为 0.02197 mm [C90]，约为 Δ 的 0.69% [C91]，仅作量级参照。H→O、H→Fo 对比上界为 0，不能由此推出所有预测逐位一致。其余上界不能当作实测差、区间或判读保证。披露同一会话代办受理、执行和对账，例外不延续至 Q6。[C36] 5–16 [C03] 5–14 [C39] 12–14 [C41] 35–51 [C104]

1. **今天把 Q6 推到可以提交一次性评估申请。** 用已有桌面登记和操作票，落实原留出端、CL253、外置计次与收货人。核原 N6、S 和 prelabel 的 S_k 封存身份及 4,817 窗顺序、共同支持、权重，不用 U 替换历史来源。把已有计次修正、同次分解和选定的披露分支合进一个实际入口。用合成正反例核计次失败不读、24 项任一不符不出多对象结果、主表先封、可选项失败仍保主表。探索性分组按 A 优先、C 兜底，拖慢主表则在正式访问前定 OFF。[C47] 27–35[C45] 112–139 [C99] 99–111、279–330 [C100] 1–15 [C107] 42
2. **仅一次追加评估，获批才开。** 在首次内容访问前完成外置登记，包括构造读取器时可能发生的读取。目录、文件各自预签计次，未知即停，不自动回读或重试。同次在主表封妥、供体核对后用已有内存补正负部、事后对照、D_A 与 T_off，缺项说明原因。不要为补充量重开。[C50] 12–17 [C99] 99–111、308–343 [C100] 1–15 [C101] 57
3. k＝2、3、5 同时报告 S_k−N6 与 S_k−S 的逐窗配对点值、日带和双向聚类带。前者照原判，同一 k 双甲才阳性，六个可用上端均严格低于 Δ 才阴性，其余未定。**要写多换对象相对单换有额外价值，必须直接看后者**，它只作描述，不触发或否决扩模型。反例是主量点值恰等于 Δ 时，按历史 S−N6 约 +3.794 mm [C85]，增量仍约 -0.609 mm [C86]。[C46] 6–9 [C47] 7–15 [C48] 12–23 [C03] 14

## 四　NDPNet 修正四处解释，收完现有结果即可

请用同一份回报明确取代交接中的对应判断，保留旧稿与失败记录。243 主机钟 11:29:57 已记录四遍结束、作业退出 0。按原十窗方案直接收联合比较，勿重跑。逐窗核 F1、F2 与 Z1、Z2 四组交叉配对、首选、前 30 帧坐标和六个分数。60 帧诊断另列。各遍退出成功不能代替四组一致性结论，只覆盖已测窗口和配置。[C103] 3–12 [C114] 10–19 [C69] 7–15

- **精确并列与严格领先分开。** N1 08 的 12 行对应同窗原生 S0 精确并列。N2 06 的 10 行仅 2 行精确并列，另 8 行原首选严格领先 1 至 2 个固定单位，不能只归因于平分规则。[C51] 11–20、89 [C03] 24–35
- 固定单位是 2 的负 24 次方，随分值变化未必等于一个浮点末位。两分数可反向变化，不把经验档当安全线。[C53] 29–44 [C54] 76–99
- 分子、分母噪声即使均值为 0，也推不出比值偏移方向。固定正分子、正分母均值固定而有波动时，倒数的凸性可使期望上升。[C92] 53–60
- N2 06 九窗占逐窗最大替换轨迹距离总和约 99.46% [C87]，只说明距离集中。同菜单同真值下，H 是事后最佳合法替换相对原生的非负提升，d₀、dᵢ 是原生、替换首选轨迹前 30 帧的平均欧氏偏移。逐窗 |H′−H| ≤ d₀＋maxᵢ dᵢ，右侧在 5,858 窗的均值约 0.201 mm [C88]。它约束事后提升空间。迁移比还须处理来源赢家切换、目标兑现损益与分母，不能直接套用该界。[C03] 25、31–34 [C92] 52–60

原 V、噪声暂停及缺格保持。N2 的 07、08 仍缺测，不能以十窗复放代替历史环境。先不批百窗扩测、全量重建或正幅实验。无噪声主读按独立条件准备。[C60] 10–16 [C07] 101–106

## 五　收尾与汇报

- AutoBot WOMD、Wayformer WOMD 已完成的正式读数不重开。142 的 MTR nuPlan 08 a0002 与 139 的 WOMD 08 分开收。Wayformer nuPlan 仅沿原许可核实构建主机、设备绑定和第 13 项。替身演练不证明真实留出通过，不扩访问。[C62] 9–17、30–37 [C63] 23–39、46–59 [C92] 62–66
- 原权限内直接办。已有通过项仅检查变更及接口影响，工程问题在本组资源内解决。优先用服务器现有父进程自主接续和收货，本机断网不得造成重复签发。不要增设依赖本机唤醒的关键步骤。收尾只清理可确认无依赖且获准处理的本组临时件，保留原证据。[C94][N01]
- **有签发条件即单独提该线，正式结果一到先报，不等整轮。** 只有新增受限访问、科学口径变化、实质验收例外或确需新增授权时才找我。先说明哪一项卡住、依据、最小处置及后果。不要把普通工程问题变成多轮申请。
- 最终只交一份简短 Markdown 给我，不做 PDF，不自行转发。首行写新增正式结果，随后交 DenseTNT 首读准备与实收、139 保全和 08 状态、241 三颗校正、Q6 实际进展、243 科学更正。给关键路径、行号、摘要、实测时间和下一节点估计。未出数时写明最早能推进的步骤、具体负责端与未解条件。文档通过、机器开工和正式出数分开报。[N01]

## 附录　操作范围与证据索引

T5 为 `D:\Codex\2026-10-23\task-5`。沿用 CL635 核对纪律 v4 [C94] 和 v6 文档校验。正文所引编号沿用主线复核，附新核查。以下路径仅供查阅点名的程序、原令、已准汇总和行政凭据。协调端在新目录准备差异、合成核对和回报。原执行端沿用各自授权的任务目录、用途、次数和权限。本件不授予新增真值、标签、私表、逐窗件访问，不替代操作票。委派不得扩大范围，关键证据由协调端对照原件核实。[N01]

```access
READ | pc | T5\cl_mainline_handback_codex_20261220
READ | pc | T5\cl_mainline_review_handback_20261220
READ | pc | T5\cl1329_keyan11
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl_mainline_next_keyan11_k6_20261219
READ | pc | T5\cl1005_multi_object_autobot_dev
READ | pc | T5\cl1225_owner_q6_and_boundary
READ | pc | T5\cl1302_keyan10_preparation
READ | pc | T5\cl1301_keyan10_mainlines
READ | pc | T5\cl1235_q6_owner_record
READ | pc | T5\cl1298_ndp_v_scope
READ | pc | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219
READ | pc | T5\cl131_post_seed2_tools
READ | pc | T5\cl_mainline_supp_241_hp07a03_20261219
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl1308_keyan10
READ | pc | T5\cl1312_keyan10
READ | pc | T5\cl1321_keyan10
READ | pc | T5\cl1323_keyan10
READ | pc | T5\cl1329_keyan10
READ | pc | T5\cl_mainline_next_keyan10_return_20261220
WRITE | pc | T5\cl1330_keyan10
READ | 139 | /home/thsxw/MT139-CL1311-07-a01
READ | 139 | /var/tmp/MT139-CL1311-07-a01/formal
READ | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a02
READ | 241 | /home/thsxw/cl1284_mtr06_gpu0/EXIT.txt
READ | 241 | /home/thsxw/cl1286_mtr06_gpu0/EXIT.txt
```

```claims
C01 | sha | T5\cl_mainline_handback_codex_20261220\HANDBACK_TO_CODEX_MAINLINE_20261220.md | 354d7c25630bca2d3959b33cadbd25ec31c8616410e8a48a5da59d2edba901a9
C03 | sha | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 5424ebe38fda90cb16cdc7714e6f12b87cd1d9fa76ff355e703282fd3e24fee8
C06 | sha | T5\cl1329_keyan11\OWNER_RULING_K6_A03_20261219.txt | c0881f690d2e2fe5b96ec958ee51f45275b9268505e10339426a84782632a68a
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C08 | sha | T5\cl1329_keyan11\newnum\a03\t1_r1\T1_A03.txt | 34016080e59a53159c45d61621ee765f6a7d6b888e942bf43fc00d9b3ef836d6
C09 | sha | T5\cl1329_keyan11\newnum\a03\t1_r1\main.py | 44978cb4337e570997f69d50c4fc7d1264054f9bc8c85a84aeb101562d58e693
C10 | sha | T5\cl1329_keyan11\t1_29\out_01\LAYOUT29_CHECK.txt | 8eac9492ee36410f5c7b1cc6310819d64a86d558108820de92ee817ae2be7bd0
C11 | sha | T5\cl1329_keyan11\da29\r2\cand\t1\tables29.py | 90c58528991b51d9b8f7d821ce297c0d9af9aa1718035abbd157a677e7bf0827
C12 | sha | T5\cl1329_keyan11\da29\r2\t1_receiver29.py | 4c64a8b16f2793af9dbf48840b85fbb2142c95d9ad32ef77f4928e4a8531ef6f
C13 | sha | T5\cl1329_keyan11\newnum\a03\xreview\DISPOSITION_K6_A03_01.txt | 7ff9d9bd46b7067b0d78a79f01baba31e4148c7efe6c249c1df5bca22363e8bb
C14 | sha | T5\cl1329_keyan11\newnum\a03\r2\numeric_a03\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 54ec7b5fbdca31d224443836ac086b1bfdcd02e346e5e5b43e977aa4aea63a77
C15 | sha | T5\cl1329_keyan11\newnum\a03\r2\numeric_a03\k6r3\capture19.py | fa7260915feb8f7fb2ba8f370c672ef21a3ef933b93b1e0d4c6c1ac404a5e6dc
C16 | sha | T5\cl1329_keyan11\newnum\a03\r2\numeric_a03\k6r3\series19.py | 2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f
C17 | sha | T5\cl1329_keyan11\newnum\a03\r2\numeric_a03\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C19 | sha | T5\cl1329_keyan11\newnum\a03\A02_SEGMENTS_01.txt | 5e83821eb5c9877c04eea500fdf95a3a7cbb77f7f5639e90907b2902d4f64803
C20 | sha | T5\cl1329_keyan11\k6sim\records\trainstep_118_02.out | a7ba51bb013d71a86ae6d437453798ef5175047b7b331aa7837aabe616ad1f0d
C21 | sha | T5\cl_mainline_review_handback_20261220\ADMIN_139.txt | ad04315858d742ece37c2f3d28db105b2c3bfdc21c4512adeba4ab169bfcc54e
C22 | sha | T5\cl_mainline_review_handback_20261220\HOLD_139.txt | 1c6c6ce71efa444943e2566fc1ff3f2f488de856a342450f264d374faddb43be
C23 | sha | T5\cl_mainline_review_handback_20261220\META_139.txt | f9a492e79183d3360a746c5062416d0866d19f14076083eca35459b87a970bc1
C24 | sha | T5\cl_mainline_review_handback_20261220\ENV139.txt | 1f8e04d2f5d6743f437cf98a7da19f2620118d81e7f6887976a7882e030bbd13
C25 | sha | T5\cl_mainline_review_handback_20261220\LIB139.txt | 1ec25579d5f4854d21a24cb0f67f1c9b84587f6efefd8b48015255f7ffe834be
C26 | sha | T5\cl_mainline_review_handback_20261220\LIBMATCH139.txt | ad2d70ce45805e0a9ad1a5050b4617a504920a66d54b2d61560d97952ac9fa0e
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\evidence.py | 120539a14db387ea96319dbef649fd975af1565b13d9a1d5cbd0d70f7bf8c44f
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\pair139.py | ca2f9dabad30ae15b24dbcf6fe9e8a77ae77ad8f058cde0fd952d0afc144e847
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\OWNER_139_CL1311.txt | 102b2e2d7b88b521983c347d86fdc05e9ffbadfca384f126f1b8b23b7448acae
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C32 | sha | T5\cl1329_keyan11\OWNER_RULING_20261219_1404.txt | 05b0528624e8a7f7c3ee4adc69c3defc65d3b77e0d0a302b2596af6a351f20c6
C33 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\main.py | a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\three.py | 3980904011fd071c1afdbbff5d710a01f958a276ccc037749bb7e0817b1a481a
C35 | sha | T5\cl_mainline_next_keyan11_k6_20261219\NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md | a37a19c0a767d20ebefab6e5ebf34862bab4ac6448df31c419393342886562ea
C36 | sha | T5\cl1329_keyan11\hp07\a05\BOUNDS_HP07_A05_20261220.md | 9310531b133a128c210310bdaad50faa32a896d65c3417ebb7bbe44b40741b07
C39 | sha | T5\cl1329_keyan11\OWNER_RULING_HP07_A05_20261219.txt | 0b4e0e47b8ce3954847cb97e57fbfb92e7c5b9c9f8ff861f400090dc8c91f27c
C41 | sha | T5\cl1329_keyan11\hp07\view_a05_r3\guest\cl1306_keyan10\auto\core\bounds.py | a35e8f4040eea376da33bd30395ca3ca4bbd523c546e5feea96b49ce9103b9d6
C45 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\ho_label.py | e93511be76e366ec5eb2fa378c98dab4aee6dfeebe1380ee1e1327fa4066747c
C46 | sha | T5\cl1225_owner_q6_and_boundary\OWNER_CL1225_Q6_DESIGN.txt | b5c56d16be87a1c5fbfb9d507a7acf02615dbeead66c4c5cb5f0205c6bdb40e5
C47 | sha | T5\cl1302_keyan10_preparation\OWNER_CL1302.txt | cfeb307b6447c2a39d04cbacc21898a1f5f1bac69bf9de6510eba3c14348153e
C48 | sha | T5\cl1301_keyan10_mainlines\autobot\DRAFT_CL1301_TWO_BANDS_r2.md | 2e676bb804fd04ac9be4672bdca1a471768f4cf8b9f9c41d947f21656dd1959f
C50 | sha | T5\cl1235_q6_owner_record\RECORD_CL1235_Q6_COUNTS_A_r2.md | 33f18c3e8654f7b5a54235260231144cc992604612c8b4bc6f69c8de095e49e7
C51 | sha | T5\cl1329_keyan11\TABLES243_SECTION_KEYAN11_20261220.md | d5ce83147ba550af61c7695e8c31edea9ae01b59f3a7e02cf46356155957d275
C53 | sha | T5\cl1329_keyan11\ndp243\fourwin\tables4.py | 62d48fc6861fd0e7bec32a0c4f35f31fefeda9e9761ad12456d9dc1ecb33aa78
C54 | sha | T5\cl1329_keyan11\ndp243\tables2\tables5.py | 0fe20486e82d639f422a07a7f41e7403c59c77f70297b6919c39a816b07cf6b3
C60 | sha | T5\cl1298_ndp_v_scope\DECISION_CL1298_NDP.md | 2bf0634de1a56b0e9b34207205038cd1fc5752441f86bdf2479c35b72bab5012
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr08_gpu1_restart_20261219\records\READ_after_arm_02.txt | 501a0d455e4737fbddee39ad2781d55e9e906e15b1fb9a42d6f02b6eaf9d5b4b
C63 | sha | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\APPROVAL_WF_NUPLAN_PDIFF_CUDA_REHEARSAL_20261219.md | e4c82227e6d73d0d56110c632431a171a8162e089cbab0a7e7ddae2fd1fdd63b
C69 | sha | T5\cl1329_keyan11\ndp243\tables2\ACCEPTANCE_PLAN_TEN243_20261220.md | 4624aed246768acc22f8d0a28ba252f8d01b095e0f2c82441454b435fad7e7b0
C73 | sha | T5\cl_mainline_review_handback_20261220\LIBSCOPE139.txt | ad1419b43bd3b84f137e34694a2abf6129dfb0aab53f2d8bb2ffbb3e528960c4
C75 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10054_10.4.42.241\stdout.txt | c84e4594841849310d956b2e83dbe8283a750dc93d7933b8be8ddaf65ea2701e
C77 | sha | T5\cl1329_keyan11\REPORT_SUPP03_K6_107_MTR_SEAM_KEYAN11_20261219.md | 080945591fafa451076285b967d41a896a06d37528d6c27a1218b86b339b2c33
C78 | sha | T5\cl_mainline_supp_241_hp07a03_20261219\SUPP_KEYAN11_241_DENSE_MTR_20261219_r2.md | d318e7b4bb199411e2fdd15b39b1bf84453f92fe2f20d52a0fff66cf3cfcb3b1
C81 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 18 |  G (\S+) choice | 1225.92 | point | single
C82 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 6 | (\S+)$ | 0.01414 | exact | pooled
C83 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 7 | (\S+)$ | 0.01418 | exact | pooled
C84 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 13 | delta (\S+)$ | 0.44% | point | pooled
C85 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 14 | historical W2 (\S+)  | +3.794 | point | pooled
C86 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 14 | main=delta (\S+)$ | -0.609 | point | pooled
C87 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 33 | percent (\S+)$ | 99.46% | point | single
C88 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 25 | bound (\S+) windows | 0.201 | point | single
C90 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 12 | (\S+)$ | 0.02197 | exact | single
C91 | value | T5\cl_mainline_next_keyan10_return_20261220\HP07_RATIO.txt | 1 | pct (\S+)$ | 0.69% | point | single
C92 | sha | T5\cl_mainline_review_handback_20261220\REVIEW_MAINLINE_20261220.md | 6ef53e7155458f7a83d5388dc36459b58cf6288b5c9b8448cdd340aeade068b1
C93 | sha | T5\cl_mainline_review_handback_20261220\CLAIMS_REVIEW_MAINLINE_20261220_3.txt | cf95cfc1fea5e3710aa5a90d2fc0dfc3259c64bb65bccc9b5af55cc43f396107
C94 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C95 | sha | T5\cl1329_keyan11\da29\r2\executed29.py | c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278
C96 | sha | T5\cl1329_keyan11\mt139\docs139_r2.py | 8ceeebf3385a4d5483fdfb3e6061ec711c71da1645bf7ff340b95db4101761f7
C97 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\REPORT_MT_A02_CLOSED.md | b4a277056f903b863abeefd70944d1cb41376e1316383743b65c3cb7ad950e2e
C98 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C99 | sha | T5\cl1312_keyan10\q6\ho_label.py | e59e0f3b71da56c2e79f9817cc045756817312d0a6db92d2c9e2382ca93da776
C100 | sha | T5\cl1321_keyan10\candidate\q6\Q6_21.diff | df8c42b094270d905dfb2630e1ad819c2682be5ac6862b2952d3737e705a2528
C101 | sha | T5\cl1323_keyan10\SUMMARY_CL1323_r2.md | 18922f5593cc755bd06f9783217821ce6251bc2a919ed590a7cd68afad7d56e8
C102 | sha | T5\cl1329_keyan10\HP07_A04_FAILED_HANDBACK29.md | b3ff53f3af27b24166812ebafb216ca5c2410538208f50e258fb705a18d4c614
C103 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10081_10.4.42.243\stdout.txt | fd3bd783be882acf8b3d609ce4f403210a8ce7a620bb1bbca00e50ebd2b3f20e
C104 | sha | T5\cl_mainline_next_keyan10_return_20261220\HP07_RATIO.txt | f5b0f3f4c78ee470f94c2f4e21b634264f263d03231049833df6a1a80276b935
C105 | sha | T5\cl_mainline_next_keyan10_return_20261220\STATUS_241.txt | e15adf779bc1594ef48d7a0d4b54ff9e8b5058c4c9a9a1179c57035d65f84419
C106 | sha | T5\cl_mainline_next_keyan10_return_20261220\MT241.txt | 69a8c99893f5c4ab3d90de8864f75b74e1f2357161265c2ec6bd2a9a7d716773
C107 | sha | T5\cl1301_keyan10_mainlines\autobot\REVIEW_CL1301_AUTOBOT_r2.md | 207b4017c75934954bfba5d3b1ae229144a69cdf778dacb2efb5e934e670498d
C108 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\site241.py | ffa37c4571db526afaa6da2f0fa744ab35014c60a740c590fc45c11467b971a6
C109 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\controller.py | 649b14cdefd904321987ea7c589e571ba6782435fb5534104c323c7bbfc35195
C110 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\parent.py | b4c376c5d1b5c4ed56a32078f307fdd111eca9d4290c5ac9c05918d15f3103fe
C111 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\site139.py | 63511c25f031363ba6bb3619e8465b4b9a2688982680198697808e316c052afd
C112 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\HANDOFF_DEP241.md | 5ce0ab2c3f9383e691d33fd92d76f15eb4877b6ef2c5edf9d407b29ad49824c3
C113 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10083_10.4.42.241\stdout.txt | d3a97ec65b2ed06b1e54f181b73af6cd6fb8051eea028fc3607f4cad31fe9931
C114 | sha | T5\cl_mainline_next_keyan10_return_20261220\TEN243.txt | 2b8deb4c8d66c85192c843afb8dc9db0a91d3acfb5a08ea8fa18291653e795d4
N02 | nonvalue | .2 | 共享库文件名的版本后缀，见 C25 第 30 行
N01 | nocode | 按本轮用户要求落实的协调分工、调度决策、执行条件及时间推断，非新增实验结果
```
