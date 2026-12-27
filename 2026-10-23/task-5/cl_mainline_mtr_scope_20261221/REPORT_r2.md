# 最后一轮外审与主线复核｜把三种解释交给新模型检验

Tier 1 - 若混用事后最优、决策时收益和数值敏感性，会改变论文主句与首次读取的依据。本文供讨论，无执行效力。
Action: none

依据 cl635_skills_release_active。以台北时间注明每项记录的观察点。本轮仅复核已放行的汇总、原登记、程序和本机保存的回执。没有新读真值、受限逐窗记录或私表，没有授权、下发、改动或重启实验。外审只是意见。以下给出我的独立判断。[C35][C59][C156][C170][C194][C271]

**本版更新了 241 的 06 同精度顺序对照进展，代替首稿。** 科学分析与咨询沿用同一批材料。[C308][C319][C322][C326]

**论文上最值得保留的发现。** AutoBot 留出中，按预测难度分层，高 L 组的最低 H/J 仍高于低 L 组的最高 H/J。但在预测最难的一档，三颗 S 每次出手的平均收益都降到了各自低 L 组的约 45%。其中 07 的 S 自身改善减少，相对 N6 的优势却增加。要检验这个解释能否推广，先让新的模型交出原定结果，再看可回答的问题。[C158][C281][C287][C319][C324]

## 一、先决定什么

| 问题 | 我的建议 | 会改变决定的证据 |
|---|---|---|
| DenseTNT 何时可读 | 建议用户现在批准 r4 的条件范围，把实测证据的核对留到发令前，由科研（10）负责。它最有希望先交第三个架构。 | 正控的共同过门名单或实际读者不符、覆盖缺口没有按原合同处理、现场资源不够，均不能启动。[C59][C170][C195][C307] |
| MTR 要不要先算上界 | 已用旧汇总给出 06、07 的数。先审这两颗的机制证据，08 同法补齐。保留读前坐标线，读后把 F 主结果与 C 的敏感性分开交付。 | 上界只保护固定选择和校正下的平均点值。新失配、换选择、原环境缺证和区间跨线不在保护范围内。[C171][C178][C193][C284][C285][C301] |
| NDPNet 要不要等噪声 | 无噪声主读独立准备。优先一次裁定原账可支持的估计对象，并行准备本模型正控。 | 若同一对比混用环境或无法确认同源，沿原条款处理。零幅窗口不能认证全账。[C170][C179][C182][C224][C305] |
| Wayformer nuPlan 要不要补登记 | 我调整此前只留点值的建议。支持补两条直接配对带。先取共同出手窗，再取整批 W-S 对原 N6，已定的登记项和原抽样不动。 | 若无法同次完成、会挤占新架构首读，或不能证实尚未见相关结果，保留原范围。AutoBot 留出不重开。[C17][C157][C186][C200][C270][C283][C319][C324] |

**我会把正文的第三问写成“原规则的优势对替换哪一部分最敏感”。** 在 AutoBot 留出，固定 S 的出手窗改成均匀换对象，和保留动作评分改用难度门，点值后果不一样。尚无依据把它归结为对象身份、门含有更多信息或菜单越大越有效。先给原登记直接比较，再给派生反事实与严格边界。[C43][C156][C200][C283]

## 二、三个新架构各自怎样推进

### DenseTNT｜把人等证据的时间移到正控运行期间

[唯一申请 r4](../cl1330_keyan10/t1/REQUEST_r4.md) 的尾段要求送审前填入 K6 实测。建议明改这个时点。**现在决定允许做什么，发令前再认定证据是否成立。** 下列文字可作为决定的范围，需用户另行确认才生效。[C59][C195]

> 拟仅对原 r4，允许科研（10）在 K6 真实结束后核验采信条件、变更项、两端资源与有效时段。满足已定科学和资源条件即按原入口办一次，实质差异再报。三颗 E8 证据齐全，K6 实收 107 组顺序、正控与打乱、故障检出、双向交叉评分、各组及全序列共同资格、真实退出、耗时与峰值都要核实。记录旧 NO-GO 的具体处置以及实际布局与控制流的差异。T1 特有的真值安慰剂及规定的全预算训练保留在同次执行。[C59][C170][C195][C196][C197]
>
> 另给 T1 新号三颗各一次真值和各一次相应私表用途，32 GiB 进程检查线、70 GiB 作业安排、48 小时总限。原 118 至 241 密文交接先完成，桌面仅负责初始中转，核交接与退出后由 241 自主完成。先收八列，再收 33 列，补表异常保主表。原异常锁号，断联只收原状态。不续用正控次数，不加字段、不调参、不另开常驻或自动重试。[C59][C60][C195][C226]

**时间窗口。** 12 月 21 日 00:52:25，本机收到的 241 回执为 41/107 个组标记，进程仍在运行，未见交还。由第 15、35、39 个标记分别外推，第 107 个约在 12 月 21 日 23:45 至 22 日 01:39。只加训练代理 12–16 小时，落到 22 日 11:45–17:39，另计完整验收、交接、扫描、安慰剂、评分和收表。**争取 22 日下午至夜间，留出跨到 23 日的可能**。标记的耗时可能不均，未通过则没有该日期的承诺。现在最有用的是落实夜间的短时在线交接，不能把这条 CPU 路线的等待归因于 GPU 空闲。[C59][C244][C286][C287][C307][C310][C311]

### MTR｜现有两颗足以算点值界，权限和因果证据另看

科研（10）的通用界与我从 06 全窗比较和 07B 回执复算一致。记每窗动作 $a$ 的 $e_i(a)$ 为 F、C 各按自身 64 路第一名取轨迹后，30 帧欧氏距离均值。$w=n^{-1}\sum_i\max_a e_i(a)$ 对应 W_mm。先在窗内取最大，才允许 S 事后选定哪个动作。动作等权 A_mm 约 0.002 mm，不能代替这个界。这里的 C 为单行对照，C-eval、C-train 指两套输出校准。[C178][C193][C288][C290][C294][C295][C304]

**推导。** 对同一真值，ADE 之差的绝对值不超过输出间距离。若支持、拟合、校正向量和动作索引采用 F 的结果并在 C 固定，加同一向量不改变距离。每个臂的平均 ADE 改变量绝对值不超过 $w$，两臂差至多 $2w$。这个论证不要求预先知道 S 选中了什么。它不允许在 C 上重新选动作或重拟合。查看现有入读程序，F 先固定，C 后算，这使问题可解。[C193][C194][C296][C297][C298][C301]

**可以再收紧。** 原生动作 S0 在每窗第一个位置，所以属于批位置 0 的子集。两份位置统计中，该子集的上集均无首选单坐标差超过 1 mm。全账首选峰值落在 $(0.1,1]$ mm 的动作最多各 93、125 个，记为 $t$。在任意 $r$ 窗上把 S0 的距离相加、仍除以全窗数，得到上界 [C284][C285][C289][C291][C292][C293][C294]

$
B(r)=\min\!\left\{w,\ \frac{\sqrt 2}{5858}\,[0.1r+0.9\min(r,t)]\right\}.
$$

$\sqrt2$ 把单坐标上限转为二维长度。W1、W2、W4 在不可替换窗的增量恒为零，取 $r=3247$。W3 保守覆盖全部 5858 窗。表中取数学实数口径，对已存汇总计算后向上保留四位，单位 mm。未独立认证每个浮点运算的舍入半径。[C193][C284][C285]

| 两种计算的点值差上界 | 06 | 07 | 理由 [C285] |
|---|---:|---:|---|
| 任意两固定臂 | 0.4243 | 0.3693 | $2w$。[C285][C304] |
| W1、W2 | **0.3108** | **0.2902** | 选定动作与以原生为基底的输出相减，$w+B(3247)$。[C193][C285] |
| W4 | 0.1972 | 0.2111 | 两个输出均以 S0 为基底，$2B(3247)$。[C193][C285] |
| W3 | 0.3233 | 0.3372 | $2B(5858)$。[C193][C285] |
| 原生 ADE | 0.1617 | 0.1686 | $B(5858)$。相同过门名单下，若另算 1% 原生尺度，变化至多再乘 0.01。[C193][C285] |

**不能据此提前开真值。** 以上是新推导的充分界。它不改原第 10.3 节第 6 条，也不能把主读增量偷换成已获批的先验界。首选看 64 路最高分，minADE@6 看实际保留六路，概率加权 ADE 才用全部 64 路。后两项按原 5A 实算。即使平均位移很小，若集中在一个窗上，重抽时该窗出现零次或多次都会改变区间。点值界也不保证过门名单不变。[C178][C193][C285][C306]

**与外审的区别。** 外审建议逐窗界，验证了 W2 直接比较两条输出可避免重复计算原生误差。只按峰值和计数，它给 07 的条件粗界 2.556 mm。实物已有 W_mm，不须为收紧它再取逐窗件。若未来同一支持、同一索引下确有逐窗上界 $\beta_i$，同一重抽的界为 $b^*_r=\sum_i m_{ri}\beta_i/n$，其中 $m_{ri}$ 为抽中次数。对重抽主值 $z^*_F$ 分别减、加 $b^*$ 后取相同分位数，可夹住证书端点。已安排直接双算，不增设这道要求。外审担心只有原生 ADE 标量不能重算校准损失，现候选在同一进程内使用 F 留存的目标与选择，另核 C 的键和各自轨迹，能够处理这个问题。候选的合成核验仍不能证明实机已完成。[C193][C285][C296][C298][C301][C319][C324]

**提速靠先审已查到的原因。** 06、07 六例的放大路径已复现，固定分岔层地图候选后，同号最大坐标差均降至 0.065 mm 以内。六例按极值挑选，不能估计对全部 3057 个超线动作的覆盖率。建议立即判断该机制能解释哪些失败、是否还有冲突，保留 07 原 C 退出 1 及末态未知。无需把每个动作逐个重放设为新条件。08 收货后先用既有 W_mm 和位置统计核同类界，位置条件缺失就回到通用界。三颗统一选账、同精度顺序件、资格及原因判断清楚后再走首读。原 F 和敏感性 C 各自的配对带仍须保留。[C171][C178][C254][C261][C264][C299][C300][C301][C302][C303]

**目前的实际依赖。** 训练校正六段闭合。原顺序账使用 medium，新账采用 highest。同精度 O 与 O_CERT 已有专门的授权，只补顺序动作。241 的 06 在 00:50 已提交 2000 窗。01:05 的后续记录显示 O 的 5858 窗、148468 个顺序动作已生产且回读，两段退出均为 0，O_CERT 已启动，整单尚无退出回执。139 的 07 顺序作业在 00:47 的原机记录仍等资源。08 的 F 已完成，C 在机钟 00:03 为 751/5858 窗。按最初两次观测的速度预计 23 日机钟约 01:22–07:38 完算，另计回读。C 完算并不表示三个科学结果都能读。现在就可并行准备父端、正式收表和数值审查。[C188][C256][C264][C298][C301][C302][C303][C308][C309][C326][C327]

### NDPNet｜先界定可以审计的对象

原账可否支撑“这组既存预测上，两个规则表现有何不同”，和“今天按指定环境重现同一比较”，需要的证据不同。**建议先裁定前一个更窄的命题。** 对每颗列主账、训练校准、输入、同一比较两臂的来源和版本能否对应，明确旧构建与精度缺证会进入哪些读数。同一对比若混用环境，原要求先给单环境补救和成本。仅靠今天可用的环境和局部复放不能放行。没有可核同源或明确例外，留缺格。[C179][C181][C182][C224]

已有反例能量出局部风险。N2 的 06 在已比对的口径下，逐窗取最大后的平均界约 0.201 mm，10 行翻转中只有 2 行精确并列。它既非三颗原进程与现环境的全域比较，也不能界定未知构建对所有读数的影响。原 V 管噪声，不是无噪声 T1 的前提。先复用已合成贯通的接收端，处理来源、模型专属 K6 和 T1 许可。原估全量重建约 415–547 卡时，无须把它列为默认动作。MTR 有计算时钟，NDPNet 尚缺科学裁定，目前不能断言谁最后出数。[C170][C179][C222][C223][C224][C225][C305]

## 三、6.9 表真正能加进论文的证据

### 事后余量在高、低 L 两组完全分开

**你的主观察成立。** 在 AutoBot 这批可替换窗上，程序要求每窗恰有 $14L$ 个合法替换，按槽位与槽外对象枚举。L 从 1–26、27–52 到至少 53，对应菜单 14–364、378–728、742 个起。没有在主表另截为固定数量。不同窗的菜单并非嵌套。原生误差 J 和同基准的事后最大改善 H 是登记格值。以下用 $R=H/J$，是读后取两项格均值之比，不是平均逐窗比，也没有用原生 H 作为校准后收益的分母。[C122][C156][C158][C166][C189][C208][C279]

| 种子 | L 低／中／高的 R | 高比低 | 五个预测难度边际 R 相对其算术均值的最大偏离 |
|---|---:|---:|---:|
| 06 | 15.99%／19.78%／29.53% | 1.85 倍 | 5.43% [C280][C281] |
| 07 | 14.48%／20.97%／31.65% | 2.19 倍 | 11.87% [C280][C281] |
| 08 | 17.92%／25.65%／34.33% | 1.92 倍 | 15.85% [C280][C281] |

**比单调计数更强的观察。** 把三颗、五个 P_diff 档摊开，低 L 的最大值 19.5961%，高 L 的最小值 23.6991%，连最接近的两格仍差 4.103 个百分点。对任一侧独立选择非负格权重，只要合计非零，就有 [C279][C280][C281][C286][C287]

$$
\frac{\sum_j w_j H_j}{\sum_j w_j J_j}
=\sum_j\frac{w_jJ_j}{\sum_\ell w_\ell J_\ell}\,R_j .
$$

所以**只改变已经公布的格均值之间的混合比例，不能反转高低两端的排序**。这不保证重新给窗加权时仍成立，也不意味着格内车速、对象构成或交互强度已配平。三颗共享场景，不做 15 次独立试验的显著性解释。[C156][C158][C280][C287]

**对分母选择做压力测试。** 仅作读后稳健性，令归一化强度为 $\alpha$，将 $H/(J/J_*)^\alpha$ 作排序，$J_*$ 是共同正尺度。每对约束等价于 $\log(H_2/H_1)>\alpha\log(J_2/J_1)$。把 30 个相邻不等式求交，约在 $0.7403\le\alpha\le1.6779$ 内都严格递增。取 0.5 时仍有 29/30 个相邻比较及 15/15 个端点比较成立。取 0，即不归一化，端点为 13/15、全程严格递增为 10/15。此处只描述对归一化的敏感性，不能把区间理解成估计出的物理指数。[C280][C286][C287]

### 不应从中删掉的反例

- **存在分母推动。** 07、08 最容易档中，高 L 相对低 L 的 H 分别下降 1.500、0.879 mm，而 J 下降约 139.66、71.33 mm。两处 R 仍上升。因此不能写成“每档可获得的绝对改善都更多”。[C281][C287]
- **实际策略没有相同的一致性。** 在 15 个种子与预测难度组合中，高 L 的 $(S-C)/J$ 高于低 L 有 7 个，N6 对应为 6 个，W2 高于低 L 有 7 个。按日等权的 S 出手率是 7 个端点上升，其中 5 个严格单调上升。N6 有 15 个端点下降，其中 10 个严格单调下降。每次出手平均收益的高档低于低档，S 为 10 个，N6 为 9 个，两者都仅 3 个严格逐档下降。分清端点和单调后，原来那条梯度假设更易被反驳。[C279][C280][C281]
- **最高预测难度仍有用，但只反驳一种强说法。** 该档 S 相对校准的高减低都是负的，分别为 −3.37、−3.65、−8.85 mm。W2 却为 +3.00、+6.26、−11.18 mm。比较对象改变，判断就会改变。[C281][C287]
- **反过来，按已实现原生误差分组，结论可以局部改变。** 另一张已登记的表中 H 的高端比低端大 15/15，R 的端点也为 15/15，但最高实际误差档 W2 三颗都增加，分别 +32.06、+5.02、+14.95 mm，余下四档合计仅 2/12 增加。此处使用真实未来分组，不能当作可部署信号。两张表来自同批窗，不能按两项独立复现计算。[C156][C158][C280][C287]

**建议正文句。** AutoBot 的 nuPlan 留出集中，在预测难度五分位内，合法替换更多的窗口具有更高的原生误差可事后消除比例。两个决策规则的校准后收益以及它们之间的差值均未呈现同样一致的梯度。此结果提示菜单大小和场景构成值得区分，不能单靠这组不同场景判断增加候选的因果效果。[C156][C166][C281][C287]

### 最高预测难度的三组能否同时解释出手和效果

外审指出一个值得保留的反例。我从同一支持的原表独立复核，按原日等权取格内 S 收益 $X$ 和出手率 $r$，计算 $m=X/r$。它是原权重在出手窗上的条件均值，不对出现过出手的日子另作等权。将高减低拆为 $\Delta r\cdot\bar m+\Delta m\cdot\bar r$，横线表示两个端点均值。单位为 mm，两项是同一恒等式的分账。[C158][C189][C319][C323][C324]

| 预测难度 Q5 [C324] | S 每次出手收益，低 L → 高 L | 出手率变化项 | 每次出手收益变化项 | 合计 |
|---|---:|---:|---:|---:|
| 06 | 8.10 → 3.69 | +0.594 | −3.963 | −3.369 [C324] |
| 07 | 19.49 → 8.71 | +3.466 | −7.119 | −3.653 [C324] |
| 08 | 21.82 → 9.85 | +1.740 | −10.588 | −8.848 [C324] |

三颗的高 L 条件收益只有低 L 的 44.7%–45.5%。尤其 07，校准后的平均 ADE 只从 417.037 变为 416.808 mm，H 却从 62.627 增至 141.355 mm。S 出手率从 53.73% 升到 78.31%，自身净改善减少 3.653 mm。N6 在这两格由 +7.268 变成 −2.641 mm，于是 W2 反而增加 6.256 mm。**同一行对照可以同时出现事后机会更多、出手更频繁、S 自身收益更少、相对 N6 优势更大。** 组间平均误差接近只排除了一个简单的均值尺度解释，没有对齐误差分布。再以校准后的平均 ADE 为分母，S、N6、W2 的高端大于低端分别是 7、6、8 组，仍无一致上升。[C158][C319][C323][C324]

**这比单独写某个比例更强，但仍不能识别可用信息。** 令原生预测为零，未来为等概率的 $\pm j$，菜单为不动或移到 $\pm h$，$0\le h\le j$。给出一个对称二元信号，以 $(1+\gamma)/2$ 的概率报对符号。固定 $j,h$ 和信号边际，事后改善始终为 $h$，最优事前改善却为 $\gamma h$。因为信号正确赚 $h$，错误亏 $h$，取 $\gamma\in[0,1]$ 就覆盖整个区间。用这个反例说明识别边界，不声称测出了真实 $\gamma$。原生 H 对应未校准基准，不能直接减去相对校准的策略收益。[C156][C319]

### Wayformer 的两条预测怎样不改口径地检验

原计划第 199、217 行已规定 J、H、P_diff 五分位与该模型开发集 L 切点、边际、空格与抑制。使用 Wayformer 的 $31L$ 与本模型盲切点，不能套用 AutoBot 三档的整数分界。先核可展示、同支持且 J 为正。原表直接派生即可，不用为比值扩大读数范围。[C156][C157][C185]

1. 保留你提供的 0.80 预测，用每颗每个难度档的**高 L 严格大于低 L**计数，目标至少 13/15。中间档不纳入这个命中标准，另报严格三档递增。若已有 $s$ 个成功、$u$ 个未知，只有 $s\ge13$ 才能判中，$s+u<13$ 才能判失，其他保留未知。[C157][C271]
2. 保留 0.65 预测。建议预先把“该颗均值”明确为该颗五个难度边际比的等权平均。若原封存另有指定就沿用原定义。不能临时改成全体 H 除全体 J。三颗都要求五档各在自身均值的 75%–125% 内，缺必要量则该颗不判。两条只算旧结果之后提出的外推，未独核台账时间，不称为原登记终点。[C157][C271][C281]

## 四、门和动作要问不同的问题

### 固定层内幅度不等于难度门必亏

N6 在有合法轴、投影非零且有限时取投影符号，同层步长固定，门看投影绝对值。S 对合法菜单打分。两者分别拟合残差，即使可见特征相同，门输入也未必数值相同。换成难度排序改变了出手集合，不再确保满步与预测幅度相适配。这个机制值得讨论，但小投影并不推出真实条件残差对称。[C156][C157][C208]

**反例。** 令残差为预测减真值，所有帧都沿第一坐标移动 +1。下表每行两个残差等概率，投影符号正确率都是一半。第一例反向时真值偏差主要在另一坐标，错向的 ADE 代价小。相同的投影符号命中率允许期望收益正、零或负。[C286][C287]

| 两种残差 | 平均 ADE 改善 |
|---|---:|
| $(-2,0)$ 与 $(0.1,10)$ | +0.4701 [C287] |
| $(-2,0)$ 与 $(2,0)$ | 0 [C287] |
| $(-0.1,0)$ 与 $(2,0)$ | −0.9000 [C287] |

要由凸性得出非正，在给定决策信息及入选条件后，逐帧残差中心对称是充分条件。也可直接要求零动作已最小化条件期望损失。即使在某些新增窗成立，还得看被名额挤出的原窗。故建议写**在这批留出窗，N6 相对指定难度门的净改善更大**，不能推成 N6 的门拥有更多信息，也不能把亏损说成凸性的必然结果。[C156][C208][C283][C287]

### 对照差需要什么证据

以下以日等权的全体支持为分母，单位 mm。每个 W 门对齐本臂的原始次数，不把两臂强行对齐。A-S 在 S 的门内对所有合法候选的**损失**求均匀精确平均，不是先平均轨迹再评分。令 $X=S-N6$，$T=S-(A\text{-}S)$，$Y_g=S-(W\text{-}S)_g$，各差按改善方向写。[C43][C156][C282][C283]

| 对照 | 系统级 | 录制内 | 可以回答什么 |
|---|---:|---:|---|
| W-S 对 C | +4.335 | +4.716 | 保留 S 的选动作规则，改变选窗后的点值。[C283] |
| W-N6 对 C | −1.071 | −1.337 | 合并点值为负，08 颗在两种安排下仍为正。[C283] |
| W-S 对原 N6，$X-Y_g$ | **+1.805** | **+2.186** | 六个逐颗点值皆正。两臂仍可在不同窗出手。[C283] |
| W-S 对 A-S，$T-Y_g$ | +5.087 | +5.468 | 两种替换规则各去掉一部分后的差，不是独立的主效应。[C283] |

另有两个不能混写的量。若只在原 S 出手窗比较 A-S 与原 N6，窗外差为零，$D_A-T$ 为 **−3.611 mm**。若比较两个完整策略，$X-T$ 为 **−3.282 mm**。两者相差 +0.329 mm，即 S 弃权部分的原 W2。N6 在这两种比较中均保留自己的原门，不能声称测试了强迫 N6 在所有 S 窗出手。[C43][C44][C156][C283]

**有一条现在就能检验的稳健性。** 若 $T$ 和 $Y_g$ 各自的已报边际带同时覆盖，$T-Y_g$ 至少是前者下端减后者上端。系统级的日带与聚类带分别给出 +1.755、+0.744 mm，录制内给出 +2.254、+1.250 mm。相同办法对 $X-Y_g$ 的四个下端都小于零。前者支持比较两种改法的后果，后者不够判定 W-S 胜原 N6。这里是边际矩形的条件推论，不冒充直接配对带，也没有新增显著性结论。[C43][C109][C156][C283]

**为什么不直接用两个标准误之和。** 日层解析标准误可以按三角不等式上界，但原日带为分城市的学生化重抽，不能套固定 2.50。双向聚类是车辆分量加日期分量减车日分量，非正另有回退。它不保证满足三角不等式。举两个车辆和两个日期的完整表，按行排成 $(2,0,-2,0)$ 与 $(0,-2,0,2)$，两项聚类标准误均为 0.5774，差值为 1.6330，大于二者之和，且均未触发回退。[C109][C120][C121][C156][C282][C283]

可分别对三个非负方差分量开方。记两项对应值为 $a_j,b_j$。对差值取 $u_j=(a_j+b_j)^2$、$\ell_j=(a_j-b_j)^2$。不回退时方差至多 $u_1+u_2-\ell_3$，可能回退时再与各 $u_j$ 取最大。用回执自由度 26 的临界值 2.6836，系统级和录制内要排除零分别需标准误小于 0.673 和 0.815 mm。现有安全上界为 1.604 和 1.536 mm。**不能从边际量证成下端为正，也不能判定真正的配对带会跨零。** [C43][C109][C156][C282][C283]

**08 颗相差的 85 窗。** 系统级两种难度门共同选 3015 窗，S 另有 85 窗，日权质量约 0.017627。若全部 +2.334 mm 差距只在额外窗，就需约 132.43 mm/窗。另一个分组的最大条件均值不能限制该子集。举例，85 窗各 133 mm，另外 415 窗各为零，500 窗的等权均值仅 22.61 mm。这个例子只否定平均数充当上限的推理，不是对真实 85 窗的估计。[C158][C208][C236][C238][C283]

**这 85 窗还能再定位。** 我按原排序和计数核对了外审的推断。08 的 Q3 至 Q5 总计 2448 窗，故两条难度门选入 Q2 的分别是 652 和 567 窗。原 S 在 Q3 至 Q5 出手 2064 次，原门与整批 W-S 重合 2478 次，所以在这 652 窗中只重合 414 次，另外 238 窗原门未出手。按这组边际计数，额外 85 窗与原门的交集可以从 0 到 85。用原 S 的条件均值限制它们，连窗口集合都未必对得上。[C41][C158][C159][C162][C208][C236][C238][C323][C324]

### 不用补读也能给的样本下界

外审将此前计算过的 S 最不利收益，改成直接与原 N6 比。我用原分量复核。记 $G_d,R_d,N_d$ 分别为整批 W-S、录制内 W-S、原 N6 当日相对 C 的收益，每日先把三颗等权合并。给一个知道结果的对手每天替 S 选较差的那种难度门。原分配差 $R-G$ 的车日分量 $c_3$ 满足 $242c_3=\mathrm{Var}_{243}(R-G)$，因为 243 个车日各只有一个日值。于是 [C43][C120][C243][C319][C323][C324]

$$
\begin{aligned}
E[\min(R,G)-N]&=\tfrac12\{E[R-N]+E[G-N]-E|R-G|\}\\
&\ge\tfrac12\{2.186426+1.805094-\sqrt{242c_3+(E[R-G])^2}\}\\
&\simeq\tfrac12(2.186426+1.805094-3.262560).
\end{aligned}
$$

用未舍入值，下界为 **+0.36448 mm** 左右。它不保证每一天都胜，也不是总体置信下限。若允许每颗每天单独挑较差的难度门，再把逐颗下界取平均，只得到 **−0.58901 mm**。这时不能保证正值，也没有证明一定会输。更换对手规则、逐窗择优或换成别的难度预测器都不能沿用前一个结论。[C120][C243][C319][C324]

### Wayformer nuPlan 的最小追加范围

我改变了上一轮只保留点值的建议，也调整了起初准备给你三条直接带的方案。**优先把有限的新增比较留给共同窗和整批 W-S 对原 N6。** 录制内和均匀候选的已有对照有独立价值，但不能解开 85 窗带来的问题。AutoBot 已见结果，不能倒填为原始预测。Wayformer 开发拟合已完成，须在留出信息揭示前明确追加用途。只按已有文件确认可设计，不推定已准读。[C17][C156][C157][C184][C185][C200][C270][C319][C324]

1. **共同难度出手窗的配对贡献 $D_I$。** 令 $I_S,I_N$ 为同颗整批 W-S、W-N6 在接真值前已固定的选中标志，$Z_S,Z_N$ 是对应去门动作相对 C 的改善。报 $E[I_S I_N(Z_S-Z_N)]$。窗外差额记零，保留全体权重以及没有共同窗的日子。列各颗交集计数、原权重质量和各自独有数。原配额缺口或必要量缺失则记不可用，空交集不作方向证据。代码已有两份选择与去门动作，仍须确认最终汇总入口能在同次使用，不承诺无需改动。[C156][C157][C186][C319][C325]
2. **整批 W-S 对原 N6 的直接带。** 每颗沿用 S 前置的整批名额，比较完整策略。它回答替换 S 的门之后还剩多少，保留了 S 的原总频率和去门动作，不代表去掉了所有原门信息或节省了菜单前向。如果只能对现有完整策略做配对，优先这一项。[C156][C157][C186][C319]
3. **其余降到适合证据的层次。** 录制内 W-S 对原 N6 和完整 A-S 对原 N6 保留可从原表派生的点值。单凭原表不一定有 $D_A$，不足时 S 出手窗内的 A-S 对 N6 留空。若论文确实要说“只改排序就使同一组窗口上的相对方向翻转”，那时需要这项与同窗原策略差的直接证据，不能靠整批策略带代替。当前不建议让它们挤占两项优先比较。[C43][C156][C157][C283][C319]
4. **不改变原 12 项。** 同次在内存中形成配对日贡献，按颗和同日合并。保持原日带、聚类带、缺格与回退规则，复用完全相同的支持和索引，不改原随机流顺序。作为受 AutoBot 结果启发、对新对比未验证的名义 98.75% 次要描述，分别对零报告，不合成“任一成功即证实机制”。若需增加前向、真值访问、重新开封或会拖慢新模型，原读数照走。[C156][C157][C186][C319]
5. **可被推翻的说法。** 只有共同窗差的两条带都在零上，才说在该交集上 S 的去门动作占优。若整批差为正而共同窗未定，不能排除选窗或名额构成。共同窗正而整批差不正，也不以局部胜利代替部署收益。两者均正仍不能归因为对象身份，拟合器、动作形状、幅度和菜单调用都不同。[C156][C157][C200][C319]

## 五、出数后怎样让解释真正可能失败

本轮给审稿模型的[三份技术说明](STACK.md)区分项目实现、源配置与历史实载证据。技术结构用来确定哪些解释可能混杂，不能从网络名称推断 W2 的符号。下表不增加任何正式输出项。[C170][C193][C224][C272]

| 架构与实际实现 | 已有输出能挑战的解释 | 不能据此认定 |
|---|---|---|
| DenseTNT，PyTorch、VectorNet、M2I 风格折线、二维密集目标打分和 NMS 后六路，主特征 F0-29 | 若 W4 不支持正值，校准后同信息修正有稳定收益的主张受限。若 W2 点值和下端都高，原两架构的小增量印象须收窄。 | 六路本身不能告诉我们是抑制边界、目标重排还是交互信息导致差异。原表不提供这层反事实。[C59][C60][C170][C272][C312][C313][C314] |
| MTR，UniTraj PyTorch CUDA、局部上下文注意力与动态地图候选、64 查询及六路 NMS，主特征 F0-36 | 先观察 F 的原端点和同一支持的 C 敏感性。若变动改变相对零或 Δ 的判断，必须披露计算条件依赖。 | 数值扰动不等于训练种子差异。与 F0-29 的模型比较不能把全部差异归给架构。[C178][C193][C194][C296][C297][C317][C318] |
| NDPNet，PyTorch Geometric 异构时空图、提议与细化、六个 sigmoid 分数，主特征 F0-29 | 在历史来源问题解决后，看正负改善是否仍像另两格一样相消。报告首选规则、过门名单及缺证边界。 | 不能把分数说成已校准后验，不能把零幅复放当作正式定位或无噪声读数。[C170][C224][C272][C305][C315][C316] |

**沿用上一轮的[读前判读表](../cl_mainline_registered_controls_20261220/READ_AHEAD.md)。** AutoBot WOMD 的 W2 点值 +1.209 mm、方向未定。Wayformer WOMD 为 +1.445 mm、有正向支持。两格的上端均低于各自预设幅度。AutoBot nuPlan 留出的 +3.794 mm 两带在零上且含 Δ。论文写清两个 WOMD 模型的条件和单独的留出格，避免先把结论写成跨五架构规律。[C43][C47][C49][C200][C270]

- 保留此前强预测 $W4>0,\ 0<W2<\Delta$。三个新 WOMD 模型只要有一个合格合并点值在区域外，这条全称点值预测就失败。区间判读是另一件事。任一模型 W2 上端达到 Δ，撤回“全部排除该量级”。下端正且点值达到 Δ，报告实质点值正例，不能改称下端也达标。整带负则报告同信息修正占优。带跨零且上端达到 Δ，结论是分辨率不足。[C170][C193][C200][C270]
- 同时报告训练与折内校准、原八列、共同支持和未过门情况。三颗都交代终态，再按合同合并。只一颗通过时不造合并判句。各模型复用相同的 WOMD 场景，不能当三个独立数据集，不用多数票盖掉反例。W1=W2+W4，不能当第二次独立成功。[C59][C60][C170][C193][C194][C200]
- 补表先复核净多改善、净少损失的符号和总和。$d_i=J_i(N6)-J_i(S)$，$A_i$ 为 S 实际出手，$D_A=E[A_i d_i]$，$T_{\rm off}=E[(1-A_i)|d_i|]$。若仅在 S 弃权窗准许事后择优，该类补救相对原 N6 最多达到 $W2+(T_{\rm off}-W2+D_A)/2$。它若仍小于 Δ，就能排除“只补弃权窗即可达到目标”。若超过，只表示可能。空字段、缺格和支持差异照原样保留。[C59][C60][C61][C187][C200]
- 上述三个模型的主表能检验实得增量，不能替代 Wayformer nuPlan 的难度门复制。没有资格的格子既不为机制背书也不算反例。论文仍定位为审计，后续优先接正式结果，不为这些派生分析拖延开读。[C157][C170][C193][C200][C270]

### 外审提出的额外预测与我的取舍

保留外审原话的检验对象，不把它们升级为新终点。若某项没有可用合并值，照记不可评分。它们是看过早期架构后提出的低把握预测，不能用于筛选模型或更换版本。[C60][C170][C193][C200][C319]

| 模型 | 外审提出的可失败条件 | 我的核对 |
|---|---|---|
| DenseTNT | $W2>0$ 且 $h_S>h_N$ | 原补表两项损失幅度可读。若成立，净少损失为负，增量来自净多改善超过额外损失。它没有证明 NMS 导致了损失。[C60][C61][C319] |
| NDPNet | W4 下端正且 $0<W2<W4$ | 两点值条件与一个区间条件，未做 W4 减 W2 的直接检验。只按合同可用结果评分。[C170][C200][C222][C319] |
| MTR | 全场景原生 $H>5\Delta$ 且 W2 上端低于 $\Delta$ | 前项是审稿者另取的量级。缺全场景同支持 H 就不能给联合预测判分。保留原 W 系列判读，不要求为它扩表。[C193][C296][C319] |

### 一次咨询与复算范围

按 [OpenAI 官方模型说明](https://developers.openai.com/api/docs/models/gpt-6.3-astra) 及本次实际回执，咨询使用 gpt-6.3-astra，推理强度 max，输出上限 100000 tokens。2026 年 12 月 21 日 00:43 提交，01:05 收到完整结果。仅一次生成，之后按原响应标识取回。输入 108388 tokens，输出 68224 tokens，其中推理 48407 tokens。依据回执计数，不推算费用。[C274][C275][C276][C278][C320][C321][C322]

- [完整材料](QUESTION.md) 共 341001 字节，含[问题](BRIEF.md)、[三模型技术说明](STACK.md)、登记与程序摘录、已有实际汇总和相互冲突的解释。未附逐窗真值、私表或模型权重。源配置和环境实证分开。[C271][C272][C273][C277][C322]
- [外审原文](ANSWER.md) 与[原调用回执](RECEIPT.json)已保留。[请求与返回核对](CONSULT_CHECK.txt)核原请求、响应与内容摘要。本文复核影响主结论与调度的推导和数值，未重新运行预测器，未对所有文献或现场部署作独立鉴定。外审无权改变注册、计次或放行范围。[C319][C320][C321][C322]
- [分层](STRATA.txt)与[分层派生表](STRATA.tsv)、[配对](PAIRED.txt)、[MTR 上界](BOUNDS.txt)、[分母与时钟敏感性](SENSITIVITY.txt)、[外审新增主张复算](EXTERNAL_CHECK.txt)均可在本目录按同名或相应脚本复核。表以九位小数显示，实际统计取自原汇总。首版检查曾遇实际误差档零出手、以及汇总内同名均值行。现保留条件收益未定义，并只将三颗真实种子计入分层计数，不把均值当第四颗。[C279][C280][C281][C282][C283][C284][C285][C286][C287][C323][C324]

**到此结束旧汇总的外审。** 下次判断依据依次是新证据是否满足科学条件、正式读数是否改变主句、先前提出的解释是否被推翻。已见过的表不再追加一轮模型咨询。[C200][C265][C319]

```claims
C17 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C35 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C41 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\action_rates.json | 6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001
C43 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C44 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10200_10.4.42.241\stdout.txt | d1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf
C47 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C49 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C59 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\gain20.py | 2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a
C109 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C120 | sha | T5\cl965_heldout7b_apply_entry\exec2\postlabel_analysis.py | 37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e
C121 | sha | T5\cl965_heldout7b_apply_entry\exec2\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C122 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C156 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C157 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C158 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\difficulty.json | be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc
C159 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\matching_rates.json | f5a5e0d69176493afefb77605ca382aa04be7bdada43d9800a302fbaff4f1b90
C162 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o10.json | 4a5aa89dd57884e80855490ccc2da6884ce64fc5088c31240bf7998173f6f703
C166 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C170 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C171 | sha | T5\cl1330_keyan10\mt\DECISION_07B.md | bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb
C178 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C179 | sha | T5\cl1305_keyan10_mainlines\readers\READERS_CL1305.md | efd21584f2486bd22c4c6aff6fa27d1e546122b4eff1a5f69c172a73ab23d504
C181 | sha | T5\cl1307_keyan10\OWNER_CL1307.txt | 0e6acc4b40dff48b3f22d258f4c2d7f690867bd9b3dcdda2ceeb1f3559bc3d1b
C182 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C184 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C185 | sha | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C186 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C187 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\executed29.py | c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278
C188 | sha | T5\cl1330_keyan10\mt\CLOSED_241_MT_CL1308_a02.md | c47448c2ca4428649eae307738f921503b080d92d7d7f5f1e115765a536da4b4
C189 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H_02.txt | db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5
C193 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C194 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C195 | sha | T5\cl1329_keyan11\OWNER_RULING_K6_A03_20261219.txt | c0881f690d2e2fe5b96ec958ee51f45275b9268505e10339426a84782632a68a
C196 | sha | T5\cl1330_keyan10\records\layout.txt | c99ed4ca7d7dc557fe831fe467a2352027a5ece5bf435c25043368baeec63ff1
C197 | sha | T5\cl1330_keyan10\records\audit30.txt | 641f90038c5c027f2f23f2a9105c6faa5a1f63ddf83ffab9a3dd8d8b75c8b3be
C200 | sha | T5\cl_mainline_registered_controls_20261220\READ_AHEAD.md | e6978fb701347e6564ccaaf95660a33251f3d02e93f4f0d73948c0a0816b03fd
C208 | sha | T5\cl965_heldout7b_apply_entry\exec\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
C222 | sha | T5\cl1330_keyan10\ndp\receive30.py | 7965694977e1efcec6f67f980d20be2c77e15e90024a28acbe46651018a70e9b
C223 | sha | T5\cl1330_keyan10\records\ndp_join30.txt | ddb040eabb8927d8fee32b1c1ea62d3e863e54ec4e3ca48d2efa66708322bcdd
C224 | sha | T5\cl1279_ndpnet_version\REPORT_CL1279_NDPNET_VERSION.md | d7bf1884e0455774582138915d1bcb10577cfbd86f9758005ddb1f8d216682b1
C225 | sha | T5\cl1290_ndpnet_rebuild_estimate\ESTIMATE_CL1290_NDPNET.md | 1379dc37d1e1f550c4f785e4de33f0ef2773fd34b6b99c78ba5b4ec7ab4b57bd
C226 | sha | T5\cl1330_keyan10\records\join01.txt | 73fbe8fd68da4b2c44627555dd9d1902a04f8324d1f1cd7e5df9ca5295bdbf96
C236 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o16.json | a7bffafeccdc87513ac49803df41f4b9c2d5193cebc66818c701df7e28a0a105
C238 | sha | T5\cl_mainline_registered_controls_20261220\PREFIX.txt | df9e66201d2b7fda7ee12a604c4f45afc180add6dc61adbee6174bccd1be35bb
C243 | sha | T5\cl_mainline_registered_controls_20261220\DAILY.txt | 1c88c893a9ca1cee83c2744983268c52878121c38479eec55b4d8076afe41171
C244 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10286_10.4.42.241\stdout.txt | c1f1dde89b2d8380f0b9c643fa791eebc5ca22d6850f6d9500c43f3fd0d3c045
C254 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_collect04.out | 5b5b0ec35b16206ae44f7e1eabbbd35326b4f4e718dec4d3e2ded1ee0bd75d39
C256 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_after.out | a6ded1b82e4179d21119fd6889c8120d7029645766d45e89c8bbc5c4ce804185
C261 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10235_10.4.42.241\stdout.txt | 19cb222c179cd55baba9628d054dd04a8bb5ebcabced8b76ffd9bf970fe108b6
C264 | sha | T5\cl_mainline_registered_controls_20261220\MTR.txt | 1e3f17e58f038b72057755846e48227676a09641163d392b10e8ba1dba552b24
C265 | sha | T5\cl_mainline_registered_controls_20261220\PRIORITIES_r2.md | e92d4fe713c2e51d6bb552e090b6362154963eddc1f75146db6cafae0713e3eb
C270 | sha | T5\cl_mainline_registered_controls_20261220\REPORT_r3.md | b3bc8d8ca1b615be47a5ea5e871a4cf832ada9454cb5ee3049824f35e0566f12
C271 | sha | T5\cl_mainline_mtr_scope_20261221\BRIEF.md | 6289e1820540205e2512f2a3880bc38a6e51f1a390845b900e4b88428aea5c21
C272 | sha | T5\cl_mainline_mtr_scope_20261221\STACK.md | 4eb44e2589b929954e91c1b32d1deb3af8965f5c0a4c7059810868dd657d3952
C273 | sha | T5\cl_mainline_mtr_scope_20261221\QUESTION.md | 68594d5cfd4509caf178c24dc664d70d95fc4c08fc3fb4b1267589e4462e6eeb
C274 | sha | T5\cl_mainline_mtr_scope_20261221\request.json | 641fa11596703386e01f62d19c46270f1ab653d74c09684f504fa3be8ac05ca7
C275 | sha | T5\cl_mainline_mtr_scope_20261221\SENT.json | f2511cd19e86880b10f3c75c1d70b82d729be6b87ae57ee87296539efd3655ab
C276 | sha | T5\cl_mainline_mtr_scope_20261221\ACK.json | f1862832dc6d12af90383b364615deb1224f7a28768d5be7c2725a6c7d705e3d
C277 | sha | T5\cl_mainline_mtr_scope_20261221\packet.py | 442f5f869a29800ae8135d6bd010072da0b322026f7ccbc4f3d892ddb83baa6f
C278 | sha | T5\cl_mainline_mtr_scope_20261221\consult.py | 73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c
C279 | sha | T5\cl_mainline_mtr_scope_20261221\strata.py | c327a1bbf438372d8bcfbc0215df7f9b1e63376310dab5e61fe607278a7af434
C280 | sha | T5\cl_mainline_mtr_scope_20261221\STRATA.tsv | 85fb40af72e98326da8b3d3c9cd9a228eca772e7b6870d2edeb6419e42490ded
C281 | sha | T5\cl_mainline_mtr_scope_20261221\STRATA.txt | f891e27c27e19aa078d11d029bbb4cd0cf06ad081eecf396301bac1d6a04445b
C282 | sha | T5\cl_mainline_mtr_scope_20261221\paired.py | 95750e4bd3d2c6987b300875d8fcdee06736e240e96a9f017f7d753d5ece9780
C283 | sha | T5\cl_mainline_mtr_scope_20261221\PAIRED.txt | e92caa54ec32f5ef3f9c6359077bba18ed8589bbd9cb0a275e1b6a8abb4cfa1d
C284 | sha | T5\cl_mainline_mtr_scope_20261221\bounds.py | 862cade2cba69e413e3877ce90cb5cdf32c0802e1466242a503e469f637b9fa2
C285 | sha | T5\cl_mainline_mtr_scope_20261221\BOUNDS.txt | d8c590efe4b879b0d4f247c552ce57b6075d3b0c69b772fc380e95140fe76d41
C286 | sha | T5\cl_mainline_mtr_scope_20261221\sensitivity.py | 92aaaad1e16bc4d0131cc53136ab684dc517d7c9e30a81cd9efddb10dec599bd
C287 | sha | T5\cl_mainline_mtr_scope_20261221\SENSITIVITY.txt | 476b0ec12f8864b705fc2df4d8355cb4d84b6f6378ea10329736b1f9cee99d13
C288 | sha | T5\cl_mainline_review_k6_20261219\live241.txt | 9ddd0c5b546e9a7e7bd218dc2dbc9b42006153cc878ca925b90d41c8ddecba02
C289 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10116_10.4.42.241\stdout.txt | b50a63f8f3c5f470fd64c230e327f2ca8de63cddc470073deb7f81f1cf02336a
C290 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\receipt07b13.out | af41d276c08396080a46a56eff52dc62ce8eccec7cdd9de3f2e60b2674f5303e
C291 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\aggregate07b.out | 9f08a3de75ece16b35ca0d23f937128e157fb46ec84fbb6d2ab861dd3e2feea0
C292 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\exception30\aggregate30.py | 04c599bfb9a7bc127db70ded24b4cfe9fda1dbea267135234ba15389392c6cfd
C293 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\exception30\aggregate30.py | 04c599bfb9a7bc127db70ded24b4cfe9fda1dbea267135234ba15389392c6cfd
C294 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\exception30\metrics.py | c923345a3c6ab211bca4dba33e05765594bb2e862333f6ae78d6a018f732f173
C295 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C296 | sha | T5\cl1330_keyan10\mt\primary30\staged.py | 167e690a02cf0d6f8ae328435650be0b002180b56b07d80e92cd189c751e59a2
C297 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C298 | sha | T5\cl1330_keyan10\records\primary30_staged.txt | 8a1874c41ec6499501ce774814f513a03c818b2a77fc7cf030bd0cbedb2168fd
C299 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\receive08\capture08.py | 6921b4dcac72d779e58fb6e668a6a9f611384e241d45cfd69b3c6d86733f704d
C300 | sha | T5\cl1330_keyan10\mt\primary30\after08.py | 2169010be4d04c4be321f70f72044999bba3c40a9556d1286fdd57e83c19d778
C301 | sha | T5\cl1330_keyan10\mt\primary30\BEFORE_08.md | 832e388747e44b6cc834a604246ef59acd49468e37a1cc31be379703fafa17b4
C302 | sha | T5\cl1330_keyan10\mt\primary30\ORDER_HIGH.md | e3216f88cb7dfcb873d9c3f1eceb885f61eb1e10dc7e80fb789e5b7882ea2d1e
C303 | sha | T5\cl1330_keyan10\mt\primary30\OWNER_ORDER_HIGH.md | cbb2d4af1b3b9fc1ffedebf3adc8f334366c72a0b473f23607e683e6d9bfd06b
C304 | sha | T5\cl1330_keyan10\records\order_fixed_top1.txt | d4d58751aebf23e5a56aff9273c20ce36892b04e73b2360a39de187b943d4617
C305 | sha | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 5424ebe38fda90cb16cdc7714e6f12b87cd1d9fa76ff355e703282fd3e24fee8
C306 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C307 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10293_10.4.42.241\stdout.txt | cbe23b1fec1b60b60a268716f3cbb23c371a46d9ae66824439aa9ad6a86c05e5
C308 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10292_10.4.42.241\stdout.txt | 0be4011c95a78a9ddb03d320a1d044601b40a075a464472c63729d8404083af5
C309 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139_collect07_first.out | d63ba005d164a4cb76bd84dab4bacb0074c35c23f7c502e0180c67e3db56d502
C310 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10203_10.4.42.241\stdout.txt | 50383593da99c7b7a7543e64051817f5df651e3115394e07ab105e1748557f7b
C311 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10282_10.4.42.241\stdout.txt | f0d2b4d8d02af31ca90a3f3dc5f7281c78a9ec8fabc7237382d1259992016100
C312 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\densetnt.yaml | b441206f7d45ec9c4158bd74f349c678b64a4ee8660c29f3809cbade8b53737d
C313 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\womd_dense.py | 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09
C314 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\native\utils.py | a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9
C315 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ref_s7\sources\ndpnet\executor\native\predictors\NDPNet.py | 00c9dafdb7d179f7cdaade39804c04fef6c1c5d13e43498e1109b53ffe873d26
C316 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ref_s7\sources\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
C317 | sha | T5\cl187_third_model_candidates\sources\UniTraj\unitraj\configs\method\MTR.yaml | 19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74
C318 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
C319 | sha | T5\cl_mainline_mtr_scope_20261221\ANSWER.md | 2a1405d7fdc066ff1e401c6dd8feb44e98382685d0ab7bc20ad030ea6426ee86
C320 | sha | T5\cl_mainline_mtr_scope_20261221\RECEIPT.json | 402b9f162b639768da63583fdd40e903979326038622a99139ac0ff0170c1509
C321 | sha | T5\cl_mainline_mtr_scope_20261221\verify_response.py | ffe6b3b01492083cd98aa4866aa9a83262e82c2e33ac009e7a9a562dc71d5153
C322 | sha | T5\cl_mainline_mtr_scope_20261221\CONSULT_CHECK.txt | 8193d93c52d656447adb03468ee53f80e9630053d7a3b09ab5596ffeccc68003
C323 | sha | T5\cl_mainline_mtr_scope_20261221\audit_answer.py | fa460dbeb1479576fbf0581bdaacf27a792d5ef29373717c607d93ab2debed4d
C324 | sha | T5\cl_mainline_mtr_scope_20261221\EXTERNAL_CHECK.txt | 7ed5d9add08028adf742983c4fa59c2b914d9846f308a2e7b9872ed3709f3d92
C325 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\bridge.py | 3d1fcfbf2b2d7fcd03abd6c0938c141d24358a4b0491117dd8dfa21ef87be125
C326 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10294_10.4.42.241\stdout.txt | ffce54f9b3a2f24e3f4d471f475ac67e87f08cb6038abd6881d08601ec51a1d8
C327 | sha | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md | 083105e4efa7d1b8d1fa8dffb6ab6456938434a443ad49cda77a799d0750c932
```
