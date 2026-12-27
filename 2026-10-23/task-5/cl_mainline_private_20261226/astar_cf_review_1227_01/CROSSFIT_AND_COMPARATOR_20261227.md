# 交叉拟合以后，怎样分清换对象的方向和直接修正的配权误差
Tier 1 - 将对一个配偏起点的改善当成超过整族，会改变第三项审计的论文句。可在机制判读定稿前调整。〔[N01]〕
Action: none

**结论**　可以在另外四折配权、本折量斜率。它回答“训练出来的起点还能否沿 S 改善”。要回答“调到最好的直接修正能否替代 S”，还要扣掉直接修正自己能追回的部分。上轮两个反例中，换折并每次重抽重配后，双带判正从 265、262 批降到 96、94 批。总体最优处两例都没有有益的共同正步。〔[C03] 第三节，[C07] 24、28、69、75–79，[C46][C47] 10–25〕

**建议先不加实验。** 已签补充 02 的甲回答折外净改善。补充 03 第五版若保留按折对照，已有的两行就能把起点误差和超过修正族的净额分开。斜率留作解释，本文给出一条直接限制假方向的界。MTR 首行另见第五节。本件只给负责人讨论，不改变原件、权限或排期。〔[C07] 28–40，[C08] 37–52、69、78、83–86，[C09] 8，[C10] 10、14，[C11] 15、371，[N01]〕

## 一　按原抽号换折，双带判正降了多少

复用上轮两套合成场景。每批 3,250 个场景，三颗为相同的配对副本。每场景五折之一、两速度组之一，均匀独立。每次从其余四折同速度组求三列直接修正的实系数，在本折算 S 的收益右斜率。全部场景按数目合并。每批做 2,000 次配对重抽，保持原折号，重复抽中的场景不会跨折。分位带与反射带下端同时大于零才算判正。共 300 批。〔[C07] 18、24、28、75，[C12] 66–68，[C13][C14][C15][C16][C46][C47]〕

| 总体最优处斜率为零 | 固定 S | S 随场景变化 | 读法 |
|---|---:|---:|---|
| 同批配权与测方向 | 265 | 262 | 上轮数字逐项复现〔[C47] 10–11、18–19〕 |
| 交叉拟合，每抽重配另四折 | **96** | **94** | 训练和评价均随场景抽号变化〔[C47] 13、21〕 |
| 交叉拟合，重抽时固定已学权重 | 152 | 162 | 未包含重学权重的波动〔[C47] 16、24〕 |
| 直接给定正确总体起点 | 8 | 8 | 合成对照，真实模型没有这一先知量〔[C47] 17、25〕 |

在两个世界分别将总体斜率平移至负 0.5，交叉拟合且重配时仍有 46、47 批判正。平移至正 1.5 则有 296、294 批判正。平移可通过第二段 S 的水平分量实现，未改第一段的拟合。正负控都能测到反应，不能以弱信号命中多来替代误报核查。这里的批数是指定合成世界的结果，不能当真实模型的错误率。〔[C46][C47] 14–15、22–23，[N02]〕

![两套反例的判正次数与配权误差对新场景斜率的影响](crossfit.png)

图 A 为实算批数。图 B 固定训练所得的配权误差，对新场景的两类结果按真实概率各一半精确平均。蓝线是第三节的总体下界。〔[C48][C49][C50][C51][C52]〕

**两种“假”要分开。** 用训练出来的起点做比较，有些改善在新场景也真实存在。把它解释成 S 超过调到最好的三列，这一步才出错。即使没有读到本折答案，拟合误差仍留在起点里。〔[C49] 38–45，[N02]〕

## 二　为什么换成无限多新场景也不够

### 2.1　同一反例的解析答案

沿用固定 S 例。每段十帧，单位毫米。第一段目标位移为 $(200+100T,10)$，$T$ 等概率取正负一，第一列为 $(200,0)$，S 为 $(120,60)$。第二段目标为 $(100,200)$，第二列为 $(0,200)$，S 为 $(-v,0)$。第三段目标为 $(200,100)$，第三列为 $(200,0)$，S 为零。每列在其余段为零。$h=0.1$，$v=60h/\sqrt{1+h^2}$。〔[C03] 第三节，[C13] 64–83，[C15] 1–8，[C48]〕

若每个倍数 t 都容许直接修正重新调到总体最优，剩余 ADE 为〔[C13][N02]〕
$$
F(t)=\{\sqrt{100^2+(10-60t)^2}+200+vt\}/3.
$$
有 $F'(0)=0$ 且 $F''(t)>0$。所以任何正步都追不上总体最优零步。〔[C03][C13][C14][N02]〕

另四折配出的水平位置记作 $200+100d$。可复制部分 $0.6X_1=(120,0)$ 恰在三列空间内，从 S 中减掉它不会改变允许重新配权后的 $F(t)$。但它能改变固定起点的斜率。记 $q_+=\sqrt{(1-d)^2+h^2}$、$q_-=\sqrt{(1+d)^2+h^2}$，对完全独立的新场景，剩余方向和完整方向的收益斜率依次为〔[C46] 28–41、72–75，[C48][N02]〕

$$
Z_\perp(d)=10h(1/q_++1/q_-)-v/3 ,
$$
$$
Z(d)=Z_\perp(d)+20\{(1-d)/q_+-(1+d)/q_-\}.
$$

第二项是奇函数，左右配偏会抵消。第一项是偶函数，且在零点附近有〔[C46][N02]〕
$$
Z_\perp(d)=10h(2-h^2)(1+h^2)^{-5/2}d^2+O(d^4).
$$
即使把能由第一列复制的分量整段扣掉，一阶敏感性已经消失，二阶项仍偏正。此例中低曲率使 d 本身很不稳定。直接残差化能消掉列的线性重合，不能消掉残差归一化随起点变化的效应。〔[C03] 第 3.4 节，[C46][C48][N02]〕

| 训练配偏 | 原 S 在新场景的斜率 | 扣 0.6 倍第一列后的斜率 | 直接修正自己还能追回 |
|---|---:|---:|---:|
| $d=+0.8$ | +0.956 | +3.037 | 0.273 mm〔[C49] 4〕 |
| $d=-0.8$ | +5.117 | +3.037 | 0.273 mm〔[C49] 4〕 |
| $d=0$ | 0 | 0 | 0 mm〔[C49] 5〕 |

再固定训练块大小为 1,300，逐项枚举正号数的 1,301 种可能，用二项概率加权。即使新场景数无限，原 S 的平均斜率仍为 **+1.416 mm/单位倍数**。左右配偏造成的水平项均值为零，其余部分留下来。这个固定块大小的计算与上一节随机块大小的模拟分开。〔[C48][C49] 6–9〕

### 2.2　这甚至能产生真正的折外改善

固定共同倍数为 0.05，只作合成例。300 批分别用四折学出的起点，分别计算实际留下一折与新场景理论均值。两行的第二列比较已学起点，末列比较各自所在分布的三列最优。全部按十块汇总后再记一批。〔[C48][C49] 17–18、38–39〕

| 评价范围 | 原 S 多降的 ADE | 直接修正还能追回 | 扣完净额 | 改善为正的批数，扣前 → 扣后 |
|---|---:|---:|---:|---:|
| 实际合成留折 | +0.042 | 1.049 | −1.007 | 298 → 3〔[C49] 17–18〕 |
| 每组按独立新场景总体平均 | +0.043 | 0.126 | −0.083 | **298 → 0**〔[C49] 38–39〕 |

这里各数先用未舍入值计算，表中单位 mm。第一行允许直接修正事后适配有限样本，会多吸收噪声。第二行用已知总体分布和等块权，根本不存在评价抽样误差。仍有 298 批在训练起点得益，说明“在新场景能改善”和“同一直接修正族做不到”确实是两个可以分离的问题。〔[C48][C49][N02]〕

## 三　给配权误差能造成的假方向一个上限

以下所有平均、拟合与下界都必须相对同一个分布和同一权重。可以全是本批经验量，也可以全是总体量。混用就没有这里的保证。以 X 表示按颗、折、速度组分开的三列，$\hat r=u-X\hat\beta$ 是其他折给出的起点残差，$B_c=E\|\hat r\|$，$R_F=\inf_\beta E\|u-X\beta\|$，$L_F\le R_F$ 为有效下界。记 $\delta=B_c-L_F$，单位是毫米。这里的 $B_c$ 可以来自实系数交叉拟合，也可以直接取已签的折外底 B，两种起点一般不同。〔[C07] 28–29、39–40，[C08] 37–52，[N02]〕

### 3.1　最省事的办法是按误差扣

给定任何一个训练端已决定的组合，损失为 V，则〔[C07][C08][N02]〕
$$
\underbrace{(B_c-V)}_{\text{相对学出的起点}}
-\underbrace{(B_c-L_F)}_{\text{直接修正最多可追回}}
=L_F-V\le R_F-V .
$$
严格为正，即排除“同一批窗、同三列、同样的分块，只重配就能追平”。如果只看本批，这是确定性比较。负值或含零时，既可能没有增量，也可能对手多占了事后适配的优势。不能用它宣布直接修正够用。〔[C07] 39–40、82–85，[C08] 69、78，[C48][C49][N02]〕

当 $B_c=B$ 时，上式就是甲减去修正族可追回金额上界，结果对应第五版已有的按折对照。V 里的 S 权重允许按组变化，所以胜出支持这套组合，不能自动翻译为同一共同倍数的总体方向。反过来，若 V 确为所有块在三列上加同一正倍数 t 的 S，则 $(L_F-V)/t$ 还是这批窗最优起点收益右斜率的下界，由最优损失对 t 的凸性直接得到。〔[C07] 28、39–40，[C08] 42、47–52、69，[N02]〕

### 3.2　若一定要讲方向，可以给出一个有量纲的界

设 $\hat z=\hat r/\|\hat r\|$。任取可复制部分 $Xc$，令 $s=S-Xc$，$Z_c=E\langle\hat z,s\rangle$，$M_c=E(\|s\|^2/\|\hat r\|)$。先假定各帧非零且 $M_c$ 有限，若零残差帧上 s 非零，保守地将此界视作无信息。对于最优点允许再配权时的共同步收益右斜率，独立推得〔[C03] 第四节，[C07] 46–53，[C48][N02]〕

$$
\boxed{\quad Z_c-\sqrt{2M_c\delta}\ \le A^*\le\ Z_c+\sqrt{2M_c\delta}.\quad}
$$

证明。取任一最优对偶方向 $z^*$，其每帧长度不超过一，且对每块三列正交。于是 $E\langle z^*,\hat r\rangle=R_F$，并且〔[C03][N02]〕
$$
E\{\|\hat r\|\,\|\hat z-z^*\|^2\}
\le2 E\{\|\hat r\|(1-\langle\hat z,z^*\rangle)\}
=2(B_c-R_F)\le2\delta .
$$
由于 $E\langle z^*,Xc\rangle=0$，对 $\hat z-z^*$ 与 s 用带权柯西不等式即得结论。它对每个最优对偶解同时成立，故也覆盖决定右导数的最小投影。取 $c=0$ 就不必多拟合。若 $M_c$ 很大或起点配偏，这条界会很宽。〔[C03] 第四节，[C48][C49][N02]〕

这个推导给原先的投影界增加了一个可核的量。比较斜率时，不能把配权还能追回的毫米直接从斜率里减去。应从投影里扣 $\sqrt{2M_c\delta}$，或者直接改比实际 ADE。上例 $d=0.8$，$Z_c=3.037$、$M_c=30.280$、$\delta=0.27346$，扣项约 4.07，因而无法证明额外方向。〔[C49] 4，[N02]〕

在固定 S 例中先去掉 $0.6X_1$，将真实最优斜率分别设为 0、1.5、6，按同一批训练权重验算。下界在已知总体上报正的批数依次为 0、300、300，本批经验下界报正的批数为 4、16、211。**总体界与样本界的目标不同。** 这组数说明扣除有代价，不能用 4/300 声称控制了错误率。〔[C48][C49] 22–33、43–56〕

## 四　建议如何进入论文

**保留甲与按折对照，不把交叉拟合斜率升为总体方向的裁判。** 补充 02 第九版第 47–52 行已规定，评 a 折时，训练用的 f 折特征须排除 a 和 f。直接拿普通折外文件中另外四折的成品凑训练集，其他折的模型可能已经看过 a。若沿用已签路径，可解释现有折外底处的斜率。另换成无符号限制的训练权重则换了起点，不能当作原甲。〔[C08] 37–52、69、83–86，[C07] 28–30，[C09] 8〕

若主张要推到新场景，可利用一个有利的单侧关系。固定某训练折集合，设 $\beta_P$ 是其真实新场景分布下的最优直接修正，V 为训练端定下的预测策略。每份独立评价样本上，分折最优误差减 V 不会超过固定 $\beta_P$ 相对 V 的配对损失差。每次重抽也一样。于是对**正向**胜出的要求比与该固定对手比较更苛刻。若固定比较本来就有有效单侧下界，同抽重求最优后的相应下端可以保守使用。此论证只沿一个方向，五折训练集重叠、数据驱动的分层和未重训的重抽仍需单独说明。不能据此许诺总体覆盖率，也不能把几个折当成独立重复。〔[C07] 39–40、82–85，[C08] 78、83–86，[N02]〕

两个层次的建议写法如下。〔[C10] 10、14，[C11] 15、371，[C08] 69、78、83–86，[C07] 75–85、91〕

- 若甲的配对带在零以上，可以写在指定训练方案的折外比较中，加入本窗替换并重学权重有净收益。若有效的按折对照也过线，再写在这批窗上三列直接修正按块事后重配仍没有追平。〔[C07][C08]〕
- 若只有交叉拟合斜率为正，写从学得的起点沿 S 有局部改善迹象。对最优修正、先验外信息和部署收益不作推断。若只剩本批有限步下界为正，限定本批、所给倍数、所给修正族。〔[C03][C07][C08][N02]〕

## 五　MTR 全窗主对照的独立复核

**支持减少现场往返，保留先核身份再按缺项计算的顺序。** 我核到原保管岗较本轮引用更晚的一份首行本机交接，第 5、9、14–20 行明确范围是候选、只读请求和合成验算。它不提供 MTR 的真实点值与带。以下意见限程序和文稿，不能作为站端依据。〔[C01] 5–9、18–31，[C02] 5–9，[C04] 15–25，[C05][C06][C36] 5–12〕

**1．联合汇总为何给不出这一行。** 逐颗入口由 three_r3 第 40 行进入 main 第 50 行。native 第 130–133 行用原生量与抽号前 2,000 行先制统计表和过门判断，之后第 144–150 行才求各臂。staged_r11 第 190–199、441–456 行把统计表头与各臂数组分开。联合恢复在第 371–378 行从该项取回表头里的表。联合出口由 joint41 第 34–41 行到 mtr_sink40 第 124 行，再到 fields31 第 72–89 行。附带原生项与四端点证书配对均无全窗 S 对带门 CG 的直接配对带。〔[C37][C38] 50–80，[C41][C23] 190–199、371–378、441–456、569–595，[C25][C26][C27][C28][C29]〕

**2．清点请求确有固定返回值。** inventory27 第 65–106 行会校验身份、门、统计表名和附表结构，并核 H 及抽号元信息。第 107 行的主对照状态写死为未从登记字段识别，接收端第 16–21 行也要求同一字符串。故成功返回不会发现目标数值。结构不符仍会停。它可以核原件身份和 H 的可用性，现有请求不导出 H 数字。不能把固定返回值当成实地遍查过每一个嵌套字段。〔[C17][C21][C06] 15–16，[C22] 465–480〕

**3．先交首行还要分清先算与先返回。** first27 第 99–129 行先构造所有共同可用臂、全部窗和可换窗的差及抽次，再从中取全窗 CG。第 132–139 行可不接余表生成器，但仍经过前述计算。数学口径对。若希望余臂或可换窗的成本和故障都不拖累首行，最小计算对象是全窗、带门 CG、按原序的过门三颗及原 20,000 抽。保留身份和 W2 核账，首行成功后让扩展步骤复用结果。是否值得拆这段，尚无实测耗时。post27 的全窗点计算路径不能替代配对带。〔[C18] 53–139，[C24] 108–114，[C30] 112–121、271–298，[C31] 71–74，[C39] 179–204〕

**4．CG 列与重抽是两个核对。** W2 只涉及 S 和 N6，即便换错 CG 仍能完全一致。候选已有整件摘要、按列名解码、关门等于校准、动作位及计数等检查。对照合成例原值时，check_first27 第 93–98 行另从已知公式直接按索引展开，原输出第 28–32 行逐抽差异数为零，另列了换 S 与 N6、错抽号、端点偏一位的反例。算带的独立合成核对已有覆盖。〔[C18] 53–112，[C19][C20] 15–32，[C22] 503–545，[C28] 7、23–27，[C30] 128–155，[C40] 28–48〕

若再核 CG，最有用的是按来源表头独立定位带门 CG 原列，逐颗与配对程序实际采用的列核同序同值，并以只把 CG 选择换成不带门 C 的合成错误验证。逐抽对照用已核原序、原次数和全窗分母，不能把 2,000 行前缀或两个边际端点相减代入。用相同列映射重复算两遍，仍排除不了共同拿错列。本次点名材料未含你所述两条新核对的独立成稿，不假定它们已被采用。〔[C18][C19][C20][C22][C24][C29][C30][C39][N02]〕

**5．排期判断。** 已批第二版要求先核已有汇总再补缺，原统筹单第 9 行还明确清点、补算分步核收。若后续同意合并，可在一次经审的现场时段保留两段授权与检查，行政身份不符即停。无需为固定字符串专做一次取数。原速度停报记录写明不重跑，修斜线及复跑应按该单处置，与首行分开。此处没有转发、合并或恢复指令。〔[C04] 15–25，[C32] 11，[C33] 11，[C34] 5–13，[C35] 5–9，[C06] 13–16〕

**6．会改变的论文句。** 全窗直接配对带下端严格大于零时，可以写 MTR 在这一支持、这一普通配对口径上领先 CG。要沿用旧表的同族同时判读，还要等实有臂族的同时带。普通带单独为正不能填成第二个同标准胜出的模型。〔[C01] 9、26，[C04] 18–25，[C05] 9–12，[C10] 10、14〕

## 六　证据范围

第零步先核八份相邻回执、十六个文件的摘要，另核清点与验收所列二十个文稿、行政记录和程序的摘要，其中三份统筹原文同时核相邻回执。四条程序依赖及原生入口沿已点名调用补读。使用 research-core、research-analysis，活动规范、技能与 v6 工具摘要列在本地记录。本轮为科学讨论，未重验生产入口。〔[C42][C43][C44][C45][C37][C38][C39][C40][C41]〕

- 原件与背景。C01–06、C32–36 为本机交付和权限文字。C03、C07–12 为科学前提和背景，台账使用历史快照，未重开在线台账或预测。C13–16 为原反例。C17–31、C37–41 用于首行、来源与配对路径，按上述行段核读。没有检查服务器、保管目录、逐窗原始件、标签或首行真实数值。〔[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16]〕
- 复算。C46–49 为两个本机独立脚本和输出，分别按原抽号重配及以另一种求解表达核对点值和界。C50–52 为图和绘图依据。各脚本从 T5 根目录用 Python 的 -B 选项运行，版本和种子随输出记录。仅合成数据，不是模型读数。〔[C46][C47][C48][C49][C50][C51][C52]〕
- [本轮输入扫描](records/trace.txt)取本线程第 18064–18347 行，共 36 次工具输入，第 18131 行四次词法命中均是 crossfit.py 第 72–75 行的分母变量名。截点后补核已列文件与输出、写独立审阅稿并做本机文证核验。新目录中另有一行 diagnostic 脚本位置说明，未作为程序运行。未改源程序、实验、登记、签批或台账。〔[C46][C53][C54][N01]〕

SUPERSEDED-OK INVENTORY_SCOPE_FIRST.md 本轮原岗首份清点，只核程序结构。〔[C01]〕
SUPERSEDED-OK RECEIPT_S_CG_INVENTORY_20261227.md 对应统筹核收范围。〔[C02]〕
SUPERSEDED-OK SIGNED_BANDS_REVIEW_20261227.md 上一轮反例和原定义，作为合成交叉验算的起点。〔[C03]〕
SUPERSEDED-OK NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md 负责人已同意的第二版，限对照范围和口径。〔[C04]〕
SUPERSEDED-OK PLAN_SAME_SCOPE_27.md 本机合成验收计划，核覆盖范围。〔[C05]〕
SUPERSEDED-OK FIRST_PAIR_HANDOFF_27.md 较清点晚的首行候选和合成记录。〔[C06]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r5_THREE_TABLES.md 补充 03 第五版审议稿，核判读。〔[C07]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 补充 02 第九版原口径。〔[C08]〕
SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 原签字范围。〔[C09]〕
SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 历史主线与主对照依据。〔[C10]〕
SUPERSEDED-OK LEDGER_SNAPSHOT_20261225.txt 历史台账 H4，未作今天的状态依据。〔[C11]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版主体，用于支持和分母。〔[C12]〕
SUPERSEDED-OK direct_loss.py 上轮反例的原脚本或输出，核同一批次。〔[C13]〕
SUPERSEDED-OK direct_loss.txt 上轮反例的原脚本或输出，核同一批次。〔[C14]〕
SUPERSEDED-OK two_bands.py 上轮反例的原脚本或输出，核同一批次。〔[C15]〕
SUPERSEDED-OK two_bands.txt 上轮反例的原脚本或输出，核同一批次。〔[C16]〕
SUPERSEDED-OK inventory27.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C17]〕
SUPERSEDED-OK first27.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C18]〕
SUPERSEDED-OK check_first27.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C19]〕
SUPERSEDED-OK check_first27.txt 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C20]〕
SUPERSEDED-OK receive27.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C21]〕
SUPERSEDED-OK check_records42.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C22]〕
SUPERSEDED-OK staged_r11.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C23]〕
SUPERSEDED-OK common41.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C24]〕
SUPERSEDED-OK joint41.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C25]〕
SUPERSEDED-OK mtr_sink40.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C26]〕
SUPERSEDED-OK fields31.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C27]〕
SUPERSEDED-OK dual.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C28]〕
SUPERSEDED-OK joint.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C29]〕
SUPERSEDED-OK post27.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C30]〕
SUPERSEDED-OK b2_item4_03.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C31]〕
SUPERSEDED-OK OWNER_MTR_SAME_SCOPE_R2_20261227.json 本轮依据的原答与分步范围。〔[C32]〕
SUPERSEDED-OK OWNER_S_CG_PRIORITY_20261227.json 本轮依据的原答与分步范围。〔[C33]〕
SUPERSEDED-OK DISPATCH_MTR_SAME_SCOPE_R2_20261227.md 本轮依据的原答与分步范围。〔[C34]〕
SUPERSEDED-OK START_INVENTORY_S_CG_20261227.md 本轮依据的原答与分步范围。〔[C35]〕
SUPERSEDED-OK INVENTORY_S_CG_FIRST_DESK_20261227.md 本轮依据的原答与分步范围。〔[C36]〕
SUPERSEDED-OK three_r3.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C37]〕
SUPERSEDED-OK main.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C38]〕
SUPERSEDED-OK deep_02.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C39]〕
SUPERSEDED-OK fixture27.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C40]〕
SUPERSEDED-OK native.py 首份交接所涉程序、绑定依赖或合成输出，限本次核对。〔[C41]〕

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\INVENTORY_SCOPE_FIRST.md | 07e428256232530d2aacbf5aee0c3bf8de930e59959f0faa671df0a8bd10e251
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_S_CG_INVENTORY_20261227.md | 98dcf825f9deacd3676d7bd53e26f97089332fe2ec4f1795c72a97ef74b2a079
C03 | sha | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\SIGNED_BANDS_REVIEW_20261227.md | 3b1c1acde5922fdf05f18a0a957874ea5942266918c1f38fa16703a32c6d7714
C04 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md | cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\PLAN_SAME_SCOPE_27.md | 8c00c529ec6eb2fd9717e1781468a22009b1e125557c402ce817d2f8b623bbfc
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\FIRST_PAIR_HANDOFF_27.md | c23c807576b00887d3a153a5445e0ea2d8952fc633b13050cc4e83f26310335e
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r5_THREE_TABLES.md | be7d895417dd7d02b0892786917e2ba3c7a29eea5ee5a6ae685d20c9d193bb58
C08 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C09 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C10 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C11 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C12 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C13 | sha | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\direct_loss.py | 2c662013465f6c5cbd434400b72c0a46af3c0af0830bea1b46c29d17e05ee42b
C14 | sha | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\records\direct_loss.txt | 9b21a592108190ce1bd7432e4c9ef948a44b68dc9107d0812952eba3ab57234d
C15 | sha | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\two_bands.py | 892a51d726afccabbb5861967c8462424111eb43a8a9873440e97e3c321480e1
C16 | sha | T5\cl_mainline_private_20261226\astar_r5_review_1227_01\records\two_bands.txt | 7c602a4360383ebd4b3f2f42278fa5527e9efb6ebd934cdc2f3217cf6bc81fdb
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\inventory27.py | eacd605c7e4dfee3805a9ffcc3c2c13bc85957ae3d67c99e901ebad2cbacaaa3
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\first27.py | 120435523ed9eee2d7087b3ffc4fc154968afc3a5e0573e4ad14f164a3ed0996
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\check_first27.py | 435968923cf86643dd67b5c186429e95eba001c7190964cf4445f68a288cc7a4
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\check_first27.txt | e73880a18b8ba046b943b6f22b39b968bfa93e2abb6a60d206e0b40c8c6277b6
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\receive27.py | fbbadd11f7cd22340f45d01b0cacb187df8bfceb5f7af2fa93ad24ff942d0dd3
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_sink40.py | 711fcaa7b14664335e8112d39c1885d853643e866ea68ac3fb6309ac5089874b
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fields31.py | 9afe86357372a422dd013dca13798efc6e5d9b4ae5d1f3ebab5d214d6af74649
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C31 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C32 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_SAME_SCOPE_R2_20261227.json | 3b252be85ec5586deb168b917a0b594f9636814b3745eccb8209a0cf7030459d
C33 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_S_CG_PRIORITY_20261227.json | 396d5f8bdcb0f6e7e1f47c715950efb5a885a8e147c152dd25875f31ff6932fa
C34 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SAME_SCOPE_R2_20261227.md | cc6ae07b35154a18c275a56a91fa9931796a4736d0fbc0c6e1fa07947f7dc41c
C35 | sha | T5\cl_mainline_coord_resume_20261226\takeover\START_INVENTORY_S_CG_20261227.md | 966a0dd8a86142ae499977a00f750bc46ffbd931dc789149ebc2f8d36929d5fa
C36 | sha | T5\cl_mainline_coord_resume_20261226\takeover\INVENTORY_S_CG_FIRST_DESK_20261227.md | 020e9e1a0ce3ab63333e15721e7268a18ed40e232324f068859c38e7bbf3b7ee
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\three_r3.py | 2c4fe68a642d48f90eb33d36923db20a8570bb67cb66a217a8c5d50102da8d38
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\main.py | 24590e6f85e782bc565773afa6779db4c28625420f0e5db04554a4ce28e6f4c5
C39 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\fixture27.py | 1ff77d096cf6cbf8844a19021aaf36b74965e55b4cb38d189dd6cdc585f4e484
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C42 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\intake.py | 47a2dde6a224d77d6938c8c01fa7728531ec512784fbeae6d7a34f53b66849bb
C43 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\records\intake.txt | a309af50f6369eb059ac539e50e8c0c962b3ca4c0be0f61ac60bde76e219f39b
C44 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\mtr_sources.py | cbd9b2d0691b8ea39b669828cc3eef260edcc84fd0b70a93605be66469533730
C45 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\records\mtr_sources.txt | 2dee156e0fccfb1653e109c7cbf3faf340940e9fbbfa494ea848ee176f638fef
C46 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\crossfit.py | 55209eed83871ef6774375243688c58944826b2ad389d60a1b674c1886ea81e2
C47 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\records\crossfit.txt | 519d161beed4e0cb4176f65dc6ecc0a1050d26833865a7cba6559f2bd8f29f96
C48 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\certificate.py | be7532c596f431ecae5d7ba286adc24fa3214e74dcad3db12525819a6c8eb3d7
C49 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\records\certificate.txt | 8c87327ed61c85c43bb4c8acfb9ec6c3a65e4e1cd3ab1c2d2e0e755f9cff4597
C50 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\chart.py | 35c6491be6348c1387bc28f346c16431b6e67d5ce9e2f7b3f2ebcc1b53dbece1
C51 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\records\chart.txt | d38db93171ea8d207f2ad148e14bbab84cc7d4f5b9a8cb54f403eb0285f1a557
C52 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\crossfit.png | 94a4f81ea7e6b5943ec21651f0e752d853937f1ed904b6a40d156b6390516cf5
C53 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\trace.py | 90f109eac6268c8fb86b2f9cc69b682c00a86c9eb2aa973813384d9e9e0e58c3
C54 | sha | T5\cl_mainline_private_20261226\astar_cf_review_1227_01\records\trace.txt | 704d457d21f25f1ebc59bd87e83797dcace8efb500671f7f26fc3b06706f654c
N01 | nocode | 研究意见、权限边界和审阅范围。
N02 | nocode | 独立推导、合成反例的解释及科学建议。
```