# 保留完整先验时，奇异矩阵也能给出误差下界

Tier 1 - 内部科研审阅。删去有效列会夸大本窗策略的领先，局部改写补充 03 的证法即可保留原问题。本件只供讨论，未签署或下发。〔[C01][C17][N01]〕
Action: none

**结论。** 建议始终把未过门的两轴先验 $p_S$ 给第三步对手。即使矩阵奇异，也可以在每抽对全部原列造出严格可行的方向。以此证明下界，求解器本身可以是近似的。完整地保留原来的非负约束。本文只研究纸面修正和本机合成实验，MTR WOMD 依负责人决定按另行登记的第五格讨论，未读任何新的实测逐窗数据。〔[C01] 34–58、69–81，[C05][C06][C07][C17][C21][N01][N02]〕

## 一　为什么能绕过奇异性

固定一颗、一个速度组、一个出手状态和一次场景重抽。第 i 项含窗与帧，$c_i$ 为所在场景抽中次数，未抽中不计。$X_i$ 是该帧两坐标的全部动作列，u 是目标减校准输出，v 是 V 实际给出的位移。自由列 F 可正可负，列 P 只许非负。以下先写加权和，最后按相同的帧、窗、种子分母汇总。〔[C01] 28–36、50–58、69–73，[C07] 25–36，[N02]〕

$$
B^*=\inf_{w_P\ge0}\sum_i c_i\|u_i-X_iw\|,\qquad E_V=\sum_i c_i\|u_i-v_i\|.
$$

只要找到一组二维方向 z 满足〔[N02]〕

$$
\|z_i\|\le1,\quad (X^\top C z)_F=0,\quad (X^\top C z)_P\le0,\quad C=\operatorname{diag}(c_i I_2),
$$

则对任何允许的 w，$ \sum c_i\|u_i-X_iw\|\ge z^\top C(u-Xw)\ge z^\top Cu$。令 $L=z^\top Cu$，负值时可改用零方向。这里没有需要估计的最大权重，也没有要求原列线性无关。若误把 P 全部也强制正交，仍能给下界，但可能丢掉全部判别力。〔[C21][C23][N02]〕

**接回 D≤g。** 对同一个可行方向，设 $g=z^\top Cv$，$N=\inf_{w_P\ge0}\sum_i c_i\|v_i-X_iw\|$。有〔[C01] 76–81、300，[N02]〕

$$
L-E_V\ \le\ g\ \le\ N,\qquad
B^*-E_V\ \le\ g+(\widehat B-L).
$$

第一式左侧由 $E_V\ge z^\top C(u-v)$，右侧来自把 u 换成 v。第二式只需 $\widehat B$ 是原族可行误差的上界。若下界减去本窗策略误差严格为正，g 和 N 都必须为正。新动作很大并不强制对准，对准也不保证实际改善。若只问给定动作能否被这一族复制，N 不依赖评价目标。这里的“给定”仍包含既有拟合与规则。算法对一抽给一组方向，不存在据此保证新场景覆盖的结论。〔[C01][C17][N02]〕

## 二　怎样构造方向

1. 用任意数值方法先求近似解和候选方向 q。严格核对时以全部原列为准。候选方向先量化，逐帧在整数上核单位球。〔[C21][C33][N02]〕
2. 对需正交列集合 E，至少包含 F，可加已知希望活跃的非负列。记 $G=X^\top CX,\ m=X^\top Cq$。解 $G_{EE}h=m_E$，其余分量取零。**即使奇异也有解**。任意零空间向量 b 满足 $C^{1/2}X_E b=0$，于是 $b^\top m_E=0$。不同解给出的 $X_Eh$ 在所有正权帧上相同。〔[C21][N02]〕
3. 新方向 $q-Xh$ 的原列内积是 $m-Gh$。非负列中若有正值，把对应列加入 E 再解。原有等式不丢，每次至少加一列。最后所有原列逐项核符号。最多把每个非负列加入一次。这个处理只为下界构造可行方向，不改变允许的原始权重。〔[C21][C23][N02]〕
4. 由于 $c_i$ 是正整数，$\|X_i h\|\le s=\sqrt{h^\top Gh}=\sqrt{h^\top m}$。故 $z=(q-Xh)/(1+s)$ 可行。用 s 的向上界也可以。若权重已经除过样本分母，必须恢复整数次数或另除以最小正权的平方根。未抽中位置的 z 直接取零。〔[C21][C22][C23][N02]〕

辅助量 h 只用于修正方向。不能以它们替代第十五版右端的固定方案。左端取每抽方向下界减 V 误差的上包络，右端仍取原约定的实际可行权重，跨抽固定。每抽都只按本抽支持核。整族最差下端的夹法和 2,000 组抽号保持不变，数值证不出时原误差下界退零，照减 V 并保留抽次。〔[C01] 69–74、98–106，[C21][N02]〕

**为什么奇异性本身不会令最好下界变松。** 在本抽正权支持上，允许的全部位移 $K$ 是凸锥。若 $B^*>0$，以 u 为中心、半径 $B^*$ 的加权长度开球与 K 不相交。取分离超平面，其法向用加权内积表示并按对偶范数 $\max_i\|z_i\|$ 归一。锥包含零、且可任意正放大，故在锥上投影的上确界为零。开球投影的下确界是 $z^\top Cu-B^*$，分离给出它非负。结合前面的上限，存在方向恰好给出 $B^*$。若 $B^*=0$，零方向就够。这个结论与给同一组动作加多少重合列无关。〔[C01] 34–35、50–58，[C21][N02]〕

再设 $z^*$ 是这样的最优方向。若选入 E 的列都与 $z^*$ 正交，投影长度 $s\le\|q-z^*\|_C$，这里平方范数是各帧长度平方按次数相加。理由是修正量等于 $q-z^*$ 在该列空间的正交投影。这一步没有任何最小特征值因子。先只取自由列、以后只添违反符号的列时，对足够接近 $z^*$ 的 q，严格负的内积仍为负，故只会添入原来恰为零的列。这个极限论证仅说明有机会任意接近最好下界。若提前指定了不应正交的列或 q 不够好，仍可能很松，需要看实际缺口。〔[C21][N02]〕

## 三　怎么把“严格”落实到二进制输入

- 原列和目标逐列乘二的幂变成精确整数。正比例缩放保留自由或非负约束。用整数消元求一组解，零主元在半正定消元里要求对应余行及右侧都为零。再按原列检查等式和不等式。没有浮点秩阈值，也不把近乎平行当成平行。〔[C21][C22][C23]〕
- q 的整数分母为 $2^{30}$。量化只作用于候选证据。原始列不截断。先求每场景小型整数内积矩阵，再按抽中次数求和。随抽变化的内积分成小整数块相乘，每块乘积绝对值之和小于 $2^{53}$，在标准 CPU 双精度逐项乘加条件下精确，然后由大整数合并。Gram 次数汇总也满足同一限制。矩阵乘法依赖该算术条件，直接逐行的整数实现用作独立抽查。V 误差对实际提供的坐标做整数减法与平方根向上取整。原型按帧向上取到 $2^{-40}$ 毫米单位。按有理数汇总、排序和线性分位，浮点诊断及显示与判正分开。〔[C21][C22][C23][C33][N02]〕
- 对整数方向 Z，若 $G h=L_0m$ 仅在 E 上成立且 $L_0>0$，修正后的实向量为 $(Z-Xh/L_0)/(2^{30}+\lceil\sqrt{h^\top m/L_0}\rceil)$，这里 m 用整数 Z 计算。实现用交叉内积直接求方向目标值。常规场景无需把所有修正向量转成有理数。120 个随机小题逐个对照原坐标整行核算，另核极小列、只差末位、秩随抽变化、全零列和相反号的锥生成元。〔[C21][C22][C23]〕

## 四　同一反例、同一抽号及阳性对照

上次三类行中，未过门先验为 (2,2)、(0,1)、(0,0.5)，CG 只在第一行出手，N6 在三行均给 (0,1)，$p_S=p_G/2$。本窗动作和目标位移原来都等于 $p_S$。其中横轴与已有横轴成比例、纵轴有用。原样调用上次合成生成段，取得同一批抽号，按三类的出现次数等价压缩。〔[C13][C14][C17][C36][C37]〕

| 对手和情形 | 点差下界，毫米 | 重抽下端，毫米 | 正抽数 |
|---|---:|---:|---:|
| 移除两轴的旧简化 | 1/12 | 0.0683333329 | 2,000/2,000〔[C37]〕 |
| 两轴都保留 | 0 | 0 | 0/2,000〔[C37]〕 |
| 完整族，另加一次真实不可复制的正横移作为合成阳性对照 | 1/48 | 0.0177083333 | 2,000/2,000〔[C37]〕 |

第一行解析分位是 0.0683333333。第二行可由两轴各取一份，逐窗精确追平。第三行只在第二类行加 1/8 毫米横向目标、1/16 毫米本窗横向动作和 −1/4 毫米的非负权供窗列。该列不能反向，原族在此处最佳横向为零。下界每抽等于真实差。若给供窗列任意符号，本来追不上的也能追上。三者均为固定列手例，不模拟首读程序如何挑出该动作。〔[C36][C37][N02]〕

**第十五版性质 25 的同一手例。** 在原来的 x、底 B、x 这三列之外，再给 x+B 一列。若它限非负，原对手可行集合不变，换序也不变。算法给出 1.4142135605 毫米，离解析值约 $1.9\times10^{-9}$ 毫米，领先下界为 +0.296180，瞄准约 0.353553，新动作为 0.5。若改给自由符号，x 的系数自由意味着 B 也被间接放开。误差降至 1，领先变为 −0.118034。**同一组数值列、同一矩阵秩、胜负相反**，说明秩和列空间都不足以定义这道科学题。〔[C01] 296、300，[C42][C43][N02]〕

## 五　下界严格还需要看它有多紧

若一帧原残差精确为零，单位球内的多个方向都能支持该帧的误差。统一设零可能迫使别的帧大幅回缩。取一维共用修正，约三分之二窗目标为零，其余为一，原列和其一半并列。2,000 抽中，直接取符号且命中取零时，下界中位为 0.01111，真实最优中位为 0.33385 毫米。〔[C38][C39][N02]〕

可用 Huber 损失产生候选方向 $q=r/\max(\tau,\|r\|)$。单帧的原长度减投影，在半径外为零，在半径内为 $\|r\|-\|r\|^2/\tau\le\tau/4$。这只界定修正方向之前的这一项，不能代替最后对全部原列的核验。本次合成例取 $\tau=2^{-10}$ 毫米作为辅助候选，最终仍以原平均欧氏误差为目标。该重复列手例的最大实测缺口约 $1.22\times10^{-8}$ 毫米。〔[C38][C39][N02]〕

**算量实测的边界。** 以下使用结构相似的合成列，每窗 30 帧、每组一次 2,000 抽，五折倍率、两速度组和两种出手状态。四块共享一组场景抽号，分别有 10、10、7、7 列，一颗、第三步对手，每抽从同一组原样本拟合起步。浮点牛顿法只找候选解，证据在原列重做。每次计时将常用 BLAS 线程变量设为 1，两组有并行时段。本次使用合成数据，计时不含所有登记的对手、重启流程、固定方案的右端和文件读写。〔[C01][C33][C34][C35][N01]〕

| 合成窗数 | 单次完整基准耗时 | 其中方向严格核验与 V 上包汇总 | 首轮缺口中位数 | 首轮缺口超过 0.001 毫米的抽次〔[C01]〕 |
|---|---:|---:|---:|---:|
| 3,247 | 255.60 秒 | 22.26 秒 | 0.000000296 毫米 | 15/2,000〔[C34]〕 |
| 4,972 | 384.03 秒 | 34.78 秒 | 0.000000312 毫米 | 1/2,000〔[C35]〕 |

这里缺口是浮点可行解误差估计减严格下界，只用于分析求解精度。两组首次下端分别为 −0.310809、−0.031107 毫米。少数松界可能影响下端。所有抽次保留，表中墙钟为通过整数单位球检查的完整基准，包含造数、预计算和单一求解起点，不含单独的补候选研究、开发和首次中止记录。按相同工作量串行做三颗粗估约 13 或 19 分钟，不能用作真实全流程排期。〔[C33][C34][C35][N02]〕

同一 3,247 窗合成题在四块上复用原抽号，只对块内诊断缺口超过 0.001 毫米的情形补生成 Huber 方向。比较两套方向能核出的下界，逐块取大。首轮合计 15 抽超出阈值，补后零抽，最大诊断缺口为 5.25×10⁻⁷ 毫米，下端从 −0.310809 收到 −0.286136 毫米。仅作参照，逐抽浮点方案差额的相应分位约 −0.2861354 毫米。这里比较的是逐抽重新求解的质量，不能代替第十五版固定权重的右端。4,972 窗那组只对首轮超差的 944 窗块重复验证。该块第 1,542 抽的缺口由 3.9644 毫米降至约 2.42×10⁻⁷ 毫米。〔[C34][C35][C40][C41][C44][C45][C47][C48][N02]〕

## 六　对五格的建议

若只有 m 个场景携带某列与其他列的唯一区别，n 个独立场景等概率有放回抽 n 次，同时漏掉这 m 个场景的概率为 $(1-m/n)^n$。按 3,247 窗量级，m 为 1、2、3、4 时，2,000 抽预计有约 736、271、99、37 抽丢掉它们。举例只说明稀疏支持能影响下端，不表示任何格已经出现这些计数。抽号若来自不同母体，应按实际抽样单位重算。〔[C38][C39][N02]〕

| WOMD 模型 | 已有事实与对本问题的意义 |
|---|---|
| AutoBot | 既有记录中三颗跨折倍率分别出现 3、2、4 种。折间倍率变动使一套公共权重更难覆盖，仍需逐抽原列核验。自身可替换窗 4,972，另报共同 3,247 窗，不能换分母。〔[C01] 119，[C03] 55、60，[C08] 56、87，[N02]〕 |
| Wayformer | 可替换窗 S 对 CG 为 +1.773 [0.707,2.841]。在这里若完整族追平，只收窄对优势来源的解释，原固定臂比较不变。〔[C08] 87，[N02]〕 |
| NDPNet | 对 N6 为 +0.908 [0.166,1.638]，对 CG 为 +0.525 [−0.117,1.165]。不要从任一臂的出手率推断某个交叉块的秩。〔[C08] 67–68、87–88，[N02]〕 |
| DenseTNT | 主表的可替换窗点值偏向 CG，保留正控例外。重点是完整对手是否能复制本窗动作或达到同等误差，不能把下界未过当作已经追平。〔[C08] 76–89，[C17][N02]〕 |
| MTR | 可替换窗 S 比借菜单高 1.065 [0.396,1.746]，比 CG 高 0.220 [−0.377,0.815]。CG 关闭的 2,120、2,222、2,795 窗尚不能确定其中 N6 单独开启且有新增方向的窗数。查同配方替换和整族复制仍各有价值。〔[C10] 26、33、36，[N02]〕 |

这些是不同预测器在共享场景上的比较。已有点差与机制量 $B_3-E_V$ 不同，三颗拟合或五个模型都不当作独立的新数据集。没有一个真实格的矩阵秩、下界精度或实际用时能从这些汇总推出。即使完整族的左端为正，仍只排除了指定配方集合。是否携带先验外信息沿上轮审阅的限制。〔[C01][C08][C10][C17][N02]〕

## 七　我建议写进后继稿的最小改动

- 第 54、121 行及性质 33 保留两个未过门轴。允许对候选求解作内部变换，最终方向、权重符号及误差对全部原列核实。原族无法证明时按原来零下界处理，不能缩小族再用原来的整族措辞。〔[C01][C17][C37][N02]〕
- 第 70、103–106 行和性质 24、25 将“验逆成功”改为足够条件之一，另准完整原列的可行方向。对奇异手例验能否恢复已知结果。原有每抽权重重调、组别、符号、同一抽号、右端、定量读法和 0.001 毫米重解规则不动。下界证实的误差取大，可行方案的误差取小。〔[C01][C21][C43][N02]〕
- 第 79 行和性质 29 若用可行方向法，瞄准取同一组已修正、已缩放的方向。若以零下界替代负方向目标，也同步用零方向。用经上包的原始可行误差计算严格缺口后再代入宽度。保留既有宽度与稳定性读法。〔[C01][C21][C43][N02]〕

三项只针对这条证明，不改变已签学生或替换主问题。此前的供窗掩码和 ρ 读法修订仍适用。建议不再增加新的科学对照。〔[C05][C06][C17][N02]〕

## 八　证据与范围

本次为内部研究问题，没有执行派发或签字。原判据对应文件、判断件、上次讨论与回执经核符，相关旧文和代码按相同摘要复用。第零步记录见 C20，无本次新增派发的验收条款。未开展真实数据读取、站端查询、外部付费咨询或协调发令。以前论文读数来自已交汇总，未访问真值、私有逐窗数据、预测流、封存件或保管人目录。〔[C02][C04][C15][C16][C18][C19][C20][N01]〕

**第一次中止如实保留。** 原型的候选方向经浮点归一再截断，小组第 1,070 抽的一个量化向量为 (13,−1073741824)，大组第 507 抽为 (1,1073741824)，平方和分别多 169 和 1 个整数单位。整数守卫正确拒绝，未将失败当作零下界。用单独脚本回放原值，另存候选生成版本，在截断前统一乘 $1-2^{-40}$，原始列、抽号、整数核验、阈值和约束全不动。原版、错误、两次诊断、原因及改动行、后继版均留。〔[C21][C24][C25][C26][C27][C28][C29][C30][C31][C32][C33][C34][C35]〕

**复现。** 本机 Python 3.9.13、NumPy 2.0.2，以 python -B -u 调用同目录脚本。OPENBLAS_NUM_THREADS、MKL_NUM_THREADS、OMP_NUM_THREADS 设为 1。exact_cases、replay_same、corners、direction25 不带参数。bench_fix.py 的两组参数为 3247 2000 和 4972 2000。种子为 12281802 加窗数。hubertail.py 与 huber_large.py 重建两种规模的首块。all_tail.py 在本机以三个工作线程复核小组的全部块，仅用于额外诊断。输入摘要和命令依据见脚本及各记录。未跑真实运行环境，也未主张本原型可以直接签发评分。〔[C20][C21][C22][C33][C34][C35][C36][C38][C40][C42][C44][C47][N01]〕

**本线程扫描。** 以本机本轮记录第 26021–26723 行为底单，共 88 次工具输入。原始扫描附于 C50。第 26134 行两次 truncate 是方向量化代码的注释，第 26168 行 del 是 Python 解除合成数组变量绑定。嵌套工具与截点后操作由人工补列，涉及技能及点名材料阅读、统筹文字状态查看、合成计算、本目录文稿新建和文证核验。早期一处显示片段的索引超出预期，未写文件，续按绑定清单定位。没有向执行方发令、接站、删除文件或改动已交件。〔[C15][C16][C21][C24][C49][C50][N01]〕

## 前提、背景与工具逐件索引

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md 前提，问题定义、算法口径和性质，第1–7节〔[C01]〕

SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES_2.txt 前提，本稿对应新回执，第8节〔[C02]〕

SUPERSEDED-OK JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.md 背景，倍率与补两轴的判断〔[C03]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.txt 前提，判断件对应回执，第8节〔[C04]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提，已签重配定义，第1及7节〔[C05]〕

SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 前提，既有签署范围，第7节〔[C06]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提，坐标、分母、臂，第1节〔[C07]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 前提，旧总表已有比较，第6节〔[C08]〕

SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 背景，台账快照限定审计贡献〔[C09]〕

SUPERSEDED-OK READING_MTR_S_CG_20261227.md 前提，MTR 已有比较与分母，第6节〔[C10]〕

SUPERSEDED-OK cl298_core.py 背景，直接先验实现〔[C11]〕

SUPERSEDED-OK cl259_core.py 背景，速度层方向与门〔[C12]〕

SUPERSEDED-OK directions.py 前提，上轮合成原生成，第4节〔[C13]〕

SUPERSEDED-OK directions.txt 前提，上轮反例输出，第4节〔[C14]〕

SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 工具，核对纪律〔[C15]〕

SUPERSEDED-OK gate_all.py 工具，文证核对〔[C16]〕

SUPERSEDED-OK DIRECTION_R15_REVIEW_20261228.md 前提，上次反例、保留意见，第4及7节〔[C17]〕

SUPERSEDED-OK CLAIMS_DIRECTION_R15_REVIEW_20261228.txt 前提，上次文件回执，第8节〔[C18]〕

SUPERSEDED-OK premise.py 工具，本次依据核对〔[C19]〕

SUPERSEDED-OK premise.txt 前提，原件身份核符，第8节〔[C20]〕

SUPERSEDED-OK witness.py 前提，原列方向证法，第1–5节〔[C21]〕

SUPERSEDED-OK exact_cases.py 工具，整数逐行交叉核验〔[C22]〕

SUPERSEDED-OK exact_cases.txt 前提，退化例与小题验证，第2–4节〔[C23]〕

SUPERSEDED-OK bench.py 工具，初次测时，因方向舍入失败已由 bench_fix.py 接替，仅为保留第一次问题〔[C24]〕

SUPERSEDED-OK bench_a.txt 工具，首次小组错误记录，仅供诊断，已由 bench_a_fix.txt 接替〔[C25]〕

SUPERSEDED-OK bench_b.txt 工具，首次大组错误记录，仅供诊断，已由 bench_b_fix.txt 接替〔[C26]〕

SUPERSEDED-OK raw_proposal.py 工具，大组首次诊断〔[C27]〕

SUPERSEDED-OK raw_proposal.txt 前提，大组首次错误原值，第8节〔[C28]〕

SUPERSEDED-OK raw_proposal_a.py 工具，小组首次诊断〔[C29]〕

SUPERSEDED-OK raw_proposal_a.txt 前提，小组首次错误原值，第8节〔[C30]〕

SUPERSEDED-OK bench_change.txt 工具，方向提案修改原因和逐行差异〔[C31]〕

SUPERSEDED-OK bench_change_a.txt 工具，小组适用范围补记〔[C32]〕

SUPERSEDED-OK bench_fix.py 前提，合成计时与计算范围，第5节〔[C33]〕

SUPERSEDED-OK bench_a_fix.txt 前提，合成计时与缺口，第5节〔[C34]〕

SUPERSEDED-OK bench_b_fix.txt 前提，合成计时与缺口，第5节〔[C35]〕

SUPERSEDED-OK replay_same.py 工具，同一抽号复现与阳性对照〔[C36]〕

SUPERSEDED-OK replay_same.txt 前提，两种对手及阳性对照，第4节〔[C37]〕

SUPERSEDED-OK corners.py 工具，拐点和稀有方向计算〔[C38]〕

SUPERSEDED-OK corners.txt 前提，拐点和场景计数，第5及6节〔[C39]〕

SUPERSEDED-OK hubertail.py 工具，单块补候选计算〔[C40]〕

SUPERSEDED-OK hubertail.txt 前提，单块缺口，第5节〔[C41]〕

SUPERSEDED-OK direction25.py 工具，性质手例与正负约束〔[C42]〕

SUPERSEDED-OK direction25.txt 前提，同一矩阵不同约束，第4节〔[C43]〕

SUPERSEDED-OK all_tail.py 工具，按相同四块复核补候选〔[C44]〕

SUPERSEDED-OK all_tail.txt 前提，四块补候选结果，第5节〔[C45]〕

SUPERSEDED-OK scope.py 工具，初拟扫描清单，尚未运行，增加大组验证后由 scope_final.py 接替〔[C46]〕

SUPERSEDED-OK huber_large.py 工具，大组缺口的第二方向生成〔[C47]〕

SUPERSEDED-OK huber_large.txt 前提，大组缺口核对，第5节〔[C48]〕

SUPERSEDED-OK scope_final.py 工具，最终扫描〔[C49]〕

SUPERSEDED-OK scope_final.txt 前提，本次范围扫描，第8节〔[C50]〕

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md | 8048eabd9287861f8028ad00d7c359b7d28b2e70f361cfefaf6a955b8b7098f2
C02 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES_2.txt | 4c7e1d72daff8d21b59ed6bf93d679e7b69ed6ee34f310c61de8df39c5ee9c5e
C03 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.md | 98f1bad475abbef4218d4bd5934349c38732fb33e249796faa58ae20402d37f7
C04 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.txt | 48177daa1657c9d4c67af142ce1a302d656f8f8da108bb6c1f9760f3fbf75d4d
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C06 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C08 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C09 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C10 | sha | T5\cl_mainline_private_20261226\cl_mtr_womd_1227\READING_MTR_S_CG_20261227.md | e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17
C11 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C12 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C13 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\directions.py | 526908ca83075c82a1e73491b56fc9cde53777527d3cb39b3989a696752ff321
C14 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\records\directions.txt | ab23ec45bcc98655e7a7479773c83ec7c736c916f089208fc2e06bf1c52265ea
C15 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C16 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C17 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\DIRECTION_R15_REVIEW_20261228.md | c4e58e731c311355de94380dedf2e1b73acedabbab75e2e88b121335d7c52853
C18 | sha | T5\cl_mainline_private_20261226\neighbour_direction_r15_1228_01\CLAIMS_DIRECTION_R15_REVIEW_20261228.txt | 79c11e286e2e16142ba90c080f9878aec91f856b07d667f2d9aef16652dca8f7
C19 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\premise.py | 61229edd8e869085c07ab9f06e8e159319f5bed5239b00b659c74399607a9fdc
C20 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\premise.txt | 49cfdcfbcc972c44c5b83e13d23f06e6c1ebe1988a303e0fd0d0e7a801ab72cb
C21 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\witness.py | 1b43956ae975b5f00b61a5035d7bc8546427be445c74b937aa40305330aef27e
C22 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\exact_cases.py | 6b0c26fbc02a710e76877d9e490e535351cedc84f19c13e06659ff55e63d04aa
C23 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\exact_cases.txt | dd7cff451d41a7801ccba125e10ee88ce8ce96d6dd5f75ca7887b84c602cc255
C24 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\bench.py | c6e9998b01ba7295561ba4e220cf9c9b2550e50e373e2da6acd448bc5d7ebcca
C25 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\bench_a.txt | 192bf190d7ed3bedd9fbacbf37f3b56d5a6db44efb6e74d03b77c0206d06c770
C26 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\bench_b.txt | 972dbc6063ad2402cd1924eb3d3a9f4797be10c24cf85fc4f00b3163b7a5d5a9
C27 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\raw_proposal.py | 6e81791432a9d582f5eaa42478109d0006b7d9e79a681f9dfa92b365814f990e
C28 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\raw_proposal.txt | 68c83d353ca477ad1d4eec089e842132ee2d25af55f50b118f6f2f67b1681c20
C29 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\raw_proposal_a.py | 43ee325ba750d91987bf3f5948f0f3431d46a3c60506e4637aca32b454bcf30c
C30 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\raw_proposal_a.txt | 38b3a3aea39fdb90ee92ff94eee6b2686599f54d5735a0cb20ec76415f00161d
C31 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\bench_change.txt | bab32be5c148088fd702b6cb610ecbc26b4ecef9c76feca3bd28cf277b37d013
C32 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\bench_change_a.txt | 39de8e27de266e271008c165d2b0daac7a0c42c7adfbaf0a0bbe5332112c2378
C33 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\bench_fix.py | 55225acbc97026514827650833bf942de62d1939749c45b5024ecadcb2f82b29
C34 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\bench_a_fix.txt | 8defd49457e1a07231aaf5ec19d09f1f4434359d6886ba0b5a8de12bc2476cab
C35 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\bench_b_fix.txt | 86ee179dc94225a2f55e28e200a5d392fb7d226d6ea880fde57656b808bf5b40
C36 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\replay_same.py | 8f865e54b7c7e7a250860a6e2520c4e4143daa318635941507acd1aa9ce9b60f
C37 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\replay_same.txt | 13c69e053b544706e18124306eec1f567364611e28c353a2230ac035a9b15551
C38 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\corners.py | 463221a6c785f6fb280e45db615ef980d08f74b3ce6556c3f3df238730865d9a
C39 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\corners.txt | 010cd8e03b8080f0f5324199e51bd04887424d6fed49039f62022524e6ddb91b
C40 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\hubertail.py | 4015ab7505f7318b27562ce776ffed44a741f0044f03b421790fa0b140bc8726
C41 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\hubertail.txt | 61d59fcc96ce7da65e3af161d5d2afc11e6aa66f8ffa8668b2a4a14353663a07
C42 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\direction25.py | cc51a490ad8720d64627594b8d4e38bd67d1725a7dddaba5da5a09fe934a0eba
C43 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\direction25.txt | ada590578139a2261be410cb927be72288bae38a6c24cdc28da6888309a56636
C44 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\all_tail.py | 7fd358c32d1b40270f606f74d992db414d6a31b33b9624cd469a89a856acf568
C45 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\all_tail.txt | 2983555534f7f90a615944b4e93183682a2f0e9eac464ff619129ad15667e969
C46 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\scope.py | af0c01e49e73b52dce6ca568ed52359bd206de579c55bc58be351e1c56dcc487
C47 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\huber_large.py | 03023762a643db6407f25d2485cab5d9f9edf386d61e629ba6a2d0a83125744c
C48 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\huber_large.txt | 09b1ba8683298c59f2c6257b40e203438c41cc74c39db1eb1e9489d0eb4305c3
C49 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\scope_final.py | 9100d3207213de572b776b35cdd9aa03780f4899e1958c29bb596278681f7325
C50 | sha | T5\cl_mainline_private_20261226\full_prior_r15_audit_1228_01\records\scope_final.txt | 27e894813e835f1a779a38cbd264172e1b51f230768000799d156c30846d663b
N01 | nocode | 本轮范围、本人决定及审阅过程。
N02 | nocode | 独立数学推导、解释与科学建议。
```