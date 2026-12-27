# 让直接修正补到同样的窗以后，换对象还多赚多少

## 补充 03 第十版独立审阅　2026 年 12 月 27 日

Tier 1 - 内部科研意见，限负责人和本线程。本文讨论的签字指科学设计，第二次使用标签另批。〔[C01] 3–5、135，[C02] 3–5，[C08][N01]〕
Action: none

**建议改后签。** 保留甲、三笔记账、两端夹逼、七代表和新动作上限。第 120 行对机制保持保留，第 159 行却在对手追平时归因于多出手，两处不能并用。我上轮停在窗数与位移，确实漏了原门会把这批窗的整笔收益放进追不回项。以下把收益也严格拆开。签过的补充 02 不变。〔[C01] 26–54、120、128、159，[C02] 25、43，[C05] 99–103，[C07][C08][N02]〕

### 1　哪一笔钱真能落在新开的窗上

记 u 为将来位置减校准输出，v 为“底加本窗”实际组合的位移，V 是它的误差。K₁ 为 CG 两轴、N6、底、组合中的直接部分所成的锥，前三列自由、后两列非负。所有平均沿原可换窗、三颗与帧的权重，掩码在逐颗逐窗处作用。用 Z 表示 CG 与 N6 都没有出手。Z 上 K₁ 的每个元素都等于零。〔[C01] 26–35、65、69，[C07] 37–52，[N02]〕

**最小改法是只多汇总一个有符号的数。** 记 J 为一个窗内三十帧的平均欧氏长度，仍除以全部可换窗数。〔[C01] 26、29–35，[C07] 37–52，[N02]〕

$$O_Z=E[1_Z\{J(u)-J(u-v)\}],\qquad R_{\bar Z}=(B_1-V)-O_Z.$$

$$R_{\bar Z}=\min_{x\in K_1}E[1_{\bar Z}\{J(u-x)-J(u-v)\}].$$

证明是把 Z 上与权重无关的常量移出最小号。等价实验是在 Z 上免费给对手组合的原样输出，其他窗仍允许对手一看答案重配。原解照用。若这一差的可靠下界为正，新增覆盖上的净改善不能解释全部优势。若不正，不能归因于开门。它不排除在原有覆盖内重新挑窗、调整尺度或换一条直接规则。〔[C01] 29–38、65，[C30][C31] 1–38，[N02]〕

这笔账仍可用原来的甲，换成另一种展示，**两种拆法不要相加**。若只打算排除“全部来自多覆盖”，一笔点值和上下界就有用。要出重抽证据，每一抽先用同一抽号减该抽的 O_Z，再取分位，不能相减带端。不增加任何一次优化，仍属新增汇总建议，未提交取数。〔[C01] 29–40，[C07] 47–52，[C31] 9–18、28–38，[N01][N02]〕

$$\mathrm{甲}=(B-B_1)+O_Z+R_{\bar Z}.$$

若动作门位缺失而实际向量齐全，可另定义“全部直接列恰为零”的集合，明确标为输出支持。执行而零位移也在里面，含义有别。误差增量为零不能替代任一集合。O_Z 也不能用单用 S 对 N6 的 B_S 代替。〔[C07] 37–45，[C09] 143–151，[C18] 64–71，[N02]〕

### 2　同一档对手会把机制读反两次

先给第十版最有利的条件，令 C(F0) 正好等于 CG 固定参数去门的整段输出。手例都是固定预测列的代数检验，非真实模型。每窗在同一轴重复三十帧，另一个轴为零。五折中两个速度组各自重复同一构成，三颗同值，同窗一起重抽。甲用可达的折外最优组合，模拟不声称复现网络的训练。〔[C01] 26–35，[C07] 37–52，[C30][C31][N02]〕

| 合成例，mm | 甲 | B₁−V | B₂−V | B₂−V 下端夹逼 | O_Z | 其余窗净差 |
|---|---:|---:|---:|---:|---:|---:|
| A　S 从未增加覆盖 | 1/3 | 1/3 | 0 | [0,0] | 0 | 1/3 |
| B　只靠先验选门 | 1/4 | 1/4 | 1/4 | [0.2346875,0.2346875] | 1/4 | 0 |

**A　追平了，S 只在双方原来都动的地方出手。** 三种窗等频，u=(3,4,0)，G=CG=(3,3,0)，N=N6=(0,1,1)，C=(3,3,1)，S=(0,1,0)。底取 G，组合 G+S=u。任何原列组合都满足 −x₁+x₂−x₃=0，目标的同一式子等于 1，故绝对误差总和至少为 1，G 取等。对手二可用 2G+N−C 精确追平。C 的负权重抵消了第三类窗上 N 的位移，S 从未靠新增覆盖获益。〔[C30][C31] 2–19，[N02]〕

**B　全族都追不上，S 的每一步仍由先验决定。** 四种窗等频，u=S=(2,1,0,0)，C=(2,1,1,1)，G=(2,0,0,0)，N=(1,0,0,0)。先验有一个只在前两类为真的标记，按它开门执行 C 就得到 S。对手二对后三类只能给出相同的值，绝对误差最小处取中位数 0，损失为 1/4。组合的全部好处落在两路都关门的第二类。这里完全不需要候选输出携带额外信息。〔[C30][C31] 20–38，[N02]〕

两例分别为 3,240 与 3,200 个合成场景。逐抽以各类窗数计算可达原解与等值对偶。A 里原族误差总量等于各组最少那类的次数之和。B 里扩展族对应第二类次数与第三、四类合计次数的较小者。各 2,000 抽同时核 61 次固定方案评估，重复权重照算。两例的甲下端分别约为 0.318、0.235。B 中对手二在每一抽都落后。〔[C30][C31] 1–38，[N02]〕

**实装上还多一层差异。** 参考程序和 NDPNet 本地程序第 213–232 行中，C 与 CG 分别选择岭强度、倍率，CG 另选门槛。C 的出手标记取可换掩码，这也不保证向量非零。第五版第 32、100、103 行已经定义了沿 CG 原参数去门的 p_G。要问只去掉 CG 的门就用 p_G，要问加入既有无门修正这条策略能追回多少就保留 C。若两者刚好相等，例 A、B 依然成立。N6 的门和中间阈值没有逐个放开。〔[C11] 32、100、103，[C18] 75–83，[C19][C20] 213–232，[C02] 68，[N02]〕

**建议替换第 31、34、47、118–120、159 行相关文字。** “在原五列上加入独立选参的无门 C(F0) 两轴，按颗、速度组重调，五折共用。由此追回的量反映扩充直接修正集合的价值。若仍落后，结论限于这些列及给定配权。若追平，说明这套直接组合在本批窗上可以达到该误差。”若另外报上面的 O_Z，才单独讨论原先两臂均未覆盖的窗。K₂ 与按折的 K₅ 分别扩展 K₁，两者彼此一般不包含。〔[C01] 30–35、47、118–128、159，[N02]〕

### 3　夹逼可以保留，点数和下端要分别判

固定场景抽号。在第 j 抽上，a_j(w) 为固定权重的误差减同抽的 V 误差。把该抽有效对偶下界也减去同一 V 记作 ℓ_j。下式对任意非空实际可行的权重名单 W 都成立。每一抽都不高于，取分位仍不高于。〔[C01] 36–39、58–63，[C05] 41–53，[N02]〕

$$Q_{.025}(\ell_j)\le Q_{.025}(\inf_w a_j(w))\le\inf_w Q_{.025}(a_j(w))\le\min_{w\in W}Q_{.025}(a_j(w)).$$

左端正才证明全族下端正。右端非正给出某套权重下端非正的见证，无法据此说本批点值追平。夹住零只说已查固定方案下端均正，整族未定。第 63 行应把“就是”改成“给出逐抽重调分位数的下界，逐抽解精确时取等”。每次重配固定的是补充 02 的各臂、学习结果和支持，额外的对手权重随抽号变化。这个有限抽号结论不外推重训或新场景。〔[C01] 37–40、63、118–135，[C07] 47–52，[N02]〕

我用同一稀有窗例逐抽取折线的精确极小，再取最靠下 60 抽对应的权重及点值权重。左右端同为 −0.01250431，1,931 抽为正。把差统一增加 0.025 后同为 +0.01249569，1,954 抽为正。线性分位数下，严格正下端保证至少 1,950 抽正，建议直接印实数。判断件另一路的 −0.0129 没有在这份脚本中复现，不能混用。〔[C01] 149，[C02] 11，[C03] 16–30，[C04] 2–5，[C14][C28][C29] 13–17，[N02]〕

**第 118–125、135、146 行补齐反向判据。** 用 d 为对手误差的可行对偶下界，p 为一套可行权重的实际误差。只有 d−V>0 才说仍落后，只有 p−V≤0 才说能追平或超过。d−V≤0<p−V 标数值未定。例 [−0.0002,+0.0005] 的宽度 0.0007，小于 0.001，符号仍未证。各笔按同一个原始可行值记账保持恒等式，另列界，不能把各项独立的保守端点相加当成等式。〔[C01] 33、118–125、135、146，[C31] 44–46，[N02]〕

**随件原型尚不能据此签发数值结论。** 第 40 行拿迭代末权重的实际误差做左端，这是极小误差的上界。第 41 行取 40 加 1 套。第 69–84 行另测方向，未把该证书接回每一抽。旧拟合函数返回的第二项确实是原始长度，第 118–124 行也没有逐项执行已签的 1e−6 继承。现有演示能检验思路，不能当作性质 24、27、28 已在正式规模逐抽实现。〔[C03] 33–45、69–84，[C17] 18–38、118–124，[C07] 49，[C01] 146、149–150〕

我的拒例给对手一列常数 1，组合位移恒为 −1，目标一部分为零，其余为 −1。两组每一抽的多数目标都为 −1，所以固定系数 −1 在所有抽都精确追平。原型五列、七列均给出左 +0.000122、右 +0.000063，顺序反了。若每次都停在 −0.9999，左右端可同为 +0.000048，连顺序也不会报警。性质 27 的顺序检查应保留，判正仍须依赖性质 24。〔[C28][C29] 8–12，[C01] 146、149，[N02]〕

自由列近乎平行时，小内积容差也不能充当可行。列 (1,0)、(1,10⁻¹⁰)，目标 (0,1)，系数 (−10¹⁰,10¹⁰) 可达零误差。原型方向的最大违约约 5×10⁻¹¹，表面缺口小于 5×10⁻⁷，算出的假下界却接近 1。验收可直接用这例。做不到有证下界就按正文记未定，不能删抽。性质 27 的“停下重解”只适合事前约定的内存求解过程，不能授权重新读标签。〔[C03] 69–78，[C28][C29] 2–7，[C01] 146、149，[N02]〕

### 4　把投影界落在真正有比赛的那批窗

令 d_K 表示到该族的最小平均距离，z 为可行对偶方向，δ 为可行原始误差减对偶下界。保留冻结的逐帧欧氏长度。对手一在原有覆盖上有下面的加强版，E 仍包含统一分母和所有帧。〔[C01] 67–75，[C12] 27–35，[C05] 54–76，[N02]〕

$$M_{\bar Z}=d_{K_1}(v)-E[1_Z J(v)],\quad G_{\bar Z}=\langle 1_{\bar Z} z,v\rangle.$$
$$R_{\bar Z}\le\min\{M_{\bar Z},\,G_{\bar Z}+\delta\},\qquad G_{\bar Z}\le M_{\bar Z}.$$

把 Z 上的方向去掉，不改变与任意直接列的内积，因为那些列在 Z 上都为零。分开的两部分对偶缺口均非负，所以其余窗的缺口不超过总缺口。再对任意可行修正应用三角不等式即可。固定列和组合、允许任意目标，取 u=v，第一项上限取等。物理轨迹有限制时未必达到。它给出“删去新增覆盖的贡献后，最多还可能多赢多少”，可同样用于按折的 K₅。对已加入 C 的 K₂，Z 上不再保证零，不能照减。〔[C01] 30–32、69–75，[C32][C38][C39] 1–8，[N02]〕

**第 77 行不宜按瞄准量直接定机制。** 三窗等权，K 为 (1,1,0) 的张成空间，u=(1,1,1)，v=(1.5,0.5,1)。追不回为零，新动作 2/3。两个精确最优的对偶方向 (−1,1,1) 和 (1,−1,1)，求解缺口都是零，瞄准量却可以为 0 或 2/3。同一账会被写成没有对准，或已对准但路上耗尽。建议把它写成所选证书的投影，记清选解规则。若最优残差每帧非零，最优方向逐帧唯一。出现零残差时不据单个证书归因。〔[C01] 45–48、67–79，[C30][C31] 39–43，[N02]〕

旁证。固定一个精确最优修正 x，记 r=u−x，h=v−x。沿从 x 到 v 的线段，误差下降的右导数在非零帧为 r 的单位向量与 h 的内积，在零帧为 −‖h‖。在原有覆盖上平均，得到 T。由凸性和互补性有 $R_{\bar Z}\le T\le G_{\bar Z}\le M_{\bar Z}$。这只解释为何零帧会让单个证书宽松，不建议复活斜率判赢。〔[C12] 27–35，[C38][C39] 1–8，[N02]〕

### 5　五个模型对这件事各能说到哪

**NDPNet。** 可换窗 S−N6 的 0.908 中，+0.729 来自 S 独出、约 −0.008 来自共同出手、+0.187 来自 N6 独出。约八成是相对 N6 的位置账。未扣掉 CG 已经出手的部分，S 的系数也没有换成组合的系数。它不能直接代入 O_Z。〔[C02] 32–42，[C09] 143–151，[C07] 37–52，[N02]〕

**AutoBot 与 Wayformer。** 同口径 S 独出相对 N6 分别为 +3.085 与 +0.297，后者按非零量代理。可换窗相对原生，独立 C 与 S 的点值在 NDPNet 为 0.73、1.30，Wayformer 为 4.20、6.21，AutoBot 为 16.22、25.38。它们不能代替 K₂ 对组合的差。Wayformer 可换窗胜 CG 单条带碰零约 1.663 倍，十臂最小差同时投影约 1.438 倍。按百分位向下截得 1.66、1.43。碰零倍数要求下侧宽度为正，不能用造数的 1.6 作真格校正。〔[C09] 81–88、143–151，[C23] 3–6，[C01] 40、81、129，[N02]〕

**DenseTNT 与 MTR。** 前者保留正控例外，不能据其他程序断言有齐列。后者按可换窗边际，07 至少有 2901−1025−923=953 窗 S 出手、CG 与 N6 都未出手，06 和 08 的下界为零。953 是计数下限，不能推出毫米数。MTR 全窗 S−CG 为 +0.1221 毫米，同时带向外报 [−0.281,0.525]，尚未分出。它没有纳入本轮四格清点。台账 12 月 25 日的 H10 旧记录是在读 S 对 N6 或删除投影，不能当作上述重调实验已做。〔[C05] 97–103，[C09] 12、74–91，[C10] 309、335、343，[C13][C16] 2–6，[C23] 12–14，[C01] 135，[N01]〕

### 6　读前清点和复算范围

**清点可先行。** 原有文稿给出字段线索。NDPNet 有 S 与 N6 的弃权标志，仍缺 CG 独立标记证明。AutoBot 有 S 动作行，需核另外两门。Wayformer 的约简件不能由非零收益补出真实门。DenseTNT 的 N6、CG 需要独立确认。以上是 12 月 26 日清点的缺证，不能据此说档案一定缺列。〔[C18] 61–83，[C11] 159–169，[N02]〕

应分清实际执行的五路位移、校准基准、各自的坐标轴和量纲、出手标志与关门前的场、折与速度组、动作身份与完整菜单。底与组合来自补充 02 同次拟合，不能拿旧误差表当成向量。每格列明原存、可确定恢复、仅有汇总和仍待核。经负责人本轮明确另行同意，已只向统筹转交四格只读清点，未转私人判断件。第 44 行“可以先算”不在这次许可内。〔[C01] 30–54、160，[C07] 37–52，[C11] 32、100、103、159–169，[C18] 64–83，[N01]〕

**第零步。** research-core 与 research-analysis。四件原文均按来件摘要核对，相邻两份文稿回执通过。核正文、程序、原输出和原工作记录，不重开标签、逐窗、受限原封装或封存预测。此为独立科学审阅，不是实读验收。〔[C01][C02][C03][C04][C24][C25][C26][C27][N01]〕

**验算边界。** 第 91–93 行加总为 48、48、9，两个左端计数合计分别为 10、0。第 101–102 行加总为 198、198、198，左端分别为 186、138。随件开门脚本用固定门、两种信号各四批、每批 200 抽，另有一个 1,000 抽的旧例。它不生成正文那几百批训练自选门数据。无法从四件独立重建后者，故只核表内算术。我给比较脚本预填的 181 是我的加法错误，原文 86+100=186，以观察列为准，保留原输出。18 与 25 分钟来自对少量抽次计时后外推，未包含全部逐抽认证与固定对手复评。〔[C01] 87–110、160，[C02] 63，[C03] 33–64、96–101，[C04] 6–19，[C40][C41][N01]〕

**个人核验工具的首次自检。** 我另外造了 2,000 组二维、三十帧对称样本，原解与对偶构造取等。初版恒等式均通过，但随机生成的 Z 上两个向量相互独立，2,000 组净值全负，覆盖正负两种符号的自检未通过。保留[第一次输出](records/support_split.txt)、[诊断](records/support_diag.txt)、[原因](support_reason.txt)、[差异](support_diff.txt)。修订版保留全部原始输入和门槛，另加一组 Z 上 v=u 的正对照，误差最大不足 10⁻¹⁵。[复核结果](records/support_split_r2.txt) 不估计实测频率。〔[C32][C33][C34][C35][C36][C37][C38][C39][C41][N01]〕

**原程序复跑。** 从任务目录用 python -B -u 执行随件程序。固定 OPENBLAS_NUM_THREADS、MKL_NUM_THREADS、OMP_NUM_THREADS 为 1。Python 3.9.13 和 NumPy 2.0.2。原件摘要运行前后相同，退出码 0。19 行中除环境和计时外，打印数值只有方向约束最大残差从 2.4×10⁻¹⁴ 变为 2.8×10⁻¹⁴。单核两个外推时长在这里为 129、195 分钟。完整演示实耗 932 秒，不能视为跑过两套各 2,000 次的实际作业。[本机原输出](records/replay.txt) 与 [逐行对照](records/match.txt) 供复核。〔[C03][C04][C40][C41][C42][N01]〕

**前提与扫描。** [扫描底单](records/trace.txt) 覆盖本会话 20849–21366 行、71 条工具输入。一次 ssh 字面命中，转达的检索纪律中含该字。扫描完成后另核该行上下文，活动会话文件因共享占用未读成，未重试，不能据脚本独立认定该词的上下文。手工补列内部查列转达与统筹状态核阅，余为本地读回、编稿和文证核验。本岗未发服务器命令或研究执行指令。以下为前提、工具与背景索引，旧件只按列明的用途保留。〔[C43][C44][N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md 审阅前提。第十版设计与验收文字。〔[C01]〕
SUPERSEDED-OK JUDGEMENT_CODEX_BOTH_ENDS_20261227.md 审阅前提。负责人来件的判断与数据边界。〔[C02]〕
SUPERSEDED-OK both_ends_and_gate_check.py 前提。随件合成演示代码。〔[C03]〕
SUPERSEDED-OK both_ends_and_gate_check.txt 前提。供同精度打印比较。〔[C04]〕
SUPERSEDED-OK REVIEW_CHAIN_AND_FLOOR_20261227.md 背景。第九版独立审阅和复算边界。〔[C05]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r9_THREE_TABLES.md 背景。上一版正式分位数与搜索目标的差异。〔[C06]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提。已签补充 02 的配权、继承与分母。〔[C07]〕
SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 前提。限定已签范围。〔[C08]〕
SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 前提。主线总表六的既有对照。〔[C09]〕
SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 背景。12 月 25 日台账摘录，非当日全本。〔[C10]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提。第五版去门定义与第一步清点。〔[C11]〕
SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 前提。投影界余项。〔[C12]〕
SUPERSEDED-OK tail.json 前提。原来已获准的 MTR 汇总，仅在内部核对。〔[C13]〕
SUPERSEDED-OK family_check.txt 背景。第九版反例的原复算。〔[C14]〕
SUPERSEDED-OK trace.py 工具。上版同会话扫描模板。〔[C15]〕
SUPERSEDED-OK support.txt 前提。MTR 边际计数下界。〔[C16]〕
SUPERSEDED-OK debt_ledger_check.py 前提。本次随件程序复用的求解函数。〔[C17]〕
SUPERSEDED-OK STEP1_WOMD_R5_20261226.md 前提。已交清点证据范围。〔[C18]〕
SUPERSEDED-OK cl298_core.py 前提。参考实现的独立选参。〔[C19]〕
SUPERSEDED-OK cl298_core.py 前提。NDPNet 所在本机程序副本。〔[C20]〕
SUPERSEDED-OK cl248_core.py 背景。误差与门控定义的源函数。〔[C21]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md 背景。补充 03 初版的臂定义。〔[C22]〕
SUPERSEDED-OK pressures.txt 前提。前轮放宽倍数与区间读法。〔[C23]〕
SUPERSEDED-OK basis.py 工具。来件绑定核验。〔[C24]〕
SUPERSEDED-OK basis.txt 前提。来件与原回执核验结果。〔[C25]〕
SUPERSEDED-OK references.py 工具。补充前提绑定。〔[C26]〕
SUPERSEDED-OK references.txt 前提。原程序、核验工具与技能身份。〔[C27]〕
SUPERSEDED-OK bracket.py 工具。原型的合成拒例与分位数验证。〔[C28]〕
SUPERSEDED-OK bracket.txt 前提。分位数和方向核对。〔[C29]〕
SUPERSEDED-OK gates.py 工具。固定列与重抽的手例。〔[C30]〕
SUPERSEDED-OK gates.txt 前提。两个反向例和非唯一对偶。〔[C31]〕
SUPERSEDED-OK support_split.py 工具。个人初版自检，覆盖项未过，留档，后继 support_split_r2.py。〔[C32]〕
SUPERSEDED-OK support_split.txt 前提。初版覆盖不足原始记录，仅供追溯，修订结果见 support_split_r2.txt。〔[C33]〕
SUPERSEDED-OK support_diag.py 工具。原始值诊断。〔[C34]〕
SUPERSEDED-OK support_diag.txt 前提。首次自检缺失正例的诊断结果。〔[C35]〕
SUPERSEDED-OK support_reason.txt 前提。修订之前的原因与范围。〔[C36]〕
SUPERSEDED-OK support_diff.txt 前提。版本差分。〔[C37]〕
SUPERSEDED-OK support_split_r2.py 工具。维持原判据追加正对照。〔[C38]〕
SUPERSEDED-OK support_split_r2.txt 前提。修订复核。〔[C39]〕
SUPERSEDED-OK match.py 工具。随件打印及表中批数比较。〔[C40]〕
SUPERSEDED-OK match.txt 前提。逐行比较和工具差分。〔[C41]〕
SUPERSEDED-OK replay.txt 前提。本机完整运行原件的输出。〔[C42]〕
SUPERSEDED-OK trace.py 工具。本轮操作扫描与绑定。〔[C43]〕
SUPERSEDED-OK trace.txt 前提。扫描输出。〔[C44]〕

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md | 3f840ce0e47efcffb85c73ddaa187c6d02b0dd4bd1080fc9e08a1a646b7c468e
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_BOTH_ENDS_20261227.md | a38def65abc165fadcb405e1a8c863c34fb801a439b94082c80be173be818f0c
C03 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\both_ends_and_gate_check.py | be88757b8c472e608a9453d5ec7a13d64b2115e4b7f04d61a3b653d498ce355f
C04 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\both_ends_and_gate_check.txt | b4f7472a1ee870fb51d3228f3b9d8fbd9ecc77de7f32de2c727d9ef97dd49d15
C05 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | e107c34faab1a41f6b411d26093857cedcd0923b0c71c7fb78916f5ccadcc213
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r9_THREE_TABLES.md | bce8b8ab218a8257831f777595833151caaa405fa667bd7c48ca9b94ccb452ce
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C08 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C09 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C10 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C11 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C12 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C13 | sha | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8
C14 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\family_check.txt | 90ce375bff23efaf150ab49f9746d1734d0f398e1d1ffdbb66c9fde1726991e0
C15 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\trace.py | 800a111fbc60eb1dbb77810bb692d8b5f126854cef8f80fd758ae9b904b7257b
C16 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\support.txt | 0310662cb0506dc13c629c78c8d29c34a598b107d3713f5c5148ac10243c7e96
C17 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.py | 79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f
C18 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C19 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C20 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C21 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C22 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md | beaa5ec03db9c55361724e53c7e043ec0d54a51ef938d297db7a41801e3877ba
C23 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\pressures.txt | a9fb5ac1dc60c53184fb28053eabd6027e4d489f752c7e228b1bf17bfeb008d5
C24 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\basis.py | 36dd544d8fa4c00f636de8eb2fe7cbc731d7e8c3b11c430a65b66d4b7705f5ac
C25 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\records\basis.txt | caed533a45d8f626b790bf377c33cb02773fe0436a0510361366b397d9fb08f4
C26 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\references.py | 8b94233cb5cf97b4a92c2ae8cc88d44318119dd1f22f98dfef1aeace97c94855
C27 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\records\references.txt | 1e90808068c6969727efc8c2543bc4f70a4360501bf0cdfc8de2abe50dcf4bdf
C28 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\bracket.py | 464f0c0a7b018618319fb6cde0f7ddd41b9b3700943729fad8061bbb45610126
C29 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\records\bracket.txt | 59d90ec951cd90f35c90d70aeea9f448208fc9b5ab80020e867e6bf923cb09db
C30 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\gates.py | 007ae2948da5dbde62972c7e4651f7f3cc3782765d91da832019cac72f209b33
C31 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\records\gates.txt | f0a173d27133b77a7bd6199054e7900fa98cbb609b10a852ac10eef7616db9eb
C32 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\support_split.py | 65863b68f03755f983531b67f2f1f5b9879e36be067761f80e7dca88204e8070
C33 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\records\support_split.txt | a234d2418371bdf9d0dbb7bce56837ef47da7933cdedacc5b52e91cdde1dedca
C34 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\support_diag.py | 907066eaf31a54093936ca14dda7eb5898a058a63bf6321de2d495f15fdd7d6b
C35 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\records\support_diag.txt | c3239c2d54d0477b6ebf74cdb79171ad1adc4a461f1d01fca9f25b9bd5811691
C36 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\support_reason.txt | c310843d6c3e5e46111f7375a7e7848c2717ceaad274995050b73bccd06cd201
C37 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\support_diff.txt | 22035b1a7d92151a0ba86159ffeb1389d43f11b921af18b9bc568fc33211e85e
C38 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\support_split_r2.py | ea3ee2242d13459232ad5ba6fc8bc4f754941ecd7a4730e627d9346b68629cf7
C39 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\records\support_split_r2.txt | fdc87425d56f985301657ab471fd084c7a00303e1dabb2b70d6d27b4b52a44d7
C40 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\match.py | 9fa72d066d4ff0da370d4ccab2c25dc15d4c19401a28edfeb3febb16b77ebe72
C41 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\records\match.txt | 50c3032967d8861a4cf6e3b7e5065d497a31e5e1d5bd8a8c66055306acda4fcd
C42 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\records\replay.txt | 0cfbb7e9335636fdb05a062ea750b32d802bc0b8b5cfb31406b95dc7d4c55211
C43 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\trace.py | b4a26b48ba3d543430b2770e9814a1de2603d58b771af08b8805629fbc015383
C44 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\records\trace.txt | a39d3ce626e5cb19b24d0ea28958faaa630a06aa2b479a54b5ce002a4b467956
N01 | nocode | 本轮审阅范围、现场操作、负责人授权及未执行事项。
N02 | nocode | 基于上文定义、手例、原算式和独立复算的科学判断与建议措辞。
```
