# 对手补开以后，下界和借菜单各能证明什么

## 补充 03 第十一版独立审阅　2026 年 12 月 27 日

Tier 1 - 负责人内部科学审阅。第十一版在两处仍会把未证明的判断写成肯定句。本文不签设计、不发执行令、不增加数据读取。〔[C01] 3–14、130–156，[C02] 7–9，[C07][C08][N01]〕
Action: none

**建议保留对手二、四笔账、己行分组和两端夹逼。签字前改两处。** 第一，己行只识别相对于指定借菜单策略的差。第二，左端要有对原始列成立的下界。随件实现可让一套逐抽精确追平的权重被判为仍落后。补充 02 原签件不动。以下反例全为合成或算式，不是新模型读数。〔[C01] 32–61、134–151、167–174，[C07] 37–52、69–74，[C34] 22–39，[C38] 4–16，[C42] 3–10，[N02]〕

### 1　新对手保留

Z 是逐颗逐窗 CG、N6 都未执行，A 为其补集。先按真实标记分，再按原权重平均，全部以可替换窗为分母。B、V、W 分别是底、底加本窗、底加借来的误差，写分组式时沿用对应的逐窗损失。u 是目标减校准输出，J 是三十帧平均长度。〔[C01] 32–50，[C07] 37–52，[C11] 32、88–103，[N02]〕

K₁ 的所有列在 Z 上都为零。K₂ 只加 1_Z 乘本外折 CG 去门前的两轴 p_G，参数仍取 CG 自己选中的那一套。给两轴每颗每速度组各一个有符号系数，跨折共用。两块支持不相交，任一组权重的取舍互不牵制。K₅ 在折内可以吸收底和组合中直接部分的权重，也加 Z 上两轴。因此按颗、速度组汇合各折后有 B₅ ≤ B₂ ≤ B₁ ≤ B。跨折共用权重的比较不保证每一折单独都向好。〔[C01] 38–47、171，[C05] 12–29，[C06] 30–41，[C07] 47–52，[C11] 99–103，[N02]〕

令 P_Z = B₁ − B₂，O_Z = E[1_Z(J(u)−V)]。分账的第一个等号在同一次抽样里也成立。〔[C01] 41–50，[N02]〕

$$B-V=(B-B_1)+P_Z+(O_Z-P_Z)+(B_1-V-O_Z).$$

第 3 笔是 Z 上相对补开 CG 两轴的差，第 4 笔是 A 上相对 K₁ 的差。我上一轮单列 O_Z 能定位贡献。现在加 P_Z 能进一步量出指定补开的对手能追回多少。手例 A 的 1/3 全在 A，手例 B 的 1/4 全在 Z。建议第 138 行写“在至少一路直接修正已出手的窗上，仍有差距”。A 里有只开一路的窗，S 也可能关门。没有逐个试中间门槛，也没有放开 N6 的门。〔[C01] 78、138、173、186，[C02] 15–19，[C03] 40–44，[C05] 12–24，[C30] 2–4，[N02]〕

### 2　己行拆两截，留数、改读法

令 O_Z^借 = E[1_Z(J(u)−W)]。同一分母、同一抽号下成立的是下面两式。〔[C01] 48–50、80–84，[C07] 42–52、74，[N02]〕

$$\Delta_Z=E[1_Z(W-V)]=O_Z-O_Z^{借},\qquad 己=\Delta_Z+\Delta_A.$$

原程序在每个备选先验下分别给两个菜单打分，用接收窗的残差评价。再各自挑岭强度、尺度和门，补充 02 还分别重学组合权重。在 Z 上直接列归零，仍有两套选门和替换系数。在 A 上直接部分也可能不同。论文可说“同一先验来源、打分和选参程序，换成指定供窗的菜单并各自重拟合后，Z 这部分少改善 x 毫米，按全部可替换窗计”。不能写“甲中有 x 毫米必须靠本窗菜单”。第 80、83、99、140、143–145、182–183 行宜统一到已签己行的比较口径。〔[C01] 49、80–84、99、140–145、182–186，[C07] 43–52、74，[C14] 118–138、273–302，[C23] 281–284，[N02]〕

**反例。** 八类等频，五折、两个速度组各重复 40 组，三颗相同，单轴重复三十帧。目标 u=(0,2,2,2,1,1,1,1)，执行的 G=N=(0,1,1,1,1,1,1,1)，只有第一类属于 Z。另一个先验位 H=(0,1,1,1,0,0,0,0)。本窗唯一替换位移为 2H−1，固定打分先验为 1，改善分数为正才动，因此 S=H。借同折同组下一类的菜单，末类循环，执行 D=(1,1,1,0,0,0,0,0)。即使把先验位直接写成规则，也能产生同一份 S。〔[C33] 30–53，[C34] 22–31，[N02]〕

最优组合可取 G、G+S、G+D。底的残差次梯度可取 (0,1,1,1,−.75,−.75,−.75,−.75)，借来的可取 (−1,.5,.5,1,−.5,−.5,−.5,−.5)，各自与相应列内积为零，原始值与下界相同。表中是给定输入列的精确组合解，沿用随件平滑求解器时结论相同。〔[C33] 52–71，[C34] 32–39，[N02]〕

|合成量，毫米|点值|同 2,000 抽的 2.5% 分位|
|---|---:|---:|
|甲|0.375|0.358125〔[C34] 35〕|
|己|0.250|0.2346875〔[C34] 35〕|
|己在 Z 的贡献|0.125|0.113750〔[C34] 35〕|
|本窗在 Z 相对不动的改善|0|0〔[C34] 35〕|
|借来在 Z 相对不动的改善|−0.125|−0.1365625〔[C34] 35〕|

甲、己和己在 Z 的贡献的下端均大于零，但 Z 上的全部差源于借菜单受损。这个例子检验固定臂及重配权重以后的逻辑，不模拟五模型全部训练。随件自己的 601 批也提醒了同一件事。按该批模型保留抽样流扩至 2,000 抽，甲下端约 +0.042、己在 Z 下端 +0.075，整行己下端约 −0.314。单截与总行可以给出不同判断。〔[C03] 67–104，[C33] 1–29，[C34] 7–9、22–39，[N02]〕

**不加拟合的更强读法。** 如果一定要回答这一部分能在两种具体替代方案面前保住多少，Z 上允许在“补开并重调”和“底加借来”两条整组策略中取好的一条，留下的有符号差为下式。这里比较整组，不能逐窗事后混选。〔[C01] 41–53，[C34] 32–39，[C40] 16–20，[N02]〕

$$ O_Z-\max(P_Z,O_Z^{借})=\min(O_Z-P_Z,\Delta_Z). $$

上例右端为零。若只作点值解读，两笔现成数就够了。若要对这句话做重抽判断，应先逐抽取两笔中较小的一笔，再取分位，第一笔用可靠下界。仍限这两种替代方案。这里给的是解释和可选推论，未派发新行。〔[C01] 51–55、73–76，[C07] 74，[C40] 16–20，[N01][N02]〕

### 3　两端夹逼的证明通过，随件下界实现还不能用于判正

对同一批抽号，令 a_j(w) 为第 j 抽上给定权重的对手误差减去同抽 V，l_j 为该差的有证下界。F 为点值及 60 抽所得的固定权重集合，各套都要在全部抽号上重评，Q 取同一定义的 2.5% 分位。逐坐标单调性给出下式。〔[C01] 51–55、72–76，[C05] 48–63，[N02]〕

$$ L=Q(l_j)\le Q(\inf_w a_j(w))\le \inf_w Q(a_j(w))\le\min_{w\in F}Q(a_j(w))=R. $$

取等并不要求每抽都解到精确，分位位置以外允许有松弛。点值与分位是两个判断。第 134、138 行写点值“仍落后 z”需要原样本的下界为正，写重抽比例则要另核左端和实际正号计数。右端不大于零只否定所有固定权重的下端均正，不能代替点值追平的见证。点值下界不正且无追平见证就写数值未定。重抽没有重新训练各臂。〔[C01] 73–76、101、130–156、167–171，[C38] 4–13、26–27，[N02]〕

**一个可以手验的拒例。** 两个相同场景各三十帧。只用 x 轴，自由列 G、N 基本都等于 1。前二十帧相同，后十帧轮流在其中一列加 ε=2⁻⁵²。其余列全零。取 u=v=2⁴⁷(G−N)。后十帧的目标交替为正负 1/32。固定权重 (2⁴⁷,0,−2⁴⁷,0,0) 在每个场景都精确给出 v，故点值与每一抽的最小误差都是 0。原题允许正负系数且没有上限。这是求解器的极端单元测试，不代表真实位移有这样的条件数。〔[C01] 38–47、167，[C31] 14–49，[C32] 2–11，[C37][C38] 4–9，[N02]〕

|两窗测试，毫米|结果|
|---|---:|
|真实点值和最小下端|0〔[C38] 4–6〕|
|程序给的点值下界|+0.01030068〔[C38] 7〕|
|左端 / 右端，60 加 1 套|+0.00992899 / +0.01041667〔[C38] 4–9〕|
|2,000 抽中表面缺口最大值|0.00048769 以下〔[C38] 8〕|
|表面缺口超过 0.001 的抽数|0〔[C38] 8〕|

左右端没有倒置，所有抽的所谓下界都严格为正。五窗同幅版本有 130 抽超过缺口阈值，保留这条不利结果。把五窗的非零目标设成 1/256，见证系数相应改成 2⁴⁴，左端约 +0.000630，最大缺口约 0.000672，仍无一抽触发重解。两组都在测试单个优化块，不是完整机制读数。〔[C37][C38] 4–16，[C39][C40] 3–15，[N02]〕

**具体误差在哪里。** 随件第 25–31 行扣的是浮点 QR 算出的正交基上的残差，不能包住基与原列空间的偏差。对同一个实际返回的方向，按二进制精确分数复核，两原列的平均内积约为 3.845×10⁻¹⁸ 与 −6.935×10⁻¹⁷。乘上见证权重后，恰为 +0.01030068，解释全部假下界。另写的等价浮点投影呈现不同的残差，故另取原函数实际返回方向核实，没有调整原算法。〔[C03] 18–31，[C17] 14–38，[C39][C40] 3–14，[C41][C42] 3–10，[N02]〕

**最小改法。** 把“如何求候选解”和“如何验它”分开。QR 仍可用来找方向，判正必须在原始位移列、原抽号权重上核。自由列内积为零，非负列内积不大于零，每帧范数不超过一。可以解少数原坐标的修正方程，重新验所有列，再整体缩小到单位球内。我的手例用两个独立坐标做有理数修正，修完两内积和下界全为零。这只验证了小例，未声称现成的通用实现已有可靠保证。对右侧见证也用原列重算，近抵消时用可靠的误差上界。〔[C01] 88–94、167、170，[C41][C42] 3–10，[N02]〕

若某块不能证明，保留该抽。该块最小误差可以安全取下界 0，然后照减该块的 V，不能把净差下界写成 0。确证点值有大缺口时按原要求标未定，不能放宽 0.001。质量为零的块贡献为零，不交给按质量归一的求解器。固定权重复评时，空块沿预定的可行缺省权重，例如原样本那套。不得因病态而另给自由权重加上限，否则换了科学问题。〔[C01] 51–55、130、167–171，[C03] 21、95–99，[C17] 18–26，[N02]〕

**原手例也有跨环境差异。** 随件输出为 Python 3.13.18、NumPy 2.5.3，本机为 3.9.13、2.0.2。性质 25 的原始误差都对，报告的缺口分别约为 0.00000035 与 0.71。后者在被自由列完全重复的一列上出现约 5.55×10⁻¹⁷ 的正内积，触发再投影。改用同值的精确见证 (1,0,0) 即回到约 0.00000035。另 2,000 组最大缺口分别为 0.000080 与 0.000095。这次观察不足以确定差异由哪个软件版本造成。〔[C03] 25–31、48–53，[C20] 1–8，[C30] 1–8，[C38] 14–21，[N01][N02]〕

### 4　瞄准旁的宽度保留为诊断

严格可行时，G=〈z,v〉不超过新动作 M，追不回不超过 G 加缺口，也直接不超过 M。精确最优的 x 上，非零残差帧的最优方向唯一，零残差帧可能多解。沿 v−x 的右侧改善斜率在零帧给出负的位移长度，在其余帧等于投影。用最优互补条件 〈z,x〉=0，可知这个斜率不超过 G。若算出超过 M，先查起点最优性和零帧的符号。〔[C01] 86–98，[C02] 24，[C05] 65–76，[C12] 27–35，[C32] 48–52，[N02]〕

实际按小于 0.01 毫米来算的宽度不能在近似解上当证明。取九十帧，原目标全为 1，直接列为 (1,1,0,…)，v 为 (1.5,0.5,0,…)。最优系数 1，在前两帧取 (1,−1) 或 (−1,1) 均为最优方向，对应瞄准 ±1/90。近似系数 1.02 的报告缺口只有 0.000445 左右，宽度却为 0。随件的 40 组是有近命中且位移差非零的组数，不能直接称恰好命中。〔[C01] 60、95–97，[C03] 34–36、49–53，[C37][C38] 21–27，[N02]〕

最省事是只报所用方向、认证缺口、近命中的位移量，不按该宽度判“没有瞄准”。若仍需保守宽度，令 r=u−x，h=v−x，δ 是可行 x 与可行 z 的原始对偶间隙，τ 为 0.01。下面的量上界所用 z 与任一最优方向在 v 上的投影差。〔[C01] 60、88–97，[C38] 22–27，[N02]〕

$$2 E[1_{\|r\|<\tau}\|h\|]+2\sqrt{2\delta\,E[1_{\|r\|\ge\tau}\|h\|^2/\|r\|]}+\delta.$$

对这两个方向中任一个 y，都有 E(‖r‖−y·r)≤δ 及 −〈y,x〉在 0 与 δ 之间。在远帧上，y 与 r 的单位方向的距离平方至多是 2(‖r‖−y·r)/‖r‖。用两次柯西不等式，近帧用方向差不超过 2，最后补回 x 项即可。若只有目标值下界而没有可行方向，不拿它解释方向。〔[C01] 88–97，[C38] 22–27，[N02]〕

### 5　建议直接换入的验收读法

- 性质 24、27。保留能真证正的良态例和第九版翻号例。加第 3 节的正负大权重例，真值为零。即使左右有序、缺口不到 0.001，也不能给出正证。性质 29 的“新动作”也要用原列审，求解器返回的可达距离只是最短距离的上界。〔[C01] 167–172，[C30] 9–15，[C38] 4–15，[C40] 3–16，[N02]〕
- 性质 30、31。保留手例 A、B 和两窗例，再用三个窗，依次为双关、仅 CG 开、仅 N6 开。后两窗让动作后误差与原误差相等。给己行三笔分别 1、−2、4，正确分账为 1/3 和 2/3。只错一枚门标记会得到 5/3 和 −2/3，或 −1/3 和 4/3，加起来始终等于 1。把每一截单独验，单有加总不够。随件生成器两臂共用开关，并用位移全零识别双关，不能覆盖正式独立标记。〔[C01] 34、173–174，[C03] 82、95，[C33] 72–80，[C34] 40–47，[N02]〕
- 第五节示例数。无信号三行中甲过 48，己在 Z 过 5，即筛后 5/48。另述 11/300 是全体批次的比例。两者可能兼容，分母不同。有信号两行甲过 197，188/197 与 188/200 也要区分。随件完整运行重出了六批各 100 抽，另外我给这六批逐一核至 600 与 2,000 抽的配对差。没有拿到正文每批全量结果，不把 11、188、135 当独立复现。〔[C01] 83、107–118、253，[C02] 31–34，[C03] 102–104，[C30] 16–22，[C33] 1–29，[C34] 1–21、48，[N01]〕

### 6　实验位置、核对范围与操作记录

AutoBot、Wayformer、NDPNet 的全窗单用 S 对单用借菜单有正的配对下端。第十一版换成可替换窗、重学权重，再按双关分账，不能沿用那三条带。DenseTNT 保留原限制。MTR 另案，07 的覆盖下限 953 窗不等于任何收益。这里用第六版总表和 12 月 25 日台账快照定位旧问题，未查更新后的在线台账。没有读取真实格的新机制结果。〔[C01] 32、156，[C02] 34、44，[C05] 79–84，[C09] 81–88、143–151，[C10] 309、335、343，[C24] 61–67，[N01]〕

**清点建议。** 赞同先认原程序、账本、特征与折、配置和获准的历史凭据。没有单独的位移存档不能推出不可复算。反向也一样，标量相等不能推出位移一致。例如同一帧目标 (1,0)，执行 (1,1) 与 (1,−1) 的改善都是 0，门也同开，两个向量却不同。原部署、参数和键序须有独立来源。不能打开的原件只引既有凭据，标明“历史绑定，当前未独核”。〔[C04] 11–36，[C11] 147、159–169，[C13] 61–83，[C21] 5–17，[C22] 22–92，[N02]〕

**第零步。** 四件来稿逐件核摘要，三份文稿按内容找到对应通过回执。原材料、工具版本、两种技能和补充依据见核对记录。原件版本与本次审阅对象一致。文中指出的反例是科学验证的发现，未将其当作原授权通过。〔[C01][C02][C03][C04][C25][C26][C35][C36][N01]〕

**操作及前提。** 经负责人本轮明确授权，仅向原统筹代转一次四格身份只读核对，限既有权限。含标签或逐窗数的文件只许用既有凭据，DenseTNT 由原保管人核。未代签、未发取数令、未把判断件转出。本人未连接服务器。另按原话核路径、父目录与隐藏项，非递归删除唯一的空目录 from_claude_1227，回核父目录仍在。〔[C04] 5、32–36，[C27][C28][C29][C43][C44][N01]〕

**本机扫描。** 扫本会话原始记录 21423–21754 行，43 次工具输入。四次词法命中来自查跨会话工具、空目录脚本、转送文中的约束与扫描式本身。嵌套调用人工补列如上。扫描后只整理现有输出、本机撰写和核验此审阅、查原统筹回报。未运行的 qr_probe.py 是初稿，实际运行 qr_test.py。以下按项标注前提、背景和工具，旧稿仅供比较，本文不发执行命令。〔[C19][C27][C28][C29][C31][C43][C44][N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r11_THREE_TABLES.md 前提。第 1–5 节审阅对象。〔[C01]〕
SUPERSEDED-OK JUDGEMENT_CODEX_GATES_AND_SOURCE_20261227.md 前提。第 2、5、6 节待核读法。〔[C02]〕
SUPERSEDED-OK split_and_certify_check.py 前提。第 2–5 节原型。〔[C03]〕
SUPERSEDED-OK NOTE_TO_COORDINATOR_WHAT_TO_CHECK_ON_241_20261227.md 前提。第 6 节清点边界。〔[C04]〕
SUPERSEDED-OK REVIEW_BOTH_ENDS_AND_GATES_20261227.md 背景。第十版的手例和五格定位。〔[C05]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md 背景。第十版，限对比改动。〔[C06]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提。已签组合和己行的主读。〔[C07]〕
SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 前提。补充 02 已签的范围。〔[C08]〕
SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 背景。第六版总表，限原对照。〔[C09]〕
SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 背景。台账旧截面，限历史。〔[C10]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提。权重、门和恢复原臂。〔[C11]〕
SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 背景。原逐帧投影约定。〔[C12]〕
SUPERSEDED-OK STEP1_WOMD_R5_20261226.md 背景。第 6 节缺证线索。〔[C13]〕
SUPERSEDED-OK cl298_core.py 前提。参考程序的菜单评分与选参。〔[C14]〕
SUPERSEDED-OK cl298_core.py 背景。异构实现，不证明部署。〔[C15]〕
SUPERSEDED-OK cl248_core.py 背景。参考调用的选择口径。〔[C16]〕
SUPERSEDED-OK debt_ledger_check.py 前提。随件依赖和原求解器。〔[C17]〕
SUPERSEDED-OK both_ends_and_gate_check.py 背景。旧例与旧实现。〔[C18]〕
SUPERSEDED-OK trace.py 工具。前次扫描模板。〔[C19]〕
SUPERSEDED-OK split_and_certify_check.txt 前提。随件输出对照，限复核。〔[C20]〕
SUPERSEDED-OK RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md 前提。统筹本机核收，非本次现场。〔[C21]〕
SUPERSEDED-OK HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md 前提。四格本机清单。〔[C22]〕
SUPERSEDED-OK cl259_core.py 前提。选参规则。〔[C23]〕
SUPERSEDED-OK LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md 背景。三格在全窗的旧结果。〔[C24]〕
SUPERSEDED-OK basis.py 工具。第零步。〔[C25]〕
SUPERSEDED-OK basis.txt 前提。原件、回执和工具核对。〔[C26]〕
SUPERSEDED-OK remove_empty.ps1 工具。只删指定空目录。〔[C27]〕
SUPERSEDED-OK empty_preview.txt 前提。空目录检查。〔[C28]〕
SUPERSEDED-OK empty_remove.txt 前提。一次删除及读回。〔[C29]〕
SUPERSEDED-OK replay.txt 前提。原型重放及不同环境的差异。〔[C30]〕
SUPERSEDED-OK qr_test.py 工具。下界单块测试。〔[C31]〕
SUPERSEDED-OK qr_test.txt 前提。极端列复算，原下界被反例否定。〔[C32]〕
SUPERSEDED-OK swap_check.py 工具。独立构造与原型重核。〔[C33]〕
SUPERSEDED-OK swap_check.txt 前提。第 2、5 节的计数、金额和掩码。〔[C34]〕
SUPERSEDED-OK dep.py 工具。辅助依据核对。〔[C35]〕
SUPERSEDED-OK dep.txt 前提。旧数据和收件核对。〔[C36]〕
SUPERSEDED-OK joint.py 工具。两端及宽度。〔[C37]〕
SUPERSEDED-OK joint.txt 前提。两端、重复列与宽度反例。〔[C38]〕
SUPERSEDED-OK anchor.py 工具。另行投影和有理数修正。〔[C39]〕
SUPERSEDED-OK anchor.txt 前提。独立投影，原函数方向以另核记录为准。〔[C40]〕
SUPERSEDED-OK moment.py 工具。原函数合成向量的精确核对。〔[C41]〕
SUPERSEDED-OK moment.txt 前提。原列内积与小例修正结果。〔[C42]〕
SUPERSEDED-OK trace.py 工具。当前记录扫描。〔[C43]〕
SUPERSEDED-OK trace.txt 前提。扫描及证据摘要。〔[C44]〕

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r11_THREE_TABLES.md | ca401504b7d6e5c74956f9f0c6c1560bfc0a0d1e23bcdcc2096b2cde73d2d7bb
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_GATES_AND_SOURCE_20261227.md | 943411490c09dc6318dc39d4f2e75ab8fa5efaae68c3b375ddcbcbb1613530dc
C03 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.py | bcbb63135e7526feadb222c393b379e0a494cc978a5cb05b52f1277252b89b75
C04 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_WHAT_TO_CHECK_ON_241_20261227.md | 130114aba0bf143a6da3e96c45cea22293b49af8b0803968f5d522f8f6ed7445
C05 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\REVIEW_BOTH_ENDS_AND_GATES_20261227.md | 7482d60adc8cf2600950db4f74da99948efdac9694729734e6514d63aa71f34b
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md | 3f840ce0e47efcffb85c73ddaa187c6d02b0dd4bd1080fc9e08a1a646b7c468e
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C08 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C09 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C10 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C11 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C12 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C13 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C14 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C15 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C16 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C17 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.py | 79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f
C18 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\both_ends_and_gate_check.py | be88757b8c472e608a9453d5ec7a13d64b2115e4b7f04d61a3b653d498ce355f
C19 | sha | T5\cl_mainline_private_20261226\debt_r10_review_1227_01\trace.py | b4a26b48ba3d543430b2770e9814a1de2603d58b771af08b8805629fbc015383
C20 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.txt | fed01efaa4456bacac211c19f9d74eb912af85506a0e38498e01d3ad6afae9c6
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md | 7cafeb8f3f482e7512023d9fbb2fd59216c3f5cbf84438187e42350af17cadce
C22 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358
C23 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C24 | sha | T5\cl_mainline_private_20261226\loss_split_20261226\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md | 7d7a5c3867867261b89b7425b67ddc3a010306f91015cb4f95cc930ec48f3d0e
C25 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\basis.py | 547520f3f0fd664f3d0b3e0bdd2bea29920d7ad861cbfdcf86ee0e94ea676342
C26 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\basis.txt | a26f5520b8450561c21879c7bc9592b77790ef30afaf93ea176fe6edb10c6381
C27 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\remove_empty.ps1 | 05615c12fa412f371e9ec40c3da8efe73ef8672691db14244ef69a59f2e68e4f
C28 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\empty_preview.txt | ad4c2e55fce9a069aafab0ac5c47dd07167fd34fe1c9f80496b463aafd1a48fb
C29 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\empty_remove.txt | 405b442eeb7a7432ec4e1ade2159657696daadb66cdc4ea0110b47bf3e941170
C30 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\replay.txt | 4759d91dd7a7931549d6763f6fe72bd83d75e43e715062cf86a8b6fad483a070
C31 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\qr_test.py | 23780f53337d91a6acdcda4526bacc6406bd41c339022c0e04680edb28f2936f
C32 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\qr_test.txt | 1d17b18565833e89f5341a3590d315a1a78065223467bdbec0a6ec8c7a9138f2
C33 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\swap_check.py | 3bb21f11dc0148f512441adcb2d47d92b45c2069fde5e60e01fec8d79f510bc8
C34 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\swap_check.txt | bbe4b48d6d7d9cc17f7d1c810181ae2888d586370d861fdd2f15dfafb0cc1aee
C35 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\dep.py | 9d73aaa36973de16d4ee3acad38b57a328b05596f76bc7a59c33e0b5ed577a53
C36 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\dep.txt | b553ed064099d5a258686ed2a326fa295ef9e0375b4bf4e78bc79c5abc8d8631
C37 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\joint.py | e146ab3cc2e2f8aa8c11648b6ac76dcf0418d8384c3e92695cf5064d7df57b72
C38 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\joint.txt | 4c4488ecea05e0d14af1e41dc29352bf602b90ceb0e2a2050e6c4b6b45e907b1
C39 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\anchor.py | 649775f48ff3d118036ec959b7bed6935ab86b1da2af60de8a622d20ab4bfc1c
C40 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\anchor.txt | c933e152c38ff317708adaf5e4fcc39d9d4369099bf9d9a998beb2a236708f90
C41 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\moment.py | 4e0d72f6326064c6806591afb48622aea4f2a9d2fc9bfb96eab2fde56c568641
C42 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\moment.txt | bf79163490b675ba932c3c9e02c9985f10629386e119fc86d634ff0dd81fce5f
C43 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\trace.py | a41a19dc1bd35a1937a348cfca21f1c45e13767d59b9067c3d2c0855e9206f4a
C44 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\records\trace.txt | 34bdc573d7c250f9724f0b13b6bed2896ee6dd70c7d12d36dbe8f66d0b6dda38
N01 | nocode | 本轮操作、负责人授权、接收边界、个人独立审阅范围及记录说明。
N02 | nocode | 本文推导、合成反例的解释、验收建议和拟议行文。
```