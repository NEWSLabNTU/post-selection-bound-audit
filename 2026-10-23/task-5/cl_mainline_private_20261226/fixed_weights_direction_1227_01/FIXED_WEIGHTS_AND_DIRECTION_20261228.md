# 同一套权重换菜单，怎样检验方向优势

Tier 1 - 负责人内部讨论。若把按折学到的权重当成当前菜单的贡献，或把挑窗的优势当成方向优势，论文会多说一步。可在读数前收窄解释。〔[C01][C02][C03][N01]〕
Action: none

**我同意直接交换位移列，再比实际误差。** 原来我先给了不再用评价标签的界。若有机会在同一评分里计算两条交叉误差，直接比较更合适。另一个问题要单独答。原五模型预测允许选择在哪些帧花位移，所以即使五格全过，也不能单独支持“本窗候选的方向更准”。以下是纸面推导与合成检验，无新增真实读数、签署、派发或排期。〔[C01] 38–88，[C04][C18][C25][C26][C27][C28][N01][N02]〕

## 1　原样复制哪一套权重

以可替换窗为分母，三颗在场景内等权，按前三十帧平面距离平均，统一用毫米。u 为真实轨迹减校准轨迹。E 包含这些原权重。s、t 表示 S、本窗以外供窗的 T 实际执行的位移，弃权记零。T 是原设定的 S_donor，和跨颗保留率没有关系。程序是先用接收窗的先验分别评两套动作，执行时两条臂再各自选超参数、门槛。未找到供窗必须另记，不能拿缺失序号索引最后一个动作。〔[C02] 29–53，[C03] 37–52，[C07] 28–36、61，[C13] 99–138、273–302，[C14] 243–255、281–284〕

令 i 为使用哪套组合权重，j 为实际执行哪条位移列。i、j 各取 S 或 T。d_i 是组合 i 学出的 CG 两轴及 N6 的加权和，a_i 非负，是它给查询列的系数。使用每颗、每外折、每速度组的原系数。按已签规则，评价折不参与学习。置 x_S=s，x_T=t。〔[C03] 37–52、67–79，[C04][N02]〕

$$L_{ij}=E\|u-d_i-a_i x_j\|_2.$$

| 固定哪套权重 | 本窗列 s | 借来列 t | 借来误差减本窗误差 |
| --- | --- | --- | --- |
| 本窗的 | L_SS，原 V | L_ST，交叉量 | Δ_S = L_ST − L_SS〔[C03][N02]〕 |
| 借来的 | L_TS，交叉量 | L_TT，原 W | Δ_T = L_TT − L_TS〔[C03][N02]〕 |

$$己 = L_{TT}-L_{SS}=\Delta_S+(L_{TT}-L_{ST})=\Delta_T+(L_{TS}-L_{SS}).$$

只多算一个数就取 L_ST。给借菜单本窗的整套系数，固定本窗组合的直接修正部分。若手边只有 T 的已乘权重总输出，不能再给它乘 a_S，尤其不能除以可能为零的 a_T 来反推 t。若能多算两个数，反向再算 L_TS。两条结果分开列。两者同正，才说在这两套现成配方下本窗臂都占优。相反时说明结论依赖配方。配重并非随机分配，这里的等式只是在两条可复现路径上记账。〔[C02] 46–54，[C03] 37–52，[C25][C26][N02]〕

要把“原样”再推进一层，可以对供窗候选也用 S 的岭强度、倍率、评分和同一阈值，重选供窗赢家。这才把拟合规则的选择结果也固定。此时两边是否过门仍可能不同，因为候选得分变了。这个额外诊断不能冒充己行原来的 T。只交换原执行列就能解开本轮提到的外层配重问题。〔[C07] 32–36，[C13] 118–138、273–302，[N02]〕

**与第三步的关系。** Z 为 CG、N6 都关闭，I 为 S、T 都出手，两种分组不能混同。Z 上 d_S=d_T=0，这里才只需换一个系数。以下各项保留全体分母。P 为 Z 上允许的补开修正，λ 在指定块内五折共用且非负。R₃ 是第三步精确的最优误差减 V。〔[C01] 24–36、50–62，[C02] 31–58，[C03][N02]〕

$$H=\inf_{\lambda\ge0}E[1_Z\|(a_S-\lambda a_T)t\|],\quad
R_{3,Z}-H\le\inf_{p\in P}E[1_Z\|u-p-a_St\|]-V_Z\le\Delta_{S,Z}.$$

左边由三角不等式，右边取 p=0。直接交换不需要求解，而且能看到损失的方向与实际大小。第三步允许另行补开并重调，却只能跨折共用借臂倍数。两个问题的答案没有无条件的强弱次序。比如 Z 内 s=t，跨折缩放不同时，Δ_S 可以为零而 R₃ 为正。若借臂只差常数倍，Δ_S 可以为正而 R₃ 为零。〔[C01] 38–62，[C19][C20][C25][C26][N02]〕

### 手例复算

| 例子 | 己 | Δ_S | Δ_T | 能分清什么 |
| --- | ---: | ---: | ---: | --- |
| 旧例的五个 Z 窗，分母 65 | 3/130 | 0 | 0 | Z 的 s=t，差全由在其他窗学来的权重传入〔[C19][C20][C25][C26]〕 |
| 同例全部 65 窗 | 30/65 | 24/65 | 24/65 | 其他窗确实有差，不能把 Z 的解释推到全部〔[C25][C26]〕 |
| u=s=1，t=2，a_S=1，a_T=1/2 | 0 | +1 | −1/2 | 同样的可达集合，单向移用会惩罚量尺不同的臂〔[C25][C26]〕 |
| 各折 u=s=(1,2,3,4)，t=(1,2,4,3) | 1/2 | +1/2 | +1/2 | 每个动作都同向，只是长短和目标的匹配不同〔[C25][C26]〕 |

独立按绝对误差的折点枚举，每次只用另四折拟合，沿用零权重继承规则。这里是给定位移列后对后端拟合的反例，不估计真实模型遇到它的概率。〔[C03] 48–51，[C25][C26][N02]〕

## 2　从 D ≤ g 到同一配方下的有限误差差

在固定本窗配方下，令 r=u−d_S，x=a_S s，y=a_S t，e_s=r−x，e_t=r−y，h=x−y。帽号代表单位向量，零向量取零。新起点是已经用了借臂的轨迹，离目标还差 e_t。把它改成本窗臂所走的步子是 h。把原来的投影界正反各用一次，得到下式。〔[C12] 19–32，[C07] 28–36，[C25][C26][N02]〕

$$E\langle\widehat e_s,h\rangle\le
\Delta_S=E\frac{\langle e_t+e_s,h\rangle}{\|e_t\|+\|e_s\|}
\le E\langle\widehat e_t,h\rangle\le E\|h\|.$$

中间等式来自平方差。分母为零时两条都命中，记零。两侧的界是凸性推论。相反，从两个以校准为起点的上界直接相减得不到差的上界。举例，u=(2,1)，s=(1,0)，t=(0,1)，起点不动时本窗比借臂好 0.586 毫米。若 d_S=(2,0)，两者系数仍为一，变成差 1.414 毫米。看组合的增量必须扣掉已经执行的直接修正。〔[C25][C26][C29][C30][N02]〕

**把己行拆成能逐项对回实际误差的五笔。** 令 F(z)=‖r−z‖，q=min(‖x‖,‖y‖)，逐帧计算。两臂共用较短长度，只为描述，合成的轨迹不声称是合法替换。〔[C27][C28][N02]〕

1. 配重改变，L_TT−L_ST。其余四笔都固定本窗配方。〔[C25][C26][C27][C28]〕
2. 只有 S 出手，计入 F(y)−F(x) 的全体贡献。〔[C27][C28]〕
3. 只有 T 出手，同样用 F(y)−F(x)，保留正负。两者都关为零。〔[C27][C28]〕
4. 共同窗的长度影响，计 F(y)−F(qŷ)+F(qx̂)−F(x)。〔[C27][C28]〕
5. 同窗同帧同长的方向影响，计 F(qŷ)−F(qx̂)。〔[C27][C28]〕

$$F(q\widehat y)-F(q\widehat x)=
\frac{2q\langle r,\widehat x-\widehat y\rangle}{F(q\widehat y)+F(q\widehat x)}.$$

只要某一边为零，第五笔就为零。它为正可说在共同的移动量上，所选方向更有利。不能说其余差额都归于门，也不能把仅 S 出手的收益称为门选得好。长度与方向有交互，若换共同长度，归账也会变。〔[C27][C28][N02]〕

## 3　原五模型预测保留，方向解释另作检验

原判断 P₁ 是五个模型在自己的 WOMD 可换支持上都满足 P=G_s/M_s−G_t/M_t>0。G_x=E⟨û,x⟩，M_x=E‖x‖。任一有定义的模型点值可靠地非正，就推翻这个全称的样本预测。缺格或分母为零则未检全。它比较每毫米执行位移取得的投影，分母相同的平均预算没有固定花在哪个窗、哪一帧。G 在命中帧的单位方向取零，不直接称为右导数。〔[C01] 64–94，[C02] 62–67，[C05] 10–16、52–63，[C06] 40、62、274、311、371，[C12][C18][N02]〕

**先测原差额有多少在双方都移动的地方。** 令 a=‖s‖/M_s，b=‖t‖/M_t，m=min(a,b)，λ=E m。令 c_s=⟨û,ŝ⟩，c_t=⟨û,t̂⟩。这里用原臂和 u，不能挪用上一节的组合残差。〔[C18][C27][C28][N02]〕

$$P=\underbrace{E[m(c_s-c_t)]}_{\lambda A}+
\underbrace{E[(a-m)c_s-(b-m)c_t]}_{R},\qquad |R|\le 2(1-\lambda).$$

λ 是两个归一化位移分布重合的份额。λ>0 才报 A，否则报没有共同位移。R 包括只一臂出手和共同帧两臂实际长度占比不同两部分。若 P>2(1−λ)，即使不看共同部分的余弦也能保证 A>0。若没跨过，直接看 A，不能用这个充分条件判负。〔[C27][C28][N02]〕

- **相同出手还不够。** 两窗的长度分别是 (9,1) 和 (1,9)，余弦分别是 (0.8,−0.8) 和 (1,−0.6)。S 在两窗都指得更差，P 却是 +1.08，λ=0.2，A=−0.2。〔[C27][C28]〕
- **只取交集也不够。** 四窗里两臂门前余弦各有两个 0.8 和两个 0.2，组合取四种等权配对。共用先验 (10,0) 和单位长度，门槛分别为 0.5 和 0.1。两边都出手的窗上 A=+0.3。撤掉门，四窗的门前方向差正好为零。这是选择后的优势，不能由此推断两套完整菜单的方向质量不同。〔[C27][C28]〕

### 最有区分力的对照

若只增加一个面向论文的分析，我选**门前共用一份先验、两边都必须在合法替换中选、同帧等长再比方向**。它直接检验两张候选表能给同一份预测带来什么。若只关心现成组合的替代损失，就选第一节的 L_ST。两个决策问题不同。〔[C03][C07] 31–36、61–64，[C13] 99–138，[N02]〕

1. 对每个接收窗采用本折已选的 p_G，即 CG 未过门的整段先验。它的选参没有用 S 或 T 谁赢。对每张菜单分别取第一条使 L(p_G−d) 最小的合法单换。只用原供窗匹配，不随评价结果换供窗。两边都不准弃权，动作由整条轨迹一次选定，不能逐帧重选。没有有效供窗时分列缺失及覆盖，不把它算成 T 失败。〔[C07] 31–36、61–64，[C13] 99–138、211–228、273–302，[C14] 243–255，[N02]〕
2. 门前两份位移称 s⁰、t⁰。逐帧取 q⁰=min(‖s⁰‖,‖t⁰‖)。E q⁰>0 时，预测五个模型逐个满足下面的不等式。模型为 AutoBot、Wayformer、DenseTNT、NDPNet、MTR。零位移帧没有共同方向量，零残差帧两边方向贡献都为零，照报共同位移总量及覆盖。〔[C05][C18][C27][C28][N02]〕

$$A_0=\frac{E[q^0\langle\widehat u,\widehat{s^0}-\widehat{t^0}\rangle]}{E q^0}>0.$$

3. 这个新预测使用与 P₁ 不同的候选，结果独立记。A₀ 为正，说明在这套固定选择器下，去掉两个门、匹配移动量后，本窗菜单仍选出了更对准实际误差的方向。P₁ 为正但 A₀ 不支持时，原策略可能更会在合适的窗花位移，也可能依赖自己调好的先验。P₁ 没过而 A₀ 过了，表示受控条件下有方向差，实际策略没有表现出原预测的普遍性。都不替对方补考。〔[C01][C18][C27][C28][N02]〕

这条预测有清楚的失败条件。以 p_G 为轴，设未来单位方向在垂直轴上的分量是 bσ，本窗赢家和供窗赢家的对应分量分别为 cσ、cτ，轴向分量相等，σ、τ 取正负一，b,c 非负。此时 A₀ 的分子为 E[q⁰bc(1−στ)]。正权重有横向响应且供窗与接收窗有时异号，就有优势。若未来几乎完全沿先验轴，或菜单只调长度，这个机制不给出方向差。这里是一个模型化动机，供窗选择没有被假设为随机试验。〔[C01] 78–84，[C14] 243–255，[C18][N02]〕

### 镜像手例让“方向”有可核的含义

对每帧 p≠0，定义 R_p d=2⟨p̂,d⟩p̂−d。p=0 时定义 R_p d=d，单列无先验轴的部分。两条逐帧恒等式 ‖R_p d‖=‖d‖、‖p−R_p d‖=‖p−d‖ 意味着按指定先验固定打分时，镜像不会改变任一候选的分数、排序、首个最大值或门槛决定。反射在选定预测位移上操作，不把它冒充另一次网络前向，亦不改拟合。浮点实现无需重排，沿用原索引。〔[C07] 32–36，[C13] 99–138，[C29][C30][N02]〕

$$\|u-R_p d\|-\|u-d\|
=\frac{4\langle u_\perp,d_\perp\rangle}
{\|u-R_p d\|+\|u-d\|}.$$

⊥ 指垂直于该帧预测修正向量的分量，与车辆行驶的横向无必然关系。若分母为零，取零。A₀ 减去两臂一起镜像后的同式再除以二，恰为 E[q⁰⟨û_⊥,(ŝ⁰−t̂⁰)_⊥⟩]/E q⁰。这可直接由原向量内积算出，不需要真的合成全部镜像。它量的是在既定轴之外选对一侧的相对程度，补充了“更贴近先验轴”这一种解释。〔[C29][C30][N02]〕

**有意造一个会误读的正例。** p=(4,0) 或 (5,0)，σ 只由第一坐标是否大于 4.5 决定。u=s=(4,3σ)，t=(4,−3σ)。同窗两边得分相同，长度都为 5，两边都过零门槛。单位投影差为 +0.72，实际误差差为 +6 毫米，投影差为 +3.6 毫米。这既是不能把两条 D≤g 相减的例子，也说明即使优势全落在轴外，已知 p 就能精确产生 s。不能把这种结果升格为“发现先验之外的信息”。〔[C12][C29][C30][N02]〕

**方向与终点仍要分开。** 另一个手例两窗两臂都出手、每帧单位长。第一窗目标长 0.1，S 顺着目标而 T 反向，第二窗目标长 10，S 垂直而 T 同向。等长起点斜率差 +0.5，真正走完的平均差 −0.425 毫米。要写实际误差，仍看第一节的交叉误差和第二节的有限差。〔[C29][C30][N02]〕

## 4　哪些结论今天能写

**MTR。** 核到的已交汇总中，3,247 个可换窗上 S 比 T 的原臂改善 +1.0649 毫米，S 比 CG 改善 +0.2203 毫米，前者原配对带在零以上，后者含零。这两个数的差约 0.8446 毫米，是 CG 对 T 的点差。不能用两个端点之差代替它的配对带。已有汇总只有 CG、N6、S 的出手统计，没有 S 与 T 的联合出手或上述交叉误差。它能说明这套借用办法有损失，不能分出方向贡献，也不能宣称 CG 等效。〔[C01] 116–127，[C11][C25][C26][N02]〕

**论文的可证伪部分。** P₁ 比较执行策略。A₀ 是本轮提出的新受控预测。第十三版表一的原臂均值够算 P₁，不够算 A₀ 或两条交叉误差。第五版已有自身菜单的 q_min 与门前选择口径，仍须保留命中动作向量才能测方向，还要为供窗按同一 p_G 找赢家。单有距离、标量 ADE、门后索引不能还原。若只能做最低成本分析，先用现成两条位移做 L_ST 和共同位移分解，删掉“排除两臂选择不同窗”的普遍断言。〔[C02] 29、46–67，[C03] 37–52，[C07] 32–36、61–64，[C13][C18][N02]〕

若以后获批，沿原支持和权重同场景同步重抽三颗，固定拟合结果，每抽重算分母和重合质量。2,000 次场景抽样只描述这批固定拟合，不能伪作五次独立检验或新训练的波动。本轮配对复算只用合成数据，最大分解误差小于 10⁻¹²，不能据此宣称真实五模型方向已知。原四格、MTR 第五格的权限均不因本稿改变。〔[C02] 29–32、55–67，[C03] 47–52，[C04][C27][C28][N01][N02]〕

## 5　Claude 补回答复中，哪些建议改变判断

原题包是给补充 03 第十三版的匿名问题，包括两项改法、可证伪预测和焦点格局。两条交叉误差和镜像是本轮的独立推导，题包没有新增这两问。Claude 没有接触 MTR 原表。它赞成保留借臂，指出 A 和 Z 的系数须独立，并区分两条边际下端与逐抽取小的分位。这些与原审阅对应，仍只适用于固定拟合的标称判断。不能把整组通过推到某一截。〔[C01] 14–36，[C21] 13–19，[C41] 5–55、169，[N01][N02]〕

**我收下的提醒。** 若论文质疑的是 S 只把自己选好的先验变换了一下，允许对手直接使用门前 p_S 两轴，确实比只给 CG 先验更贴题。若 p_S 与 p_G 只差一套允许的固定比例且可用支持一致，已有列可表达时它没有增量。若比例跨折变化或某一列被门清零，不能默认已包含。先看问题要不要回答这一层。已签对手只需按原族声称，扩大线性族仍不能排除非线性先验，故不将新列设为当前工作的前提。另一条有用的例子是 G 与 S 单用打平时，叠加仍可多降 0.2346 个合成单位。原第五版已有叠加，不必重复设计。〔[C03] 37–59，[C07] 32–36、48–54，[C41] 119–158，[C43][C44][N02]〕

**我不接受的两个推论。**

- 同速度、同门、同先验距离仍可能给出 S 胜 T。三窗同速，真实目标 u=(2,0)，先验 p=(1,1)。前两窗各只有动作 (1.6,0.8)，第三窗只有 (0.4,0.8)。前两窗借第三窗，第三窗借第一窗。两种动作到 p 都是 √0.4，均过零门槛。S、T、CG 在各自射线上逐窗达到最优，直接使用 p 的两轴乘 (2,0) 就精确命中。S 仍胜 T 约 0.2981、胜 CG 约 0.2216 个合成单位。在 CG 之后沿 S 的投影也为正。没有任何条件于 p 的未来不确定性，供窗重用就能改变菜单分布。要由“没有额外信息”推出同分，需要另加条件交换等假设。这不是在说真实供窗一定有这种偏差。〔[C14] 243–255，[C41] 79–103，[C43][C44][N02]〕
- 步长最优不推出一半定律。令 U=‖u‖，W=‖u−x‖，ω=U/(U+W)，h=⟨(u−x)的单位向量,x⟩，g=⟨û,x⟩。逐帧 D=ωg+(1−ω)h 成立，双零时直接置零。光有 E h=0，不能删去 E[(1−ω)h]。两窗共同位移 (1,0)，移动后残差为同一单位向量的 100 倍与负一倍，该单位向量的第二坐标为 0.01，第一坐标为正。沿共同尺度严格凸，导数为零，E D/E g 约 0.00990。只在附加局部条件成立时保留半值近似。〔[C41] 59–69、96–98，[C43][C44][N02]〕

## 6　复算与调用范围

原请求实际设成 80,000，回执显示 80,000 均为推理，停止原因为 max_tokens，可见答复为零字节。旧调用脚本连断言都写成了相同的低值。本人明确要求补发一次后，保留原题包，离线复原旧请求摘要，核实仅 max_tokens 改为 128,000。发送入口检查已序列化的请求体，旧参数被测试拦住。实际用 Claude Fable 5.2、max 推理，关闭自动重试，写入一次性发送记录。旧记录不覆盖。〔[C15][C16][C17][C21][C31][C32][C33][C34][C35][C36][N01]〕

台北 12 月 27 日 23:52 发出，12 月 28 日 00:07 正常结束，HTTP 200，end_turn，输入 3,659，输出 86,516，其中推理 80,614。可见答复文件 12,176 字节，与结束回执绑定的摘要相同。计费金额未核。已补记后续偏好，废止旧值。拦截在此专用入口执行，不能控制绕过入口的其他程序。〔[C36][C37][C38][C39][C40][C41][C45][N01]〕

**核对范围。** 依据本机 research-core、research-analysis 与核对纪律 v4。两份主文相邻凭据均为 PASS，核了 22 项原依据。使用历史台账指定条目和第六版总表的相应部分，未逐字重读全部台账。仅用获准的 MTR 既有汇总，另以合成输入运行。Python 3.9.13、NumPy 2.0.2，从项目工作目录以 python -B -u 运行各脚本，随机流 131401、131402 分别用于场景配对与镜像。没有实测机制值。〔[C05][C06][C09][C11][C23][C24][C25][C26][C27][C28][C29][C30][C43][C44][C45][N01]〕

**操作扫描。** 个人会话第 23996 至 24460 行，59 个工具输入，原始扫描记录含行号和输入摘要。命中为调用脚本文件名与扫描规则。手补嵌套调用，只有本次一次获准的原题包补发，另有本机偏好更正、文件读取、官方资料核查和本机验算。没有联系执行岗、没有读站端、没有删除，未改设计原件。截点后只做本地读取、文稿和文证核验。〔[C08][C09][C22][C33][C36][C42][C45][N01]〕

## 前提文件和使用范围

下列名称相同的前后两轮回执，以文末路径及摘要区分。〔[N01]〕

SUPERSEDED-OK THEORY_AND_R13_20261227.md 前提。一至四节，原判断与缩放界。〔[C01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r13_THREE_TABLES.md 前提。第十三版草案，第三步、统计支持和表一。〔[C02]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提。已签第九版，五套组合与继承规则。〔[C03]〕

SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 前提。组合的签署范围。〔[C04]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 背景。第三、四节旧总表，MTR 用本次已交汇总。〔[C05]〕

SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 背景。第三节的台账历史快照。〔[C06]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提。一至五节的策略、门和符号。〔[C07]〕

SUPERSEDED-OK gate_all.py 工具。文证核验入口。〔[C08]〕

SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 工具。核对纪律。〔[C09]〕

SUPERSEDED-OK claude_retry.py 背景。更早咨询的用量设置，不能替代实际新回执。〔[C10]〕

SUPERSEDED-OK tail.json 前提。第四节获准的汇总。〔[C11]〕

SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 前提。第二、三节投影与符号。〔[C12]〕

SUPERSEDED-OK cl298_core.py 前提。第一、三节门前得分、选参及执行。〔[C13]〕

SUPERSEDED-OK cl259_core.py 前提。第一、五节供窗与选参。〔[C14]〕

SUPERSEDED-OK claude_once.py 背景。旧调用已由新调用接替，只核出错原因。〔[C15]〕

SUPERSEDED-OK claude_sent.json 背景。旧请求已接替，只核实发参数。〔[C16]〕

SUPERSEDED-OK claude_usage.json 背景。零正文的旧回执，被本次补发接替。〔[C17]〕

SUPERSEDED-OK PRIOR.md 前提。第三节原先单独留存的预测。〔[C18]〕

SUPERSEDED-OK scales.py 背景。第一节旧手例。〔[C19]〕

SUPERSEDED-OK scales.txt 背景。第一节旧手例输出，用独立程序重算。〔[C20]〕

SUPERSEDED-OK QUESTION.md 前提。第五、六节匿名原题包。〔[C21]〕

SUPERSEDED-OK trace.py 工具。个人会话扫描模板。〔[C22]〕

SUPERSEDED-OK binding.py 工具。原依据核验。〔[C23]〕

SUPERSEDED-OK binding.txt 工具。原依据核验结果。〔[C24]〕

SUPERSEDED-OK fixed_recipe.py 工具。第一、二和四节独立复算。〔[C25]〕

SUPERSEDED-OK fixed_recipe.txt 前提。交叉误差与获准汇总的复核。〔[C26]〕

SUPERSEDED-OK pairing.py 工具。第二、三节配对分解。〔[C27]〕

SUPERSEDED-OK pairing.txt 前提。合成场景配对核对。〔[C28]〕

SUPERSEDED-OK mirror.py 工具。第三节镜像核对。〔[C29]〕

SUPERSEDED-OK mirror.txt 前提。镜像手例、有限步反例与恒等式。〔[C30]〕

SUPERSEDED-OK fable52_max_body.py 工具。专用请求构造与拦截。〔[C31]〕

SUPERSEDED-OK fable52_max_body.txt 前提。第六节原请求与新请求差异。〔[C32]〕

SUPERSEDED-OK claude_128_once.py 工具。唯一一次补发客户端。〔[C33]〕

SUPERSEDED-OK claude_binding.json 前提。离线配置绑定。〔[C34]〕

SUPERSEDED-OK prepare128.txt 前提。离线核验。〔[C35]〕

SUPERSEDED-OK claude_sent.json 前提。本次实发凭据。〔[C36]〕

SUPERSEDED-OK claude_http.json 前提。本次连接状态。〔[C37]〕

SUPERSEDED-OK claude_started.json 前提。消息启动。〔[C38]〕

SUPERSEDED-OK retry128.txt 前提。本机客户端完成记录。〔[C39]〕

SUPERSEDED-OK claude_usage.json 前提。本次正常结束与用量。〔[C40]〕

SUPERSEDED-OK CLAUDE_ANSWER.md 前提。第五节独立咨询原答。〔[C41]〕

SUPERSEDED-OK trace14.py 工具。会话扫描本轮程序。〔[C42]〕

SUPERSEDED-OK review_fable.py 工具。第五节核对咨询建议。〔[C43]〕

SUPERSEDED-OK review_fable.txt 前提。咨询意见的反例及复算。〔[C44]〕

SUPERSEDED-OK trace14.txt 工具。扫描原始输出和本轮文件摘要。〔[C45]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\THEORY_AND_R13_20261227.md | 66ebc970e239b714882df910381ea64b14ab2f5e8e7d71a2541dd38269bf8ac1
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r13_THREE_TABLES.md | e734485c4a8aeb5d330f6b0061edf3a13081b2cb0a0b09ec84fd713674b06b7c
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C04 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C05 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C06 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C08 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C09 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C10 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_retry.py | 2c3ff84fbd8462287070e2e18783b30e986af58ddeb6b6ea787100c9e243c1ca
C11 | sha | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8
C12 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C13 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C14 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C15 | sha | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\claude_once.py | da5c42345e9f3f89c8bbe1b9dd8bb4f5519692e51b99e5df6829fdc1df945599
C16 | sha | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\claude_sent.json | f193ff352f76d931c69c8fd0ef630de8f20273c0239989ac52f098694553a54d
C17 | sha | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\claude_usage.json | 4f6b4107df0ac04a634cadd43daebf2c1282f822c530f599ec81dbfffe43b6d9
C18 | sha | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\PRIOR.md | f384e973a6cf06141b55e32061ca2de7848c7e65721a184d1737fa2f2597699e
C19 | sha | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\scales.py | ec3afe3281eab882dcabba0c62c22998cdedce4641033cb2fa67d62b8b74de88
C20 | sha | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\records\scales.txt | 2334bc4c1d5ef8b8a64d2b5e7ee81d3b929d70fda52a6a21f14f93bf5ef2619e
C21 | sha | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\QUESTION.md | f00cad6d7cf96de9b6d2b4d9f593a5b64fc163eecee6fe0feff4669950d756a3
C22 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\trace.py | a41a19dc1bd35a1937a348cfca21f1c45e13767d59b9067c3d2c0855e9206f4a
C23 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\binding.py | dd020fe5386d83459be7070190c7a76a0923f33ce5334e0ac8643dbf26a36e8a
C24 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\records\binding.txt | 02368c84c0dfe6f46e1726509c2d853001805eb311025e4dc4db22c5d9527afe
C25 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\fixed_recipe.py | 2b070f41ba268a880b4db46cb2c790ef12547b306d15092cde2271a876d25508
C26 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\records\fixed_recipe.txt | dd67258858060bb255d815d531bd5556fc2bfb5020d39a5af1c6a41668e01059
C27 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\pairing.py | e727232179c83a01eb78f46b396c2a7d9007c2b1d698afbfece8fd0261f9d01a
C28 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\records\pairing.txt | d25eb9f7f39f97c75cb635111e1846f1b68b37525b34a069d304cccf0f0c1bad
C29 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\mirror.py | ad3cfebc0328ac001b5eeecd4348b445e88bcdd179a60b0c2c64c8c0c7a9136e
C30 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\records\mirror.txt | 384c2c6dcd64cdcf4de51426084b034a20b67d6b7bc7f4ec6c37edcc3cf99398
C31 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\fable52_max_body.py | ce77e66d5394ad775277e087e21f4b945656e0e2831bcd524179a346d3ce9d33
C32 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\records\fable52_max_body.txt | 55636cdec8c0515d04388eefc925c592b159aba77c06d8139e78707594b05664
C33 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\claude_128_once.py | 16b61e616ce00e69e832de7fff87c88ac3d57399afe160c02c8c40a0c1aa7632
C34 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\claude_binding.json | 91e7d1cd16f5e12a2a348bec91b5996205a2c6ec5305dcb7b77a5dea4b18fc4f
C35 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\records\prepare128.txt | f449d34d4bddedf145d793acbd466d6c04c1ce1ec3e3809f5307e6f3d2877ec7
C36 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\claude_sent.json | 266246b74f836fc848c252e0bc6418f9fda52170f3b6c51d89dab8564efb3f7e
C37 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\claude_http.json | 3bcb24a7ceef13cba6a41492766c0407862e222c12125a81875756a111ddf178
C38 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\claude_started.json | 952bcc547b8ccf31670a7236c5f1c76706533367190becb3332ece115723b5fe
C39 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\records\retry128.txt | 46a308744f6e0f75a08c1bc950b24dd87f9d00eaeebe18d154311f7ccfcf7715
C40 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\claude_usage.json | aa2080779d667d43cc3a45ef4a4babfd735a2c5b8672ef6953cacc7aefbc7726
C41 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\CLAUDE_ANSWER.md | 508eec3c146b80e021122916aece8e025477a6c7b154e1543c6571f0e0df3703
C42 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\trace14.py | 0aab5e81b915ffc472792db4d8dc3fe316141f125ebf6921d37b7e3029c8fdb3
C43 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\review_fable.py | 763df6ebf7eb1c17ab92beb8b334b5711a9d904fa690684d56f3c84a569ee3f4
C44 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\records\review_fable.txt | be400201c229709df14560ed3dcce18ac748d53880c92e6f1ebb0780658bffea
C45 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\records\trace14.txt | 96f619942a3a77b331b29afa0ab4a5f6e543fd2cf283704680265efe0c2e80dd
N01 | nocode | 本轮操作、已有授权、个人阅读和工具使用说明。
N02 | nocode | 本文独立推导、验算解释、适用假设、设计及写作建议。
```