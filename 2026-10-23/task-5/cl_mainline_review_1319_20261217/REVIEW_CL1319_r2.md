# CL1319 独立复核｜换对象多改善了多少，又少损失了多少？
Tier 2 - 若把事后诊断写成原登记终点，或为它重开一次性读取，会影响结论。以下是补充建议，不签发运行。
Action: none

**值得加。现在确定算法，随原有首读或追加评估一起报，每颗只多交四个总体数。** AutoBot 留出优先同次算，AutoBot WOMD 优先用旧表算，未首读的模型在同一口径下前置约定。保留已冻结的终点、成败规则和访问次数。谁的正式读取先就绪谁先走，诊断不设为前提。若某模型只能靠重做主评估才可补出，先留缺。依据见第 2–4 节。[C105] 557–559、573–574，[C112] 12–19，[C117] 164–166

## 1　为什么值得

AutoBot 留出集有两个不同的问题。S 在自己出手的窗口相对全部合法替换等概率平均好 **7.076 mm**，说明固定出手窗口以后，选哪一个动作仍有差别。相对不换对象的 N6，S 的净优势是 **3.794 mm**，其中出手窗贡献 3.465，弃权窗贡献 0.329。后两数按全体权重计，不能当成两种收益来源。相同净差可由完全相反的窗口表现产生。[C103] 62–64、145–147，[C164] 10–13，[C163] 25–28，[C162] 5–9，[C107] 31–38

### 拆法和读法

令 L 是同一颗、同一窗、同一支持上的三秒首选 ADE，单位 mm。共同参照 C 在 WOMD 取外折 C-eval，在 nuPlan 留出取冻结 C-med。S 取单次替换 S(F0)，N6 取原修正，保留各自弃权。X=L(C)−L(S)，Y=L(C)−L(N6)，D=X−Y。WOMD 分别就是 W1、W4、W2。切勿代入原生 S0、训练校准 W3、组合臂或均匀动作对照。[C035] 56–58，[C103] 29–34、58–64，[C110] 22–25，[C117] 70–73

定义 t⁺=max(t,0)，t⁻=max(−t,0)。逐窗先算 a=X⁺−Y⁺ 和 b=Y⁻−X⁻，则 D=a+b。若 S 改善 2、N6 恶化 3，S 的优势 5 分成多改善 2 和少损失 3。若 S 恶化 1、N6 恶化 4，S 虽领先 3，却没有任何超过校准的改善。这里的损失只指 ADE 上升。[C107] 22–29，[C160] 88–118，[C161] 16–19

| 每颗新增的四个总体量 | 能回答什么 |
|---|---|
| h_S=E[X⁻]，h_N=E[Y⁻] | **净少损失** = h_N−h_S。**净多改善** = E[D]−(h_N−h_S)。仅这两个数就能拆净效应。[C107] 22–29 |
| p=E[a⁺]，q=E[b⁺] | S 胜出部分实际多改善 p、少损失 q。两类反向代价分别为 p−E[a]、q−E[b]。两策略的好坏可以互抵，净项允许为负。用 mm，不强行分成两个百分比。[C160] 88–118 |

E 始终按原全集权重，含不出手和空菜单，分母不改。逐颗逐窗先取正负部，再按原规则合并。WOMD 对合格颗在同场景等权、场景等权。nuPlan 依录制内窗、车日内录制、车日三级等权，再依原规则合系统。两颗某窗 (X,Y) 分别为 (2,1)、(−2,−1)，先合颗会把净多改善 +0.5 和净少损失 −0.5 一起抹掉。[C035] 62，[C103] 29–34，[C110] 22–23，[C122] 218–242，[C161] 18

### 不多取一个字段，就能核对一个更强的解释

**让 N6 事后在每个窗口都可以退回 C，只保留有效的修正。S 还能不能胜过这种理想选择？** 这个对照的误差是 min(L(C),L(N6))，故 S 对它的平均优势为 **E[D]−h_N = E[a]−h_S**。逐颗逐窗比较，连两臂选择都给了事后信息。它只约束 C 和 N6 二选一，不是所有一次前向方法的上界，也不是可部署策略。[C160] 88–117，[C161] 16–18

- 对 AutoBot 留出，分界就是未舍入的 **3.794163234… mm**。若 h_N 更小，即使把 N6 每次有害修正都退回校准，平均仍追不上 S。若相等或更大，这对照追平或超过 S，仍不能断言 S 靠识别 N6 的错误获益。原九格只推出 h_N 至少约 0.852，因此 S 对这个对照的优势**至多**约 2.942，符号未知。[C163] 26，[C162] 9–14，[C107] 48–58
- **两种判断要分开。** E[a]>0 足以说明样本中有净多改善，即使 S 还赢不了上面的理想对照。E[b]>0 说明 S 相对校准的损失总量更小。两者均无法孤立对象身份、步长、门和先验各自的因果贡献。两臂都好时及都坏时的证据均保留。[C035] 56–58，[C105] 429–438，[C107] 22–29
- 正文保留原 W2 和原带，旁列两项有符号的净分量，四项基础汇总及理想对照放补表。先做样本描述，不用旧区间端点相减，不套 Δ 或既定阳性判据。若要主张总体方向，再随同一数据流程对逐窗分量本身使用原配对场景重抽或留出双带。点估计不足以支持该主张。[C105] 400–405、434，[C103] 29–34，[C110] 22–23

## 2　AutoBot 可以补，优先走两个已有入口

### nuPlan 留出

1. **原 7b 不重开。** 冻结原文写「封存 → 唯一一次连接标签」。原端记录成功一笔、4,817 窗，原版仅存汇总。既有净值、组别或距离不唯一确定这两个负部均值。无标签 HP07 也不能补出真实误差。[C103] 298，[C120] 17、28–33，[C107] 31–38，[C099] 17
2. **最短路径是原多对象追加评估内顺算。** CL1312 的候选在 `registered_tables` 已生成 C-med、N6、S、S_k 的逐窗损失。三个系统原有 24 项重现先通过，再按原顺序保全主表、限定留存及 MAIN_SEAL。利用同次仍驻内存的 loss 在既有描述阶段做全集汇总。直接从三臂相减，独立于小格展示开关，不新建逐窗表，不重做前向，不回开 NPZ。原失败和不重读规则不变。[C121] 134–153、304–350，[C122] 212–242，[C111] 12–20
3. **实际需要补的是用途。** 现有口径限多对象和事后单次换入分组。CL1294 标明 “signed grouping only”。把「单次替换与 N6 相对 C-med 的正负部及二选一事后对照，仅总体描述」并入原追加评估的用途、读取器声明、日志、允许汇总和同次复核。保留一个父进程一次追加评估，目录、文件的原独占创建各自预签计次，结果不明即停。不能以总说明取代原有分项生效条件。[C151] 10–11，[C113] 78–82，[C123] 14–16，[C112] 12–19
4. **一个容易写反的地方。** 旧分组脚本的 E 用 L(S)−L(N6)，第 116 行明确核它等于登记值的负数。那是该表的既有符号。此补充用 D=L(N6)−L(S)，应直接与原 S−N6 同号。原分组 E 不变。[C151] 78–83、109–122，[C121] 140–145、320
5. **若新增统计会拖慢原流程**，按原计划出主表。仅在原 Q6 文件确已合规写成、次序和原权重可复原且未到期时，另行许可一次原域内的受限汇总。候选留存七臂确含所需三臂。任何后开，包括验摘要，仍按原文预签计次。若多对象追加评估最终取消且额度尚未使用，先看 AutoBot WOMD 和第二个架构能否补齐。只有论文确需判别留出差异来源时，再把未用的追加机会改作一次受限补算，明确用途变化，复用封存输出，固定原动作和权重，先对回原值，只交总体量。若追加评估已经用完，建议保留不可识别的结论，不排第三次连接。[C151] 10–28，[C166] 1–4，[C112] 16–19，[C120] 28–33

### WOMD

CL989 记录正式后处理已成功且逐场景文件留在 241。对应源码从每颗 `ARM_GAINS.csv` 取 S_F0_total_mm、N6_F0_total_mm 和 C_eval_minus_S0_mm。三列均为相对原生的收益，用前两列各减第三列得到 X、Y，方向与用损失作差相反。**可在原端做一次旧表汇总**，只核正式版本、颗、共同场景顺序与既有主量，不需要原轨迹、标签或模型。新用途随下一次既有送审一行确认。旧令禁止复跑原脚本，逐场景记录不出域。文件今天是否仍完整在位未查到，查的是 CL989 报告、派发、CL986 源码和 CL1183 验收，没有探查受限目录。[C116] 6–8，[C127] 32–47，[C124] 19–24、30–32，[C125] 19–26，[C105] 557–559

## 3　尚未首读的模型，具体接在哪里

**同一份简短定义，各模型随本来就要办的事项引用。** 下面给出的是可行性判断。能看到字段不等于有新用途权限。主要收益、原显著性层级、带、数值底噪与正控保持原定。以 AutoBot 观察启发，其他模型在看到各自结果前固定；记录当时已知结果，保留版本和原来要求的时间戳，不倒签。建议只审变动的计算、汇总权限和核对关系。[C035] 7、15、56–62，[C117] 162–166、197，[C105] 565–574

| 组合 | 原文与实际程序 | 最小处理建议 |
|---|---|---|
| Wayformer WOMD | 科学模块 v0.6 已签并登记，最终读码冻结与首读是另两件事。每颗过门后已有 W1、W2、W4 及独算向量，聚合入口恢复它们。核心出口固定每组八行。[C148] 7–11，[C117] 70–73、164–166、197，[C016] 11、19–27，[C219] 19–31、52–77，[C279] 56–90，[C278] 78–125 | **首选在还原单颗向量时取正负部**，限定 F0-36，汇总随原描述出口另列。保持主表八行，别从已平均的 W1、W4 还原。将描述性补充并入甲的最终冻结及乙的用途清单，分别生效。不重做 P7、WF-T、O 或正控。 |
| DenseTNT WOMD | 合同 T1 覆盖无噪声主读，后续假设须有设计与授权。逐颗场景行已有 C_eval、S、N6 和 W1、W4、W2，关账前会复用。最终八列只剩点、带等。E9 和 T1 入口核对主程序摘要。[C035] 1、7、15、56–62、101、106，[C038] 194–205、216–227、260–309、351–374，[C047] 13–15、65–85，[C046] 111–118，[C157] 8–17、56–109 | 仅取 F0-29。优先在 T1 已接收单颗行、尚未跨颗平均时算。若改共用主程序会牵动正控绑定，保持原程序，在同批授权中明确允许原域对已写的受限标量做一次后处理。只传汇总。不要给正控、噪声读或曲线读增项。 |
| NDPNet WOMD | 同一 R3、同一 K31 候选的 F0-29 可提供所需列。原账准入和 V 暂停仍各自适用。[C035] 1、56–62、101–106，[C132] 14–34、53–57，[C157] 56–81，[C099] 22 | 复用 DenseTNT 的定义，随其本模型 T1 办。未过原门不补算，不从 N1/N2 取代。 |
| MTR WOMD | 签字 B 对应附录 W，正式 F 在前，单行证书 C 沿用选择和支持，不能重拟合。CL1245 标明未生效。W4、W2、W1 定义齐备。[C141] 8，[C140] 266–269、307–325，[C165] 41，[C129] 10、16–19 | 只在有效主路径上拆，证书 C 与校准 C-eval 要分开。随最终读取确定实现，不能看到结果再择账。未核得已接通此增量的最终入口。 |
| Wayformer nuPlan 留出 | 已定义 C-med、N6、S，独立 7b「之后唯一接标签」。AutoBot 的许可不通用。[C155] 148、160–162、331，[C143] 7、13–15 | 首次连接前放入该线原审批的输出范围。当前拟合、归档与前向不需此量。 |
| MTR nuPlan 留出 | 签字 A 对应 §8.6，三臂在留出输入前固定，使用 single-join reader。[C147] 8，[C140] 122 | 同样只在本模型未来获准的原读取内汇总。两条 nuPlan 延伸线仅核到设计可行，不能据此称生产代码已经接通。[C099] 20–21 |

**最小计算核对。** 每颗只需逐窗累加，无新模型调用、抽样、GPU 或长期窗口文件。计算量随场景数线性增长，按现有顺序流式处理只需少量累加器。实际接入和复核时间未实测。若批内已有 X、Y、D，按下面的代数做。权重沿原流程，不对正值窗单独归一。用原配对 D 核 X−Y，另核 E[a]−E[b]=E[|X|−|Y|] 及 p+q=E[D⁺]。不能把一颗通过写成合并，也不能为凑齐而删窗。新量缺失照实报，原验收失败仍按原规则处置。[C161] 16–19，[C035] 62，[C016] 25–27，[C140] 309–312

```text
X = W1                # 或同窗 L(C) − L(S)
Y = W4                # 或同窗 L(C) − L(N6)
h_S = E[max(−X,0)]    h_N = E[max(−Y,0)]
p   = E[max(max(X,0) − max(Y,0),0)]
q   = E[max(max(−Y,0) − max(−X,0),0)]
```

## 4　CL1319 的实际进度和需要抢先做的事

截至本批回执（2026-12-17，台北时间），新增跨架构正式收益为零。**不把 DenseTNT 排定为第二个。** 两条线各自推进，DenseTNT 的完整正控耗时仍未实测，Wayformer 则有 GPU 交接条件。谁先满足原准入谁先送读。[C099] 7–22、46–54

| 事项 | 原件核对与行动建议 |
|---|---|
| 118 生产和 B3 | 21:37:10 的 06 三项退出均为 0。07 双路共 1,133 窗、697,097 动作，**08 当时没有启动**。自动接续只到 B1 的 08。两盘预算回升，停止腾盘合理。**B3 未发起，B4 无结果**。08 预计 12/18 08:09–08:24 收齐，安排的本机交接只有 08:09 一次。若届时尚未收齐，在原交接中等真实退出或按剩余量顺延一次，避免等下一轮汇报。核齐 B1 九退出、外层、同源 B2、有效期与现场条件后按已批顺序发 B3。沿用 Lab Drive 与原端自主传输，私表仍只走另批的 PC 内存密文通道。[C012] 6、9–17、26–41，[C022] 1–5，[C005] 20–36，[C026] 1–5，[C099] 15、26–34 |
| DenseTNT 正控 | **四格静态链已接通，尚无实测通过。** 两套拟合分别固定各自校准、动作和门，换评分目标，计算 g00、g01、g10、g11。两条对角核原收益，独立按欧距复核。比较 g11−g10 和 g01−g00。完整设计为 19 个零档、24 个未打断、57 个打断和 7 个独立组，核到每组先具备对应背景。合并还要求过门集合相同且至少两颗。[C043] 57–72，[C042] 16–48、54–85，[C046] 14–41、43–105，[C135] 49–87，[C159] 6–12、34–52，[C161] 8–13 |
| 正控耗时 | B5 只在前提齐后核一次，切源另决。最终 K6 必须在 T1 前通过，不能用静态 PASS 或首组计时代替。原接口已容许在首个零档回执后停止或按授权继续，首组可计入 107 组。建议将续行条件与真实预算一起办好，避免首组后无人承接。5 或 30 分钟每组对应约 8 小时 55 分或 53 小时 30 分，仅是情景。交叉评分和拟合不等价于正式首读。[C008] 19–49，[C046] 107–156，[C049] 1–12，[C099] 44–48 |
| Wayformer 与 HP07 | #9670 仅证明 241 解释器能封写并回读三个公开字节。O 仍待实收，首读尚未放行。MTR 06 验收实际放卡后，两项齐且 Wayformer 仅差 O 时，先做 O，净前向约 11 分钟，另计装载、退出及回读。**O 交卡即接合格 HP07，不等 CPU 首读签字**。否则按已批条件调序。H 未开，不以本补充阻挡资源准入。[C006] 2–7、21–41，[C001] 50–65，[C007] 5–19、39，[C099] 16–18、52–54 |
| 241 主存 | 21:18 可用约 118.622 GB。按 HP、WF 单颗及已列组合开销，其他开销可用约 36.448 GB。若恰与 K6 的三颗匿名缓存同时驻留且全计，只缓存再占 29.060 GB，约剩 **7.388 GB** 给所有未计部分。此数是重叠推算，不能证明足够或必然不足。B3 约 29.03 GB 是接收盘预算，不能当作第二份同额内存。只错开没有把握的高峰，避免整条线串行。[C007] 17–25、29–39，[C050] 18–34，[C048] 38–46，[C046] 136–145，[C161] 14 |
| MTR | 241 的 06 C 已连续提交 4,147 窗，累计推 12/19 08:56 完算，另计收尾。139 的 07 C 已 1,391 窗，区间约 12.274、累计 9.784 动作/秒，推 12/20 完算，08 顺排约 12/23–24 收齐。时间只用于排程。保持原跑。[C019] 8–14，[C018] 8–12，[C099] 18、56 |

## 5　可并入下一轮的最短措辞

> 请把单次替换相对同信息修正的正负部拆分列为**事后提出、其他模型见分前固定的总体描述**，按第 1 节同颗同窗、同折同支持、原权重在受限域只多汇总四个数。原主量和失败处置不改。AutoBot 留出随多对象追加评估明确用途并同次算，WOMD 有合法旧表则仅补一次表内汇总。未首读模型随原冻结或首读办理，保留原件。新增项不触发重读、重跑、额外前向、扩模型或新验收门。先推转运、正控和正式读取。有硬冲突只报具体条款与最小处理办法，主结果先行。[C035] 15、56–62，[C105] 557–559，[C112] 16–19，[C117] 164–166，[C121] 134–145、307–348，[C127] 32–47

## 6　复核范围

只查 T5 本机原件与公开回执，没有连接服务器、核云端实件、读取真值或逐窗实件，也没有启动实验、改正式文件、联系其他会话。CL1319 四个本机 SHA-256、200 行索引的长度和摘要、压缩包内含索引 15 项、K6 清单 25 项、私表通道清单 17 项、WF 布局 83 行均匹配。原 63 项回执与云端记录仅按本机材料核对。本文初稿两处建议标注不全，另有一处回执行号超出末行，已校正并留存初稿。另用 169 组构造数对及 4 组加权例检查恒等式，未运行原研究代码。科研（10）的有效工作是交叉评分接通、原解释器实测和容量恢复。此刻最有价值的是取得真正的收货、正控耗时和正式读取结果。[C100] 1–201，[C102] 1–4、68–69，[C133] 1–5，[C037] 1–25，[C030] 1–17，[C056] 1–83，[C160] 1–122，[C161] 1–19

[本机核对代码](check_1319.py) · [核对输出](CHECK_1319.txt)。下列 T5 相对于 D:/Codex/2026-10-23/task-5，依次为编号、核验类型、相对路径、SHA-256。

---

```claims
C099 | sha | T5\cl1319_keyan10\SUMMARY_CL1319_r2.md | 57d6fef870834a42f92a4d1938c14c259e248b56c5631369ebd0714ecf4cf5e5
C001 | sha | T5\cl_mainline_next_after1318_20261217\NEXT_KEYAN10_AFTER_CL1318_r2.md | 41e5ce7c9434d70adcc6ee22a649d54fe4c88f2f4a71aa194906a96a810a211e
C005 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1319_dense\DELTA_CL1319_DENSE_r2.md | 982dee284a3999f6aac1e8898ea457ab451b38b0bc7fa39d0a92c5eb00435124
C006 | sha | T5\cl1319_wf_main\RECEIPT_CL1319.json | d7e88a22f4b90a221cbc488e88d598b86ebb9813bea29caf82b99a4a9a8641d8
C007 | sha | T5\cl1319_hp_origin\STATUS_CL1319_r2.md | 7faad53ec7fa5144dd535605182ea1bb80d5ccf4acd8fe0b17d43a59bb9e9fc3
C008 | sha | T5\cl1318_keyan10\OWNER_CL1318.txt | 07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3
C012 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1319_admin02 | 86d2075f8c1dc385b86a676b3e0e636f536b8f2f2256354ab89298f930e570ee
C016 | sha | T5\cl1315_keyan10\REQUEST_WF_CL1315_r2.md | 257401b2a6a4c477f7d6653f986a06ec34686d1eac9d9071d3020970c2f78684
C018 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1319_mt\records\interval.txt | ed3e68778319697a1de1df723ec98a076eb9dc556b233317ddd6cfaf4dd2a905
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9667_10.4.42.241\stdout.txt | a51161d2679564d134e48b1736daf11a0c54d4a964e6e954aab36a8bf46b9401
C022 | sha | T5\cl1319_keyan10\work\once19.txt | a1fc2c0c5a378494b73478d14da6ab2ce558983949f4baf75ec4815c5aabc65f
C026 | sha | T5\cl1319_keyan10\B3_PLAN.txt | 6be6c02de0f3e1036f3feb5e1c33168160f970cfb282dbb38a8788261e91c988
C030 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1319_dense\C.sha256 | 6172e786d5d8128fa3c395d4a9dba481bc69cd2e5e8e3827505b4824ad660a44
C035 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C037 | sha | T5\cl1319_keyan10\K6_r3.sha256 | b0c1adb88a48ccb5fac79deb96db8b02a65a3430d32041fc41bde4ea6578a952
C038 | sha | T5\cl1318_keyan10\dense\main_candidate_CL1318.py | ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c
C042 | sha | T5\cl1319_keyan10\k6r3\fixed19.py | 9e3993808f289501776247d7820c321ec05bc0972ca74f13bfad7fbb22730553
C043 | sha | T5\cl1319_keyan10\k6r3\capture19.py | 5b386eb5c375f2d52a8348c07edc10a37d6099e42287a8467100738dabfd3d0d
C046 | sha | T5\cl1319_keyan10\k6r3\series19.py | 3414480367a108bb27e4ff2c5111b0ac9a81e6e6c9fd1a5dde1409acb3334bdd
C047 | sha | T5\cl1318_keyan10\dense\link18.py | aefb6181e1c5151fd5fe495da14941f4026e4e85802fad61d5dcae6641413522
C048 | sha | T5\cl1319_keyan10\k6r3\targets19.py | 7991b369a54f8d492a67325eed0dc20221ff74d89fea9219e2c8b08ff2f1db8b
C049 | sha | T5\cl1319_keyan10\work\rk193.txt | 44e22d32b31f8b5a5cc012e7711774d3c9b043d351656ffa11a5fc22d7cc7db7
C050 | sha | T5\cl1319_keyan10\k6r3\bank19.py | 8c8aca011b5de95f48ab8ddf290e669f4180df668e71181c5a2eb6ee2fab84b1
C056 | sha | T5\cl1318_wf_main\LAYOUT.tsv | 841150c31cfe20a06413b4f1ce2f878332baf3c2fb348e5f394aad2df8df4119
C100 | sha | T5\cl1319_keyan10\INDEX_CL1319.tsv | 0b045eaba970747222fb5d00e973c1d11fed9a05f0415ce16a5c31f601313070
C102 | sha | T5\cl1319_keyan10\CLAIMS_SUMMARY_CL1319_r2.txt | 779191dce6506a3dba61c477469e36bf993c083841019232c79cc51ac71a1b91
C103 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C105 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C107 | sha | T5\cl_mainline_fable_followup_20261217\REVIEW_FOLLOWUP.md | 6341b58e4a46544a885f075e53de6a19fcc2cea0c145b3ff7cd2e1e15ca049f1
C110 | sha | T5\cl1303_keyan10_mainlines\paper\REPORT_TABLE_r2.md | 9400e27c6d3454297ab72aabe7cd183ac561609d4fe06f581de8039891437422
C111 | sha | T5\cl1225_owner_q6_and_boundary\DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md | 9e342039cd208910345f6b08f4a67541b65c30adc82da0bace5ef6dab89c12c5
C112 | sha | T5\cl1235_q6_owner_record\RECORD_CL1235_Q6_COUNTS_A_r2.md | 33f18c3e8654f7b5a54235260231144cc992604612c8b4bc6f69c8de095e49e7
C113 | sha | T5\cl1294_autobot_service\derive_arms.py | 92f1d20ce6abbacb87cb3480f0ef8d3186c31023a8cc698a650659f6cb8fe442
C116 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\REPORT_CL989.md | bc7af27568c20dfe715a87a1c633373369dac90bfbbf04b51fe87c5a652d55a9
C117 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C120 | sha | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 13136af33eab9c2005087f5bbcc08b74c91e3bbf7e434b8988e1efd581b828b7
C121 | sha | T5\cl1312_keyan10\q6\ho_label.py | e59e0f3b71da56c2e79f9817cc045756817312d0a6db92d2c9e2382ca93da776
C122 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_core.py | cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0
C123 | sha | T5\cl1230_cl253_q6_interfaces\SIGN_CL1230_Q6_COUNTS_r4.md | 849c61725e61a191da18fd304ae5487341f9ad1376c011be3fce4e206b3037b1
C124 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\DISPATCH_CL989_WOMD_OPEN_READINGS.md | 90c8f309472f0f6b440f580fbfcbb6893ac91e40eefa2192d29be86d42d46399
C125 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\GATE_CL1183_MULTIOBJ_WOMD_RESULT.md | e6ddc557824272f98ebb88274ff140d60c9abb87e3a4f19a46cbbfc022ce1409
C127 | sha | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\post_read.py | 3dc9ca80e1e63decd5787132eb4d2a35f93c8fceffb9fcd50006f3ee0caa6bf7
C129 | sha | T5\cl1245_mtr_womd_primary_path_draft\DRAFT_CL1245_MTR_WOMD_ANNEX_W.md | 980b1d09e3782e26d61441f4df525b024a1a299831aa7ebcc43c9dadfded1f0e
C132 | sha | T5\cl1308_keyan10\k31\basis1308.py | cfb3a77bc6d4aec6f773dfb8f602e99d32a414598e34b42b5fc47ef5a49c99e9
C133 | sha | T5\cl1319_keyan10\records\DRIVE_CL1319.tsv | 701a31e6ccb7cce17206ca2d14b80094018aa79d6d21dc4049731d2c94583a42
C135 | sha | T5\cl1319_keyan10\k6r3\k6_method18.py | 57c284483f060090ea76d1bbbccf59bb528010d48d519e8c6041aea3643a39bb
C140 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C141 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C143 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C147 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C148 | sha | T5\cl1311_keyan10\FREEZE_WF_CL1311.md | 1cb79c731bb68b36619530ca02a5e4e39025860b212bb6a5833ad3fa23a26fbb
C151 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\scene.py | 3495a47689bff88bd6cf1b39eac576aa1156d7cdb4ec39f0c376beb3db7ea38a
C155 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C157 | sha | T5\cl1309_keyan10\k31\r2\paper1309.py | b5131c09da4522c27622458d7ff6a30297c2aaaca6f2e9625d1a5b725c65bcf2
C159 | sha | T5\cl1319_keyan10\k6r3\k6_pairs18.py | 612640d8dca5e0a8dfc355c03a3840fc8c2c1da84efd40a1af589e904ba77e7e
C160 | sha | T5\cl_mainline_review_1319_20261217\check_1319.py | bf14ae3a5f8a717d64f4cd9fc59217fd51ea6ff6c78b95dbdb395669ddfe8295
C161 | sha | T5\cl_mainline_review_1319_20261217\CHECK_1319.txt | bb52f0f1ffd400534f5f286ec03d8d0fc90a228310b9faeba42e39f97c3e6450
C162 | sha | T5\cl_mainline_fable_followup_20261217\VERIFY_GAIN.txt | ed648a78c414fa8f116294733a50b04a38d59417e7cdd13614ce1420847e030c
C163 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C164 | sha | T5\cl1304_keyan10_execution\paper\CONTROL.tsv | 5181dc44cf5ffbecf8b90d9136bcf32cb191bf3f45fc5d1d2439319c08a5bba3
C165 | sha | T5\cl1284_mtr06_highest_full\REPORT_CL1284_F_AND_C06.md | 207eb330e34a2fb17f557a2ea3a337d1e058f31b1cfb251e7be58f976ca18c33
C166 | sha | T5\cl1225_owner_q6_and_boundary\OWNER_CL1225_Q6_DESIGN.txt | b5c56d16be87a1c5fbfb9d507a7acf02615dbeead66c4c5cb5f0205c6bdb40e5
C219 | sha | T5\cl1313_keyan10\wf\readers39\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C278 | sha | T5\cl1316_keyan10\wf\output.py | c872efe1f891842742a557fccac8f83fe975c91adbf977297f0471d0d0f2d500
C279 | sha | T5\cl1316_keyan10\wf\reduced.py | 4c0192595bc654e195b670611cd6bb8060a400e8e12369feeeb6e9100ca1e6ab
```
