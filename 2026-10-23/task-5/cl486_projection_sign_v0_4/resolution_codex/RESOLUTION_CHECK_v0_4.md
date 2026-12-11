# CL486｜v0.4 冻结前解决核对

**主量 L 的定义、三颗开发集的整数验收和 1 mm 主格的计数自检成立。当前稿仍须修改。** §0、§3.2 把两个遇到零投影就不同的统计量写成了同一个数。绑定代码给出的一个合成亏损动作已有约 414 mm 的误差增加，而投影严格等于零。在含该动作和一个增益动作的样本上，L = 0，按正文定义计算的本窗 Youden 指数为 1。两种实现会给句 E 填入不同的对照数。

审阅对象为 `ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_4_CANDIDATE.md`，实算 SHA-256 为 `3d77787173988488404200130110f7fd3db87b5de1fc7329df240e600810b137`。按派发仅在本机读取登记文本、两份审阅、裁定、源码和指定的 CL474 汇总。测试轨迹均现场构造。未连接服务器，未读取任何真值，未运行站点读取器或锚点，未改已有文件。

## 逐条解决表

编号沿用两份原审阅。判断针对该条要求，不能把“已有放行前合同”当作“站点实现已经验收”。下文的必改项给出可直接采用的修改文字。

### Codex 审阅（9 条必改、2 条建议）

|原项|原文要点|v0.4 位置|判断|分类及理由|
|---|---|---|---|---|
|必改 1|严格亏损侧、负投影蕴含亏损，撤回近似线性解释|§0、§2、§4、§7|已解决|科学。主格明确 D < −1 mm、g < 0，结论限于标出的亏损比例。新增的 Youden 等式另见必改 1。|
|必改 2|旧区间可能拒对，按两种增益多数方向验收|§0、§8.2、§8.4|已解决|工程。三个闭区间均向外取整。正式验收使用 N、H、B 及观测 P，切换子集的候选范围也吻合。|
|必改 3|固定总体、精度、ADE 运算顺序、并列规则及窗口 L|§1.1–1.6|已解决|工程。绑定函数先将 30 帧模长求和，乘 1000 再除 30。概率首个最大值及 ADE 并列规则、S0 和 L_w 均可定位。|
|必改 4|各组、切换、死区、权重、比值、完整伴随表、缺失传递|§1、§2、§3.1、§3.3–3.7、§6、§8.1|部分解决|工程。完整网格、变体、比值和空池各自分母已写入。新量尚缺非有限输入及各类 NA 到三种子均值的统一传递规则，0 mm 故障触发范围不清。关于 p 档名的记录见下表。|
|必改 5|多数基线不能检验特异性，比较须共支持，空池不可当作未命中|§0、§3.2、§4 E、§6|部分解决|科学。阈值已改用每颗种子的正投影率差，同一支持比较，两类支撑和 1% 门均已规定。零投影使本窗等式及句 E 的信息解释失效，见必改 1–2。|
|必改 6|配对 bootstrap 的次序、随机流、未定义复制、S1 逐复制交接|§3.8、§5 S1|部分解决|工程。随机向量、窗口排序、复用供体、分位数、无重抽及修订写出合同已规定。覆盖门是否作用于复制、列表不同时边际区间如何出数，仍可产生两种输出，见必改 6。|
|必改 7|标题覆盖所有档及不可用，保留站点身份和种子限定|§2、§4 A–E、§5、§7|部分解决|科学。五行、部分档、S3 共用录制、S4 同样本及逐站 NA 已写清。B 的总括句仍可把未知写成未达标，E 的门控也混淆供体结果与 L 档，见必改 5。|
|必改 8|绑定站点适配器与实际供体抽号，含 WOMD 的差异|§5、§6、§8.1、§8.3、§8.6|已解决|工程。已指明两套规则、实际消耗的抽号、双摘要、空池标记、S2 的 7b 修订及 Wayformer 双截止线。S1 当前行号支持挂钩入口和抽号；摘要与新阶段属于待实现合同。|
|必改 9|锚点只比可复现字段，区分局部失败与宿主失败|§5、§8.1–8.6|部分解决|工程。历史结果按 metrics、seed_mean、primary 和既有摘要比较，新增字段独立。宿主停机优先、局部异常隔离及不重读均已写入；仍需说明静默非有限值、自检失败、S1 摘要不符时哪些结果可放行，见必改 7。|
|建议 1|每颗 q = 0.5 时才作两条线的该项换算|§2、§3.2|部分解决|科学。逐颗与参考 q 的限制已写清，但 §3.2 定义的 q 限于有供体的动作，§2 的 p、L 使用全主格，见必改 3。|
|建议 2|限定 0.645 与已发表 0.82–0.89 的可比性|§0、§9|已解决|科学。本地原值 0.6454694722668293。正文已把外部运动量及聚合定义列为待核，没有据此宣称复现。|

### Fable 5.2 审阅（10 条必改、11 条建议）

|原项|原文要点|v0.4 位置|判断|分类及理由|
|---|---|---|---|---|
|必改 1|取消与多数类准确率之差的判据，在同支持计算供体与独立参照|§0、§3.2、§3.8、§4 E、§6|部分解决|科学。按裁定路线改用 J，多数率只展示。供体 A 已正确扣除亏损中的零投影，但 J 对三值符号的解释及阈值等价理由仍有反例。|
|必改 2|仅在 L 达 Confirmed 且供体判据通过时写特异性句|§3.2、§4 E|已解决|科学。两道门已明定。通过后具体能写多强、未通过 L 门如何标注，是新句子的问题，见必改 2、5。|
|必改 3|标题保留开发集、S3/S4、部分档、NA、种子限定|§2、§4 A–D、§5|部分解决|科学。各站有固定位置且中档不再消失。B 的前置总括句仍需要两个可评价结果。|
|必改 4|修正 S4 真值已在发现时读取的披露|前言、§4 D、§5、§7|已解决|科学。明确 S4 重用开发录制，已从独立确认数排除。|
|必改 5|取消“一阶区间”推断，将 L 限定为实际亏损中被标出的比例|§0、§2、§7|已解决|科学。正文区分符号与凸性余项大小，确认句也保留了 1 mm 的支持。|
|必改 6|区分窗口候选数和主统计量 L，补行号|§1.6、§3.6|已解决|工程。窗口量记 L_w，驱动第 138 行按此量筛合法删除。|
|必改 7|固定配对重抽算法，S1 种子给出逐复制统计组成|§3.8、§5 S1|部分解决|工程。已选定任一必要复制未定义则该区间 NA，未采用删坏复制的方案；计数交接已有途径。剩余覆盖门与边际区间问题见必改 6。|
|必改 8|局部模块失败给 NA，宿主终点继续，S1 同样适用|§8.4–8.5、§5|已解决|工程。单次授权读取、禁止擅自重读、局部异常与宿主完整性错误分开。与新增的摘要/自检如何配合见必改 7。|
|必改 9|扩充核心产物，覆盖切换拆分和变体|§8.1|已解决|工程。明确列出拆分、变体、共同支持的计数、自检、比值、空池和重抽计数。|
|必改 10|恒等式不适用固定基线模式的混合轨迹对|§0、§3.3、§3.6|已解决|科学。六模式增益配固定位移时不再附保证句；配对的 min6 和 Top-1 各用自己的轨迹。|
|建议 1|有理数判档，显示舍入不掩盖阈值|§1.7|已解决|工程。判档、判据、增益侧比较都用整数计数的精确比值，显示撞线时增加小数位。|
|建议 2|披露选线时已知开发 L|§0、§2|已解决|科学。写明当时已知的范围，q = 0.5 只作为参考情形；历史汇总不能识别每颗实际的多数方向。|
|建议 3|p 只作与 CL474 衔接，不再冠档名|§3.1、§2|已解决|科学。p 与 L 的角色已分开。§8.4 对历史 primary 中档名的比对仅用于回归验收。|
|建议 4|种子限定由低于下限改为落在本站档区间外|§2、§4 B–D|已解决|科学。高、低两侧越档都触发限定及种子值。|
|建议 5|次量的角色准确区分，含句子门、故障门及中档拆分|§2、§3 标题、§3.2–3.4、§4|已解决|科学。旧标题已去，各实际作用在对应条款中列明。|
|建议 6|切换拆分给支撑，空拆分为 NA|§3.4|已解决|工程。两个拆分均有支撑及空格处置。|
|建议 7|零分母比值、排除数量、逐颗线性分位数|§3.5|已解决|工程。三个动作集、分位点、插值及分母为零时仅从 r 排除均明确。全空时依赖项的处理见必改 7。|
|建议 8|窗口等权只平均非空窗口|§3.6|已解决|工程。先算窗内比例，窗口版多数率也指定先均值后取多数。|
|建议 9|1% 门按每颗全部合格窗口|§3.2、§6|已解决|工程。每窗计一次，包含无合格删除的窗，恰好 1% 可评价。|
|建议 10|由汇总生成界，明确锚点顺序及失败阻断|§0、§8.2–8.4|已解决|工程。三个区间已纠正，真正验收用整数；第 1 步冻结前，第 2 步冻结后，其失败阻止所有站点读取。|
|建议 11|加入 p 分子 = 增益数 + L 分子的计数自检|§3.1、§8.1、§8.4|已解决|工程。等式已写出且通过枚举，适用于同一主格的原始动作数。故障处置另见必改 7。|

### READING §四的两条不采纳

|原项|v0.4 位置|判断|理由是否成立|
|---|---|---|---|
|Codex 必改 1 附带的 L = z/(1−q)|§0、§2|按记录不采纳|科学。成立。严格负投影都在亏损侧，把两边除以同一总数即得该式。它不增设约束，不影响阈值或验收。|
|Codex 必改 4 要求主格 p 仍报 CL474 档名|§2、§3.1|按记录不采纳|科学。成立。q = 0.8、L = 0.55 给出 p = 0.91，两种档名会对同一站传达不同判断。历史值与新登记读法均可保留。|

## 会改变数字或可写结论的问题

### 必改

1. **科学｜§0、§3.2、§4 E、§8.1。本窗 J 与严格负投影命中率 L 不恒等。** 在同一支持且两类都有动作时，记 Zₒ 为亏损中本窗 g = 0 的比例。因增益的 g > 0，Jₒ = 1 − Pr(g > 0 | loss) = L + Zₒ。附录用常值基线 (1,0)、两个动作 (0,0) 和 (1,1)、零参考轨迹复现 L = 0、Jₒ = 1。仅有亏损时 L 还可以定义，而 J 的 TPR 无分母。**建议入文**：“L 按 §2 严格计算。在供体共同支持上另报 L_supported、亏损零投影率及直接计数的 J_own；两类均有支持时 J_own = L_supported + Z_own,loss。句 E 的本窗比较值取 J_own。”保留既定 L 的零处理，不必重选其两条线。

2. **科学｜§3.2、§4 E、裁定中的 ±0.10 理由。** J 只检验“投影 > 0”在两类中的频率差。设每个增益的 20 次供体投影全为零，每个亏损的全为负，J = 0，但三值符号可完全区分两类。此分布可由增益位移与供体方向垂直、亏损位移沿供体方向实现。记 Z₊、Z₋ 为两类的供体零率，Fable 的独立基线 c 给出 A−c = q(1−q)(2J + Z₊ − Z₋)。q = 0.5 时，上例有 A−c = 0.25。若“原判据”指 v0.3 的多数基线，取两类投影全零，即使 q = 0.5，也有 J = 0、A = 0、多数率 = 0.5。不能据“等价”推导批准。另，1% 门限制的是窗口数，不能保证共同支持上的本窗区分度高。例如一百窗中唯一空池窗集中九个亏损命中，支持窗合计一个亏损未命中（正投影）及若干增益；全体 L = 0.90，支持上 J_own = 0，若供体也全正，二者无差。**建议句 E**：“在 {供体规则} 及共同支持上，每颗种子中，增益与亏损动作的供体正投影率之差均在 [−0.10, 0.10] 内；三颗等权的供体差为 {J_donor}，本窗差为 {J_own}。”不据此宣称三值符号普遍缺少信息或替换方向造成了下降。以这个二分类问题的独立容许差向负责人确认阈值；12:31 的原话批准的是冻结后的三次开发真值访问。

3. **科学｜§2 与 §3.2 的 q 分母不同。** §2 的换算对全主格成立，§3.2 唯一明确定义并展示的 q 在有供体的动作中计算。例：全体 1 增益、2 亏损（1 命中），p = 2/3、L = 1/2；若仅未命中的亏损无供体，供体 q = 1/2，代入得到 3/4。**建议入文**：“q_full = 全主格 D > 1 的动作数 / 全主格 |D| > 1 的动作数。逐颗 p = q_full + (1−q_full)L_seed，有亏损支持时适用。§3.2、§3.8 所报供体支持上的 q 记为 q_supported。”站点值仍是三个同类种子值的等权平均。

4. **科学｜§3.3、§3.6 的 0 mm 增益侧检查可能误扣整站读法。** §3.3 的硬故障门写 D > 1，§3.6 又指定 D > 0 “for the check”。两条若共用“必须为 1”的后果，正确复用绑定代码也会被判故障。机器例中动作仅置换 30 帧的共线正向坐标，实数域 D = g = 0；min6、Top-1 都算出 D = +4.55×10⁻¹³ mm、g = −5.92×10⁻¹⁴ mm。**建议入文**：“§3.3 的站点扣留只适用于严格 1 mm 主检查及该节列明组别。0 mm 敏感性格按绑定浮点函数给出原始计数和实际未命中数，仅作描述；§0 的保证限于同轨迹对的实数运算。”没有必要改变 1 mm 主格的计数或给 L 新加公差。

5. **科学｜§3.2、§4 B/E 需分开判定‘不达标’和‘不能写句子’。** 若 S1 为 Partly、S2 被扣留，总括“两处都未达到 0.80”超出了可读结果。若三颗供体 J 均为 0 且可评价、但本站 L 为 Partly，§3.2 的 “Otherwise” 只允许写“范围外”或“不可评价”，两者均错误。**建议入文**：“只有 S1、S2 都可评价且均低于 0.80，才在 B 前写该总括句。其余情形逐站报值或原因。供体判据独立标为范围内、范围外或不可评价；只有 L 为 Confirmed 且 J 判据为范围内才加 E。”A、C、D 保留各自固定行；依赖压制值的句子只报获准原因。

6. **工程｜§3.2、§3.8、§5 S1。重抽的区间与覆盖判据须分开。** 原样本有 100 窗、1 个空池窗，其余各窗均有供体支持的增益和亏损时，原样本通过覆盖门。按登记的 S1 随机流，248/1,000 次复制抽到该空窗至少两次。若对复制重判 1% 门，J 区间为 NA；若只检查统计量的两类计数，区间有值。不同种子 ID 不同也会让“paired intervals are NA”留下边际区间出数方式。**建议入文**：“1% 只在原样本判定句 E 的可评价性。有两类支持则可算描述性 J；复制只以该量所需分母和准出状态判定是否有值。原列表不同则三种子配对均值区间 NA，各颗按自己的有序 ID 和 n、从同一站点种子序列重新初始化生成边际区间。某颗某量不可用只使该区间及其依赖均值区间 NA。”若决定连边际区间也扣留，应明写。

7. **工程｜§3.1、§3.5–3.8、§5 S1、§8.5。新计数和发布检查有失败结果，却不一定抛异常。** 如 D 为 NaN，严格筛选会静默丢行，p 分子自检仍可能通过；r 有效集为空也可能触发覆盖整站的异常。S1 摘要不同时，§5 的 “before release” 与 §8.5 的局部 NA 会决定宿主结果是否还能发布。当前 S1 的 `seed_main.py:289–291, 326–336` 会将逃出挂钩的异常记为该种子停止。**建议入文**：“先验证所需输入有限。预期的空支持、未定义比值或压制只影响该量及其依赖；三颗不全时不给其均值。发现非有限必需输入保留原总体并报告受影响格及依赖为 NA，记录原因。主格计数不守恒时扣留相关科学读法。仅新增模块的抽号摘要不一致时禁止发布其相关读数并记录原因；宿主原有完整性、访问或写出检查失败仍按宿主规则停。§8.4 锚点失败阻断全部站点，不能转为 §8.5 的局部 NA。”在替身中分别触发局部故障和宿主故障，验证写出及重读次数。

8. **科学｜§2、§5 S1 与宿主可用性门。** 此项是上一轮已有的接口问题，并非 v0.4 新发现的数据现象。CL436 摸查 §6 第 9 项记载宿主只解释过门种子；§2 固定三颗等权，§5 要联合读取器出结论。若两颗通过且 L 均为 0.90，第三颗未过门，按过门种子平均可得 Confirmed，按三颗缺一则整站 NA。**建议入文**：“S1 的站点读法须三颗均通过宿主可用性门且其值可发布，否则站点及依赖均值、句 E 不可评价，注明原因。”如负责人拟对新增分析采用三颗均解释的例外，应在 S1 修订中明确批准；核对不代选例外。

### 建议

- **工程｜§3.8、§5 S1。** 一次复制中同一窗口被抽五次会贡献五份计数，但仍只有一个独立支持窗口。建议在 S1 输出行修订中写明“记录每项所需的不同支持场景数，小格规则在所有可反推出该格的逐复制分量、跨种子组合和区间上先应用再发布”。应在真实的种子/联合写出路径用这种重复窗替身验证。否则一个写出器可能发布数值，另一个发布压制标记。
- **工程｜§3.8 的跨种子身份核对。** 摘要输入没有逐 ID 分帧约定。直接拼接 UTF-8 会使 [“a”, “bc”] 与 [“ab”, “c”] 都成为同一字节串，从而误配不同窗口。建议写为“每个已排序 ID 先写其 UTF-8 字节数（无符号 64 位小端），再写原字节；对连续字节取 SHA-256”。该摘要验证的是有序列表；§5 供体索引摘要继续用其已规定的有符号小端格式。

## 机器核对的读法

脚本 [check_resolution.py](./check_resolution.py) 独立保存，全文及本次标准输出附后。在工作区根执行 `python -B cl486_projection_sign_v0_4/resolution_codex/check_resolution.py` 即可复算。仅导入绑定的两个纯算术模块；驱动、报表和 WOMD 两个文件按文本读取。

|种子|P = B 的 L|P = N−B 的 L|按两个精确分数向外取四位|
|---|---:|---:|---|
|20261006|0.921533660276|0.923070198444|[0.9215, 0.9231]|
|20261007|0.915719947160|0.918532391249|[0.9157, 0.9186]|
|20261008|0.913092846537|0.915029888984|[0.9130, 0.9151]|

- **摘要与定位。** 9 个完整 SHA-256 均按对应文件的原始字节重算；上版的 8 位前缀另核成功。`cl240_core.py` 采用 CL483 摸查来源表的 K 路径并以全摘要确认。新核心处仅有待冻结占位符。12 个行段（含简写、逗号续段及重复引及的第 28 行）均逐行打印。§1 的两个行段分别支持并列决策与 D/g/方向/切换；§1.6 支持 L_w；§3.1 两段合起来支持严格切点和符号计数，归一化另在核心第 81–86 行；§3.7 支持输出以及 m；§5 的五段分别支持原空池异常、上下文与钩子、重开账本、供体池、实际抽号。新钩子及双摘要均是拟实施要求。held-out 登记的 §1.5 是节号，其第 27 行也确有先封存后单次连接条款。
- **§0。** 非零 b 时由 Cauchy–Schwarz，|a| ≥ b̂·a = |b| + b̂·(a−b)；b = 0 时代入零方向即得 −|a| ≤ 0。逐帧相加乘以 1000/30 保序。g−D 是帧余项的非负均值乘 1000，因此两项符号蕴含成立；亏损时 g < 0 等价于 g−D < |D|。脚本在 512 对各 30 帧的合成轨迹检验每一步，含 1,536 个零基线帧；另用精确零和近机器精度两例检验登记的推论边界。
- **§3.2。** 将供体每动作的 20 次正、零、负分别计数；同类动作抽数相等，平均每动作比例等价于合并抽数。亏损的负率是 1−FPR−Z，所以 A = q·TPR + (1−q)·(1−FPR−Z) 成立。3,025 张含零的整数列联表逐一对照直接命中计数。这个 A 式本身无需修改。
- **§2、§3.1、§8.4。** 对主格记 P 为增益数，K 为亏损严格负投影数，N 为过切总数。正增益全部命中，故 p 分子 = P+K；用 q_full = P/N、L_seed = K/(N−P) 即得逐颗换算。全体都是亏损时该式仍成立，亏损支持为空时 L 按 §2 记 NA。q_full = 1/2 时两条线精确对应 9/10 与 3/4。脚本读取 `all.actions`、`all.action.hit`、`all.action.majority`，恢复整数 H、B 后以精确分数验证上下界；此汇总只给出候选，未据此选择某一侧为实际增益数。
- **冻结与访问。** 修改稿仍须按登记完成冻结前第 1 步，绑定核心与运行版本，取得阈值及确切字节批准与外部时间戳。第 2 步由裁定限定为冻结后、每颗一次共三次；本次只核验其静态验收公式。站点专属实施与发布的待办按 §5 各自到期。

## 附录一　可复算脚本

```python
"""CL486 offline audit. Run with python -B; stdout only, no reader/driver imports."""
import hashlib
import json
import math
import platform
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
V4 = ROOT / "cl486_projection_sign_v0_4"
V3 = ROOT / "cl485_projection_sign_v0_3"
C474 = ROOT / "cl474_projection_sign_deletion_minade6"
WOMD = ROOT / "cl436_womd_reader_implementation/code/womdr"
CORE = C474 / "code/cl474_core.py"
RUN = C474 / "code/cl474_run.py"
C240 = ROOT / "cl240_placebo_truth_and_round2/code/cl240_core.py"
RESULT = C474 / "RESULTS_CL474.json"
CAND = V4 / "ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_4_CANDIDATE.md"
OLD = V3 / "ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_3_CANDIDATE.md"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def digests(doc):
    dispatch = V4 / "DISPATCH_CODEX_RESOLUTION_CHECK_v0_4.md"
    assert sha(dispatch) == "39c3641ed722665eefa2d5e68cc08dc78cf339df1ada0e9a9fa6c6cc488cb0d1"
    print("dispatch", sha(dispatch), "MATCH")
    print("reviewed candidate", sha(CAND))
    paths = [V3 / name / "REVIEW_PREFREEZE_v0_3.md" for name in ("review_codex", "review_fable52")]
    paths += [CORE, RUN, C474 / "code/report.py", C240,
              ROOT / "cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md",
              ROOT / "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md",
              RESULT]
    literals = re.findall(r"\b[0-9a-fA-F]{64}\b", doc)
    assert len(literals) == len(paths)
    for literal, path in zip(literals, paths):
        actual = sha(path)
        print(actual, path.relative_to(ROOT).as_posix(), "MATCH" if actual == literal else "FAIL")
        assert actual == literal
    prefix, = re.findall(r"`([0-9a-f]+)…`", doc)
    assert sha(OLD).startswith(prefix)
    print(sha(OLD), OLD.name, "prefix MATCH", prefix)


def citations(doc):
    # Include bare :ranges and comma continuations within a citation.
    files = {p.name: p for p in (CORE, RUN, WOMD / "seed_main.py", WOMD / "item12.py")}
    checks = {
        "11-16": ("np.argmin", "ade[row, top] =="),
        "19-38": ("gain6 =", "best != best[s0]", "unit(winner[s0] - y)", "np.einsum"),
        "138": ('int(wq[w]["L_w"])',),
        "70-79": ("np.sign(d[mask])", "np.sign(g[mask])"),
        "108-111": ("np.abs(d) > cut", "keep & switch"),
        "113-124": ("switch_rate=", "magnitude_motion=", "self.sign"),
        "28": ("1000.", "xy - xy[s0]", ".mean(axis=-1).mean(axis=-1)"),
        "129-130": ("len(pool) == 0", "raise RuntimeError"),
        "285-291": ("'truth': truth", "h.run(seed_ctx)"),
        "54-58": ("IN.Ledger", "ledger.load(w)"),
        "71-73": ("Y0[i] - E[i]", "C.donor_pools"),
        "89-91": ("len(pools[i])", "int(lex[w])", "rng.integers"),
    }
    seen = []
    for md_line, line in enumerate(doc.splitlines(), 1):
        for span in re.findall(r"`([^`]+)`", line):
            match = re.fullmatch(r"(?:(?:womdr/)?([\w.]+\.py))?:(\d+(?:-\d+)?(?:, \d+(?:-\d+)?)*)", span)
            if not match:
                continue
            if match[1]:
                path = files[match[1]]
            else:
                # Both abbreviated citations follow an explicit cl474_core reference.
                assert path == CORE
            lines = path.read_text(encoding="utf-8").splitlines()
            for spec in match[2].split(", "):
                ends = list(map(int, spec.split("-")))
                first, last = ends[0], ends[-1]
                excerpt = "\n".join(lines[first - 1:last])
                assert all(token in excerpt for token in checks[spec])
                print(f"v0.4:{md_line} -> {path.name}:{spec}  MATCH")
                for n in range(first, last + 1):
                    print(f"{n:3} | {lines[n-1]}")
                seen.append(spec)
    assert sorted(seen) == sorted(checks)


def bounds(doc):
    intervals = re.findall(r"\[(0\.\d+), (0\.\d+)\]", next(
        line for line in doc.splitlines() if "L lies in" in line))
    data = json.loads(RESULT.read_text(encoding="utf-8"), parse_float=F)
    assert len(intervals) == len(data["seeds"]) == 3
    for seed, interval in zip(sorted(data["seeds"]), intervals):
        sign = data["seeds"][seed]["metrics"]["min6"]["delete"]["sign"]["1"]
        for part in ("all", "switch"):
            cell = sign[part]
            n, hit, maj = cell["actions"], cell["action"]["hit"], cell["action"]["majority"]
            h, b = round(n * hit), round(n * maj)
            pairs = [F(h - p, n - p) for p in (b, n - b)]
            assert all(0 <= rate <= 1 for rate in pairs)
            print(seed, part, f"N={n} hit={float(hit)!r} majority={float(maj)!r} H={h} B={b}")
            print("  P -> loss_hits/losses -> L:", ", ".join(
                f"{p} -> {h-p}/{n-p} -> {float(rate):.12f}" for p, rate in zip((b, n-b), pairs)))
            if part == "all":
                lo, hi = map(F, interval)
                assert (10000*lo, 10000*hi) == (math.floor(10000*min(pairs)), math.ceil(10000*max(pairs)))
                assert all(lo <= x <= hi for x in pairs)
                print("  outward to 4 decimals and both contained: PASS", *interval)
    print("pooled magnitude-motion seed mean", float(data["seed_mean"]["min6"]["delete"]["magnitude_motion"]))


def geometry():
    # Import the two verified arithmetic modules only. Inputs below are constructed here.
    sys.path[:0] = [str(CORE.parent), str(C240.parent)]
    import cl474_core as k
    assert Path(k.__file__).resolve() == CORE and Path(k.C.__file__).resolve() == C240
    rng = np.random.default_rng(486)
    b = rng.normal(size=(512, 30, 2))
    a = rng.normal(size=b.shape)
    b[::2, ::5] = 0
    norm = lambda x: np.linalg.norm(x, axis=-1)
    u = k.unit(b)
    grad = ((a-b)*u).sum(axis=-1)
    slack = norm(a) - norm(b) - grad
    d = 1000*(norm(b).mean(axis=1) - norm(a).mean(axis=1))
    g = -1000*grad.mean(axis=1)
    assert np.all(slack >= -1e-12) and np.allclose(slack[norm(b)==0], norm(a)[norm(b)==0])
    assert np.allclose(g-d, 1000*slack.mean(axis=1)) and np.all(d <= g+1e-10)
    assert np.all(g[d>0]>0) and np.all(d[g<0]<0)
    assert np.array_equal(g[d<0]<0, (g-d)[d<0]<-d[d<0])
    print("512 x 30 frames, zero baseline frames", int((norm(b)==0).sum()),
          "subgradient, rearrangement, mean, gap, sign implications: PASS")
    # Repeated planar frames; six identical modes per row.
    y = np.zeros((30, 2))
    traj = np.broadcast_to(np.array([[1.,0.], [0.,0.], [1.,1.]])[:,None,None,:], (3,6,30,2)).copy()
    _, fields = k.window_fields(traj, np.ones((3,6)), y, 0)
    d, delta, _, u = fields["min6"]
    g = k.project(delta, u)
    assert d[1]>1 and g[1]>0 and d[2]<-1 and g[2]==0
    print("own zero-loss example (D,g) mm:", list(zip(d[1:].tolist(),g[1:].tolist())),
          "L=0, TPR=1, FPR=0, J_own=1")
    b = np.repeat((2.**(np.arange(30)%10)/64)[:,None], 2, axis=1)
    a = b[np.random.default_rng(7).permutation(30)]
    traj = np.repeat(np.stack([b,a])[:,None],6,axis=1).astype(np.float32)
    _, fields = k.window_fields(traj, np.ones((2,6)), y, 0)
    for name in ("min6", "top1"):
        d, delta, _, u = fields[name]
        g = k.project(delta,u)
        print("0-mm permutation, exact D=g=0;", name, f"float64 D={d[1]:.17g} g={g[1]:.17g}",
              "gain-check miss" if d[1]>0 and g[1]<=0 else "runtime-specific rounding")


def rates():
    # Enumerate integer sign tables. Counts are per class; each donor sign
    # can be repeated 20 times per action with exactly these class rates.
    def tables():
        for n in range(1, 6):
            for pos in range(n+1):
                for zero in range(n-pos+1):
                    yield n, pos, zero, n-pos-zero
    total = 0
    for gains, pg, zg, ng in tables():
        for losses, pl, zl, nl in tables():
            q = F(gains,gains+losses)
            t, f, z = F(pg,gains), F(pl,losses), F(zl,losses)
            a = F(pg+nl,gains+losses)
            assert a == q*t + (1-q)*(1-f-z)
            c = q*F(pg+pl,gains+losses)+(1-q)*F(ng+nl,gains+losses)
            assert a-c == q*(1-q)*(2*(t-f)+F(zg,gains)-z)
            # Own counts use the identity on gains; losses are arbitrary.
            l = F(nl,losses)
            p = F(gains+nl,gains+losses)
            assert p == q+(1-q)*l and p*(gains+losses) == gains+l*losses
            assert 1-f == l+z
            total += 1
    print(total, "integer tables: donor A, A-c incl. zeros, own p, count check, J_own=L+Z_own_loss: PASS")
    assert [F(1,2)*(1+l) for l in (F(4,5), F(1,2))] == [F(9,10), F(3,4)]
    print("q=1/2: 4/5 -> 9/10; 1/2 -> 3/4")
    print("donors 20 zeros per gain, 20 negatives per loss, q=1/2: J=0, A=1/2, c=1/4")
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261122,35,1])))
    empty_exceeds = sum((rng.integers(0,100,size=100,dtype=np.int64)==0).sum()>1 for _ in range(1000))
    print("one empty window of 100: bootstrap copies exceeding 1% =", empty_exceeds, "/1000")


if __name__ == "__main__":
    print("Python", platform.python_version(), "NumPy", np.__version__)
    document = CAND.read_text(encoding="utf-8")
    digests(document)
    citations(document)
    bounds(document)
    geometry()
    rates()
```

## 附录二　本次完整标准输出（退出码 0）

```text
Python 3.9.13 NumPy 2.0.2
dispatch 39c3641ed722665eefa2d5e68cc08dc78cf339df1ada0e9a9fa6c6cc488cb0d1 MATCH
reviewed candidate 3d77787173988488404200130110f7fd3db87b5de1fc7329df240e600810b137
d825b7dd4d4c3183a4ca137a36519b016f2d08d1a3485422954dac7dd94170f3 cl485_projection_sign_v0_3/review_codex/REVIEW_PREFREEZE_v0_3.md MATCH
162550f8492dcaaf0baaabd6278b9a0b5fbd370b632e4ba5c938f3ca5d2088e7 cl485_projection_sign_v0_3/review_fable52/REVIEW_PREFREEZE_v0_3.md MATCH
5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945 cl474_projection_sign_deletion_minade6/code/cl474_core.py MATCH
ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99 cl474_projection_sign_deletion_minade6/code/cl474_run.py MATCH
34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844 cl474_projection_sign_deletion_minade6/code/report.py MATCH
00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40 cl240_placebo_truth_and_round2/code/cl240_core.py MATCH
739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87 cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md MATCH
405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md MATCH
4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1 cl474_projection_sign_deletion_minade6/RESULTS_CL474.json MATCH
ffc65b323d21933cffaf06049924acc1dabe8b3d7115eefcac43ab00a3f03b0e ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_3_CANDIDATE.md prefix MATCH ffc65b32
v0.4:54 -> cl474_core.py:11-16  MATCH
 11 | def best_mode(ade, top):
 12 |     # An exact tie that includes the probability winner retains that winner.
 13 |     # All other ties use the lowest index among the ADE minimizers.
 14 |     first = np.argmin(ade, axis=1)
 15 |     row = np.arange(len(ade))
 16 |     return np.where(ade[row, top] == ade[row, first], top, first)
v0.4:55 -> cl474_core.py:19-38  MATCH
 19 | def window_fields(traj, probs, y, s0):
 20 |     xy = np.asarray(traj[:, :, :30, :2], dtype=np.float64)
 21 |     top_xy, top = C.top1_xy(traj, probs)
 22 |     ade = C.ade_mm(xy, y)
 23 |     best = best_mode(ade, top)
 24 |     rows = np.arange(len(xy))
 25 |     winner = xy[rows, best]
 26 |     fixed = xy[:, best[s0]]
 27 |     gain6 = ade[s0, best[s0]] - ade[rows, best]
 28 |     motion = 1000. * np.linalg.norm(xy - xy[s0], axis=-1).mean(axis=-1).mean(axis=-1)
 29 |     fields = {
 30 |         "top1": (C.gains(top_xy, s0, y), top_xy - top_xy[s0], top != top[s0], unit(top_xy[s0] - y)),
 31 |         "min6": (gain6, winner - winner[s0], best != best[s0], unit(winner[s0] - y)),
 32 |         "fixed6": (gain6, fixed - fixed[s0], best != best[s0], unit(winner[s0] - y)),
 33 |     }
 34 |     return motion, fields
 35 | 
 36 | 
 37 | def project(delta, direction):
 38 |     return -1000. * np.einsum("mtk,tk->m", delta, direction) / C.SCORE_FRAMES
v0.4:60 -> cl474_run.py:138  MATCH
138 |         if int(wq[w]["L_w"]) >= 1:
v0.4:87 -> cl474_core.py:70-79  MATCH
 70 |     def add(self, d, g, donors, mask):
 71 |         if not np.any(mask):
 72 |             return
 73 |         signs = np.sign(d[mask])
 74 |         values = np.array([(signs == np.sign(g[mask])).sum(), (signs > 0).sum(),
 75 |                            (signs[:, None] == np.sign(donors[mask])).sum() / C.R_DONOR])
 76 |         self.total += values
 77 |         self.window_sum += values / len(signs)
 78 |         self.windows += 1
 79 |         self.n += len(signs)
v0.4:87 -> cl474_core.py:108-111  MATCH
108 |         for cut in (0, 1):
109 |             keep = np.abs(d) > cut
110 |             for part, mask in [("all", keep), ("stay", keep & ~switch), ("switch", keep & switch)]:
111 |                 self.sign[str(cut), part].add(d, g, donors, mask)
v0.4:138 -> cl474_core.py:113-124  MATCH
113 |     def finish(self):
114 |         d, g, m = (map(np.concatenate, zip(*self.parts)) if self.parts else (np.array([]),) * 3)
115 |         out = dict(actions=len(d), windows=self.windows, top_windows=self.best_n,
116 |                    top_agreement=self.best_hits / self.best_n if self.best_n else None,
117 |                    switch_rate=self.switched / len(d) if len(d) else None,
118 |                    pooled=pooled_spearman(d, g), magnitude_motion=pooled_spearman(np.abs(d), m),
119 |                    sign_motion=pooled_spearman(np.sign(d), m))
120 |         for key, values in self.corr.items():
121 |             out[key] = dict(summary(values), n=len(values), excluded=self.windows-len(values),
122 |                             too_few=self.too_few, constant=self.windows-self.too_few-len(values))
123 |         out["sign"] = {c: {p: self.sign[c, p].finish() for p in ("all", "stay", "switch")} for c in ("0", "1")}
124 |         return out
v0.4:139 -> cl474_core.py:28  MATCH
 28 |     motion = 1000. * np.linalg.norm(xy - xy[s0], axis=-1).mean(axis=-1).mean(axis=-1)
v0.4:178 -> cl474_run.py:129-130  MATCH
129 |         if len(pool) == 0:
130 |             raise RuntimeError("empty CL240 donor pool")
v0.4:181 -> seed_main.py:285-291  MATCH
285 |         seed_ctx = {'seed': seed, 'final': final, 'compact': compact, 'scenes': scenes, 'truth': truth, 'M': M, 'D': D,
286 |                     'mapping': mapping, 'metas': metas, 'cache': cache, 'ES': ES, 'SC': SC, 'SCORING': SCORING,
287 |                     'cfg': cfg, 'W': W, 'gate': gate, 'aggregates': aggregates, 'extra': extra, 'stage0': stage0_by,
288 |                     'rows18': rows18}
289 |         for h in hooks:
290 |             stage = h.name
291 |             h.run(seed_ctx)
v0.4:181 -> item12.py:54-58  MATCH
 54 |         ledger = IN.Ledger(dict(cfg['ledgers'][str(seed)], cache_index_sha256=cfg['cache']['index_sha256']),
 55 |                            ctx['cache'], seed)
 56 |         Y0s, E, M6s, K0s, probs0, Ys, kinds = [], [], [], [], [], [], []
 57 |         for w in final:
 58 |             arrays, _ = ledger.load(w)
v0.4:182 -> item12.py:71-73  MATCH
 71 |         J0 = np.array([float(C.ade_mm(Y0[i], Y0[i] - E[i])) for i in range(n)])
 72 |         tiers = [C.speed_tier(x) for x in v0]
 73 |         pools = C.donor_pools(tiers, list(range(n)), J0, list(final))
v0.4:182 -> item12.py:89-91  MATCH
 89 |             if len(pools[i]):
 90 |                 rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118, 12, sidx, int(lex[w])])))
 91 |                 dons = pools[i][rng.integers(0, len(pools[i]), size=C.R_DONOR)]
20261006 all N=22654 hit=0.9611547629557694 majority=0.5049439392601748 H=21774 B=11439
  P -> loss_hits/losses -> L: 11439 -> 10335/11215 -> 0.921533660276, 11215 -> 10559/11439 -> 0.923070198444
  outward to 4 decimals and both contained: PASS 0.9215 0.9231
20261006 switch N=1312 hit=0.569359756097561 majority=0.5213414634146342 H=747 B=684
  P -> loss_hits/losses -> L: 684 -> 63/628 -> 0.100318471338, 628 -> 119/684 -> 0.173976608187
20261007 all N=23102 hit=0.9585750151502035 majority=0.50848411392953 H=22145 B=11747
  P -> loss_hits/losses -> L: 11747 -> 10398/11355 -> 0.915719947160, 11355 -> 10790/11747 -> 0.918532391249
  outward to 4 decimals and both contained: PASS 0.9157 0.9186
20261007 switch N=1447 hit=0.5908776779543884 majority=0.520387007601935 H=855 B=753
  P -> loss_hits/losses -> L: 753 -> 102/694 -> 0.146974063401, 694 -> 161/753 -> 0.213811420983
20261008 all N=23159 hit=0.957036141456885 majority=0.5056349583315342 H=22164 B=11710
  P -> loss_hits/losses -> L: 11710 -> 10454/11449 -> 0.913092846537, 11449 -> 10715/11710 -> 0.915029888984
  outward to 4 decimals and both contained: PASS 0.9130 0.9151
20261008 switch N=1411 hit=0.6208362863217576 majority=0.520198440822112 H=876 B=734
  P -> loss_hits/losses -> L: 734 -> 142/677 -> 0.209748892171, 677 -> 199/734 -> 0.271117166213
pooled magnitude-motion seed mean 0.6454694722668293
512 x 30 frames, zero baseline frames 1536 subgradient, rearrangement, mean, gap, sign implications: PASS
own zero-loss example (D,g) mm: [(1000.0, 1000.0), (-414.21356237309465, -0.0)] L=0, TPR=1, FPR=0, J_own=1
0-mm permutation, exact D=g=0; min6 float64 D=4.5474735088646412e-13 g=-5.921189464667502e-14 gain-check miss
0-mm permutation, exact D=g=0; top1 float64 D=4.5474735088646412e-13 g=-5.921189464667502e-14 gain-check miss
3025 integer tables: donor A, A-c incl. zeros, own p, count check, J_own=L+Z_own_loss: PASS
q=1/2: 4/5 -> 9/10; 1/2 -> 3/4
donors 20 zeros per gain, 20 negatives per loss, q=1/2: J=0, A=1/2, c=1/4
one empty window of 100: bootstrap copies exceeding 1% = 248 /1000
```

**结论：改后可冻结。**
