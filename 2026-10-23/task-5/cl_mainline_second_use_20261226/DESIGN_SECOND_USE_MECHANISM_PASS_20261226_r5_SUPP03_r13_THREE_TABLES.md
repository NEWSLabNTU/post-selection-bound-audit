# 设计页第五版补充 03 第十三版（签字稿）：对手补上没出手的窗，再把借来的菜单也给它

Tier 3 - 随第二次读真值一起量，读完不能再加项；恢复途径：放行之前都能改，本件不批读取 [N01]。
Action: none
写于 2026-12-27 23:15，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。**接替补充 03 第十二版，前十二版都作废，执行方照这一份** [C60][N01]。不含 DenseTNT 与 MTR 的数 [N01]。补充 02 第九版已签，一字不动 [C02][N01]。

## 一　回答四个问题

1. “底加本窗”比“底”好的那几毫米，直接修正看着答案重调权重，再在自己没出手的窗上补一次，能追回多少？剩多少？（记账表） [N02]
2. 直接修正没出手的那些窗上，本窗的替换，比不动、再推一步直接修正、换用别窗的菜单，还多降多少？把这几样混起来用呢？（记账表旁的几行） [N02]
3. 换对象挪动输出的动作，直接修正模仿得出来吗？模仿不出的，朝不朝着剩下的误差？（表一） [N02]
4. 菜单压到七个代表，事后上界保得住，S 的收益保不保得住？（表二，不变） [N02]

“底”是补充 02 配好的三路直接修正，“底加本窗”再加进 S，“底加借来”加的是 S_donor [C03][N02]。

## 二　比第十二版改了什么

三张表、对手、主读都不动 [N01]。改的是 Codex 审阅里的几处，我逐条重推、重算过 [C61][N02]。

1. **删掉一条去列的规则。** 第十二版写“五折的底权重全同，‘底’按定义就在三路修正里，去掉”[C62]。同一版又说下界要在原始的列上核，两句打架，是我的错 [N01]。他的例子：底是直接修正的三倍，存下来时末位舍入；去掉它，真值是 0 的下端给出 +0.0104 [C64]。那套追得平的权重有 2⁴⁷ 那么大，靠的是舍入，不是像样的对手；可五折的权重各解各的，本来就不会全同，这条规则删了什么也不损失 [N02]。
2. **取小没过时的那句话写错了。** 第十二版写“三样里至少有一样，没有与本窗的替换分开”[C63]。他的例子：两笔各自的下端是 +0.03 与 +0.01，逐抽取小以后是 −0.01 [C65]。是我的错 [N01]。改法不是改措辞，是改下端：取两笔各自下端里小的那个，那句话就成立了 [N02]。
3. **多给对手一列：借来的菜单。** 取小为正，还可能被“再推一步”加“借来的”混着用一丝不差地追平 [C66]。所以把两样放进同一个对手手里 [N02]。
4. **下界换掉两处数值做法**：列先按二的幂缩放；最小特征值改由乘回去验过的逆矩阵给出 [N02]。没出手的窗上，第二步换用他推的短式子 [C67][N02]。
5. **瞄准带上余量，宽度带上帧权重** [C68][C69][N02]。
6. **措辞：** 整批的结论不推到某一截；“误报”改成“判正”；点值的话与抽次的话分开 [N02]。

## 三　量什么

范围、平均与配对带照第五版设计：四个已读的 WOMD 格，可替换窗，三颗在场景内平均，场景配对重抽 2,000 次 [N02]。

**没出手的窗：** 某颗模型在某个窗上，CG(F0) 与 N6 的出手标记都是“否”。照标记分，不照增益是不是零 [N02]。

**记账表** [N02]
- B、V：补充 02 里“底”与“底加本窗”的误差，原样取用。甲 = B − V，点值与带照已签的做法 [C17][N02]。
- **第一步，重调权重。** 每颗、每个速度组，看着答案配一套权重，五折共用。手里五列，都是部署时执行的位移：三路直接修正（CG 两轴、N6），正负都行；底；“底加本窗”里直接修正那一截，后两列的权重不小于零 [N02]。误差记 B₁ [N02]。
- **第二步，补出手。** 没出手的窗上，五列都是零，怎么配都是零。在这些窗上另给两列：p_G 的两轴，正负都行，每颗每速度组一套权重，五折共用 [N02]。p_G 是第五版已经定义、已经要算的量：CG 在该外折选中的岭强度与尺度，只是不过门 [C77]。
- 两批窗没有共用的列，所以分开各解一道小题；出过手的窗沿用第一步的解 [N02]。
- **一行四笔** [N02]：
  - 甲 = 重调追回 + 补出手追回 + 追不回（没出手的窗） + 追不回（出过手的窗） [N02]。
  - 重调追回 = B − B₁ [N02]。
  - O = 没出手的窗上，“底加本窗”比校准输出一共降了多少，除以全部可替换窗数 [N02]。O = 补出手追回 + 追不回（没出手的窗） [N02]。
  - 追不回（出过手的窗） = B₁ − V − O [C13][N02]。
  - **主读：后两笔相加，记“追不回”，** 带正负号 [N02]。
- **哪一列不用进拟合：** 全零的列；逐位相同的列留一份，正负都行的那份优先。别的一列都不删 [N02]。
- 旁边另报 B₁ − V（门照部署时的开关）与 B₅ − V。B₅ 是按折的对手：三路直接修正，加没出手的窗上那两列，每颗、每折、每速度组各配一套，正负都行，报点值 [N02]。
- **己行拆两截** [N02]：
  - 己 = “底加借来”的误差 − “底加本窗”的误差 [C04][N02]。S_donor 的先验、打分、选参规则都与 S 相同，换掉的是菜单，参数按它自己的重选 [C18][N02]。
  - 按没出手、出过手拆成两截，分母都是全部可替换窗，各报点值与配对带，用同一批抽号 [N02]。逐窗误差补充 02 本来就存 [C17][N02]。
  - 旁边并排报：没出手的窗上，“底加借来”自己比校准输出降了多少，记 O借 [N02]。己行没出手那一截 = O − O借 [N02]。
- **取小（零拟合）** [N02]：没出手的窗上，追不回那一截与己行那一截，取小的一个。它等于 O −“补出手追回与 O借里大的那个”[C70][N02]。补出手追回不小于零，所以“不动”也比过了 [N02]。下端取两笔各自下端里小的那个：追不回用左端，己行用配对带的下端 [N02]。O、补出手追回、O借三个数并排报 [N02]。
- **第三步，把借来的菜单也给对手（新加一列）** [N02]：
  - 在第二步的对手手里，再添“底加借来”执行的整段位移，权重不小于零。两批窗都添：出过手的窗成六列，没出手的窗成三列。看着答案重配，每颗每速度组一套，五折共用 [N02]。误差记 B₃ [N02]。
  - **剩下 = B₃ − V**，分没出手、出过手两截，也报全部窗 [N02]。追不回 = 借菜单追回 + 剩下 [N02]。
  - 剩下不高于取小，也不高于全部窗的追不回与己行，解到最优时点值与每一抽都是；借来的那条整臂、第二步的对手，都是第三步对手的一种配法 [N02]。
- **下端，两头夹。** 各做一遍的量：追不回、追不回两截、B₁ − V、剩下、剩下两截。用甲的那一批 2,000 次抽号，拟合只做一遍 [N02]：
  - **左端**：每一抽都让对手看着这一抽重调，取它误差的可行下界，减去 V 在这一抽的误差；2,000 个差取 2.5% 分位 [N02]。下界证不出的抽次，对手在那一块的误差按 0 记，V 照减，抽次照留，不限权重 [N02]。某一抽里没有窗的块，贡献为零；固定权重时用点值那一套 [N02]。每格报四个数：最小特征值、最大权重、没证出的抽次、缺口超过 0.001 毫米的抽次 [N02]。
  - **右端**：左端最靠下的 60 抽，把调出来的权重，连同点值那一套，逐套固定住，各出一条配对带，取最低的下端 [N02]。
  - 整族里最低的下端夹在两者之间 [N02]。
  - 另报 2,000 抽里下界为正的抽次数。写“至少 97.5% 的抽次”时，用这个数核 [C57][N02]。
- **放宽倍数**：点值 ÷（点值 − 下端），追不回用左端。判正的行都报，写明是单条的带还是同时带 [N02]。

**表一　瞄准与差额** [N02]
- S、CG(F0)、C(F0)、N6、S_donor：瞄准量、差额、净收益、平均位移；S 减 CG 拆成瞄准量之差与差额之差 [N02]。
- **加一行：“底加本窗”对着四种重调的对手**（重调；重调加补出手；再加借来的菜单；按折），各四个数：追不回、瞄准、差额、新动作 [N02]。
  - **瞄准**：V 的位移在性质 24 那个方向上的平均投影，附求解缺口与余量（方向不是分毫不差地可行，余量盖住这一点）。旁边报**宽度**，式子见性质 29：任何两个缺口不超过它的可行方向，瞄准之差都不超过这个数 [N02]。差额 = 瞄准 − 追不回 [N02]。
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
- 右端用的是一套真实存在的权重，误差直接算，不是上界。右端不大于零，它自己就是反例 [N02]。
- 左端不高于“每一抽都解到最优”时的那个分位数 [N02]。
- **下界凭什么严格** [N02]。
  - 取任何一组每帧长度不超过一的方向 z。任何权重 w 的误差，都不低于 ⟨z, u⟩ 减去“各列权重乘该列与 z 的内积”之和 [N02]。
  - 内积在送进来的列上量，加上舍入余量；它们不必正好是零 [N02]。送进来的数就当精确的二进制数，不管它原来想代表什么 [N02]。
  - 最好的一套修正，平均位移不超过目标平均长度的两倍。所以它的权重有上限：由这个长度、最小的帧权重、各列内积矩阵的最小特征值定 [N02]。内积乘上限，整笔扣掉 [N02]。
  - 最小特征值不直接算。每列先按二的幂缩放，再求内积矩阵 G 的一个近似逆 R，乘回去量 e = ‖I − RG‖ 加舍入余量；e 小于二分之一时，最小特征值不低于 (1 − e)/‖R‖，范数取行和 [N02]。验不过的块不去证，按 0 记 [N02]。误差本来就不会小于 0，所以仍然严格 [N02]。
- **没出手的窗，第二步那两列有短式子（Codex 推的，我重推过）** [C67][N02]。两列一个只有纵向、一个只有横向，互不重叠。记 s 为每列的平均长度，t 为它与 z 的内积，a = √Σ(t/s)²，U 为不动时的误差，A = ⟨z, u⟩ [N02]。各列权重乘 s 排成的向量，长度不超过修正的平均位移，也就不超过 U 加误差 [N02]。所以误差 ≥ (A − aU)/(1 + a)，不用权重上限，也不用特征值 [N02]。2,000 组随机题，求解值减它在 0.0002 毫米以内 [C71]。
- **真实格的数没有量过** [N05]。要看的是整组列，不是哪两列像不像：三列里第三列差一点就等于前两列之和，两两余弦不过 0.71，第十一版照样给 +0.0087，本版 0 [C72]。我在第十二版写“要两路修正在每个窗每一帧都有十来位相同，旧算法才出错”，那只对两列成立，收回 [C73][N01]。造数里最小特征值 8.4e-7，扣掉的最多 0.00003 毫米，没证出的一次也没有 [N03]。真出了没证出的块，照 0 记，读“数值没分清” [N02]。
- 夹着零，两个数都报，话说到“试过的都没追上”为止 [N02]。

**二，补出手为什么要分窗。** 没出手的窗上，三路直接修正、底、“底加本窗”的直接部分都是零。任何重调都动不了这些窗，S 在那里的收益整笔落进 B₁ − V [C13][N02]。只在这些窗上给对手补一列，出过手的窗一点不受影响，两笔账就分得清 [N02]。

**三，本窗的菜单，能说到哪一步。**
- 追不回说不了来源。Codex 的例 B：S 开不开门只看一个先验标记，不看菜单，对手二还是追不上，差 0.25 [C21]。O 也说不了：造数里 S 没有任何本窗信息，甲判正的 48 批，O 全是正的 [N03]。
- 己行说得多一点：同一套先验、打分、选参规则 [C18][C52]，换了菜单会差多少。没有本窗信息的 300 批，没出手那一截判正 11 批（其中甲过的 48 批里 5 批）；本窗信息为 0.2、0.3 的 200 批，判正 188 批 [N03]。但它分不出“本窗的有用”和“借来的有害”[C07][N02]。
- **取小堵上这个口子。** 它要求本窗的替换自己降得多：比不动、再推一步直接修正、借来的菜单，三样里最好的还要好 [N02]。没有本窗信息的 300 批，没出手那一截判正 0 批；有信息的 200 批，判正 179 批 [N03]。
- **取小的下端为什么这样取。** 两笔各用自己 97.5% 的下端，都大于零才算过。真值里只要有一笔不大于零，两笔同时过的机会就不超过那一笔单独过的机会 [N02]。这是交并检验的老办法（Berger，Technometrics 1982） [N06]。造数里一笔真是零、另一笔很大，判过的占 0.022 [C82] 到 0.028 [C83]。
- **剩下堵上下一个口子：混着用。** Codex 的六类例子，没出手的窗上本窗的降 0.667，再推一步追回 0.533，借来的降 0.333，取小 0.133；可是“再推一步”加 0.4 份“借来的”，逐窗就等于本窗的替换 [C66]。放进同一个对手，剩下是 0 [C66]。另两份咨询里的例子，取小 +0.553 与 +1.000，剩下 −0.447 与 −1.000 [C74][C75]。按速度组各挑一样，也在里面，因为权重本来就是每组一套 [N02]。
- **它更严，不另占一次判正的机会。** 每一抽里，剩下都不高于取小的两笔。所以剩下过了，取小也过，差不超过求解缺口 [N02]。代价是查得少：有信息的 200 批，剩下判正 150 批，取小 179 批；没有信息的 300 批，0 批 [N03]。
- **两样都到这里为止。** 它们是“本窗的替换，指定的几样替代品顶替不了的部分”，不是“先验之外的信息” [N02]。三个例子：
  - 先验里有一个标记，几样替代品都没带着它：剩下照样是 +0.125 [C76]。
  - 八类例子换到全部窗，取小是 0.25，可 S 整个就是一个先验标记 [C55]。
  - 造一个世界：菜单露出来的东西，就是两个先验特征的乘积，线性的直接修正用不上。100 批里，没出手那一截的取小有 52 批判正，剩下 23 批 [N03]。
- 要往“先验之外”走，靠补充 02 的丁、乙两行。这两行也会判正：门按一个先验特征硬开的世界里，24 批有 19 批 [N03]。补充 02 本来就没有这样写 [C22]。

**四，一条链：追不回 ≤ 瞄准 + 求解缺口，瞄准 ≤ 新动作** [N02]。

u 是目标减校准输出。K 是对手手里那几列能配出的全部位移，K 到 u 的最短平均距离就是对手的误差。v 是“底加本窗”的位移。z 是每帧长度不超过一的方向，与正负都行的列内积为零，与权重不小于零的列内积不大于零 [N02]。

- **左边。** 对手的误差 = ⟨z, u⟩ + 求解缺口；V 的误差不小于 ⟨z, u − v⟩。相减，追不回不超过 ⟨z, v⟩ + 求解缺口 [C23][N02]。
- **右边。** K 里任何一个 y，⟨z, y⟩ 不大于零，所以 ⟨z, v⟩ ≤ ⟨z, v − y⟩ ≤ E|v − y|，y 取最近的 [N02]。z 与各列的内积量出来不正好是零时，两边各多一笔同样办法算的余量：左边按 u 的平均长度，右边按 v 的 [C68][N02]。
- **两批窗各成一条链。** 在每一批窗上分别成立，加起来也成立 [C24][N02]。
- **K 里没有别的、就是“不动”时，三个数就是 D、g 和位移的平均长度。** 冻结的 g − B ≤ D ≤ g [C25] 是它的特例 [N02]。
- **新动作这个上限改不小了（Codex 推的）。** 固定各路输出，不看目标：目标落在 v 上时，追不回就等于新动作 [C26][N02]。目标若限定为开得出来的轨迹，等号未必取得到 [N02]。
- **宽度为什么要报。** 最好的修正若把某一帧补得一丝不差，那一帧的方向不定，瞄准跟着不定 [C16][N02]。九十帧的例子：两个可行方向的瞄准是 ±0.0111，第十二版起的宽度 0.0319 盖得住 [C09]。随机造 2,000 对方向，没有一对超出 [C14]。
- 随机造 2,000 组解到最优，两处都没有越界，求解缺口最多 8e-5 毫米 [C28]。
- **三个数把“为什么没多赚”分成三种** [N02]。新动作接近零：换对象是直接修正的另一种写法。新动作大、瞄准小：动作是新的，没有对准。瞄准大、追不回小：对准了，收益被路上的几何抵掉 [N02]。瞄准加减宽度若跨了两种，就不归类 [N02]。
- 论文可用的一句：On the same windows, what a swap adds beyond the best re-tuned output correction is at most its aim at the residual that correction leaves, which is at most the distance from the swapped forecast to anything the corrections can produce; the last quantity needs no evaluation labels, and no valid bound that ignores the target can be lower [N02].
- 剩下的左端过了，论文可用的一句：No fixed re-weighting of the direct corrections, of one further correction step where both abstained, and of the swap chosen from a donor window's menu attains the error of the own-menu swap, even with the weights tuned on the evaluation targets [N02].
- **分量放在哪里。** 证明用到的是三角不等式和凸对偶，审稿人几行就能看懂，不说数学新 [N02]。要说的是它量出了什么：同一条链从管一次替换，变成管一整族对手，每一格给出三个毫米数；再加一笔剩下，说把不看本窗菜单的几样全交给对手、让它看着答案混，本窗的替换还多降多少 [N02]。算不算首次，写论文前先查新 [N02]。

**五，带管到哪里。** 带把学好的权重和各臂输出都固定住，与补充 02 的甲行同一个限定 [C29][N02]。折与折的训练互相牵连，会让带偏窄：照真实嵌套程序整条重训的造数里，点值的散布是带内标准误的 1.1 到 1.6 倍 [N03]。真实格是多少，没有量 [N05]。所以判正的行都报放宽倍数 [N02]。交叉拟合的带偏窄是已知的事（Bates、Hastie、Tibshirani，JASA 2023） [N06]。

**六，为什么主读共用一套权重。** 部署到新窗上的规则，每颗每速度组有一套权重 [N02]。按折各配一套，把看答案的自由度放大五倍，造数里靠看答案追回的，从 0.48 毫米涨到 1.57 毫米 [C30]。

## 五　造数里的成绩 [N03]

都在甲过的批里数。每批 600 次抽号；下界用第十二版的算法，它与本版在 2,000 道随机题上差不到 1e-8 毫米 [C81][N03]。

| 世界 | 甲过 / 批数 | 追不回：点值为正 / 左端大于零 | 没出手那一截：己行 | 取小 | 剩下 | 全部窗：剩下 |
|---|---|---|---|---|---|---|
| **S 没有本窗信息：** 两边的门都在训练折上自己选 [N03] | 16 / 100 | 2 / 0 | 0 | 0 | 0 | 0 |
| 同上，先验更强 [N03] | 4 / 100 | 2 / 0 | 0 | 0 | 0 | 0 |
| 同上，替换挪得更远 [N03] | 28 / 100 | 6 / 0 | 5 | 0 | 0 | 0 |
| **S 有本窗信息：** 信息 0.1，好处 0.94 毫米 [N03] | 63 / 100 | 47 / 2 | 31 | 16 | 2 | 0 |
| 信息 0.2，好处 1.99 毫米 [N03] | 97 / 100 | 97 / 40 | 88 | 80 | 55 | 19 |
| 信息 0.3，好处 3.51 毫米 [N03] | 100 / 100 | 100 / 95 | 100 | 99 | 95 | 88 |
| **信息就在先验里：** 是两个先验特征的乘积，好处 1.51 毫米 [N03] | 90 / 100 | 87 / 15 | 79 | 52 | 23 | 4 |

- 取小的下端改成两笔分开取以后，查出率几乎不变（信息 0.2 时 80 对 79）；改它是为了让“没过”那句话成立 [N03]。
- 剩下最严。信息小的时候它多半不放行，这时照第六节退到取小，不当成“没有” [N02]。
- 末一行说明上一节的话：取小、剩下为正，都不等于看到了先验之外的东西 [N02]。
- 直接修正每窗都动、两边同一个门的那几个世界，没有重跑，成绩照第十一版第五节 [C31][N02]。
- 出过手那一截的追不回，左端很严：有本窗信息的 200 批里放行 1 批 [N03]。它不放行，不当成“没有” [N02]。
- 第三步的 168 万道小题里，换起点重解以后，缺口仍超过 0.001 毫米的有 9 道；没证出的一道也没有 [N03]。

## 六　怎么读（写在结果之前，逐格读）

“甲过”指补充 02 甲行的带在零以上 [N02]。

**先定状态** [N02]：对手误差的可行下界减 V 大于零，记“仍落后”；对手某一套真实权重的误差减 V 不大于零，记“追平”；两头都不满足，记“数值没分清”，报两个数 [C33][N02]。**话里的 z** 一律用原样本上的可行下界减 V；“至少 97.5% 的抽次”另用正号计数核 [C57][N02]。整批的结论不推到哪一截，要说“在这些窗上”，就看同一截自己的数 [N02]。

| 看哪里 | 论文能写 [N02] |
|---|---|
| 甲过，追不回的左端大于零 | 加入本窗替换再降 x 毫米。固定这批窗和各臂执行的位移，直接修正看着答案重调权重，在自己没出手的窗上再补一次整段修正，最多追回 y 毫米，至少还落后 z 毫米。场景重抽 2,000 次，每次都让它们重调，至少 97.5% 的抽次里仍落后 |
| 甲过，追不回仍落后，左端不大于零 | 前两句照写，写出左右两端；重抽那一句**不写**。B₁ − V 的左端若大于零，可写：门照部署时的开关，怎么重调权重都追不上，至少 97.5% 的抽次里仍落后 |
| 甲过，追不回为追平，B₁ − V 仍落后 | 写：直接修正补上没出手的窗，在这批窗上能达到同样的误差。**不写**“好处来自多出手” |
| 甲过，B₁ − V 也追平 | 照写甲。旁边写明：没有超出对手自己的欠账。**不写**“本窗没用”，**不写**“甲误报” |
| 追不回（出过手的窗），左端大于零 | 加一句：在至少一路直接修正已经出手的窗上，重调后仍落后至少 z 毫米，z 取这一截自己的数 |
| 追不回（出过手的窗），其余 | 照报数，不读 |
| **己行，没出手那一截，带在零以上** | 写：在两路直接修正都没出手的窗上，换用指定供窗的菜单、照同一套规则重新拟合，平均少改善 x 毫米，按全部可替换窗计（本窗的降 a，借来的降 b）。**不写**“这 x 毫米要靠本窗的菜单” |
| **剩下，没出手的窗，左端大于零** | 写：在两路直接修正都没出手的窗上，把再推一步直接修正和换用供窗菜单的替换都交给对手，权重看着答案配，本窗的替换还多降至少 z 毫米，按全部可替换窗计。**不写**“离了本窗菜单就不行”，**不写**“先验之外的信息” |
| **剩下，全部窗，左端大于零** | 同样读法，再加上三路直接修正的重调；作第三项审计的一个总数 |
| 剩下没过，取小的下端大于零 | 写：本窗的替换比不动、再推一步直接修正、换用供窗的菜单，三样里最好的还多降至少 z 毫米，按全部可替换窗计。剩下为追平时接一句：把后两样按固定权重混起来，看着答案配，能达到同样的误差。没分清时写“混着用够不够，没有分出” |
| 取小没过 | 写“三样里至少有一样，没有与本窗的替换分开”，两项对照各报各的，指出是哪一项 |
| 己行，没出手那一截，带含零 | 写“没有分出”。**不写**“好处来自门开得多” |
| 己行，没出手那一截，带在零以下 | 照报：借来的菜单更准 |
| 己行，出过手那一截 | 同样三种读法 |
| 追不回为追平，己行没出手那一截为正 | 两句都写，不矛盾：换用供窗的菜单会少改善；整批看，直接修正补一次也能到同样的误差。没出手那一截的追不回自己也追平，才写“在这些窗上” |
| 追不回仍落后，己行没出手那一截含零 | 两句都写：整批看，直接修正追不上；没出手的窗上，与供窗的菜单没有分出高下 |
| 甲含零 | 四笔照报，不读。己行与表一照报 |
| 左端不大于零，右端大于零 | 写：试过的 61 套重调权重，下端都在零以上；整族没有证到。**不写**“没有哪一套追得上”，也**不写**“有一套追得上” |
| B₅ − V | 仍落后：加一句，各折各配一套也追不上，限这批窗。追平而追不回仍落后：句子里必须带“五折共用一套权重”（Codex 的五折例：+0.0545 对 −0.0014） [C34] |
| 重调追回、补出手追回 | 照报，写明含看答案的便宜。**不写**“对手没配好 y 毫米” |
| 新动作与瞄准 | 照报毫米数。写“超出这几路直接修正能表达的范围”，把是哪几路写出来。不另设界线 |
| 只有没出手那一截过 | 只说那一截；**不写**“全部窗追不上” |
| 追不回为正 | **不写**“候选带来了先验之外的信息”，**不写**“这一截全是换对象挣的” |
| 放宽倍数 | 判正的行都写。一句话用哪条带判的，就用哪条带的倍数 |
| Q 的下端大于零，且 S_A 的带在零以上 | 压到七个代表，S 保住的份额低于事后上界；事后上界不能单独用来判菜单够不够。**不写**“挑得更差”或“删掉了最有信息的对象” |
| Q 含零；L_S 接近零 | 没有分出，手例进附录；照报数与带，**不写**“几乎不变” [N02] |

凡是出带的行，写明带固定了学好的权重与各臂输出，不含重新训练的起伏 [N02]。几格成立写几格，四格之外不外推；MTR 是否加入另定 [N01]。

## 七　性质

每条的合格例与该拒例都已跑过 [N03]。24 到 33 的手例，随件的几份核算程序从头重出，纯 numpy [C35][C36][C37][C38][C78][N03]。

| # | 性质 | 护的是什么 | 该失败的例子 |
|---|---|---|---|
| 21 | 逐窗逐颗：H_A ≥ S 的收益，H_A ≥ H_R，H_A ≥ 0。两份菜单的上界都独立穷举，不看 S 开没开门 [N04] | 菜单完整，含不动 | 漏掉不动；先对三颗平均再取最大；关门的窗把 H_R 记零，Q 从 +7/80 变成 −1/16 [N03][N04] |
| 22 | 代表的编号与零模型程序相同；选中的动作在代表里时，重选后决策不变 [N04] | 代表、分数、门槛没有换 | 从位移最小的起选；在代表上重调门槛 [N03][N04] |
| 23 | 最近代表另写一段独立穷举，核编号与距离：三十帧平均距离，含不动，编号小的优先；两截各自核金额，总和作第二道 [N04] | 最近代表没有取错 | 漏掉“不动”：两截从 1、0 变成 −3、4 [N03][N04] |
| 24 | **下界在送进来的列上核：** 列先按二的幂缩放，除了全零与逐位相同，一列不删；逐帧方向长度不超过一；内积加舍入余量，乘权重上限，整笔扣掉；最小特征值由乘回去验过的逆矩阵给。验不过的块按 0 记。舍入余量的适用范围与推导由执行方写出。点值与每一抽都这样取。求解值减下界超过 0.001 毫米的抽次换起点重解，仍超过的报次数 [N04] | 判正有凭据 | 真值都是 0 的四个例子。两列差最后一位：第十一版 +0.0103 [C08]。底是直接修正的三倍、存时舍入，再按权重去掉：+0.0104 [C64]。第三列差一点等于前两列之和：第十一版 +0.0087 [C72]。单列 2⁻⁶⁰⁰：第十二版 +1.0000 [C79]。本版四个都是 0 [N03] |
| 25 | 记账手例。两折各一窗，目标 (2, 1)、(0, 1)，直接修正 (1, 0)；底的位移 (0, 0)、(2, 0)；底加本窗的直接修正都是 (1, 0)，S 那一截都是 (0, 0.5)。得甲 1.11803 = 0.82185 + 0.29618 [C40]。第一、三列逐位相同，下界 1.414213，列调换次序不变 [C39][N04] | 几笔账、正负没有写反 | 底那一列允许为负：追不回变成 −0.11803 [C41]。把前两列之和再当一列送进去：列线性相关，验不过，下界记 0 [C39][N04] |
| 26 | 把 S 那一截设为零，追不回不大于零。手例：直接修正那一截 (2, 0)、(0, 0)，得 0 [C42][N04] | 剩下的归换对象 | 对手少拿那一列，得 +0.41421 [C42][N04] |
| 27 | 左端不高于右端，逐格核；高了就是程序写错。第九版的反例，两端都不大于零；把 V 的误差统一减 0.025 毫米，两端都大于零 [C43][N04]。重解只在同一次读取的内存里做，不重新读标签 [N04] | 左端真的是下界 | 对手每一抽都能追平、求解器每次停在 −0.9999：用停下来的值，两端都是 +0.000048，会放行；用可行下界，左端 −0.048 [C44][N04] |
| 28 | 逐块 B₁ ≤ B；补出手以后的误差 ≤ B₁；B₅ ≤ 补出手以后的误差；B₃ ≤ 补出手以后的误差，B₃ ≤ “底加借来”的误差；容差 0.001 毫米。第三步从两个起点各解一次：全零，和“借来的”权重为一 [N04]。训练降幅不超过 1e-6 毫米就继承底，照补充 02 [C45][N04] | 求解与报数同一个目标、同一套平均 | 三个窗误差 0、0、3，底不动得 1：按平方误差求解得 1.33333；第三窗算成三倍重得 1.99970 [C46][N04] |
| 29 | 链：追不回 ≤ 瞄准 + 求解缺口，瞄准 ≤ 新动作，两批窗各核一遍。性质 25 的手例，得 0.29618 ≤ 0.35355 ≤ 0.50000，宽度 0 [C47]。**宽度的式子：** r 是目标减对手的位移，h 是 V 减对手的位移，δ 是求解缺口，τ = 0.01 毫米，E 按帧权重平均。三个数比大小时，把瞄准的余量算进去 [N04]。宽度 = 2·E[r 短于 τ 的帧上 h 的长度] + 2·√(2δ·E[其余帧上 h 长度的平方 ÷ r 的长度]) + δ [C53][N04] | 方向、正负、位移没有拿错 | S 那一截正负取反，瞄准变成 −0.35355 [C47]。九十帧，权重 1.02 而最好是 1：旧宽度 0，两个可行方向却差 0.0222；本式 0.0319 [C09]。单列全 1、目标 1e-16、v = 100，新动作是 0：投影 1.0e-11，余量 1.1e-10 盖得住 [C68]。两帧权重三比一：宽度 1.50，忘了权重是 1.00 [C69][N04] |
| 30 | 补出手手例，Codex 的两个。例 A：甲 1/3，补出手 0，追不回落在出过手的窗上，1/3 [C51]。例 B：甲 1/4，补出手 0，追不回落在没出手的窗上，1/4 [C21][N04] | 补的列只进没出手的窗；两截没有对调 | 每个窗都给 C(F0)：例 A 的追不回变成 0 [C51][N04] |
| 31 | 己行两截相加等于己行，每次抽号里也成立；掩码用 CG(F0) 与 N6 的出手标记。手例：三个窗，依次是都没出手、只有 CG 出手、只有 N6 出手，后两窗出手前后误差一样；己行三笔 1、−2、4，两截是 1/3 与 2/3 [C54][N04] | 两截的窗没有分错 | 少看 N6 的标记：5/3 与 −2/3；少看 CG 的：−1/3 与 4/3；用增益是不是零去分：1 与 0。三种错法加起来都还是 1，所以要逐截核 [C54][N04] |
| 32 | 取小两种算法相等：两截取小，与 O − max(补出手追回, O借)，点值与每一抽都核。下端是两笔各自下端里小的那个 [N04]。S 与 S_donor 是不是同一套规则，核程序、参数和窗键，不靠增益相等 [N04] | 取小没有拿错臂；“没过”那句话成立 | 八类例子：没出手的窗，取小 0，己行那一截 0.125；拿己行当取小就是 0.125 [C07][C55]。两笔各自 +0.03 与 +0.01，应得 +0.01；逐抽取小得 −0.01 [C65][N04] |
| 33 | 剩下：B₃ − V，不高于取小的两笔，点值与每一抽都核，容差 0.001 毫米；借来的那一列是“底加借来”执行的整段位移，权重不小于零 [N04] | 对手真拿到了借来的菜单 | 六类例子得 0；漏掉那一列得 +0.133 [C66]。先验标记的例子得 +0.125，不许改成 0 [C76][N04] |

长度平滑（ε = 0.001 毫米）用在求解里，报数用原误差 [N02]。

**登记时带上一条，不改补充 02** [N02]。补充 02 要求学生先过一个造数世界：替换只是先验换个说法 [C48]。请让那个世界里 S 的门由一个先验特征硬开。学生过不了，丁、乙两行照补充 02 自己的规矩不读 [C48][N02]。

## 八　它值不值

- **作用：** 审稿人会问三句：是不是直接修正没调好？是不是你们的门开得多？那点好处真是本窗菜单给的吗？四笔账答前两句，己行、取小、剩下把第三句答到“几样替代品加起来还差多少” [N02]。
- **会改什么：** 第三项审计能写到哪一句 [N02]。追不回仍落后，写“重调加补出手也追不上”；剩下过，写“不看本窗菜单的几样随便混，也追不上”；剩下没过、取小过，写“胜过每一样单独的”；都没有，这一项就停在甲行 [N02]。机制审计的 D ≤ g，从管一次替换，做深成管一整族对手的一条链，最后一环不看目标，而且改不小了 [N02]。
- **花费：** 不多读真值，不训练，不占卡 [N02]。己行两截与取小零拟合；第三步多解一遍小题 [N02]。全尺寸造数上，第二、三步合起来一抽 0.45 秒，2,000 抽一格一个核 15 分钟 [C80]；第十二版那次量到第二步一样就要 20 分钟 [C49]，照慢的算，一格也在一小时上下 [N03]。
- **不做会丢什么：** 读完就关，再补要第三次用真值 [N02]。单说第三步：不加，审稿人拿“两样混着用”一句话就能把取小驳回去，Codex 的六类例子就是现成的 [N02]。
- **还答不了的：** 中间的门槛没有逐个试；N6 的门没有单独打开；供窗只按速度配，借来的菜单若本来就不合身，己行为正也可能是不合身；取小与剩下用“不动”和“再推一步”兜了一道，仍不等于必要性 [N02]。
- **若要砍：** 先砍表二。第三步也能单独划掉：删第三节那一条、第六节带“剩下”的几行、表一第三种对手、性质 33，别处不动 [N02]。
- **什么情况才再改：** 程序写错，或有人在同一批窗、同一批抽号上算出判错的例子。别的意见改措辞 [N01]。

《D 与 g 做深》的六条改正照第一版第五节，仍有效 [C50][N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体仍是现行版 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md 早已作废，作出处用 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r12_THREE_TABLES.md 由本件接替 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r11_THREE_TABLES.md 早已作废，作出处用 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 已签，现行版 [N01]
SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 冻结件，文件名保留候选字样 [N01]

```claims
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C03 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 43 | contains "底加借来"
C04 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 74 | contains "必须是本窗的菜单吗"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 19 | contains "of it where the corrections stood still 0.125"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 3 | contains "2 windows: eleventh edition +0.01031, here 0.00000"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 22 | contains "eleventh edition 0.0000; here 0.0319"
C13 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 16 | contains "=(B_1-V)-O_Z"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 23 | contains "2,000 pairs of directions: 0 outside the width"
C16 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 74 | contains "瞄准量却可以为 0 或 2/3"
C17 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 52 | contains "逐窗存五份误差"
C18 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 15 | contains "S_donor: source = first_donor(w)"
C19 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 51 | contains "Q_{.025}(\ell_j)"
C21 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 4 | contains "left over there 0.2500"
C22 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 82 | contains "替换带来先验没有的信息"
C23 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 70 | contains "R=\langle z,v\rangle"
C24 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 72 | contains "分开的两部分对偶缺口均非负"
C25 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 27 | contains "Identity and bound."
C26 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 62 | contains "M 是最紧的一致上界"
C28 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 8 | contains "gap at most 8.0e-05 mm"
C29 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 83 | contains "带是把权重固定后重抽的"
C30 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 17 | contains "won back by one common set 0.479, by one per fold 1.570"
C31 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r11_THREE_TABLES.md | 114 | contains "直接修正的门硬关八成"
C33 | line | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 57 | contains "标数值未定"
C34 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 15 | contains "left over against one common set 0.05445, against one set per fold -0.00137"
C35 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.py | 79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f
C36 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\chain_and_floor_check.py | 38f5b1ee65a246c3a77e23c1fc46f7707253a38d72e28aa2afb2f4366a2de86c
C37 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.py | bcbb63135e7526feadb222c393b379e0a494cc978a5cb05b52f1277252b89b75
C38 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.py | 18ec31e76ad098b7abdba5dd3d5f852a0bc8800a48d2dcbc6e001acdcf337967
C39 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 26 | contains "solver 1.414214, bound 1.414213, columns swapped 1.414213, sum of the two columns added 0.000000"
C40 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 10 | contains "gain 1.11803 = won back 0.82185 + left over 0.29618"
C41 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 11 | contains "left over -0.11803, the same as one weight per fold -0.11803"
C42 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 12 | contains "left over 0.00000; must fail, that part not given to the opponent: 0.41421"
C43 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 15 | contains "left +0.012486, right +0.012496"
C44 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 13 | contains "certified left end -0.048456"
C45 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 49 | contains "训练误差降幅不超过 1e-6 毫米"
C46 | line | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt | 14 | contains "squared error 1.33333, third window counted three times 1.99970"
C47 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 7 | contains "left over 0.29618 <= aim 0.35355"
C48 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 60 | contains "替换只是先验换个说法"
C49 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 38 | contains "one draw: solving"
C50 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md | 66 | contains "做深》那一件的改正"
C51 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | 3 | contains "tenth edition, ungated column everywhere: left over 0.0000"
C52 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | 284 | contains "return K5.select_joint3(cands, tol)"
C53 | line | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | 86 | contains "2 E[1_{"
C54 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 25 | contains "right split 0.333 and 0.667"
C55 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 20 | contains "smaller of the two over all windows 0.250"
C57 | line | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | 56 | contains "实际正号计数"
C60 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r12_THREE_TABLES.md | 4b527fccf7bb70af97c72f5841fd137143b4d2daaadd9724878dc60a73992a03
C61 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 49357343353dbd1f3386df5bc966b142fc15d54b4b26eb7c21c0880446ddb06c
C62 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r12_THREE_TABLES.md | 44 | contains "五折的底权重全同，“底”按定义就在三路修正里，去掉"
C63 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r12_THREE_TABLES.md | 153 | contains "三样里至少有一样，没有与本窗的替换分开"
C64 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 3 | contains "twelfth edition drops it (equal fold weights) and certifies +0.01041"
C65 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 11 | contains "lower ends 0.03 and 0.01, the smaller of these 0.01"
C66 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 22 | contains "smaller of the two losses +0.1334; against one opponent that holds both +0.0000"
C67 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 138 | contains "A₀−a(U+F(w))"
C68 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 34 | contains "projection 1.0e-11, charge that covers it 1.1e-10"
C69 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 35 | contains "width with row weights 3 and 1: 1.50 (without them 1.00)"
C70 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 102 | contains "O-\max(P,O_"
C71 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 9 | contains "solver minus the short bound between 1.6e-09 and 2.0e-04 mm"
C72 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 4 | contains "no pair closer than cosine 0.71: eleventh edition +0.00866"
C73 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r12_THREE_TABLES.md | 85 | contains "要两路修正在每个窗每一帧都有十来位相同，旧算法才出错"
C74 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 23 | contains "smaller of the two losses +0.5528; against one opponent that holds both -0.4472"
C75 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 24 | contains "smaller of the two losses +1.0000; against one opponent that holds both -1.0000"
C76 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 25 | contains "against one opponent that holds both +0.1251"
C77 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 32 | contains "p_G 照同一岭强度与尺度算，不过门"
C78 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.py | ebde1cfd3338569f5bea2508edad2d81b441a3bd1a1f857c00c8608f75777000
C79 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 6 | contains "one column of size 2^-600: twelfth edition +1.00000"
C80 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 37 | contains "one draw: without the borrowed column 0.20 s"
C81 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 8 | contains "away from the twelfth edition by at most 8.6e-09 mm"
C82 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 19 | contains "correlation -0.9, true losses one zero, one large"
C83 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 13 | contains "correlation +0.9, true losses one zero, one large"
N01 | nocode | 本件的定级、收件、范围与接替关系
N02 | nocode | 要量的项、读法、推导与我的科学判断
N03 | nocode | Claude Science 运行，都是造数或手例，不是实测：run_mvz32d2m93xp10tg9twxnf34cm（七个世界，加第三步，每批 600 抽，取小两种下端并排）、run_z7y0wsn3nccadmmp4kxq6e4rcn（同七个世界，前两步与己行）、run_4dr69g947pktgkfsn3b1cq0qg3（随件程序）、run_zzchppqqtat717p1gwh088brjx（第十一版的九个世界）、run_y4f09yyxtxrt8hmb3njra0cka3（学生）、run_5szp48cenqxbgy9n26ypb3b70e（第十二版随件程序）；1.1 到 1.6 倍出自更早的整条重训造数。性质 21 到 23 的手例出自前几版的运行
N04 | nocode | 交给执行方的性质
N05 | nocode | 没有核到的事
N06 | nocode | 文献条目由 OpenAlex 核过题名、作者、年份：10.1080/01621459.2023.2197686（读到的是网页工具转述的引言与部分章节，定理原文没逐条读）；10.1080/00401706.1982.10487790（只核了题录，正文没读）
```
