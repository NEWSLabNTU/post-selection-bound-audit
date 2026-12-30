# 学生离条件平均动作还有多远

Tier 1 - 负责人内部讨论。把模仿误差当成均值拟合误差会误判菜单信息的来源，读数前可修正。〔[C01][C02][N01]〕
Action: none

**结论。** 只凭每个不同先验一次实现的折外预测，没有普遍足够紧的统计上界。若存在完整先验相同的独立重复，折外预测能给出明显更紧的界。在两个合成世界中，一个简单的配对内积甚至能精确区分二者。是否有条件在真格上使用尚未核实。此次只有本机纸面推导、合成复算及两家匿名方法咨询。无新读数、无实验指令、无新签署。〔[C18][C23][C25][C27][N01][N02]〕

## 1　为什么普通折外误差再准也不够

对每个已拟合的外折、拟合实例分别定义条件分布。X 是不查本窗候选时已有的量，包含先验特征、分层、部署资格、确定直接部分 d、学生 f 与组合系数 a 的全部量。训练结果固定。U 是目标减校准输出，S 是教师的实际位移，关门仍进分母并取零。J 是逐帧二维欧氏长度的均值。先在每颗每窗算距离，再按原场景权重汇总。〔[C02] 37–61、78–85，[C04] 32–34，[C05][N02]〕

记 R=a(S−f)，t(X)=E[R 给定 X]=a(m−f)，m=E[S 给定 X]，B=E J(t)。同权重改善 Γ=E[J(U−d−af)−J(U−d−aS)]。这是我上次建议的量，单独列在已签丁行之外。〔[C01] 62–84，[C02] 69–72，[C03][N02]〕

若 E[S 给定 X,U]=m，则固定 X、U 后对实际教师误差取 Jensen 下界，再用三角不等式，得 Γ≤B。完整条件独立足以推出这个均值条件。另一方面，B≤H=E J(R)。难处是每一窗恒有实际改善≤J(R)，哪怕菜单完全知道未来。把 Γ 和 H 比，永远没有严格越界的机会。〔[C01][C18][C24][C25][N02]〕

把帧也按均匀权重视为抽样单位，记帧下标 j，Q=E‖Rⱼ‖²。〔[N02]〕

$$
Q=\underbrace{E\Vert t_j\Vert^2}_{P}
+\underbrace{E\Vert R_j-t_j\Vert^2}_{N},
\qquad B^2\le P,\quad H^2\le Q .
$$

要从 Q 得更小上界，缺的是随机部分 N 的**下**界。把 S 回归到 X，验证集预测误差估计的是噪声加拟合误差。往下扣掉全部验证误差、把不同学生的分歧当噪声、把同一场景三颗模型当同一教师的独立实现，都可能扣过头。更好的折外学生相对原学生能追回的平方误差给 P 的是下界。第九版要求报告的相对零预测的降幅还缺绝对尺度及相应 a² 权重，本身也不等于 Q。〔[C02] 47–61、83，[C24][C25][N02]〕

如果只保留 Z=学生输出或速度层，E J(E[R 给定 Z])≤B。把这个较小的数当上界，正好会把先验本来足够的世界判成需要查询。〔[C25][N02]〕

## 2　同权重，完全相同的表面现象

两个独立先验符号 x、y，各取 ±1。U=S=(1,σ)，f=(1,0)，d=0，a=1。取 σ 与 xy 同号的概率为 (1+k)/2，所有帧相同。k=1 是原来先验乘积世界，k=0 是独立信号世界。逐个枚举先验、动作和独立的第二次动作。以下距离均用合成单位。〔[C08][C09][C24][C25][N02]〕

| k | Γ | H | Q | 真正 B | 同先验两残差先平均再取长度的期望 | 配对内积期望的平方根 | 核对 |
|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | [C25] |
| 0.75 | 1 | 1 | 1 | 0.75 | 0.78125 | 0.75 | [C25] |
| 0.5 | 1 | 1 | 1 | 0.5 | 0.625 | 0.5 | [C25] |
| 0.25 | 1 | 1 | 1 | 0.25 | 0.53125 | 0.25 | [C25] |
| 0 | 1 | 1 | 1 | 0 | 0.5 | 0 | [C25] |

逐项结果见原始输出。这里 t 的纵向分量为 kxy，两个同先验独立残差的纵向乘积期望为 k²。由于每一个 X 下条件均值的长度都相同，平方根这一界取等。〔[C24][C25][N02]〕

上轮 256 个先验状态的非线性反例也重算了。先验内生世界与独立世界的 Γ 和 H 都为 0.20220。两者 B 分别为 0.20220 和 0。先平均再取长度的上界分别为 0.20220 和 0.14965。内积平方根分别为 0.27781 和 0。不同 X 的条件均值大小不齐时，平方根可能反而松，不能承诺它总比 H 小。要作统计推断，须处理择取多个估计界的不确定性。〔[C08][C09][C24][C25][N02]〕

**为什么完整 X 有用又仍会不够。** 总体联合分布给出 m，只要知道总体分布就能算 B。有限数据下，取很多等概率的 X。预先给每个 X 抽一枚符号，永久固定为一张查表规则。对每张固定表，S 可由 X 算出，B=1。对另一总体，每次见 X 都重抽独立符号，B=0。看 n 个独立场景，若没有重复 X，随机查表混合和独立世界的数据分布相同。任何对所有固定表都有 95% 覆盖的上界，在独立世界里低于 1 的概率至多为 0.05+n(n−1)/(2M)，M 为状态数。举例 n=5,858、M=10¹²，该上限约 5.002%。这里 M 是手设数，n 仅作量级示意。没有把两个总体的可观测联合分布说成完全相同。〔[C18][C25][N02]〕

## 3　什么条件能压低上界

在同一拟合、同一外折内，以不依赖 S、U 的方式配对。令 i、l 是不同独立场景，X 完全相同。相同权重的两个 R 条件独立同分布，保留原先验分布或按原权重修复。〔[C18][C23][N02]〕

$$
B\le C_{\rm pair}=E J((R_i+R_l)/2)\le H,\qquad
B\le\sqrt{E\langle R_i,R_l\rangle_T},
$$

其中内积先在每帧算再平均。第一式只需边际均值正确。第二式用条件独立消掉波动的交叉项，识别 P。两式都只需动作。匹配缺口不能删，未配到的部分保留 H。实际平均内积是估计量，负抽样值截为零也不构成置信上界。比如符号取正概率 0.75 时 B=0.5，一对观测先平均再取长度，有 3/8 概率给出零。〔[C24][C25][N02]〕

有一个实际可用的**有条件置信上界**。固定外折训练结果和本折 X，n 个等权独立场景，预先知道 J(R)≤K。将同 X 配成不重叠的组，单个未配场景作一组。组均值取 J，再按组大小加权得到 Ĉ。记 B_X 为这些设计点上条件均值误差的平均。以至少 1−α 的概率，〔[C26][C27][N02]〕

$$
B_X\le\widehat C+K\sqrt{2\log(1/\alpha)/n}.
$$

理由是对每组取其真实条件均值的单位方向，零帧取零。沿该方向的观测投影在 [−K,K] 内，期望平均即 B_X，实测平均不大于 Ĉ。用独立有界和的单侧集中界即可。这些方向只在证明中出现。样本最大值不能当作先验已知的 K。这也不是对未见场景总体的无条件保证。〔[C26][C27][N02]〕

如果只有近邻，用 t_i、t_l 表示各自条件均值。在给定配对设计、边际保持条件均值且两场景独立时，精确式是〔[C24][C25][N02]〕

$$
\frac{\Vert t_i\Vert_T^2+\Vert t_l\Vert_T^2}{2}
= E[\langle R_i,R_l\rangle_T\mid X_i,X_l]+\frac12\Vert t_i-t_l\Vert_T^2 .
$$

这里平方范数是逐帧平方长度的均值。漏掉最后一项会向下偏。第一种长度界也要加每对 J(t_i−t_l)/2。即使两个 X 只差 10⁻⁹，先验中一个阈值仍能决定相反动作。配对平均为零，实际 B=1，交叉内积是 −1。确认了均值变化上限才可把近邻当证据。没有这一依据，就把 2(Γ−C_pair) 的正部读成零假设所需的最低平均差，限等权全配对总体。〔[C24][C25][N02]〕

## 4　有重复时，可以绕开未知的条件平均动作

以下直接检验 U 与 S 在 X 给定后的独立性。它用到了比条件均值相等更强的交换性。它给的是**零假设下可见改善的比较线**，并不宣称求得 B。固定训练的一颗一折，独立场景，精确同 X 的等权端点，不用教师或未来挑配对。给定每对无序残差、X 和目标，零假设使每对分配独立公平。以下只在证明里把分配换过去，实算无须计算交叉轨迹误差。〔[C23][C26][C27][N02]〕

令每对合计权重为 w，记 C 为各对 J((R_i+R_l)/2) 的加权和，未配到的窗直接加各自权重乘 J(R)。每对令 d_pair=J(R_i−R_l)。由凸性，原分配与反分配的成对平均改善，再取两种分配的平均，不超过该对残差均值的长度。两种分配下的成对改善相差不超过 d_pair，因为每个端点损失变化都受这个距离限制。〔[C26][C27][N02]〕

因此对全部分配，随机波动是独立正负号的和，每项振幅不超过 w·d_pair/2。用 cosh(x)≤exp(x²/2) 即得零假设下的单侧水平 α 比较线〔[C26][C27][N02]〕

$$
T_\alpha=C+\sqrt{\tfrac12\log(1/\alpha)\sum_{\rm pairs} w^2 d_{\rm pair}^2}.
$$

若实测 Γ̂>Tα，才拒绝该零假设。只需已有的同支持 Γ̂ 和由折外预测算出的两个和。若 Tα≥实测 H，连理论最有利的 Γ̂ 都过不了这条线，只查预测就能筛掉无分辨力的设计。未配到任何窗时退回 H。若配对通过观察 S 的正负挑出来、用了不等先验、场景相关或冻结过程受测试行影响，则不能沿用公平交换。〔[C23][C26][C27][N02]〕

**数值核对。** 40 对中 20 对符号相反，C=0.5，单侧 α=0.025，Tα=0.80368，Γ̂=1 足以越过。若只有 7 对相反，简单界变为 1.00466，已经不够。这是对指定界的分辨力说明。恰在 Γ̂=H=1 且 k 对相反的手例，零假设要所有相反对同时给出最有利的分配，概率至多 2 的负 k 次方，这个更尖的界到 6 对即可用。另对 1,000 组各 8 对问题枚举全部 256 种分配，未见均值、振幅或尾界违反。〔[C26][C27][N02]〕

真实评估的三颗不能视为三次独立抽样。五折训练也相互牵连。若每个单独拟合和外折确实满足上述条件，可预分错误概率逐块求界，再按原权重合成，用并集界控制整体。例，一格三颗五折 15 块，把 α 分成 15 份，不要求这 15 块之间独立，但不能牺牲块内条件。合并训练依赖、重复窗口和模型间选择不能靠普通固定输出重抽解决。上面的 40 对是单块示意。〔[C02] 47–61、83，[C04] 32，[C26][C27][N02]〕

## 5　如果只有已签的丁行

丁是重配后的学生组合减本窗组合，F 是把原本窗权重直接给学生所得到的预测，记重配后的学生预测为 F学。令 D换 为 E J(F学−F)，只需重配前后预测。逐窗三角不等式给出〔[C01] 62–73，[C02] 68–81，[C30][C31][N02]〕

$$
丁-D_{\rm 换}\le \Gamma\le 丁+D_{\rm 换}.
$$

同一受评样本也逐项成立。若丁的实测点值减实测 D换 已高过上一节的线，即使没有另存 Γ̂ 也足以作那一项判断。若低于该线，没有分出。若原先只留下标量丁而没有相应预测和系数，不能反推 Γ。若已有逐窗误差和相应预测，在原许可内还可把各条可用轨迹给出的反三角下界逐窗取最大，缩小区间。此次未取这些记录。〔[C30][C31][N01][N02]〕

同一 40 对手例中，本窗系数为 1，重配的学生系数为 0.9 时，丁−D换=0.90499，足以越过 0.80368。重配到 0.5 时，丁更大，保守下界却降至 0.61803。因而，若还有原本就获批的评分机会，直接记录固定权重误差更干净。不为本问题另开真实评分。〔[C30][C31][N02]〕

## 6　没有精确重复时，给论文留下一条有意义的必要条件

若想用“只是学生没学好”解释正的总体 Γ，在均值零假设下必须有 P≥Γ²。P/Q 是用完整 X 预测学生加权残差、相对预测为零的最优平方误差降幅。因而 Γ²/Q 是至少还需从 X 找回的平方比例。Q=0 时两种输出相同。这个比例不是对菜单信息量的估计。〔[C18][C23][C28][C29][N02]〕

用已有分组还能做得更紧。把帧和拟合身份放进先验，按先验能决定的组 g，例如两档速度，记组质量 p_g、h_g=E[‖Rⱼ‖ 给定 g]、z_g=‖E[Rⱼ 给定 g]‖。未知的 b_g=E[‖tⱼ‖ 给定 g] 满足 z_g≤b_g≤h_g 且加权和不低于 Γ。由 Jensen，有〔[C28][C29][N02]〕

$$
P\ge\min\sum_g p_g b_g^2,\qquad
b_g^*=\min(h_g,\max(z_g,c)).
$$

若最低值已够，用 z_g。否则挑 c 使加权和等于 Γ。因为各组都是同一个平方代价，能从较大的自由项挪给较小的自由项就能降低总成本，直到自由项相等。没留组内向量均值时可把 z_g 放宽为零。若另有可辩护的噪声下界 ν，就可反向求出 B 的上界，即满足该平方预算不超过 Q−ν 的最大加权和。没有 ν 时仍只能用 H。〔[C28][C29][N02]〕

合成两个等权组，h 为 0.1、1.9，组均值都为零，Γ=0.8，Q=1.81。粗界要求至少解释 35.36% 的平方残差，利用两组限额后要求至少 62.43%。我构造了确实完全没有新增信息且恰好取等的世界。这个数能提高替代解释所需的能力，但不能把它排除。另验 1,000 个有零动作的有限条件分布，未见违反。真实分析中把样本点值代入只能作事后敏感性描述。〔[C28][C29][N02]〕

## 7　两家独立咨询后，我保留的改动

**Astra 的比较线直接用上了 D≤g。** 这是本轮最有价值的补充。它也解释了为什么精确重复和速度层在这里扮演不同角色。令 r 是 U−d−af 的逐帧单位方向，零帧置零。取 G 为相同完整 X 的组，组内残差均值记作 R̄，残差去组均值后记作 e。等权独立场景、一个固定外折与实例，n 为样本数。定义〔[C01] 75–84，[C36] 566–645，[C44][C45][N02]〕

$$
C_G=\frac1n\sum_i J(\bar R_{G_i}),\quad
W_1=\frac1n\sum_i J(e_i)^2,\quad
W=\frac1n\sum_i\|e_i\|_T^2 .
$$

逐窗用 D≤g，组平均项逐帧用单位向量托住，得到〔[C36][C44][C45][N02]〕

$$
\widehat\Gamma\le C_G+\frac1n\sum_i\langle r_i,e_i\rangle_T .
$$

在给定 X 后 U 与 S 独立的零假设下，固定全部 X、R，记 b(X)=E[r 给定 X]。各项条件独立，各组求和的条件期望是零，因为组内 b 相同且 e 合计为零。单项绝对值上界可以从 Astra 使用的均方根收紧为 J(e_i)。由有界独立和的单侧集中界，以至少 1−α 的条件概率有〔[C36] 600–645，[C44][C45][N02]〕

$$
\widehat\Gamma\le T_G=C_G+\sqrt{2\log(1/\alpha) W_1/n}.
$$

无需为总体动作设长度上限，也不需打开 r。用观测动作固定后的这个推理需要较强的条件独立，不能只假定条件均值相等。被比较的 Γ̂ 必须和 C、W 对应同一批支持及权重，可用第 5 节的确定性下界代替。若提前决定使用这条线，不能再按哪条最容易通过来选择第 4 节的线。若多个界均以相同的 X、R 为条件有效，且选择只用所条件化的设计，则可在看结果前按设计选。〔[C23][C36][N02]〕

**独核。** 取 80 窗，每个先验状态重复 20 次，α=0.025。在乘积世界，Γ̂=1，比较线为 1。在独立世界的一个精确平衡样本中，Γ̂ 仍为 1，比较线降为 0.30368。若只按预定的 40 对分组，半数相反，比较线为 0.71473。所有 X 唯一时，线回到 Ĥ。如果误把学生输出当完整先验，乘积世界也会得到 0.30368，错误排除一个完全可由先验计算的动作。另对 160 组合成设计各枚举 4,096 个可能未来，未见越过名义错误率。单独一个平衡残差、未来符号独立的世界实际误判率为 13/4096。这里的枚举用来检验公式，覆盖保证来自条件推导。〔[C44][C45][N02]〕

若只按速度或预测值分组，须另加组内条件方向均值的异质性代价。令 η² 为各 b(X) 与本组 b 平均的均方距离，逐帧取平均。右边应加 η√W。η 不知道时，取 1 虽安全，却又退到不能拒绝。若 W>0，正部 (Γ̂−T_G)₊/√W 是在这个零假设下、相同误差水平上所要求的最低异质性。这个量和第 6 节讲的学生遗漏比例涉及不同的未知量。〔[C36] 624–645，[C45][N02]〕

**另一项关键推导。** 对单一固定拟合，不限制可能的真值范围时，B 这条总体线本身已紧。令 h 是 t 的逐帧单位方向，零分量任取单位方向，取 U=d+af+c h。它只依赖 X。当 c 增大，单窗两误差之差趋向 h 与 R 的平均内积，绝对值受 J(R) 控制。取期望、再取极限得到 B。因此，仅假设可积并给定动作联合分布，很难再靠改写三角不等式缩小这个最坏情形。这个构造不要求多个训练实例共用同一未来，也未施加真实运动可行域。〔[C36] 88–120，[N02]〕

**Claude 建议反问先验至少要解释多少。** 接受 Γ₊/H 这个长度比，H 为零就不报。它和第 6 节的平方比例不同。混合符号世界中二者对原学生都等于 1。若学生真达到条件平均，给它代替原学生，教师相对它的改善是 1−k²，只有此时读法改变。我不把分组估计的期望偏大当成单次置信保证，第 3 节的 3/8 反例正好说明区别。没有重复时的障碍指向有限样本的统一保证，不能推成每个固定分布永远无法学习。〔[C41] 55–70、86–126，[C44][C45][N02]〕

即使确实排除了独立性，也不能自动写成最优的纯先验预测输给最优菜单法。复核 Astra 的标量例。X 固定，学生为零，(S,U)=(1,1)、(−1,1)、(−1,−1) 的概率依次为 0.5、0.3、0.2。教师比学生好 0.4，B=0。可两个菜单状态下的条件中位数都为 1，先验最优和看菜单最优的期望绝对误差同为 0.4。〔[C36] 142–153，[C44][C45][N02]〕

## 8　五格的论文取舍

优先保留同权重替换，搭配签过的丁、乙两行。乙量这个学生起点上加入查询并重配还有多少改善，丁量两种重配方案的差，Γ 隔离同一配方中的替换代价。可同时报 H、Q 和第 6 节必要比例，注明同一教师、同一分母、固定已拟合规则。没有同先验的独立重复或可辩护的结构假设时，不将任一行升级为识别新信息。〔[C01][C02][C03][C04][N02]〕

若以后允许核现有预测，第一步只需看每个外折每颗有没有不同独立场景的完整 X 重复、重复所占残差份额，以及按原权重合成的比较线是否低于 Ĥ。注意先验包括不可忽略的连续输入。学生预测相同、同一速度层、同一窗不同种子，均不能自动当作重复。若未留全 X 或比较线不低于 Ĥ，则止于敏感性描述。五模型共用这一判读原则，不能把某一格有无重复投射到其余格。MTR 上 S 对借菜单和对 CG 是两种比较，均不能替代同权重学生改善。〔[C01][C02][C04][C12][C13][N01][N02]〕

## 9　核对范围与前提

第零步核对了前件和本次依据共 15 项及相邻交付记录，结果见原输出。仅核讨论涉及的学生、组合、交换和证据边界，不恢复任一格原始预测，不读真实目标，不运行评分、接站、签署、下发。台账和主表只作历史定位。咨询先留独立判断，再锁同一份匿名数学问题。两个服务各发一次，发送与终止凭据分别独核。Astra 和 Claude 均为 max、128000，按服务返回的总输出用量分别为 41990 和 73938，终止为 completed 和 end_turn。引用咨询段落均另按本题条件判断。〔[C14][C16][C17][C18][C19][C20][C21][C22][C23][C32][C35][C37][C40][C43][N01]〕

本次为证明与反例讨论，无执行派发要求的验收性质。数值用例和对照值由各脚本的解析式或穷举给出，未用真实结果设阈值。脚本存盘核摘要后运行。会话自扫第 24947–25520 行，76 次工具输入。命中为旧调用名、咨询程序的密钥读取及网络库名、数学排版中的 rm 字样。两次匿名咨询已获准。未向执行端发令，没有删除、覆盖、重新接触标签或转交任务。嵌套工具及截点后手工补记包括本轮技能、公开方法与模型上限查阅，受限目录内的取证、报告创建与文证核验。原样清单和每件摘要见 C43 与文末清单。没有核实新实测读数或服务器材料。〔[C14][C15][C42][C43][N01]〕

## 前提、背景与工具逐件索引

SUPERSEDED-OK PRIOR_AND_MENU_20261228.md 前提，上次同权重定义及两个世界〔[C01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提，已签的学生、丁、乙定义〔[C02]〕

SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 前提，已签范围〔[C03]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md 前提，待议的菜单交换及诊断〔[C04]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 背景，原设计口径〔[C05]〕

SUPERSEDED-OK geometry.py 背景，前次动作例程序〔[C06]〕

SUPERSEDED-OK geometry.txt 背景，前次动作例记录〔[C07]〕

SUPERSEDED-OK student_pair.py 前提，两个原例和非线性扩展程序〔[C08]〕

SUPERSEDED-OK student_pair.txt 前提，前次验算结果〔[C09]〕

SUPERSEDED-OK axis.py 背景，轴外分析程序〔[C10]〕

SUPERSEDED-OK axis.txt 背景，轴外验算结果〔[C11]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 背景，主表的既有问题范围〔[C12]〕

SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 背景，历史台账快照〔[C13]〕

SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 工具，核对纪律〔[C14]〕

SUPERSEDED-OK gate_all.py 工具，文证检查〔[C15]〕

SUPERSEDED-OK inputs.py 工具，起始输入核对〔[C16]〕

SUPERSEDED-OK inputs.txt 前提，输入及上轮核验记录〔[C17]〕

SUPERSEDED-OK PRIOR.md 前提，咨询前独立判断〔[C18]〕

SUPERSEDED-OK QUESTION.md 前提，匿名共同问题〔[C19]〕

SUPERSEDED-OK consult_once.py 工具，单次咨询代码〔[C20]〕

SUPERSEDED-OK offline.txt 工具，请求构造核对〔[C21]〕

SUPERSEDED-OK LOCK.json 前提，预存请求清单〔[C22]〕

SUPERSEDED-OK before_responses.md 前提，咨询答复前的独立推导〔[C23]〕

SUPERSEDED-OK worlds.py 工具，双世界及不可区分验算〔[C24]〕

SUPERSEDED-OK worlds.txt 前提，有限世界结果〔[C25]〕

SUPERSEDED-OK exchange.py 工具，配对界枚举程序〔[C26]〕

SUPERSEDED-OK exchange.txt 前提，配对及尾界结果〔[C27]〕

SUPERSEDED-OK budget.py 工具，分组平方限额程序〔[C28]〕

SUPERSEDED-OK budget.txt 前提，分组必要比例结果〔[C29]〕

SUPERSEDED-OK signed.py 工具，重配与同权重桥接〔[C30]〕

SUPERSEDED-OK signed.txt 前提，重配与同权重验算结果〔[C31]〕

SUPERSEDED-OK astra_sent.json 前提，第一份发送凭据〔[C32]〕

SUPERSEDED-OK astra_http.json 前提，第一份连接记录〔[C33]〕

SUPERSEDED-OK astra_started.json 前提，第一份生成起始〔[C34]〕

SUPERSEDED-OK astra_usage.json 前提，第一份用量终止〔[C35]〕

SUPERSEDED-OK astra_answer.md 前提，第一份咨询原答，仅引相关段〔[C36]〕

SUPERSEDED-OK fable_sent.json 前提，第二份发送凭据〔[C37]〕

SUPERSEDED-OK fable_http.json 前提，第二份连接记录〔[C38]〕

SUPERSEDED-OK fable_started.json 前提，第二份生成起始〔[C39]〕

SUPERSEDED-OK fable_usage.json 前提，第二份用量终止〔[C40]〕

SUPERSEDED-OK fable_answer.md 前提，第二份咨询原答〔[C41]〕

SUPERSEDED-OK audit.py 工具，本轮自扫及双端核对〔[C42]〕

SUPERSEDED-OK audit.txt 前提，自扫原始输出及咨询核对〔[C43]〕

SUPERSEDED-OK consult_checks.py 工具，咨询建议的独立验算〔[C44]〕

SUPERSEDED-OK consult_checks.txt 前提，直接检验和两个反例〔[C45]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\PRIOR_AND_MENU_20261228.md | 8c826fd93ad082d75c32e20207a2c8131bc3db6ef9862646b9b1cd8469b6327a
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C03 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md | cd2d3c04c8f7997c6a75c987c56f45bbe5f7e233abe789ccfb7900744907e3e1
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C06 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\geometry.py | d64dbf19a3682296308f4621b63ead55adccefed1b0586e371c7307088c02adc
C07 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\geometry.txt | fe5f71581cd28c6e2678da6d2647faf1639ed5ead2218bab43a31341597b03f8
C08 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\student_pair.py | f4610463df1e577b4c4ba887b188c193039f47186499893e79e5b2c464675fbc
C09 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\student_pair.txt | c84c510a9de0a0561b6579552a4afcad13f06c3c80b7b475fd23726692318953
C10 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\axis.py | 79b8258a01a391c708345ddc6886b788ff4e29f441fa9a0cd5ba6cdf3b453a29
C11 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\axis.txt | d8687a95f80b1ec8ca8b5d7324156aace67d4b5b94fece92c7b47bfbda249cc2
C12 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C13 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C14 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C15 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C16 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\inputs.py | e5adbba960fe9bc6640c3101213748ba5e2eb35741f6c0665bed9ee5b62769fc
C17 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\records\inputs.txt | 125887dc9b96a4cfb1926b56b0617f8fc7239279ff1ab9224b1d2c9fd4d33c59
C18 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\PRIOR.md | 79b9c9d9436d8750b43cec8eb7f0781ed8440d5337215ea4579eb5379feb8089
C19 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\QUESTION.md | effbfc881e7fe8861666c542a7d831a158bed4a6c4c5c23eec39e54a2d02668d
C20 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\consult_once.py | 87bdd5b91b3f3861e03aaf981c56d9f74975eb47ae2e85276c8fa6d2bdfeb4c2
C21 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\records\offline.txt | a5b673cb98dbeb190298dddf2fd9bc0e18f3a11d9b2a4ea5cf83cdfba0524189
C22 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\LOCK.json | d1252937eb1edb625187dd2681abc895f8a1ecae88f0b40c10a37376a71eb4b6
C23 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\before_responses.md | 72c3f6a933d1c6211fcdd96ccd32052cdeb4672d6808bfdf2717e250652a9298
C24 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\worlds.py | a5ba083d34a5ab65455e474634a5689b78cf86bc10c830dfa732d3f10652f0ab
C25 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\records\worlds.txt | 2577825451feafd5941600efc81b546a22e59b7bfc8d85b52419383de8b7275f
C26 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\exchange.py | 9a00571d50bb369fa3caa3294bcb4ff708deb7e7ae69df30692e1770b3985884
C27 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\records\exchange.txt | 33183ab138f331a41726c4356aec7834a807ac7f15556654af8399d36e8e79be
C28 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\budget.py | 1039e0096162b4eb3c3da7d50c9cad31e94541937f1bb8f3c489fc06df0cce99
C29 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\records\budget.txt | c684cb403c8e7fd4cb6a6f12c7cc3e176c4f29b0e6573e9048f48bb7f804f8ac
C30 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\signed.py | 695fee5f0c1e408032b3457f2c279f8d787fd03171882be9341cff4633347e43
C31 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\records\signed.txt | faccd140b9dec8af014d323fe2ab6cb218ae8679c8dbe34097daaf97e8cc8c71
C32 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\astra_sent.json | 4391f73b646cccab2f7c2baf00568f60b59c2d5db82d0512f4b0654c5ddc664a
C33 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\astra_http.json | caa7bd2d1b50299562328c8608710ccda85c0827f3281627c3a2a3298bb12755
C34 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\astra_started.json | 027302fac3c47247e07364675728021b61747a82144aa23043823c7fa9192ebc
C35 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\astra_usage.json | 41e0289823860c2b461003dd7c42936fe68107818259f1f4f764154f3c44514c
C36 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\astra_answer.md | f3099111e0046cff2725ea742db9f9feeb6c6e2994593faa36dac0f158368e0a
C37 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\fable_sent.json | dfc74fb95de8653720982f7e02bdfda97bf4233985e2cc5660b8223cabecb708
C38 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\fable_http.json | bcd5b61e66c3457f801cc16012d6b7f153b62796c94f760dd7a2d8b0e0ddc621
C39 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\fable_started.json | 97dc8a1ae1fed685db9e426d9097b87b8bad8d03dd3bf24f94106ca8f1d503b4
C40 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\fable_usage.json | 8d947c0e0fbce96a5fafb484ef7c388b057fba13d912b08156e1182903ca029b
C41 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\fable_answer.md | ea19ae79337b3f439f5c3e9435e2ad9fbc4589f1577ad25615961c8ea10a39c2
C42 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\audit.py | f442ceb4b5580b67af264f333f8ea0c49d5e09ea9903977078b852ec97f447c2
C43 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\records\audit.txt | 0733b2bc036dcc81a400f2f716f71dfe2134302733212e5302259fdb688eb733
C44 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\consult_checks.py | 912883469fb858134c445a32e3e92d3f8c64fcec23cbe14d154597c79cde17ae
C45 | sha | T5\cl_mainline_private_20261226\conditional_mean_oof_1228_01\records\consult_checks.txt | 9b8a6633476b9612bcd42963c32c4d5c0350a661baf543deb0a7a2620fb3ad42
N01 | nocode | 本轮操作、已有授权、个人阅读和工具使用说明。
N02 | nocode | 本文独立推导、验算解释、适用假设、设计及写作建议。
```