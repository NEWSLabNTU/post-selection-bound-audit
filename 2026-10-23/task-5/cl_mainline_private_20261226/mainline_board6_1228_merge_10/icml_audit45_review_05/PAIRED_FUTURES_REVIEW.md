# 多未来实验能把“选择器太弱”这个质疑回答到哪一步

Tier 1 - 如果判断错了，会给论文加错对照，或把旧优势写成新方法的功劳。可用现有原文、模拟记录和下列反例复核。〔[C01][C02][N01]〕
Action: none

给负责人。输入为本次草案、判断件、原裁定、第七版定稿、已签方法和本机程序。仅写私人评议与合成验算。未签、未发令、未接站、未用评价标签。〔[C01][C02][C03][C04][C05][C06][C07][C08][C14][N01]〕

**我赞成重开。建议修改后再签。** 负责人已同意重开并起草，原裁定问的是怎样定义强弱，以及会替掉谁。这里能有一个可检验的比较标准，同时保留 S、N6 与 CG(F0)。第二次读取原先以不加问题为条件，应另列这次使用训练折残差的目的和输出。已签补充不改，MTR 仍须单列。这份评议不扩大任何权限。〔[C02][C07][C08][C15][C43][C44][C45][C46][N01]〕

我上一稿把“胜过原 S 或 CG”写成结论条件过宽。前者回答选择方法还能不能进步，后者比较了使用不同预测信息的两条策略。直接修正也应有使用残差分布的机会。只画不同未来份数的事后曲线，无法代替这个检验。〔[C01][C13][C47][N02]〕

## 1　最值得新增的是一个差，不用再拟合一条臂

各字母表示同一颗、同一窗相对校准起点的实际改善，未出手补零。W、R、B 分别是新选择、新修正、借菜单的新选择。F1 至 F4 沿草案定义。用第五版的同一批窗、权重和场景抽号，有逐窗恒等式。〔[C02][C03][C48][C49][N02]〕

**F1 = W − R = (S − CG) + I，其中 I = F2 − F3 = (W − S) − (R − CG)。** 〔[C02][C28][N02]〕

F1 判这次谁领先。F2 判原 S 有没有被改进。I 判给双方多未来选项后，谁的相对位置改善得更多。I 为正也可能是 R 退步，须并列 F2、F3。建议给 I 同场景配对带，作为解释项，主读仍为 F1。不能相减区间端点。旧差也从同次回放取，核首读一致，不拿总表的舍入数参与推断。〔[C03][C28][C49][N02]〕

| 造数，沿原单位 | 旧 S−CG | F2 | F3 | I | F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 判断件偏斜例，按展示数 | −0.055 | +0.181 | +0.256 | −0.075 | −0.130 〔[C01][C28]〕 |
| 草案偏斜，90 份，24 批 | −0.0709 | +0.1568 | +0.2337 | −0.0769 | −0.1478 〔[C12][C28]〕 |
| 草案菜单带信息，90 份，24 批 | +0.0175 | −0.0014 | −0.0001 | −0.0013 | +0.0163 〔[C12][C28]〕 |

判断件 6,000 窗的 0.425−0.299 按显示精度为 0.126。原文 0.125 是否来自全精度值未核。补上 R 就变成 −0.130，质疑成立。后两行用记录的各差均值，分列舍入可差末位。末行的领先在原来就有。模拟样本按批均值不能给 I 算配对带。〔[C01][C12][C28]〕

**论文的比较句。** 两侧都允许使用相同的残差情景构造和选参规则，各自在训练折内调参。比较在外折实际发生的未来上完成。给了选择机会，不预设两边都选用多未来，更不预设两边都变强。〔[C02][C09][C10][N02]〕

## 2　供窗排除还差一层

设 E=P−y，T(B) 是用排除折集 B 后的合格窗构造的校准量，f 是供窗 j 的折。原程序 R_of[K] 对 k 取 E_k−T(K∪{fold(k)})_k。供窗的 u_j 应明确用 −R_of[K][j]，不能取只排自身折的普通 Rout。后者可能把外折或内折标签带回供窗的校准。〔[C02][C09][C16][C17][C18][C21][C50][C51][C52][C53]〕

草案第 25 行只在训练行去掉 f，却让剩下的 g 折用 R_of[K] 作为训练目标。g 的校准仍能用 f。若始终用 K 条件化，目标窗所在折可以排干净，但不能说供窗预测完全没见本折。这个区别决定残差代表哪一种误差。〔[C02][C09][C16][C17][C28][C50][C51][N02]〕

**手例。** 排 a、b 后，同层剩 f、g、h 各一窗，特征恒定，尺度为 1。E 从 (0,0,0) 改为 (2,0,0)。原写法下 g、h 的校准各从 0 变为 1，训练目标都变为 −1。f 的 p_j 因自己的标签从 0 变为 1，供窗残差成了 −3。严格排 f 后 p_j 仍为 0，残差为 −2。另只改 a、b 的标签，正确 u_j 不动，错取普通折外残差会由 −2 变成 +3。这里用的是原中位数约定及未惩罚截距。〔[C18][C27][C28][C54][C55]〕

**建议写进第 25 行。** 本窗先验照旧。只为估供窗 j 的预测，把岭回归训练行和其上游校准统一排除 K∪{f}。训练窗 k 属 g 时，其目标用 E_k−T(K∪{f,g})_k。按同一排除集建速度分层和回退。内折最深处要排四折，只剩一折估校准，现有三折键不覆盖。仍按原 P10、P3 回退，必要层无支持就报告该分析缺失，不偷换为全数据校准。供窗残差与本窗预测的拟合样本量不同，不能宣称还原真实条件分布。〔[C09][C16][C17][C21][C28][C52][N02]〕

供窗池建议明确为排除 K 的同格可替换窗，按接收窗与供窗速度差绝对值、原窗键排序，不足规定份数明示缺项。预测残差的供窗和借动作菜单的供窗是两套索引。后者沿原 S_donor，空池不动，仍入全体可替换窗分母。若写“只换菜单”则单列无供窗贡献，照已签附页。〔[C02][C05][C06][C09][C19][C22][N02]〕

**性质 39。** 分开改三个位置。改 a，整套外折 a 的拟合、门槛、动作均须不变。改 b，在固定网格点、汇总内折效用之前，b 上的预测、赢家和原始分数不变。允许验证效用、重选参数以及汇总生成的阈值变化。只改 f，其本折 p_j 应不变，u_j 与残差允许改变。独立反例分别错用 Rout、供窗池混入 b、校准纳入 f。〔[C02][C09][C17][C28][C53][N02]〕

## 3　为什么值得做，以及怎样接回总表 §4.5

对选择臂实际选中的参数，固定它的一组模拟未来 Q。用 m 表示这组未来的逐帧几何中位数，用 d 表示同一整条菜单动作在 Q 下的最优选择。各帧只在直接修正中分开优化。定义 J_Q(x)=E_Q L(t−x)，c=J_Q(d)−J_Q(m)，r=J_Q(m)，q 为 m 到合法替换的最短轨迹距离。这里 m 重新定义，避免和第五版门标混用。〔[C02][C03][C14][C31][C32][N02]〕

**max(0,q−2r) ≤ c ≤ q。** 对任意合法动作，三角不等式给出其模拟风险至少为到中位数的距离减 r。再减 r，即得左边。拿距离最近的候选作对照，风险至多 r+q，得到右边。未来退化到一点时 c=q。q 用这次选择臂的 m，不能抄原 CG 的 q_min。〔[C14][C31][C32][N02]〕

![同一中心和半径，两种散布方向下菜单首选相反的二维合成例](paired_shape.png)

**为什么点预测遗漏了一个可测问题。** 相对中心看，A 向右 1 mm，B 向上 0.8 mm。200 个未来中，中心 40 个，两端各 80 个，距中心各 1 mm。横向散布时 A、B 的额外风险各为 0.200、0.3845 mm。纵向时为 0.5314、0.160 mm。中心、平均半径、两个候选和直接修正都没动，赢家从 A 变成 B。按同一中心作点预测，两次都挑 B。因而此实验能检验“只用一个预测点排序”对原结论的影响。实际 κ 切换还可能改变中心、开门和选参，不能把 F2 全归给散布方向。〔[C31][C32][C33][C34][C35][N02]〕

### 3.1　把“同参比”变成一笔能对回主差的账

以 A 表示选择臂实际出手标志。R° 在 A=1 时执行这套参数的 m，A=0 时不动。R° 借用了选择臂的门，仅作拆账。定义 δ(u)=L(u−m)−L(u−d)。在模拟未来上的均值为 −c。总表的 D≤g 从 m 重新起步，给出 δ(u)≤⟨归一化的 u−m,d−m⟩，零残差帧取零。〔[C02][C14][C31][C32][N02]〕

**F1 = E[A(δ(u)+c)] − E[Ac] + (R°−R)。** 最后括号取相同权重下的平均实际增益差。第一项是本次实际相对表现超出模拟预期多少，第二项是模拟中被菜单约束付出的代价，末项保留参数与开门差。前两项合起来就是同参比。三项在每窗、每次同抽均成立。c 可由两动作在同一批模拟未来、过门前的分数相减取得，无须再拟合。〔[C02][C31][C32][N02]〕

第 60 行的算术成立，归因应再收窄。若 Q 就是给定所有决策信息包括菜单后的真实分布，预期同参比不大于零。即使 Q 完全正确，实际样本也可翻正。例中 Q 给 1、3 各 60%、40%，直接取 1，菜单只许 3，模拟改善 0.6，可开门。真实未来恰为 3 时菜单赢 2，条件平均却输 0.4。若 Q 只按速度等有限信息构造，还要考虑遗漏条件、菜单限制缓和预测错误、估计误差和抽样波动。不能凭一行正值判定模拟器错或菜单提供了新信息。〔[C02][C28][N02]〕

### 3.2　性质 42 现有反例会翻转实际胜负

模拟未来全是 2，菜单唯一动作 0.5。修正程序停在 1，模拟改善 1 已过“比菜单好且非负”。真实未来取 0.9，菜单相对它输 0.3。真正的中位数是 2，菜单相对它赢 0.7。另取 100 个 1 和 100 个 3，区间内任意点均为最优。真实未来为 1、菜单动作 1.5 时，中位数选左端或右端，菜单分别输 0.5、赢 1.5。以上是单轴手例，复制到所有帧仍成立。〔[C02][C27][C28]〕

建议保留分数检查，同时独立核最优性。每帧令 x 为解，s 为对非重合点从该点指向 x 的单位向量之和，n 为重合数。精确最优条件为 ‖s‖≤n。否则取次梯度 v=(1−n/‖s‖)s/J。由凸性及最优解在样本凸包内，目标误差至多 max_j ⟨v,x−t_j⟩。全帧同单位平均后可沿用草案 0.001 mm 的目标精度。误差界不保证位置唯一。多解时固定取最优集合中离本窗 p 最近者。初始化、重试和选解只用模拟未来和先验，不能让菜单决定修正的解。改变菜单而固定未来时，同一参数下修正动作和分数必须不变。〔[C02][C28][N02]〕

几何中位数与重合点处理可参照 [Vardi 与 Zhang](https://pmc.ncbi.nlm.nih.gov/articles/PMC26449/)。用预测加经验残差构造情景已有 [Kannan、Bayraksan 与 Luedtke](https://optimization-online.org/wp-content/uploads/2021/01/8201.pdf#page=2) 等先例。文内界由本次直接推导，用来组织实验读法，不主张算法或数学首创。〔[N02][N03]〕

## 4　两个正差能支持到哪一步

我构造了一个只含先验特征的五折世界。每折 200 窗，所有速度相等。廉价特征 w 以 0.4、0.2、0.4 的频率取 −1、0、1，z 独立，以 0.25、0.50、0.25 的频率取 −1、0、1。未来位移和菜单第一项均由廉价特征的同一函数 w(1+z/2) 生成，第二项为 4w。校准的中位数为零。借菜单按同速、不同日、相邻键且低位优先，排列使借来的方向相反或为零。故意给出不合身的借法，用来检验措辞。〔[C19][C22][C29][C30]〕

标准化线性岭回归只学到 w 的缩放。每折的供窗残差对称且中心有质量，几何中位数不动。按相同网格和规则逐一比过，旧臂各 480 项，新臂各 960 项。S 和 W 都得 0.8000 mm，CG 和 R 都得约 0.59995 mm，B 得 0。**F1 约 +0.20005，F4 为 +0.8，F2 和 F3 同为零。** κ 全选 0。奇数位子样本的经验分布也不变。廉价非线性修正可以逐窗复现赢家。〔[C09][C10][C11][C17][C18][C29][C30][C56][C57]〕

这还不只是均值的巧合。两个差在 w 非零的窗上严格为正，其他窗为零。三颗复制同一构造，仍按一个场景一个单位。如果固定动作、有放回均匀抽满 1,000 个场景，抽到全零的概率仅为 0.2 的 1,000 次方。这里是精确分布推论，未实际抽研究数据。两条带同时为正也无法排除全部优势来自旧的规则和菜单对已有信息的表达。〔[C29][C30][N02]〕

**建议第六节改用下面的句子。** 以下“正、负、含零”均指每格各自的原口径配对带，点估计不能代替判档。〔[C02][C03][N02]〕

| 看到什么 | 能写到哪里 |
| --- | --- |
| F1 正、F4 正 | 独立选参后，本窗选择策略在实际未来上优于这条几何中位数修正，也优于这条按速度借菜单的策略。两者都允许使用多未来。F4 包含重调参与门的变化，不把 y 毫米全算给“只换菜单”。〔[C02][C05][C30][N02]〕 |
| F1 正、F4 含零或负 | 仍可写第一项。如 F4 为负应明报借菜单更好。若 W 也要称优于旧 CG，就直接对同抽的 F1+F3 判读。〔[C02][N02]〕 |
| F1 负 | 这轮 R 优于 W。若原来 S 领先，不能写“原结论仍成立”。〔[C02][C14][N02]〕 |
| F1 含零 | 胜负未分，报两端。即使 F2 为正，也不能据此说修正把好处全拿走。〔[C02][N02]〕 |
| F2 或 F3 为正 | 只说对应的扩展策略胜过旧基准。称“对手实测更强”需要 F3 支持。若为负应报退步，含零不宣称到顶。〔[C02][C28][N02]〕 |
| I 为正 | 双方有机会使用情景后，选择相对修正的差向选择侧移动。另看 F2 是否真的进步、F1 是否已经领先。〔[C28][N02]〕 |

如果要说“只换菜单”，用选择臂的整套参数与阈值重新索引借菜单的既有打分，按同一规则允许门随菜单改变，空池另记。若不增加这一诊断，保留上面的策略级读法即可。它与同参比固定实际出手掩码的问题不同。〔[C05][C06][C09][C19][N02]〕

## 5　执行前最小修改与论文取舍

- 第 28、38、41 行。训练残差被额外用于构造模拟未来，是新增用途。把“同一批未来”限定为同窗、同一组参数。独立调参后实际未来集合可以不同。κ 仅允许为 0 时沿原分支逐位回归，含借菜单。加入新候选后的并列顺序也应写定。原选参先在效用容差内比较尺度、岭强度、出手率、门槛序号。κ 放在最后时，即使效用相同也未必优先回退。〔[C02][C09][C10][C11][C12][C17][C19][C20][C21][C56][C57][C58][C59][N02]〕
- 第 77、90、91 行。建议写死主档看 200 份，原排序的奇数位 100 份重选后若正、负、含零分类不一致，两份照报，不作稳定胜负主张。两份共享供窗，同速键排序可能造成系统抽样差别。原 90 份与 180 份比较的批数不同，四行均值偏差最大 0.0037 只描述这次模拟。也不以 11/12 对 9/24 主张检验力更高。〔[C02][C12][C28][N02]〕
- 性质 38 至 45。保留原 κ 退化核、两侧同参数情景逐项对齐、符号例与独立枚举。补上供窗折间接反馈、修正解独立性和多解手例。第 44 项手例的 +0.9 只在强制出手的动作层成立。调参能选择两边都不动，不能要求全链必得同值。模拟记录末尾只列选择和修正的退化结果，没有借菜单逐位证据。〔[C02][C12][C28][N02]〕
- 先用不含研究数据的全尺寸替身量资源。旧模拟每窗只有 3 帧、12 个动作。正式工作量随动作数、帧、供窗、网格和折数相乘。奇数位风险可随全部风险一次累加，但需要重新选参。单独出结果，避免卡住已签项目。若时间只够两臂，优先留 F1、F2、F3、I 和同参拆账，F4 只支撑借法比较。未实测运行时间。〔[C02][C03][C12][N02]〕

**总表与论文。** 同意写“五个 WOMD 模型中，S 相对 CG(F0) 的有符号增量除以原生单换事后上界，最大点估计约为 +3.1%”。各用自己的可替换窗，先求均值再除。按总表显示值，NDPNet、Wayformer、AutoBot、DenseTNT、MTR 依次约为 +0.80%、+2.22%、+3.07%、−121.09%、+0.30%。保留负向例外和原披露限制。分子为校准后两种决策的差，分母为原生菜单事后空间。不能读作兑现率、绝对值最大、总体上限或新方法保证。〔[C14][C28][C60][C61][N02]〕

**论文可直接用的方法句。** We tested whether the comparison depends on scoring swaps against a single predicted residual. Both policies could use the same residual scenarios at any fixed parameter setting. We tuned each policy separately and evaluated both on the same held-out outcomes. 这段限实际完成之后，须标为首读后提出的补充分析。〔[C02][N02]〕

<details><summary>核对范围、可复算文件与文证</summary>

第零步先查两份相邻回执，所交正文摘要相符，记录均为通过。依据为指定原话、现行总表及原设计有关段落。程序只核上述函数及调用处。旧模拟按原始汇总中的 8 组显示值核算，未独立重跑对方 6,000 窗或各批生成器。未开受限封装、逐窗实物、封存概率或标签。未改总表、台账、已签方法或执行安排。未对四格正式程序作生产验收。〔[C01][C02][C07][C08][C12][C14][C23][C24][C25][C26][C28][N01]〕

本机 Python 3.9.13，在任务根目录以 python -B -u 加本目录脚本路径逐一运行，标准输出存 records。audit_r2.py 的 35 项自核通过。paired_example.py 用有理数，按等价的折型合并，利用分布对称性直接求岭系数与中位数，枚举主例的参数，未调用正式程序。bridge.py 用 144,060 组有限输入核恒等式和界，重复的帧与组合不当独立证据。shape.py 用 Matplotlib 3.9.4 从已核二维输出作图。没有随机种子。〔[C27][C28][C29][C30][C31][C32][C33][C34][C35]〕

自拟工具 audit.py 初次解析时把紧贴负数的“（未交带）”读成分数的一部分。诊断原行后，另存 audit_r2.py，仅识别该后缀和更新运行示例，核对项与判据不变。首份中断、原行、差异与复算均保留。〔[C27][C28][C36][C37][C38][C39][C40]〕

本线程扫描覆盖第 34650–34995 行，48 次工具输入，所列破坏性命令无词法命中。扫描后为回读本轮依据、整理私稿及文证核对。外网只核对公开论文，未提交研究材料。原始扫描见 records/trace.txt。〔[C41][C42][N01]〕

SUPERSEDED-OK JUDGEMENT_FUTURES_PAIRED_ARMS_20261229.md 前提，用户的四臂示例和主张，§1、5。〔[C01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_PAIRED_FUTURES.md 前提，本轮评议对象全文，§1–5。〔[C02]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提，起点、方向、分母、重抽和同臂回归，§1–5。〔[C03]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 背景，已签学生与重配对照，保持独立。〔[C04]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 前提，已签的只换菜单对照和分析边界，§2、4、5。〔[C05]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 前提，空池处理，§2、4。〔[C06]〕

SUPERSEDED-OK OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt 前提，原来为何撤题，开头。〔[C07]〕

SUPERSEDED-OK OWNER_REOPEN_SELECTOR_0017_20261229.txt 前提，本次重开范围，开头。〔[C08]〕

SUPERSEDED-OK cl298_core.py 前提，训练目标、拟合、打分和分支，§2、4、5。〔[C09]〕

SUPERSEDED-OK cl253_core.py 前提，网格与并列，§4、5。〔[C10]〕

SUPERSEDED-OK native.py 前提，阈值生成，§4、5。〔[C11]〕

SUPERSEDED-OK supp04_sim_record_20261229.txt 前提，已交模拟记录，§1、5。〔[C12]〕

SUPERSEDED-OK FUTURES_AND_CEILINGS.md 前提，上一稿的判断与修正，开头和§1。〔[C13]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261228_r7_4.md 前提，第七版定稿的§2.1、§4.5，本文§3、5。〔[C14]〕

SUPERSEDED-OK QUESTION.md 前提，原决定在讨论稿中的记载，仅用所引行，开头。〔[C15]〕

SUPERSEDED-OK analysis_core.py 前提，校准表，§2。〔[C16]〕

SUPERSEDED-OK cl245_core.py 前提，排折、严格过门和零延拓，§2、5。〔[C17]〕

SUPERSEDED-OK cl244_core.py 前提，中位数、岭回归，§2、4。〔[C18]〕

SUPERSEDED-OK cl259_core.py 前提，打分与借动作菜单，§2、4、5。〔[C19]〕

SUPERSEDED-OK cl248_core.py 前提，阈值与整段修正，§5。〔[C20]〕

SUPERSEDED-OK cl243_core.py 前提，速度层和原选择分数，§2、5。〔[C21]〕

SUPERSEDED-OK cl240_core.py 前提，供窗池排序，§4。〔[C22]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_FUTURES_PAIRED_ARMS_20261229.txt 前提，判断件回执。〔[C23]〕

SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_PAIRED_FUTURES_2.txt 前提，草案当前回执。〔[C24]〕

SUPERSEDED-OK basis.py 工具，初核脚本。〔[C25]〕

SUPERSEDED-OK basis.txt 前提，初核输出。〔[C26]〕

SUPERSEDED-OK audit_r2.py 工具，修订后唯一执行的完整算术复核。〔[C27]〕

SUPERSEDED-OK audit_r2.txt 前提，§1–3、5 算术输出。〔[C28]〕

SUPERSEDED-OK paired_example.py 工具，五折反例。〔[C29]〕

SUPERSEDED-OK paired_example.txt 前提，§4 反例输出。〔[C30]〕

SUPERSEDED-OK bridge.py 工具，二维验算。〔[C31]〕

SUPERSEDED-OK bridge.txt 前提，§3 反例和界。〔[C32]〕

SUPERSEDED-OK shape.py 工具，解释图绘制。〔[C33]〕

SUPERSEDED-OK shape.txt 工具，绘图环境与输入。〔[C34]〕

SUPERSEDED-OK paired_shape.png 前提，§3 示意图，纯合成。〔[C35]〕

SUPERSEDED-OK audit.py 工具，原版已由 audit_r2.py 接替，只存首次解析记录。〔[C36]〕

SUPERSEDED-OK audit.txt 工具，首次中断，已由 audit_r2.txt 接替，只存首次解析记录。〔[C37]〕

SUPERSEDED-OK parser_observe.py 工具，原行诊断。〔[C38]〕

SUPERSEDED-OK parser_observe.txt 工具，诊断输出。〔[C39]〕

SUPERSEDED-OK parser_fix.txt 工具，修订原因和两版差异。〔[C40]〕

SUPERSEDED-OK trace.py 工具，本会话扫描。〔[C41]〕

SUPERSEDED-OK trace.txt 工具，工具调用扫描原记录。〔[C42]〕

</details>

```claims
C01 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_FUTURES_PAIRED_ARMS_20261229.md | 799b44cb63f8c12d538efe66d2e0643704bbe405debde7e495a4510fdcda25b9
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_PAIRED_FUTURES.md | 6eebddec317da4e93e16edc61ce9fc9c290352b4b4c5021f279eb1dfe669c314
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C07 | sha | T5\cl_mainline_owner_20261225\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt | f5cce37e85981fbfcf80930237f75fc745fad27a2dfb118f1523a66144ee4efa
C08 | sha | T5\cl_mainline_owner_20261227\OWNER_REOPEN_SELECTOR_0017_20261229.txt | 7e53b55c3c9e480c5056d5b5525796576ad341bf936c91d979950dd1151bdb69
C09 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C10 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | b257d36d25b39739ec431b0573a8361c1cda4973c1afdbfe819011e1c58d44ed
C11 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C12 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\supp04_sim_record_20261229.txt | b20c5648cf91b3ae94c5ecb4458712c892f5b3ac39ade946851f344f35ec9cc8
C13 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\FUTURES_AND_CEILINGS.md | 1252e6b4f89ba71ee62ca798634e670993e9eefe235745d649d259a50ea29b35
C14 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C15 | sha | T5\cl_mainline_consult_second_use_20261226\exec\QUESTION.md | 58142d6656461ba694430d59c47fdc0caef82d35b30f65f4d60ab22459b63f34
C16 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\analysis_core.py | 5028de3591189d8d30650ae8c21b05dcdca765c7ecb433ebab6e15df200b8f35
C17 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C18 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C19 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C20 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C21 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl243_core.py | ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6
C22 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl240_core.py | bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e
C23 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_FUTURES_PAIRED_ARMS_20261229.txt | b83cdb2262be5aa78392009930cf65f1da328e824793a19fefde38f699e719d6
C24 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_PAIRED_FUTURES_2.txt | b723b61d443c4a0811dfbc3195436efb59f0030990992e6fc7c274ba0af79fe4
C25 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\basis.py | b2a6cdad850afa57fcb3f2f733e48f38d528dde8645bbb7a8272e5e43d1edbbd
C26 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\records\basis.txt | c6ef3647836ed15295208e7a08406932ebfca232cd08d766b66022f4db0e0941
C27 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\audit_r2.py | 8ed4e553d540db7436554e85083f66e9be852f8fedc967847d6460cacf5d71c0
C28 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\records\audit_r2.txt | be4c9b7ed4d5c01560262e907252cad42adf0da902ed44a7043c34d627b7cecf
C29 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\paired_example.py | 6a2e04f9a21d942d195917ab1be6427418fadc41735594c5cfb737afef0296a9
C30 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\records\paired_example.txt | 72dd38bf4da405d0bec0248211b5889d9f11aaf7f7ed7cdc7c6418ceed37e8b5
C31 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\bridge.py | 81ae23b3b8fca3a44e5879b8a9bc8c0adb7d6c875a7e170e32b9b09d26ba70bd
C32 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\records\bridge.txt | e711467f574587361baff88f813ec383066cdd3eef366a4b7a4b3a74e62b4fa3
C33 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\shape.py | f4ae938e44f99f2806bd59cfa2cb43b2a2d533c39550f78f99617a51c204b8ea
C34 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\records\shape.txt | b72d784f787ebca0f8cab4e9601e104096c41cc41a191bb46687ed80ae1844a1
C35 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\paired_shape.png | d8a6ddef7a8ba27294336f11cf1643e91f4805ba5e837d29f0d4158361f5d9c5
C36 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\audit.py | 6e9218f86df19eac50fa18484f8b8e2dd77f06d43fb71f374810ceba5f730819
C37 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\records\audit.txt | 5f62fc778d0dca54156b9f8901bf60ab8d08f4b3599aed89f56c1c3c2fc23388
C38 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\parser_observe.py | 6bc90d514cfa51f4b1fcf52ac82af977c94587f60399e021665488facc133d32
C39 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\records\parser_observe.txt | b2b40eb3019849c2864373876d0ed43156b77a0d022b8594da665b1c24da80e2
C40 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\records\parser_fix.txt | 6d5b074e3da5043ebd0a0393d3fb26eb03594f5a87fd96df7e2afc346f839f15
C41 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\trace.py | 551ddae570340cc6d029c9bc70ec2f5de7603a1a8eac977e0ba79c1eb6eb2b5d
C42 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\records\trace.txt | 1e3749d141400455fc0d31acfc7baf9bfb9916bf94180a7f83c4dff9bef402fa
C43 | line | T5\cl_mainline_owner_20261225\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt | 7 | contains "选择器的强弱首先没有一个可供参照的标准"
C44 | line | T5\cl_mainline_owner_20261227\OWNER_REOPEN_SELECTOR_0017_20261229.txt | 3 | contains "同意重开 12 月 25 日那条裁定"
C45 | line | T5\cl_mainline_consult_second_use_20261226\exec\QUESTION.md | 382 | contains "选择器的强弱没有可参照的标准"
C46 | line | T5\cl_mainline_consult_second_use_20261226\exec\QUESTION.md | 385 | contains "不添加额外的科学问题"
C47 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\FUTURES_AND_CEILINGS.md | 109 | contains "至少应给直接修正同一批模拟未来作决策的机会"
C48 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 67 | contains "各格自己的可替换窗"
C49 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 68 | contains "三颗先在场景内平均再重抽"
C50 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 170 | contains "return tables[Z.resid_key(K, fold[k])][k]"
C51 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 171 | contains "for K in keys if len(K) <= 2"
C52 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 160 | contains "Z.all_keys(3)"
C53 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 172 | contains "Rout = np.stack"
C54 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl244_core.py | 25 | contains "np.median(E[members], axis=0)"
C55 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl244_core.py | 71 | contains "self.ybar = Y.mean(axis=0)"
C56 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | 121 | contains "c['rate'], c['grid']"
C57 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 121 | contains "[math.inf]+md+[-math.inf,0.]"
C58 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 298 | contains "K5.select_joint3(cs, tol)"
C59 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 300 | contains "K9.select_s(cs, tol)"
C60 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 85 | contains "88.489"
C61 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 123 | contains "2.721"
N01 | nocode | 私人科学讨论的权限及范围，未签署或派发。
N02 | nocode | 作者的推导、科学意见、检查建议及论文措辞。
N03 | nocode | 公开论文出处，见正文链接。
```