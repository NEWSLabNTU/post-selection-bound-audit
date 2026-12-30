# 第十二版审阅　直接修正的下界与本窗菜单的可比增量

Tier 1 - 负责人内部科学审阅。若把换过列的最优值当成原题下界，会把能追平的对手判成追不上。可在设计签署前用本文的合成例复核。〔[C28] 3–5、35–58、181、203，[C103][N01]〕
Action: none

**我建议先改第 44 行与性质 24、28，再签。** 保留重调、补开、己行两截和逐抽取小。原始列扣减在实数下成立。我复跑了随件程序，也在同一批窗和同一批抽号上发现了一个条件性假放行。它发生在先舍入成列、又只凭五折系数相等删列的口径。实际模型是否使用这种口径没有核实。补充 02 第九版的原签件不动。〔[C05][C06][C28] 35–58、181–189，[C31] 25–46，[C98][C102][C103][N02]〕

**论文最有用的简化。** 双关窗与其余窗的补开列不共享系数。双关的“取小”只用两列，可以先独立证明。全组的五列块出现难解情形时，这条结论仍可能成立。两种读数都在同一次获准评分内归约，本文没有批准读取或要求另开一次。〔[C28] 29–58，[C35] 3–5，[C43] 1–15，[C72][C73][N02]〕

## 一　哪一种删列会判错

**反例一，保持列的定义比提高求解精度更要紧。** 在同一速度组和五折中，直接修正只开一轴 G。三颗取相同的合成输入。每窗三十帧，前二十帧 G=1，后十帧 G=1+ε，ε=2⁻⁵²。各折底权重同为 3。实际存储的底列记为 b=fl(3G)。前二十帧为 3，后十帧为 3+4ε，精确的 3G 在后十帧为 3+3ε。允许 b 的系数非负。取目标残差 u 和本窗组合位移 v 都等于 b 加上后十帧的 1/32，V 的误差为零。只检验拟合后送给审计器的列，不声称完整学习程序必然产出这组列。〔[C28] 35–45，[C65][C66][C102][C103][N02]〕

原列上有一套逐帧精确命中的合法权重。以下等式用有理数逐项核过。〔[C102][C103] 3–6〕

$$-3\cdot 2^{47}G+(1+2^{47})b=u.$$

删掉 b 后只有 G。绝对误差的加权中位数解是 3，因为前二十帧的权重大于余下十帧乘以 1+ε。新问题最小误差为 (1/32+ε)/3，约 0.01041667 mm。两题有不同的正确答案。〔[C96][C97] 3–10，[C103] 5–12，[N02]〕

| 同一百个场景、五折、两速度组、三颗相同，逐场景配对 2,000 抽 | 下界严格正的抽数 | 下端或下界 mm |
|---|---:|---:|
| 保留存储列，真误差为零，原函数保守回退 | 0 | 0〔[C103] 6–9〕 |
| 按第 44 行先删底列，再调用原函数 | 2,000 | +0.0104111352〔[C103] 7–11〕 |

删列后的最大表面缺口约 0.000198 mm，小于 0.001。三颗相同可复用同一结果，第二次复核用一百个场景实际行与每抽重复次数，未按类型压缩。这个错误发生在认证之前。第十二版原函数自身没有自动按五折权重删列，未删时保守回退正确。若设计事先明确 b 就是代数上的 3G，删列在这个例子中完全正确。两种口径需要签前选定。〔[C28] 44、181–185，[C31] 29–36，[C96][C97][C102][C103][N02]〕

**建议替换第 44 行。** 以交付审计器的有限数组所表达的精确数为准。只有能证明该列属于其余列允许的锥，才删除它。精确零列、同列且保留更宽的符号权限是特例。不可仅凭五折系数相同删掉舍入过的底列。按折放宽时也须保持集合包含，可逐折保留相同的两列混合量，或证明它们已被精确包含。若坚持从基础列与权重按公式定义所有组合，则底、组合、V、B₅、性质 28 和几何链一同遵守该定义，另记与原签执行量的差异，不改已签甲行。〔[C05] 37–52，[C28] 35–45、185，[C43] 167–173，[C66][C103][N02]〕

**反例二，原函数自身有一个输入范围漏洞。** 单列全等于 2⁻⁶⁰⁰，目标全为 1。系数 2⁶⁰⁰ 可使误差为零。直接平方下溢，函数把非零列略去，零起点返回约 0.9999995 的假下界。这个例子检验保护分支，不作为真实预测器量级。应先在正权重支持上按分量检验真零，非零时用整列统一的二的幂安全缩放，无法包住就回退。缩放不能逐折改变共享权重。〔[C31] 29–33，[C97] 11–14，[C65][C66][N02]〕

## 二　真实五个模型的风险可说到哪里

**“需要两路在每窗每帧约十二位相同”是错误的必要条件。** 我构造了两条正交轴和几乎等于两轴之和的第三列，最大两两余弦只有 0.707107。目标在原有符号列内。第十一版旧函数仍给 +0.00858 mm 的假下界，第十二版原列办法返回 0。第十二版随件还原的是特定两列扰动序列，不能从它推出五格的门槛或发生率。〔[C28] 83–85、181，[C30] 13–17，[C31] 59–62，[C97] 15–17，[N02]〕

- **双关 Z。** CG 与 N6 两个执行标记都为否。补开的 CG 纵横向若逐帧正交，就没有这两列相互抵消的病态。要检查的是坐标转换、空支持、极小轴和原门前的参数是否拿对。〔[C09][C10][C28] 31–41，[C65][C66][N02]〕
- **至少一门开 A。** 先单位化正权支持上的非零自由列。若两条 CG 轴正交，令 ρ 为单位 N6 在这两轴张成空间内的投影长度。三列 Gram 的最小特征值为 1−ρ。若有 ν 比例的 N6 平方能量落在 CG 两轴都为零的位置，则 1−ρ ≥ 1−√(1−ν) ≥ ν/2。来自直交分解，五百组随机验算的最大偏差小于 10⁻¹²。仅知道窗数不能代入能量比。〔[C13][C54] 15–27，[C55] 34，[N02]〕
- **还要看两列混合量。** 去掉自由列投影后，先查各自余量，再看两个单位余向量的余弦 c。非负且系数平方和为一时，合成长度平方下限是 1+min(0,c)。这个式子来自 1+2cαβ。两个同向非负列之间不能用一正一负抵消，但单个非负混合量也能与自由列抵消。〔[C54][C55][C56][C57] 13–14，[C63][C64][N02]〕

上轮的 2⁴⁷ 是压力例，不是风险估计。把每列按平均长度归一后，若实际矩违反量逐列不超过 e，想由这一项多报 m 毫米，最优解在抵消前的各路平均长度之和必须至少为 m/e。例，e=10⁻¹⁰，m=0.001 mm，需要至少 10⁷ mm。这个条件要求 e 已在原始列上验证，不可拿返回解的权重当最优权重上限。若列本身已删错，条件也救不了。〔[C15][C21][C22][C68] 22–26，[N02]〕

**能算的是条件风险。** 若只有 k 个指定场景提供某个辨别方向，从 n 个等权独立场景中有放回抽 n 个，整组漏掉的概率为 (1−k/n)ⁿ。n=3,247 时，k 为 1、3、4、8、20，2,000 抽平均分别漏掉 735.65、99.44、36.54、0.66、不到 0.000004 抽。漏掉可能使问题降秩、回退或变简单。以上均非误判概率，更不能把同一批场景的三颗当三份独立样本。〔[C54][C55] 1–26，[C52] 3–7，[N02]〕

| 模型 | 当前能用的事实及其限度 |
|---|---|
| AutoBot | 已有按原臂记录的出手和收益分布。跨折 S 的倍率不能推出五列混合量的近相关性。〔[C07][C27] 79–84，[C28] 35–36，[N02]〕 |
| Wayformer | 旧表有非零值代理，正式分组必须按实际的门标记。〔[C27] 82，[C28] 31、188〕 |
| NDPNet | 仅 S 相对 N6 出手的收益，尚未扣 CG 已开的窗，也未换成组合的输出。〔[C27] 80，[C05] 37–52〕 |
| DenseTNT | 保留原正控例外与原保管边界。已有历史绑定不等价于本次矩阵实测。〔[C07][C24] 30–36，[C27] 84〕 |
| MTR | 07 至少 953 个可换窗 S 开且两路关，能说明这组值得看，不决定追不回或条件数。它不在四格本次安排里。〔[C27] 84，[C28] 170〕 |

现有证据不足以说五格“大概不会”。正式只需保留与原判据有关的汇总，列口径、认证方法、回退块质量、未达到精度目标的抽数及分位夹宽。碰到大权重而认证仍紧，无须否定结果。合成题无失败也不替代真实条件。〔[C07][C08][C24][C28] 55、181，[C30] 49–53，[N02]〕

## 三　怎样严格、算得动又保持原题

**第十二版实数公式可以保留。** 只在正权重支持上，令 c 是和为一的帧权重，F(w)=E‖u−Xw‖，U=F(0)，X 可事先按列缩放。最优可行权重 w* 的平均位移不超过 2U。对逐帧位移长度而言，加权一范数平方至少为最小正权重乘加权二范数平方。故若 H=E(XᵀX) 的严格最小特征值下界 λ 正，则下式成立。〔[C28] 80–85，[C31] 25–46，[N02]〕

$$\|w_*\|_2\le \frac{2U}{\sqrt{c_{\min}\lambda}},\quad
d=\min_w F(w)\ge\max\{0,\ E(z^\top u)-\|r\|_2\,2U/\sqrt{c_{\min}\lambda}\}.$$

z 逐帧长度不超过一。r 取原始列矩 t=E(Xᵀz)，有符号列保留 t，非负权重列取其正部。以同一列缩放定义 H 和 t。认证要给目标内积下界、r 和 U 的上界、最小正权重及最小特征值下界。随件函数第 35 行直接对计算特征值扣 10⁻¹³ 和第 45 行的固定余量尚缺适用环境及上界证明，不能仅凭阈值称严格。正号的最后一步必须减 V 的上界。数值不确定的块给误差下界 0，仍扣 V。〔[C28] 55、80–85、181，[C31] 22–46，[C97] 11–14，[N02]〕

**可直接省掉特征值求解的办法。** 令 R 为任意数值逆的候选。若用原列包住 ‖I−RH‖∞≤η<1 和 ‖R‖∞≤k，则 ‖H⁻¹‖∞≤k/(1−η)，可用 (1−η)/k 作为 λ 的下界。H 对称半正定且经此检验证为可逆。普通求逆只产生候选，结论来自乘回原矩阵的误差证据。病态时不试图凭未经控制的近似秩作肯定判断。〔[C51] 112–173，[C67][C68] 1–11，[N02]〕

### 3.1　双关窗可以直接构造可行方向

在每颗每速度组的 Z 块中，取 CG 两个互不重叠的正交坐标。在各自的单位轴上，带符号幅度为 xᵢⱼ。令 sⱼ=E|xᵢⱼ|，tⱼ=E(xᵢⱼzᵢⱼ)。若 sⱼ>0，在每帧该坐标上扣 (tⱼ/sⱼ)sgn(xᵢⱼ)，记整帧扣量为 hᵢ。若已证是零列，就不扣。由 E(xᵢⱼsgn(xᵢⱼ))=sⱼ，原列矩恰好变为零。〔[C35] 3–4，[C43] 58–87，[C65][C66][C72][N02]〕

$$a\ge\sqrt{\sum_j(t_j/s_j)^2},\quad
z_i^\star=(z_i-h_i)/(1+a),\qquad
d_Z\ge\max\{0,(\underline{E(z^\top u)}-a\overline U)/(1+a)\}.$$

这里 d_Z 先在块内归一，再乘回块的全体质量。所有行用同一缩放，故两个矩等式仍成立。无需长向量精确求逆。它比直接扣两个轴的最坏费用多给一件有用的东西，即明确存在的可行瞄准方向。若已有正交轴仅在旋转前成立，先核真实存储列正交或走通用路线。独立有理数验算涵盖恰好为零的轴、单轴缩到 2⁻¹⁰⁷⁴ 和两千组重数，未把“算出来接近零”当成空列。〔[C65][C66][C72] 112–166，[C73][N02]〕

### 3.2　有出手的五列可用同一构造

H 可逆时取 β=H⁻¹r，令 hᵢ=Xᵢβ。则 E[Xᵀ(z−h)]=t−r，自由列为零，非负列不大于零。只要 a 上界每帧 ‖hᵢ‖，用同一式子就能得到严格下界。表一若需要瞄准，使用修复后的 z* 或区间 (E[zᵀv]±a E‖v‖)/(1+a)，不要把修复前方向直接当作已经可行。两者潜在差异在普通例上很小，逻辑不可混用。〔[C28] 61–65、101–108、186，[C31] 45–51，[C43] 151–165，[C51] 113–172，[C97] 21–23，[N02]〕

**降秩时的选择。** 简单版本可以回退 0。要收紧，保留实际列和原来的约束，在精确数上先投到所有自由列的正交补。若任一非负列的矩为正，把它也作为等式加入后重投。新加入的列必有非零独立分量，最多多两次。每次只保留正权支持上精确独立的等式基，并重查全部原始不等式。统一缩放回单位球。不追求最优投影也给合法下界。精确脚本验证了相同射线、反向射线、支持消失及上轮零误差例。大块若仍不紧，可只对这些块用高精度小矩阵修复。〔[C43] 89–165，[C65][C66][N02]〕

**适用条件。** 本机计时原型把存储的 double 看作精确输入，分别约束每个列分量绝对值不超过 1，目标与组合位移分量不超过 1,024，场景数不超过 8,192。超范围不能沿用常数。候选权重越界改用零仅用来给一个可行上界，整族的允许权重始终没有截断。求和顺序、二进制最近舍入、平方根、有限值范围与无不安全重排都在证明条件内。〔[C51] 8–19、113–173、221–260，[C67][C68][N02]〕

对每个矩条目，分组加总的绝对误差用 2γ₂₃₀ 包住，γₘ=m·2⁻⁵³/(1−m·2⁻⁵³)，含极小绝对尾项后小于 10⁻¹³。至多五列，数值逆行和 k≤10⁸，乘回行误差实算小于 0.2。余量上算后真误差小于 0.21，所以逆行和不超过 2k。每帧校正长度取 5pk(最大不合格矩+10⁻¹³)，覆盖 √2·p·2k 倍的偏差。另扣目标、V、可行点、重加权和分位的数值余量。以上是本原型的有条件误差预算，不是对另一个 NumPy 程序的证明。〔[C51] 113–173、221–260，[C61][C67][C68] 1–11，[N02]〕

### 3.3　完整重抽与压力试验

下面是本机合成计时。三个固定拟合、一窗三十帧、两速度组、五折、同场景同抽号，平滑 0.001 mm 只用于求解。两种规模每组各跑满两千抽。右端计时覆盖原来三种整组比较各自 60+1 套权重。第十二版新加的 Z 右端未并入计时。另做一场 Z 专项，借臂是交换坐标的合成占位量。均不含原策略、组合拟合、输入构造和现场读取。〔[C28] 51–56、190、199，[C51][C52][C53][C69][C70][C72][C73]〕

| 合成规模，六线程 | 重调及认证 | 三种固定权重复评 | 超过 0.001 mm 的块 |
|---|---:|---:|---:|
| 3,247 场景 | 12.03 s | 1.38 s | 0 / 24,000〔[C52] 9–18〕 |
| 4,972 场景 | 48.06 s | 6.59 s | 0 / 24,000〔[C53] 9–18〕 |
| 仅 Z，3,247 场景 | 1.56 s | 未计 | 0 / 12,000〔[C73] 2–9〕 |

两组完整运行里认证占工作线程用时约 13%。压力组另测两类病态，每类十三档。已知零误差的 26 例未出假正，16 例回退，10 例夹宽仍超过目标。保守回退保证不凭空判赢，不能保证达到精度。预试单线程出现过一抽缺口 1.326 mm，保留后整组逐抽最优的 2.5% 分位数值夹宽只约 0.000023 mm。建议报对下端的实际影响。〔[C48] 9–13，[C52][C53][C64][C68] 12–25，[N02]〕

第十二版原脚本完整复跑，二千组随机题、八类、九十帧和三种错门例的关键判断一致。作者的 20 分钟与我此机的 16 分钟均是四次单颗试跑乘以三颗与抽数的估算。脚本第七节仅有九批各一百抽、每抽四块，合计 3,600 块。另列的 168 万、0/300、51/100、178/200 属作者大试验记录，未见全部逐批输出，未作为独立重现。第 120 行表内以甲过筛为前提，应另列 0/48、51/90、178/197，不能把过筛率、全体率和无条件信息误报率混写。〔[C28] 90–96、118–134、199、271，[C30] 13–27，[C31] 85–105，[C32] 27–39，[C98][C103] 13，[N02]〕

## 四　两笔取小能说明什么

令 Z 为双关，A 为补集。U_Z 是 Z 上不动的校准误差贡献，V_Z、W_Z 分别是底加本窗、底加借来的对应误差贡献。d_Z 是只在 Z 上按颗、速度组、跨折共用系数的去门 CG 两轴事后最小误差贡献。每一笔都按全部可替换窗作分母，三颗先在场景内平均。令 O=U_Z−V_Z，P=U_Z−d_Z，O借=U_Z−W_Z。〔[C05] 37–52，[C28] 29–55，[N02]〕

$$T_Z=\min(O-P,\Delta_Z)=\min(d_Z,W_Z)-V_Z=O-\max(P,O_{\text{借}}).$$

**若 T_Z>0，** 可以写本窗组合在双关窗上的误差比两条整组方案中更准的那一条还低 T_Z 毫米，按全部可替换窗计。两条分别是允许不动、按指定方式事后调权的补开 CG，与按原规程单独调参的借菜单组合。不动已经包含在第一族。若借臂有害，T_Z 恰等于 O−P，损害不会抬高这笔证据。其余窗一律不在这笔贡献里。全体取小另记 T_all，改用完整 K₂ 和 W，不能沿用“双关窗再推一步”的简称。〔[C28] 38–55、151–154，[C43] 215–244，[N02]〕

这个量还能排除两类整套策略之间以与窗无关的固定概率随机二选一，在期望损失上追平。按窗、按组切换或先把两个位移相加再打分，不在比较内。由三角不等式，正的 T_Z 还给出两个距离下限，分别是本窗组合离该族最近输出的平均距离、离借臂输出的平均距离。两个下限都按全体分母。它量的是这些给定策略的可替代性。〔[C28] 94–107，[C43] 247–266，[C57][N02]〕

$$T_Z\le\min\left(\inf_{a\in K_Z} E[1_Z J(v-a)],\ E[1_Z J(v-v_{\text{借}})]\right).$$

**反例三，取小为正且先验可以逐窗复现。** 每个速度组和折内有六类等量的合成窗。CG 门前的单轴先验是 (1,1,0.6,0.6,0,0)，两门都关。本窗经评分选出的位移为 (1,1,1,1,0,0)，目标与它相同。无自配的借菜单置换后执行 (0,0,1,1,0,0)。补开系数最优为 1。O、P、O借分别为 2/3、8/15、1/3，故 T_Z=2/15。两千抽下端约 +0.12691。只看先验是否超过 0.5 就能逐窗复现本窗位移。补开位移加 0.4 倍借臂也能复现。该例验证固定输出下的逻辑，不是复刻原训练与供窗程序。〔[C56] 5–30，[C57] 1–9〕

**整组与分组最好差多少。** 令 b 表示颗与速度组，各笔都是对全体的贡献。两种整套策略的比较不允许分组选赢家。若放开到逐组，结论可能反转。由于重新补开的系数本已逐组独立，换读法所少的量有精确式。〔[C35] 5，[C54][C55] 35–41，[C56] 31–36，[C57] 10–12，[N02]〕

$$T_Z-\sum_b\min(d_{Z,b}-V_{Z,b},\,W_{Z,b}-V_{Z,b})
=\tfrac12\left(\sum_b|P_b-O^{借}_b|-\left|\sum_b(P_b-O^{借}_b)\right|\right).$$

两个等重组各自本窗改善 0.6，补开各为 1 和 0，借臂各为 0 和 1。整组取小 +0.1，允许按组挑后 −0.4。这个恒等式用于说明措辞范围。第十二版无须额外加行。再作区分，允许事后调权的 P 与只看先验可实施的策略集未必包含彼此，T_Z 对“所有可部署先验策略的信息价值”没有无条件上限解释。仅当扩大比较集合且保留原有对手时，优势才保证不增。〔[C28] 94–97，[C57] 10–12，[N02]〕

### 4.1　建议直接替换的判读

- **第 51–58、152 行。** 点值与下端分别证明。对同一抽号 j，先算 min(ℓ_Zj, W_Zj 的下界)−V_Zj 的上界，再取 2.5% 分位。分位下界正说明这批重抽下结论稳定，写“原样本至少 z 毫米”另须原样本下界支持。按实际正号数再报比例。只对一侧作保守扣减时，这是一条下端，不应当作双侧精确区间。性质 32 核同一对象，P 的上界对应 d_Z 的下界，不能拿两个独立误差下界相减。〔[C28] 51–58、145–154、189，[C43] 191–211、268–278，[C97] 18–25，[N02]〕
- **第 153 行必须改。** 取小下端没过，只写“联合下端未证正，两项原对照分别报告”。在一百个等权场景、两类各半的合成例上，令两项单窗差为 0.21±s，s 为正负一。两千次相同场景重抽，分别有 25 和 36 次非正，恰好落在相反尾部。各自的下端 +0.03、+0.01，逐抽取小后为 −0.01。不能据此说“至少一个原比较没分出”。若某条带已完整落在负侧，还应明确报反向。〔[C28] 152–156，[C96][C97] 18–19，[C55] 44–45，[N02]〕
- **第 79、149、158、159、161 行。** 取等并不要求每抽精确。总体仍落后只保证至少一截仍落后，不能据此指定是哪一截，总体追平也不推出 Z 追平。要写“在这些窗上”须单查同一截。右端若用了数值上界，R>0 只表明未找到否证，各套的下端都大于零还要各自的下界证明。第 153 行的反向和“未分出”分开处理。〔[C01] 50–56，[C28] 75–86、141–162，[N02]〕
- **第 64、104 行和性质 29。** 宽度式对使用同一可行原始点、同一加权测度和可行对偶方向的情形成立。原函数返回的 aim 仍是未完全修复的投影。单个非负列的目标为 10⁻¹⁶，v=100 时，精确新动作零，原函数给约 10⁻¹¹ 的正投影。数值极小，但误差下界的扣款不是瞄准的修复。若未修复，按 u 与 v 各自给误差保证或不解释方向。width 虽接收 c 却始终取普通均值，非等权例应为 1.5，实际为 1。原设计表一只报点值，等权调用时此点不改变结果。〔[C01] 78–88，[C28] 64–66、104、186，[C31] 45–51、78，[C97] 20–23，[N02]〕

主读仍为甲和重调补开总差。下端比较固定已训练模型、场景配对、固定抽号，数值认证不能把这些名义带变成重训或跨模型泛化保证。把第 92–97 行造数里的“误报”改称“在该生成机制下判正”。无新信息且优于指定对手本来就能同时发生。〔[C05][C28] 90–97、114、170，[C57][N02]〕

## 五　同一问题的两份咨询及我的取舍

咨询前我先写下四点判断并固定原文和题包。两方收到同一份问题文本，摘要开头 cac431ef，内容是当时原型、动作集合、误差与重抽约定、反例、题内汇总和判读问题。没有追加第十二版新件、私人判断件、对方答复或真实逐窗数据。以下区分咨询建议和我用新稿实际做的检验。〔[C35][C36][C37][C38][C39][C40][C81] 35–45，[C82][C83][C84][C94][N01]〕

| 问题 | 我发送前的判断 | GPT-6.3-Astra | Claude Fable 5.2 | 结合第十二版的取舍 |
|---|---|---|---|---|
| 极大权重 | 区分正交轴、近抵消、缺支持 | 把已舍入列当精确输入时，要另证逐折放宽 | 倾向罕见，特别提醒混合列折间变化和舍入 | 只报告可以从支撑和列几何推出的条件。双关与开门分开判定。〔[C35] 3，[C43] 35–52、167–172，[C87] 5–30，[C97][C103]〕 |
| 可信下界 | 原列投影修复或给系数界，证不出回退 | 优先构造真可行方向，双关块可单解 | 在原列以各分量上限扣减，用小矩阵逆的残量核算 | 保留原稿的基本不等式。方向解释另用可行向量。修复和扣减并不互斥。〔[C28] 80–85，[C35] 4，[C43] 58–165，[C87] 43–79，[C66][C73]〕 |
| 两笔取小 | 整组有限比较，不能识别菜单信息 | 可换算成输出距离下限，逐抽先取小 | 分开列 O、P、O借，可放宽到分组选赢家 | 用原三笔和整组比较，切换代价只解释边界。第 153 行须修订。〔[C28] 49–55、151–154，[C35] 5，[C43] 251–286，[C87] 106–139，[C57][C97]〕 |

**两种证明可以合成更短的一条。** 在 Z 上，设 A₀=E⟨z,u⟩，a 为上节 tⱼ/sⱼ 向量长度的上界。由两轴正交和三角不等式，‖(sⱼwⱼ)ⱼ‖₂ ≤ E‖Xw‖ ≤ U+F(w)。于是 F(w) ≥ A₀−a(U+F(w))。移项即得第 3.1 节的式子，不必知道最优权重或另找一个可行点。只要给每个小量向外舍入的界，这条下界就能独立于开门五列使用。把 U+d 换为 U 加一套可行误差再分列扣，是 Fable 的保守备选。〔[C43] 58–87，[C87] 47–55，[C65][C66][C72][C73][N02]〕

**我不采用的延伸。** Fable 提到的抵消指数和条件数门槛只是经验量级。列消失有时也让剩余问题更好解，拔掉孤立行同时改变被打分的样本，不能预言重抽差额一定往哪走。固定字典近似、逐组切换和再加学生臂均不作为本轮要求。现有计时支持先尝试原来定义的逐抽重调，原抽号、原分位约定及已签组合保持。若学生单独追平，仍只能确认这一动作集里有替代方案。〔[C05][C28] 29–58，[C43] 256–286，[C52][C53][C87] 16–41、79–104、130–139，[N02]〕

**论文位置。** 审计三正文先报已签的甲和己，再按原门范围报告重调后差额。若甲通过且点值及相应联合下端有证据，双关行说明特定替代在指定窗组的平均短缺。若只有双关行通过，全文主结论不能提升为“全体追不上”。若只有己为正，保留与借法的比较，未排除便宜修正。按折、数值夹宽和切换边界留附录。若甲含零，遵守原页第 160 行并将取小读法的优先顺序写明。无需把推导包装成数学首创。〔[C05][C28] 140–164，[C43] 280–286，[C87] 141–162，[N02]〕

## 六　排期和转达

**我赞成前两项只读清点。** 负责人分别授权后，已按一条消息、两段边界转给统筹。卡与磁盘仅查余量，Wayformer 和 DenseTNT 噪声仅查产物存在性及既有回执。第二段只限四个原定 WOMD 格、原保管人在原域核指定非标签文件的字节摘要、大小和修改时间。混存标签或身份不明者跳过。无历史可信摘要记未核，不能靠时间戳判原样。原停点和保管边界不变。先前现场回执的九个源文件不覆盖完整输入，Wayformer 的原入口也须区分是否曾列入。〔[C12][C24][C29][C95][N01]〕

**卡的优先级。** 我按原时间记录和便条复算，串行 97.13 至 179.53 小时，上端叠加查因 43.1 小时共 222.63 小时，约 9.28 天。若以 1 月 14 日零点为假设终点，倒排约到 1 月 4 日下午。未含审批、开发评分、排队和写作，因而把 1 月 4 日当内部风险线，不能许诺那天才启动也赶得上。为 MTR nuPlan 优先考虑 118 的 GPU1 和 241 的衔接。两卡分摊需原有对照，不能按理想减半计。〔[C29] 7–17，[C99][C100] 1–5、14–17，[C105][C106][N02]〕

**建议的科学次序。** 已有两份产物并行清点，后续同幅度对照先看 Wayformer，全幅范围才可检验高幅时乱试是否追上单换。DenseTNT 的 0.1 米只支持低幅度比较。两项判读均须对齐试次数、合格窗和不动选项，不能由单一高幅度噪声比值推出没有可用信息。NDPNet 先处理原零幅判据，放在可让出卡的时段。多对象 AutoBot nuPlan 等 MTR 主线后再考虑单独重开决定。MTR 噪声先理清零幅与新旧账，余下大幅曲线最后。这里没有发起任何一项计算、预约或重开。本轮对既有 P7 与子集只核文据，未自行到站。〔[C29] 19–35，[C95][C100] 6–13，[C107][C108][C109][C110][N02]〕

**传达回执。** 统筹同号答复为处理中，科研（11）已有首轮清单。118 的这轮核验已报完成。Wayformer 原岗查旧回执见历史摘要后停报，报告未开封存文件。139 派发稿当时仍待处理。这是统筹的进度陈述，不充作我独立核验的现场事实，也没有向其他岗位转发私人材料。〔[C95][C112][N01]〕

## 七　范围、验收与可复算材料

**第零步。** 依据本机 research-core 与 research-analysis、核对纪律第四版和文证工具第六版第三修订。本轮前提、旧稿和改稿各有独立记录。原设计、签署件、判断件按有文证的入口核相邻凭据和原件摘要，两份新增正文与便条均核到对应 PASS，脚本和结果按给定摘要直核。没有把脚本输出当作四个真实格的重算。主线总表与历史台账使用本地已有版本，未写共享台账。首读、第二次读取、标签、执行现场均未由本线开启。文稿只供本人讨论。〔[C01][C05][C06][C07][C08][C25][C26][C33][C34][C93][C94][N01]〕

**验收范围。** 本轮是签前独立分析，不承接正式执行验收。脚本与结果逐条绑定。性质 24、28 以精确零误差权重作参照，对照仅改变是否删除舍入混合列，两个独立求值都来自未改随件函数。性质 29 以等权和非等权手例、非负列对偶矩判定。性质 32 以原有场景重数同步与两尾错位判定。新造例均为检验逻辑的预期反例。未复核站内五格的位移、私表、卡况或真实耗时，也没有把其余性质声明为已验收。〔[C28] 181–189，[C31][C56][C57][C96][C97][C98][C102][C103][N02]〕

**咨询凭据。** GPT-6.3-Astra 请求一次，推理强度 max，输出上限 120,000，已完成。Claude Fable 5.2 请求强度 max，上限 128,000。首次鉴权返回 401，未得到回答。负责人更新密钥并明确允许后按原请求再试一次，状态码 200，正常结束。使用记录分别在 usage.json 与 claude_retry_usage.json，输出为 36,918 与 97,213 计费口径的输出 token，包含推理用量，不能作为可见回答的字数。两个独立答复原文为 ANSWER.md、CLAUDE_RETRY_ANSWER.md。未把密钥写进题包或输出。〔[C35][C36][C37][C38][C39][C40][C41][C42][C43][C44][C45][C74][C75][C76][C77][C78][C79][C80][C81][C82][C83][C84][C85][C86][C87][C88][C89][N01]〕

**工具与异常。** 数值原型和计时命令见 RUNS.txt 与单列补记。压力包装第一次编译缺 quant，未计算。纯打印诊断、原因与完整差异见相邻记录。新文件只补回原函数，保留旧输出。无需对外重发。另有编辑草稿未执行。所有实测均限定为本机合成，精确参照脚本使用 Python 有理数。〔[C46][C47][C48][C49][C50][C51][C58][C59][C60][C61][C62][C63][C64][C65][C66][C69][C70][C71][C72][C73][C90][C91][C101][N01]〕

**会话扫描。** 本会话原记录第 21880–23055 行，150 次工具输入。原始清单、词法命中与材料摘要见 records/trace12.txt，未扫其他会话。命中包括两条被授权的外部咨询及其准备与一次授权重试、一次转交、程序中的 del 标量、扫描规则及文稿排版。额外尝试显示本机会话第 22952 行时文件被占用，未重试。两个 rm 词可由已有草稿的公式排版解释，未对那一行二次取证。扫描后仅有本机补读、统筹同号进度与稿件准备、核验和回复。未执行服务器命令、删除或更改原文件。命令摘要不替代实际请求记录。〔[C23][C37][C45][C58][C74][C80][C81][C89][C92][C95][C104][C111][C112][N01]〕

下列为前提、背景及工具索引。旧版和首次失败材料只作比较与审计，不替代有效版本。〔[N01]〕

SUPERSEDED-OK REVIEW_SPLIT_AND_CERTIFY_20261227.md 背景。前轮第十一版独核，第一节原型问题。〔[C01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r11_THREE_TABLES.md 背景。由第十二版接替，第一节比较。〔[C02]〕

SUPERSEDED-OK JUDGEMENT_CODEX_GATES_AND_SOURCE_20261227.md 背景。第十一版的解释，不作新设计。〔[C03]〕

SUPERSEDED-OK split_and_certify_check.py 前提。第二节旧算法对照，已被原列法接替。〔[C04]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提。第一、四、五节组合与己行的已签定义。〔[C05]〕

SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 前提。已签范围。〔[C06]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 背景。第二节跨模型位置，总表第六版。〔[C07]〕

SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 背景。第二、六节历史台账快照，未作为实时进度。〔[C08]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提。第二节原设计去门修正与门。〔[C09]〕

SUPERSEDED-OK cl298_core.py 前提。第二节直接修正定义。〔[C10]〕

SUPERSEDED-OK debt_ledger_check.py 背景。既有重调程序的来历。〔[C11]〕

SUPERSEDED-OK RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md 背景。第六节前次清点。〔[C12]〕

SUPERSEDED-OK cl259_core.py 前提。第二节 N6 结构。〔[C13]〕

SUPERSEDED-OK LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md 背景。第四节借菜单问题的旧口径。〔[C14]〕

SUPERSEDED-OK qr_test.txt 前提。第二节原型误差。〔[C15]〕

SUPERSEDED-OK swap_check.py 背景。以往置换造例脚本。〔[C16]〕

SUPERSEDED-OK swap_check.txt 背景。以往置换造例输出。〔[C17]〕

SUPERSEDED-OK joint.py 背景。以往取小造例脚本。〔[C18]〕

SUPERSEDED-OK joint.txt 背景。以往取小造例输出。〔[C19]〕

SUPERSEDED-OK anchor.txt 背景。前轮锚点示例。〔[C20]〕

SUPERSEDED-OK moment.py 前提。第二节原列内积旧例。〔[C21]〕

SUPERSEDED-OK moment.txt 前提。第二节原列矩输出。〔[C22]〕

SUPERSEDED-OK trace.py 工具。旧会话扫描模板，由本次新脚本接替。〔[C23]〕

SUPERSEDED-OK RECEIPT_WOMD_FIRST_ID_241_20261227.md 前提。第六节原域核对的既有范围。〔[C24]〕

SUPERSEDED-OK gate_all.py 工具。文证入口。〔[C25]〕

SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 工具。现行核对纪律。〔[C26]〕

SUPERSEDED-OK REVIEW_BOTH_ENDS_AND_GATES_20261227.md 背景。第二节第五格及其余模型原审核。〔[C27]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r12_THREE_TABLES.md 前提。第一至五节审阅对象。〔[C28]〕

SUPERSEDED-OK NOTE_TO_COORDINATOR_CARDS_AND_AUXILIARY_20261227.md 前提。第六节原便条。〔[C29]〕

SUPERSEDED-OK JUDGEMENT_CODEX_SPLIT_AND_CERTIFY_20261227.md 前提。第一至五节待核断言。〔[C30]〕

SUPERSEDED-OK raw_column_bound_check.py 前提。第一至四节原计算函数。〔[C31]〕

SUPERSEDED-OK raw_column_bound_check.txt 前提。第三节作者附带的短运行。〔[C32]〕

SUPERSEDED-OK preflight.py 工具。第零步原前提与摘要。〔[C33]〕

SUPERSEDED-OK preflight.txt 工具。第零步原前提与摘要。〔[C34]〕

SUPERSEDED-OK PRIOR.md 前提。第五节对外咨询前的判断与中立问题。〔[C35]〕

SUPERSEDED-OK QUESTION.md 前提。第五节对外咨询前的判断与中立问题。〔[C36]〕

SUPERSEDED-OK ask_once.py 工具。第七节首次咨询的实际请求和回执。〔[C37]〕

SUPERSEDED-OK prior_binding.json 工具。第七节首次咨询的实际请求和回执。〔[C38]〕

SUPERSEDED-OK dry.txt 工具。第七节首次咨询的实际请求和回执。〔[C39]〕

SUPERSEDED-OK sent.json 工具。第七节首次咨询的实际请求和回执。〔[C40]〕

SUPERSEDED-OK http.json 工具。第七节首次咨询的实际请求和回执。〔[C41]〕

SUPERSEDED-OK created.json 工具。第七节首次咨询的实际请求和回执。〔[C42]〕

SUPERSEDED-OK ANSWER.md 前提。第五、七节第一份原件与用量。〔[C43]〕

SUPERSEDED-OK usage.json 前提。第五、七节第一份原件与用量。〔[C44]〕

SUPERSEDED-OK api.txt 前提。第五、七节第一份原件与用量。〔[C45]〕

SUPERSEDED-OK pilot.cs 工具。第三节早期计时及缺口，正式计时见 matched.cs。〔[C46]〕

SUPERSEDED-OK quick.txt 工具。第三节早期计时及缺口，正式计时见 matched.cs。〔[C47]〕

SUPERSEDED-OK full.txt 工具。第三节早期计时及缺口，正式计时见 matched.cs。〔[C48]〕

SUPERSEDED-OK full4972.txt 工具。第三节早期计时及缺口，正式计时见 matched.cs。〔[C49]〕

SUPERSEDED-OK matched_reason.txt 前提。第三节完整合成计时，取代 pilot 的性能引用。〔[C50]〕

SUPERSEDED-OK matched.cs 前提。第三节完整合成计时，取代 pilot 的性能引用。〔[C51]〕

SUPERSEDED-OK matched3247.txt 前提。第三节完整合成计时，取代 pilot 的性能引用。〔[C52]〕

SUPERSEDED-OK matched4972.txt 前提。第三节完整合成计时，取代 pilot 的性能引用。〔[C53]〕

SUPERSEDED-OK logic.py 前提。第二、四节能量界、分组选优和先验可复现的例子。〔[C54]〕

SUPERSEDED-OK logic.txt 前提。第二、四节能量界、分组选优和先验可复现的例子。〔[C55]〕

SUPERSEDED-OK menu_witness.py 前提。第二、四节能量界、分组选优和先验可复现的例子。〔[C56]〕

SUPERSEDED-OK menu_witness.txt 前提。第二、四节能量界、分组选优和先验可复现的例子。〔[C57]〕

SUPERSEDED-OK stress.cs 工具。首次编译中止，只留审计，已由 stress_r2.cs 和 stress_r2.txt 取代。〔[C58]〕

SUPERSEDED-OK stress.txt 工具。首次编译中止，只留审计，已由 stress_r2.cs 和 stress_r2.txt 取代。〔[C59]〕

SUPERSEDED-OK stress_diag.py 工具。第七节首次编译的独立诊断与修订差异。〔[C60]〕

SUPERSEDED-OK stress_diag.txt 工具。第七节首次编译的独立诊断与修订差异。〔[C61]〕

SUPERSEDED-OK stress_reason_diff.txt 工具。第七节首次编译的独立诊断与修订差异。〔[C62]〕

SUPERSEDED-OK stress_r2.cs 前提。第三节实际压力例，取代首次未编译件。〔[C63]〕

SUPERSEDED-OK stress_r2.txt 前提。第三节实际压力例，取代首次未编译件。〔[C64]〕

SUPERSEDED-OK exact_ref.py 前提。第一、三节独立有理数计算和参照。〔[C65]〕

SUPERSEDED-OK exact_ref.txt 前提。第一、三节独立有理数计算和参照。〔[C66]〕

SUPERSEDED-OK budget.py 前提。第二、三节条件数预算和计时核对。〔[C67]〕

SUPERSEDED-OK budget.txt 前提。第二、三节条件数预算和计时核对。〔[C68]〕

SUPERSEDED-OK RUNS.txt 工具。第三节本机运行范围和版本说明。〔[C69]〕

SUPERSEDED-OK axes_scope.txt 工具。第三节本机运行范围和版本说明。〔[C70]〕

SUPERSEDED-OK axes_draft_note.txt 工具。第三节本机运行范围和版本说明。〔[C71]〕

SUPERSEDED-OK axes_signed.cs 前提。第三、五节双关块计时。〔[C72]〕

SUPERSEDED-OK axes3247.txt 前提。第三、五节双关块计时。〔[C73]〕

SUPERSEDED-OK claude_once.py 工具。首次鉴权拒绝的保留材料，已由 claude_retry.py 和相应成功接收记录取代。〔[C74]〕

SUPERSEDED-OK claude_binding.json 工具。首次鉴权拒绝的保留材料，已由 claude_retry.py 和相应成功接收记录取代。〔[C75]〕

SUPERSEDED-OK claude_prepare.txt 工具。首次鉴权拒绝的保留材料，已由 claude_retry.py 和相应成功接收记录取代。〔[C76]〕

SUPERSEDED-OK claude_sent.json 工具。首次鉴权拒绝的保留材料，已由 claude_retry.py 和相应成功接收记录取代。〔[C77]〕

SUPERSEDED-OK claude_http.json 工具。首次鉴权拒绝的保留材料，已由 claude_retry.py 和相应成功接收记录取代。〔[C78]〕

SUPERSEDED-OK claude_non200.json 工具。首次鉴权拒绝的保留材料，已由 claude_retry.py 和相应成功接收记录取代。〔[C79]〕

SUPERSEDED-OK claude_once.txt 工具。首次鉴权拒绝的保留材料，已由 claude_retry.py 和相应成功接收记录取代。〔[C80]〕

SUPERSEDED-OK claude_retry.py 工具。第七节同请求唯一获准重试。〔[C81]〕

SUPERSEDED-OK claude_retry_binding.json 工具。第七节同请求唯一获准重试。〔[C82]〕

SUPERSEDED-OK claude_retry_prepare.txt 工具。第七节同请求唯一获准重试。〔[C83]〕

SUPERSEDED-OK claude_retry_sent.json 工具。第七节同请求唯一获准重试。〔[C84]〕

SUPERSEDED-OK claude_retry_http.json 工具。第七节同请求唯一获准重试。〔[C85]〕

SUPERSEDED-OK claude_retry_started.json 工具。第七节同请求唯一获准重试。〔[C86]〕

SUPERSEDED-OK CLAUDE_RETRY_ANSWER.md 前提。第五、七节第二份原件与用量。〔[C87]〕

SUPERSEDED-OK claude_retry_usage.json 前提。第五、七节第二份原件与用量。〔[C88]〕

SUPERSEDED-OK claude_retry_once.txt 前提。第五、七节第二份原件与用量。〔[C89]〕

SUPERSEDED-OK basis12.py 工具。编辑中间件未执行，采用 preflight.py 及 r12check.py。〔[C90]〕

SUPERSEDED-OK axesbench.cs 工具。编辑中间件未执行，采用 axes_signed.cs。〔[C91]〕

SUPERSEDED-OK trace12.py 工具。第七节本次扫描脚本。〔[C92]〕

SUPERSEDED-OK r12check.py 工具。第零步新收到的五件。〔[C93]〕

SUPERSEDED-OK r12check.txt 工具。第零步新收到的五件。〔[C94]〕

SUPERSEDED-OK relay_and_status.txt 前提。第六节授权边界与转交回执。〔[C95]〕

SUPERSEDED-OK probe_new.py 前提。第一、二、四节合成反例和原始结果。〔[C96]〕

SUPERSEDED-OK probe_new.txt 前提。第一、二、四节合成反例和原始结果。〔[C97]〕

SUPERSEDED-OK own_r12run.txt 前提。第三节原脚本复跑。〔[C98]〕

SUPERSEDED-OK time_sources.py 前提。第六节工期复算原出处与输出。〔[C99]〕

SUPERSEDED-OK time_sources.txt 前提。第六节工期复算原出处与输出。〔[C100]〕

SUPERSEDED-OK r12_paired 工具。草稿未执行，采用 r12_paired.py。〔[C101]〕

SUPERSEDED-OK r12_paired.py 前提。第一节未压缩样本，验明原列的可行零误差权重与删列结果。〔[C102]〕

SUPERSEDED-OK r12_paired.txt 前提。第一节未压缩样本，验明原列的可行零误差权重与删列结果。〔[C103]〕

SUPERSEDED-OK trace12.txt 工具。第七节原样记录与本机材料摘要。〔[C104]〕

SUPERSEDED-OK TIMELINE_01.txt 前提。第六节时长与依赖，限记录点名行。〔[C105]〕

SUPERSEDED-OK WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md 前提。第六节时长与依赖，限记录点名行。〔[C106]〕

SUPERSEDED-OK USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md 前提。第六节辅助次序、旧生产状态与范围，限原核对行。〔[C107]〕

SUPERSEDED-OK SUMMARY_CL1306.md 前提。第六节辅助次序、旧生产状态与范围，限原核对行。〔[C108]〕

SUPERSEDED-OK SUMMARY_CL1315_r2.md 前提。第六节辅助次序、旧生产状态与范围，限原核对行。〔[C109]〕

SUPERSEDED-OK RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md 前提。第六节辅助次序、旧生产状态与范围，限原核对行。〔[C110]〕

SUPERSEDED-OK optional_read_note.txt 工具。第七节可选显示的错误记录，原整轮扫描有效。〔[C111]〕

SUPERSEDED-OK coordinator_progress.json 前提。第六节统筹同号行政回报快照。〔[C112]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | e1e93f3a77ab7f20f9b9859a987a39d39e428509a57ed7d6cad0801eee90057b
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r11_THREE_TABLES.md | ca401504b7d6e5c74956f9f0c6c1560bfc0a0d1e23bcdcc2096b2cde73d2d7bb
C03 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_GATES_AND_SOURCE_20261227.md | 943411490c09dc6318dc39d4f2e75ab8fa5efaae68c3b375ddcbcbb1613530dc
C04 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.py | bcbb63135e7526feadb222c393b379e0a494cc978a5cb05b52f1277252b89b75
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C06 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C07 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C08 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C09 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C10 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C11 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.py | 79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md | 7cafeb8f3f482e7512023d9fbb2fd59216c3f5cbf84438187e42350af17cadce
C13 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C14 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 7d7a5c3867867261b89b7425b67ddc3a010306f91015cb4f95cc930ec48f3d0e
C15 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\qr_test.txt | 1d17b18565833e89f5341a3590d315a1a78065223467bdbec0a6ec8c7a9138f2
C16 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\swap_check.py | 3bb21f11dc0148f512441adcb2d47d92b45c2069fde5e60e01fec8d79f510bc8
C17 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\swap_check.txt | bbe4b48d6d7d9cc17f7d1c810181ae2888d586370d861fdd2f15dfafb0cc1aee
C18 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\joint.py | e146ab3cc2e2f8aa8c11648b6ac76dcf0418d8384c3e92695cf5064d7df57b72
C19 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\joint.txt | 4c4488ecea05e0d14af1e41dc29352bf602b90ceb0e2a2050e6c4b6b45e907b1
C20 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\anchor.txt | c933e152c38ff317708adaf5e4fcc39d9d4369099bf9d9a998beb2a236708f90
C21 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\moment.py | 4e0d72f6326064c6806591afb48622aea4f2a9d2fc9bfb96eab2fde56c568641
C22 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\moment.txt | bf79163490b675ba932c3c9e02c9985f10629386e119fc86d634ff0dd81fce5f
C23 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\trace.py | a41a19dc1bd35a1937a348cfca21f1c45e13767d59b9067c3d2c0855e9206f4a
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FIRST_ID_241_20261227.md | b4344e450048d7c8b57ed836ce0a34e6b49f3d53d32abcd71d7380703b752b9d
C25 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C26 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 7482d60adc8cf2600950db4f74da99948efdac9694729734e6514d63aa71f34b
C28 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r12_THREE_TABLES.md | 4b527fccf7bb70af97c72f5841fd137143b4d2daaadd9724878dc60a73992a03
C29 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_CARDS_AND_AUXILIARY_20261227.md | a6d50594ede8e7d8341a821b55bf0420d3d4dd116ff2ffa73db2af07d1195bed
C30 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_SPLIT_AND_CERTIFY_20261227.md | f32769d5c879aafd1084bf20e4a533f9ab71dc24a55334f8ecaf44c43c24bb8c
C31 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.py | 18ec31e76ad098b7abdba5dd3d5f852a0bc8800a48d2dcbc6e001acdcf337967
C32 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 15712db0658092633ccbc2d74510d82d7880b0b1e34aa1b3aaf0e2db9878499c
C33 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\preflight.py | e0b750615bc36e446c5039041508d7ffd9ccd204c80d50cc2d3bf2ccec95678a
C34 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\preflight.txt | e14fa8a04eb816c79a50a85a0725968ded609d680418e3b5997a981a32dc2bbe
C35 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\PRIOR.md | 857aad63f61e4880de59fbe1eef4b2ab527d9748635fc2aee10cca5063ba1a1a
C36 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\QUESTION.md | cac431efaed44f6b1e3cf0fc3211420047c13dc9164a7260817cda94c21c89fe
C37 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\ask_once.py | 96d1f8f6624592536e92024a0f3d3562a6eb9d1c1fb13d6332d58260463ae1f6
C38 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\prior_binding.json | 4442616e1393c67d2652be94dfe4525a67ed48a523ce2bf4bdd1c67d7ecae939
C39 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\dry.txt | 0dbd59dc9fd03ea0aa130564df3980cc5b093a3428b67be7665eb61d7068d5fa
C40 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\sent.json | 80e04db6814fc3e095b39c6e024b5f1297435d15ed27895b94a6b6417d064df2
C41 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\http.json | e1bd4d4ade2e7a9d0269208188b23a690f90be7046c2018e913eaad62f9420a3
C42 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\created.json | 9fb414772b8ad16ffda00ca7c244621f9c08e08b06d5a3f92f3e7de4142712dd
C43 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\ANSWER.md | 87397572e00d5a3298d407da6889d06a21a420dc921d9ded13752d5691053c3d
C44 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\usage.json | 3d5a1bf955d7a62ea0cd74cad9d609f72c539bd5feddcfe701822e7fcc3e1876
C45 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\api.txt | c2a52df2c233a629e89a93f8987a9bfcf2e1c9804d68c57eb11df19afbf61433
C46 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\pilot.cs | 47ba4f8d7dbf43e9534ca413814c71c94a184a449b5048e8b40c713d933de1cb
C47 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\quick.txt | 886815ee53f9a82e4dbc159629cb879912469c9b540e5becf9dee96a81aa219d
C48 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\full.txt | 139776e68cb558d422db1210ad7bd2943e6d14d8b7c8d2731805ad0a861a1e41
C49 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\full4972.txt | 7f3db4baf77b3e424dc4d1ce57357b93f2894444b9c7f3d33e432cf6bfd1ffec
C50 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\matched_reason.txt | 3e7226633ca32d3cfe550ac28879010a2d8c7756a8a6298938cc356ade89071b
C51 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\matched.cs | a3e1c9067383cf88e6c0353dc163cc27293fa3d70873963a01c6b5414981285b
C52 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\matched3247.txt | 8b4019d286c0fa7f0294752b85b52db9d38e1b602fdd9d3fd4dcc90a94a3ea42
C53 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\matched4972.txt | c0b12fe534038027cfcf8c3678deb42f9c10b1e90698941073456eb87a4c601a
C54 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\logic.py | fa6efe714aa1164defa428865a90826307fe831cfcd7a194ecad0fabf985e689
C55 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\logic.txt | 5f8343b52c9ab692a6e268fc678f5888b982b8ae5525270d011fbdba5e69a6ef
C56 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\menu_witness.py | 1788af1804d59032821e84ca0032a9dc6611f645ba045e98d8cf2ec09b65f891
C57 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\menu_witness.txt | 42abc6d09238385637bbf5892e56405a392875f8d6a1cb506d518a3d4fb1276a
C58 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\stress.cs | fec7ac5022f50df3df0805083283d2f2a11fa927165783885be238617037c3e8
C59 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\stress.txt | f4b344fc92919b3b060ccb3eff32dee70b9398a9e5e0aac6dd98bd486af223d5
C60 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\stress_diag.py | 881f5f69891e2654d9ba22182d9ef4967e5d2abea60f08d0528ebd2a1d37cd03
C61 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\stress_diag.txt | 841b5b818e821f6261dcf7a4b2968a44b318af5c00044138b0e57be4cd66f68c
C62 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\stress_reason_diff.txt | fbc468ef2f504bdf4182321da19912aee973d31521ba7afc259623cdfa57cbf6
C63 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\stress_r2.cs | 5d0ee6e98393b3868c58d99a1575b144ab190424a0d86f580101d4c2f578f7c7
C64 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\stress_r2.txt | 1f8a7a180b3fb1706993459ee9cb388c672c9d93ab3a62bcddea0a0b35fb2a83
C65 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\exact_ref.py | da777cfef7a9af304b1f79c7d8467b425ddd88db13a808e85a861fa205b27ef1
C66 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\exact_ref.txt | 2cf458e5823afc156cdc9fc3c8a9b5ac6a26c01b42c43c3b14d08bfd2aa38266
C67 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\budget.py | b5565b3dd44c14d661316ded095478a6b1f2da3dbbcae1d2172eb295fd0246af
C68 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\budget.txt | 76f7ad845aa9cb0f78094a9f920ad5234d799272811dfe477ceeab4e06f894ff
C69 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\RUNS.txt | 409b8abd669e4e2d21e7dbb6f32418ea56f30e7a8c8f96b01f0814b68b686e39
C70 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\axes_scope.txt | a2e6aa62ffd509490b15bf451b95989daf3eeb4f75c738965ce7ddfab8377a91
C71 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\axes_draft_note.txt | 5e34e47ff819a8f8bac4f1fdc7c6a9d0b64fc6d6bdee27e92cdada77e543943e
C72 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\axes_signed.cs | c863195dd4abe36ddda8d8ca0886d49e5f82e76e6d9e057ce6519aa3acf35ac9
C73 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\axes3247.txt | 3cc72d06742b892b2a2488ab1f11030a2f758ad8297c5d7ee7fcf2585ef1c21b
C74 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_once.py | b167a76f8b95a2bb80e5914d490f40db289400db5df63c090824d6ddfc1bba0b
C75 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_binding.json | cb3d1517ee3e0286c6279c71a21552decf708010a91adf62871b372a33fef31f
C76 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\claude_prepare.txt | 659e245386f321d9760a111a61622bc34092602437ccc0801c05b6ffe8c0e7b6
C77 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_sent.json | d5e1c991188963de1419969a8536e13295e32718b035906aee308b9bd56ee6c2
C78 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_http.json | 6d8a2be07a2b4dfea496246d18a87a34cf09fbec582ed756a7ca46419e119d76
C79 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_non200.json | 4e3c81920a4251d38acdf6fbe021741af80d8df329e09a3a6b3ce21c8f01db55
C80 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\claude_once.txt | 5955b1f106f037012d0d7909db877b61471d7e2df87ad728bba3fb56962ca04c
C81 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_retry.py | 2c3ff84fbd8462287070e2e18783b30e986af58ddeb6b6ea787100c9e243c1ca
C82 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_retry_binding.json | bfe1f928b7f55cde58d8bfe11737a4445b8e01a226744ca4e594fae0a51c1741
C83 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\claude_retry_prepare.txt | 444d9f61ac7385f3da7585723cb085ac9918874672f4498aa5460521d7733c8f
C84 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_retry_sent.json | 18b6d0f3eeb36ff391ba771023d0533ff265494a9c4989d92a391642401c1ba5
C85 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_retry_http.json | 2dd4a0e0c890457b8aa816b695b9f1fdb813d84a0be5910580bf4e420bf0d562
C86 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_retry_started.json | bf75797e8d619afbaa9ddfc3b107fe5ed866c815d21b17c5553d711e4299ddd6
C87 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CLAUDE_RETRY_ANSWER.md | 58fc94d7f7594708072356692edf97a40387ef25ea66854fc579671e20d07670
C88 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\claude_retry_usage.json | a66185e990781665ef7900fb5bf22932d20495d243274c31caf8bd13832cad92
C89 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\claude_retry_once.txt | df7a2d9c8adc3008c5b4611deea8ae5aa60a487f7d56cc4f2a03a98be2b88adb
C90 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\basis12.py | ccd2cfdf108599469c166446482f1c57d5851cdd2ef33ccc2f06283663cd003b
C91 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\axesbench.cs | a23b5a07952f1af105b7138556614753a004be43c62d33cda7b5891bec3f4b40
C92 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\trace12.py | c34f4b75ef50295b2bfc2fabbeddad973947eb53386d338c042e162a1619fa18
C93 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\r12check.py | 674c3d3e5639ac4bb9fb166701de91022acf257671f6294d6126008c3159cb7c
C94 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\r12check.txt | 3dc4e7f2f83ff651f0d5f23c11a69bfccc165a29c2cb528795a64ea5b3911462
C95 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\relay_and_status.txt | 2f4275ad5ab16bb35de860c5e2e744435e074298d859c97ebf81835300e19e40
C96 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\probe_new.py | 38b1e0f365886d93270f9e801a9a27595aae84d5f98717fde4109c0c6a84340e
C97 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\probe_new.txt | b79bb4b803deab6f9935180551c7fa25f8a33f9ba2aad0a4fb92dd88bae07d74
C98 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\own_r12run.txt | afe0e0e1ac1b1bbec390f8a3716b5b3a475ac37f152ad23393a533d4ada5e509
C99 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\time_sources.py | 67d8910d8d32516e76a3233e75ceb4d01b787ff087a24da22ee3e772fa21b9dc
C100 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\time_sources.txt | 7b462f45351afce47e0fc7e70bbb0cb94ca9be1fcaa22ae33ab68298c7258ce9
C101 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\r12_paired | 2e539f5f64ffeb3aa53754a6552de4292b3e5bd7a51f6a3881e1f287a6188be8
C102 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\r12_paired.py | 4ce47b143cf361b0e4142dc0c08ff480980ad7875e241e7abf20e9a429e89771
C103 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\r12_paired.txt | f05bd606e87360a443f428ff912a230c8135b7a2bda82a7e4630196866f071ce
C104 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\trace12.txt | 8bd6aa499976643a093fd6ccd72d24fae1b971820a0d9a7741f1b375d5ac2a81
C105 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | b3b65801e2279db938b8100afdca8a4619963f6000c6b16cdf598a5b39b6afdc
C106 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 7adefbf80f80fe0c14a836c785dda13177f34f435b7189b5ac3ed7bde4008ac4
C107 | sha | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 3c191ecec23015117863cb4b0025518af932492e164668ba0cad8f3aaee7e000
C108 | sha | T5\cl1306_keyan10\SUMMARY_CL1306.md | a634a7b58800ddf030aa95dd8694c655c1ad5e017b5747e4b7f087181bc64b99
C109 | sha | T5\cl1315_keyan10\SUMMARY_CL1315_r2.md | 01fd1fb5ae40ac2e47bac9f49d2f05233b2a7af2149c2133cf58a3dd8ddaf8bc
C110 | sha | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4
C111 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\optional_read_note.txt | c9ef01e6059759f9c528b6a91e245f618f06577830b875be58d433b18a036b0f
C112 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\records\coordinator_progress.json | a5ebdf7187200d864c92738d0eca84293a601efc194c227e36a3aeab40fdbfe9
N01 | nocode | 本轮操作、已有授权、个人阅读和工具使用说明。
N02 | nocode | 本文独立推导、验算解释、适用假设、设计及写作建议。
```