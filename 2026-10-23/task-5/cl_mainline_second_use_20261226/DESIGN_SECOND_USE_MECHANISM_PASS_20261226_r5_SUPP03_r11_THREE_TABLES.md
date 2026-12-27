# 设计页第五版补充 03 第十一版（签字稿）：对手补上没出手的窗，再用借来的菜单查好处从哪来

Tier 3 - 随第二次读真值一起量，读完不能再加项；恢复途径：放行之前都能改，本件不批读取 [N01]。
Action: none
写于 2026-12-27 21:34，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。**接替补充 03 第十版，前十版都作废，执行方照这一份** [C01][N01]。不含 DenseTNT 与 MTR 的数 [N01]。补充 02 第九版已签，一字不动 [C02][N01]。

## 一　回答四个问题

1. “底加本窗”比“底”好的那几毫米，直接修正看着答案重调权重，再在自己没出手的窗上补一次，能追回多少？剩多少？（记账表） [N02]
2. 直接修正没出手的那些窗上，换成别窗的菜单，好处还在不在？（记账表旁的一行，新加） [N02]
3. 换对象挪动输出的动作，直接修正模仿得出来吗？模仿不出的，朝不朝着剩下的误差？（表一） [N02]
4. 菜单压到七个代表，事后上界保得住，S 的收益保不保得住？（表二，不变） [N02]

“底”是补充 02 配好的三路直接修正，“底加本窗”再加进 S，“底加借来”加的是 S_donor [C03][N02]。

## 二　比第十版改了什么

1. **对手二换掉。** 第十版让对手二在每个窗都用独立的 C(F0)。Codex 指出两处，我核过都对 [C05][C06][N02]：
   - C(F0) 与 CG 各自选岭强度和倍率 [C07]。加进 C(F0)，换掉的不只是门 [N02]。
   - 他的例 A 里，S 从没在新的窗上出手，对手二也追平了 [C08]。
   - 改成：只在没出手的窗上补，补的是 CG 自己那一份、只去掉门的修正 [C09][N02]。例 A 就不再追平 [C10]。
2. **“好处来自多出手”这句话删掉。** 第十版第八节这么写，与它自己的读法表相矛盾 [C11][C12][N02]。追平或追不平，都不说明好处从哪来 [N02]。是我的错 [N01]。
3. **追不回拆成两截：** 没出手的窗、出过手的窗。照 Codex 的式子 [C13][N02]。
4. **好处从哪来，交给借菜单那一行。** 这一处是我加的。把补充 02 的己行按同一批窗拆成两截，不多拟合 [C04][N02]。为什么 Codex 那一笔不够，见第四节 [N02]。
5. **判正改成三种状态，** 左端一律用可行下界，右端用 60 套加 1 套 [C14][N02]。第十版随件程序用了求解器停下来的值，又只取了 40 套 [C15][N01]。是我的错 [N01]。
6. **瞄准附一个宽度。** 最好的修正若把某一帧补得一丝不差，那一帧的方向就不定，瞄准跟着不定 [C16][N02]。
7. **删掉“可以先算，不等放行”。** 位移要用学出来的权重，权重是用标签学的 [N02]。所有量都在获准的那一次读取里形成 [N02]。
8. **口径更正。** 第十版正文写 C(F0) 用在每个窗上，造数程序里那两列只在没出手的窗上非零 [N03]。那张表的数对应的是本版的定义，不是第十版的正文 [N03]。是我的错 [N01]。

## 三　量什么

范围、平均与配对带照第五版设计：四个已读的 WOMD 格，可替换窗，三颗在场景内平均，场景配对重抽 2,000 次 [N02]。

**没出手的窗：** 某颗模型在某个窗上，CG(F0) 与 N6 的出手标记都是“否”。照标记分，不照增益是不是零 [N02]。

**记账表** [N02]
- B、V：补充 02 里“底”与“底加本窗”的误差，原样取用。甲 = B − V，点值与带照已签的做法 [C17][N02]。
- **第一步，重调权重。** 每颗、每个速度组，看着答案配一套权重，五折共用。手里五列，都是部署时执行的位移：三路直接修正（CG 两轴、N6），正负都行；底；“底加本窗”里直接修正那一截，后两列的权重不小于零 [N02]。误差记 B₁ [N02]。
- **第二步，补出手。** 没出手的窗上，五列都是零，怎么配都是零。在这些窗上另给两列：p_G 的两轴，正负都行，每颗每速度组一套权重，五折共用 [N02]。p_G 是第五版已经定义、已经要算的量：CG 在该外折选中的岭强度与尺度，只是不过门 [C09]。
- 两批窗没有共用的列，所以分开各解一道小题；出过手的窗沿用第一步的解 [N02]。
- **一行四笔** [N02]：
  - 甲 = 重调追回 + 补出手追回 + 追不回（没出手的窗） + 追不回（出过手的窗） [N02]。
  - 重调追回 = B − B₁ [N02]。
  - O = 没出手的窗上，“底加本窗”比校准输出一共降了多少，除以全部可替换窗数 [N02]。O = 补出手追回 + 追不回（没出手的窗） [N02]。
  - 追不回（出过手的窗） = B₁ − V − O [C13][N02]。
  - **主读：后两笔相加，记“追不回”，** 带正负号 [N02]。
- 旁边另报 B₁ − V（门照部署时的开关）与 B₅ − V。B₅ 是按折的对手：三路直接修正，加没出手的窗上那两列，每颗、每折、每速度组各配一套，正负都行，报点值 [N02]。
- **己行拆两截（新加）** [N02]：
  - 己 = “底加借来”的误差 − “底加本窗”的误差 [C04][N02]。S_donor 的先验、打分、选参规则都与 S 相同，换掉的是菜单，参数按它自己的重选 [C18][C52][N02]。
  - 按没出手、出过手拆成两截，分母都是全部可替换窗，各报点值与配对带，用同一批抽号 [N02]。逐窗误差补充 02 本来就存 [C17][N02]。
- **下端，两头夹。** 三个量各做一遍：追不回、追不回（出过手的窗）、B₁ − V。用甲的那一批 2,000 次抽号，拟合只做一遍 [N02]：
  - **左端**：每一抽都让对手看着这一抽重调，取它误差的可行下界，减去 V 在这一抽的误差；2,000 个差取 2.5% 分位 [N02]。
  - **右端**：左端最靠下的 60 抽，把调出来的权重，连同点值那一套，逐套固定住，各出一条配对带，取最低的下端 [N02]。
  - 整族里最低的下端夹在两者之间 [N02]。
- **放宽倍数**：点值 ÷（点值 − 下端），追不回用左端。判正的行都报，写明是单条的带还是同时带 [N02]。

**表一　瞄准与差额** [N02]
- S、CG(F0)、C(F0)、N6、S_donor：瞄准量、差额、净收益、平均位移；S 减 CG 拆成瞄准量之差与差额之差 [N02]。
- **加一行：“底加本窗”对着三种重调的对手**（重调；重调加补出手；按折），各四个数：追不回、瞄准、差额、新动作 [N02]。
  - **瞄准**：V 的位移在性质 24 那个可行方向上的平均投影，附求解缺口。旁边报**宽度**：对手的剩余误差不到 0.01 毫米的帧上，V 与对手位移之差的长度，乘二、除以总帧数 [N02]。差额 = 瞄准 − 追不回 [N02]。
  - **新动作**：V 的位移离这一族最近还差多少毫米，按平均长度配，不看评价真值 [N02]。对着第二种对手的，分没出手、出过手两截 [N02]。
  - 作描述，不出带 [N02]。

**表二　七个代表够不够** [N02]
- 全菜单 A 与“不动加七个代表” R 各报：校准菜单的事后上界 H、S 的收益；S 的先验、步长、门槛不动，在 R 里重选、重新过门 [N02]。
- 主读：L_S = S 少赚的毫米；Q = (H_R ÷ H_A) × S_A − S_R [N02]。比值在每次重抽里一起算；H_A 为零的抽次记“无定义”并报次数 [N02]。
- L_S 拆成两截：把原选择换成最近代表的收益变化，加上从最近代表到实际重选的变化 [N02]。
- 描述：选中的动作在代表里的比例、到最近代表的距离、关门的窗数 [N02]。

## 四　为什么站得住

**一，两头夹。** 固定这批抽号 [N02]。
- 每一抽里，可行下界不高于任何一套权重的误差。逐抽都低，分位数也低。所以左端大于零，这一族每一套权重的下端就都大于零 [C19][N02]。
- 右端用的是一套真实存在的权重。右端不大于零，它自己就是反例 [N02]。
- 左端是逐抽重调之后那个分位数的下界，每一抽都解得一丝不差时才取等 [C20][N02]。第十版写成“其实就是”，写过了 [N01]。
- 夹着零，两个数都报，话说到“试过的都没追上”为止 [N02]。

**二，补出手为什么要分窗。** 没出手的窗上，三路直接修正、底、“底加本窗”的直接部分都是零。任何重调都动不了这些窗，S 在那里的收益整笔落进 B₁ − V [C13][N02]。只在这些窗上给对手补一列，出过手的窗一点不受影响，两笔账就分得清 [N02]。

**三，追不回答不了“好处从哪来”，借菜单那一行能答。**
- Codex 的例 B：S 照着直接修正的样子挪，开不开门只看一个先验标记，不看菜单。对手二还是追不上，差 0.25 [C21]。所以追不回为正，不等于看出了本窗的东西 [N02]。
- 他的 O 也答不了：造数里 S 没有任何本窗信息，甲误过的 48 批，O 全是正的 [N03]。门开得多，加上甲已经挑过一遍，就足够让它为正 [N02]。
- **借菜单答得了。** 先验、打分、选参规则全一样，只换菜单 [C18][C52]。例 B 里 S 的动作不靠菜单，换了菜单也一样，这一行就是零 [N02]。造数里，没有本窗信息的 300 批，没出手那一截误报 11 批，名义约 8 批；本窗信息为 0.2、0.3 的两个世界，200 批里查出 188 批 [N03]。同样的 200 批，追不回的左端查出 135 批 [N03]。
- **学生那两行答不了，** 我试过。照例 B 造的世界里，门按一个先验特征硬开，学生只学到 S 位移的四成，24 批里丁行有 19 批判正，可那里没有半点本窗信息 [N03]。所以丁、乙两行为正，不拿来说来源 [N02]。补充 02 本来也没有这样写 [C22]。

**四，一条链：追不回 ≤ 瞄准 + 求解缺口，瞄准 ≤ 新动作** [N02]。

u 是目标减校准输出。K 是对手手里那几列能配出的全部位移，K 到 u 的最短平均距离就是对手的误差。v 是“底加本窗”的位移。z 是每帧长度不超过一的方向，与正负都行的列内积为零，与权重不小于零的列内积不大于零 [N02]。

- **左边。** 对手的误差 = ⟨z, u⟩ + 求解缺口；V 的误差不小于 ⟨z, u − v⟩。相减，追不回不超过 ⟨z, v⟩ + 求解缺口 [C23][N02]。
- **右边。** K 里任何一个 y，⟨z, y⟩ 不大于零，所以 ⟨z, v⟩ ≤ ⟨z, v − y⟩ ≤ E|v − y|，y 取最近的 [N02]。
- **两批窗各成一条链。** 在每一批窗上分别成立，加起来也成立 [C24][N02]。
- **K 里没有别的、就是“不动”时，三个数就是 D、g 和位移的平均长度。** 冻结的 g − B ≤ D ≤ g [C25] 是它的特例 [N02]。
- **新动作这个上限改不小了（Codex 推的）。** 固定各路输出，不看目标：目标落在 v 上时，追不回就等于新动作 [C26][N02]。目标若限定为开得出来的轨迹，等号未必取得到 [N02]。
- **宽度为什么要报。** Codex 的例子里，两个方向都可行、缺口都是零，瞄准一个是 0，一个是 0.667 [C16]。照本版报，是 0.333，宽度 0.667，两个都盖得住 [C27]。
- 随机造 2,000 组解到最优，两处都没有越界，求解缺口最多 8e-5 毫米 [C28]。
- **三个数把“为什么没多赚”分成三种** [N02]。新动作接近零：换对象是直接修正的另一种写法。新动作大、瞄准小：动作是新的，没有对准。瞄准大、追不回小：对准了，收益被路上的几何抵掉 [N02]。瞄准加减宽度若跨了两种，就不归类 [N02]。
- 论文可用的一句：On the same windows, what a swap adds beyond the best re-tuned output correction is at most its aim at the residual that correction leaves, which is at most the distance from the swapped forecast to anything the corrections can produce; the last quantity needs no evaluation labels, and no valid bound that ignores the target can be lower [N02].
- **分量放在哪里。** 证明用到的是三角不等式和凸对偶，审稿人几行就能看懂，不说数学新 [N02]。要说的是它量出了什么：同一条链从管一次替换，变成管一整族对手，每一格给出三个毫米数；再加一行，说这些好处有多少要靠本窗的菜单 [N02]。算不算首次，写论文前先查新 [N02]。

**五，带管到哪里。** 带把学好的权重和各臂输出都固定住，与补充 02 的甲行同一个限定 [C29][N02]。折与折的训练互相牵连，会让带偏窄：照真实嵌套程序整条重训的造数里，点值的散布是带内标准误的 1.1 到 1.6 倍 [N03]。真实格是多少，没有量 [N05]。所以判正的行都报放宽倍数 [N02]。交叉拟合的带偏窄是已知的事（Bates、Hastie、Tibshirani，JASA 2023） [N06]。

**六，为什么主读共用一套权重。** 部署到新窗上的规则，每颗每速度组有一套权重 [N02]。按折各配一套，把看答案的自由度放大五倍，造数里靠看答案追回的，从 0.48 毫米涨到 1.57 毫米 [C30]。

## 五　造数里的成绩 [N03]

除第二列，都在甲过的批里数。每批 600 次抽号 [N03]。

| 世界 | 甲过 / 批数 | O 为正 | 追不回：点值为正 / 左端大于零 | 借菜单：没出手那一截的带大于零 |
|---|---|---|---|---|
| **S 没有本窗信息：** 两边的门都在训练折上自己选 | 16 / 100 | 16 | 2 / 0 | 0 |
| 同上，先验更强 | 4 / 100 | 4 | 2 / 0 | 0 |
| 同上，替换挪得更远 | 28 / 100 | 28 | 6 / 0 | 5 |
| 直接修正的门硬关八成，S 每窗都动 | 40 / 40 | 40 | 1 / 0 | 没有量 |
| 两边同一个门 | 0 / 60 | 0 | 0 / 0 | 没有量 |
| **S 有本窗信息：** 门各自选，信息 0.2，好处 1.99 毫米 | 97 / 100 | 97 | 97 / 40 | 88 |
| 同上，信息 0.3，好处 3.51 毫米 | 100 / 100 | 100 | 100 / 95 | 100 |
| 两边同一个门，好处 1.03 毫米 | 45 / 60 | O 约为 0 | 44 / 7 | 没有量 |
| 同上，1.89 毫米 | 58 / 60 | O 约为 0 | 58 / 40 | 没有量 |

- **三个数各管各的** [N02]。第三列分不出两种世界，第四列分得出但严，第五列最省力 [N03]。
- 直接修正每窗都动的世界里，没有“没出手的窗”，本版与第十版定义相同，成绩照第十版第五节 [C31][N02]。
- 出过手那一截的左端很严：两边各自选门、有本窗信息的 200 批里，放行 1 批 [N03]。所以它不放行，不当成“没有” [N02]。
- 第十版的左端用停下来的值，这里换成可行下界，有信息的那两行放行数从 43、95 变成 40、95 [C32][N03]。

## 六　怎么读（写在结果之前，逐格读）

“甲过”指补充 02 甲行的带在零以上 [N02]。

**先定状态** [N02]：对手误差的可行下界减 V 大于零，记“仍落后”；对手某一套真实权重的误差减 V 不大于零，记“追平”；两头都不满足，记“数值没分清”，报两个数 [C33][N02]。

| 看哪里 | 论文能写 [N02] |
|---|---|
| 甲过，追不回的左端大于零 | 加入本窗替换再降 x 毫米。固定这批窗和各臂执行的位移，直接修正看着答案重调权重，在自己没出手的窗上再补一次整段修正，最多追回 y 毫米，至少还落后 z 毫米。场景重抽 2,000 次，每次都让它们重调，至少 97.5% 的抽次里仍落后 |
| 甲过，追不回仍落后，左端不大于零 | 前两句照写，写出左右两端；重抽那一句**不写**。B₁ − V 的左端若大于零，可写：门照部署时的开关，怎么重调权重都追不上，至少 97.5% 的抽次里仍落后 |
| 甲过，追不回为追平，B₁ − V 仍落后 | 写：直接修正补上没出手的窗，在这批窗上能达到同样的误差。**不写**“好处来自多出手” |
| 甲过，B₁ − V 也追平 | 照写甲。旁边写明：没有超出对手自己的欠账。**不写**“本窗没用”，**不写**“甲误报” |
| 追不回（出过手的窗），左端大于零 | 加一句：在直接修正自己也出手的窗上，重调到最好也还落后 z 毫米，这一截与谁的门开得多无关 |
| 追不回（出过手的窗），其余 | 照报数，不读 |
| **己行，没出手那一截，带在零以上** | 写：直接修正没出手的窗上，先验、打分、选参规则都不变，把菜单换成别窗的，少降 x 毫米。甲也过时，可接一句：这 x 毫米要靠本窗的菜单 |
| 己行，没出手那一截，带含零 | 写“没有分出”。**不写**“好处来自门开得多” |
| 己行，没出手那一截，带在零以下 | 照报：借来的菜单更准 |
| 己行，出过手那一截 | 同样三种读法 |
| 追不回为追平，己行没出手那一截为正 | 两句都写，不矛盾：好处要靠本窗的菜单，但直接修正补一次也能到同样的误差 |
| 追不回仍落后，己行没出手那一截含零 | 两句都写：直接修正追不上；是不是本窗菜单给的，没有分出 |
| 甲含零 | 四笔照报，不读。己行与表一照报 |
| 左端不大于零，右端大于零 | 写：试过的 61 套重调权重，下端都在零以上；整族没有证到。**不写**“没有哪一套追得上”，也**不写**“有一套追得上” |
| B₅ − V | 仍落后：加一句，各折各配一套也追不上，限这批窗。追平而追不回仍落后：句子里必须带“五折共用一套权重”（Codex 的五折例：+0.0545 对 −0.0014） [C34] |
| 重调追回、补出手追回 | 照报，写明含看答案的便宜。**不写**“对手没配好 y 毫米” |
| 新动作与瞄准 | 照报毫米数。写“超出这几路直接修正能表达的范围”，把是哪几路写出来。不另设界线 |
| 追不回为正 | **不写**“候选带来了先验之外的信息”，**不写**“这一截全是换对象挣的” |
| 放宽倍数 | 判正的行都写。一句话用哪条带判的，就用哪条带的倍数 |
| Q 的下端大于零，且 S_A 的带在零以上 | 压到七个代表，S 保住的份额低于事后上界；事后上界不能单独用来判菜单够不够。**不写**“挑得更差”或“删掉了最有信息的对象” |
| Q 含零；L_S 接近零 | 没有分出，手例进附录；照报数与带，**不写**“几乎不变” [N02] |

凡是出带的行，写明带固定了学好的权重与各臂输出，不含重新训练的起伏 [N02]。几格成立写几格，四格之外不外推；MTR 是否加入另定 [N01]。

## 七　性质

每条的合格例与该拒例，除 31 外都已跑过；31 的手例是笔算 [N03]。24 到 30 的手例，随件的核算程序从头重出，纯 numpy [C35][C36][C37][N03]。

| # | 性质 | 护的是什么 | 该失败的例子 |
|---|---|---|---|
| 21 | 逐窗逐颗：H_A ≥ S 的收益，H_A ≥ H_R，H_A ≥ 0。两份菜单的上界都独立穷举，不看 S 开没开门 [N04] | 菜单完整，含不动 | 漏掉不动；先对三颗平均再取最大；关门的窗把 H_R 记零，Q 从 +7/80 变成 −1/16 [N03][N04] |
| 22 | 代表的编号与零模型程序相同；选中的动作在代表里时，重选后决策不变 [N04] | 代表、分数、门槛没有换 | 从位移最小的起选；在代表上重调门槛 [N03][N04] |
| 23 | 最近代表另写一段独立穷举，核编号与距离：三十帧平均距离，含不动，编号小的优先；两截各自核金额，总和作第二道 [N04] | 最近代表没有取错 | 漏掉“不动”：两截从 1、0 变成 −3、4 [N03][N04] |
| 24 | **下界要真的可行：** 逐帧方向长度不超过一，与正负都行的列内积为零，与权重不小于零的列内积不大于零。正负都行的列先化成互相垂直再投影。点值的上下界相差不超过 0.001 毫米；每一抽也取可行下界，相差超过 0.001 毫米的抽次换起点重解，仍超过的报次数 [N04] | 判正有凭据 | 两列 (1, 0)、(1, 1e-8)，目标 (0, 1)，能配到零误差：求解器返回 0.99995，不垂直化就投影会给出接近 1 的假下界 [C38]，照本条是 3e-17，记“数值没分清” [C39][N04] |
| 25 | 记账手例。两折各一窗，目标 (2, 1)、(0, 1)，直接修正 (1, 0)；底的位移 (0, 0)、(2, 0)；底加本窗的直接修正都是 (1, 0)，S 那一截都是 (0, 0.5)。得甲 1.11803 = 0.82185 + 0.29618 [C40][N04] | 几笔账、正负没有写反 | 底那一列允许为负：追不回变成 −0.11803 [C41][N04] |
| 26 | 把 S 那一截设为零，追不回不大于零。手例：直接修正那一截 (2, 0)、(0, 0)，得 0 [C42][N04] | 剩下的归换对象 | 对手少拿那一列，得 +0.41421 [C42][N04] |
| 27 | 左端不高于右端，逐格核；高了就是程序写错。第九版的反例，两端都不大于零；把 V 的误差统一减 0.025 毫米，两端都大于零 [C43][N04]。重解只在同一次读取的内存里做，不重新读标签 [N04] | 左端真的是下界 | 对手每一抽都能追平、求解器每次停在 −0.9999：用停下来的值，两端都是 +0.000048，会放行；用可行下界，左端 −0.048 [C44][N04] |
| 28 | 逐块 B₁ ≤ B；补出手以后的误差 ≤ B₁；B₅ ≤ 补出手以后的误差；容差 0.001 毫米。训练降幅不超过 1e-6 毫米就继承底，照补充 02 [C45][N04] | 求解与报数同一个目标、同一套平均 | 三个窗误差 0、0、3，底不动得 1：按平方误差求解得 1.33333；第三窗算成三倍重得 1.99970 [C46][N04] |
| 29 | 链：追不回 ≤ 瞄准 + 求解缺口，瞄准 ≤ 新动作，两批窗各核一遍。性质 25 的手例，得 0.29618 ≤ 0.35355 ≤ 0.50000，宽度 0 [C47][N04] | 方向、正负、位移没有拿错 | S 那一截正负取反，瞄准变成 −0.35355 [C47][N04] |
| 30 | 补出手手例，Codex 的两个。例 A：甲 1/3，补出手 0，追不回落在出过手的窗上，1/3 [C10]。例 B：甲 1/4，补出手 0，追不回落在没出手的窗上，1/4 [C21][N04] | 补的列只进没出手的窗；两截没有对调 | 每个窗都给 C(F0)：例 A 的追不回变成 0 [C51][N04] |
| 31 | 己行两截相加等于己行，每次抽号里也成立；掩码用 CG(F0) 与 N6 的出手标记。手例：两窗目标都是 1，第一窗两路都没出手，本窗替换给 1，借来的给 0；第二窗 CG 给 1。己 1/2，没出手那一截 1/2，出过手那一截 0 [N04] | 两截的窗没有分错 | 掩码对调：0 与 1/2。用增益是不是零去分窗：出手而增益为零的窗会分错 [N04] |

长度平滑（ε = 0.001 毫米）用在求解里，报数用原误差 [N02]。

**登记时带上一条，不改补充 02** [N02]。补充 02 要求学生先过一个造数世界：替换只是先验换个说法 [C48]。请让那个世界里 S 的门由一个先验特征硬开。学生过不了，丁、乙两行照补充 02 自己的规矩不读 [C48][N02]。

## 八　它值不值

- **作用：** 审稿人会问三句：是不是直接修正没调好？是不是你们的门开得多？那点好处真是本窗菜单给的吗？四笔账答前两句，己行那两截答第三句 [N02]。
- **会改什么：** 第三项审计能写到哪一句 [N02]。追不回仍落后，写“重调加补出手也追不上”；己行没出手那一截为正，写“其中 x 毫米要靠本窗的菜单”；两样都没有，这一项就停在甲行 [N02]。机制审计的 D ≤ g，从管一次替换，做深成管一整族对手的一条链，最后一环不看目标，而且改不小了 [N02]。
- **花费：** 不多读真值，不训练，不占卡 [N02]。己行那两截零拟合。补出手多两列的小题，全尺寸造数量过，四道小题解一遍并出下界 0.4 秒，2,000 抽一格一个核 13 分钟 [C49]；Codex 的机器上一轮慢七倍多，照此约一个半小时 [N03]。
- **不做会丢什么：** 读完就关，再补要第三次用真值 [N02]。
- **还答不了的：** 中间的门槛没有逐个试；N6 的门没有单独打开；借来的菜单若本来就不合身，己行为正也可能是不合身，所以话只说到“本窗的菜单” [N02]。
- **若要砍：** 砍表二 [N02]。
- **什么情况才再改：** 程序写错，或有人在同一批窗、同一批抽号上算出判错的例子。别的意见改措辞 [N01]。

《D 与 g 做深》的六条改正照第一版第五节，仍有效 [C50][N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体仍是现行版 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md 早已作废，作出处用 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md 由本件接替 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 已签，现行版 [N01]
SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 冻结件，文件名保留候选字样 [N01]

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md | 3f840ce0e47efcffb85c73ddaa187c6d02b0dd4bd1080fc9e08a1a646b7c468e
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C03 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 43 | contains "底加借来"
C04 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 74 | contains "必须是本窗的菜单吗"
C05 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 7482d60adc8cf2600950db4f74da99948efdac9694729734e6514d63aa71f34b
C06 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 43 | contains "C 与 CG 分别选择岭强度、倍率"
C07 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 224 | contains "chC = Q.select_lam_alpha(cC)"
C08 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 37 | contains "对手二可用 2G+N−C 精确追平"
C09 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 32 | contains "整段修正不出手的窗上，p_G 照同一岭强度与尺度算，不过门"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 3 | contains "left over where they had moved 0.3333"
C11 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md | 159 | contains "好处来自多出手"
C12 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md | 120 | contains "分不开是本窗的信息"
C13 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 16 | contains "=(B_1-V)-O_Z"
C14 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 57 | contains "只有 d−V>0 才说仍落后"
C15 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 59 | contains "第 41 行取 40 加 1 套"
C16 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 74 | contains "瞄准量却可以为 0 或 2/3"
C17 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 52 | contains "逐窗存五份误差"
C18 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 15 | contains "S_donor: source = first_donor(w)"
C19 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 51 | contains "Q_{.025}(\ell_j)"
C20 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 53 | contains "逐抽解精确时取等"
C21 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 4 | contains "left over there 0.2500"
C22 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 82 | contains "替换带来先验没有的信息"
C23 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 70 | contains "R=\langle z,v\rangle"
C24 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 72 | contains "分开的两部分对偶缺口均非负"
C25 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 27 | contains "Identity and bound."
C26 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 62 | contains "M 是最紧的一致上界"
C27 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 6 | contains "aim 0.3333, width left open 0.6667"
C28 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 8 | contains "gap at most 8.0e-05 mm"
C29 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 83 | contains "带是把权重固定后重抽的"
C30 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 17 | contains "won back by one common set 0.479, by one per fold 1.570"
C31 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md | 96 | contains "直接修正每窗都动，S 没有本窗信息"
C32 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md | 101 | contains "98 / 43"
C33 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 57 | contains "标数值未定"
C34 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 15 | contains "left over against one common set 0.05445, against one set per fold -0.00137"
C35 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.py | 79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f
C36 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\chain_and_floor_check.py | 38f5b1ee65a246c3a77e23c1fc46f7707253a38d72e28aa2afb2f4366a2de86c
C37 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.py | bcbb63135e7526feadb222c393b379e0a494cc978a5cb05b52f1277252b89b75
C38 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\records\bracket.txt | 5 | contains "raw z.u 0.9999994999503727"
C39 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 11 | contains "bound 3.2e-17"
C40 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 10 | contains "gain 1.11803 = won back 0.82185 + left over 0.29618"
C41 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 11 | contains "left over -0.11803, the same as one weight per fold -0.11803"
C42 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 12 | contains "left over 0.00000; must fail, that part not given to the opponent: 0.41421"
C43 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 15 | contains "left +0.012486, right +0.012496"
C44 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 13 | contains "certified left end -0.048456"
C45 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 49 | contains "训练误差降幅不超过 1e-6 毫米"
C46 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 14 | contains "squared error 1.33333, third window counted three times 1.99970"
C47 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 7 | contains "left over 0.29618 <= aim 0.35355"
C48 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 60 | contains "替换只是先验换个说法"
C49 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 24 | contains "2,000 draws 13 min on one core"
C50 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md | 66 | contains "做深》那一件的改正"
C51 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 3 | contains "tenth edition, ungated column everywhere: left over 0.0000"
C52 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | 284 | contains "return K5.select_joint3(cands, tol)"
N01 | nocode | 本件的定级、收件、范围与接替关系
N02 | nocode | 要量的项、读法、推导与我的科学判断
N03 | nocode | Claude Science 运行，都是造数或手例，不是实测：run_zzchppqqtat717p1gwh088brjx（九个世界的四笔账与两端，每批 600 抽）、run_e8m2eaecnq7fyrdedd77r6g69b（同一批数上借菜单拆两截）、run_dab8x95qsmrxyaaf0rt2vhh605（同上，2,000 抽）、run_y4f09yyxtxrt8hmb3njra0cka3（学生）、run_0qn5ea0nn4yxccrm7yjh0cxnns（随件程序）；1.1 到 1.6 倍出自上一轮的整条重训造数。性质 21 到 23 的手例出自前几版的运行
N04 | nocode | 交给执行方的性质
N05 | nocode | 没有核到的事
N06 | nocode | 文献条目由 OpenAlex 核过题名、作者、年份：10.1080/01621459.2023.2197686。读到的是网页工具转述的引言与部分章节，定理原文没逐条读
```
