# 要同时应付几个未来，能判断选择器哪里吃亏吗？

Tier 1 - 错误会改变论文的归因和实验优先级。可以由已交的均值与有限手例重新核对。〔[C01][N01]〕
Action: none

仅供负责人与本会话讨论。第七版定稿为唯一总表。这里讨论补充 04 值得回答的问题，不改变补充 03，不签发读取或执行。〔[C01][C03][C04][C05][C41][N01]〕

**结论。** 支持研究多未来，建议把问题改成“在明确指定的未来分布下，预知未来的价值能夹在多窄的范围内”。只看同批最优随 m 掉得多快，不能归因。对真实场景最有分量的一行，是把用模拟未来挑出的动作锁定后，拿留出折实际发生的未来评分，看它能否胜过原 S 或 CG。〔[C01][C02][C18][N02]〕

## 1　原生菜单能排除什么

**K6。** 程序的恢复判据针对 W4、W2 植入。原接收仍限于 r4，P1 未认证，P2 只支持指定植入被打断后衰减，49 项标志保留。CG 和原生最优的直接比较无需以成功检出植入为前提。同意在模型说明和附录清楚披露例外，主句不必重复，仍限定这次评估、可换窗、原生菜单和平均 ADE。此处核对的是程序范围与接收文本，不据代码文件名认证历史部署。〔[C03][C06][C07][C09][C10][C32][C33][C34]〕

**约 38% 的两种读法。** P 是原生输出。令 G 为 CG 相对 P 的平均改善，H 为允许不动的原生单换事后最大改善的均值，Vᴾ 为 S 原选动作在 P 上回放的平均改善。任意只选原生动作的规则 π 都满足 Vπ≤H，故当 G>H 且 G>Vᴾ 时，〔[C02][C03][N02]〕

> (G−Vπ)/(G−Vᴾ) ≥ (G−H)/(G−Vᴾ) ≈ 38%。〔[C18][N02]〕

对事后最优，约 38% 是本批分账的占比。对任何决策时选法，至少约 38% 是仍要留下的比例。分母固定为 CG 对原生回放的约 83.10 mm，不能换成正式 S 的 80.09 mm。用总表显示点值算得 38.001%，显示舍入足以跨过精确的 38.000%，所以保留“约”。这不是总体置信下限。〔[C02][C03][C18]〕

“离菜单多远”的一般证明可以放附录。若用它自检，要按同一支持、权重、逐帧距离和最终带门 CG 输出，最近集合含不动。用未舍入差或预留舍入余量。原设计 q_min 用的是去门先验、只找合法替换，不能直接代用。〔[C02][C03][C13][C42][N02]〕

## 2　建议加一个有符号的尺度比较

每格用自己的可换窗。Δ 是正式 S 相对 CG(F0) 的平均改善。总表 §1.3 与 §2.1 的显示值给出以下结果。〔[C03][C18]〕

| WOMD | H，mm | Δ，mm | Δ/H |
| --- | ---: | ---: | ---: |
| NDPNet | 65.743 | +0.525 | +0.80% 〔[C03][C18]〕 |
| Wayformer | 79.693 | +1.773 | +2.22% 〔[C03][C18]〕 |
| AutoBot | 88.489 | +2.721 | +3.07% 〔[C03][C18]〕 |
| MTR | 74.39 | +0.220 | +0.30% 〔[C03][C18]〕 |
| DenseTNT | 66.140 | −80.09 | −121.09% 〔[C03][C18]〕 |

**建议正文只写点值。** 正差的四格中，S 对 CG 的增量只有原生事后上界的约 0.3%–3.1%。另一格方向相反，CG 甚至超过整个原生菜单的事后最优。四个正点值中，普通配对带支持正差的只有 Wayformer。不要跨格求一个平均比值。〔[C03][C18][N02]〕

Δ 对共同记账起点不敏感，但 H 依赖原生菜单，正式 S 和 CG 的输出可以不属于这个集合。举例，目标 10，原生输出 0，可换到 1，校准起点 4，正式 S 输出 5，CG 输出 2。H=1，Δ=3，比例 300%。所以这个比值表示相对量级，不能解释为从 H 这笔预算里取走了几成。若问 S 兑现了几成校准菜单机会，沿已定 W1 与 H_C 的口径。〔[C03][C04][C13][C18][N02]〕

**7% 尚不能立论。** 最紧的是 AutoBot。把分母固定时，上端 6.147/88.489≈6.947%。同一分子端点配上 87.814 mm 就碰到 7%。我造了两列边际值相同的重抽向量，只改配对，得到 7.025% 和 6.870% 两种上端。它们只证明逻辑可能性。若确需正式带，用每次同场景抽样的 Δ* / H*，分母须为正。若检验 7% 本身，可直接对 Δ*−0.07 H* 做配对比较。分位插值时两种计算不必逐位等价。7% 是看过结果后提出的参照，不能变成事前成功线。Wayformer 的普通带也不能给出实验的最小可检出效应。〔[C01][C03][C12][C18][C39][N02]〕

DenseTNT 要用其余外折选臂的带，有一个可核的理由。总表 §2.4 五折都选 CG，旧程序先定每折选臂、逐窗作差，再对固定差列重抽。因此同支持同抽次下等于固定 CG 的差列。可注明为旧行等价回读。它并没有提供除以随机 H 后的新带。MTR 的 H 也未见合并区间。〔[C03][C11][C12][C14][C35][C36][C37][C38][C39][C40]〕

## 3　两组能改变结论的反例

![合成曲线与真实决策最优的区别](future_panels.png)

图中“真实”指合成世界的已知生成分布。每一帧都可重复同一坐标，另一轴恒为零。原生位置为 0，允许不动。精确枚举见 [输出](records/audit_r2.txt)。〔[C17][C18][C19][C20][C21][C22]〕

### 3.1　先验连条件均值都给对，仍可能把胜负看反

给两个等概率场景类型 X。菜单只有 0 和 2，固定直接修正与生成中心均为 1。世界甲让未来与 X 独立，世界乙按下表生成。甲的共同分布正是乙的两行各半混合。〔[C17][C18]〕

| 世界乙 | Y=−2 | Y=0 | Y=1 | Y=2 | Y=4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| X 为第一类 | 0 | 0.6 | 0.2 | 0 | 0.2 〔[C17]〕 |
| X 为第二类 | 0.2 | 0 | 0.2 | 0.6 | 0 〔[C17]〕 |

两世界每类条件均值都等于 1。两世界事后改善都是 0.8，直接修正都是 0.2。把 Y−1 汇在一起作供窗残差，两个世界会生成完全一样的任意 m 曲线。即便再把一个真实未来混入独立供窗样本，在本例里只看总体均值仍分不出。〔[C17][C18][N02]〕

| 分布 | m=1 | 2 | 5 | 10 | 20 | 决策时最优 | 相对直接修正 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 甲的真实分布，也是两世界共用的供窗分布 | .800 | .480 | .319 | .225 | .159 | .000 | −.200 〔[C18]〕 |
| 乙按场景类型取未来 | .800 | .560 | .454 | .415 | .402 | .400 | +.200 〔[C18]〕 |

乙的两类场景中换到 2 分别平均亏 0.8、赚 0.8。只用预测时能看到的 X 就能第一类不动，第二类换到 2。混池曲线在 m=13 首次低于直接修正，乙的真实决策最优却高于它。共同先验正确、整体分布一致、单未来事后上界吻合，三项合在一起仍不足以证明供窗可替代真实条件分布。〔[C18][N02]〕

### 3.2　真实独立抽样，保留九成也可以完全没有决策收益

将菜单改为 0 和 199，未来以 99.5% 的概率为 100，其余为 0。换到 199 时分别赚 1 和亏 199，期望为 0。对 m≤20，只有每个未来都赚 1 才值得换。因此 Uₘ=0.995ᵐ，U₂₀/U₁ 约 90.92%，最优决策却只能得到 0。稀有的大损失足以使缓慢下降的曲线误导归因。这个例子证明可能性，不给真实模型估发生率。〔[C17][C18][N02]〕

## 4　把单条曲线改成能判两边的量

设 I 包含决策时可用的信息，A 含不动。D(a,Y) 为从共同起点到输出 a 的 ADE 改善。Q 是事先指定的条件未来分布，P 是实际分布。本节限同一菜单、同一输入、固定预测与固定决策规则，先条件于 I 求量，再对 I 平均。〔[C02][C03][N02]〕

- Uₘ 是看过 m 份独立未来后选一个共同动作，在这 m 份上得到的最佳平均改善的期望。V 是只依 I 决定时的最优期望改善。〔[C01][N02]〕
- Lₖ 是看过 k 份后选定同一赢家，另在独立的同分布未来上计分的期望。评价它只需独立，评价时不再改选。G_q 和 G_S 是在该分布下给定策略的改善。S 必须属于所研究菜单才能参与下面的上下界。〔[C02][N02]〕

对任意可执行策略，样本内取最大至少和固定选法一样好。独立计分时，任何用额外独立随机数做选择的策略都不超过最优条件决策。两者给出〔[N02]〕

> max(0, G_S, Lₖ) ≤ V ≤ Uₘ ≤ U₁。〔[C18][C24][N02]〕

右侧的期望单调性可对 m+1 份做逐一留出后取平均证明。对应 [Mak、Morton、Wood（1999），§2.2 定理 1–2](https://calhoun.nps.edu/server/api/core/bitstreams/5dc4883b-9992-4814-924a-a70b1e7cf3cf/content#page=4) 的最小化版本，取负号即可。实际一串前缀可以上升。只有可交换也不足以保证收敛到决策值，把同一个未来复制任意次就始终等于单未来的事后水平。有限菜单、可积、条件独立同分布足以得到相应极限。〔[C18][N02][N03]〕

**沿用二十份预算。** 若给定 I 后独立从 Q 取 20 份，一次全选算 U₂₀。前十份决定的动作到后十份计分，再反过来，平均估 L₁₀。原单换候选对各模拟未来的误差可以复用。若只研究固定的 20 份情景，U₂₀ 是该有限分布的共同最优，不能直接当作生成分布的 V。〔[C01][C18][N02]〕

**第一问，预知未来值多少？** 令 B=max(0,G_S,L₁₀)。预知未来的价值 F=U₁−V，选择器损失 E=V−G_S。〔[C02][N02]〕

> U₁−U₂₀ ≤ F ≤ U₁−B，且 B−G_S ≤ E ≤ U₂₀−G_S。〔[C18][C24][N02]〕

这把“主要来自哪边”变成同一尺度的判别。若 U₂₀ 小于 (U₁+G_S)/2，则 F>E。若 B 高于该中点，则 E>F。落在中间就没有分开。可以直接检验差，无须对很小的未兑现额做除法。前提是这几项全在同一未来分布和同一菜单内计算。〔[N02]〕

**第二问，菜单最优能否胜过 CG？** 若 U₂₀<G_q，任何可执行菜单规则都追不上。若 B>G_q，已有能追上的选法。夹在中间就不判。以上说的是期望，有限样本要核同窗配对不确定性。若要报首个跨线的 m，五个点逐个挑选会带来选择问题。主读可只用两个端点，曲线作描述。〔[C18][C24][N02]〕

### 4.1　为什么生成中心能预先决定胜负

取相对 q 的输出位移 a−q，逐帧单位残差 z=单位方向(Y−q)，零帧取零。记 b=E_Q[z∣I]、σ²=E_Q[‖z−b‖²∣I]，这里的平方范数是帧平方范数的均值。R 是各 a−q 在该范数下的最大长度，h(w)=maxₐ⟨w,a−q⟩，内积按帧平均。〔[C03][N02]〕

把 §4.5 的 D≤g 用在 q 上，把 m 份的投影先平均，再对动作取最大。固定 I 时，〔[C03][N02]〕

> Uₘ−G_q ≤ E_Q h(平均 z) ≤ h(b) + Rσ/√m。〔[C23][C24][N02]〕

第二步用 h 的 Lipschitz 常数 R 和独立平均的方差。若模拟未来以实际 q 为中心且残差中心对称，b=0，直接修正已经是该分布下的最优输出之一。菜单最优在极限中不可能胜过它。此时曲线压到 q 以下可能是生成方式决定的。真实 p_G、p_S 与过门后的 q 有别，不能预设现有项目一定属于这种情形。324 个二维枚举组合中，两端和投影界均成立，含零残差和平均方向为零的例子。〔[C13][C23][C24][C42][C43][N02]〕

残差直接移植需要说明保留了什么条件结构。可对照 [Kannan、Bayraksan、Luedtke，§1–2](https://optimization-online.org/wp-content/uploads/2021/01/8201.pdf#page=2) 对残差与协变量独立、异方差的讨论。即便同速度、同先验均值，朝向和尾部风险也可能不同。这个假设对“查本窗菜单到底有没有信息”的问题尤其敏感。〔[C18][N02][N03]〕

## 5　我建议保留什么

**若另议补充 04，我把真实折外评价排在模拟曲线前面。** 训练侧生成模拟未来，固定生成中心、供体池、允许动作、相同抽号对照与并列规则。外折目标的标签不得进入拟合、供窗残差或选动作。真实未来只负责在动作确定之后计分。查验所需的动作和评分是否已留，不能预设原域可以无条件重建。〔[C01][C03][C04][C05][C13][N02]〕

对这个新选择器 π，在真实分布上即便模拟 Q 不准，仍有 E_P ≥ max(0,Gπ,P−G_S,P)，F_P ≤ H_P−max(0,Gπ,P,G_S,P)。这里 E_P 指实际分布下的选择器损失。若 π 实际胜过 S，证明原 S 留下了可兑现的改进空间。若 π 还胜过固定 CG，就给出这一菜单和信息下的可行见证。落后只说明该选法没做到。若贡献问题仍是换对象相对直接修正的独特价值，至少应给直接修正同一批模拟未来作决策的机会，或将结论严格限于原固定 CG。〔[C02][N02]〕

**五格不能预设都有交叉点。** DenseTNT 原生菜单在真实单未来层面已有结果，校准菜单仍未知。Wayformer 正式 S 在可换窗胜 CG 1.773 mm，普通带 [0.707,2.841]。对能执行正式 S 的校准菜单，若模拟判断所有选法都输，先查分布与支持。NDPNet 原生回放比 CG 约高 0.35 mm，AutoBot 约低 0.87 mm，这两差只给点值。MTR 正式 S−CG 约 +0.22 mm，普通带含零，依然最需要能证明实际优势的选法。不能把原生和校准的曲线混成一条。〔[C03][C18][N02]〕

**决定建议。** 正文收下有符号量级和原生菜单下限。保留多未来作为独立候选议题。若只能用同一份供窗分布在样本内择优，就降为模拟敏感性，不为它占用主读取。若能在冻结的外折规则下同次计分，并完成两侧校验，再讨论是否单列登记。CPU 时间和五格各自可用的记录未实测。〔[C01][C03][C04][C05][C41][N01][N02]〕

<details><summary>原件、范围与复现</summary>

第零步核对用户判断件、相邻回执和五处所引原文，摘要相符。读数取第七版，程序只追本题函数。未开逐窗记录、供窗表、受保护封装、标签或原抽样矩阵。未重跑用户造数，所给三组模拟没有在判断件中列全生成分布和代码，保留为对方报告。本文没有更新总表、派单或改变已签范围。〔[C01][C03][C08][C15][C16][N01]〕

本机 Python 3.9.13。以 python -B -u 分别调用 basis.py、audit_r2.py、projection.py、figure.py，结果存于 records。精确枚举不抽随机数。合成图使用 Matplotlib 3.9.4。若复现，输出另存新目录，保留原件。〔[C15][C16][C17][C18][C19][C20][C21][C22][C23][C24]〕

一次自拟手例修订。audit.py 的百行分位反例没有出现预期的跨线。零基下标 96.525 在两个不同等级之间插值。audit_r2.py 将同一分布两种配对都照原频率重复到 20,000 行，沿用原算法、预期、分位与阈值和全部检查。重复仅还原行数，不构成独立证据。旧件、诊断和单行差异均保留。主脚本 39 项通过。现场脚本未改。〔[C17][C18][C25][C26][C27][C28][C29]〕

本会话工具记录第 34319–34579 行共 35 次调用，扫描未见破坏性词命中。扫描之后仅回看本轮依据、制稿和文证核对。工具同文暂稿 audit 无扩展名，未执行。无接站、受限内容外发或新增读取。〔[C30][C31][N01]〕

SUPERSEDED-OK JUDGEMENT_STRENGTHEN_CEILING_20261228.md 前提，用户本轮建议全文，第 1–5 节。〔[C01]〕

SUPERSEDED-OK FOUR_TERM_HINDSIGHT_S45.md 前提，前稿的风险定义与原生回放，第 1、3 节。〔[C02]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261228_r7_4.md 前提，第七版定稿，§1.3、§2.1、§2.4、§4.3、§4.5、§5，第 1–5 节。〔[C03]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 前提，原补充 03 的范围与校准菜单，第 5 节。〔[C04]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 前提，已签方法的补充限定，第 5 节。〔[C05]〕

SUPERSEDED-OK k6_cells.py 前提，检出检查的读数及逻辑，第 1 节。〔[C06]〕

SUPERSEDED-OK MAINLINE_BOARD_DENSE_20261222.md 背景，早期 K6 披露文字，第 1 节。〔[C07]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_STRENGTHEN_CEILING_20261228.txt 前提，用户所给判断件的原核验记录。〔[C08]〕

SUPERSEDED-OK DENSE_T1_ADMIN_RECEIPT_20261222_r2.md 前提，原始接收对 P1、P2 的限制，第 1 节。〔[C09]〕

SUPERSEDED-OK DENSE_FOUR_RECEIPT_20261222_r2.md 前提，原接受范围与汇总用途，第 1 节。〔[C10]〕

SUPERSEDED-OK deep_sec4_01.py 前提，选臂、固定差、抽样和输出程序，第 2 节。〔[C11]〕

SUPERSEDED-OK deep_02.py 前提，分位定义与配对均值，第 2 节。〔[C12]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提，原读法、校准起点与各自先验，第 4–5 节。〔[C13]〕

SUPERSEDED-OK DELIV_SEC4_20261226_r4.md 背景，原抽号及窗口口径，第 2 节。〔[C14]〕

SUPERSEDED-OK basis.py 工具，原件与行号核验。〔[C15]〕

SUPERSEDED-OK basis.txt 前提，首次核验输出。〔[C16]〕

SUPERSEDED-OK audit_r2.py 工具，有限分布及总表算术。〔[C17]〕

SUPERSEDED-OK audit_r2.txt 前提，显示值复算与合成世界，第 1–5 节。〔[C18]〕

SUPERSEDED-OK synthetic.json 前提，精确枚举所生成的作图输入，第 3 节。〔[C19]〕

SUPERSEDED-OK figure.py 工具，纯合成图。〔[C20]〕

SUPERSEDED-OK future_panels.png 前提，供判断的示意图，第 3 节。〔[C21]〕

SUPERSEDED-OK figure.txt 工具，绘图版本记录。〔[C22]〕

SUPERSEDED-OK projection.py 工具，投影界与上下界自检。〔[C23]〕

SUPERSEDED-OK projection.txt 前提，二维有限例，第 4 节。〔[C24]〕

SUPERSEDED-OK audit.py 工具，首次合成自检，已被 audit_r2.py 接替，仅留证。〔[C25]〕

SUPERSEDED-OK audit.txt 工具，首次输出，已被 audit_r2.txt 接替，仅留证。〔[C26]〕

SUPERSEDED-OK diagnose.py 工具，原输入诊断程序。〔[C27]〕

SUPERSEDED-OK diagnose.txt 工具，分位下标与顺序统计量。〔[C28]〕

SUPERSEDED-OK repair.txt 工具，手例修订原因与一行差异。〔[C29]〕

SUPERSEDED-OK trace.py 工具，本会话扫描。〔[C30]〕

SUPERSEDED-OK trace.txt 前提，扫描覆盖及版本。〔[C31]〕

</details>

```claims
C01 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_STRENGTHEN_CEILING_20261228.md | b44cffb499a44b3a25ef6d57739499a2590fad9d3f39f41949ee216db236a603
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_03\FOUR_TERM_HINDSIGHT_S45.md | f6b053e7249298d6050e1f38e9b974b3ffbc2dff8bae7ddbc94fca8320754e9e
C03 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C06 | sha | T5\cl1329_keyan11\da29\e2e_02\fit29\k6_cells.py | d23889c26c0eb86951979f91bc371b0450771456391db4a9b5fd41dbe1efebe6
C07 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09
C08 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_STRENGTHEN_CEILING_20261228.txt | 6a4b0546719750f19e80b8dcc6c219ebc67ed980d01ede5de1d2750ac67a0bb7
C09 | sha | T5\cl_mainline_operations_20261222\DENSE_T1_ADMIN_RECEIPT_20261222_r2.md | 13dad8ae9b6e5527af915127e9005e4132588b71ecbdad063441e0122c7836fa
C10 | sha | T5\cl_mainline_operations_20261222\DENSE_FOUR_RECEIPT_20261222_r2.md | 8ff6ad15c48c623792e2ed6ad2268946b510eadff9738fd96e7c7d031dbcc49d
C11 | sha | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0
C12 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C13 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C14 | sha | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013
C15 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\basis.py | 9d29d1ef72c762d32502802914ca5df695ecea99f5534fc0ecd1715a3b96a169
C16 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\records\basis.txt | 293893bd6e0fe5039fb6f9e3cdaaa907f688b0aef3450f15c1bd871fc667a52a
C17 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\audit_r2.py | 86c2c9c7a81757e5398b3f06a8f8b38403576523de82bb0d3697a94d8c72c55d
C18 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\records\audit_r2.txt | 76d70835184c42953cbaed86ca10872a1848a4c1b2689de6f6f6ffd3fc9a113b
C19 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\records\synthetic.json | 8ed0198a99d8b3e2efd5d93723a9c592bc4e22e3b3de11fad37e8d7b0f7d4e88
C20 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\figure.py | f07fe1e1067d66e6d5166e4ef2ca309f775a6ef825b5fb8b804e7e0935c095fb
C21 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\future_panels.png | 29027a4236d321a29e7d0439ddf5844b0a96b0c624191d72296cefe6cc8046fd
C22 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\records\figure.txt | 7cc0bfabcb75033f5ab19e01bfc0768e43c0b3ab2fd3c71543ec94823c9757c6
C23 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\projection.py | aafd257b38b1008a172273cc82a9ba5715b5868b2c1be592cf0d9627b9489a0d
C24 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\records\projection.txt | 7d575b5cb8772c55dc454727ecd6fcb670cdef5f1412198c019f5ce9b6a1eea2
C25 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\audit.py | 681f37fa00694a5804601b2af8a40fd030470c71744af3f58a1e7324660b506a
C26 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\records\audit.txt | ffe8e2fbe6ee4f8dba511ec8501f5b03da27db8e5765b9d4ed2ca5c785ba222d
C27 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\diagnose.py | 32270052e34d6a007509ceee95a25de83d973e4a1d0595a5fe970abdfe4d6556
C28 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\records\diagnose.txt | 971b6c447fa85f8dbf08c7fed6ef943d411862ab9ab5e35b618a307475d44bc8
C29 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\records\repair.txt | 52ca920670654a9b45390e8787cd21e218acf4901ae35d47e4d85cd4dc092664
C30 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\trace.py | d1adba238e28b90f4f003f282127ce4e78e3aa1243d8ac8027aef55dc7c595f2
C31 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_04\records\trace.txt | 443d17d576c553e0c3f8566e3dea25c1dc4cebdf47eaa84870e0de5daef0c2b5
C32 | line | T5\cl1329_keyan11\da29\e2e_02\fit29\k6_cells.py | 29 | contains "('W4','W2')"
C33 | line | T5\cl_mainline_operations_20261222\DENSE_T1_ADMIN_RECEIPT_20261222_r2.md | 19 | contains "P1 未认证"
C34 | line | T5\cl_mainline_operations_20261222\DENSE_FOUR_RECEIPT_20261222_r2.md | 28 | contains "保留原 K6 例外"
C35 | line | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | 398 | contains "d[m] = S[m] - G[TEN[c_oof[f]]][m]"
C36 | line | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | 589 | contains "oof"
C37 | line | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | 591 | contains "D.draw_means"
C38 | line | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | 616 | contains "band(Tb"
C39 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 203 | contains "np.quantile"
C40 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 205 | contains "都是 CG"
C41 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 28 | contains "这一版以后不再加项"
C42 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 32 | contains "p_G"
C43 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 36 | contains "p_S"
N01 | nocode | 内部科学讨论的权限边界、来源和未覆盖事项。
N02 | nocode | 作者独立推导、数学反例、分析及研究建议，均无执行授权。
N03 | nocode | 公开方法来源，见文内原文链接。
```