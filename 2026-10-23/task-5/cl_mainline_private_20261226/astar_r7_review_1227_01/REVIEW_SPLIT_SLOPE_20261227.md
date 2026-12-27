# 拆半估计能否识别换对象的额外方向

Tier 1 - 误把有限样本的配权收益写成对整族直接修正的胜利，会影响论文第三项审计。补充 03 定稿前可改读法。〔[N01]〕
Action: none

**建议保留最优点的理论上界，撤掉第七版用拆半区间判“新方向”和“省配权”的规则。** 第 142 行要求的反例出现了。即使四个版本完全一样，训练与评价独立同分布，三列满秩，所有帧误差都非零，真实斜率为零，300 批也能全部判正。把四个版本做得不同，还有一个即使把各折无限加大也消不掉的偏差。都是针对判据的合成反例，不是对任一真实模型的估计。〔[C01] 30–38、95–104、142，[C53]，[C27][C28][C31][C32][C33][C34][C45][C46]〕

**本轮可以收束。** 我不建议继续寻找能在所有误差形状下奏效的第八种重抽法。保留补充 02 甲行与第七版按折对照，表一保留四折配权后沿让位路径的实测斜率。七套重配若只为判归因，可以省去六套。若为保留训练规模敏感性而保留原计算，就用字面名称“拆半外推值”和“减半前后斜率差”，不据此判机制。未改原文、代签、发令或开读取。〔[C01] 35–38、47–50、105–107、139，[C06] 37–52、69，[C07] 8–17，[N01]〕

## 一　五处改动与复算

| 第七版的变化 | 核对结果 | 处理意见 |
|---|---|---|
| 用两倍全量斜率减半量斜率 | 上一轮的三组误判从 262、235、95 降至 1、8、13，各 300 批，原程序完整复现。〔[C03] 49–97，[C05] 97，[C26] 7–10〕 | 收作该构造下的改进。两项相加恒等于全量，不能验证分项的含义。〔[C02] 30–34，[N02]〕 |
| 训练与评价对应同一个排除两折的模型 | 原嵌套例里两档为 3.622211 和 0.135425。前者评价三折模型，后者拿三折权重去评价四折模型。〔[C03] 99–137，[C26] 11–17〕 | 收一一匹配，不能据此认定四个版本的联合分布已经配平。〔[C20] 160–204、306–328，[N02]〕 |
| 撤掉五分之一 | 同意。训练大小变化引起的误差差额可直接描述，不能外推成当前配权误差。〔[C01] 20、49，[C04] 81–86〕 | 保留按折对照的单向读法。〔[C01] 105–107〕 |
| 全零列、零误差帧、按折对照 | 三处修正有用。零帧项适用于给定路径。按折对照要用同一批部署列，不能拿三折模型的误差作它的可行见证。〔[C01] 38、48、105、125、131，[C34]〕 | 保留性质 25。某列全零只是一种不可识别情形。〔[C01] 126，[N02]〕 |
| 900 批改为 600 批 | 原三组有一组打平，正效果两组一共 3/600。〔[C01] 22，[C04] 39〕 | 同意分母更正。〔[N01]〕 |

原脚本的性质 28 手例，用重新求解后的中心差分独核，四折、两折、外推和两折减四折依次为 −0.707107、−0.647460、−0.766753、+0.059646。随机试验 24,000 个组合，2,987 个有改善，越界 0 个。该试验在连续残差和最优起点上检验不等式，没有检验拆半估计的区间。〔[C01] 129，[C03] 139–189，[C26] 18–23，[C33][C34]〕

## 二　我接受的上界，以及不能互换的斜率

固定同一批评价场景或同一个总体、相同的列与权重。记 u 为目标减校准输出，X 为三列实际位移，S 为换对象实际位移。L 是先逐帧取平面范数、再按约定平均的误差。w 可分块取任意实数，t 非负且在这一定义内共用。〔[C01] 26–34、54–59，[C10] 29–35，[N02]〕

$$L(w,t)=E\|u-Xw-tS\|,\qquad F(t)=\min_w L(w,t),\qquad \sigma=-F'_+(0).$$

**你对最优起点的纠正成立。** 取两套近最优权重作同样比例的凸组合，利用范数凸性再让近似误差趋零，可得 F 凸。因此对所有 w、t≥0 都有下式。〔[C02] 32，[C04] 24–30，[C21] 27，[C51]，[N02]〕

$$F(0)-L(w,t)\ \le\ F(0)-F(t)\ \le\ t\sigma.$$

σ 为正恰好对应存在某个足够小的正份数能改善。σ 非正则任何统一正份数都无改善。这里说的是超出三列重配能力的**误差改善**，不等价于位移是否线性独立，也不等价于先验外的新信息。若允许不同组各自决定 S 份数，总平均斜率不能排除局部提升。两组斜率为 +1 与 −1，均匀加的平均为零，只在第一组加可得正斜率。〔[C01] 54–61、103，[C34]，[N02]〕

残差无零帧时，最优点的一阶条件给出 $E X^\top\hat u=0$，于是 $\sigma=E\hat u^\top S$。有零帧时仍能用 F 的右导数证明上界。单独给零帧记 $-\|S-X\eta\|$ 只计一条路径。三帧手例的前两帧为 u=0、X=S=1，第三帧为 u=S=1、X=0。w 固定在零的斜率为 −1/3，允许重配成 w=−t 时斜率为 +1/3。〔[C01] 38、58，[C33][C34]，[N02]〕

**可直接用于审计的更强读法。** 用训练窗 T 拟合后，把评价误差记为 $B_T=L(w_T,0)$。沿训练学出的直线 $w_T-t\eta_T$ 走，初始改善率记为 $Z_T$。同一批评价行、同一份 S 上的改善同时受两个量限制。〔[C04] 22–30，[C21] 27，[N02]〕

$$B_T-L(w_T-t\eta_T,t)\ \le\ \min\{tZ_T,\ (B_T-F(0))+t\sigma\}.$$

第一项管给定直线，第二项管所有直接修正重新配权后的余地。即便 σ=0，起点的斜率也可以很大，但整条路最多赚回起点距离最优的差额。不能把拆半区间的上端代入 σ。〔[C01] 95–100，[C43] 11–13，[N02]〕

## 三　四个版本完全一样时，拆半也会判错

第七版需要的是评价斜率的偏差随训练量减半而翻倍。设 $b_n=E Z_n-\sigma$，拆半后的偏差精确等于 $2b_n-b_{n/2}$。只有偏差的首项是稳定的同一个常数除以 n、且剩余项在本批量级上足够小，才能这样消掉。即使风险有渐近展开，对 t 求导也需要余项的导数可控。重抽时重做配权能反映估计的起伏，不能保证估计围绕 σ。〔[C01] 36、63，[C02] 33–34，[N02]〕

**一个直接的反例。** 每个场景有两个独立等概率符号 T、W。三颗在场景内取相同副本，四个模型版本逐行完全相同，速度组与折独立生成。直接修正各列都固定，S 只用可见的 W，未知的 T 出现在残差里。下面给出 30 帧的全部输入，单位为毫米，空白项取零。这是对表一拿到各列之后的统计检验，不声称重现某一网络的训练。〔[C31] 1–16，[C33][C34]〕

| 帧 | u | 第一列 | 第二列 | 第三列 | S |
|---|---|---|---|---|---|
| 1–26 | (300T, 0.1) | (100, 0) | 0 | 0 | 0 |
| 27 | (0, 1) | (0.5, 0) | 0 | 0 | (0, −60) |
| 28 | (0, 100) | 0 | 0 | 0 | (0, 60+6W) |
| 29 | (100, 0) | 0 | (0, 100) | (0, 30) | (0, 100) |
| 30 | (100, 0) | 0 | 0 | (0, 100) | 0 |

总体的第一列最优权重因对称性为零且唯一。最后两帧由第二列权重 −t、第三列权重零完全消去附加位移。在 0≤t≤1 内，第 27 帧多亏 60t，第 28 帧平均多赚 60t。于是 $F(t)=F(0)$ 在整段成立，σ 精确为零，凸性排除更大正份数带来改善。训练中 T 的两类计数一旦偏离平衡，训练解会滑向平坦区域的一端。〔[C31][C33][C34]，[N02]〕

**把“配错一点”换算成毫米。** 训练中两类窗由 650 对 650 变成 651 对 649，第一列权重就从零变为 2.98655，评价起点只多亏 0.02817 毫米。此时 Z 为 +0.88521 毫米每份。沿让位直线加十分之一份，改善 0.02112 毫米，加满一份却损失 0.08360 毫米。此例中每一点正收益都能用重配直接修正解释。〔[C32] 7–11，[C34]，[C42][C43]〕

![两种误差形状与有限步改善](slope_limits.png)

下表按训练窗中 T 的二项计数枚举，评价取独立总体，去掉有限重抽的起伏。真实 σ 在两种世界里均为零。〔[C03] 33–47，[C26] 2–6，[C31][C32] 3–6，[C44]〕

| 训练窗 n | 原脚本拆半估计 | 平坦例全量斜率 | 平坦例半量斜率 | 平坦例拆半估计 |
|---:|---:|---:|---:|---:|
| 650 | 0.024664 | 0.861376 | 0.889319 | 0.833433 |
| 1,300 | 0.007007 | 0.869191 | 0.861376 | 0.877007 |
| 2,600 | 0.001881 | 0.874530 | 0.869191 | 0.879868 |
| 5,200 | 0.000489 | 0.878014 | 0.874530 | 0.881498 |

**按原分位判法。** 每批 3,250 个独立合成场景，五折、两速度组，场景配对重抽 2,000 次，各抽七套权重及让位量重新求解。计算用完全相同的模型版本合并重复项，以整数计数取精确对应的解。300 批全判正，最小的区间下端为 0.680897，第一批估计 0.896882，区间 [0.705191, 0.977087]。同时“省配权”没有一批判正或判负。真实 σ 为零时，理想的单侧错误数参照是 7.5 批。此例专门找失效条件，不能用其误判率估计真实数据的风险。〔[C01] 26、35–38、95–99，[C31][C32] 12–18，[C52]〕

另外两组先做的同版本压力测试也全部保留。拆半点值均值约 0.989 与 1.066，两组各有 0/300 批判正，区间很宽。平坦例是看到这两组之后专门构造。它反驳一般保证，不是盲测。〔[C29][C30][C31]〕

**排除数值近似。** 另用完整的三列向量求解和扰动后重新拟合复核。平坦例在 1,300 窗的拆半均值去掉平滑仍为 0.877007。对 1 至 3,250 窗内所有 5,286,125 种正负计数，平滑和未平滑的打分斜率差最大约 0.000001 毫米，低于设计的 0.001。精确算术下，平滑目标的最优方向满足原问题的对偶可行性，原对偶差至多 0.000005 毫米。这里核的是合成构造，不是正式求解器验收。〔[C01] 125–133，[C32][C33][C34][C45][C46]〕

## 四　不同版本还会带来一笔不会随样本消失的差

第七版的逐对配法合理。外折 a、配权折 b 用同一个排除 a 和 b 的模型。然而 b 折仍参与其他三个模型的拟合。不能从每一对都未见过自己，推出给定四个模型后所有行仍相互独立同分布。更直接的问题是拆半时取走两个版本的训练行，评价却保留全部四个版本。〔[C01] 30–36、65，[C02] 34，[C20] 160–204、306–328〕

**即使不靠训练泄漏也会出错。** 将五折排成环，按被排除的两折是否相邻，固定模型符号 x 为 +1 或 −1。每个外折都有两正两负，对 a、b 对调完全对称。给定模型后，配权与打分使用的同一版本具有完全相同的分布。〔[C27][C28]，[N02]〕

- 前十帧 u=(200,100)，第一列 (100x,0)，S=(30,−60)。后两段各十帧 u=(100,0)，第二列在中段为 (0,100)，第三列在中段、末段分别为 (0,30)、(0,100)。S 中段等于第二列，末段为 (6W,0)，W 为独立等概率符号。其余分量为零。〔[C27] 1–12〕
- 四版本均匀时，最优点三权重都为零，S 在首段与残差垂直，另两段的平均投影也为零。六种两折组合中四种均衡，斜率为零。另两种只剩一个符号，第一列权重为 ±2，让位量为 ±0.3。打分仍在四个版本上，单一符号那两种各得 $10(3/\sqrt{17}-1)=-2.723931$。所以即使每折数据无限，$2Z_4-Z_2=+0.907977$，真实 σ=0。〔[C27][C28][C33][C34]，[N02]〕
- 同样做 300 批、每批 2,000 次配对重抽，300 批全判正。只在这例中固定四版本等权并在各版本内减半，降到 4/300。反转首段 S，再给末段增加 0.9 毫米，真实 σ 变为 +0.3，第七版却有 300/300 批上端小于零。因此第 97 行的排除句也不成立。〔[C01] 97，[C27][C28]〕

若仍报告训练量敏感性，宜保留每个版本的份额，在每个 b 折内减半。它能修复此例，修不掉第三节的同版本反例。我不会用这个更改换取“新方向”的判赢资格。〔[C28][C32]，[N01]〕

## 五　论文怎样得到强结论，又不多读一行

总表第三问是实际换对象比直接修正多得到什么。历史台账已经把事后空间与决策价值分开。主对照 CG、已签甲行和补充 03 的按折对照各有用途。以下只用原来已经打算算的量。〔[C08] 10、14，[C09] 15、371，[C06] 37–52、69，[C01] 47–50、105–107〕

**直接把最优点的界用在部署档。** 每块 b 表示颗、折和速度组，锁住补充 02 已学到的本窗系数 $t_b$，令 $d_b=t_b S_b$。在完全相同的部署列、支持、校准起点和场景权重上，只给这整份 d 乘共同倍率 λ。令 $\Phi(\lambda)=\min_w E\|u-Xw-\lambda d\|$，直接权重仍按块自由重配。把按折对照的真实最优误差记为 $R_F=\Phi(0)$，其可行对偶下界记为 $R_F^L$，补充 02 的底和底加本窗误差为 B 和 V。〔[C01] 47–50、125，[C06] 37–52，[N02]〕

$$R_F^L-V\ \le\ R_F-V\ \le\ \Phi(0)-\Phi(1)\ \le\ -\Phi'_+(0).$$

第一步靠可行下界，第二步因为 V 的直接权重是 λ=1 时的一组可行解，最后一步靠凸性。这里不需要估计右端。**只要左端大于零，就同时证明这批评价窗上两件事**。一是实际方案已经超过三路直接修正在本批上的最优重配。二是沿训练真正选出的那组 S 份额，从最优直接修正再走一点也有正方向。这个斜率针对已学份额向量，区别于第七版所有块同加一份的 σ。没有新增拟合、字段或新判据。〔[C01] 48、105、125，[C06] 47–52，[N02]〕

| 观察 | 可以写的句子 |
|---|---|
| 甲的配对带在零以上 | 在指定训练与部署规则下，加本窗位移并重学权重有折外收益。〔[C06] 69〕 |
| 同时有 $R_F^L-V>0$ | 在同一批可替换窗上，即使让这三路直接修正按颗、按折、按速度组事后自由重配，仍至少落后这个差额。按折带只作描述。〔[C01] 105，[N02]〕 |
| 甲过而上述下界未过 | 训练方案有增量。未能区分其来自本窗方向、约束放松，还是少付了配权代价。不能否定本窗作用。〔[C01] 106，[C06] 48–52，[N02]〕 |
| 只有拆半值为正 | 只能报告特定学习路径和样本量下的斜率。删去用上下端给真实方向定号、给额外收益封顶或断言加倍后节省减半的句子。〔[C01] 95–104，[C28][C32]〕 |

**为什么不能跨档归因。** 三折训练特征上的 σ 即使已知，也不能自动解释部署档的甲。取 X=(1,0)，三折档 S=(0,1)、u=(0,1)，σ=1。部署档换成 u=(−1,1)、S=(−1,0)，非负的直接权重无法向左走，加 S 可赚 $\sqrt 2-1$，允许直接权重为负则 S 没有额外方向。甚至保持 u=(−1,1) 不变，三折档在最优直接权重 −1 后仍有 σ=1。还有一种情形，即便 S 可被直接修正表示，训练上有两列相同、评价上分开时，伪逆可能读出假斜率。性质 25 已能检验后一种错误，单查全零列不够。〔[C01] 38、95–105、126、131，[C34]，[N02]〕

## 六　落稿、取舍与核对范围

**建议替换第七版第 95–104 行的判词。** “我们在不参与该次配权的场景上，量出沿本窗位移加入少量修正并允许直接修正相应退让时的改善率。改变训练样本量后的差异用于检查这一量的稳定性。对直接修正重配能力的判断，限于同一部署输出、同一批场景上可核实的最优误差比较。”〔[C01][C06]，[N01]〕

- **范围与费用。** 七代表菜单表仍回答压缩时上界和策略保留比例是否一致。判 Q 之前要有正的全菜单收益基准。无需为表一的归因问题删它。表一若保留效用未明的六次拆半拟合，代价是每抽七套配权。两到四小时只是原稿推算。按原设计只涉及四格，MTR 另定。〔[C01] 26、35–44、108–113、139–142，[C02] 50–55，[N01]〕
- **原代码能证明的范围。** 原文所指程序确有两折排除下的岭预测和 N6 分层查表。反向复用时要用 a 的已选参数，不能直接拿 b 的赢家。原代码还有单独的校准残差、分层和门，且释放了部分中间结果。两处引用不足以证明四格现存文件已经保有所有成品列。本轮未查站端存档。〔[C20] 165–204、279–306、311–343，[C49][C50]，[C25]〕
- **MTR 便条。** 对判断件引用的第二版，赞成来源核列、先交 S 减 CG 和速度另案。关门窗只有在该窗上 C 与 CG 数值确实不同且门标记独立可核时才有鉴别力。仅有关门窗不构成充分证明。此为纸面意见，未转发或查询进度。〔[C02] 26，[C19] 5、11–27，[C17]，[N01]〕
- **第零步与前提。** research-core、research-analysis。18 份指定材料及前轮绑定件核摘要，其中 5 份文稿核配套回执。另核第二版便条及回执、两份所引原文规定行。C01–07 和 C10 是新旧设计、判断、签字与原算法，C08–09 只取历史背景指定行，C11–18 是旧推演与工具，C19–21 是便条与代码、理论依据。C22–25 为核验记录。未打开实测逐窗件、保管汇总、封存判断或真值，未对外咨询。〔[C22][C23][C24][C25][C07][C08][C09][C11][C12][C13][C14][C15][C16][C17][C18]〕
- **复算边界。** 从 T5 工作目录用 Python 的 -B 选项运行，原脚本另用 -u。C26 是原脚本复跑，C27–34、C45–46 是本机独立合成、枚举及三列复核。程序版本、随机种子、场景分母和比较见各自输出。判断件另报的广泛扫描和 160 批嵌套覆盖率不在所附脚本的五节中，未列作独立复现。〔[C02] 36–41，[C03] 1–10、159–189，[C26][C27][C28][C29][C30][C31][C32][C33][C34][C45][C46]〕
- **自用绘图工具订正。** 原程序和首次报错 C35–36 保留。纯打印诊断 C37–38 说明我把本机输出摘要中的一个字符抄错，原始仿真输出未变。先记 C39，再从本线程首次仿真回传取回原预期摘要，另存新稿，差异见 C40–41。绘图只重跑一次，未改输入、比较项或数值。C42–44 为实际作图程序、输出和已目检的图。〔[C35][C36][C37][C38][C39][C40][C41][C42][C43][C44]〕
- **本机输入扫描。** [原样底单](records/trace.txt) 覆盖本线程 19004–19515 行，71 次工具输入，所列破坏性模式无命中。扫描只看输入，不展开嵌套解释器。截点后为读取底单、原有核验规则、撰写审阅及本机文证核验。未接站、修改原件、实验、台账或授权。〔[C47][C48][N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md 负责人指定的第七版原件、判断与复算程序。〔[C01]〕
SUPERSEDED-OK JUDGEMENT_CODEX_GIVE_WAY_20261227.md 负责人指定的第七版原件、判断与复算程序。〔[C02]〕
SUPERSEDED-OK split_slope_check.py 负责人指定的第七版原件、判断与复算程序。〔[C03]〕
SUPERSEDED-OK REVIEW_GIVE_WAY_20261227.md 前一轮原件，仅核上版反例和已改口径。〔[C04]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md 前一轮原件，仅核上版反例和已改口径。〔[C05]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 第九版签字及设计范围，以原件为准。〔[C06]〕
SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 第九版签字及设计范围，以原件为准。〔[C07]〕
SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 原问题与历史背景，限所引行段。〔[C08]〕
SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 原问题与历史背景，限所引行段。〔[C09]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 原问题与历史背景，限所引行段。〔[C10]〕
SUPERSEDED-OK nested.py 前轮代码和只读证据，限回溯原例。〔[C11]〕
SUPERSEDED-OK nested.txt 前轮代码和只读证据，限回溯原例。〔[C12]〕
SUPERSEDED-OK stable.py 前轮代码和只读证据，限回溯原例。〔[C13]〕
SUPERSEDED-OK stable.txt 前轮代码和只读证据，限回溯原例。〔[C14]〕
SUPERSEDED-OK profile.py 前轮代码和只读证据，限回溯原例。〔[C15]〕
SUPERSEDED-OK profile.txt 前轮代码和只读证据，限回溯原例。〔[C16]〕
SUPERSEDED-OK controls.txt 前轮代码和只读证据，限回溯原例。〔[C17]〕
SUPERSEDED-OK trace.py 前轮代码和只读证据，限回溯原例。〔[C18]〕
SUPERSEDED-OK NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227_r2.md 本轮判断所引第二版，仅核文字范围。〔[C19]〕
SUPERSEDED-OK cl298_core.py 第七版点名的历史实现或理论原文。〔[C20]〕
SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 第七版点名的历史实现或理论原文。〔[C21]〕
SUPERSEDED-OK basis.py 本轮独立审阅的程序、复算或审计留证。〔[C22]〕
SUPERSEDED-OK basis.txt 本轮独立审阅的程序、复算或审计留证。〔[C23]〕
SUPERSEDED-OK premises.py 本轮独立审阅的程序、复算或审计留证。〔[C24]〕
SUPERSEDED-OK premises.txt 本轮独立审阅的程序、复算或审计留证。〔[C25]〕
SUPERSEDED-OK replay.txt 本轮独立审阅的程序、复算或审计留证。〔[C26]〕
SUPERSEDED-OK cycles.py 本轮独立审阅的程序、复算或审计留证。〔[C27]〕
SUPERSEDED-OK cycles.txt 本轮独立审阅的程序、复算或审计留证。〔[C28]〕
SUPERSEDED-OK identical.py 本轮独立审阅的程序、复算或审计留证。〔[C29]〕
SUPERSEDED-OK identical.txt 本轮独立审阅的程序、复算或审计留证。〔[C30]〕
SUPERSEDED-OK plateau.py 本轮独立审阅的程序、复算或审计留证。〔[C31]〕
SUPERSEDED-OK plateau.txt 本轮独立审阅的程序、复算或审计留证。〔[C32]〕
SUPERSEDED-OK vectors.py 本轮独立审阅的程序、复算或审计留证。〔[C33]〕
SUPERSEDED-OK vectors.txt 本轮独立审阅的程序、复算或审计留证。〔[C34]〕
SUPERSEDED-OK figure.py 已由 figure_r2.py 订正，留首次错误作审计记录。〔[C35]〕
SUPERSEDED-OK figure.txt 已由 figure_r2.py 订正，留首次错误作审计记录。〔[C36]〕
SUPERSEDED-OK raw_figure.py 首次错误的纯诊断、原始回传与差异。〔[C37]〕
SUPERSEDED-OK raw_figure.txt 首次错误的纯诊断、原始回传与差异。〔[C38]〕
SUPERSEDED-OK figure_note.txt 首次错误的纯诊断、原始回传与差异。〔[C39]〕
SUPERSEDED-OK recover_plot_reference.py 首次错误的纯诊断、原始回传与差异。〔[C40]〕
SUPERSEDED-OK recover_plot_reference.txt 首次错误的纯诊断、原始回传与差异。〔[C41]〕
SUPERSEDED-OK figure_r2.py 本轮独立审阅的程序、复算或审计留证。〔[C42]〕
SUPERSEDED-OK figure_r2.txt 本轮独立审阅的程序、复算或审计留证。〔[C43]〕
SUPERSEDED-OK slope_limits.png 本轮独立审阅的程序、复算或审计留证。〔[C44]〕
SUPERSEDED-OK mixtures.py 本轮独立审阅的程序、复算或审计留证。〔[C45]〕
SUPERSEDED-OK mixtures.txt 本轮独立审阅的程序、复算或审计留证。〔[C46]〕
SUPERSEDED-OK trace.py 本轮独立审阅的程序、复算或审计留证。〔[C47]〕
SUPERSEDED-OK trace.txt 本轮独立审阅的程序、复算或审计留证。〔[C48]〕

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md | 97e2e39c26b6b80ad715c6141da6d88428b7831f2b3c529a5eb7096270a7cc16
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_GIVE_WAY_20261227.md | b7cc3d1168f9253e9f69db4afc454ebc601aab4f18a0d1a1222bfc9ba1de8235
C03 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\split_slope_check.py | 33385e14fe23f1eda3367eb54f8ac64b2743f6e76a92f054b4f4edafa21505be
C04 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | ed2249c43432dfdbf09928c1a1ba5a4e715ca7d400c13373a3b644fe16326dbd
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md | 3432be24b105a5978a1fee8a650a88ae20d61d1fd2c8fbcb063a882f78af276f
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C07 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C08 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C09 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C10 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C11 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\nested.py | 5e8729d39683f1b3217299e8327a213f59e6942996967dc74a7ebbe2bf74594d
C12 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\nested.txt | 3c172f58b67c9cafd81a424540c51fe727bbd0d92b3629e23de182456f30eef1
C13 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\stable.py | a49e77ac956a873e5dca91d7e75161051110086a62feeb2b7b49d2c1fb867fe9
C14 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\stable.txt | 5781a7b507282cbee92c94bc82074a0bc251f6a0f6452f3977dcf8190822bbb2
C15 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\profile.py | fd1e7c1fe75388d43f6cfce43271e22acf8bfdb914a4127febb6198e4ea4e851
C16 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\profile.txt | d4ec8136fc0c2abecc656123aa185338931f4fc1173e32d1428c85dfd0cbc3e2
C17 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\controls.txt | 844572de96f5a4344021826fa1344e23a5d4fb2bdd4f3ac34096f64459143449
C18 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\trace.py | 65c1dd76bc173d955ba6f56e42516448db4732230cd51259eb722e7a09475407
C19 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227_r2.md | 8a34cd55e4d7b579a3ba48341664cd8ab76e2aae6522a3d3098b601dbc102cb2
C20 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C21 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C22 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\basis.py | a2eb711c226ba6741fe98ce8588a9148223a9906d713e3fb1a547583b33b29f0
C23 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\basis.txt | 6d68b5c6393b4ab0a6a5d0139bc153ff7f8ac194364ec015cd8a9a7ca1477ba0
C24 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\premises.py | 19f5c43ebb5ceaad40a798101eff720f6a3865a25f2976e6e6b9c99182401be0
C25 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\premises.txt | 9d0222c73022f8aaf536971e492f0474c04a46904cf5e310e36af339eb63c2b6
C26 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\replay.txt | be9b5e391de5b880e57b45c2eae54083f9616e24ac2c66fd52a8be7bb2c2ed28
C27 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\cycles.py | ca72f98823216054df9bc0566738f70bc992e43d8a1dc650a2129dc46bce5800
C28 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\cycles.txt | e8ec1bd8314b2c59d1dd9c73435ad17203bc179445c2eacab40598eccbf83e33
C29 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\identical.py | fdfa99bb6371dc51b73af988227199da0e6d62bc5a8be532443a78f365b2c923
C30 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\identical.txt | 2122f5830130e340f0429a2396f8b606279ac4012075786a593943cf7567161a
C31 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\plateau.py | f836d7044a3ebf79e9a508451e2bc48ac5910162fc50515f798712744906aca5
C32 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\plateau.txt | 4e454ca390610756e6e71c7d5b28ee7822149cf43eaaf5f8b7a7a84a00a76b0c
C33 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\vectors.py | 03fc529d93c3775c73a6c0a7227c8542467d723b42edf88900ceca3aaa0b4590
C34 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\vectors.txt | ac612161efa102b0c842d1fc24a254d6683098075cff359fdd17a44cf411ac99
C35 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\figure.py | e8c995ac3e9101ffb2a3a1c2a2aa7bd89a1d437499529db88f4a6b891db2b230
C36 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\figure.txt | a6379fba8cf6a62d36c7aa8d907f30e9c6bac7596b88a7a29d403df94b16f70e
C37 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\raw_figure.py | 81b8f9a7f4623645b413f040a043c2af310b17f2c9ec39dd42c03990cb66bca4
C38 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\raw_figure.txt | ac0a9a6d9624da66db08d6b3bbf4389fe9eccdde8c51cc84482c7fb0481cefb5
C39 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\figure_note.txt | 0aefbb7cb03f4d665ec2ced8c5f9c7accfeb8d9fe38095315cc4730b1ad8969e
C40 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\recover_plot_reference.py | 30a8314206603f757ef0baabb56f6eb6a026f2af46657258885ef21d66fc91e2
C41 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\recover_plot_reference.txt | 76245c8c0dff211229d5db574665ae9bb938738539591a92deb459835c7da90b
C42 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\figure_r2.py | dd6238b73af47aa9b3715c2410dad0978539e57a1ed345530bfa51b4d24e526b
C43 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\figure_r2.txt | 39835a404adbaef1dd31bccf3db7ea0a9eb22a29c122698fbdca20ca6227c087
C44 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\slope_limits.png | ea98aa8303a9cdb856d2941b7ec335419a4e755361ce65f0561da6d81c2ec6d4
C45 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\mixtures.py | 75e9ba9506c417cdccb14edd32c98e11cd714a94b29caab73dd8fdd60bb49d2b
C46 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\mixtures.txt | 356463e5e326acba393f5ecb207cb11a521007456dc050f8ef09be5ee2c02336
C47 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\trace.py | f4370b273a47ee3067882dc5f93fbab53a6800e9f6e6364c0e61d304826fb380
C48 | sha | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\trace.txt | 27a10cf7f3518c916e9325a59a6ad0decade221edadd70f4d96f28f16263c405
C49 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 204 | contains "BASEB[alpha][a][m] = ph[fold[tr] == g_]"
C50 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 327 | contains "K9.n6_lookup(n6fit[K]"
C51 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 27 | contains "Identity and bound."
C52 | line | T5\cl_mainline_private_20261226\astar_r7_review_1227_01\records\plateau.txt | 15 | contains "A 0.8799124 0.7049075 0.9791971 300 0"
C53 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r7_THREE_TABLES.md | 142 | contains "新方向为零、而误判明显高于名义值"
N01 | nocode | 本轮科学建议、工作边界和未获执行授权的说明。
N02 | nocode | 独立推导、合成例设计和论文读法。
```
