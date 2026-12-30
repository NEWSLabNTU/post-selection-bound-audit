# 镜像能排除什么，怎样检验本窗菜单的增量

Tier 1 - 负责人内部科学审阅。若把已知先验的非线性变换错认成新增信息，机制结论会越界。签前仍可改读法。〔[C01][C02][N01]〕
Action: none

**建议先改第十四版的几处判读，再签。** 双向换整张菜单和共同起点的无门朝向值得保留。把主张落在“换掉候选集合会损失多少，以及哪些预设的输出修正可以补回来”。补充 02 已回答指定学生是否够用。补充 03 最有价值的新增量是固定本窗配方，把学生放回 S 的位置，再算一次误差。三张表无需再扩为第四张。〔[C01] 32–92、205–238，[C04] 37–86，[C05][N02]〕

这份审阅不构成签署、派发或读取许可。只写本机私域的分析、脚本和记录。沿用上轮 Claude 原答，未再付费咨询，未取新模型数，未接站，未改已签方案或公共台账。〔[C03][C05][C07][C44][N01]〕

## 一　先分清三个问题

固定训练结果和外折。X 包括预测时不查替换输出可用的特征、分层、折、合法资格、各臂原先验、配方及可用的匹配变量。菜单 M 是本窗合法替换的候选输出，U 是目标减校准输出，J 是逐帧欧氏长度的平均。分析若把候选个数也算已知，要放进 X。若只允许学生那几列，明确缩小 X。不能把整个场景与实际喂给修正的先验混用。〔[C04] 47–61、84，[C06][C08][N02]〕

- **配方能否搬走。** 同一个接收窗，只换候选集合，损失会上升吗？两套规则各换一次，回答这个问题。〔[C01] 54–66，[C03] 23–25，[N02]〕
- **能否省掉评价时的查询。** 给指定的学生和直接修正重新配权，能不能在已定的误差尺度上替换 S？用丁。已有学生后再查是否值得，用乙。训练仍可用教师示范。〔[C04] 56–61、68–86〕
- **条件信息是否改变。** 给定 X 后，M 是否仍改变 U 的条件分布？再往前一步，知道 M 后能否降低最佳预测的期望 ADE？前者即使成立，最优动作也可能不变。例如菜单只提示左右对称误差的绝对大小，零修正仍是最优之一。〔[N02]〕

第六版总表的主问题是事后空间到决策收益的落差。台账早已保留“菜单替先验去噪”和“直接修正参数不合适”两种解释。论文最有分量的证据是把这些解释变成有明确竞争范围的可复核比较，哪怕结局是某个系统上查菜单的优势能由另一种输出修正复现。〔[C10] 10–12，[C11] 40、62、311、371，[C16][N02]〕

## 二　双向交换、镜像和学生同时通过，仍分不开两个世界

**手例。** 每窗都可替换，每帧相同。X 有两个独立等概率符号 x、y。甲世界 σ=xy，乙世界 σ 是独立的等概率符号。两边 U=S=(1,σ)，借来 T=(1,τ)，τ 独立等概率。菜单各只有一条。门前 p_G=(4,0)，CG 与 N6 都没执行，S 和供窗都开门。两份菜单长度、到同一先验的距离、候选数都相同。按平方损失学一个仅含原始主效应的学生，两边都给 f=(1,0)。这是固定列的可识别性手例，未声称跑出了实际模型的选参或已签学生。〔[C37][C38][C39][C40][N02]〕

两套菜单权重均可由平均 ADE 选到 1。本窗无误差，供窗配 b 时平均误差为 (√2·绝对值(1−b)+√((1−b)²+(1+b)²))/2。在 1 处左导数负、右导数正。给供窗再配任意直接横向修正，按 τ 分组后纵向仍要同时拟合 ±1，平均绝对误差至少 1，输出 (1,0) 取等。〔[C37][C38][N02]〕

| 合成量，距离单位任意 | 甲，已在先验内 | 乙，需见菜单 | 核对 |
|---|---:|---:|---|
| A₀、轴外部分 | 0.5、0.5 | 0.5、0.5 | [C38][C42] |
| 两套配方各自只换菜单的损失 | 1、1 | 1、1 | [C38] |
| 最优混合仍落后的量、学生替换损失、在学生上加入查询的优势 | 1、1、1 | 1、1、1 | [C38][C40][N02] |
| 给定 X，独立重抽菜单的损失 | 0 | 1 | [C40] |
| 所有只看 X 的规则中最优者相对看菜单者的误差差 | 0 | 1 | [C40][N02] |

**把学生换成非线性的还会这样吗？** 会。另取 256 个先验状态，构造与原坐标和三组有限随机特征都正交的非零函数 r。两种世界分别让纵向位移等于 r(X) 与独立同分布抽取的 r。每折重复同一分布。在这组固定特征下，三种带宽和四种正则强度都学不出纵向项，最大残差预测幅度小于 3×10⁻¹⁵。两套同配方差约 0.2993、0.2810，轴外投影约 0.0598，学生替换、学生上加本窗、混合仍落后的差均约 0.2022，两个世界相同。真实查询相对完整先验的最优价值却是 0 和 0.2022。例子专门对已选特征构造，只说明有限学生推不出普遍结论，不能据此估计实际发生率。〔[C39][C40][N02]〕

这里的区别并不要求先验学不到非线性。甲世界给一个确切的乘积就能消掉全部差距。即使一个简单的合成开门世界通过了学生验收，也只证明那个难度的功能可用。〔[C04] 56–60，[C01] 126、269，[C40][N02]〕

## 三　镜像的严格读法

把两条菜单都用同一 p_G 选最近者，不设门。记 e 为 U 的单位方向，d 为两条赢家的单位方向之差，q 为两长度较小者，E_q 是按 q 加权后再除总权重。逐帧用 P 投到 p_G 轴外，h=P d。两条都镜像后，轴内分量不变，h 变号。因此 A⊥=E_q〈e,h〉正是原 A₀ 与两条同翻后的 A₀ 之差的一半。单翻 S 不作证据。这里的误差方向是目标相对校准点的方向。〔[C01] 81–86、128–141，[C21] 62–67，[N02]〕

**找到一处实际判错。** 100 个合成场景，三颗复制，30 帧同形。p_G=(1,0)，误差竖直向上或向下，两份菜单各一条，长度均为 1，横坐标相同。沿正确侧的纵向分量，40 窗本窗 +0.8、供窗 −0.8，另 60 窗本窗 −0.1、供窗 +0.1。上下成对互借，距离和门都相同。同一批 2,000 抽下 A₀=A⊥=0.52，配对带 [0.34,0.70]，本窗指对率却只有 40%，供窗为 60%。第 233 行“更常指对”须改为“沿轴外方向，每单位共同长度的平均有符号投影更大”。无需新增命中率。〔[C01] 233、265、279，[C37][C38][N02]〕

**一个可写进论文的推论。** 任取只沿 p_G 的方向预测 b，允许每窗每帧任意开门和改变尺度，甚至反号。把 h 按同一个非负系数 c 加给 b。由于逐帧正交，针对 e 的加权平方误差下降恰为下式。〔[C41][C42][N02]〕

$$
R_q(b)-R_q(b+c h)=2c A_\perp-c^2 C,\qquad C=E_q\Vert h\Vert^2\le4 .
$$

最优下降为 (A⊥ 的正部)²/C，C 为零则记零。即使不加报 C，只靠已有 A⊥ 也得到至少 (A⊥ 的正部)²/4 的描述下界。该结论对所有沿轴调门调步长的 b 相同。这里加的是两菜单的方向差，目标是方向平方误差，系数按本批求优。不能换算为 ADE 毫米、对 CG 两轴独立配重的胜利、合法单换的可部署收益或新信息。〔[C01] 38–39、81–86，[C41][C42][N02]〕

**为什么这一界回答了半个问题。** 按同一 q 权重定义 μ=E_q[e 给定 X]，ν=E_q[e 给定 X 和两张菜单]。由条件期望、柯西不等式与条件正交性，〔[C41][C42][N02]〕

$$
\frac{(A_\perp^+)^2}{C}
\le E_q\Vert P\nu\Vert^2
= E_q\Vert P\mu\Vert^2+E_q\Vert P(\nu-\mu)\Vert^2 .
$$

第一项是已有先验能预测、但这一条轴没表达的部分，第二项是看过两份菜单以后增加的方向均值变化。若借来的菜单确实外生，且二者都不给出 X 外的方向信息，第二项为零。此时正读数反过来要求先验至少漏表达这么多轴外能力。手例中左端为 0.25，右端两项分别是 (0.5,0) 与 (0,0.5)。独立生成 10,000 组离散分布，三种 b 的恒等式和界均通过。这个分解阐明解释边界，右端两项不能用这三张表直接估出来。〔[C41][C42][N02]〕

## 四　只加一个学生读数

写 d 为本窗组合的直接修正部分，a 为其中 S 的系数，S 为实际位移，关门记零。保持 d、a 和所有输入口径不变，用已签学生输出 f 替代 S，不再乘 S 的门，不除教师或学生的系数，不以本窗动作是否非零挑窗。只在补充 03 增加折外误差 F=E J(U−d−a f)，原补充 02 及其验收不动。F 是一个替换读数，不是第六个拟合。〔[C04] 37–61、107–110，[C05][C01] 62–66，[N02]〕

设 V 为原本窗组合误差，W₂ 为同配方用供窗重选后的误差，L学为已签的底加学生误差。令 Γ=F−V，在同一受评集合、同一权重和每次同抽内均有〔[C04] 68–82，[C41][C42][N02]〕

$$
W_2-V=(W_2-F)+\Gamma,\qquad
丁=L_{\rm 学}-V=(L_{\rm 学}-F)+\Gamma .
$$

这样能问清两件事。如果 W₂−V 正而 Γ 小且上端也小，先报告该学生可以在多小的损失内复现同一配方，以及换供窗相对它损失多少。如果 Γ 大而丁小，重配权重可能补回差距。用乙问合用是否还有增量。要说两笔差的差，逐窗作差重抽，不能相减带端。没有事前可接受损失阈值就报上端，不作等效判断。学生验收失败，所有依赖它的行一起停读。〔[C01] 269，[C04] 60、68–86，[C42][N02]〕

**从 D≤g 到“学生为什么输”。** 令 m=E[S 给定 X]，r 为 U−d−a f 的逐帧单位方向，零帧取零，r̄=E[r 给定 X]。先对每个固定外折的训练结果取条件，再平均。平方损失学生指向 m，现实中的有限拟合未必得到 m。用范数支撑面得〔[C04] 56–59，[C16][C39][C40][N02]〕

$$
\Gamma\le E\langle a r,S-f\rangle
= E\langle a(r-\bar r),S-m\rangle + E\langle a\bar r,m-f\rangle .
$$

前项量的是超出 X 可预测部分后，候选动作与误差方向还一起变化多少。后项允许学生没学好就产生正数。若在 X 给定后 U 与 M 独立，前项为零；由条件 Jensen 也直接得到 Γ≤E[a J(m−f)]。若确知 f=m，正的总体 Γ 就驳倒这一独立性。学生与教师的实测距离不能代替该条件偏差的精确值，因为即使在有信息世界，三角不等式也总给 Γ≤E[a J(S−f)]。合成的条件乘积检验与一般分布检验各 10,000 组。〔[C39][C40][N02]〕

**真要区分信息和表达。** 固定模型与训练结果，在给定 X 下独立重抽一整张菜单 M′，保持候选之间的联合结构和规则不变。若 U 与菜单在 X 给定下独立，两张菜单对同一 U 的期望损失相同，无论先验是多复杂的非线性函数。完全相同 X 的独立重复窗可做组内对换。正差在这个前提下才指向条件依赖，零差仍可能是规则用不到信息。要说最优 ADE 有价值，还需证明更丰富的信息改变最优决策风险。当前供窗按速度配，不保证是这种条件重抽。没有核到足量同 X 重复和可信条件生成机制，本轮不建议把近邻或粗分层冒充这一检验。〔[C01] 277，[C39][C40][N02]〕

## 五　签前最小修改

**保留两套配方的双向交换。** 我之前把“换执行列”放在最前，它只能隔离外层权重。第十四版锁到内层更好。接收窗、基线、岭参数、尺度、数值阈值、并列次序和外层系数都固定，重新在另一份有序候选里挑选并按原阈值过门。得分变化导致开关变化仍是这项实际策略差的一部分。W₁ 是拆账过渡。对两臂完全相同的有序菜单，两次纯交换差都应为零，剩下只保证不大于零。现有代表程序有两份菜单按同一先验栈打分的路径，实际赢家数组能否在各格直接复用由原实现决定。〔[C01] 54–66、262–264，[C02] 13–34，[C03] 23–25，[C08] 99–138、273–302，[C09][C19][C20][N02]〕

**把三种供窗用法留给最强对手。** 第 60 行写明同一截上 B₃−V≤W₁−V、W₂−V、W−V、B₂−V。只在没出手那截再与取小比。不能推 B₃−V≤W−W₃，反向比较换了基准。比如手例令供窗配方的借用权重为零，反向差是零，B₃−V 仍为 1。性质 33 已正确点名两笔，正文跟齐即可。右端是实配权重算出的数，也确实是整族最低下端的上界。严格结论须沿第 205 行分别核原样本可行下界和正抽次数。英句的目标写“底加本窗组合”，避免读成单用 S。〔[C01] 53–71、97–99、157、205–220、262，[C37][C38][N02]〕

**把 A₀ 读成共同长度加权的朝向。** A₀ 不含两套部署门，但 q 仍会改变各窗的贡献，零长度帧没有权重。轴外只在 p_G 非零帧定义，建议 p_G 为零的贡献单列，保留 A₀ 总分母，使轴内、轴外、无轴三项相加复原。U 为零时单位向量取零。q 总和为零的原样本或重抽记无定义并计数，不能当零或悄悄删抽。每毫米分母为零也同样处理。供窗缺失按原臂记不动，反向的 S° 如何处理须明确。纯菜单对照用有供窗的共同支持，另报缺供窗的贡献以对回全量己。若只有一套过，写“只在这一套中证实”，两套显著性不同不能单独推出配方效应不同。〔[C01] 66、81–86、220–235、265，[C21] 55–66，[C38][C42][N02]〕

**Claude 关于 p_S 的担忧有一部分成立。** 我复算的 AutoBot 表里，15 对 S 与供窗的尺度和门槛没有一对完全相同。S 与 CG 的岭强度虽相同，逐颗的尺度比却分别有 3、2、4 种。合成每折等权、p_G 只有单位横向，目标为各折实际倍率乘 p_G，给一套共用系数，平均绝对误差最小仍有 11/70、1/7、3/10 单位，给 p_S 列就为零。这是用实测倍率造的例子，不是三颗的真实损失。在 CG 关而 N6 开的窗，原对手也未必有门前方向。仅在 S 出手窗试 p_S 同样不能排除这点。〔[C01] 38–39、116，[C02] 52–55，[C06] 45，[C07] 138–158，[C23] 200–218，[C37][C38][N02]〕

我会把 p_S 两轴列作可选的对照敏感性，不强行扩主求解。若要声称“给足 S 自己的原先验后仍追不上”，就要实际给它，并在两类窗上允许分配系数。若只写“列明的部署修正及供窗变体”，省掉这项可接受。按折对手和已签学生是不同的补充，不能互相替代。不能由上述倍率推定真实矩阵病态。七代表回答压缩问题，放附录；不加单臂镜像、半值律或另一套新训练。〔[C01] 48、88–92、153–158、278，[C07] 85–104、143–158，[N02]〕

## 六　实测、造数与可证伪预测

**实测只用已收汇总。** MTR 的 3,247 个可替换窗上，S 相对借菜单为 +1.065 mm，普通配对区间向外取 [0.396,1.746]，相对 CG 为 +0.220 mm，区间 [−0.377,0.815]。两差相减，CG 相对借菜单点值约 +0.845 mm。5,858 全窗相应是 +0.590、+0.122、+0.468 mm。最后一项没有由前两条带推出配对区间。借来方案比 CG 弱足以让两条观察同时成立。它们不能告诉我们是否来自门、方向、规则，或借来的候选不合用。〔[C13][C41][C42][N02]〕

**造数独立复跑。** 对随件方向脚本的四个世界各跑 100 批，每批 400 抽。依次取没有自有方向信号、只提示哪些窗该动、方向强度 0.3、先验乘积，原比值判正为 0、100、5、7 批，A₀ 为 3、2、100、92，轴外为 4、5、96、55。第一组单翻 S 为 15 批。这些频数描述四种构造，不是现实概率。该脚本让随机 rr 同时缩放残差和菜单，供窗又换成接收者的 rr。除非把 rr 视为已知，不能把第一组当作 U 与菜单条件独立的世界。〔[C21] 26–48、62–85，[C22][C32][C33][N02]〕

**读前押注保留一条。** 先看原四格是否逐格 A₀>0，有反号就放弃“逐格同向”。带与点值分别报。MTR 值得另行登记为第五格复验，只对未读机制量称为读前，已知它的主对照结果。模型共享场景，不算五份独立证据。第二条探索预测可能被长度击败。让 U 与 S 同轴、长度均衡取 1 或 3，供窗独立取相同两档，门前修正恒定且部署两路关。A₀ 和轴外皆零，最优常量加供窗仍差 1。若没有格满足前件，写“本批没有检验到该预测”。〔[C01] 32、139–142，[C07] 85–95，[C13][C37][C38][N02]〕

**可供论文采用的问题表述。** We distinguish the cost of replacing a window’s candidates under a fixed decision rule from the cost of replacing its chosen displacement with a prediction based on pre-query features. Both costs can be positive even when those features fully determine the useful action.〔[C04][C38][C40][N02]〕

## 七　本轮前提、复现与扫描

**第零步。** R14 无后缀回执对应别稿拒件，首次按文件名定位失败。保留初始输出并按已点名目录内相邻回执的正文摘要定位。用于本轮的同名第六份回执绑定 cd2d3c04…，终行为 PASS。判断件与前轮原稿也各有匹配回执。修订脚本只改 R14 的回执后缀和说明，原比较项不改。按本次获准范围核了 18 件与随文 5 件的身份，未执行原生产流程，未核未授权的数据。〔[C24][C25][C26][C27][C28][C29][C30][C31][N01]〕

**手例与复现。** 本次仅内部科学意见。没有领取执行方验收或一次性任务。手例以代数预测为正例，以频率反向、配方换错基准和只靠先验乘积为反例。工作区根目录启动 Python 3.9.13、NumPy 2.0.2，OPENBLAS、MKL、OMP 各限单线程，逐个运行 python -B -u 加本目录下的 replay、geometry.py、student_pair.py 和 axis.py，随机种子和断言见各文件，输出位于 records。首次定位 replay.py 时遗漏实际文件无扩展名，尚未启动该程序。先记录并诊断，实际执行使用原文件，脚本字节差异为空，未改任何预期。随件造数程序以非主入口载入，仅复跑上文列出的四组。〔[C32][C33][C34][C35][C36][C37][C38][C39][C40][C41][C42][N01]〕

**扫描。** 仅本会话本轮记录第 24506–24872 行，53 次工具输入，逐条词法扫描与来源见 records/trace.txt。未见破坏性命令命中。嵌套调用和截止后工作人工补列为读取本轮审阅前提、工具回执与草稿，写本稿及本地核验，不对外发送。没有 SSH、远程写入或采集。核的是已点名的历史台账快照及第六版相应条目，未把它们当成实时账。skill 与本地工具身份见记录。〔[C10][C11][C14][C15][C43][C44][N01]〕

下列文件逐项说明用途。旧稿或早次自检只用于历史比对，正文判断以匹配版为准。〔[N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md 前提，受审精确版本，决定各节问题与读法〔[C01]〕

SUPERSEDED-OK JUDGEMENT_CODEX_THEORY_AND_R13_20261228.md 前提，原判断及分歧，对应第二、五、六节〔[C02]〕

SUPERSEDED-OK FIXED_WEIGHTS_AND_DIRECTION_20261228.md 背景，上轮关于内外层交换的原话，核第五节〔[C03]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提，已签学生与各差值，管第一、四、五节〔[C04]〕

SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 前提，签署范围，约束第四节不改原稿〔[C05]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提，父设计的门与位移，核第一、五节〔[C06]〕

SUPERSEDED-OK CLAUDE_ANSWER.md 前提，前轮 Claude 原答，仅用于第五、六节意见比较〔[C07]〕

SUPERSEDED-OK cl298_core.py 前提，第五节接收窗与供窗评分路径的代表实现〔[C08]〕

SUPERSEDED-OK cl259_core.py 前提，第五节评分与并列依据，限该副本〔[C09]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 背景，原总表问题与旧状态，用于第一节〔[C10]〕

SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 背景，仅用指定历史快照追溯第一节争论〔[C11]〕

SUPERSEDED-OK PRIOR.md 背景，历史先验判断，不当作最终判定〔[C12]〕

SUPERSEDED-OK tail.json 前提，第六节 MTR 已交汇总，只核指定项目〔[C13]〕

SUPERSEDED-OK gate_all.py 工具，文稿核验程序身份〔[C14]〕

SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 工具，本轮纪律来源〔[C15]〕

SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 背景，原方向界，第四节〔[C16]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r13_THREE_TABLES.md 背景，只为版本沿革，签阅用第十四版〔[C17]〕

SUPERSEDED-OK trace14.py 工具，上轮会话扫描格式参考〔[C18]〕

SUPERSEDED-OK one_change_check.py 背景，原手例程序，仅对照第五节〔[C19]〕

SUPERSEDED-OK one_change_check.txt 背景，手例历史输出，不代替本轮计算〔[C20]〕

SUPERSEDED-OK menu_worlds.py 前提，第六节复跑的源程序〔[C21]〕

SUPERSEDED-OK menu_worlds_direction.txt 前提，第六节已交方向计数的来源〔[C22]〕

SUPERSEDED-OK B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md 前提，第五节实测超参数原表〔[C23]〕

SUPERSEDED-OK sources.py 工具，首轮定位旧稿回执，已由 sources_02.py 替代，仅留痕〔[C24]〕

SUPERSEDED-OK sources.txt 工具，首次旧稿回执定位错误的原输出，已由 sources_02.txt 替代，仅留痕〔[C25]〕

SUPERSEDED-OK receipt_names.py 工具，回执身份诊断，解释第七节〔[C26]〕

SUPERSEDED-OK receipt_names.txt 工具，回执摘要对应关系，解释第七节〔[C27]〕

SUPERSEDED-OK sources_02.py 工具，绑定正确的第六份凭据，复查原比较项〔[C28]〕

SUPERSEDED-OK sources_02.txt 前提，第七节原件身份核对结果〔[C29]〕

SUPERSEDED-OK more.py 工具，随件前提核查〔[C30]〕

SUPERSEDED-OK more.txt 前提，随件身份，支持第五、六节〔[C31]〕

SUPERSEDED-OK replay 工具，第六节四世界重放，无扩展名〔[C32]〕

SUPERSEDED-OK replay_02.txt 前提，第六节四世界重算输出〔[C33]〕

SUPERSEDED-OK names_check.py 工具，本轮重放前名称诊断〔[C34]〕

SUPERSEDED-OK names_check.txt 工具，本轮重放前名称诊断结果〔[C35]〕

SUPERSEDED-OK before_replay.txt 工具，启动前命名记录，实际运行凭据为 replay_02.txt〔[C36]〕

SUPERSEDED-OK geometry.py 工具，第二、三、五、六节几何手例与尺度〔[C37]〕

SUPERSEDED-OK geometry.txt 前提，几何手例及实测尺度，第二、三、五、六节〔[C38]〕

SUPERSEDED-OK student_pair.py 工具，第二、四节学生与独立性验算〔[C39]〕

SUPERSEDED-OK student_pair.txt 前提，第二、四节实验记录〔[C40]〕

SUPERSEDED-OK axis.py 工具，第三至六节方向恒等式、误差与汇总核查〔[C41]〕

SUPERSEDED-OK axis.txt 前提，第三至六节复算结果〔[C42]〕

SUPERSEDED-OK trace.py 工具，本轮会话扫描与本地软件身份〔[C43]〕

SUPERSEDED-OK trace.txt 前提，第七节扫描原样输出与绑定清单〔[C44]〕

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md | cd2d3c04c8f7997c6a75c987c56f45bbe5f7e233abe789ccfb7900744907e3e1
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_THEORY_AND_R13_20261228.md | 08688baca405c1e27f5251c3291c3538d4d461f7bd6bbac9c1a2cf8714d50a3e
C03 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\FIXED_WEIGHTS_AND_DIRECTION_20261228.md | d6aa7bf7e4828a3a537aa754f6d1cd8e54e7d5dd6189c0f745c29525bce324a3
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C05 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C07 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\CLAUDE_ANSWER.md | 508eec3c146b80e021122916aece8e025477a6c7b154e1543c6571f0e0df3703
C08 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C09 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C10 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C11 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C12 | sha | T5\cl_mainline_private_20261226\mechanism_theory_r13_1227_01\PRIOR.md | f384e973a6cf06141b55e32061ca2de7848c7e65721a184d1737fa2f2597699e
C13 | sha | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8
C14 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C15 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C16 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C17 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r13_THREE_TABLES.md | e734485c4a8aeb5d330f6b0061edf3a13081b2cb0a0b09ec84fd713674b06b7c
C18 | sha | T5\cl_mainline_private_20261226\fixed_weights_direction_1227_01\trace14.py | 0aab5e81b915ffc472792db4d8dc3fe316141f125ebf6921d37b7e3029c8fdb3
C19 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\one_change_check.py | d4bc2b6944eadc321c73e3f3055e6e7fd3e4b8f3dccd4420e20acebe2550bbf6
C20 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\one_change_check.txt | a6ee6f6695e5fe1a1fee198ffc4df8a424a82a3f3d66bb6c7e9859810cdc12fb
C21 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\menu_worlds.py | 79160a0b0346d3e4376ed6dedcd704b9588fa21dd7cd615c15093601f7a56c46
C22 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\menu_worlds_direction.txt | c9e24ad8e53b093431d00a5b48b6e020d8b1f28491bb5ebde063689fbcbc1f4c
C23 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C24 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\sources.py | d603cd611a825807ee325d60edc648cefa71f4358e4b35506a695d3e23dc09c0
C25 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\sources.txt | 6630cd637c8a5ad06213b7320875a3411f853a921898e4621a58bea07db9bcfe
C26 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\receipt_names.py | 3bb3b10adc58490c0e98762e2c5b78b9626dcfeca279f198f5cac3d2be96066e
C27 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\receipt_names.txt | 20abc1e0ce79dbd02bdb47ba7f2a3bd548e0d39430d9536d805e2fbe3b9e08b0
C28 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\sources_02.py | 5437f390adc29349e9a202afc35a71095ca7ef5b322d81781b467d56f5360673
C29 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\sources_02.txt | c59f8bee8e5bec203dba54cdd5aa943fa5c58acd16a26832a729b988c46064bd
C30 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\more.py | a7e2363d78f66c7a59b60d55bf1e6134319c16d12b4a48ed3dda69c11cf0edb4
C31 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\more.txt | 1a11c442c226047cd374b727000eaf1de6e4267a8ef9d67233348e4035274b26
C32 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\replay | 2ee8f41ebe74c80ef6d3602580d69f80ad59f55f033b97f8166a329f146f0809
C33 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\replay_02.txt | 04a60049fb939dd9a6a3deb8f1e9455f3e590fb68aadd33d7df78621cd49c98a
C34 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\names_check.py | 77f085d121e3318c8e93e1eeb9a12b1df789fdb215f1f3e9bf6d35802c532660
C35 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\names_check.txt | 60677f4182bf47068a88e303e46985b78020ac65407fcceb70b4ca298bc0fffd
C36 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\before_replay.txt | e7cb8b25379a47677835ea26642106042afea4f38d83dac32a4a1b32f1074f34
C37 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\geometry.py | d64dbf19a3682296308f4621b63ead55adccefed1b0586e371c7307088c02adc
C38 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\geometry.txt | fe5f71581cd28c6e2678da6d2647faf1639ed5ead2218bab43a31341597b03f8
C39 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\student_pair.py | f4610463df1e577b4c4ba887b188c193039f47186499893e79e5b2c464675fbc
C40 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\student_pair.txt | c84c510a9de0a0561b6579552a4afcad13f06c3c80b7b475fd23726692318953
C41 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\axis.py | 79b8258a01a391c708345ddc6886b788ff4e29f441fa9a0cd5ba6cdf3b453a29
C42 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\axis.txt | d8687a95f80b1ec8ca8b5d7324156aace67d4b5b94fece92c7b47bfbda249cc2
C43 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\trace.py | 02b1803733d30a5fe5f6515c660930215704b8f565ba6a95959684021fbf92b4
C44 | sha | T5\cl_mainline_private_20261226\prior_and_menu_r14_1228_01\records\trace.txt | 261b4178e7ff1e1f516aafe679da7671dc03c3f264e505a05eb903ac15109f52
N01 | nocode | 本轮操作、已有授权、个人阅读和工具使用说明。
N02 | nocode | 本文独立推导、验算解释、适用假设、设计及写作建议。
```