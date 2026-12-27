# 给主线总表（二）（经统筹）：尺子表——表一定义、表二三组数（事后描述）；DenseTNT 的数只交主线总表（二）

Tier 1 - 若这里有错，丢的是主线总表（二）一次并排读法；表二可在 241 已存记录上重算，表一可按出处重查，都不读标签、不碰留出 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-25 16:05，台北时间。依据：尺子表便条 e18a3493 [C01]；统筹：尺子表排第二，第 2 项做完接着排尺子表 [C02][C03][C04]。

## 一、新的结果

### 1. 表二怎么读（事后描述，不改已签的登记和已出的正式数 [C05]）

1. **第 1 组三格都是 0。** NDPNet、AutoBot、Wayformer 各三颗、每条臂再加事后上界，不可替换窗上相对校准的增量不为零的窗数都是 0，共 204 行 [C315][C316][C318][C319][C321][C322]。人为把一个不可替换窗的 S 增量改成非零，三格都报出 1 [C317][C320][C323]。DenseTNT 用同一程序算了，数在保管文件里；它的注入检查也报出 1 [C24]。
2. **便条请我“按代码核”的那一处 [C06]。** 合同 R3 第 46 行写 S 在弃权或不可替换窗上取 C-eval、增量为零 [C07]，第 47 行写其余臂 with ineligible baseline [C08]。代码里这两句是同一件事：三格的 cl298_core 都先把每条臂的总量设成校准基线，增量只写在可替换窗上（T1 那份 [C09][C10][C11]，AutoBot 那份 [C12][C13][C14]，Wayformer 那份 [C15][C16][C17]）。所以“不动”是相对校准说的。这些窗照样做校准（R3 第 43 行 [C18]），相对原生的增益就是校准增益 B，不是零。
3. **由此得到一个算术关系。** 凡是“臂减校准”、两臂之差（W4、W2、W1、十一条臂）和事后上界，全部窗均值等于可替换窗条件均值乘以可替换窗份额。份额：NDPNet、Wayformer 是 3,247 / 5,858 = 0.554285，AutoBot 是 4,972 / 5,858 = 0.848754 [C19][C20][C21]。B、W3、N6_S0、S_S0、B_minus_W3 含不可替换窗上的校准增益，不按这个比例。哪些并排比较要改读法，归主线总表（二）判 [C22]。
4. **出手率的三种分母。** S 的“决策分数有限的窗”四格都取不到：S 自己的决策分数没有存进任何一格的记录，记 NA。N6 的这一分母只有 NDPNet 有（存了 N6 投影）；有限窗正好是全部 3,247 个可替换窗，所以和可替换窗分母同数 [C385]。AutoBot 的 N6 出手数是汇总计数，代码在全部窗上数 [C23]；表里可替换窗那一栏是拿它除以可替换窗数，前提是 N6 不在不可替换窗出手。第 1 组里 N6 在不可替换窗的增量全为 0，与这个前提相符，但这不是逐窗证明。Wayformer 的记录没有出手标志，S、N6 都用“增量不为零的窗数”，是下界。DenseTNT 的记录没有 N6 出手标志，保管文件里同样标成下界。

### 2. 表二

**支持。** 每格三颗都过门，三颗的可替换窗是同一组：

| 格 | 每颗窗数 | 可替换窗 | 不可替换窗 | 三颗通过 | 三颗可替换窗相同 | 出处 |
|---|---|---|---|---|---|---|
| NDPNet | 5858 | 3247 | 2611 | 是 | 是 | [C300][C301][C302][C303][C304] |
| AutoBot | 5858 | 4972 | 886 | 是 | 是 | [C305][C306][C307][C308][C309] |
| Wayformer | 5858 | 3247 | 2611 | 是 | 是 | [C310][C311][C312][C313][C314] |

**第 1 组：不可替换窗上相对校准的增量不为零的窗数。**

| 格 | 查了哪些 | 行数 | 不为零的行 | 注入一个非零后 | 出处 |
|---|---|---|---|---|---|
| NDPNet | 三颗 × 两个视图（F0-29、F0-36-weight6）× 13 条臂，加事后上界 | 81 | 0 | 报出 1（DETECTED） | [C315][C316][C317] |
| AutoBot | 三颗 × 13 条臂，用总量减校准算一遍、用存档的增量列再查一遍，加事后上界 | 81 | 0 | 报出 1（DETECTED） | [C318][C319][C320] |
| Wayformer | 三颗 × 13 条臂（记录里一套臂，本程序把视图记作 F0），加事后上界 | 42 | 0 | 报出 1（DETECTED） | [C321][C322][C323] |

**第 2 组：三颗合并（每窗先对三颗取平均，再对窗取平均），全部窗均值与可替换窗条件均值并列，单位 mm，事后描述。**主表八行里 B、W3、N6_S0、S_S0 相对原生，W4、W2、W1 是两臂之差，B_minus_W3 是两种校准之差；十一条臂是“臂减校准”；事后上界相对原生、不经校准 [N07]。

| 量 | NDPNet 全部窗 | NDPNet 可替换窗 | AutoBot 全部窗 | AutoBot 可替换窗 | Wayformer 全部窗 | Wayformer 可替换窗 | 出处 |
|---|---|---|---|---|---|---|---|
| B | -0.0655 | 0.2207 | 6.5358 | 5.7997 | NA | NA | [C324][C325][C326] |
| W3 | 0.1595 | 0.0951 | 6.8213 | 6.0288 | NA | NA | [C327][C328][C329] |
| W4 | 0.0935 | 0.1687 | 15.4061 | 18.1515 | 0.5876 | 1.0601 | [C330][C331][C332] |
| N6_S0 | 0.0280 | 0.3894 | 21.9420 | 23.9512 | NA | NA | [C333][C334][C335] |
| W2 | 0.5030 | 0.9075 | 1.2086 | 1.4240 | 1.4451 | 2.6071 | [C336][C337][C338] |
| W1 | 0.5965 | 1.0763 | 16.6148 | 19.5755 | 2.0327 | 3.6672 | [C339][C340][C341] |
| S_S0 | 0.5311 | 1.2969 | 23.1506 | 25.3751 | NA | NA | [C342][C343][C344] |
| B_minus_W3 | -0.2250 | 0.1256 | -0.2855 | -0.2292 | -0.4764 | -0.2124 | [C345][C346][C347] |
| C(F0) − 校准 | 0.2814 | 0.5077 | 8.8463 | 10.4227 | 0.9161 | 1.6528 | [C348][C349][C350] |
| CG(F0) − 校准 | 0.3058 | 0.5516 | 14.3054 | 16.8545 | 1.0499 | 1.8942 | [C351][C352][C353] |
| Sdonor(F0) − 校准 | 0.2034 | 0.3669 | 9.9425 | 11.7143 | 0.5333 | 0.9621 | [C354][C355][C356] |
| N1(F0) − 校准 | 0.1198 | 0.2161 | 9.6871 | 11.4133 | 0.8905 | 1.6065 | [C357][C358][C359] |
| N2(F0) − 校准 | 0.1198 | 0.2161 | 9.6902 | 11.4170 | 0.8929 | 1.6110 | [C360][C361][C362] |
| N3(F0) − 校准 | 0.1086 | 0.1959 | 9.6227 | 11.3375 | 0.8827 | 1.5926 | [C363][C364][C365] |
| N4(F0) − 校准 | 0.1166 | 0.2103 | 9.6753 | 11.3994 | 0.8758 | 1.5801 | [C366][C367][C368] |
| N5(F0) − 校准 | 0.2264 | 0.4085 | 9.4369 | 11.1186 | 0.8751 | 1.5789 | [C369][C370][C371] |
| N6-1se − 校准 | 0.1145 | 0.2066 | 14.8889 | 17.5421 | 0.4644 | 0.8378 | [C372][C373][C374] |
| M1 − 校准 | 0.1206 | 0.2175 | 15.9261 | 18.7641 | 0.7859 | 1.4179 | [C375][C376][C377] |
| M2 − 校准 | -0.6800 | -1.2268 | -16.6033 | -19.5619 | -0.6305 | -1.1375 | [C378][C379][C380] |
| 事后上界 H | 36.4405 | 65.7432 | 75.1057 | 88.4893 | 44.1724 | 79.6927 | [C381][C382][C383] |

**第 3 组：出手率，三种分母。** “全部窗”分母是 5,858；“可替换窗”分母是上表的可替换窗数；“决策分数有限的窗”分母见末两栏。

| 格 | 颗 | 臂 | 出手数的性质 | 出手数 | 全部窗 | 可替换窗 | 决策分数有限的窗 | 有限窗数 | 可替换窗外出手 | 出处 |
|---|---|---|---|---|---|---|---|---|---|---|
| NDPNet | 06 | S | 逐窗精确 | 2397 | 0.4092 | 0.7382 | NA | NA | 0 | [C384] |
| NDPNet | 06 | N6 | 逐窗精确 | 192 | 0.0328 | 0.0591 | 0.0591 | 3247 | 0 | [C385] |
| NDPNet | 07 | S | 逐窗精确 | 698 | 0.1192 | 0.2150 | NA | NA | 0 | [C386] |
| NDPNet | 07 | N6 | 逐窗精确 | 817 | 0.1395 | 0.2516 | 0.2516 | 3247 | 0 | [C387] |
| NDPNet | 08 | S | 逐窗精确 | 1154 | 0.1970 | 0.3554 | NA | NA | 0 | [C388] |
| NDPNet | 08 | N6 | 逐窗精确 | 654 | 0.1116 | 0.2014 | 0.2014 | 3247 | 0 | [C389] |
| NDPNet | 合并 | S | 逐窗精确 | — | 0.2418 | 0.4362 | NA | — | — | [C390] |
| NDPNet | 合并 | N6 | 逐窗精确 | — | 0.0946 | 0.1707 | 0.1707 | — | — | [C391] |
| AutoBot | 06 | S | 逐窗精确 | 4230 | 0.7221 | 0.8508 | NA | NA | 0 | [C392] |
| AutoBot | 06 | N6 | 汇总计数 | 2031 | 0.3467 | 0.4085 | NA | NA | NA | [C393] |
| AutoBot | 07 | S | 逐窗精确 | 3733 | 0.6372 | 0.7508 | NA | NA | 0 | [C394] |
| AutoBot | 07 | N6 | 汇总计数 | 2016 | 0.3441 | 0.4055 | NA | NA | NA | [C395] |
| AutoBot | 08 | S | 逐窗精确 | 3513 | 0.5997 | 0.7066 | NA | NA | 0 | [C396] |
| AutoBot | 08 | N6 | 汇总计数 | 1738 | 0.2967 | 0.3496 | NA | NA | NA | [C397] |
| AutoBot | 合并 | S | 逐窗精确 | — | 0.6530 | 0.7694 | NA | — | — | [C398] |
| AutoBot | 合并 | N6 | 汇总计数 | — | 0.3292 | 0.3878 | NA | — | — | [C399] |
| Wayformer | 06 | S | 下界 | 1015 | 0.1733 | 0.3126 | NA | NA | 0 | [C400] |
| Wayformer | 06 | N6 | 下界 | 1352 | 0.2308 | 0.4164 | NA | NA | 0 | [C401] |
| Wayformer | 07 | S | 下界 | 1446 | 0.2468 | 0.4453 | NA | NA | 0 | [C402] |
| Wayformer | 07 | N6 | 下界 | 1710 | 0.2919 | 0.5266 | NA | NA | 0 | [C403] |
| Wayformer | 08 | S | 下界 | 965 | 0.1647 | 0.2972 | NA | NA | 0 | [C404] |
| Wayformer | 08 | N6 | 下界 | 1491 | 0.2545 | 0.4592 | NA | NA | 0 | [C405] |
| Wayformer | 合并 | S | 下界 | — | 0.1949 | 0.3517 | NA | — | — | [C406] |
| Wayformer | 合并 | N6 | 下界 | — | 0.2591 | 0.4674 | NA | — | — | [C407] |

把可替换窗分母换成全部窗，三格的两个数都不同（DIFF）[C408][C409][C410]。

逐颗的第 2 组（每格三颗各 20 行）在 241 输出文件里，本件只列三颗合并；文件摘要 d8581f88…[C25]。

### 3. DenseTNT

- 同一程序在 241 上算了 DenseTNT 的三组数，写进 0700 文件夹里一个 0600 文件；标准输出只有它的摘要和字节数，以及注入检查一行 [C24][C26][C27][C28]。
- 取回：保管程序在线取了一次，调用 #11790，15:48:14。收下的字节与 241 那一行的摘要相同，放进只有负责人账户可读的新事件文件夹 `T5\cl1329_keyan11\ruler_1225\dt_custody\DenseTNT-ruler-r1\t2.json`，10,792 字节 [C29][C30]。我没有打开它。
- 241 上的那份 `/home/thsxw/cl1329_ruler_1225/densetnt/t2.json` 留着没删；删要负责人给出主机和路径的原话 [N02]。

### 4. 表一：定义

便条要求五格、每个进总表的量一行、每行九栏，出处写到文件和行；查不到的写“未查到”和找过哪里 [C31][C32][C33]。下面每格一张表。栏名：①起点 ②动作集与每窗动作数 ③均值的窗范围与分母 ④不可替换窗取什么 ⑤权重 ⑥特征视图与该臂自调 ⑦出手门槛与出手率分母 ⑧颗怎么合并 ⑨带的水平与重抽单位。

出处缩写（行号都指下列文件）：
- **R3** 合同 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md`（e5b17e97）。
- T1 两格共用，在 `T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\` 下：**RR** `k31_cl1027\cl1084_g\candidate\reader_r2.py`（520f92d4）、**PO** `k31_cl1027\cl1114_h\policies\policies.py`（23fa0264）、**PJ** `k31_cl1027\cl1114_h\projection\projected.py`（5fb6d2b0）、**C8T** `s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py`（86a21dc8）、**DM** DenseTNT 入口 `k31_cl1027\cl1257_main\main_candidate_CL1318.py`（76f42e62）。
- NDPNet：**NM** 入口 `T5\cl1329_keyan11\ndp_t1\walk\tree_noadd2\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py`（267040b9）；**FL** `T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py`（4e81e2c8）。
- AutoBot，在 `T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\` 下：**AR** `womdr\arms.py`（acdae238）、**I18** `womdr\items18.py`（0d06e9c3）、**SM** `womdr\seed_main.py`（c53e6535）、**JM** `womdr\joint_main.py`（e2547ec8）、**RD** `womdr\readings.py`（b21747f4）、**WR** `womdr\wrappers.py`（04d531e3）、**IT** `womdr\item12.py`（3bc504c9）、**C8A** `cl298\cl298_core.py`（a197e7db）。
- Wayformer，在 `T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\` 下：**CT** `contrast.py`（7b462db2）、**PA** `parent.py`（9df6453e）、**SP** `same_pass.py`（1199a723）、**OU** `output.py`（b751679c）、**I7** `item7.py`（096cafa0）、**RM** `readers39\main.py`（5fdabb7b）、**RB** `reduced.py`（4c019259）、**C8W** `readers39\cl298_core.py`（9fd6ea70）。
- **REG** AutoBot nuPlan 留出登记 `T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md`（73933249）。
- **T2** 本件表二的程序 `T5\cl1329_keyan11\ruler_1225\t2_01.py`（003ff1d2）。

“未查到”的意思是：在列出的文件和行里没找到产出这个量的代码，不代表别处没有。

#### 4.1 NDPNet WOMD

| 量 | ①起点 | ②动作集 | ③窗范围与分母 | ④不可替换窗 | ⑤权重 | ⑥视图与自调 | ⑦门槛与出手率分母 | ⑧颗合并 | ⑨带与重抽 |
|---|---|---|---|---|---|---|---|---|---|
| B | 原生：C-eval − S0（NM:234，P13 的 B 列取 C_eval） | 不选动作：每个终窗在 S0 上减本速度层的校准修正（R3:43） | 全部终窗，分母 5,858（表二支持行） | 也做校准，取校准增益，不为零（R3:43 [C18]） | 场景等权（R3:60 [C34]） | 不用特征；校准表按 P10 速度层拟合（R3:42–43） | 无门槛，所有终窗都施加 | 每窗先对过门的颗取平均，再对窗平均（NM:268 [C35]；过门 NM:297 [C36]）；三颗都过 [C303] | A95 严格带，20,000 次场景重抽，PCG64 20261115（R3:60 [C34]；NM:271 [C37]） |
| W4 | N6 − C-eval（R3:56；NM:234） | N6 不从菜单选：F0 残差岭投影定号，沿速度层主轴走 κ 倍步长（R3:45） | 同 B | 0（C8T:207、357 [C09][C11]；表二第 1 组） | 同 B | 主视图 F0-29（R3:29 [C38]），敏感视图 F0-36-weight6（R3:30）；N6 自调 α、κ、τ（R3:45） | 门槛网格，严格大于 τ 才出手，按内层留出收益选（R3:41 [C39]）；分母见 N6 出手率行 | 同 B | 同 B，另按 Δ 判 A–E 状态（R3:61；NM:274） |
| W2 | S − N6（R3:57） | S 在本窗全部合法替换里打分，取 (槽, 外部序号) 顺序的首个最高分（R3:46） | 同 B | 0（C8T:279 [C10]；表二第 1 组） | 同 B | 同 W4；S 自调 α、λ、τ（R3:46） | 同 W4；分母见 S 出手率行 | 同 B | 同 W4 |
| W1 | S − C-eval（R3:58） | 同 W2 | 同 B | 0（同 W2） | 同 B | 同 W2 | 同 W2 | 同 B | 同 W4 |
| C(F0) | 臂减 C-eval（NM:268 用 other_totals 减 C_eval [C35]） | C 变换，λ 网格含 0（R3:47） | 同 B | 0（C8T:207；表二第 1 组） | 同 B | F0-29 / F0-36-weight6；自调 α、λ、τ（R3:47） | 自有门槛（R3:47） | 同 B | A95，同 B（NM:271） |
| CG(F0) | 同 C(F0) | CL248 CG 变换（R3:47） | 同 B | 0 | 同 B | 同 C(F0)；自调（R3:47） | 自有门槛（R3:47） | 同 B | 同 C(F0) |
| Sdonor(F0) | 同 C(F0) | 取同 P3 层、不同场景的首个供体，用供体的动作位移改受体残差（R3:48） | 同 B | 0 | 同 B | 同 C(F0) | 自有门槛（R3:48） | 同 B | 同 C(F0) |
| N1(F0) | 同 C(F0) | 一次前向修正，定范数（R3:47） | 同 B | 0 | 同 B | 同 C(F0)；自调（R3:47） | 自有门槛 | 同 B | 同 C(F0) |
| N2(F0) | 同 C(F0) | 截断（R3:47） | 同 B | 0 | 同 B | 同 N1 | 自有门槛 | 同 B | 同 C(F0) |
| N3(F0) | 同 C(F0) | 时间投影（R3:47） | 同 B | 0 | 同 B | 同 N1 | 自有门槛 | 同 B | 同 C(F0) |
| N4(F0) | 同 C(F0) | S0 原生偏移张成（R3:47） | 同 B | 0 | 同 B | 同 N1 | 自有门槛 | 同 B | 同 C(F0) |
| N5(F0) | 同 C(F0) | A04 的 N5 变换（R3:47，行内文字在此处截断，未逐字核） | 同 B | 0 | 同 B | 同 N1 | 自有门槛 | 同 B | 同 C(F0) |
| N6-1se | 同 C(F0) | 同 N6 | 同 B | 0 | 同 B | 沿用 N6 的 α、κ（R3:49） | 在 U ≥ U* − SE 中取最少出手的门槛，再取最小网格号（R3:49） | 同 B | 同 C(F0) |
| M1 | 同 C(F0) | 在 N6 出手窗重缩放 r̂ 方向，范数为零时保留 N6（R3:48） | 同 B | 0 | 同 B | 同 N6 | 沿用 N6 出手窗（R3:48） | 同 B | 同 C(F0) |
| M2 | 同 C(F0) | 用排除受体外折的拟合迁移残差预测（R3:48） | 同 B | 0 | 同 B | 同 N6 | 自有门槛（R3:48） | 同 B | 同 C(F0) |
| 事后上界 H | 原生 S0，不经校准（R3:55 [C40]；RR:156 [C41]） | 替换菜单 31 槽 × L 个外部候选，不含删除；下界 0 相当于不动（RR:152–156；PO:24）。每窗动作数（不动 1 + 删除 n + 替换 n·L，不含次序对照）：全部窗中位 156、最大 7,441，可替换窗中位 683 [C42] | 全部终窗；总表用 H/E，分子分母都在全部窗上（RR:344 [C43]） | L = 0 时 H = 0（RR:156） | 场景等权 | 不用特征 | 无门槛 | 每颗一个 H/E；合并规则未查到（找过 NM:258–308、RR:301–345） | 分量存前 2,000 次重抽（RR:344）；带的水平未查到（同上） |
| 供体比 | 原生：安慰剂 H 与真 H 都相对原生 | 同 H 的替换菜单，在供体位移改写的误差上重打分（RR:318–324） | 分子：有供体的窗上 20 个供体安慰剂 H 的均值；分母：全部窗 H 的均值；点值 (Σ分子/有供体窗数) ÷ (Σ分母/全部窗数)（RR:340 [C44]） | 分母里 H = 0 计入；分子在 L = 0 窗的取值未逐行核 | 场景等权 | 不用特征 | 无门槛；小格压制（RR:332） | 每颗一个比；合并取过门颗比值的平均（NM:284 [C45]） | 每颗 A95（RR:339），合并 A95（NM:285） |
| 照搬比例 T | 原生 | 源颗选中的替换动作搬到目标颗 | Q(a→b) = 全部终窗迁移收益均值 ÷ 目标颗 H 均值（PJ:236 [C46]）；T = 两个流入 Q 的平均（PJ:277） | 源颗不出手、不可替换窗都记 0（WR:245 的注） | 场景等权 | 不用特征 | 无门槛 | 按目标颗，要两个过门的源颗（PJ:280） | A98 严格带（PJ:237、278 [C47]） |
| S 出手窗内的均值 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到。找过 NM:228–308、DM:196–290、`cl1257_main\basis1308.py`:1–36、`ndp_t1\r6\export\ndpx3.py`:45–56、RR |
| S 出手率 | 不适用 | 同 W2 | 三种分母见表二第 3 组 | 不出手（表二“可替换窗外出手”为 0） | 表二按窗计数 | 同 W2 | 出手 = 不弃权（NM:235 [C48]）；门槛同 W2 | 表二取三颗出手率的平均（T2 的读法）；总表自己的合并规则未查到 | 表二不出带 |
| N6 出手率 | 不适用 | 同 W4 | 同 S 出手率；有限决策分数 = 可替换窗上 N6 投影有限且不为零 | 不出手（同上） | 同上 | 同 W4 | 出手 = 不是 N6_abstain（FL:11 [C49]）；门槛同 W4 | 同 S 出手率 | 表二不出带 |
| 参照 Δ | 原生 | 不适用 | 过门颗全部终窗原生 Top-1 ADE 均值的 1%（R3:61 [C50]；NM:261 [C51]） | 含不可替换窗 | 场景等权 | 不适用 | 不适用 | 过门颗平均（NM:261） | 固定，不随重抽（R3:61） |

#### 4.2 DenseTNT WOMD

与 NDPNet 同一套 T1 代码，入口换成 DM；九栏都同 4.1，下列几处不同：

| 量 | 与 4.1 不同的栏 |
|---|---|
| B、W4、W2、W1 | ①行字段在 DM:210–211 [C52]；⑧过门 DM:273 [C53]，合并 DM:244；⑨A95 在 DM:247 [C54]，Δ 在 DM:237 [C55]。三颗是否都过、各数值：只在保管文件里 |
| 十一条臂 | ①臂减 C-eval 在 DM:244；⑥敏感视图 F0-36-weight6 的 q 取六个输出对数分的 softmax（R3:30） |
| 事后上界 H、供体比、照搬比例 T | 同 4.1（RR、PJ 共用）；合并比值在 DM:260，A95 在 DM:261 |
| S 出手窗内的均值 | 未查到（找过同 4.1） |
| S 出手率 | 出手 = 不弃权（DM:211 [C52]） |
| N6 出手率 | 记录里没有 N6_abstain 和 S_eligible（第 0 步结构对照，按标签比对，不看值）；表二用“N6 增量不为零”，是下界；有限决策分数的分母取不到 [C111][C112] |
| 参照 Δ | DM:237 [C55] |
| 动作数 | 菜单同一套 K31 名单与窗；DenseTNT 自己的计数只在保管文件里 |

#### 4.3 AutoBot WOMD

| 量 | ①起点 | ②动作集 | ③窗范围与分母 | ④不可替换窗 | ⑤权重 | ⑥视图与自调 | ⑦门槛与出手率分母 | ⑧颗合并 | ⑨带与重抽 |
|---|---|---|---|---|---|---|---|---|---|
| B | 原生：C-eval − S0（AR:179–187 的 C_eval_minus_S0_mm） | 不选动作，所有终窗做校准 | 全部终窗，分母 5,858（表二支持行） | 也做校准，取校准增益 | 场景等权（RD 的 scenario-equal 注） | 不用特征 | 无门槛 | 每窗对过门的颗取平均（RD:182 [C56]；过门 JM:214 [C57]）；三颗都过 [C308] | 每颗 A95 描述带（AR:206 [C58]）；合并带未查到（RD 只合并 W 行与五个对照） |
| W4 | N6 − C-eval（RD:177） | N6 修正（同 4.1） | 同 B | 0（C8A:206、356 [C12][C14]；表二第 1 组） | 同 B | 视图名 F0（AR:23 的臂名后缀）；F0 的列构成未查到（找过 AR、SM、I18）；N6 自调同 4.1 | 同 4.1 | 同 B | A95，按 Δ 判状态（RD:241–260） |
| W2 | S − N6（RD:177） | S 在全部合法替换里取首个最高分 | 同 B | 0（C8A:278 [C13]） | 同 B | 同 W4；S 自调 | 同 4.1 | 同 B | 同 W4 |
| W1 | S − C-eval（RD:178） | 同 W2 | 同 B | 0 | 同 B | 同 W2 | 同 W2 | 同 B | 同 W4 |
| 十一条臂（C、CG、Sdonor、N1–N5、N6-1se、M1、M2） | 臂减 C-eval（AR:197 的 series） | 各臂变换与 4.1 同名同义（同一 cl298 族） | 同 B | 0（C8A:206；表二第 1 组用总量与存档增量列各查一遍） | 同 B | 同 W4 | 各自门槛 | 每颗单出；三颗合并的带未查到（RD:170–205 只合并 W 行与五个对照） | 每颗 A95 描述带（AR:206） |
| 事后上界 H | 原生 S0 | 替换菜单 14 槽 × L（I18:80 [C59]），不含删除，下界 0。每窗动作数（不动 1 + 删除 n_occ + 替换 14·L）：全部窗中位 309、最大 3,599，可替换窗中位 379 [C60] | 全部终窗；每窗 H 写进 window_quantities（SM:271） | L = 0 时为 0（I18:80） | 场景等权 | 不用特征 | 无门槛 | H/E 的产出与合并未查到（找过 SM:271–341、JM:171–300） | 未查到（同左） |
| 供体比 | 原生 | 同 H 的菜单重打分 | 分子分母比均值（IT:119 [C61]） | 分母含 H = 0 的窗 | 场景等权 | 不用特征 | 无门槛；小格压制（RD:302 的 suppressed_small_cell） | 过门颗比值的平均，只出点值（RD:308 [C62]） | 每颗带在 IT:120；合并不出带 |
| 照搬比例 T | 原生 | 源颗选中动作搬到目标颗 | 每对颗、每个方向：全部窗迁移收益均值 ÷ 目标颗 H 均值（WR:247 [C63]） | 源颗不出手记 0（WR:245） | 场景等权 | 不用特征 | 无门槛 | 不合并，按颗对与方向各出（RD:656） | 只出点值（WR:248） |
| S 出手窗内的均值 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到。找过 AR:150–214、RD:170–320、JM |
| S 出手率 | 不适用 | 同 W2 | 三种分母见表二第 3 组 | 不出手（表二“可替换窗外出手”为 0） | 表二按窗计数 | 同 W2 | 出手 = S_F0_action_row ≥ 0（AR:184 [C64]） | 表二取三颗平均 | 表二不出带 |
| N6 出手率 | 不适用 | 同 W4 | 汇总计数在全部窗上数（AR:212 [C23]）；可替换窗分母见第一节第 4 条 | 见第一节第 4 条 | 同上 | 同 W4 | 存档里没有逐窗标志 | 表二取三颗平均 | 表二不出带 |
| 参照 Δ | 原生 | 不适用 | 过门颗全部终窗原生 Top-1 ADE 均值的 1%（JM:223 [C65]） | 含不可替换窗 | 场景等权 | 不适用 | 不适用 | 过门颗平均 | 固定 |

#### 4.4 Wayformer WOMD

| 量 | ①起点 | ②动作集 | ③窗范围与分母 | ④不可替换窗 | ⑤权重 | ⑥视图与自调 | ⑦门槛与出手率分母 | ⑧颗合并 | ⑨带与重抽 |
|---|---|---|---|---|---|---|---|---|---|
| B | 原生：C-eval − S0 | 所有终窗做校准 | 全部终窗 5,858 | 也做校准 | 场景等权 | 视图标签 F0-36（SP:131 [C66]）；列构成未查到（找过 SP、OU、CT、PA） | 无门槛 | 合并行带 Δ（SP:131） | 行里有带的上下端（SP:124）；带的水平未在 SP、OU:106–127 写明。逐窗 B 不在 REDUCED.bin 里（RB），表二记 NA |
| W4 | N6 − C-eval | N6 修正 | 同 B | 0（C8W:206、211 [C15][C16]；表二第 1 组） | 同 B | 同 B；N6 自调同 4.1 | 同 4.1 | 每窗对颗取平均（CT:30 [C67]） | 同 B，按 Δ 判状态（SP:127–129） |
| W2 | S − N6 | S 取首个最高分 | 同 B | 0（C8W:278 [C17]） | 同 B | 同 B | 同 4.1 | 同 W4 | 同 W4 |
| W1 | S − C-eval | 同 W2 | 同 B | 0 | 同 B | 同 B | 同 4.1 | 同 W4 | 同 W4 |
| 十一条臂 | 臂减 C-eval（CT:9–23，总量减基线） | 同 4.1 同名同义 | 同 B | 0 | 同 B | 同 B | 各自门槛 | 每窗对过门的颗取平均（CT:30） | 95% 分位带，20,000 次场景重抽（CT:34、41 [C68][C69]），PCG64 20261115（PA:18 [C70]）；N6 − M1、M2 − C-eval 合并时另出 98.75%（CT:43） |
| 事后上界 H | 原生 S0 | 替换菜单 31 槽 × L；每窗动作数与 NDPNet 相同：全部窗中位 156、最大 7,441，可替换窗中位 683 [C71] | 全部终窗；每窗 H 在 REDUCED.bin 的 b7（RM:48–49） | L = 0 时为 0 | 场景等权 | 不用特征 | 无门槛 | H/E 的产出未查到（找过 PA、CT、OU、RM；`paper_r2.py` 没读） | 未查到 |
| 供体比 | 原生 | 同 H 的菜单重打分 | 每颗比值的定义未逐行读（在 PA:206 的 paper combine 里） | 未查到 | 场景等权 | 不用特征 | 无门槛；每颗可用窗数大于 4 才出（PA:222 [C72]） | 过门颗比值的平均（PA:222） | 未查到 |
| 照搬比例 T | 原生 | 源颗选中动作搬到目标颗 | 每对颗：迁移收益均值 ÷ 目标颗 H（I7:128 [C73]） | 未逐行核 | 场景等权 | 不用特征 | 无门槛 | 按颗对各出 | 分子有带（I7:128 的 band），比值只出点值 |
| S 出手窗内的均值 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到。找过 CT、PA:190–225、`gain20.py`:1–60（那里是正负部分的拆分，不是出手窗均值）、RM:60–80 |
| S 出手率 | 不适用 | 同 W2 | 三种分母见表二第 3 组 | 下界里可替换窗外为 0 | 表二按窗计数 | 同 W2 | 记录里没有出手标志（RB；RM:75 运行时用了出手标志但没存），表二用“S 增量不为零”，是下界 | 表二取三颗平均 | 表二不出带 |
| N6 出手率 | 不适用 | 同 W4 | 同 S | 同 S | 同 S | 同 W4 | 同 S，是下界（RM:79） | 同 S | 同 S |
| 参照 Δ | 原生 | 不适用 | 过门颗原生均值的 1%（OU:100 [C74]） | 含不可替换窗 | 场景等权 | 不适用 | 不适用 | 过门颗平均 | 固定 |

#### 4.5 AutoBot nuPlan 留出（只填定义，不取数，没开留出的私有记录）

| 量 | ①起点 | ②动作集 | ③窗范围与分母 | ④不可替换窗 | ⑤权重 | ⑥视图与自调 | ⑦门槛与出手率分母 | ⑧颗合并 | ⑨带与重抽 |
|---|---|---|---|---|---|---|---|---|---|
| B | 原生：C-med − S0，只报点值与计数，不配带（REG:238 [C75]） | 所有可评分窗从 S0 减所在 P10 层的修正（REG:58） | 全部合格评估窗；总体为至少一个合格评估窗的录制（REG:19 [C76]） | 也做校准 | 录制内窗口等权、日内录制等权、合格车日等权，再取三个系统的算术平均（REG:21 [C77]） | 不用特征 | 无门槛 | 三个系统算术平均（REG:21） | 不配带（REG:238） |
| W4 | N6 − C-med，主终点（REG:72 [C78]） | 一次前向主轴符号步（REG:62） | 全部合格评估窗 | 弃权或无合法动作的增量记 0（REG:21 [C79]） | 同 B | F0 岭预测（REG:62）；N6 是 dev 上 N1–N6 中收益最高者（REG:9 [C80]） | 数值门槛从 dev 原样移交，留出集不重取分位（REG:224 [C81]）；出手率分母见 N6 行 | 同 B | 名义 98.75%：城市分层的日级学生化重抽带与车辆 ID／日期双向聚类带（REG:101 [C82]） |
| W2 | S − N6，关键次要终点（REG:72） | 为本窗全部合法替换打分，取账本顺序首个最高分（REG:64 [C83]） | 同 W4 | 0（REG:21） | 同 B | S(F0) 是三个特征版本中收益最高者（REG:9）；α、λ、τ 自选（REG:64） | 同 W4 | 同 B | 同 W4 |
| W1 | S − C-med，描述量（REG:72） | 同 W2 | 同 W4 | 0 | 同 B | 同 W2 | 同 W4 | 同 B | 同 W4（REG:101） |
| C(F0)、CG(F0)、Sdonor(F0)、N1(F0)–N5(F0) | 不适用：登记里没有这些臂；N1–N5 只是 dev 上的候选（REG:9） | 不适用 | 不适用 | 不适用 | 不适用 | 不适用 | 不适用 | 不适用 | 不适用 |
| N6-1se | N6-1se − C-med，只报点值（REG:34） | 同 N6，在原 12 个门槛行中选（REG:123） | 全部评估窗零扩展（REG:207 [C84]） | 0（REG:207） | 同 B | 固定 N6 的 α*、κ*（REG:123） | U ≥ U* − SE（REG:123、125） | 同 B | 不配带（REG:34） |
| M1 | N6 − M1，描述（REG:121、127） | 固定 N6 出手窗和步长，方向改为完整 r̂（REG:121 [C85]） | 同 W4 | 0 | 同 B | 不重新调参（REG:121） | 沿用 N6 | 同 B | 两条名义 98.75% 带（REG:127） |
| M2 | M2 − C-med，描述（REG:121、127） | 用其他留出车日供体的 r̂，受体轴与幅度重新过门，无供体弃权（REG:121） | 同 W4 | 0 | 同 B | 不重新调参 | 重新过 N6 数值门（REG:121） | 同 B | 同 M1 |
| 事后上界 H | 原生 | 事后最优替换空间（REG:153 [C86]） | 登记里 H 只进跨种子相关 B1，没有登记 H 的均值 | 不适用 | 窗口等权（REG:153，相关用） | 不用特征 | 无门槛 | 种子对（REG:153） | 未登记带 |
| 供体比 | 未查到（全文找过“供体比”“照搬”“transfer”“placebo”，无） | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 |
| 照搬比例 T | 未查到（同上） | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 |
| S 出手窗内的均值 | 未查到；REG:145 的 A-S 在 S 自己的出手窗上平均合法动作，是另一个量 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 | 未查到 |
| S 出手率 | 不适用 | 同 W2 | 出手窗数／评估窗数，及出手指示的三级日等权均值（REG:143 [C87]）；原始动作率为出手数／实际评估窗数（REG:44 [C88]） | 计入分母，不出手 | 两种：原始与三级日等权（REG:143） | 同 W2 | 同 W4 | 同 B | 未登记带 |
| N6 出手率 | 不适用 | 同 W4 | 同 S；另报 N6 四类计数、全体分母比率和条件零投影率（REG:143） | 同 S | 同 S | 同 W4 | 同 W4 | 同 B | 未登记带 |
| 参照 Δ | 原生 | 不适用 | Δ = 3.1852250056378315 mm，dev 原生误差的 1%，是操作参照（REG:95 [C89]） | 不适用 | 不适用 | 不适用 | 不适用 | 不适用 | 固定 |

### 5. 响应表

统筹派给我的是四格：NDPNet、AutoBot、Wayformer、DenseTNT [C90]。四格都在 r3（13:07）交了：前三格在正文，DenseTNT 的表放在只有负责人账户可读的文件夹 [C91][C92]。“剩下三格”我手上没有未交的；第五个模型 MTR 归 MTR 会话。统筹若指别的格，点名即做 [N03]。

## 二、起止

- 第 0 步盘点：调用 #11758，15:27:21 开始 [C93][C94]。
- 表二：调用 #11786，15:46:33 至 15:47:24，退出码 0 [C26][C95][C96][C97]。写之前 /home 剩 526,934,142,976 字节 [C98]。
- DenseTNT 取回：调用 #11790，15:48:14 [C29]。
- 补件验收计划 e1ee4a6e 在第一次本机测试和 241 运行之前写定并记下摘要 [C99][N04]。
- 241 上跑的是 t2_01.py 003ff1d2，嵌在脚本里原样发出 [C108][C109]；DenseTNT 取回程序 65b875f8 [C110]。

## 三、验收（补件 01 的七行）

| 行 | 性质 | 结果 | 出处 |
|---|---|---|---|
| Y1 | 第 1 组能报出 1 | 四格 MUTANT1 都 DETECTED；把掩码清空的坏版本自检不过 | [C317][C320][C323][C24][C100] |
| Y2 | 第 2 组两种均值 | 造数测试过；正式输出 60 个合并行齐全 | [C101][C102] |
| Y3 | 第 3 组分母换了数要不同 | 三格 MUTANT2 都 DIFF；分母换错的坏版本自检不过 | [C408][C409][C410][C103] |
| Y4 | DenseTNT 不上标准输出 | 本机核输出通过 | [C102][C104] |
| Y5 | 不开真值、标签、标注 | 打开审计通过：25 个不同路径，都在六种允许的文件名里；多开 truth.json 的坏版本返回 4 | [C105][C106] |
| Y6 | 没有标志的格标明下界或汇总 | 表二“出手数的性质”一栏 | [C392][C393][C400] |
| Y7 | 输出齐全 | 本机核输出通过，512 行 | [C102] |

## 四、实际卡点

没有卡住 [N08]。取不到的栏都写进了表 [C23][C111]：S 的决策分数四格都没存；Wayformer 逐窗的 B、W3、N6_S0、S_S0 和出手标志没存；AutoBot 的 N6 只有汇总计数；DenseTNT 没有 N6 出手标志。表一里写“未查到”的有：S 出手窗内的均值（四格的代码里都没找到产出它的地方）、各格事后上界占原生误差的合并与带、Wayformer 的列构成与供体比定义、AutoBot nuPlan 留出的供体比与照搬比例。

## 五、剩余时间与下一步

- 尺子表这件做完了。下一件按统筹的先后：校准位移与做深第一批（便条 8b58f774），接着就做。时长没估。

## 六、要裁定的

没有要负责人裁定的。哪些并排比较要改读法，归主线总表（二）[C22]。

## 七、披露

1. **第 0 步盘点把 DenseTNT 的逐字段计数打到了标准输出。** 其中有一个字段的非空计数等于 DenseTNT 的 S 出手数。它进了 ssh 包装器的调用记录 #11758 和我本机的原始文件。我把原始文件挪进 `ruler_1225\dt_custody\`（普通文件夹，没加负责人专属权限），另做了一份去掉 DenseTNT 行的副本 [C107]，DenseTNT 那些行我没看。包装器日志里的那份还在。表二这次改成 DenseTNT 只进文件。
2. 第 0 步的本机测试 run01、run02 跑在那一步的验收计划之前；run03 是记录用的那次 [N05]。
3. 逐个打开了别的任务目录里点名的文件，没有递归检索：AutoBot 正式清单列的 dev35 womdr 文件、合同 R3、留出登记 v1.0、DenseTNT 入口和共用模块的本机副本。科研（10）的 `cl1303_keyan10_mainlines\paper` 一个文件夹做过一次不递归的列名和按词查（为找第五格的登记出处）[N06]。
4. 本轮没用工作流和多代理。

```claims
C01 | sha | T5\cl_mainline_ruler_audit_20261225\NOTE_TO_KEYAN11_RULER_SHEET_20261225.md | e18a3493a1324032b198af4f2d2920ee237ce0cedf0c4b896484a9f5a2bb40a8
C02 | sha | T5\cl1329_keyan11\ORDER_TONGCHOU_ITEM2_RULER_ORDER_20261225.md | cd9a6178e7a9e5c51a6d3edb3e6a41c7c643681432e331d9b1f5d8fc8049d0d8
C03 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ITEM2_RULER_ORDER_20261225.md | 7 | contains "统筹：尺子表这件排第二。"
C04 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ITEM2_RULER_ORDER_20261225.md | 16 | contains "做完接着排：尺子表"
C05 | line | T5\cl_mainline_ruler_audit_20261225\NOTE_TO_KEYAN11_RULER_SHEET_20261225.md | 39 | contains "表二是并列的补充读法，标“事后描述”"
C06 | line | T5\cl_mainline_ruler_audit_20261225\NOTE_TO_KEYAN11_RULER_SHEET_20261225.md | 29 | contains "合同 R3 写 S 在这类窗上增量为零"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 46 | contains "abstain/ineligible returns C-eval with increment zero"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 47 | contains "with ineligible baseline"
C09 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 207 | contains "TOT, INC, ACT, PF = {'baseline': Gc}, {}, {}, {}"
C10 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 279 | contains "tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]"
C11 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 357 | contains "te = np.flatnonzero((fold == a) & repl)"
C12 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 206 | contains "TOT, INC, ACT, PF = {'baseline': Gc}, {}, {}, {}"
C13 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 278 | contains "tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]"
C14 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 356 | contains "te = np.flatnonzero((fold == a) & repl)"
C15 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\readers39\cl298_core.py | 206 | contains "TOT, INC, ACT, PF = {'baseline': Gc}, {}, {}, {}"
C16 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\readers39\cl298_core.py | 211 | contains "te = np.flatnonzero((fold == a) & repl)"
C17 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\readers39\cl298_core.py | 278 | contains "te = r_idx[fold[r_idx] == a]"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 43 | contains "apply to all final windows, including ineligible ones"
C19 | line | T5\cl1329_keyan11\ruler_1225\t2_md_01_run01.txt | 1 | contains "SHARE NDP repl 3247 n 5858 ratio 0.554285"
C20 | line | T5\cl1329_keyan11\ruler_1225\t2_md_01_run01.txt | 2 | contains "SHARE AB repl 4972 n 5858 ratio 0.848754"
C21 | line | T5\cl1329_keyan11\ruler_1225\t2_md_01_run01.txt | 3 | contains "SHARE WF repl 3247 n 5858 ratio 0.554285"
C22 | line | T5\cl_mainline_ruler_audit_20261225\NOTE_TO_KEYAN11_RULER_SHEET_20261225.md | 40 | contains "哪些并排比较要改读法，归我判"
C23 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | 212 | contains "'acted_counts': {a: int(np.sum(res.acted[a])) for a in ARMS},"
C24 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 503 | contains "MUTANT1 DT DETECTED"
C25 | sha | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | d8581f8840d13476d31ba04f124446fec10df0a765ec5565b957d3804febb7e3
C26 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 502 | contains "DT_FILE 000b59be969dd47ec2040f3474c777785e142ae70c3d75667d5406cfaa53864c bytes 10792"
C27 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 507 | contains "DT_STAT 600 thsxw 10792"
C28 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 508 | contains "DIR_STAT 700 thsxw"
C29 | line | T5\cl1329_keyan11\ruler_1225\dt_custody\receive_live_run01.txt | 1 | contains ""n": 11790, "host": "10.4.42.241", "start": "2026-12-25T15:48:14+08:00""
C30 | line | T5\cl1329_keyan11\ruler_1225\dt_custody\receive_live_run01.txt | 1 | contains ""accepted": "000b59be969dd47ec2040f3474c777785e142ae70c3d75667d5406cfaa53864c", "bytes": 10792"
C31 | line | T5\cl_mainline_ruler_audit_20261225\NOTE_TO_KEYAN11_RULER_SHEET_20261225.md | 15 | contains "对象五格：AutoBot WOMD、Wayformer WOMD、DenseTNT、NDPNet、AutoBot nuPlan 留出"
C32 | line | T5\cl_mainline_ruler_audit_20261225\NOTE_TO_KEYAN11_RULER_SHEET_20261225.md | 17 | contains "每格每个进总表的量一行"
C33 | line | T5\cl_mainline_ruler_audit_20261225\NOTE_TO_KEYAN11_RULER_SHEET_20261225.md | 34 | contains "查不到的栏写“未查到”并写找过哪里，不猜"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 60 | contains "PCG64 seed 20261115"
C35 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd2\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 268 | contains "x=np.mean([[s[view][key] if key in fields else"
C36 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd2\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 297 | contains "P=[p for p in products if p["
C37 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd2\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 271 | contains "band,bad=draws.strict_band(draws.mean_draws(D,x,len(M))[0],"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 29 | contains "**F0-29** on eligible windows"
C39 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 41 | contains "Gate grid: +infinity"
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 55 | contains "H=max({0} union {g_R})"
C41 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 156 | contains "best = max(0., float(D.max())) if L else 0."
C42 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 5 | contains "MENU NDP 20261006 all median 156.0 max 7441 repl median 683.0 max 7441"
C43 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 344 | contains "ratio_of_means_draws(D,x,j0,common.PREFIX_ROWS)"
C44 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 340 | contains "point=(sn/u)/(sd/n) if sd else None"
C45 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd2\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 284 | contains "q=np.mean([(a/c)/(b/d) for a,c,b,d in"
C46 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 236 | contains "point = WR.ratio(WR.smean(num),WR.smean(den))"
C47 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 278 | contains "A98=draws.strict_band((x+y)/2,"
C48 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd2\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 235 | contains "S_action=swaps[j] if j>=0 else None,S_abstain=j<0,"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py | 11 | contains "writes into that view's dict N6_abstain (not result.acted["
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 61 | contains "Delta_W = 1% of passing seeds' mean all-final native Top-1 ADE in mm"
C51 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd2\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 261 | contains "delta=.01*np.mean("
C52 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 211 | contains "S_action=swaps[j] if j>=0 else None,S_abstain=j<0,"
C53 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 273 | contains "P=[p for p in products if p["
C54 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 247 | contains "band,bad=draws.strict_band(draws.mean_draws(D,x,len(M))[0],"
C55 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 237 | contains "delta=.01*np.mean("
C56 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\readings.py | 182 | contains "v = np.mean(np.stack([gains[s][x] - (gains[s][z] if z else 0.0) for s in p"
C57 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\joint_main.py | 214 | contains "gates = {s: bool(agg[s]['gate']['pass']) for s in SEEDS}"
C58 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | 206 | contains "band, bad = DR.strict_band(dm, 'A95')"
C59 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 80 | contains "D = (J[0] - J[1 + n_occ:]).reshape(14, L) if L else np.zeros((14, 0))"
C60 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 184 | contains "MENU AB 20261006 all median 309.0 max 3599 repl median 379.0 max 3599"
C61 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\item12.py | 119 | contains "point = (pt_num / pt_den) if (pt_num is not None and pt_den != 0) else"
C62 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\readings.py | 308 | contains "pool = (math.fsum(vals) / len(vals)) if npass >= 2"
C63 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 247 | contains "ratio: transfer mean / H-bar of the destination seed"
C64 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | 184 | contains "cols.append('S_F0_action_row')"
C65 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\joint_main.py | 223 | contains "delta_w = 0.01 * (math.fsum(Emean[s] for s in passers) / len(passers))"
C66 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\same_pass.py | 131 | contains "rows.append((model,'F0-36','mm',members,k,point,lo,hi,grade,"
C67 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\contrast.py | 30 | contains "if len(data)>=2:groups.append((tuple(data),np.mean(list(data.values()),axis=0)))"
C68 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\contrast.py | 34 | contains "boot=np.empty((20000,len(keys)))"
C69 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\contrast.py | 41 | contains "ci95=tuple(np.quantile(values,[.025,.975]))"
C70 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\parent.py | 18 | contains "np.random.PCG64(20261115)"
C71 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 363 | contains "MENU WF 20261006 all median 156.0 max 7441 repl median 683.0 max 7441"
C72 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\parent.py | 222 | contains "mean=group['mean_of_ratios'] if all(v['used']>4 for v in per.values()) else None"
C73 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\item7.py | 128 | contains "'ratio':avg(g)/H"
C74 | line | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\output.py | 100 | contains "mu*.01==mm"
C75 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 238 | contains "C-med − S0、N6 − S0、S − S0 三臂并列，按系统及三系统均值报点值与计数，不配带"
C76 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 19 | contains "总体为至少有一个合格评估窗口的 confirmation 录制"
C77 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "录制内窗口等权，同一合格车日内有合格窗口的录制等权，合格车日等权，再取三个系统的算术平均"
C78 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 72 | contains "主终点为 N6 − C-med"
C79 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "已登记的弃权或无合法动作在该臂相对有限 C-med 的增量记 0"
C80 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 9 | contains "N6 是六个一次前向变体 N1–N6 中收益最高者"
C81 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 224 | contains "数值门槛原样移交，留出集不重取门槛分位"
C82 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 101 | contains "均为名义 98.75%"
C83 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 64 | contains "取账本顺序的首个最高分"
C84 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 207 | contains "全部评估窗零扩展，弃权、强制弃权及不可替换窗的增量为 0"
C85 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 121 | contains "M1 固定 N6 的出手窗口和步长"
C86 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 153 | contains "各自的事后最优替换空间 H"
C87 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 143 | contains "对策略及匹配参照同时报出手窗数／评估窗数，以及全部评估窗的出手指示的三级日等权均值"
C88 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 44 | contains "原始动作率为档内出手数／实际评估窗数"
C89 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 95 | contains "Δ = 3.1852250056378315 mm"
C90 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_REJOIN_SCOPE_RESPONSE_TABLE_20261225.md | 13 | contains "你做四格：NDPNet、AutoBot、Wayformer、DenseTNT"
C91 | line | T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md | 1 | contains "AutoBot、Wayformer 模型响应表；DenseTNT 响应表另交"
C92 | line | T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md | 56 | contains "### 4. DenseTNT 模型响应表：算完了，数值不在本件"
C93 | line | T5\cl1329_keyan11\ruler_1225\l241\inv_01_call01_nodt.txt | 1 | contains "STEP host newslab-server-241 2026-12-25 15:27:21 +0800"
C94 | output | T5\cl1329_keyan11\ruler_1225\l241\inv_01_call01_nodt.txt | regex ^\[ssh_log\] #11758 host=10.4.42.241 rc=0 | exactly 1
C95 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 1 | contains "STEP host newslab-server-241 2026-12-25 15:46:33 +0800"
C96 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 510 | contains "DATE 2026-12-25 15:47:24 +0800"
C97 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 512 | contains "[ssh_log] #11786 host=10.4.42.241 rc=0"
C98 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 2 | contains "DF_HOME_AVAIL_BYTES 526934142976"
C99 | sha | T5\cl1329_keyan11\ruler_1225\ACCEPTANCE_PLAN_RULER_20261225_supp01.md | e1ee4a6e803f37426978f5487b6ce56ebeddb9083fd297f55537d033b92e5f3c
C100 | output | T5\cl1329_keyan11\ruler_1225\test_t2_01_run01.txt | regex ^V3 PASS SELFTEST FAIL 16/18 | exactly 1
C101 | output | T5\cl1329_keyan11\ruler_1225\test_t2_01_run01.txt | regex ^V2 PASS rc 0 lines 503 dt_on_stdout 0 | exactly 1
C102 | line | T5\cl1329_keyan11\ruler_1225\t2_check_01_run01.txt | 1 | contains "CHECK PASS lines 512"
C103 | output | T5\cl1329_keyan11\ruler_1225\test_t2_01_run01.txt | regex ^V4 PASS SELFTEST FAIL 15/18 | exactly 1
C104 | sha | T5\cl1329_keyan11\ruler_1225\t2_check_01.py | c37a35dff60de56a60dae447fb21d2f72e3cfbe717774fbd4e96f9ae7be428ac
C105 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 504 | contains "OPEN_CHECK PASS opened 25 distinct 25"
C106 | output | T5\cl1329_keyan11\ruler_1225\test_t2_01_run01.txt | regex ^V5 PASS rc 4 | exactly 1
C107 | sha | T5\cl1329_keyan11\ruler_1225\l241\inv_01_call01_nodt.txt | 9115a554e1dd99e63266bb1565b7626060b14ca093688536c4f36ef35e75a6cd
C108 | sha | T5\cl1329_keyan11\ruler_1225\t2_01.py | 003ff1d2220dc8cdf1d991cf58d08220a45e1e7c9e78ab133244d7fb6cced5fc
C109 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01.sh | 3 | contains "# Embedded program: t2_01.py sha256 003ff1d2220dc8cdf1d991cf58d08220a45e1e7c9e78ab133244d7fb6cced5fc"
C110 | sha | T5\cl1329_keyan11\ruler_1225\dt_custody\receive_ruler_dt.py | 65b875f831850e92028f54a09df4984e08cd4424a599e493687959a25390b2e8
N01 | nocode | 本件只读已存记录与代码，不改任何登记、正式数或服务器上的原件
N02 | nocode | 服务器删除规则：要负责人给出主机和路径的原话（CL1017 补件 25）
N03 | nocode | 我对“响应表剩下三格”的读法，交统筹核
N04 | nocode | 补件 01 的摘要在本会话工具记录里 15:46:14 记下，早于本机测试和 241 调用 #11786（15:46:33）
N05 | nocode | 第 0 步测试顺序见本会话工具记录：test_inv_01 run01、run02 先于那一步的验收计划，run03 在后
N06 | nocode | 检索范围自报：只逐个打开点名文件；对 cl1303_keyan10_mainlines\paper 一个文件夹做过一次不递归的列名与按词查
C111 | line | T5\cl1329_keyan11\ruler_1225\inv_dt_mask_01_run01.txt | 8 | contains "NDP_ONLY SIG $row/"F#-#"/"N#_abstain" bool=#"
C112 | line | T5\cl1329_keyan11\ruler_1225\inv_dt_mask_01_run01.txt | 12 | contains "NDP_ONLY SIG $row/"F#-#"/"S_eligible" bool=#"
N07 | nocode | 表二合并：三格三颗的窗集相同（JOINT_SUPPORT），所以“每窗先对三颗平均再对窗平均”与“三颗各自均值再平均”是同一个数；t2_01.py 按后者算
N08 | nocode | 卡点自述：本件没有因工具或权限停下；取不到的栏由记录的字段决定，见表一、表二和第 0 步结构对照
C300 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 4 | contains "CELL NDP SEED 20261006 GATE yes N 5858 REPL 3247"
C301 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 55 | contains "CELL NDP SEED 20261007 GATE yes N 5858 REPL 3247"
C302 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 106 | contains "CELL NDP SEED 20261008 GATE yes N 5858 REPL 3247"
C303 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 157 | contains "PASSING NDP 20261006 20261007 20261008"
C304 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 158 | contains "JOINT_SUPPORT NDP same_replaceable_set yes"
C305 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 183 | contains "CELL AB SEED 20261006 GATE yes N 5858 REPL 4972"
C306 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 234 | contains "CELL AB SEED 20261007 GATE yes N 5858 REPL 4972"
C307 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 285 | contains "CELL AB SEED 20261008 GATE yes N 5858 REPL 4972"
C308 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 336 | contains "PASSING AB 20261006 20261007 20261008"
C309 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 337 | contains "JOINT_SUPPORT AB same_replaceable_set yes"
C310 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 362 | contains "CELL WF SEED 20261006 GATE yes N 5858 REPL 3247"
C311 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 400 | contains "CELL WF SEED 20261007 GATE yes N 5858 REPL 3247"
C312 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 438 | contains "CELL WF SEED 20261008 GATE yes N 5858 REPL 3247"
C313 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 476 | contains "PASSING WF 20261006 20261007 20261008"
C314 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 477 | contains "JOINT_SUPPORT WF same_replaceable_set yes"
C315 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 NDP  | exactly 81
C316 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 NDP .* [1-9][0-9]*$ | exactly 0
C317 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 181 | contains "MUTANT1 NDP DETECTED"
C318 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 AB  | exactly 81
C319 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 AB .* [1-9][0-9]*$ | exactly 0
C320 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 360 | contains "MUTANT1 AB DETECTED"
C321 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 WF  | exactly 42
C322 | output | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | regex ^G1 WF .* [1-9][0-9]*$ | exactly 0
C323 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 500 | contains "MUTANT1 WF DETECTED"
C324 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 159 | contains "G2 NDP joint B all -0.065497186767211 repl 0.22069337018001964"
C325 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 338 | contains "G2 AB joint B all 6.5358443864414815 repl 5.799676795046692"
C326 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 478 | contains "G2 WF joint B all NA repl NA"
C327 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 160 | contains "G2 NDP joint W3 all 0.15947463123081335 repl 0.09510020754568903"
C328 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 339 | contains "G2 AB joint W3 all 6.821341588168241 repl 6.0288470165386725"
C329 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 479 | contains "G2 WF joint W3 all NA repl NA"
C330 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 161 | contains "G2 NDP joint W4 all 0.09353359881349589 repl 0.16874648039712317"
C331 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 340 | contains "G2 AB joint W4 all 15.406134165012304 repl 18.1514750479972"
C332 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 480 | contains "G2 WF joint W4 all 0.5875927554988515 repl 1.0600918884238595"
C333 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 162 | contains "G2 NDP joint N6_S0 all 0.028036412046284903 repl 0.3894398505771428"
C334 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 341 | contains "G2 AB joint N6_S0 all 21.941978551453786 repl 23.951151843043892"
C335 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 481 | contains "G2 WF joint N6_S0 all NA repl NA"
C336 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 163 | contains "G2 NDP joint W2 all 0.5030158272993407 repl 0.9075043782936675"
C337 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 342 | contains "G2 AB joint W2 all 1.20861750134694 repl 1.4239906120053043"
C338 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 482 | contains "G2 WF joint W2 all 1.4450808865979716 repl 2.607109280471487"
C339 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 164 | contains "G2 NDP joint W1 all 0.5965494261128366 repl 1.0762508586907906"
C340 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 343 | contains "G2 AB joint W1 all 16.614751666359243 repl 19.575465660002504"
C341 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 483 | contains "G2 WF joint W1 all 2.032673642096823 repl 3.6672011688953465"
C342 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 165 | contains "G2 NDP joint S_S0 all 0.5310522393456257 repl 1.2969442288708102"
C343 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 344 | contains "G2 AB joint S_S0 all 23.150596052800722 repl 25.37514245504919"
C344 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 484 | contains "G2 WF joint S_S0 all NA repl NA"
C345 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 166 | contains "G2 NDP joint B_minus_W3 all -0.22497181799802435 repl 0.1255931626343306"
C346 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 345 | contains "G2 AB joint B_minus_W3 all -0.2854972017267583 repl -0.22917022149198074"
C347 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 485 | contains "G2 WF joint B_minus_W3 all -0.4763842325905141 repl -0.21236868826381428"
C348 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 167 | contains "F0 minus C_eval all 0.2813953900560026 repl 0.5076729888968474"
C349 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 346 | contains "F0 minus C_eval all 8.846343986684316 repl 10.422743981093468"
C350 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 486 | contains "F0 minus C_eval all 0.9161302056931775 repl 1.6528151354944975"
C351 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 168 | contains "F0 minus C_eval all 0.30575062986485796 repl 0.5516129318596666"
C352 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 347 | contains "F0 minus C_eval all 14.305357781852095 repl 16.854542615866766"
C353 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 487 | contains "F0 minus C_eval all 1.0499027908389456 repl 1.8941578530134102"
C354 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 169 | contains "F0 minus C_eval all 0.20339186437305426 repl 0.3669447309816298"
C355 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 348 | contains "F0 minus C_eval all 9.942517549474134 repl 11.714253379891288"
C356 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 488 | contains "F0 minus C_eval all 0.5332601473909151 repl 0.9620689693304528"
C357 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 170 | contains "F0 minus C_eval all 0.11977348080037299 repl 0.21608655698447335"
C358 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 349 | contains "F0 minus C_eval all 9.687112796588737 repl 11.413336034275305"
C359 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 489 | contains "F0 minus C_eval all 0.8904573100379108 repl 1.6064979741922023"
C360 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 171 | contains "F0 minus C_eval all 0.11977348080037294 repl 0.21608655698447324"
C361 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 350 | contains "F0 minus C_eval all 9.690222185237765 repl 11.416999509477641"
C362 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 490 | contains "F0 minus C_eval all 0.8929432180742563 repl 1.6109828677175833"
C363 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 172 | contains "F0 minus C_eval all 0.10860379463265861 repl 0.195935025857134"
C364 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 351 | contains "F0 minus C_eval all 9.622707896802181 repl 11.337454316063392"
C365 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 491 | contains "F0 minus C_eval all 0.8827465806352267 repl 1.5925868399633998"
C366 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 173 | contains "F0 minus C_eval all 0.11657910991643845 repl 0.2103235065877722"
C367 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 352 | contains "F0 minus C_eval all 9.675266638495378 repl 11.399378915588478"
C368 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 492 | contains "F0 minus C_eval all 0.8758332741211251 repl 1.5801143578076842"
C369 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 174 | contains "F0 minus C_eval all 0.22640583918504134 repl 0.4084648617018701"
C370 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 353 | contains "F0 minus C_eval all 9.436948975966063 repl 11.118593544088734"
C371 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 493 | contains "F0 minus C_eval all 0.8751340612716856 repl 1.5788528891067244"
C372 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 175 | contains "G2 NDP joint N6-1se minus C_eval all 0.1144896574528092 repl 0.20655386922037458"
C373 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 354 | contains "G2 AB joint N6-1se minus C_eval all 14.888920262545232 repl 17.54209470997385"
C374 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 494 | contains "G2 WF joint N6-1se minus C_eval all 0.464397506959705 repl 0.8378320282629973"
C375 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 176 | contains "G2 NDP joint M1 minus C_eval all 0.12057682011041022 repl 0.21753588303257873"
C376 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 355 | contains "G2 AB joint M1 minus C_eval all 15.926105855525401 repl 18.764104606127876"
C377 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 495 | contains "G2 WF joint M1 minus C_eval all 0.7859240500891741 repl 1.4179067094001792"
C378 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 177 | contains "G2 NDP joint M2 minus C_eval all -0.6799887953625677 repl -1.2267860681348697"
C379 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 356 | contains "G2 AB joint M2 minus C_eval all -16.60325414305135 repl -19.56191930209067"
C380 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 496 | contains "G2 WF joint M2 minus C_eval all -0.630471782382333 repl -1.1374510936851576"
C381 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 178 | contains "G2 NDP joint H all 36.44045955380691 repl 65.74321283221462"
C382 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 357 | contains "G2 AB joint H all 75.10567529825613 repl 88.48934953684319"
C383 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 497 | contains "G2 WF joint H all 44.17243481156208 repl 79.69267727937499"
C384 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 53 | contains "G3 NDP 20261006 S kind exact acted 2397 all 0.40918402185046093 repl 0.7382198952879581 finite NA n 5858 nrepl 3247 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C385 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 54 | contains "G3 NDP 20261006 N6 kind exact acted 192 all 0.03277569136223967 repl 0.05913150600554358 finite 0.05913150600554358 n 5858 nrepl 3247 nfinite 3247 acted_outside_repl 0 acted_outside_finite 0"
C386 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 104 | contains "G3 NDP 20261007 S kind exact acted 698 all 0.11915329463980881 repl 0.21496766245765322 finite NA n 5858 nrepl 3247 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C387 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 105 | contains "G3 NDP 20261007 N6 kind exact acted 817 all 0.1394673950153636 repl 0.2516168771173391 finite 0.2516168771173391 n 5858 nrepl 3247 nfinite 3247 acted_outside_repl 0 acted_outside_finite 0"
C388 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 155 | contains "G3 NDP 20261008 S kind exact acted 1154 all 0.19699556162512802 repl 0.3554049892208192 finite NA n 5858 nrepl 3247 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C389 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 156 | contains "G3 NDP 20261008 N6 kind exact acted 654 all 0.11164219870262888 repl 0.20141669233138282 finite 0.20141669233138282 n 5858 nrepl 3247 nfinite 3247 acted_outside_repl 0 acted_outside_finite 0"
C390 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 179 | contains "G3 NDP joint S kind exact all 0.2417776260384659 repl 0.43619751565547676 finite NA"
C391 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 180 | contains "G3 NDP joint N6 kind exact all 0.09462842836007739 repl 0.1707216918180885 finite 0.1707216918180885"
C392 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 232 | contains "G3 AB 20261006 S kind exact acted 4230 all 0.7220894503243428 repl 0.8507642799678198 finite NA n 5858 nrepl 4972 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C393 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 233 | contains "G3 AB 20261006 N6 kind aggregate acted 2031 all 0.3467053601911915 repl 0.4084875301689461 finite NA n 5858 nrepl 4972 nfinite NA acted_outside_repl NA acted_outside_finite NA"
C394 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 283 | contains "G3 AB 20261007 S kind exact acted 3733 all 0.6372482075793786 repl 0.750804505229284 finite NA n 5858 nrepl 4972 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C395 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 284 | contains "G3 AB 20261007 N6 kind aggregate acted 2016 all 0.34414475930351657 repl 0.40547063555913115 finite NA n 5858 nrepl 4972 nfinite NA acted_outside_repl NA acted_outside_finite NA"
C396 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 334 | contains "G3 AB 20261008 S kind exact acted 3513 all 0.599692727893479 repl 0.7065567176186646 finite NA n 5858 nrepl 4972 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C397 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 335 | contains "G3 AB 20261008 N6 kind aggregate acted 1738 all 0.29668828951860704 repl 0.3495575221238938 finite NA n 5858 nrepl 4972 nfinite NA acted_outside_repl NA acted_outside_finite NA"
C398 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 358 | contains "G3 AB joint S kind exact all 0.6530101285990667 repl 0.769375167605256 finite NA"
C399 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 359 | contains "G3 AB joint N6 kind aggregate all 0.32917946967110506 repl 0.3878385626173237 finite NA"
C400 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 398 | contains "G3 WF 20261006 S kind lower_bound acted 1015 all 0.17326732673267325 repl 0.3125962426855559 finite NA n 5858 nrepl 3247 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C401 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 399 | contains "G3 WF 20261006 N6 kind lower_bound acted 1352 all 0.23079549334243768 repl 0.416384354789036 finite NA n 5858 nrepl 3247 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C402 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 436 | contains "G3 WF 20261007 S kind lower_bound acted 1446 all 0.24684192557186754 repl 0.4453341546042501 finite NA n 5858 nrepl 3247 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C403 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 437 | contains "G3 WF 20261007 N6 kind lower_bound acted 1710 all 0.2919085011949471 repl 0.5266399753618725 finite NA n 5858 nrepl 3247 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C404 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 474 | contains "G3 WF 20261008 S kind lower_bound acted 965 all 0.16473199044042336 repl 0.29719741299661223 finite NA n 5858 nrepl 3247 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C405 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 475 | contains "G3 WF 20261008 N6 kind lower_bound acted 1491 all 0.25452372823489244 repl 0.45919310132429936 finite NA n 5858 nrepl 3247 nfinite NA acted_outside_repl 0 acted_outside_finite NA"
C406 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 498 | contains "G3 WF joint S kind lower_bound all 0.19494708091498802 repl 0.3517092700954727 finite NA"
C407 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 499 | contains "G3 WF joint N6 kind lower_bound all 0.2590759075907591 repl 0.46740581049173596 finite NA"
C408 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 182 | contains "MUTANT2 NDP DIFF"
C409 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 361 | contains "MUTANT2 AB DIFF"
C410 | line | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | 501 | contains "MUTANT2 WF DIFF"
```
