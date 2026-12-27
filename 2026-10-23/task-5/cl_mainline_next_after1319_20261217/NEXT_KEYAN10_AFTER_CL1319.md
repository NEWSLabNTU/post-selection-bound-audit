# 给科研（10）｜CL1319 后的主线指令与五模型收益分解裁定
Tier 2 - 错过交接会拖慢主线，事后改口径会削弱证据。按原授权衔接，新增统计与主结果分开验收。
Action: none

科研（10），我同意[主线总表的独立复核](D:/Codex/2026-10-23/task-5/cl_mainline_review_1319_20261217/REVIEW_CL1319_r2.md)。**下一轮优先拿到第二、第三个模型的正式论文数字，同时让 AutoBot 多对象留出进入真实核验。** DenseTNT、Wayformer、MTR 谁先满足原条件就先送读，获准即办，结果先报。下文时间均为台北时间，收到指令时先接最新真实进度，已完成的步骤不要重做。[C01] 15–22、64，[C03] 69–80

**我同意将正负部收益分解和逐窗事后对照纳入五个模型、八个模型与数据集组合的分析设计。** 第 2 节就是共用定义。请一次登记，随各线已有冻结、首读或补充分析材料引用，别再把同一科学问题逐模型送我表决。已有执行许可继续有效。本次新增的是分析设计与准备范围，实际受限操作仍按原授权办理。新增统计不得成为正式出数的前置条件。[C03] 32–59、82–84，[C05] 67–74

## 1　收到后分头推进，先保住交接

| 原端 | 立即做 | 本轮应取得的证据 |
|---|---|---|
| DenseTNT · 118、241 | 收完 B1，核 B2，接 B3 实际转运、B4 无标签重绑。并行准备 B5 和正控实跑条件 | 三颗真实退出、逐颗到达及独立回读、B4 结果。满足条件就用已批的一次 B5，通过即送切源。[C01] 26–36、64，[C07] 19–31、49 |
| Wayformer WOMD · 241 | 放卡前完成首读剩余现场核对及新增统计的最小适配。沿用已验的 WF9、人工正控、制表、私表交接与封写回执 | WF-O 收齐即合送最终代码冻结和正式首读，两项分开生效。交卡不等签字，获准后立即在 CPU 端读取。[C01] 16、52–56，[C13] 2–7、21–34，[C42] 19–27 |
| AutoBot 留出 · 原保管端、CL253、241 | 同时落实 HP07 连续时段、有效配额、排写隔离、实际峰值和交接。Q6 直接准备同次补算 | 逐件预记、历史 H 核验与三颗 CPU 结果，条件满足即接 GPU 全菜单配对。未启动时只报具体缺项、解决人和下一时点。[C14] 9–25、39，[C01] 54–58 |
| MTR WOMD · 241、139 | 06 续跑并准备全窗验收。139 的 07 验收并排除共性问题后立即接 08，不等 06 完算 | 以实际动作吞吐、原回读、精度及构建凭据更新收齐和交卡时间。保持 07、08 原顺序，训练校正 a02 沿原安排。[C01] 18、56，[C15] 8–12，[C16] 8–14 |

### DenseTNT 先把数据真正送到

- **不要错过 12/18 早上的交接。** 12/17 21:37 的 07 为 1,133/5,858 窗，08 当时尚未启动。08 收齐的两种估算为 08:09、08:24。08:09 是一次本机检查，B1 只会自动接 08。若检查时未收齐，沿原交接等实际退出，或按剩余工作量顺延一次。核齐 B1 九项退出和外层、B2 a02 三颗独算与同源、两端身份、容量和有效期，立刻启动 B3。不要等下一轮汇报或 241 放卡。[C08] 6–14、26–41，[C09] 1–5，[C01] 15、30–32
- B3 沿用私人 Lab Drive 和服务器自主传输，按 06、07、08 逐颗一次。118 保留原生 60 帧，241 隔离接收前 30 帧并独立回读。三颗完整签收后做 B4。历史两段共 14,291 秒，若按上述时间接上，预计 12/18 12:08–12:22 传完，另计验收。**私表 C 单走已定的 PC 内存密文中转**，不混入 B3，不重试跨 VPN 直连或公开互验。[C05] 18–23，[C10] 1–5，[C01] 26–36
- **四格交叉评分已经接通，下一步要实测。** 沿用 K6 r3，固定两次拟合各自的输出，换目标核 g00、g01、g10、g11。保留同抽衰减、过门集合、独算及故障覆盖。19 个零档的极差只筛查残余，M 只描述。B5 不等最终 K6，切源仍另批。把切源、E9 对应私表、首个零档计时和非零档前的预算决定一起送我，分项生效。提前确定计时后谁接续，允许复用的首组计入最多 107 组，不能为计时重开。最终 K6 实测通过才可按另批 T1 首读。未计时前不承诺正式出数日期。[C07] 19–49，[C11] 74–105、107–156，[C12] 54–85，[C01] 40–48

### 241 接卡只按现场条件决定

12/17 回执显示 MTR 06 C 连续提交 4,147 窗。按累计速度和两小时收尾，12/19 10:56 是一种交卡情景。须确认实际回读、退出、32 窗和全窗验收、空卡与连续时段。不要拿估时预记。[C01] 18、56，[C05] 50–61

1. 两项均就绪且 Wayformer 只差 O、其收货凭据和签署，**WF-O 先**。约 11 分钟只计净前向，另计装载、回读与退出。收货后立即交 HP07。若 HP07 就绪而 Wayformer 另有实质阻塞，**HP07 先**。仅 O 就绪时，完整时段放得下且不会耽误 HP07 才插入。均未就绪时继续 CPU 工作。[C05] 55–65，[C01] 16、56
2. HP07 同次核三颗 H 的 56 项布局、17 键和 23 项投影，CPU 全过再逐颗交权重。原摆放 O 和统一摆放 U 各 9,446,433 行，重选最多再加 36,729 行。分报 H→O、O→U、H→U，区分固定选择、首选切换、出手和组合重选，独算 k＝2、3、5 两项收益的点值偏移上界。若按累计情景 O 先行，中速推至 12/20 17:30–17:36，慢速至 12/21 20:00，另计 H、装载与验收。**HP07 无标签，不能代替 Q6 的真实收益、双带或本次分解。** [C01] 17、54–58，[C05] 62–65
3. 只错开有冲突的内存高峰。按本批快照，HP、WF 单颗及已知组合开销后约有 36.448 GB 可覆盖其他开销。若 K6 三颗匿名缓存同时全驻留，再占 29.060 GB，仅剩约 7.388 GB 给未计部分。B3 接收盘约 29.03 GB 不重复当作内存扣减。原端按实际驻留和峰值排程，资源足够就并行。[C14] 17–39，[C35] 14，[C03] 79

## 2　五模型共用的科学裁定

**要回答两个问题。** 换对象策略 S 相对不换对象的一次前向修正 N6，究竟多取得了多少改善、少承受了多少损失？即使允许 N6 事后逐窗避开全部有害修正，S 还能不能领先？这两问都保留相反结果。AutoBot 属于看过结果后提出的分析。其余模型在看到本模型正式读数前写定，记录实际时点和已知信息，不追认成最初登记的假设。[C03] 7–30，[C25] 197

**统一按单次替换 S(F0) 计算。** L 为三秒首选轨迹 ADE，单位 mm，降低为正。共同的校准参照 C 在 WOMD 取原外折 C-eval，在 nuPlan 留出取冻结 C-med。保留各臂原有选择、步长、门和弃权。训练校准、原生预测及多对象组合继续分列。[C17] 56–58，[C25] 70–73，[C39] 29–34、58–64

| 同颗、同窗、同折或同一冻结拟合、同支持 | 定义 |
|---|---|
| 原三项收益 | X = L(C) − L(S)，Y = L(C) − L(N6)，D = X − Y = L(N6) − L(S)。WOMD 上依次为 W1、W4、W2。[C18] 429–434 |
| 逐窗正负部 | t⁺ = max(t,0)，t⁻ = max(−t,0)。多改善 a = X⁺ − Y⁺，少损失 b = Y⁻ − X⁻，逐窗 D = a + b。[C03] 13–22 |
| **每颗只新增四个基础汇总** | h_S = E[X⁻]，h_N = E[Y⁻]，p = E[a⁺]，q = E[b⁺]。四者皆为全体贡献。p、q 记录 S 胜出时两类毛收益。[C03] 17–22 |
| 正文随原 W2 旁列 | 净少损失 E[b] = h_N − h_S。净多改善 E[a] = E[D] − E[b]。两项保留正负号。补表由 p−E[a]、q−E[b] 报两类反向代价。[C03] 19–22 |
| **更强的事后对照** | 每颗每窗给 N6 一次完美退回校准的机会，取 min(L(C),L(N6))。S 对它的优势 R = E[min(L(C),L(N6)) − L(S)] = E[D] − h_N = E[a] − h_S。由原量与四个汇总直接导出。[C03] 24–30 |

**先逐颗逐窗拆，再聚合。** E 按登记全集，保留弃权和空菜单，不按胜出窗另归一。WOMD 按原过门和合并规则，同场景合颗、场景等权。nuPlan 依录制内窗、车日内录制、车日三级等权，再依原规则合系统。禁止先平均再取正负部，禁止先合颗再逐窗挑较好臂。保留负值、未定、零和缺格。[C17] 62，[C40] 22–25，[C35] 16–19

**判读按未舍入值。** R>0 表示在这些样本上，即使 N6 每次有害出手都退回校准，平均仍追不上 S。R=0 表示追平，R<0 表示事后二选一领先。后两种情况都不能推出 S 只靠避错。E[a]>0 与 R≤0 可以同时出现。该对照依赖事后信息，只覆盖这两臂，不能外推到所有一次前向方法，也不能单独证明对象身份的因果贡献。[C03] 24–30

**验算从简。** 用同一批已有向量核 D=a+b、p+q=E[D⁺] 和 R 的直接式与差值式。先报描述点值，保留原 W1–W4、双基线、原带、Δ、双带判读与扩模型规则。新增量不套原阳性判据，不拼区间端点，不据此宣称总体显著。若新增量单独缺证，只留相应缺格。若发现原主量、身份或支持错误，按原规则停受影响项。[C03] 28–30、59–67，[C05] 71–73，[C35] 16–19

## 3　按已有流程接入，不为补表重开实验

- **AutoBot nuPlan 留出优先同次补算。** 不重开原 7b。把上述单次替换总体描述写入原多对象追加评估的用途、声明、日志和允许汇总。用原三颗同次在内存中的 C-med、N6、S 逐窗误差，先过 24 项重现，依原顺序保全主结果、Q6 留存与 MAIN_SEAL，再在已有描述阶段汇总。与分组展示开关分离，不新增窗口文件或回读。旧分组 E 的符号与收益相反，直接从三臂误差算。目录与文件各自预签计次，未知即停，不自动回开。[C20] 134–153、304–350，[C21] 10–28、78–83、109–122，[C19] 12–19，[C44] 17、31
- **AutoBot WOMD 优先只用旧表。** 先依据原端目录清单和历史凭据核三颗 `ARM_GAINS.csv` 是否仍完整可用。S_F0_total_mm、N6_F0_total_mm 各减 C_eval_minus_S0_mm 就是 X、Y。已有权限确实覆盖则由原端在 241 汇总一次，否则在最近一次送审中只补这一行用途。只出合规汇总，不复跑 CL989、不读原真值、不重开多对象结项。[C22] 32–47，[C23] 19–24、30–32，[C24] 6–8
- **AutoBot 解释边界。** 留出 +7.076 mm 是固定 S 出手窗口后对合法替换等概率平均的优势。+3.794 mm 才是 S 对 N6 的净增量。前者不能代入 R。已知出手和弃权窗分别贡献 +3.465 和 +0.329 mm，二者也不能代替 a、b。若同次补算会拖慢 Q6，先出主结果，今后只在原文件确已合规留存、权重可复原且另获准时做一次原域汇总。当前不追加第三次标签连接。[C36] 5–9，[C37] 25–28，[C38] 10–13，[C19] 16–19
- **Wayformer WOMD** 以已签 v0.6 及 CL1318 布局为基准，新增描述附入甲、乙，保留原版本和所需时间戳。用 F0-36 过门颗的 W1、W4、W2 向量，跨颗平均前算，核心八行和独算不动。资格普查、九窗、CV 门、私表、原生 ADE/FDE 描述与支持照原定，零颗、一颗、合并按原规则。只复核改动和受影响调用。[C26] 7–11，[C25] 164–166，[C43] 78–83，[C28] 56–90，[C29] 19–31、52–77，[C27] 106–125，[C42] 21–27
- **DenseTNT、NDPNet WOMD** 只取 T1 的 F0-29 原场景行，合颗前算。若改共用程序会影响 K6 绑定，保留正控和主入口，在同批权限内明确一次原域受限标量后处理。不要从最终八列反推，不给噪声和曲线增项。NDPNet 不绕过原账准入或 V。[C30] 194–205、260–309、351–374，[C31] 65–85，[C32] 56–109，[C11] 111–118，[C17] 101–106
- **MTR WOMD** 按有效主路径拆。正式 F 在前，证书 C 沿用正式选择和支持，证书和校准参照不可混用。**Wayformer、MTR 的 nuPlan 留出**随各自首读前的原有材料写入，仅在各自获准的唯一连接内计算。当前训练、归档和前向不等这项补充。[C33] 122、266–269、307–325，[C34] 148、160–162、331，[C03] 55–57

## 4　审批、资源与回报

- **普通工程问题在本组已有资源和权限内直接解决。** 先用原端已经跑通的方法。热输入优先同机 NVMe，空间够用即停迁。确需腾盘只处理本组允许迁移、无在用或原位依赖的冷件，核副本与恢复路径。不动他人的数据或进程，不找实验室协调，不重建独立服务，不新增例行看守。[C05] 18–23、69–71，[C07] 47–55
- 已批的条件满足即接。需要我决定时合并提交**尚缺的具体权限**，各项分开生效。涉及真实冻结冲突只列原条款、最小变更、影响和建议。同一事项不反复交草稿。一次性操作状态不明时保留原号和证据，不自行重试，只停受影响环节。[C01] 64，[C05] 71–75，[C19] 16–19
- 142 的 MTR nuPlan 07 自然完训，08 不恢复。Wayformer nuPlan 三令继续暂停，保留首次成功锁号。243 的 NDPNet 原队列继续，噪声暂停，无噪声主读独立准备。133 保持数值环境要求。辅助实验只占主线用不上的资源。[C01] 19–22，[C05] 69–71
- **有正式数字就先报，不为齐表等待。** 每个组合回答事后选择空间、同信息修正和实际换对象增量。保留双基线八项 B、W3、B−W3、W4、B＋W4、W2、W1、B＋W1，按原规则列逐颗、合格合并、配对带和 Δ。正负部和 R 列为补充描述。若暂缺就标明原因。大位移和大收益分开，别把 AutoBot 的结果推广为五模型结论。[C01] 7–9、60，[C03] 24–30，[C05] 73–75
- 完整交付直接给我，由我转给主线总表。开头写新增正式数字和能支持的结论，随后一张表列每线实际完成、原始凭据、具体阻塞、下一位接手人、地点与预计时间及依据。区分静态接通、实跑、验收、正式读数。新增分析只需在同表标注接入位置或缺项，没查到就说明查过哪里。工程细节留原记录。[C01] 7、64，[C05] 71–75

**依据与版本。** 以 [CL1319 有效总报](D:/Codex/2026-10-23/task-5/cl1319_keyan10/SUMMARY_CL1319_r2.md)及[相邻回执](D:/Codex/2026-10-23/task-5/cl1319_keyan10/CLAIMS_SUMMARY_CL1319_r2.txt)、[前轮指令](D:/Codex/2026-10-23/task-5/cl_mainline_next_after1318_20261217/NEXT_KEYAN10_AFTER_CL1318_r2.md)和本轮独立复核为交接依据。沿用 CL635 核对纪律 v4 和本机 v6。下列 T5 指 D:/Codex/2026-10-23/task-5。[C01][C02][C03][C04][C05][C06][C45] 25，[C46] 9–58

---

```claims
C01 | sha | T5\cl1319_keyan10\SUMMARY_CL1319_r2.md | 57d6fef870834a42f92a4d1938c14c259e248b56c5631369ebd0714ecf4cf5e5
C02 | sha | T5\cl1319_keyan10\CLAIMS_SUMMARY_CL1319_r2.txt | 779191dce6506a3dba61c477469e36bf993c083841019232c79cc51ac71a1b91
C03 | sha | T5\cl_mainline_review_1319_20261217\REVIEW_CL1319_r2.md | d7912b2633640710b2455f00275ec53c43f1e6605adc06aaa0785c7897a110e5
C04 | sha | T5\cl_mainline_review_1319_20261217\CLAIMS_REVIEW_CL1319_r2.txt | 06f8bf7847d457189ef40154e648c7c2b264bcda0cfba5386454433c625d912d
C05 | sha | T5\cl_mainline_next_after1318_20261217\NEXT_KEYAN10_AFTER_CL1318_r2.md | 41e5ce7c9434d70adcc6ee22a649d54fe4c88f2f4a71aa194906a96a810a211e
C06 | sha | T5\cl_mainline_next_after1318_20261217\CLAIMS_NEXT_KEYAN10_AFTER_CL1318_r2.txt | a9fdf5e2baaf34cd9b7e2ce091643df4b8012cc0253aaa2ef671dafa549c5eba
C07 | sha | T5\cl1318_keyan10\OWNER_CL1318.txt | 07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1319_admin02 | 86d2075f8c1dc385b86a676b3e0e636f536b8f2f2256354ab89298f930e570ee
C09 | sha | T5\cl1319_keyan10\work\once19.txt | a1fc2c0c5a378494b73478d14da6ab2ce558983949f4baf75ec4815c5aabc65f
C10 | sha | T5\cl1319_keyan10\B3_PLAN.txt | 6be6c02de0f3e1036f3feb5e1c33168160f970cfb282dbb38a8788261e91c988
C11 | sha | T5\cl1319_keyan10\k6r3\series19.py | 3414480367a108bb27e4ff2c5111b0ac9a81e6e6c9fd1a5dde1409acb3334bdd
C12 | sha | T5\cl1319_keyan10\k6r3\fixed19.py | 9e3993808f289501776247d7820c321ec05bc0972ca74f13bfad7fbb22730553
C13 | sha | T5\cl1319_wf_main\RECEIPT_CL1319.json | d7e88a22f4b90a221cbc488e88d598b86ebb9813bea29caf82b99a4a9a8641d8
C14 | sha | T5\cl1319_hp_origin\STATUS_CL1319_r2.md | 7faad53ec7fa5144dd535605182ea1bb80d5ccf4acd8fe0b17d43a59bb9e9fc3
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1319_mt\records\interval.txt | ed3e68778319697a1de1df723ec98a076eb9dc556b233317ddd6cfaf4dd2a905
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9667_10.4.42.241\stdout.txt | a51161d2679564d134e48b1736daf11a0c54d4a964e6e954aab36a8bf46b9401
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C18 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C19 | sha | T5\cl1235_q6_owner_record\RECORD_CL1235_Q6_COUNTS_A_r2.md | 33f18c3e8654f7b5a54235260231144cc992604612c8b4bc6f69c8de095e49e7
C20 | sha | T5\cl1312_keyan10\q6\ho_label.py | e59e0f3b71da56c2e79f9817cc045756817312d0a6db92d2c9e2382ca93da776
C21 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\scene.py | 3495a47689bff88bd6cf1b39eac576aa1156d7cdb4ec39f0c376beb3db7ea38a
C22 | sha | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\post_read.py | 3dc9ca80e1e63decd5787132eb4d2a35f93c8fceffb9fcd50006f3ee0caa6bf7
C23 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\DISPATCH_CL989_WOMD_OPEN_READINGS.md | 90c8f309472f0f6b440f580fbfcbb6893ac91e40eefa2192d29be86d42d46399
C24 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\REPORT_CL989.md | bc7af27568c20dfe715a87a1c633373369dac90bfbbf04b51fe87c5a652d55a9
C25 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C26 | sha | T5\cl1311_keyan10\FREEZE_WF_CL1311.md | 1cb79c731bb68b36619530ca02a5e4e39025860b212bb6a5833ad3fa23a26fbb
C27 | sha | T5\cl1316_keyan10\wf\output.py | c872efe1f891842742a557fccac8f83fe975c91adbf977297f0471d0d0f2d500
C28 | sha | T5\cl1316_keyan10\wf\reduced.py | 4c0192595bc654e195b670611cd6bb8060a400e8e12369feeeb6e9100ca1e6ab
C29 | sha | T5\cl1313_keyan10\wf\readers39\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C30 | sha | T5\cl1318_keyan10\dense\main_candidate_CL1318.py | ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c
C31 | sha | T5\cl1318_keyan10\dense\link18.py | aefb6181e1c5151fd5fe495da14941f4026e4e85802fad61d5dcae6641413522
C32 | sha | T5\cl1309_keyan10\k31\r2\paper1309.py | b5131c09da4522c27622458d7ff6a30297c2aaaca6f2e9625d1a5b725c65bcf2
C33 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C34 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C35 | sha | T5\cl_mainline_review_1319_20261217\CHECK_1319.txt | bb52f0f1ffd400534f5f286ec03d8d0fc90a228310b9faeba42e39f97c3e6450
C36 | sha | T5\cl_mainline_fable_followup_20261217\VERIFY_GAIN.txt | ed648a78c414fa8f116294733a50b04a38d59417e7cdd13614ce1420847e030c
C37 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C38 | sha | T5\cl1304_keyan10_execution\paper\CONTROL.tsv | 5181dc44cf5ffbecf8b90d9136bcf32cb191bf3f45fc5d1d2439319c08a5bba3
C39 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C40 | sha | T5\cl1303_keyan10_mainlines\paper\REPORT_TABLE_r2.md | 9400e27c6d3454297ab72aabe7cd183ac561609d4fe06f581de8039891437422
C42 | sha | T5\cl1315_keyan10\REQUEST_WF_CL1315_r2.md | 257401b2a6a4c477f7d6653f986a06ec34686d1eac9d9071d3020970c2f78684
C43 | sha | T5\cl1318_wf_main\LAYOUT.tsv | 841150c31cfe20a06413b4f1ce2f878332baf3c2fb348e5f394aad2df8df4119
C44 | sha | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 13136af33eab9c2005087f5bbcc08b74c91e3bbf7e434b8988e1efd581b828b7
C45 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C46 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
