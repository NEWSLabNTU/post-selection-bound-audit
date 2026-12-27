# MTR 的两项判断该写到哪里
### 输入次序、首选切换与低速对照 · 主线总表（二）独立复核

Tier 1 - 供负责人讨论。错把同一动作的收益分账当成整个菜单的净价值，会改变论文主张。本稿给出可以直接用原计划检验的界。〔[C01][C02][C04][N01]〕
Action: none

台北 2026-12-26。建议采用低速补页，保留 MTR nuPlan 两张首选拆分表。**次序对照回答同一对象集合的输出是否稳定。签名拆分回答一次已选替换的改善从何而来。若要说“切换给整个菜单增加了多少机会”，还要允许在原首选下重新选动作。** 这三问的答案可以不同。先用现有量判断能否排除大的正增量，暂不新增读取或评分。〔[C01] 33–67，[C02] 16–43，[C13] 130、142–159，[N01]〕

## 一　先看会改变论文的两个结果

1. **低速层里赢 CG，有两种截然不同的写法。** 在 AutoBot 的低层，替换和带门整段修正 CG 都使误差变大，替换少亏。在 NDPNet 的低层，替换本身有正改善。按可替换窗重新归一，这两格低层相对余组的点差仍分别约 9.00、1.66 mm。可替换窗比例解释不了全部组间差。旧两格都属事后描述。〔[C08] 99–149，[C09] 343，[C35] 16–43，[N02]〕
2. **一个容易误报的反例。** 假设事后赢家赚 60 mm，其中 50 mm 记在首选切换项。保持事后表、折外表、同模态上界全都相同，切换相对于固定原首选再择优的净值仍可以分别为 +40、0、−35 mm。哪怕两张表分账差得很远，也只能说所选动作的改善构成不同。〔[C13] 144–159，[C35][C37][N02]〕

**建议论文主句沿用总表（六）的比较次序。** 固定对象预算下，事后择优所见的空间能否兑现，要用决策时选出的动作对照同一先验设计下的直接修正。WOMD 先核三颗支持，再读 W4、W2 与本格 Δ、W1，随后并报 S−CG。台账里内折择臂是另一个自适应对手，和固定 CG 各有用途。速度分析解释对照依赖，nuPlan 切换分析解释事后空间的构成，均不替代 W2。〔[C03] 段首 34208、35248、40870，[C04] 8–14、352，[N01]〕

## 二　WOMD 低速分组的复算和判法

**接受补页的关键修改。** D₀、D₁ 是最低三层及其余七层各自的 S−CG，正号表示替换改善更多。另按输入速度严格小于 0.05 m/s 重做。Iₛ＝D₀−D₁。拟合不变，低层让 CG 回到校准，全窗上 S 对这个对手的差记为 R_CG。给 I、R 加下标只是排版建议，总表第 137 行已把它们用于共同出手集合及 N6 优先策略。〔[C02] 16–21，[C04] 137，[C07] 16–21，[N01]〕

### 2.1　可替换窗更多能解释多少

不可替换窗的两臂均回到校准。组 g 中可替换比例为 ρ_g，组内每个可替换窗的差为 d_g，便有 D_g＝ρ_g d_g。可替换不等于实际出手。用乙部各层已显示的 S−CG 乘层窗数再加和，分别除以组窗数和可替换窗数。下表每个数字均为近似点值，单位 mm。〔[C08] 103–104、119–149，[C09] 343，[C34][C35][N02]〕

|格|低层可换／全部|余组可换／全部|D₀，D₁|Iₛ|d₀，d₁|d₀−d₁|
|---|---:|---:|---:|---:|---:|---:|
|AutoBot|1496／1626|3476／4232|8.293，0.010|8.283|9.014，0.012|9.002|
|NDPNet|975／1492|2272／4366|1.102，0.013|1.089|1.687，0.026|1.661|

对称记账为 $I_s=\bar\rho(d_0-d_1)+\bar d(\rho_0-\rho_1)$，横杠表示两组简单平均。AutoBot 对应 7.838＋0.445，NDPNet 对应 0.975＋0.114。即使不采用这套分账，两个 d₀−d₁ 的符号也不依赖表中三位小数的舍入，误差上限分别小于 0.0012 和 0.0018 mm。这里没有消除不同场景、候选数、门和拟合造成的差异，不能把第一项归因给速度。〔[C34][C35][N02]〕

### 2.2　回退比“集中在低层”更能区分解释

设 π 为低层的全窗权重，s₀、g₀ 为该层 S、CG 相对校准的均值。全窗差 D＝πD₀＋(1−π)D₁。于是 **R_CG＝πs₀＋(1−π)D₁＝D＋πg₀**。原差减回退差正好等于 −πg₀。它和低层 CG 的损益共享同一笔账，不能算两次独立证据。〔[C02] 18–20，[C05] 18–29，[C35][N02]〕

|格|低层 s₀|低层 g₀|原全窗 D|回退后 R_CG|余组对全窗的贡献|
|---|---:|---:|---:|---:|---:|
|AutoBot|−1.113|−9.407|+2.309|约 −0.30|+0.007|
|NDPNet|+1.112|+0.010|+0.291|约 +0.29|+0.010|

优先看 MTR 的 s₀、g₀、R_CG 三列。若 Iₛ、D₀ 都正，R_CG 却负，低层相对优势和全窗输给简单回退可以同时成立。若 s₀ 和 R_CG 也都正，才有“低层相对校准改善、全窗仍赢这条回退规则”的证据。正式读法须分别看对应配对带。旧表用舍入后的逐层值，末位差异不替换原始全精度数。AutoBot 余组中段和高段贡献约 −2.428 和 +2.435，低层 S−N6 对全窗贡献约 −0.288，故不能把这张表写成 W2 的速度解释。〔[C02] 27–39，[C11] 12–21，[C35][N01]〕

### 2.3　给补页两处文字意见

- 把第 27–30 行按两根轴读。D₀ 的符号回答低层胜负，Iₛ 的符号回答相对强弱。Iₛ 的带全正而 D₀ 含零，仍能说低层相对更强，低层净胜尚未确立。Iₛ 全负只表示低层较弱，即便 D₀ 正也可以如此。D₁ 含零不支持“其他速度没有作用”。各量用同一场景抽号、各次组内分母及该次 π，先作差再取分位，空支持不补零。边际带不提供跨模型同时覆盖。〔[C02] 17、27–39，[C05] 22–29，[C06] 9–17，[N01]〕
- 第 38 行“三格相同”建议逐套分组写明。先看三格各自最低三层，再看固定近静止阈值。若第二套不支持，保留“按折内速度排序”的限定。两旧格的速度逐窗一致，第三切点却严格错开，NDPNet 余组里至少 134 窗属于固定近静止组。两旧格事后，MTR 用相同场景检验跨架构复现。正式可用颗数按首读，补页规定至少两颗才合并。〔[C02] 16–21、37–43，[C05] 33，[C08] 86、99–117，[N01]〕

台账段首 36312 的“没有看到存”可更新到字段层。验收定义中 CG 在 F_statistics 和 F_acted，前者须减 baseline，后者能查实际出手。回退把增量置零。真实交付是否完整、速度来源与每窗外折切点是否匹配，仍待原保管方按授权核明。Wayformer 的历史速度核对停在条件四，DenseTNT 保留原正控例外及汇总边界，本稿没有把它们算作速度复现。〔[C03][C04] 12、352–364，[C05] 52–54，[C08] 10–12、97，[C10] 77–85、458–461、514–526〕

## 三　nuPlan 次序证据的上限

**判断件第 33–37 行可再收紧。** 在 07 计时名单的 143,158 个替换中，22 个在两种写回间换首选，分布在 8／100 窗。程序逐项比较原始 64 个查询的概率。最大绝对变化 ε＝0.0209197998046875。设两个赢家为 a、b，两边第一与第二名的概率差为 m_c、m_i。〔[C01][C13] 50、54、130，[C15] 66–76、105–116，[C16] 21–36，[C29][C35]〕

$$
m_c+m_i\le (p_{ca}-p_{cb})+(p_{ib}-p_{ia})\le2\varepsilon.
$$

**两边差距之和至多 0.041840，至少一边的差距至多 0.020920。** 这是切换动作的必要条件。0.0418 作严格上界向内舍入了。取紧凑写回前两项概率 0.058、0.01618，余量均分给另外 62 项。将 ε 从第一项移给第二项即可换首选，原先差 0.04182，头名概率超过次名 3.58 倍。“绝对间隔受限”不保证相对接近，不能把整个窗命名为近平手，也未证明差异来自浮点噪声。另一轮的 0.0003–0.017 来自原生和删除，不能给这批替换作实测注脚。〔[C01] 33–37，[C17] 47–48，[C34][C35][N02]〕

**可直接用于总表第 332 行的更新。** 原来的 32.779、1.37 mm 可分别收紧到 19.812、0.794 mm，仍限同一原生参照、同一动作键、07 的 100 窗等权。按排序上限相加，尾部 8 窗占宽界约 97.2%，实际 H 差额的份额未知。更正件第 5 项宜同列原值与删项值、窗数和等窗权重。令 L_c 为删去两写回间换首选动作造成的紧凑菜单损失，则平均 H_c−H_i ≤ 平均 L_c＋0.794 mm。该式限制向上偏差。若 L_c 很小可先停在此处。若 L_c 大且会改变文字，再讨论获准后做区间。精确距离 d 可用 |e−d| 作另一实现误差的下界，若仅知 d≤u 则用 max(0,e−u)。〔[C01] 49–59，[C04] 332，[C12] 25–45，[C14] 22–29，[C29] 16–34，[N01][N02]〕

名单生成程序沿用 Wayformer 计时名单并核 100 个不同身份。该样本平均 1,431.58 个替换。按正式开发集计数，即使把全部 2,563,170 个动作都算作替换，每个可替换窗平均也至多 1,338.47 个。菜单规模已有差别，不能把这个样本当作正式的 2,915 窗、40 车日来报。未查最初抽窗的随机性。〔[C13] 33–35、130，[C17] 67，[C18] 8–16，[C19] 20–23，[C35][N02]〕

## 四　折外表还能给出一个不用新读数的上界

**请区分两类切换。** 上节比较同一个替换的两种写回。下文固定正式写回，比较原生和编辑后的查询编号。证书账另有自己的原生锚点。AutoBot nuPlan 的百窗比较有 69,776 个替换，无写回切换。AutoBot、Wayformer 的 B4 有切换窗份额、同模态上界等约定。不能据此推定五模型都交了以下同一签名分解。〔[C13] 54、66、104、144–159，[C20] 97–99、307–316，[C21] 55、72〕

设原生首选误差为 E₀，动作 a 后原编号误差为 Eₐ₀，新首选误差为 Eₐ。定义 Mₐ＝E₀−Eₐ₀、Kₐ＝Eₐ₀−Eₐ。M 量原编号轨迹的误差改善，不能读成移动距离。记 h 为事后赢家，g 为嵌套折外 G_direct 选择。含不动，弃权两项均零。H＝M_h＋K_h，G＝M_g＋K_g。原计划的两张探索性表能回答 H−G 中两种有符号差额 M_h−M_g、K_h−K_g 各有多少。G_direct 与 WOMD 的 S、W2 分开。〔[C13] 142–159，[C22] 12–29，[C23] 52–60，[N02]〕

**固定原编号仍允许所有替换。** 令 H_Q＝maxₐ Mₐ，f 为达到该最大值的动作。原 B4 的 H_same 则把切换动作删掉。因 H_Q 至少有 H_same、M_h、M_g 三个可行值，且 H ≥ M_f＋K_f，可得〔[C13] 144–159，[C36][C37][N02]〕

$$
K_f \le H-H_Q = K_h-(H_Q-M_h)
\le \min\{K_h,\ H-H_{\rm same},\ H-M_g\}.
$$

**可先只算汇总界。** 同一颗、同窗、含不动、同一套录制与车日权重下，将右侧三个量分别取均值，再取三者最小值，仍是平均净增量的上限。第三项用折外选择给出一个在原编号下可达到的改善。若上限很小，可限制“切换创造了大量额外空间”的说法。若上限为负，固定原编号重新择优反而更好。上限很大也不能确认正增量。不能把三项均值的最小值当作逐窗最小值的均值。〔[C13] 33、148–159，[C36][C37][N02]〕

### 同样的两张表，净值正负都可能

合成一窗，E₀＝100 mm。A、B 切换，C 不切换。A 的 (Eₐ₀,Eₐ)＝(90,40)，B 是 (b,95)，C 是 (80,80)。折外固定选 C。三种情形都有 H＝60、M_h＝10、K_h＝50、H_same＝20、G＝20、K_g＝0。〔[C34][C35][N02]〕

|b|固定原编号重新择优 H_Q|切换净值 H−H_Q|
|---:|---:|---:|
|95|20|+40|
|40|60|0|
|5|95|−35|

最后一行另让折外选 B，前两条上限仍为 50、40，第三条直接给 −35。自建有限手例把三动作的 27,000 种菜单各配四种折外选择，108,000 次恒等式和不等式均满足。这检验代数与实现，不估计真实出现率。〔[C35][C36][C37][N02]〕

计划要求每个切换的合法替换保留 Eₐ₀，未切换时 Eₐ₀＝Eₐ。候选程序也有对应写入。若实收齐全，精算 H_Q 有算术依据，但它是本轮提出的衍生问题。**先看已有表能给出的上限。** 只有上限仍宽且正文确实需要谈净价值，才值得另议私域汇总。不追加评分，不预先把 H_Q 列作已登记结果。按原顺序锁定三颗原生 Δ_MTR 后方谈策略增益。〔[C13] 152–159、167–179，[C22] 20–29，[C23] 52–60，[N01]〕

## 五　时序、边界与依据

**核心读法有前证，补页时点另记。** 14:58 的决定、原页和 15:09 统筹记录已覆盖分组、组间配对、低层返回校准和重抽分母，且当时未下 06 开读令。补页署时 16:44，台账该版修改时间为 16:45:33，本机核符 16:51:12。台账段首 41077 引用的统筹状态止于 16:01，最近进程观察为 15:56:46。前一快照不能证明后面 43 分钟的访问状态。对照首次 06 正式访问的行政时刻后再标补页全文的先后，保留有前证的核心规则。〔[C02] 5、10、38，[C03][C05][C06] 5–17，[C07] 16–21，[C27] 26–27，[C28][C31][N01]〕

**进度判断。** 同意 WOMD 优先。nuPlan 两颗四笔依次另批，真实环境、双卷和日志交接依当次现场。不同意由 open_failed 恢复一次额度。程序先预约、再开文件、初始化成功才把 opened 置真。原走查将打开失败也计为已花掉。未另核现场或声称 16:01 后有无进程变化。〔[C01] 69–73，[C24] 111–134，[C25] 27，[C26] 11–16、31，[C27] 23–27，[N01]〕

**第 0 步与核对范围。** 两份指定原稿和相邻通过件均核符。科学解释的分歧见上，未见推翻派发依据的实物矛盾。未核“同窗 9 次”的底层动作键、另方两万次模拟原输出、实际首读产品或未披露配对带。未复做前向。逐项依据与脚本运行前后摘要见下。〔[C01][C02][C30][C31][C32][C33][C34][C35][N01]〕

- 前提文件。两稿与[台账定位](records/ledger_basis.txt) [C01]–[C03]，总表与低速方法 [C04]–[C11]，输入次序和原始科学定义 [C12]–[C23]，时序与既有计算 [C24]–[C29]。背景为统筹公开进度及相关原文。台账按题只读，未改稿、审批、登记或台账。〔[C03][C33][N01]〕
- 工具。用 research-core、research-analysis 与 Google Docs 只读。可查[收件](records/input.txt)、[依据](records/sources.txt)、[两格与概率复算](records/calc.txt)、[有限手例](records/witness.txt)。脚本和输出依次为 [C30]–[C37]。新手例与旧表复算是本方分析，不构成执行端额外验收。〔[C30][C31][C32][C33][C34][C35][C36][C37][N01]〕
- 破坏性命令扫描。按本会话本轮记录 6481–6893 行扫描 59 个工具调用，无模式命中。[原样扫描](records/scope.txt)及脚本见 [C38][C39]。手工补核嵌套调用、扫描之后的依据阅读、本文新建和本机 v6 核验。没有接站、调用付费咨询、外发或接触真值与受保护逐窗件。原件不动。〔[C38][C39][N01]〕

SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md 本稿据原页核分组和估计量，读法以补页 01 为准。〔[C02][C07]〕

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_MTR_ORDER_ANALYSIS_AND_PROGRESS_20261226.md | 228f0e139482e2be7fdce8dd3022fc77dcd3845766aaaa880586a59539390c6a
C02 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C03 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\records\ledger_basis.txt | b284240836504a97e5ee159f1c750f903748b1e632b86137a7f25dd6a043e3c1
C04 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C05 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 756a2cafd6838b2f634359d4970af5347655dea19d76663b6939d19170942420
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NOTE_COORD_STATIONARY_BEFORE_06_20261226.md | efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402
C07 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C08 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C09 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C11 | sha | T5\cl_mainline_private_20261226\ROUTE_AND_SPEED_20261226.md | 9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c
C12 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\MTR_WOMD_NUPLAN_SCIENCE_20261226.md | b1949fe509cf24a2685a7084a8d7c875bebcfee6decaaee2b4ca9061a25b6d34
C13 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C14 | sha | T5\cl_mainline_mtr_nuplan_dev_20261225\CORRECTION_01_ORDER_READING_20261225.md | 8d638fd8caa3b9e0d82a22c4df07c8d2c14e9381752f48ad2e568aeca5354bce
C15 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\writeback_mtr_r2.py | 851afc9fa19e50cdafa9bdd4e1173a4aa20028276df99fb641c2702c9ca2de32
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | a4addc0c3bd052247a8aecd96a954311cd625b227556ee05e20c0df764850732
C17 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN_DEV_PREP_20261225.md | 29b6448e70a2f15e63d5b03917f9922bb6342a7e0ead32ac74fb9d10ea43b1b3
C18 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_t3_list.py | beaa6d295b3c656fc5a9fa9e16ace0be772e76c620ec242019b3872ee2e65ec1
C19 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_writeback_start_r2.py | 74a8902129d3ca29d79da1622c609a6d727b797439263eb2ed3544d2f25c7c59
C20 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C21 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C23 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e
C24 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C25 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0
C27 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_START_PC_20261226.md | e47dc1730af4ae33fa6e06b2d0e0e48ce5e889dee47dc87c2808909fdfdd6cd2
C28 | sha | T5\cl_mainline_owner_20261226\OWNER_AGREE_PRESPEC_MTR_STATIONARY_1458_20261226.txt | eef134c9a58f035621ac4b138d670698d5036ac9acab4178a6f41af927d707f5
C29 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\records\envelope.txt | 1209e606963dbfc58e27e54d92bf419db9ac00eb0078d50c0426bcce95b99fc6
C30 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\check_input.py | b5483e41702773f6744ebfa04ec8691a0f9678459bf6e0895f410cdef99693b9
C31 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\records\input.txt | b643c93630af18b00b87cb98617e95a5db24cb3ada83316d4d020aac12b3282a
C32 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\source_check.py | 5b7a07fc2087f99eee189326b70c70125f1196669f4d61a8350f076ca1aedefe
C33 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\records\sources.txt | b7bcf254b406b0570131e665e292ff4dbac9d66549e084dcf3091292d541b1fd
C34 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\calc.py | 3a9353c7fc9d2ee75ca15e153ad691fcc6434f9f821d6f8cf8a44424233cd531
C35 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\records\calc.txt | 2c9fb7c218d9dc0b6f4110d23d24529fa2d534f6dad809eb6b7e41e98ecd50a5
C36 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\witness.py | 2e6c8c2b8ffa911a9a5bf482b2f056fd8b6ddc9ff9a5232d110fb4eb676b5616
C37 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\records\witness.txt | c0230fc0d9dc730398d81a81d27802e8bf408f44d3a4c3594cc7303f98188b8c
C38 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\scope.py | c71a862c94044cab984d4d6333b571416daa59b2e71485ade84bcb441686f4fa
C39 | sha | T5\cl_mainline_private_20261226\science_order_speed_20261226\records\scope.txt | a858883b2ee00175b7805c4cbe8414121715d437559a9130c5348c72f405e2e1
N01 | nocode | 论文用语、证据覆盖、优先次序及本次阅件范围的独立判断。无授权或执行效力。
N02 | nocode | 代数推导、条件论证与合成反例。手例及旧表点算见绑定脚本和输出，均不充作 MTR 观测。
```
