# 轨迹替换菜单能覆盖什么，策略又能兑现什么

Tier 1 - 错认比较对象会改变解释，可由原登记和同支持汇总复核。
Action: none

依据 cl635_skills_release_active。research-core 2C40CE9E8DF2A7F6EA437966BB872462DB6B0BCCA6A79527168D98C9852230E2，research-analysis C1A08D440BC3A196D2A8FC91361377F59E5AF593EF616A17E4979A174955681F。[C35]

本件取代 REPORT.md。首稿在子菜单公式引入处漏标依据，现已就近补齐，数值与判断不变。[C477]

## 结论与读前决定

**采纳两项描述性对照和主读后的半径分析。** 把替换后的首选轨迹视作一个有限点集，可以统一写出对真值和对伪目标的最近距离。值得写进论文的结论是目标一换，同一集合扩张带来的收益就可以完全不同。由候选数增加推不出事后和实得的差距必然扩大，也推不出对象携带的信息不重要。下文给出数据和反例。[C344][C439][C462][C463]

台北时间 2026 年 12 月 21 日 08:53:30 写定读前条目。云端回读时保留了 08:46 的原预测，新条目只出现一次。有效本机件为 [READ_AHEAD_r2.md](READ_AHEAD_r2.md)，首稿有一处证据标记位置未通过检查，已由本件取代。没有改正式登记、读者、许可或判据。[C436][C437][C461]

- **三模型都列出 S−M1 和 S−CG(F0)**，保留 W2 即 S−N6 为登记增量。M1 继承 N6 的出手窗和步长，换成预测残差方向，零模长时保留原动作。CG 直接输出按自身拟合和门槛选出的修正。即使新模型上另一个参照更强也不换行。两项描述不能声称穷尽最优直接修正。AutoBot 仍是事后探索。[C47][C344][C405][C415][C416][C417][C436]
- 原预测分别针对每个新模型的三个 L 档 H/J 依次上升、S−M1 点值小于该格 Δ。保留原概率 0.80 和 0.75。建议按档直接取得同支持的均值之比，事先列明并列、缺格及分母为零的处理。如某档缺失，整条排序不计分。点值低于 Δ 与区间上端低于 Δ 分开报告。[C436][C437][C463]
- 三份候选计算源都有相应臂的逻辑。计算、保存、允许交付需分别核对。DenseTNT 的八列主表与补表范围维持原样。缺项记待核，不能拿 N6 顶替。配对带要有原配对证据。读后只先查获准的既有汇总，不为描述臂或 K2 重开真值。[C59][C60][C170][C415][C416][C417][C424]
- 菜单半径记作 $R_{\rm disp}$，避免与旧的事后二选一差值重名。排在三个新模型主读之后，先用 AutoBot WOMD 检查既有输入能否支持。只用已有首选轨迹与动作对应关系，不新增前向，不用其他评估折的标签重拟合。没有授权打开受限逐窗件，也没有改动留出集。[C347][C348][C405][C436]

## 一、原表中有一处直接改变解释的反例

**先统一比较起点。** 逐帧欧氏距离的三秒均值以 mm 为单位，记作 $\rho$。原生预测为 $y_0$，校准后为 $c$，真值为 $y$。换入后位移 $d_a=y_a-y_0$。登记的原生上界比较 $y_0$ 与 $y_0+d_a$。策略实际比较 $c$ 与 $c+d_a$。代码用同一项校准偏移平移整套选中输出，原生上界由未平移的动作误差生成。弃权时 S 保留 $c$。[C439][C443][C420]

在 AutoBot nuPlan 留出 07 颗、按**实际原生误差**分组的最高档、L 为 1–26 这一格，五个量的支持都为 265 窗、144 个车日。下表是读后复算，仅作描述。它不能用来挑选将来的场景。[C158][C420][C439][C445][C446][C463]

| 同一格的量 | mm |
|---|---:|
| 原生误差 J | 989.518 |
| 未校准菜单的事后改善 H | 111.211 |
| 校准相对原生改善 B | 71.809 |
| N6 相对校准改善 W4 | 58.110 |
| S 相对 N6 改善 W2 | −7.680 |
| S 相对原生改善 B＋W4＋W2 | **122.239** |

于是原生 H 减 S 对原生的实得为 **−11.027 mm**。这个差可以为负。更强的推论是，在这个固定分组上，若允许校准后的菜单连同弃权逐窗择优，它相对原生的最优改善必定至少比原生菜单的最优改善高 11.027 mm。该下界只用现成汇总。这里 S 仍然输给 N6。把总改善归给选对象会读反结果。[C158][C439][C462][C463]

设 $D$ 为所有合法位移，$A=D\cup\{0\}$。定义 $F_A(z)=\rho(z)-\min_{d\in A}\rho(z-d)$。令 $z_0=y-y_0,\ z_C=y-c$。原生上界是 $F_A(z_0)$，校准后的增量上界是 $F_A(z_C)$。**要解释 S 未兑现多少，应用同一基准下的 $F_A(z_C)-V_{S|C}$**，其中 $V_{S|C}$ 是 S 相对校准的改善。若研究问题是 S 对 N6 还能多得多少，就直接回到 W2。现有表不能补造未交付的校准上界。[C420][C439][C443][C463]

## 二、留出分层的复算

复现了来稿的九个比值。其算法将事后误差小格已按层级计算的均值再次按窗数混合。原实现对指定支持依次在录制内、车日内、车日间取均值，某档不含的录制和车日会退出。已有直接按 L 汇总的边际表，优先用它。下表取同档 $\bar H/\bar J$，没有对每窗 H/J 做平均。[C158][C420][C440][C444][C445][C462]

| 颗 | 来稿的混合比，低／中／高 | 原层级直接比，低／中／高 | S 档内出手率，% | W2，mm |
|---|---|---|---|---|
| 06 | .153 / .216 / .319 | **.160 / .198 / .295** | 78.3 / 80.6 / 74.3 | 5.396 / 8.827 / 7.227 |
| 07 | .146 / .224 / .338 | **.145 / .210 / .317** | 44.5 / 53.1 / 54.1 | 6.112 / 0.630 / 8.200 |
| 08 | .178 / .253 / .371 | **.179 / .256 / .343** | 74.2 / 80.7 / 75.7 | 6.159 / 2.297 / 1.601 |

低、中、高 L 分别为 1–26、27–52、至少 53。每颗各档覆盖 1,268、1,199、1,614 窗，分别来自 233、224、178 个车日。这里能说最高档的均值之比约为 30%–34%。这无法判断对其他方向的覆盖密度，也不能等同于每个窗口能消去三分之一的误差。[C158][C463][C464]

固定预测难度五分位，逐颗比较 L 三档，下面的分母都是 15，三颗共用窗口。严格上升须两步都上升。按真实误差分档会得到另一张表，不能混用。[C158][C446][C462][C463][C464]

| 量 | 严格上升 | 最高档大于最低档 |
|---|---:|---:|
| H | 10 | 13 |
| H/J，按格均值之比 | **15** | **15** |
| S 出手率，车日等权 | 5 | 7 |
| W2 | 3 | 7 |

所以跨窗比值梯度很稳定，出手率和 W2 的梯度缺少同样的一致性。另有 4,081 个可替换窗的原汇总，H 与 J 的秩相关约 0.794–0.805，H 与 L 约 0.087–0.110。前者提醒我们绝对尺度很重要。分组均值之比与逐窗排序回答不同问题。以上均不能替代同窗缩减菜单。[C438][C445][C463]

## 三、菜单半径的精确含义

记 $R_A=\max_{d\in A}\rho(d)$。三角不等式给出 $0\le F_A(z)\le\min(\rho(z),R_A)$。带弃权的最坏损失 $W_A(z)$ 满足 $(R_A-2\rho(z))_+\le W_A(z)\le R_A$。上下两尾都受半径限制，一侧改善增大并不要求另一侧同步变坏。CL197 的有符号结论仍只适用于特定探针和以最优删除位为参照的插入，不能推广成整套重预测平均有害。[C430][C462]

**更一般的命题。** 在同一窗口、同一基准下，令 $A\subseteq B$ 为两个含零的有限菜单，$d(z,A)=\min_{a\in A}\rho(z-a)$。若允许目标遍历整个轨迹空间，则

$$
\sup_z\{F_B(z)-F_A(z)\}
=\max_{b\in B}d(b,A).
$$

证明取离 $z$ 最近的 $b\in B$。由三角不等式，$d(z,A)-d(z,B)\le d(b,A)$。令 $z$ 等于右侧最远的那个 $b$ 即取等。这是单向 Hausdorff 距离。仅允许物理可行的真实未来时仍保留上界。旧集合只含原点时，右侧恰为新菜单的半径。**所以半径精确量出了对某个可能目标所能取得的最大改善。目标换成真实未来，改善可以小得多。** 不需要为这条证明做大菜单的两两计算。[C462][C463]

**比值恒定也不能归因。** 取两个等权窗口，目标均为 1，基点为 0。每窗有 L 列，只有一列特殊。把一维值沿单轴重复到所有帧，仍是合法的 ADE 算例。等概率不放回取 m 列，特殊列入样率为 $q=m/L$。每列列出两个可选位移。[C462][C463]

| 窗 | 普通列 | 特殊列 | 期望事后改善 | 期望半径 |
|---|---|---|---:|---:|
| 甲 | 0，1 | −2，1 | 1 | 1＋q |
| 乙 | −1，0 | −1，0.5 | q/2 | 1 |

对任意 m，合并 $U_m/R_m=(1+q/2)/(2+q)=1/2$。全部半径增长发生在甲，全部改善增长发生在乙。即使两条总体曲线严格成比例，也无法断定半径增长带来了改善。[C462][C463]

**一个无需再评分的单侧检验。** 取同窗嵌套的 $A\subseteq B$，把 B 中超过 $R_A$ 的位移按整条轨迹等比压回 $R_A$，得到 $\tilde B$。旧菜单仍包含在内，每条轨迹最多改变 $R_B-R_A$。因此

$$
F_{\tilde B}(z)-F_A(z)
\ \ge\ \big[F_B(z)-F_A(z)-(R_B-R_A)\big]_+ .
$$

对同支持、同权重的带弃权 K2 量取期望，就有下界 $[\Delta U-\Delta R]_+$。**若改善增量超过半径增量，压回旧半径后仍至少保留超出的这部分改善。** 反过来，界为零不能给半径归因。此处只作几何反事实，不把缩放后的轨迹当成真实可执行的换入动作。读后可用已有两条匹配的曲线直接算，无须生成或评分缩放轨迹。[C348][C462][C463]

## 四、策略趋向直接修正需要什么条件

统一用位移符号。令 $p=-\lambda\hat r$ 是伪目标相对原生预测的位移，$P=\rho(p)$。固定原有拟合、L 特征、打分与门槛。真实换入菜单 $D_m$ 非空，记最近点为 $d_m$、距离为 $e_m$。原代码先在真实替换中取最大，再严格过门。故

$$
s_m^*=P-e_m,\quad a_m=\mathbf1\{s_m^*>\tau\},\quad
x_m=a_m d_m,\quad h=\mathbf1\{P>\tau\}.
$$

带弃权的伪目标覆盖是 $(s_m^*)_+$。直接拿原始分数除以 P 可能为负，P 为零时比值没有定义。代码的门槛网格含全弃权、全出手、零及分位数，不能假定所有实用门槛都为正。[C344][C405][C407][C410][C351][C447]

**嵌套时逐窗成立的是距离不增、出手指示不减。** 另一条更有用的精确关系是 $a_m\le h$，且

$$
\rho(x_m-hp)=a_m e_m+(h-a_m)P .
$$

左边的均值直接约束 S 与同参数、同校准的幅度门修正之间的实得差的绝对值。第一项记录出手后的偏离，第二项记录没有通过门的部分。两项都是距离，不能直接当成带符号的收益贡献。换成独立调参的 CG 后，仍须单列参数差。[C405][C408][C415][C416][C417][C430][C462]

建议把这个量按**固定全体支持**报告。出手者条件均值会被新进入的窗改变。令两窗 P 都为 1，门槛为 0。第一窗始终精确命中，第二窗最近距离从 1.1 降至 0.9。每窗匹配均未恶化，出手窗平均相对距离却从 0 增至 0.45。若门槛非负，上式的全体距离随嵌套不增。负门槛下连这一点也可能失败。有限门槛可改用单调上包络 $a_m e_m+(h-a_m)(P+\max(0,-\tau))$，因为首次入门必有 $e_m<P-\tau$。[C351][C462][C463]

**极限和过程分开。** 嵌套只保证最近距离收敛到目标与菜单并集闭包的距离。要让原生 H 趋于 J，需菜单能任意逼近 $z_0$。要让 S 趋于 $hp$，在幅度门通过的窗上还需能逼近 $p$。讨论校准后未兑现空间另需逼近 $z_C$。一般情况下，逼近其中一个目标不保证逼近另外两个。现实中的有限候选也没有这种保证。由逐窗极限到总体均值还需固定有限支持或适当的可积控制。[C344][C439][C462]

即使最终三个距离都能趋零，差距也不必一路拉开。令 $y_0=c=0$、真值 2、伪目标 1、门槛 0。依次用集合 $\{0.5,1.8\}$，再加入 1，再加入 2，最后追加稠密序列。前三步的 H 为 1.8、1.8、2，S 实得为 0.5、1、1，差距为 **1.3、0.8、1**。若伪目标始终等于真目标且门槛为零，差距还可以始终为零。[C462][C463]

同一起点下可以给出另一条界。令 $r_m(z)=\rho(z-x_m)-d(z,A_m)$，其中 $A_m=D_m\cup\{0\}$。固定已选动作，距离和最近距离各为 1-Lipschitz，故

$$
0\le r_m(z_C)\le 2\rho(z_C-p)+r_m(p),\qquad
r_m(p)=(s_m^*)_+-a_m s_m^* .
$$

右端第一项涉及真实目标，第二项是门在伪目标上实际放弃的改善或接受的损失。对零门槛第二项为零。**即便动作集完全相同，伪目标与真实修正方向的关系也足以改变兑现程度。** 这解释了为什么最近距离的框架有用，也解释了为什么它不能排除对象、场景和预测器特征的作用。这个界不提供因果分解。[C344][C405][C439]

## 五、三模型读后怎样算半径

对每个换入对象保留全部合法换出位。以该列最大的首选 ADE 位移为 $r_j$，按降序排列。固定完整场景与原动作编号，等概率不放回抽 m 个对象。精确期望为 [C347][C348][C460][C462]

$$
R_m=\sum_{j=1}^{L-m+1} r_{(j)}\frac{\binom{L-j}{m-1}}{\binom{L}{m}} .
$$

因为第一个入选的排序位置若为 j，其余 m−1 列只能来自后面。并列任意固定次序均可。这个计算只需每行扫描一次并对每窗的 L 个列最大值排序。无需 $\hat r$ 或真值。按 L 分档的全菜单半径和固定 L≥32 支持的计数曲线分开交付。AutoBot 的 14 个换出位与 K31 的 31 个换出位也分开披露，同为 32 列分别对应 448 与 992 个动作。[C347][C460][C170][C462]

**最容易出错的是 U32 的口径。** 原计数程序的 U1 是列均值，Uall 是最大值，U32 则按原窗编号抽 100 次并取平均，分别有保留负值及允许弃权版本。逐个子菜单的 $U\le R$ 成立，两边都取精确期望也成立。单独的精确 R32 不能保证盖住一次已保存的 U32 抽样均值。[C348][C449][C450][C451][C463]

例如 33 列仅一列能完全消除单位误差，其余为零。精确 R32 为 32/33。若 100 次都抽中该列，已记录 U32 为 1。独立抽样下这种事件的概率约 4.61%。所以保留精确半径曲线，另用原抽样索引或等价的原生成顺序算匹配半径，才做逐项上界核对。复用随机种子时还要相同窗编号、列序和抽样实现。缺少这些信息就标为无严格配对。无需重开真值。[C347][C348][C460][C462][C463]

建议只做以下三步。均待主读后，保持原权限。[C436]

1. 先查 K2、M1、CG 现成结果及允许交付的字段。列明原生基准、是否含弃权、抽样方式和窗口支持。U1−D 的有符号判断与带弃权的可达改善分开。[C170][C348][C430]
2. 若已有动作首选轨迹可按原用途取得，先算全菜单半径、同窗 1/32/全部列的精确半径，并在原抽样可复现时补配对 R32。先报告改善与半径各自的增量，再报第三节的压缩下界。只有分母为正才报比值。[C347][C348][C436][C462]
3. 若还保存了可合法复用的折外预测与参数，再做固定窗口支持上的伪目标距离和门的分解。同时报告旧出手者、新进入者与仍弃权者。没有原始先验就留空。大半径、多峰、离散模式切换以及 S 的偏离量是四个不同命题，不由架构名称直接推断。[C405][C410][C415][C416][C417][C436]

DenseTNT 的一个可行性补核。B1 的源程序保留六路原序，分别写入轨迹与原始分数。候选账本读取程序解码六个分数并核首个最大，没有在解码处重排。原 NMS 按分数降序遍历，数量不足时才在末尾追加随机项。因此在这一实现和次序成立时，原序分数严格回升可作补位发生的充分线索。没有回升仍可能补过位。此处仅核代码，未检查实际账行、全中间链或发生率，不改 T1。[C314][C412][C413][C465]

## 六、主线进度和建议

只使用本机已有的返回记录。时间为台北时间，139 单列原机钟。下面没有新增正式论文数字。[C431][C432][C470][C471][C474]

- **DenseTNT。** 12 月 21 日 08:40:33 的回执为 65/107，末个标记 08:28:38，尚未交还。按第 55 或 44 个标记至第 65 个标记，以及从缓存就绪以来的三种均速，末标记分别外推到约 22:01、22:18、22:45。这是线性情景，不是置信区间。按已获条件批准的 r4 完成正控验收与实际交接，T1 训练代理另需约 12–16 小时，另计扫描、安慰剂、评分和收表。仍以 **12 月 22 日下午至夜间** 为争取窗口，交接或验收延迟会顺延。[C331][C424][C431][C456][C458][C463]
- **MTR。** 08:46:50 的 241 回执明确 06 的 O 与 O_CERT 各生产 5,858 窗、148,468 个动作，四个生产与回读退出码均为 0，成对关闭。139 原机 06:12:26 的样本里 08 原 C 已提交 991 窗、592,408 个动作。同期 07 的顺序对照 O 在原库映射检查处退出 1，未进入顺序动作生产。07 O_CERT 与 08 两个顺序阶段未启动。没有证据据此判断 08 原 C 也停了，或已证明库文件改变。保留原计算、原锁，定位缺失映射和检查时点即可，不能以 06 成功替代三颗的科学验收。[C432][C433][C457][C463][C470][C471][C472][C473]
- **NDPNet。** 241 在 08:59:29 登记 S5 首组 CPU 计时，使用三颗真实无标签输入与人工背景。09:07:19 的本机回执显示计算进程仍在，已到 06 参考阶段。单组计时与正式主读保持区分。[C453][C454][C466][C474][C475][C476]

建议论文采用这一句。**在 AutoBot 留出集，按预测难度分层后，槽外对象更多的窗口有更高的原生事后改善与原生误差之比。相同分层下，S 的出手率及相对 N6 的实得增量没有一致的递增规律。要判断这与可达位移或伪目标匹配各有多大关系，需看同窗比较。** 这个表述允许新模型推翻跨架构概括，也避免把已看过的分组解释抬成确认性终点。[C158][C436][C463][C464]

复算件为 [核验程序](verify.py)、[复算输出](CHECKS.txt)、[分组明细](STRATA.tsv) 与 [台账回读](LEDGER_CHECK.json)。核验程序只用汇总、程序文本、行政回执及构造例，未打开逐窗研究件。数学结论由正文证明，离散枚举只作校核。[C437][C462][C463][C464]

```claims
C35 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C47 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C59 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C158 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\difficulty.json | be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc
C170 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C314 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\native\utils.py | a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9
C331 | sha | T5\cl1330_keyan10\t1\DECISION_T1_r4.md | d5f47d3f3a8ef842fcabbf8168880eba4224caa28b9988e4f7fdb936488e7979
C344 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C347 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C348 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C351 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C405 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C407 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C408 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C410 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C412 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\cl1306_keyan10\dense\b12.py | 77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411
C413 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\cl1306_keyan10\dense\b12.py | eb516e4b12b84715528458b16e5376fc1753d21ffd20464798aa8bea36da199e
C415 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707
C416 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C417 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C420 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C424 | sha | T5\cl1330_keyan10\t1\HANDOFF_r4.md | b9c116e2ac5e58658474dfa1f9d00d3685a88f19517add75ff6f300b7a864f61
C430 | sha | T5\cl_mainline_menu_target_20261221\REPORT_r2.md | 09a8f5926ec2f1dedd5ab5f85fe8c2820f570485703937f04831f0b997bd7e43
C431 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10303_10.4.42.241\stdout.txt | ea3f0a88e1e81094d6386dd897308c9a1a8630bd61f5cc78e68174228f5b8b0a
C432 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10304_10.4.42.241\stdout.txt | 436a13ee4ba06fb6108eb88aaa331c75e30a0ed03846636781782f83a7796ec4
C433 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10304_10.4.42.241\request.txt | e1e42119269897f5a9f4a8ec3bdeb4802e28dcc63a833f7fe297cd9998c2878b
C436 | sha | T5\cl_mainline_radius_20261221\READ_AHEAD_r2.md | cc1d2c95845edeab912a5f31d5275cdf672b0e50c26a45325cdd43ba37824bde
C437 | sha | T5\cl_mainline_radius_20261221\LEDGER_CHECK.json | 4240e7d413b4fd9d8feab6a80d04894569643edf2e441ac7ddb13066702ae88f
C438 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\b3_marginal.json | 4f38cdcc3a1a9cb48aaca8dc9aea9918f52f9a15e40f67b1d7ed7f617df72f1d
C439 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C440 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_stats.py | fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1
C443 | sha | T5\cl162_policy_pipeline_code\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C444 | sha | T5\cl162_policy_pipeline_code\code\cl162\core.py | 44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca
C445 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H_02.txt | db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5
C446 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C447 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60
C449 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\statistics_core.py | f1e091200035615d0ffd8d72a2c42fd439b45010e648f630cf47e7d0dcc06160
C450 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C451 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C453 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10307_10.4.42.241\stdout.txt | 83c418464fb26fe971e34099fcd50cadec0b88b66e07a8aa83b2ef5eeca65cdf
C454 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10307_10.4.42.241\meta.json | d5bbcd0a1ee0abd7cbc0f12576938c396ab580642d4d74f51ca529763f293fd3
C456 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10303_10.4.42.241\meta.json | 272164c7fab37b26ae3ee3d52e92b4ef1498a930d63e5d210922b14806361b78
C457 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10304_10.4.42.241\meta.json | 9574b11de338d7aecfe16ec6b664e93668e71a260fb6c569ec31c2042e9620ad
C458 | sha | T5\cl_mainline_k2_20261221\REPORT_r2.md | 442cc2dda737ac522ba2322d06c84e98464da190b2036b9f0e072dff88d872db
C460 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\items18_k31.py | 45c0a5914deb4b07ae51ce650e2bfc9fb3de3d5cac198e694effeda62d3fe1e3
C461 | sha | T5\cl_mainline_radius_20261221\CLAIMS_READ_AHEAD_r2.txt | e4b713cc2cc87f72a39a7dbab3b5f9682dc847d2ba99af3ad26b3c8fe7d2884f
C462 | sha | T5\cl_mainline_radius_20261221\verify.py | 9f2fa783e77daa42bb8099f47a1fba236d01022f70a46aea47d3a2698de577cc
C463 | sha | T5\cl_mainline_radius_20261221\CHECKS.txt | 587656056a2d925c23b3b31ee98fa33c5e32c224ddea759955260f9f48577db1
C464 | sha | T5\cl_mainline_radius_20261221\STRATA.tsv | 1e4de436d876f07a827f7ef3d3bb4eff4119b02eb4257757cd0790c5cc14908a
C465 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\ledger.py | 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4
C466 | sha | T5\cl1330_keyan10\ndp\START_S5.md | fca717d0989253fedce58adfc334029989072692811357dd358f42dc8d97af51
C470 | sha | T5\cl1330_keyan10\mt\primary30\CURRENT.md | b61db446067bd67bca9b01e4c2df1552ca20eb0df78ea0b2d04c558ecfc273f8
C471 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139_collect07_return_0847.out | da8dca4293ee91eeb2354a4714c0eecf16f26da716aa7ba1df1fd27626c9f044
C472 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139_diag07_0847.out | 2d8bca7c5bae125af1cbad6646f3447160dedd24dd79e1870aab1873fd12dff5
C473 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139r2\concurrent139.py | b678410045c029919f818de10d92c76904b7df0993f2d7d0301925369085cfe2
C474 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10311_10.4.42.241\stdout.txt | 5ea6856bf092904fa4940c8cfe61c47ccb0bf7d3e581c83b048e1a289dc9aedf
C475 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10311_10.4.42.241\request.txt | d6fa1c4b779de2d6a11066f75497a202161cd106a2e9468d3ce99347af42f70c
C476 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10311_10.4.42.241\meta.json | 3b81d98f9269989ce97aeed5430fa25b97047aa3dee231f2485ab80d1cb3715a
C477 | sha | T5\cl_mainline_radius_20261221\CLAIMS_REPORT.txt | 723f9fa4abb6e6fd1f602a623cfc37c1539ca35edc7f3fff28e05eaec9894656
```
