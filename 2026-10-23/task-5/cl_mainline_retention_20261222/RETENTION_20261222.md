# Wayformer nuPlan 留出补充计划 v2 独立审阅与五模型证据取舍

Tier 1 - 对研究问题和估计量作独立复核。误判会混淆事后空间与实际策略，文中区分已有证据、拟议统计和未验收的实现。  
Action: none

2026 年 12 月 22 日台北。独立审阅取得时间戳的科学依据和权限。本文无审批、推送、执行或保留效力。审阅对象为 [v2 全文](../cl_mainline_operations_20261222/PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md) 的 57 行，11706 字节，SHA-256 见文末 [C1334]。旧预审稿不作为执行依据。

## 一　给负责人的结论

**我赞成此次限定私有登记，并建议保留每个目标颗的两条描述带。** 负责人已在来源会话批准这两件。已逐字节对照待发目录，只有 v2 计划和 101 字节的 SHA256SUMS。清单只有计划摘要、两个空格、原文件名和换行。计划正文没有逐窗内容，未见需要退稿的科学矛盾。[C1337] 9，[C1338] 10–24，[C1339] 1，[C1342] 1–5，[C1334] 1–57

**核验边界。** 本机 13:09 的检查证明待发两件一致。早前的匿名访问受限和基线相同记录不能证明已经推送。只把经远端读回、摘要相同且核验早于无标签套用的版本记为套用前补充，保留未预览记录。若已越界，按实际时序披露。原会话的登记单另要求核私有可见性、原父提交、仅增两件、独立新克隆逐字节核对。登记单不证明远端已完成。[C1343] 9–15、27–29。[C1341] 1–6，[C1342] 1–5，[C1334] 3–11、57

- **这次值得保住什么。** 供体检验换掉评价残差、重新挑选时还剩多少事后空间。跨颗照搬固定另一颗的赢家，测量这个具体选择能带走多少。两者都不能证明决策时知道该换谁。每个目标颗的入向保留率直接对应跨训练实例比较，给它配两种描述带有价值。[C1334] 26–32、44–55
- **仍须另批什么。** 现有第 13 项止于无标签封存，并限制长期标量。v2 不含真实接标签、私存或向外导出的许可。原构建、核对、前向照原权限进行。缺关键量时等在会丢掉它的第一步，不停已开实验。这里的“先留全”指先打通并实证能写、能读、能配对。真实误差只能在获准评分时生成。[C804] 50、80–83，[C1307] 15–27，[C1334] 9–22、57
- **我修订上一份建议。** [上份补记](../cl_mainline_transfer_20261222/CHOICE_20261222.md) 第 10 行的赶不上就放弃已被负责人新决定取代。共同出手方案在 12:47:01 已封，12:47:43 发构建请求。两项原难度门配对带仍排除。v2 晚于构建，单列补充。不能把构建发出写成完成，也不能把封好的方案写成已得数字。[C1300] 10–14，[C1307] 17–27，[C1304] 11、17–19，[C1334] 3、9
- **目前还有两个研究口径只保留了计算条件。** 校准菜单上界和原生误差余弦分层没有列作本次同进程的指定结果。若日后获准，按现清单可再分析，须标探索性。没有必要为取得这两项的将来计算能力拖延本次时间戳。若要称为事先指定的检验，还得在看结果前单独写定分析，不能以字段名代替假设。[C1334] 3、15–22、26、40、44–49

## 二　照搬的分母和区间

记目标颗为 $t$，其余两颗为 $s,u$。在同一有效支持上，按原窗、录制、车日权重，$G_{s\to t,d}$ 是来源在自己那里按真实改善选中动作、交给目标评分得到的当日均值。$H_{t,d}$ 是目标自己择优的当日均值。令

$$
D_d=\frac{G_{s\to t,d}+G_{u\to t,d}}2,\quad B_d=H_{t,d},\qquad
T_t=\frac{\sum_d D_d}{\sum_d B_d}.
$$

**支持正确时，这个定义有三个可检验的后果。** 其一，两个方向共享分母，$T_t$ 等于两个入向比值的均值。其二，每次照搬都在目标合法菜单内，所以 $D_d\le B_d$，点值至多为一，可以为负。其三，某天 $B_d=0$ 仍可能 $D_d<0$，须保留当天，不能先逐日相除。总分母为零或缺一个方向就不报该目标比。三目标齐才报三比的等权平均，不能用总改善除以总上界替代。六个方向不提供六个独立样本。[C1334] 44–47、53–55，[C751] 58–63

**原文明确了哪一种带。** 六方向分别给改善额两带，方向比仅点值。三个目标各给入向保留率两带。三目标平均仅点值。日带对配对的 $(B_d,D_d)$ 重抽，聚类带对 $(D_d-\widehat T_t B_d)/\bar B$ 作车辆、日期两向聚类。保留原无效重抽和退化规则。两带名义 98.75%，不能当作联合保证、跨架构差的区间或新训练种子的预测区间。供体池跨日复用，日级重抽也不重新生成供体池，读成固定构造下的描述。[C1334] 32、46–55，[C911] 152–174、196–258，[C912] 251–286，[C1301] 68–76

**独立合成核算。** 用五层共百个虚构车日，两个入向改善对同一批日有相反波动。点值 0.375965。配对日带约 [0.37323, 0.37870]、聚类带约 [0.36736, 0.38457]。若把两条入向带的端点平均，会分别变成 [0.33642, 0.41551] 和 [0.32725, 0.42468]。零总分母、恒定比两种例子的带均不可用，后者保留点。此处仅核函数和公式，没有跑生产链。[C1335]，[C1336] 1–9

赢家按换出槽、换入 ID 的顺序破正峰并列，最大不正即弃权。以同一物理动作评分，保留负迁移。五项按接收颗收益表计算，单换入候选另列，来源弃权贡献零。不能按矩阵存放顺序另挑赢家。窗间秩相关和窗内排序分列，后者剔除不足与常数。赚平亏的 $m$ 取本模型 07 开发原生基线的百分之一，绝不借用 AutoBot 的界或三颗平均参照。[C28] 114–115、304、312，[C1334] 44–49


## 三　供体比及旧例的实际问题

**能借用的是构造与时序先例。** AutoBot 的 12 月 8 日报告写明构建与回执完成，00:04 是磁盘记录。补充方案 14:50:02 已推送并另行核验，241 正式套用于 15:08:28 开始。该先例允许把构建后补充与原计划明确分开。它不把任何权限转授给新模型。[C1316] 5–11、91，[C1309] 6–11，[C1317] 28、38–40，[C1301] 9–12、25–30

**供体抽样。** 同一速度层、异车日、供体首选误差严格为正。将受体放入合资格供体队列，按名次距离取最多 20 个，破同距取低名次，有放回抽 20 次。每次按受体首选误差的尺度变换残差，随后在受体菜单上重选，再取均值。换对象菜单空则取零。原生六路含首选。两菜单共用抽号。S3 计算方向与符号，M2 用预测残差映射，这两者均不可代替这里的重新评分。[C1334] 26–32，[C1325] 18、34–36、101–124，[C1324] 170–173，[C1328] 74、80，[C998] 76–105，[C1002] 122–144、176–201，[C913] 184–187

v2 明确按模型内编号。AutoBot 使用拼接的录制、整数时间、中心标识。Wayformer 账本使用规范字典的散列。即使使用相同随机种子，也不能据此声称同窗抽到同一供体。两颗的首选误差排序本来也可能不同。[C1328] 87、393–406、637，[C1329] 150–152，[C914] 44–48、61–65，[C998] 27–35、145–148，[C1334] 28

**旧代码确有过滤差异，本次原数不受影响。** AutoBot 计划的真实侧取当日全有效窗，供体侧取有池窗，历史实现两侧都按有池过滤。已交汇总三颗各有池 4817、无池零、无效速度零。因此保留旧点值。新格若有差异要列两边支持，不足一个必需日时不能删日或填零。[C1301] 37–45、71，[C1322] 48–60、191–205，[C1318]，[C1320] 31–47，[C1334] 32

|供体比，换对象|三颗比值平均|三颗均值之比|证据|
|---|---:|---:|---|
|AutoBot nuPlan 开发|0.7775|0.7764|CL240 第 11、15–19 行，原表主列在右。[C1321] 2–3|
|AutoBot nuPlan 留出|0.771062|0.771091|由每颗差与比复算。原生六路分别为 0.839998 与 0.840068。[C1321] 6–14|
|Wayformer nuPlan 开发|0.712|0.709|0.713 是删除。两种口径分别见 [C1303] 53–61。|
|AutoBot、Wayformer WOMD|0.791、0.732|本表不代填|按各自场景口径。[C754] 22、29|
|Wayformer nuPlan 留出|待收|待收|v2 的前列只有点值，后列另有配对带。[C1334] 32|

留出复算用单颗 $r=\bar H'/\bar H$ 和 $d=\bar H-\bar H'$ 得 $\bar H=d/(1-r)$，再按相同支持合并。只用于这里非退化的已收点值。旧正式读后记录指出补充表的 56 个合并端点均误取逐颗端点平均。本次直接复核供体部分共 16 个，全部重现该问题。当前能恢复的是两种点值，无法从边际区间恢复正确的配对带。另一教训是 AutoBot 留存计划曾列逐动作评分，后续记录明确当时正式入口未写，不能当成今日可读。未据此断言其他阶段绝无副本。[C1311] 60–65，[C1318]，[C1321] 7–15，[C1302] 25、29，[C1315] 33–39

## 四　一次评分能保住什么

|对象|现有程序与不可替代的内容|v2 的处理及待验证项|
|---|---|---|
|供体重选与逐动作终点误差|S3 在主件提交前已清空缓存。每动作三列 ADE 不包含终点距离。[C988] 44–55，[C998] 47–74、107–121，[C873] 7–17，[C902] 14–22|主件成功后才算，事先保证只读输入可用且不依赖 S3。三种指标分别重选。不存逐动作 FDE，今后不能任意重算新的 FDE 对照。[C1334] 11、22、36–40|
|全菜单、含关闭的窗|原生 P7 以原生起点算收益。旧校准全菜单只在 S 实际出手处展开。只留校准起点的误差不足以还原各动作校准后误差。[C996] 118–149，[C907] 90–105，[C908] 12–18、32–47|逐替换保留 $J(C+(V-P))$，不把 C 加到未经减原生的轨迹。需覆盖 S 关闭处，按原顺序核 S 的选中值。空合法菜单与数据缺失分开。[C1334] 17–20|
|六臂和难度门|出手后可能恰好零改善。需保留真实门、去门行、匹配池、可用性和日组，联合键与误差按原序对应。[C913] 160–187、213–241|加入去门版需按原定义区别回退和无效。S 用所选动作的六路及其概率。M2 不拿供体轨迹。两项旧难度门配对区间未在本次授权内，后算须再次获准。[C1334] 9、20、38，[C1304] 11|
|普通照搬与误差方向|照搬需要动作身份及共同支持；平方和另用于 60 维残差余弦。留 ADE 和名次并不能替代平方和。[C1334] 15–22、44–49|逐窗同单位、同坐标、同掩码的两颗原生预测若均可关联，设误差平方和为 $Q_s,Q_t$，预测差的平方和为 $D^2$，余弦为 $(Q_s+Q_t-D^2)/(2\sqrt{Q_s Q_t})$。零范数单列。不得将逐帧平均距离的平方代入。|

**两个最小反例。** 合成一维平移中，原生位置 3，校准位置 2，目标在原点，两个备选世界的替换分别为 +1.5 和 −1.5。原生替换改善都为 1.5，含不动的校准上界却是 1.5 和 0。另一个 30 帧例子，A、B 的平均改善为 3、2，终点改善为 1、3。按平均误差选中再看终点，只能得到 1，终点重选可得 3。开发旧表采用前者。[C1321] 32–37，[C1303] 77

**留存量和风险。** 按三颗的六路前 30 帧浮点载荷代理 18602781552 字节，每动作 1464 字节。设共 $M$ 行、$R$ 条替换、$N$ 个系统窗。四组双精度标量净长 $8(3M+R+25N)$，代理约 0.406–0.409 GB，不含元数据、回读、临时内存和失败保全。不能用这个小数证明评分峰值安全。逐动作误差与轨迹联合有泄露风险，按同级私域处置。实际写入、内容回读和身份互换拒绝需另验。主件与新增项分开记成功，不以任一方替代另一方。[C804] 52、76，[C998] 59–68，[C1321] 38–39，[C1334] 11–22、57


## 五　新推导　为什么值得保住关门处的校准菜单

**以下是读后推导，未加入 v2。** 对同一有效窗，令 $X=J(C)-J(S)$、$Y=J(C)-J(N6)$，上标 $+$ 和 $-$ 分别取正部与损失额，$A$ 是 S 出手指示。$H_C$ 是在本窗的校准菜单上允许停在 C、允许全部合法单换时的事后最大改善。$S$ 实际选出的动作也在其中，所以 $H_C\ge X^+$。新问题是，即使允许直接修正在每个窗事后择优回退到 C，替换菜单还能提供多少新机会。[C31] 43–46、55–58，[C10] 189–198，[C1334] 18、38

$$
\Omega=E[(H_C-Y^+)_+]\ \ge\ p=E[(X^+-Y^+)_+]=E[X^+]-E[\min(X^+,Y^+)].
$$

$p$ 有直接解释。逐窗看答案，从 C 与原 N6 中二选一，再把 S 已选的一个动作加入，事后平均多出的空间恰为 $p$。用 $E X^+=(E|X|+W1)/2$ 和已交同向重叠额就能复算。下表均为按原支持合并的点值推导，单位 mm，末两列是向保守方向显示的界，无配对区间。[C733] 39–45、85–89，[C734] 2–14、28–38，[C1331]，[C1332] 1–5

|已收评估|实际 W2|事后在 C、N6、S 中择优，相对 C|全菜单额外空间 $\Omega$ 至少|净改善 $W1/\mathbb E[H_C]$ 至多|
|---|---:|---:|---:|---:|
|AutoBot WOMD|1.209|50.854|16.057|47.5%|
|Wayformer WOMD|1.445|8.708|4.529|28.7%|
|AutoBot nuPlan 留出|3.794|30.263|9.583|29.9%|

**读法。** 三格的小净差都不能据以断言“直接修正加回退已穷尽单换机会”。即使只把已经选出的动作加给知道答案的裁判，新增空间也超过实测净差。反过来，$p$ 允许逐窗借答案躲开坏动作和改选策略。它不提供如何决定的办法，也不定位共同出手窗或证明对象身份有价值。它是既有损益金额的另一种解释，不能当作新独立结果。[C1332] 3–5

若获准分析全菜单，令 $Q=E[(Y-H_C)_+]$ 表示直接修正超过整个校准菜单的金额。可精确展开

$$
W2=\Omega+E[Y^-]-Q-
\underbrace{E[(1-A)H_C]}_{\text{关门未取}}
-\underbrace{E[A(H_C-X^+)]}_{\text{开门未取得的正收益}}
-\underbrace{E[A X^-]}_{\text{开门损失}}.
$$

证明只需逐窗取 $H_C-Y^+$ 的正负部，再展开 $H_C-X$。后面三项之和等于 $E H_C-W1$。两等权窗，S 均弃权，$Y=(10,0)$。把 $H_C$ 从 $(10,0)$ 换成 $(0,10)$，平均空间、W2 和平均直接改善全不变，$\Omega$ 与 $Q$ 却同时从 0 变成 5。只存菜单均值会丢掉这一区别。公式是事后记账，不能据此下结论说换门、调幅或选对象各造成多少因果收益。[C1331]，[C1332] 6–8

## 六　论文主句、开发照搬及八格优先级

**主句建议。** 在已核的 AutoBot 和 Wayformer WOMD 评估中，更换评分残差后重新择优，单换机会保留比均值约 0.79 和 0.73。直接照搬另一训练实例的事后赢家，平均保留约 0.41 和 0.11。两条策略同从校准起步，实测 S 相对原 N6 的三秒首选 ADE 差额约 1.21 和 1.45 mm，前者原带含零，后者在零上，两者原带上端都低于本格参照。AutoBot nuPlan 留出约 3.79 mm，两带含本格参照。把结果限于这些训练实例、数据和比较对象。供体与照搬支持对事后机会的审计。登记的决策证据仍按 W4、W2、W1 顺序，避免将事后留存率当成部署收益预测。[C734] 28–38，[C754] 20–35，[C1300] 134–138

|模型|WOMD|nuPlan|
|---|---|---|
|AutoBot|保留两基线和照搬。既有 S 门内外量不能还原共同出手贡献。[C1333] 15、26|开发有照搬，留出供体已核。不能混用开发与留出。关闭的评分不重开。[C751] 58–63，[C1311] 60–65|
|Wayformer|直接修正对训练校准的差很小。W2 不能代表相对所有直接修正。[C1300] 136|先取本次补充计划时间戳。开发另核 CL168 与 CL176 实收，留出同次保供体与照搬、校准菜单和共同出手。各量权限分列。[C28] 114–115、142、159，[C1333] 18|
|MTR|核正式与证书、同折校准菜单、实际双门和数值敏感性。供体与照搬按该模型规则。[C47] 283–285，[C1333] 19|模型计划已经签署。“签前”指后续留出许可。单独核本模型查询与换模态，不能照搬 Wayformer 六路定义。开发 07 的 K7 外层未通过，不能当正式结果。[C180] 5–9，[C47] 122–124，[C1333] 20、30|
|NDPNet|在正式首读失去当折信息前核双门、同折校准菜单、所选动作、跨颗映射和汇总。S5 不能替代首读。[C1333] 22、26–27|未纳入。|
|DenseTNT|正在执行的原范围不加项。保留 K6 例外。先看正式主表与可用性，再按另批四组导出，逐项核缺失。本文未使用未收结果。[C742] 227–229，[C1300] 152–161，[C1333] 21|未纳入。|

**开发照搬优先查已有产物。** Wayformer 第一轮已有六方向、三个自身核对及分解的书面依据。开发交付曾逐颗比对 2563170 行和 2915 窗。这证明当时有相应评分，不能证明当前仍能直接读取，也不能替代真实照搬表。宜先核正式回执和现存汇总，缺项再由原会话统筹授权。本轮无获准的该表数字。先定留出方法，再看开发解释。[C28] 114–115、138–142，[C1303] 9–11、67，[C1333] 18

**对三条异议的裁定。** 以下不写成跨架构发现。

1. 两个 WOMD 格的绝对照搬损失为 43.865 和 39.378 mm。Wayformer 只要照搬超过 0.308 mm 就在绝对量上少损失。除以各自原生误差则为 11.58% 和 14.57%，次序翻转。保留金额作规模背景，不以此排稳定性。[C1321] 16–19
2. AutoBot nuPlan 开发的换出、换入两项占自选净上界 93.78%，占少拿金额 84.64%，自身保留下来 55.60%、60.44%。特定配对剩余仅保留 13.41%。宜写六向合并中单项的平均作用有一半多能带过去，配对剩余保留较少。逐方向有正有负。[C1321] 25–31，[C795] 18–24
3. 原生距离均值至少为同权的原生误差绝对差。开发三对下限为 72.83、82.09、95.20 mm，已经全部高于原来能反驳等响应的 25.75、30.81、32.14 mm 界。撤下该格的均值判据。误差余弦分层能作条件描述，仍混有菜单间隙、误差幅度和候选响应的差异。[C751] 58–63、95，[C1300] 113–129，[C1321] 20–24

## 七　复核边界

本次只查本机登记、代码、正式汇总和行政记录，不连站、不读任何逐窗材料或受托私件，未执行实际评分、推送、修改登记或调整任务。没有把并行进展当作实证。旧 CL240 文字报告由用户点名，路径含核查工具保护词，仅按原文第 11、15–19、95–96、250 行人工核对，并在脚本内固定用户给定摘要。未移动原件，文末校验未把该原件作为直接项。[C1320] 1–23，[C1321] 1–5

在 T5 根目录用 Python 3.9.13 依次运行下列本机命令。前两项标准库，第三项使用 NumPy 2.0.2 和 SciPy 1.13.1。输入摘要写入各脚本。已执行结果见 [核算](CHECK.txt)、[校准菜单](MENU.txt)、[合成区间](PAIRED.txt)。[C1320][C1321][C1331][C1332][C1335][C1336]

~~~powershell
python -IB -X utf8 cl_mainline_retention_20261222/check.py
python -IB -X utf8 cl_mainline_retention_20261222/menu.py
python -IB -X utf8 cl_mainline_retention_20261222/paired.py
~~~

SUPERSEDED-OK after_host22.py 同前缀较新的测试件在第 19 行按原摘要调用本程序，仅用作合成故障测试。[C873] 7–17，[C880] 1–21，[C804] 6。

```claims
C10 | sha | T5\cl965_heldout7b_apply_entry\exec\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C47 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C180 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C733 | sha | T5\cl_mainline_five_models_20261222\compare.py | c2f822a5c1b6825e7245b781215e31540761fd963990ab0662c98736fdf61a40
C734 | sha | T5\cl_mainline_five_models_20261222\COMPARE.txt | 53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc
C742 | sha | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | ec37a098b63bba966155e8faaff7a3acd3b69ac9d202f85445633ec15407e7d4
C751 | sha | T5\cl183_seed1_cross_seed_and_slices\REPORT_CL183.md | 12a41cc6ce14e4068220ab16ac2a7b6e7970533ff3b9ef05178c2e6b42c0f085
C754 | sha | T5\cl_mainline_difficulty_20261222\COMPARISONS.txt | 9227ea786e783b0a98e618120ecd7cdfe375b39c17c0da194ce7ef054db5c28c
C795 | sha | T5\cl_mainline_transfer_20261222\AUDIT.txt | 0157d6df29bcd1665d9912583f537b83a84d74bd6e58535953415a38484fdcc3
C804 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C873 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C880 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22_test.py | 949a10e0a8d6b18b781954606c191be2871a4b4564a8b6483956d6fc950e11c0
C902 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\fullpass.py | 35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b
C907 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\adapter.py | a2696fbc189dc4aacefbc2eb9072742ec02dfa782f1165a2c1871e8b7c32d9cb
C908 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\inpass.py | 86ddd6213c4f736973a382b36d06c724a4a2f6d6fc6ed5af70d99a2425de9106
C911 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C912 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_stats.py | fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1
C913 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\actions.py | 84136294ab095864d96de0a991f2441b88b3b287e4b2051a6e1ef894cafecad2
C914 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\bridge.py | 40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d
C988 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\host13.py | a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38
C996 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\p7_pc\p7.py | 5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499
C998 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\r3\same_pass.py | 0ad630ae77707e0c5f335529980bc46bd7364c89400c7f46062609b863aecb7c
C1002 | sha | T5\cl488_projection_sign_core\cl485_core.py | 67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685
C1300 | sha | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | d5deebfd9794f88851c0a197dc1b8c04f83892eae6aa783d8469e07eb078ffdd
C1301 | sha | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 02e6fcfd8e03dd8ecbe0285b2148709e692a2650806547966150adf0db39886d
C1302 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 53a93376c44427fd7f8b9a8a9fb6feefb1c095088f6456f0c628fe0cfb533646
C1303 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DELIVERY_CL1001_SUPP02_FDE_r2.md | fe82a27c10e96d7ad8557035188b50ed551514e48a93cb3023ae37d02e069735
C1304 | sha | T5\cl_mainline_operations_20261222\WF7B_JOINT_SCOPE_20261222_r3.md | cad1b8dc8b11f4f572ae22c510b63c23d4ced43f4f868c371a479abe51513464
C1307 | sha | T5\cl_mainline_operations_20261222\PRIORITY_5_AND_WF7B_20261222_r3.md | 8771d27c2b6a4136fd1c08277f2f58f2e1cd2128b71b690fbe4e849ace2e60e9
C1309 | sha | T5\cl999_heldout_protected_build_prep\GATE_CL999F_APPLY_FORMAL_20261208.md | db2212e3b83ab18f671ec79927397107c3ff1f052a092c8866bca25954307a37
C1311 | sha | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048
C1315 | sha | T5\cl999_heldout_protected_build_prep\SERVER_TODO_7B_LINE_BEFORE_1229_20261211.md | 26d43f0227f7490fc1ddd2b63a77411e50765a5f0188a46d5029101831341e9f
C1316 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 750fae9ae86e30389924f02cbff1b0bc918ee40b221f3916c75470a1696823de
C1317 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\REPORT_CL999F_APPLY_FORMAL_RUN.md | 81ff46cc8762f8fe03199aff9299feebbbe69e750f99c65ad51e438d3ca61f13
C1318 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\a.json | 6e254bba1038fe102a0dced7413b5201bba6494e4835784433d96240ebb1df24
C1320 | sha | T5\cl_mainline_retention_20261222\check.py | b247cd8e592060aa2c8b27819144c2e970e9be13c6208abbce3107e8c9293fa5
C1321 | sha | T5\cl_mainline_retention_20261222\CHECK.txt | 96ba348ede9245151bc54bb95e47d9b924c943d16328ae8da289b284b57e8c73
C1322 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_supp.py | fcf69d61e3104febe242d915baacf0e14608d21d063149fe7b80253724963c5c
C1324 | sha | T5\cl259_direction_prior_selection_controls\code\cl253_core.py | e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2
C1325 | sha | T5\cl259_direction_prior_selection_controls\code\cl240_core.py | 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
C1328 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
C1329 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C1331 | sha | T5\cl_mainline_retention_20261222\menu.py | 0a2c85330e31554773a6d9ac64732254a73124cc72fb74db323241637ee3b7c6
C1332 | sha | T5\cl_mainline_retention_20261222\MENU.txt | 76a21ab7f3f44b38e639e025cee75ce8409d3d1c1bf4830e01a3b297fa1a2f21
C1333 | sha | T5\cl_mainline_operations_20261222\EIGHT_READINGS_20261222_r4.md | 8bea71fd27e56259c955ec8508f6478a047afb78be377697923bcf902e659f64
C1334 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438
C1335 | sha | T5\cl_mainline_retention_20261222\paired.py | 610a681a72af400055ad5edfd0599bd1dec1430d7b955db6ce674ebbfcbafa55
C1336 | sha | T5\cl_mainline_retention_20261222\PAIRED.txt | cf8f266ad5add66f9326451db2b13c74a6d6096c0a0f02ed73592d7f97c10719
C1337 | sha | T5\cl_mainline_operations_20261222\OWNER_PUSH_WF7B_V2_20261222.json | 1cbbbad75c226c215d674efe634a6c1072f964c3ca6edd7c56efbf37e5df03a7
C1338 | sha | T5\cl_mainline_operations_20261222\audit_push_v2.py | 159fec00c325ad709514c3c36891165523c7e0c07713e819f111e7e1257c9c0a
C1339 | sha | T5\cl1330_keyan10\wf\approval22\timestamp_pc01\staging\CL1330_Wayformer_nuPlan_7b_supplement_v2\SHA256SUMS | da402c978ed016b06f453bb3133f894322d26a2b5e44f352bd4d16151fcfee65
C1341 | sha | T5\cl1330_keyan10\wf\approval22\timestamp_pc01\visibility01.txt | 7b6f6e5b1bfe41e88505300afcc990374b744a2796c249d1a22cd6aacf0c50fc
C1342 | sha | T5\cl_mainline_operations_20261222\records\audit_push_v2.txt | 8f14ae35f38012b5259c6774d1f5ae0698842153ae05048adf06382d583553e2
C1343 | sha | T5\cl_mainline_operations_20261222\WF7B_V2_PRIVATE_REGISTRATION_20261222_r2.md | 48f23acb3351eca3333aba4f1466973eb5ecf44457913e84163077d11fea2377
```
