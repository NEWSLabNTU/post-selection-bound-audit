# Request for an independent review: design of a second, mechanism-only use of evaluation labels

You are asked to review a design page before it is executed. The step it governs reads evaluation labels a second time and cannot be undone, so the review is asked to find what the authors missed. The materials follow this request. A is the design page (in Chinese; it is the object of review). B is the current integrated results board. C is the frozen analysis contract with the registered endpoints. D and E are the fitting code in which every decision-time arm is defined. F is the owner's wording of the condition under which this step was approved.

## Background

Study. An audit of hindsight ("oracle") selection of which surrounding agents a frozen trajectory predictor is given, under a fixed input budget: a fixed number of agent slots and a single swap of one slot for one unused agent. The error J is the 3-second top-1 average displacement error, in mm. Four predictors have been read on the WOMD evaluation labels once, under registered endpoints (Material C); a fifth is about to be read.

Decision-time arms (Materials D, E). Within one predictor every arm shares one prior design: a ridge regression from a feature vector to the 30 x 2 residual field of the calibrated output C, nested five-fold. Each arm selects its own ridge strength, scale and gate inside the inner folds. Write u = truth - C, rhat for the predicted residual, p = lambda * rhat for the scaled prediction of an arm, rho(x) for the mean planar length over the 30 frames.
- CG(F0), the gated full correction: outputs C + p where its gate fires.
- N6: a fixed step along one axis per speed decile, sign taken from rhat, with a gate.
- S, the selection policy: among the displacements d_a = V_a - P that real single swaps produce in this window (V_a the top-1 output after swap a, P the native top-1) it takes the one with the highest predicted gain under residual p, and outputs C + d* where its gate fires.

Registered endpoints: W4 = N6 - C, W2 = S - N6, W1 = S - C. They have been reported as registered and are not touched by this step.

What changed. The team now takes the family of no-input-change corrections under the same prior design as the reference for selection methods, with CG(F0) as the main comparator, because the unconstrained maximiser of S's own score is the full predicted residual. Per replaceable window, S minus CG(F0) is +0.53, +1.77, +2.73 mm for three predictors and about -80 mm for the fourth (Material B, section 3). These differences mix three things: the restriction of the displacement to real swaps, different abstention, and different selected parameters.

The step under review (Material A). On the four cells already read, with the pinned fitting program, folds and features, compute four things and no more:
1. A matched three-arm comparison at S's selected parameters: (a) real displacement d* with S's gate, which is S; (b) full correction p with S's gate; (c) full correction p with a gate on its own score at the same threshold; and (d) CG(F0) at its own parameters. Report the telescoping split S - CG(F0) = (a - b) + (b - c) + (c - d).
2. Swap after correction: the signed gain a of adding S's original pick d* on top of the output of CG(F0) (and of N6); and, as description, the hindsight best swap on that origin.
3. The exact hindsight bound H_C on the calibrated menu {C} and {C + d_a}.
4. Per window e = rho(u - p), q = rho(p - d*), delta = rho(u - p) - rho(u - d*), with delta tabulated in four bins of q / e. The inequality -q <= delta <= min(q, 2e - q) holds window by window (checked numerically by the team).
Reading rule (Material A, section 7): each quantity entering the outcome table is read per cell from its 95% scene-paired band as positive, negative, or not resolved; no pooling across cells; no adjustment across quantities; it is labelled mechanism analysis, not a registered endpoint.
Controls (Material A, sections 4 and 5): recomputed registered increments must equal the stored first-read tables window by window; the same program first runs end to end on four kinds of constructed labels; exhaustive computation on a small synthetic ledger.
The owner's condition (Material F): the process is to stay clean and no extra scientific question is to be added.

## Questions

1. Identification. For each of the four quantities, say what it identifies and what it does not. In particular: is the split in item 1 well defined, and how much does its reading depend on the chosen path; is arm (c) defined unambiguously; does the quantity a in item 2 support the sentences attached to it in section 7 of Material A?
2. Reading rule. Is the three-level rule adequate for the sentences in section 7? Name a concrete outcome under which it would lead to a wrong sentence in the paper, if you see one. Is the absence of any adjustment across quantities and cells defensible for an analysis labelled as mechanism analysis, and what wording would you require?
3. Pipeline faults. For each pass criterion in section 5 the page lists a fault that would also pass and the check that blocks it. Name faults that pass all listed checks. State for each the smallest additional check.
4. The claim attached to H_C: "where the gain of the direct correction exceeds H_C, no selector choosing on this menu can match it, so the selector question is closed for that cell". Is the inference valid as stated? What must be true of S's output set for it to hold?
5. Second use of labels. What risks does a second pass over labels already read create for the registered conclusions and for the new ones, given the rules in section 8? Is there a wall the page lacks? Is there any item among the four that should not be computed on labels that have been read?
6. Economy. If one of the four items adds nothing that the other three do not already give, say which. The team will not add items beyond the four unless an addition is needed to read one of them; if you think one is needed, say which reading fails without it.
7. Missing facts. List any fact you needed and did not find in the materials.

Please answer each question separately, give reasons, and say where you are unsure. A short verdict line per question is welcome.
===== Material A =====
# 设计页第二版：已读四格第二次用真值的机制读取

Tier 3 - 若这里判错，多读一次真值却量不到要量的东西，读取不可撤回；恢复途径：本件定设计，不批读取，放行另批 [N01]。
Action: none
写于 2026-12-26 10:09，主线总表（二）（Claude 对话）。它接替同目录的第一版 [C05]。负责人已同意做，条件是流程干净、不添加额外的科学问题 [C01]。收件：负责人；经统筹交科研（11），机器 241 [C08]。

与第一版的差别，都是答统筹的三点 [C06]：
- 结果表里“接近零”“远低于”这类词删掉，换成按带判的三档（第七节）。 [N01]
- 写明各格用评分绑定的账本，DenseTNT 是统一 B（第二节）。 [N01]
- “修正之后再换”写明进结果表的是哪一个量（第二节第 2 项、第七节）。 [N01]
- 第一、三、四、八节的意思没有变；第五节加一行检查；第九节写明执行方。 [N01]
- 本版送一次跨家族复核，复核回来以前执行方只做第 1 步只读核对和验收计划，不读真值 [C06][N09]。

## 一　它为论文的哪句话服务

- 贡献二：同一先验设计下不换对象的修正一族，是选择方法的对照；主对照是 S 的打分去掉菜单限制后的那一条，即带门的整段修正 [C02]。
- 现有的 S 减带门整段修正，两条臂各选各的参数，差值里混着三样东西。这次读取把它做成同参数的配对，并量出校准菜单上的事后上界 [C03][N02]。

## 二　量什么：四项，不加

范围：Wayformer、AutoBot、DenseTNT、NDPNet 四个已读的 WOMD 格，每格三颗。用首读钉住的拟合程序、同一折分、同一批特征 [N02]。

账本：每格用它首读评分时绑定的那一份预测账本。DenseTNT 是统一 B，不是 12 月 14 日从 133 导出的那一份 [C07][C06]。各格账本的路径与身份由执行方第 1 步从首读的绑定记录读出并报，不手抄 [N09]。

记号：C 是校准输出，u 是真值减 C；p 是某条臂选中的尺度乘预测残差，就是要加到 C 上的整段修正；d* 是 S 按登记的打分在本窗选中的真实位移；ρ 是前三十帧平面长度的均值 [N02]。

1. **同参数的三臂。** 取 S 在该外折选中的岭强度、尺度和门，算三条输出相对校准的增益 [N02]：
   - 甲：真实位移 d*，用 S 的门。它就是 S [N02]。
   - 乙：整段修正 p，用 S 的门，就是与甲同一批窗出手 [N02]。
   - 丙：整段修正 p，用它自己的打分过同一个门 [N02]。
   - 再取带门整段修正自己选中的参数算丙，记作丁；丁就是登记的 CG(F0) [N02]。
   - 分解走这一条路，事先写定：S 减 CG(F0) =（甲 − 乙）+（乙 − 丙）+（丙 − 丁）。三项依次叫位移受限、弃权不同、参数不同 [N02]。别的路会给出别的分法，不报 [N02]。
2. **修正之后再换。** 起点取带门整段修正的输出，另取 N6 的输出。位移照旧是替换后首选减原生首选 [N02]。
   - 进结果表的量：S 的原选 d* 叠加在起点上的带符号增益，记作 a。S 不出手的窗 a 记零 [N02]。
   - 另报、不进结果表的量：逐窗最好的那个替换在该起点上的增益（不低于零）的均值。它是该起点上的事后上界，属于描述 [N02]。
   - 不另立一条“修正之后重新挑”的策略：同一先验下，整段修正加上去以后预测的剩余残差是零，任何位移的预测增益都不为正，这条策略不会出手 [N10]。N6 起点上重新挑是新问题，这次不做 [C01]。
3. **校准菜单上的事后上界 H_C。** 起点是 C，菜单是各替换的位移加在 C 上，含不动。报均值；报 S、带门整段修正、N6 各自的增益与它的差和比 [N02]。
4. **逐窗两个量。** e = ρ(u − p)，预测修正自己的误差；q = ρ(p − d*)，预测修正到所选真实位移的距离；δ = ρ(u − p) − ρ(u − d*)。按 q 不超过 e 的一半、一半到一倍、一倍到两倍、超过两倍分四档，报每档的窗数和 δ 的均值 [N02]。

口径：每个量都报每可替换窗均值和全部窗均值；带用做强第一、二批同一种场景配对的 95% 带，三颗合并 [C03][N02]。

留存：上面各量的逐窗值，与标签同级保护，留在主机。DenseTNT 的数进受限文件夹 [N02]。

## 三　能分开和不能分开的

- 能分开：S 相对带门整段修正的差，来自位移受限、弃权还是调参 [N03]。
- 能分开：S 的原选叠加在修正之后，是还有增益，还是被修正顶掉 [N03]。
- 能分开：直接修正相对校准的增益，与校准菜单上的事后上界谁大。前者更大时，任何在这份菜单里挑的选择器都不如它，这句话不靠选择器 [N03]。
- 不能分开：候选前向里有没有先验之外的信息；最好的选择器能拿到多少 [N03]。

## 四　对照

- **恒等对照。** 重算出的 S、带门整段修正、N6、C 的逐窗增量，与首读私表逐窗相等，容差沿首读登记的。不等就停 [N04]。
- **造的真值。** 在各格自己的账本上，沿用 MTR 起 06 之前那一趟的四种造的真值：空白、只有不换对象修正够得着的信号、只有真实位移够得着的信号、两样都有。同一程序先在它们上面跑通全链 [N04]。
- **小账本穷举。** 合成小账本上用穷举算 e、q、δ、a 和校准菜单上界，与程序逐窗比 [N04]。

## 五　通过标准、能混过去的错、拦它的检查

| 通过标准 | 也能通过的管线错误 | 拦它的检查 |
|---|---|---|
| 恒等对照逐窗相等 [N05] | 新量取了别的折的预测残差，旧量不受影响 | 小账本穷举；该失败的例子：把外折的预测残差换成内折的 |
| −q ≤ δ ≤ min(q, 2e − q) 逐窗成立 [N05] | p 的符号取反，界照样成立 | “只有不换对象修正够得着”的造的真值下，整段修正的增益为正；符号取反则为负 |
| 甲 − 乙、乙 − 丙、丙 − 丁三项之和等于 S 减 CG(F0)，丁逐窗等于首读的 CG(F0) [N05] | 两项互换 | 把 d* 换成 p 的构造下，位移受限一项为零；“只有真实位移够得着”的造的真值下，这一项为正 |
| 校准菜单上界不小于 S 的增益，逐窗 [N05] | 起点用了原生输出 | 上界均值落在已存的区间里 [C04]；该失败的例子：起点换成原生 |
| −ρ(d*) ≤ a ≤ min(ρ(d*), 起点自己的误差) 逐窗成立 [N05][N10] | 位移取成相对校准输出的差 | N6 不出手的窗上，N6 起点的 a 逐个等于校准起点的；该失败的例子：位移改成替换后首选减校准输出 |

## 六　分辨力

现有 S 减带门整段修正的同时带（全部窗口径）：NDPNet [−0.132, 0.714]，Wayformer [0.299, 1.666]，AutoBot [−1.144, 5.763] [C03]。拆出来的各项，带宽大致同量级；AutoBot 上比它的带窄得多的分项分不出来 [N06]。

## 七　怎么判，和各种结果对应的话

判法写在结果之前 [N07]：
- 每个进结果表的量，在每一格读它的 95% 配对带。带的下端高于零记“正”，上端低于零记“负”，带含零记“分不出” [N07]。
- “分不出”不写成“没有”或“为零”；只写这个分辨力下分不出，并报带 [N07]。
- 一句话要说“各格都如何”，就要每一格各自落在那一档；不做跨格合并的检验 [N07]。
- 这是机制分析，不是登记终点；每个量各读各的带，不为多个量另调水平。论文里照此写明 [N07]。

| 量 | 档 | 论文能写的话 | 下一步 |
|---|---|---|---|
| 位移受限项（甲 − 乙）| 负 | 这一格里，把同一份预测修正限制在真实替换的位移上有代价 | 不加实验 [N07] |
| 位移受限项 | 正 | 这一格里，真实位移比整段修正好；与第 4 项的分档对照着读 | 模型内改变先验质量的实验，另议 [N07] |
| 位移受限项 | 分不出 | 这一格里分不出位移受限的代价 | 不加实验 [N07] |
| a，带门整段修正的起点 | 正 | S 的原选叠加在修正之后还有增益 | 把叠加写进主表 [N07] |
| a，带门整段修正的起点 | 负 | 修正之后再加 S 的原选是亏的 | 不加实验 [N07] |
| a，带门整段修正的起点 | 分不出 | 这个分辨力下看不出叠加的增益 | 不加实验 [N07] |
| 带门整段修正的增益减 H_C | 正 | 在这份菜单里挑的任何选择器都不如直接修正 | 这一格的选择器问题到此为止 [N07] |
| 带门整段修正的增益减 H_C | 负 | 上界仍高于直接修正；报 S 与直接修正各占上界的比例和带 | 不加实验 [N07] |
| 带门整段修正的增益减 H_C | 分不出 | 直接修正与校准菜单上界分不出高低 | 不加实验 [N07] |

同一个量的三档各对应不同的话 [N07]。弃权不同、参数不同两项和 N6 起点的 a 只报数和带，不进结果表 [N07]。

## 八　干净的规矩

1. 量的就是第二节四项。结果出来以后不加项、不换定义；要加，另请负责人的话 [N08]。
2. 程序摘要在第一次读真值之前记下。先在造的真值上跑通全链。读真值一次成功；失败就停下报告，重读由负责人定 [N08]。
3. 第二节列的表全报，不挑 [N08]。
4. 登记终点照登记报，不重算、不改写。这次的量写成机制分析 [N08]。
5. 每次读取照旧记访问记录 [N08]。

## 九　次序与请执行方交的

- 执行方是科研（11），机器 241；它手上排第一位的是几何零模型定稿，这一件排在其后 [C08]。
- 读真值排在 MTR WOMD 首读之后，一套程序 [N09]。
- 第 1 步只读核对并一并报：四格各自首读的程序树与摘要、绑定的账本路径与身份、真值来源与访问记录的位置；预测残差场能否按原程序确定地重算；每格每颗的用时与内存估计 [N09]。
- 验收计划由执行方写，第五节每条性质一行，摘要在第一次运行前记下 [N09]。
- 放行之前交实跑走查和易逝证据清单两件；逐格读取由负责人批 [N09]。
- 我对各结果的概率已另行封存 [N09]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226.md 本件就是它的第二版 [N01]

```claims
C01 | line | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | 4 | contains "同意，但是要注意流程要干净，不要添加额外的科学问题"
C02 | line | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | 3 | contains "：同意"
C03 | sha | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r3.md | c9f0eee47e8bf690ffdd18d9925ff48e02e47cc2dd2ea9594be39d3cf59fffed
C04 | sha | T5\cl_mainline_calibrated_menu_20261222\MENU_COSINE_20261222.md | 47fb4a845e13d45e5fa06316a1d3e8b8e5c2aa9f170a00866e83f534ff9d562b
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226.md | 7d8f538e4e9757c04c2e8befe95aeb464784a329af02ffe6a127fe880ddbf403
C06 | line | T5\cl_mainline_owner_20261226\COORDINATOR_MSG_1003_20261226.txt | 5 | contains "DenseTNT 请写明走评分绑定的 B 账本"
C07 | line | T5\cl_mainline_owner_20261226\COORDINATOR_MSG_1003_20261226.txt | 4 | contains "批准切换至统一 B"
C08 | line | T5\cl_mainline_owner_20261226\COORDINATOR_MSG_1003_20261226.txt | 6 | contains "执行方定科研（11），机器 241"
N01 | nocode | 本件的定级、范围、收件、与第一版的差别
N02 | nocode | 要量的四项、记号、口径与留存；三臂的构造取自基线角色咨询答复，界取自同一答复，我已复算（run_dvp3g87bhkvwjxk6vmyds8hhnd）
N03 | nocode | 设计能分开与不能分开的解释
N04 | nocode | 三类对照
N05 | nocode | 通过标准、能混过去的错与拦它的检查
N06 | nocode | 分辨力的估计，带取自总表（六）第三版第 3 节
N07 | nocode | 判法、各档对应的论文句子与下一步
N08 | nocode | 负责人“流程干净、不加额外科学问题”这一条件落成的五条规矩
N09 | nocode | 次序、执行方第 1 步与交付要求；复核回来以前不读真值
N10 | nocode | a 的两条界与“修正之后重新挑不会出手”，我在四十万个随机窗上验算过，没有越界（run_4thwqhmn2x6ne3b8dq982wwyep）
```
===== Material B =====
# 论文主线总表（六）第三版

Tier 1 - 若这里有错，后面的读法和派发会跟着错；本件整合已出的数、读法和已定的路线，不动任何正式数，可改 [N01]。
Action: none
写于 2026-12-26 01:06，主线总表（二）（Claude 对话）。本件含 DenseTNT 的内部读数，不外传 [N01]。它接替总表（六）第二版（同目录 `MAINLINE_BOARD_6_20261225_r2.md`）[C12]。规矩：论文要用的实验结果都进本表，按逻辑整合，不按时间堆 [C07]；后面的方向和路线也记在本表，见第 9 节 [C13]。

与第二版的差别 [N01]：
- 主对照换了：标准是“同一先验设计下不换对象的修正一族”，主对照是带门的整段修正；N6 的登记读数照报（第 3 节）。 [N01]
- 更正第二版第 3 节一句错话：各臂不是一起选参，是各选各的。 [N01]
- 做强第二批的数进表：实现比例一、可替换窗上的校准增益、S 减折外选出的直接修正、跨架构各行（第 1、2、3 节）。 [N01]
- 12 月 22 日写下的那条规则，NDPNet 读完后结算：命中（第 4 节）。 [N01]
- “更强的选择器”撤下；三层量的中间一层改用不靠选择器的量来夹（第 0、8 节）。 [N01]
- 新增第 9 节：方向、路线和各件的状态。 [N01]

## 0　课题、三项审计和三层量

课题原话：在固定输入对象预算下，轨迹预测的事后最优对象选择上界，在多大程度上反映了决策时真正可以利用的选择机会 [C06]。三项审计 [C06]：事后收益由什么构成（第 2 节）；同等信息条件下的输出修正拿到多少（第 3 节）；真的换对象比输出修正多拿多少（第 4 节）[N03]。

论文里要分开的三层量 [N03]：**被测策略实际拿到的 ≤ 决策时信息下最好能拿到的 ≤ 看过未来才拿到的**。第一个差是策略不够好，第二个差是未来不可知。现有实验量了两头。中间那一层没有可参照的强弱标准，不靠做强选择器去逼近 [C16]；改用三样不靠选择器的量来夹：同一先验设计下不换对象的修正一族（第 3 节）、选择器要到多准才不亏的门槛（第 2 节）、校准菜单上的事后上界（第 9 节）[N03]。

一句话的现状：事后单换上界每可替换窗 66 到 90 毫米。它的三分之二来自逐窗知道该不该走位移最大的那一步，而这一步不看答案照走是亏的；换一份别的场景的误差重选，还能复现 73% 到 79% [N03]。决策时的策略相对校准拿到 1 到 20 毫米；同等信息的输出修正拿到的与之相当，在 DenseTNT 上一条线性修正相对原生的增益超过整个事后上界 [N03]。

第三版补一句：对着主对照，换对象每可替换窗多 0.5 到 2.7 毫米（NDPNet、Wayformer、AutoBot），在 DenseTNT 上少 80 毫米；事后赢家换一个架构就不一样（第 2、3 节）[N03][N04]。

## 1　主表（WOMD，可替换窗，三颗平均，毫米）

各臂与事后上界在不可替换窗上相对校准的增量全为零，所以取可替换窗不丢信息 [C03][C04]。

| 量 | NDPNet | Wayformer | AutoBot | DenseTNT | MTR | 出处 |
|---|---:|---:|---:|---:|---|---|
| 可替换窗 / 全部窗 | 3,247 / 5,858 | 3,247 / 5,858 | 4,972 / 5,858 | 3,247 / 5,858 | 待首读 | [C04] |
| 事后单换上界 H（原生菜单）| 65.743 | 79.693 | 88.489 | 66.140 | 待首读 | [C02][C08][N04] |
| 同上，四模型共同的 3,247 窗 | 65.743 [62.662, 68.924] | 79.693 [75.799, 83.695] | 90.482 [86.018, 95.163] | 66.140，带未出 | 待首读 | [C02][N04] |
| 校准增益 B（校准比原生）| 0.22 [−0.08, 0.52] | 2.55 [1.59, 3.51] | 5.80 [4.43, 7.19]；共同窗 5.32 | 2.55 [1.63, 3.44] | 待首读 | [C17][N04][N07] |
| W4，N6 比校准 | 0.169 [−0.330, 0.657] | 1.060 [0.368, 1.740] | 18.151；共同窗 18.321 [15.029, 21.591] | 21.83，带未出 | 待首读 | [C02][N02][N04] |
| W2，S 比 N6 | 0.908 [0.166, 1.638] | 2.607 [1.496, 3.757] | 1.424；共同窗 2.324 [−0.119, 4.816] | −6.75，带未出 | 待首读 | [C02][N02][N04] |
| W1，S 比校准 | 1.076 [0.306, 1.852] | 3.667 [2.245, 5.105] | 19.575；共同窗 20.645 [17.421, 23.885] | 15.08，带未出 | 待首读 | [C02][N02][N04] |
| **实现比例一**：S 选中动作的原始菜单增益 ÷ H | 0.017 [0.005, 0.029] | 算不了，没有存选中的编号 | 0.246 [0.219, 0.273]；共同窗 0.244 [0.211, 0.275] | 0.221 [0.188, 0.254] | 首读后可算 | [C17][N04][N07] |
| **实现比例二**：W1 ÷ 校准菜单上界 | 无区间 | 0.75% 至 28.62% | 4.46% 至 47.48% | 无区间 | 首读后精确可算 | [C10][N05] |
| 规模对照：S 相对原生的总增益 ÷ H | 2.0% | 7.8% | 28.7% | 26.7% | 待首读 | [C17][N04] |
| 规模对照：N6 相对原生的总增益 ÷ H | 0.6% | 4.5% | 27.1% | 36.9% | 待首读 | [C17][N04] |
| 规模对照：CG(F0) 相对原生的总增益 ÷ H | 1.2% | 5.6% | 25.6% | 147.7% | 待首读 | [C17][N04] |
| S 出手占可替换窗 | 0.436 | 不低于 0.352 | 0.769 | 0.952 | 待首读 | [C03][N04] |
| N6 出手占可替换窗 | 0.171 | 不低于 0.467 | 0.388 | 不低于 0.154 | 待首读 | [C03][N04] |

- 带是共同支持上的场景配对 95% 带；NDPNet 与 Wayformer 的可替换窗就是共同支持 [C02]。DenseTNT 的 W4、W2、W1 是全部窗均值除以可替换窗占比得到的点值，全部窗的带在第 5 节 [N02][N04]。
- **规模对照不是实现比例。** S 的输出是校准加位移，不在原生菜单里；直接修正更不在。这三行比的是两类干预的大小，留着，因为“一条线性修正超过整个事后上界”本身是结果 [C09][N03]。
- 实现比例一：S 选中的那个替换，放回原生菜单上只拿到上界的 1.7%（NDPNet）和 24.6%（AutoBot）[C17]。S 相对原生的总增益里，其余来自校准和位移加在校准输出上 [N03]。
- 实现比例二在已读四格上的精确值要第二次用真值；现有区间来自校准菜单稿 [C10]。第二次用真值已定要做，精确值由机制读取给出（第 9 节）[C15][C23]。MTR 首读留了全部替换的校准起点增益，读完就能精确算，并能分成“没出手、全有害、排错”三部分 [C11][N05]。

## 2　审计一：事后上界由什么构成

代表动作各行是在含删除的菜单上算的，只含替换的版本在补 [C02][N05]。

| 量 | NDPNet | Wayformer | AutoBot | DenseTNT | 出处 |
|---|---:|---:|---:|---:|---|
| 8 个代表动作拿到全菜单上界的 | 0.988 | 0.982 | 0.988 | 0.994 | [C02][C08][N04] |
| 4 个代表 | 0.935 | 0.931 | 0.941 | 0.964 | [C02][C08][N04] |
| “不动”加位移最大的一步，逐窗知道该不该走 | 0.663 | 0.675 | 0.703 | 0.743 | [C02][C08][N04] |
| 不看答案照走这一步，每可替换窗均值 | −70.65 | −48.97 | −29.70 | −45.95 | [C08][N04] |
| 这一步有利的占比 | 35.6% | 40.2% | 44.9% | 42.9% | [C08][N04] |
| 这一步，选择器要到多准才不亏（按同类窗的平均收益算）| 59.2% | 56.2% | 54.6% | 59.2% | [N02][N04] |
| 准确率 80%、召回 50% 时拿到上界的 | 21.1% | 22.9% | 24.6% | 23.7% | [N02][N04] |
| 上界里再往下搜才拿到的 | 33.7% | 32.5% | 29.7% | 25.7% | [N02][N04] |
| 最大输出位移均值，全部窗 | 202.2 | 203.3 | 203.4 | 190.3 | [C02][C08][N04] |
| 换成别的场景的误差后重选，留下 | 未出 | .732 | .791 | .788 | [C01] |
| 赢家照搬到另一颗，留下 | .175 | .108 | .414 | .167 | [C01][C02][N04] |
| 按输出位移搬到另一颗，留下 | .386 | .307 | .462 | .309 | [C02][C08][N04] |
| 按最终轨迹搬到另一颗，留下 | .598 | .632 | .618 | .516 | [C02][C08][N04] |
| 三颗共用一个动作 ÷ 各自最优 | .772 | .733 | .821 | .784 | [C02][C08][N04] |
| 含删除动作时，不可替换窗上的上界 | 66 | 69 | 80 | 57 | [N02][N04] |

读法 [N03]：

- **上界是一个大而两头都有的响应里，事后只留下有利那一半。** 位移最大的那一步，有利时均值约 +115 到 +139，有害时约 −167 到 −177；照走是亏的，逐窗知道该不该走，就拿到上界的 66% 到 74% [C08][N02]。第一版叫它“方向位”不准：是取舍，不是方向 [C09]。
- **起作用的响应很少，四个模型几乎一样**：8 个代表拿到 98% 以上 [C02][C08]。
- **上界的大小大半能用别的场景的误差复现**：73% 到 79% [C01]。这句只说重选能复现多少，不等于“这部分拿不到”[C09]。
- **赢家是谁不稳，机会本身三颗共有**：照搬留下 11% 到 41%，三颗共用一个动作拿到各自最优的 73% 到 82% [C01][C02]。三颗对的是同一个未来，所以这说的是事后 [N03]。
- **DenseTNT 记录与流对不上，原因已查明**：上一批读的是另一份账本，不是评分绑定的那一份；在绑定的账本上性质成立，上表的 DenseTNT 各格是重跑后的数 [C08]。两份账本为什么不同还没查到 [C08]。

跨架构，共同 3,247 窗，同一份未来；键是换出对象与换入对象 [C17]：

| 一对 | 键对上的比例 | 事后赢家相同的窗 | 赢家照搬后留下（两个方向）| 出处 |
|---|---|---|---|---|
| NDPNet 与 Wayformer | 99.0% | 2.5%（81 / 3,246）| 8.7%，3.3% | [C17][N07] |
| NDPNet 与 DenseTNT | 键完全相同 | 3.0% | 4.9%，−7.3% | [N04] |
| DenseTNT 与 Wayformer | 99.0% | 2.6% | 5.1%，5.7% | [N04][N07] |
| 含 AutoBot 的各对，和多模型的共同比 | 45.2% 与 63.7% | 先不读 | 先不读 | [C17][C22][N07] |

- **事后赢家不随架构走。** 同一批窗、同一份未来，两个架构事后赢家相同的窗不到 3%；把一方的赢家照搬给另一方，留下不到一成，有一个方向为负 [C17][N04]。三颗之间照搬留下 11% 到 41%（上表）[C01][C02]。事后赢家不像是场景的属性 [N03]。
- **含 AutoBot 的各行先不读。** 它的键对上 NDPNet 键的 45.2%、自己键的 63.7%，对不上的记了零，会把比值往下压；要先出键的结构表，再在共同键上重算 [C17][C22]。
- **响应的大小。** DenseTNT 的替换位移中位数三颗是 0.75、1.19、1.21 毫米，95% 分位 70.8 到 73.3 毫米；大多数替换几乎不动输出，上界靠的是尾部（后半句是推断）[N04][N03]。
- **选择器的门槛。** 位移最大的那一步，要认对五成五到六成才不亏；认对八成、召回一半，拿到上界的两成出头 [N02]。这是不靠任何选择器的一把尺 [N03]。

## 3　审计二：同等信息条件下的输出修正

### 3.1　标准与主对照（12 月 26 日定）

- 标准是**同一先验设计下不换对象的修正一族**；主对照是其中带门的整段修正 CG(F0)。负责人已同意 [C14]。
- 各臂共用同一组特征、同一批岭回归、同一折分；每条臂各选自己的岭强度、尺度和门 [C18]。S 另外多用了每个候选替换的一次前向 [C04]。
- 更正：第二版这里写“CG(F0) 与 S 用同一份预测残差、一起选参”，是错的，我读错了函数名。准确的说法是同一先验设计的不同用法 [C18][N03]。
- 主对照的推导分四步 [N03]：
  1. 审计一说，换一个对象对输出的作用是一个位移，赚不赚看它在误差方向上的投影 [N03]。
  2. S 的做法是在本窗的真实位移里，挑按预测残差算最赚的那一个，过了门才出手 [C18]。
  3. 去掉“只能挑真实位移”这一条，同一个打分的最优解是把预测残差整段加上去 [C21]。
  4. 所以带门的整段修正是 S 的直接对应物，两者相差的是“位移限制在真实替换上”这一处 [N03]。
- 基线要能由机制审计推出来；事先登记不是必要条件，也不能使一条基线成立 [C20]。
- N6 的登记读数照报。它回答的是“沿主轴走一位方向够不够” [N03]。它的主轴取的是残差能量最大的方向，不是可预测部分最大的方向 [C21]。
- N6 在十条直接修正里按点值的名次：Wayformer 第 9，AutoBot 第 2，DenseTNT 第 4；NDPNet 在列出的九条里最末 [N02][N04]。它当初定为主终点，依据是 AutoBot nuPlan 开发集上的一轮结果 [N06]。

### 3.2　每可替换窗，相对原生（做强第二批）

三颗合并，95% 配对带 [C17]。差值两行是表中两位小数的点值相减 [N07]。DenseTNT 一列的带向外取整 [N07]。

| 臂 | NDPNet | Wayformer | AutoBot 各自 4,972 窗 | AutoBot 共同 3,247 窗 | DenseTNT | 出处 |
|---|---:|---:|---:|---:|---:|---|
| 校准 B | 0.22 [−0.08, 0.52] | 2.55 [1.59, 3.51] | 5.80 [4.43, 7.19] | 5.32 | 2.55 [1.63, 3.44] | [C17][N04] |
| **S** | 1.30 [0.47, 2.13] | 6.21 | 25.38 | 25.96 | 17.63 [14.81, 20.52] | [C17][N04] |
| **CG(F0)，主对照** | 0.77 [0.21, 1.33] | 4.44 | 22.65 | 25.12 | 97.72 [81.54, 115.34] | [C17][N04] |
| C(F0) | 0.73 [0.30, 1.15] | 4.20 | 16.22 | 16.57 | 90.85 [74.32, 108.62] | [C17][N04] |
| M1 | 0.44 [−0.14, 1.00] | 3.96 | 24.56 | 24.27 | 25.89 [22.49, 29.29] | [C17][N04] |
| N6 | 0.39 [−0.19, 0.96] | 3.61 | 23.95 | 23.64 | 24.38 [21.01, 27.73] | [C17][N04] |
| N1 至 N5 的范围 | 0.42 至 0.63 | 4.13 至 4.16 | 16.9 至 17.2 | 未列 | 20.24 至 22.45 | [C17][N04] |
| **S 减 CG(F0)** | +0.53 | +1.77 | +2.73 | +0.84 | −80.09 | [N07][N04] |
| S 减 N6（即 W2）| +0.91 | +2.60 | +1.43 | +2.32 | −6.75 | [N07][N04] |
| **S 减折外选出的直接修正** | 0.71 [0.06, 1.36] | 1.77 [0.70, 2.85] | 0.81 [−1.27, 3.00] | 2.41 [−0.48, 5.38] | −80.09 [−96.32, −65.31] | [C17][N04] |
| 五个外折各自选中的臂 | C、C、C、CG、CG | 都是 CG | 都是 M1 | CG、M1、CG、CG、CG | 都是 CG | [C17][N04] |

读法 [N03]：

- **对着主对照，换对象在三个模型上每可替换窗多 0.5 到 2.7 毫米，在第四个上少 80 毫米** [N07][N04]。
- **先在折外选一条直接修正再比**：NDPNet 与 Wayformer 的带在零以上，AutoBot 两种窗的带都含零，DenseTNT 的带在零以下 [C17][N04]。这里的折外选臂用的是另外四个外折，不是内折效用；内折效用的版本排在第三批 [C22]。
- **DenseTNT 上，带门的整段修正相对原生的增益是事后上界的 1.477 倍 [1.241, 1.736]**；不带门的是 1.374 倍 [1.135, 1.634] [N04][N07]。这句话不靠任何选择器：在原生菜单里怎么挑，都不如直接修正 [C21][N03]。
- N1 与 N2 的均值到双精度末位相同，多个模型都如此，不是 DenseTNT 的特征 [C03][N02]。

### 3.3　全部窗，相对校准（登记的口径，留档）


下表相对校准，全部窗均值（登记的口径），三颗合并 [C01][C05]。NDPNet 一列没有带的四格，是用 S 的点值减去差值表里“S 减该臂”得到的 [C02][N02]。

| 臂 | NDPNet | Wayformer | AutoBot | DenseTNT | 出处 |
|---|---:|---:|---:|---:|---|
| **S** | 0.597 [0.169, 1.026] | 2.033 [1.245, 2.831] | 16.615 [14.385, 18.889] | 8.361 [6.966, 9.794] | [C01][C05] |
| CG(F0) | 0.31 | 1.050 [0.575, 1.519] | 14.305 [11.119, 17.249] | 52.753 [43.805, 62.428] | [C01][C02][N02] |
| C(F0) | 0.28 | 0.916 [0.612, 1.219] | 8.846 [6.924, 10.760] | 48.944 [39.881, 58.703] | [C01][C02][N02] |
| M1 | 0.12 | 0.786 [0.416, 1.149] | 15.926 [13.540, 18.282] | 12.936 [11.261, 14.631] | [C01][C02][N02] |
| N6 | 0.094 [−0.183, 0.365] | 0.588 [0.203, 0.962] | 15.406 [13.006, 17.788] | 12.100 [10.467, 13.758] | [C01][C05] |
| N1 至 N5 的范围 | 0.11 至 0.23 | 0.875 至 0.893 | 9.437 至 9.690 | 9.806 至 11.030 | [C01][C02][N02] |
| S 减 CG(F0)（同时带）| 0.291 [−0.132, 0.714] | 0.983 [0.299, 1.666] | 2.309 [−1.144, 5.763] | −44.392，没有配对带 | [C01][C02] |
| S 减点值最高的直接修正（同时带）| 同上一行 | 同上一行 | 0.689 [−1.566, 2.943]（M1）| 同上一行 | [C02] |

- DenseTNT：线性修正相对原生的增益，换到可替换窗，三颗是 128.0、78.0、87.1，对事后上界 64.8、62.7、70.9 [N02][N04]。

## 4　审计三：换对象比输出修正多拿多少

| 量 | NDPNet | Wayformer | AutoBot | DenseTNT | 出处 |
|---|---:|---:|---:|---:|---|
| W2 每可替换窗，逐颗 | +0.53 / +1.31 / +0.88 | +1.48 / +2.12 / +4.21 | +2.32 / −0.08 / +2.03 | −6.58 / −7.95 / −5.71 | [C03][N04] |
| 登记判级（全部窗）| 丙 | 见总表（五）| 见总表（五）| 丁 | [C01][C05] |
| 原生误差（参照 Δ 的一百倍）| 246.5 | 270.2 | 378.9 | 502.8 | [C01][C05] |

- **撤回“W2 的方差 93% 在模型之间”。** 那个数靠 DenseTNT 一个模型：去掉它，组间占比 36.7%，组内相关 0.198 [C09][N02]。站得住的是：DenseTNT 三颗同号为负；另外三个模型九颗里八颗为正，这三个之间分不开模型差与种子差 [N02]。
- **同一个模型里，W2 随场景变。** AutoBot 的共同 3,247 窗上界 90.5、W2 +2.32；另外 1,725 窗上界 84.7、W2 −0.27。上界相近，换对象的增量一正一零 [C09][N02]。按候选数的分层在补 [N05]。
- **12 月 22 日写下的规则，NDPNet 读完后结算：命中。** 规则是：不带门的整段修正 C(F0) 的增益占原生误差不到 4.8% 时 W2 为正，超过为负 [C01]。NDPNet 是 0.11%，登记的 W2 是 0.503 [0.092, 0.909] [C05][N02]。四个点里三个是先看了结果才有的，所以它目前算一次事前命中；MTR 是下一个点 [N03]。
- **比这条规则更细的是一条逐窗的界**：真实位移相对整段修正的优势 δ 满足 −q ≤ δ ≤ min(q, 2e − q)；e 是预测修正自己的误差，q 是它到所选真实位移的距离 [C21]。我在四十万个随机窗上复算，没有越界 [N02]。它能在一个模型内检验，排在机制读取里（第 9 节）[C23]。
- **D_A**：S 出手的窗上 S 比 N6 多拿的，摊到全部窗；W2 等于 D_A 加上 S 不出手的窗上的一项 [C26]。已有的值：AutoBot 1.141；Wayformer 没有带，界是 [−0.366, 3.051]；AutoBot nuPlan 留出 3.465；DenseTNT −3.492 [C01][N04]。NDPNet 的排在第三批 [C22]。
- W2 是两种做法谁好，不是“修正之后再换还能多拿多少”。后者排在机制读取里（第 9 节）[C09][N03]。

## 5　登记口径的主表（全部窗均值，留档）

| 比较 | NDPNet | Wayformer | AutoBot | DenseTNT | AutoBot nuPlan 留出 | 出处 |
|---|---:|---:|---:|---:|---:|---|
| 参照 Δ | 2.465 | 2.702 | 3.789 | 5.028 | 3.185 | [C01][C05] |
| B，校准比原生 | −0.065 [−0.299, 0.169] | 2.088 | 6.536 | 3.391 [2.706, 4.089] | 14.264 | [C01][C05] |
| W4 | 0.094 [−0.183, 0.365] | 0.588 [0.203, 0.962] | 15.406 [13.006, 17.788] | 12.100 [10.467, 13.758] | 2.530 [0.396, 4.664] / [0.738, 4.322] | [C01][C05] |
| W2 | 0.503 [0.092, 0.909] | 1.445 [0.828, 2.086] | 1.209 [−0.574, 3.071] | −3.739 [−5.182, −2.301] | 3.794 [1.981, 5.608] / [1.755, 5.834] | [C01][C05] |
| W1 | 0.597 [0.169, 1.026] | 2.033 [1.245, 2.831] | 16.615 [14.385, 18.889] | 8.361 [6.966, 9.794] | 6.324 [3.972, 8.676] / [3.286, 9.361] | [C01][C05] |
| 事后上界 | 36.440 | 44.172 | 75.106 | 36.660 | 64.377 | [C01][C02] |

- WOMD 是 95% 配对带；nuPlan 留出是名义 98.75% 的日带 / 聚类带，权重是三级日等权，与 WOMD 分开读 [C01][C04]。
- nuPlan 的 W2 点值高于它的参照 3.185，两条带都含参照：WOMD 上“增量低于参照”的样子不能照搬到 nuPlan [C01][C09]。
- nuPlan 一格“上界占原生误差”的百分比暂不入表；D_A 的定义已对上，值见第 4 节 [C04][C26]。

## 6　各件的状态

| 项 | 状态 | 出处 |
|---|---|---|
| MTR WOMD 首读 | 更正件与候选第四版核过相符，等负责人签；起 06 之前那一趟未交付 | [C24][C25][C27] |
| MTR nuPlan 开发集评分与留出；Wayformer nuPlan 留出 | 未读；两格都多留 N6 起点上各替换的增益，Wayformer 一格看工程上来不来得及 | [C16][N05] |
| 做强第二批第四节（科研（11））| 已交付，已进本表 | [C17] |
| 做强第二批的补充七项 | 便条还没转到 | [N05] |
| 做强第三批（不读标签）| 便条已写，待转 | [C22][N05] |
| 含 AutoBot 的跨架构各行与多模型共同比 | 先不读，等键的结构表和共同键上重算 | [C22] |
| 模型响应表 DenseTNT 格 | 已在评分绑定的账本上重做，受限 | [C17][N04] |
| 读过另一份 DenseTNT 账本的程序 | 按本表的行追，等统筹报每一行的流身份 | [C22] |
| 已读四格加 MTR 的机制读取 | 负责人已同意；设计页已出；排在 MTR 首读之后 | [C15][C23] |
| 基线角色咨询 | 答复已回，逐条判断见判断件 | [C21][C22] |
| NDPNet 609 个非有限阈值的计数 | 已排 | [N05] |

## 7　论文现在能写的话（草稿，数随第 6 节更新）

- Hindsight single-swap headroom is large (66–90 mm per replaceable window), yet 73–79% of it is reproduced when the menu is re-optimised against another scene's error [N03].
- Two thirds of it is the value of knowing, window by window, whether to take the single largest move; taken blindly, that move loses 30–71 mm on average [N03].
- A decision-time swap policy gains 1–20 mm over calibration; a same-information output correction that changes no input gains a comparable amount, and for one predictor a plain linear correction exceeds the entire raw headroom [N03].
- The increment of swapping over correction is positive in eight of nine seeds for three predictors and negative in all three seeds of the fourth; within one predictor it differs between window populations with similar headroom [N03].
- Against the gated full correction, the unconstrained counterpart of the swap policy's own score, swapping adds 0.5–2.7 mm per replaceable window for three predictors and loses 80 mm for the fourth [N03].
- For that fourth predictor a linear output correction recovers 1.48 times the raw hindsight headroom, so no selector restricted to the raw menu can match it [N03].
- Hindsight winners do not carry over between architectures: on the same windows and futures, two predictors share the winning swap in 2.5% of windows [N03].

## 8　已定的事（12 月 25 日夜至 26 日凌晨）

- **撤下“更强的选择器”。** 负责人的理由：选择器的强弱没有可参照的标准 [C16]。替它的是三样不靠选择器的量（第 0 节）[N03]。
- **两个没读的 nuPlan 格多留一个起点。** 负责人的话是“留” [C16]。Wayformer 一格我先前拿收口条款去挡，这是死板，已改 [C20][N03]。
- **主对照换成带门的整段修正** [C14]。
- **已读四格第二次用真值，做。** 条件是流程干净、不添加额外的科学问题 [C15]。
- **什么时候要事先定** [C20][N03]：
  - 要守的三种：没读过的标签第一次读；已登记的终点按登记的定义原样报；看了结果才能挑的东西（臂、阈值、窗）要用折外或另一格去验 [N03]。
  - 不必守的：机制分析、加对照、按设计逻辑换主对照、对已读数据再分析、重开我们自己写的收口条款、论文写不写执行细节 [N03]。
- 几何零模型仍是机制上最可能出突破的一项：靠响应几何和误差幅度、误差方向随机，上界有多大；程序定稿先记摘要，再原样用到没读标签的格上 [C09][C11]。

## 9　方向与路线（每轮更新）

负责人要求把后面的方向和路线记在本表 [C13]。

### 9.1　论文的骨架

- 命题不变，见第 0 节 [C06]。
- 审计一要立的话：事后上界大，但它大半是“逐窗知道该不该走大步”的价值；赢家不随种子走，也不随架构走（第 2 节）[N03]。
- 审计二要立的话：同一先验设计下不换对象的修正，拿到的与换对象的策略同量级；主对照由 S 自己的打分推出（第 3 节）[N03]。
- 审计三要立的话：换对象相对主对照的增量小，有正有负；何时为正，由预测修正有多准、离真实位移有多远来定。后半句等机制读取检验（第 4 节）[N03]。
- 贡献的写法：一是审计框架和三层量；二是把同先验的修正一族立为选择方法的对照，N6 是其中登记过的一条 [N03]。
- 执行细节不进正文；公开仓库就是披露 [N06]。

### 9.2　次序

1. MTR WOMD 首读：签更正件；起 06 之前那一趟交付，我判；首读批示；06 单独起；06 的可用性检查和验收都过了再起 07、08 [C24][N05]。
2. 首读之后做机制读取：一套程序跑五格，先在造的真值上跑通 [C23]。
3. 并行、不读标签：第三批；第二批补充七项；含 AutoBot 的跨架构各行在共同键上重算；DenseTNT 各行的流身份 [C22][N05]。
4. nuPlan：MTR nuPlan 开发集评分的两句签字，留出范围页定稿，再读留出；Wayformer nuPlan 留出 [N05]。
5. 写作：摘要 1 月 14 日截止，全文 1 月 22 日截止；负责人 12 月 29 日离开台北 [N06]。

### 9.3　机制读取要回答的四件事

- 同参数的三臂配对，把 S 减带门整段修正拆成位移受限、弃权不同、参数不同三项 [C23]。
- 修正之后再换，还能多拿多少 [C23]。
- 校准菜单上的事后上界；直接修正的增益超过它的格，选择器问题到此为止 [C23]。
- 逐窗的 e 与 q，在模型内检验那条界 [C23]。
- 规矩：量的就是这四项，结果出来以后不加项、不换定义；登记终点不动 [C15][C23]。

### 9.4　已封存、还没结算的判断

| 件 | 管什么 | 状态 | 出处 |
|---|---|---|---|
| `SJ_STRENGTHEN_BATCH2_AND_MTR_20261225.md` | 做强第二批与 MTR | 结了一部分：折外选臂三条里两条发生，NDPNet 一条没有发生 | [N05] |
| `SJ_BATCH3_FAMILY_AND_SPEED_LAYER_20261226.md` | 第三批与速度层 | 未结 | [N05] |
| `SJ_SECOND_USE_MECHANISM_PASS_20261226.md` | 机制读取 | 未结 | [N05] |

### 9.5　容易忘的细节

- 各臂共用先验设计、各自选参；不要再写“同一份预测残差” [C18]。
- 第二批的折外选臂用的是另外四个外折，不是内折效用 [C22]。
- 动作键：NDPNet 与 DenseTNT 完全相同，Wayformer 对上 99.0%，AutoBot 对上 NDPNet 键的 45.2%、自己键的 63.7% [C17][N07]。原因我推断是名册位数不同，没有核 [N03]。
- Wayformer 没有存 S 选中的编号：实现比例一算不了，出手率只有下界 [C17]。
- NDPNet 的 W4 带含零；研究逻辑一页里“四格下端都高于零”要改 [C05][N05]。
- DenseTNT 的数只在本表和受限文件夹；由它推出的那个阈值不外传 [N04]。
- MTR 的分段程序在没出手的窗上把 S 的选择记成 −1 [N06]。
- Wayformer nuPlan 的补充计划第 2 组已经留了每个合法替换在校准后的误差，含 S 不出手的窗 [N06]。

### 9.6　没有查到或没有核的

- B 账本为什么另建：查过 CL1308、CL1312 两个任务目录顶层的说明，未查到；已请统筹查 [N05]。
- AutoBot 的键为什么对不上 [N05]。
- S-donor 的供体配对函数没有读；其余三格的 K6 结果没有读 [N05]。
- NDPNet 与 DenseTNT 的主分析用的是 29 列还是 36 列特征，要对 [C21][N05]。
- MTR nuPlan 那两个 1,157 与 630 毫米的量属于哪一类；开发集评分的走查和证据清单还没精读 [N05]。

### 9.7　待转的便条

| 给谁 | 件 | 状态 | 出处 |
|---|---|---|---|
| 统筹，转科研（11）| `NOTE_TO_COORDINATOR_SEC4_ANSWERS_AND_BATCH3_20261226.md` | 待转 | [N05] |
| 统筹，转科研（11）| `NOTE_TO_COORDINATOR_SEC2_AND_BATCH2_SUPP_20261225.md` | 待转 | [N05] |
| 统筹，转 MTR nuPlan 会话 | `NOTE_TO_COORDINATOR_NUPLAN_THIRD_ORIGIN_20261225.md` | 待转；Wayformer 一格的措辞已过时，以第 8 节为准 | [N05] |
| MTR WOMD（241）| `SUPP01_PRE06_DESIGN_20261225.md` | 未发；那一趟已在跑，到交付时看还要不要发 | [N05] |


SUPERSEDED-OK MAINLINE_NDP_T1_PRIMARY_ROWS_20261225.md 补件 01 补的是非有限阈值的个数，不替代主表各行 [N05]
SUPERSEDED-OK MAINLINE_BOARD_6_20261225_r2.md 本件就是它的第三版 [N05]

```claims
C01 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09
C02 | sha | T5\cl1329_keyan11\deep_1225\deliv\DELIV_DEEPEN_B1_20261225_r2.md | 8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463
C03 | sha | T5\cl1329_keyan11\ruler_1225\l241\t2_01_call01.txt | d8581f8840d13476d31ba04f124446fec10df0a765ec5565b957d3804febb7e3
C04 | sha | T5\cl1329_keyan11\ruler_1225\deliv\MAINLINE_RULER_SHEET_20261225_r3.md | a494ab8112ef2bd7df71f3528368a0cc2938c568940d30f136936e9ed0256b1c
C05 | sha | T5\cl1329_keyan11\prow_1225\MAINLINE_NDP_T1_PRIMARY_ROWS_20261225.md | 7f2a4848d2bffa696e91ba43167468a1192e5affff22258a1a8731a0e4991e42
C06 | line | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | 47 | contains "在固定输入对象预算下"
C07 | line | T5\cl_mainline_owner_20261225\OWNER_BOARD_AND_STRENGTHEN_2158_20261225.txt | 3 | contains "而是要整合，而且要附和全线逻辑"
C08 | sha | T5\cl1329_keyan11\deep_1225\sec2\deliv\DELIV_SEC2_SEC3_20261225.md | dbbda8c3c09e893df87e8dc09094276114deec11e959d175269df1c93f84d03d
C09 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\ANSWER.md | 2c6b653ebb0b2ef56c814a2cfb4e13d64968358491aa386a7f031d01ebfe80e8
C10 | sha | T5\cl_mainline_calibrated_menu_20261222\MENU_COSINE_20261222.md | 47fb4a845e13d45e5fa06316a1d3e8b8e5c2aa9f170a00866e83f534ff9d562b
C11 | sha | T5\cl_mainline_round_20261225_night\JUDGEMENT_CONSULT_STRENGTHEN_AND_SEC2_20261225.md | bdc3a4a9e75bbb4e9a5b9fb0ce5418354e7572a429e69f427801e8672fbf0f9c
C12 | sha | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261225_r2.md | 8ec2c9c39402e90334ae2792e50fd11d5df0966a4b961f99c4c4e1cef3276c7e
C13 | line | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | 7 | contains "后面的方向和路线等都计入主线总表里面"
C14 | line | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | 3 | contains "：同意"
C15 | line | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | 4 | contains "不要添加额外的科学问题"
C16 | sha | T5\cl_mainline_owner_20261225\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt | f5cce37e85981fbfcf80930237f75fc745fad27a2dfb118f1523a66144ee4efa
C17 | sha | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013
C18 | line | T5\cl_mainline_consult_baseline_20261226\materials\cl298_core.py | 226 | contains "select_joint3(cG, tol)"
C20 | sha | T5\cl_mainline_owner_20261226\OWNER_BASELINE_MECHANISM_AND_NOT_RIGID_0028_20261226.txt | ae24e373c56c581f24a3ef5bad72498254888ee668062eee16fc158d3c83666e
C21 | sha | T5\cl_mainline_consult_baseline_20261226\exec\ANSWER.md | df9520bad1de7ac4af9c059e66952fe91c590a703808b44e075af2f06cd537bf
C22 | sha | T5\cl_mainline_round_20261226\JUDGEMENT_SEC4_AND_BASELINE_CONSULT_20261226.md | edf19ffca359d47942dd5e7c1c9751ab51a85a59a0fbe83d2d35c2e7f2c971bc
C23 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226.md | 7d8f538e4e9757c04c2e8befe95aeb464784a329af02ffe6a127fe880ddbf403
C24 | sha | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json | 73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9
C26 | sha | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | ec37a098b63bba966155e8faaff7a3acd3b69ac9d202f85445633ec15407e7d4
C27 | sha | T5\cl_mainline_mtr_sign_check_20261226\CHECK_BEFORE_SIGNING_MTR_WOMD_20261226.md | f94924ad6a72414ba4e8d6bd11c78bd1abcaec98a141e153133ad16826f87624
N01 | nocode | 本件的定级、范围、保护级别、编排规矩、与第二版的差别
N02 | nocode | 主线总表（二）用 Claude Science 单元做的换算与复算（run_8kp8ak52vt2j03f8jzrdha70fb、run_087fk6jv5rnen073grfx3gqaa7、run_s0wc5zks1xkrp274r1pkn92h4n、run_mmrbr2ws942gq13jkrgzq36j5t、run_dvp3g87bhkvwjxk6vmyds8hhnd）
N03 | nocode | 主线总表（二）的读法、推断、假说与论文草句
N04 | nocode | DenseTNT 的数取自受限保管文件，只在本表和负责人处
N05 | nocode | 待出、已安排与待定各项的状态
N06 | nocode | 台账、日志与记忆件所记的旧事和日期，本轮没有重开原文
N07 | nocode | 本版新做的换算：两位小数点值相减、受限格的带向外取整、键的占比（run_cfyq7ahe1352111gcf2scqvvas）
```
===== Material C =====
# NDPNet and DenseTNT WOMD analysis contract — r3

Tier 1 - A wrong transfer of a score, population or baseline changes the scientific estimand; recovery is document correction before any scoring [N01].
Action: none
Kind: version-page

Document preparation followed research-core and CL635 check discipline v4 [C18][N01]. The earlier review used reviewer tools v5; this revision uses v6 [C510][N01]. The controlling analysis dispatch is bound as C00; this contract delivers definitions and dependency dispositions, not model-specific signoff or authority for prediction, fitting, truth access or a new experiment [C00].

This revision accepts the score definitions and the W contrasts from the executor’s submission [C45][C46]. It corrects the dependencies of round two, restores the ordinary pairwise transfer, resolves the CV interval convention and specifies the two matched-action selectors. It records the scientific dispositions of both consultations [C47][C48][C29]. The freeze record will identify the exact approved files and review receipts [C509]. Separate model-specific signoff governs subsequent use [C00].

Revision r3 binds the items the owner approved on 2026-12-06 [C55][C56]: the third seed 20261008 under the registered three-seed rules (E5, E8, K3a, K3b); the one-to-one K31 binding of the noise and count controls (K2); projection–sign extension sites S5 and S6 with site indices 5 and 6 (K4, K5). It also binds the order the owner set on 2026-12-11 [C57][C58]: each seed's first truth read computes the main-ledger readings without waiting for noise products, and noise production follows main-ledger production, not access to the main readings. Under the coordinator's sequence accepted by the owner [C219][C220][C221], each seed has at most three reads in order: main readings, the registered 0.1 m noise reading subset, and display-only curves (K1 and T1–T4)[C310]. Rows outside these, and outside the dependency and counterexample lines named in the r3 change list, keep their r2 text [N01].

## Reading and applicability

**R** denotes a prior registered rule, **A** its explicitly labelled new-model adaptation, and **H** a subsequent hypothesis requiring its own design and authority [N01]. An R citation supplies the original definition, not evidence that a new model has replicated its result [N01]. Each row below gives the rule, its producer/consumer or source clause, decision inputs/cost, fit/outcome requirements and permissible interpretation [N01]. Costs are predictor forwards beyond S0, not measurements of elapsed time [N01].

The premises are the controlling dispatch and consultation decisions (scope), base WOMD registration and addendum 04 (estimands and inference), CL156 (nuPlan policy template), accepted A/B review (native inputs/action identity), and the cited feature, score, arm and aggregation consumers (transfer limitations) [C00][C01][C02][C04][C05][C07][C08][C15][C19][C29]. Scientific sources and CL699/CL698 supply interpretation and strengthening boundaries; planted-signal and projection documents supply their original applicability limits [C03][C16][C23][C39][C40][C41][C42][C43][C44]. The claims block binds the source files and the decisive score-producing/consuming lines [C30][C31][C32][C33][C34][C35][C36][C37].

Step 0 disposition: the source differences below are real adaptation requirements, not evidence contradicting the controlling dispatch [C00][C29]. No new measurement of training completion, formal ledgers, CV gates, calibration tables, perturbations or evaluation futures is asserted here [N01]. Protected outcomes and remote state remain unread for this assignment; availability below means a required product, not an observed artifact [C00][N01]. Operational clauses and cited code were inspected; this document does not claim a complete audit of every training implementation or an execution validation of a future reader [N01].

## Population, geometry and scores

| ID / status | Rule, source and producer → consumer | Decision inputs and cost | Fit / outcome, population and permissible statement |
|---|---|---|---|
| P1 A | Bind model, seed, window, SDC, raw20 pose and ordered physical action; raw0–20 inputs, six native raw21–80 paths, score only raw21–50 [C00]; use the accepted K31 roster and ruled outside ties, never a fresh ID sort; A/B review → prediction ledger → all endpoints [C00][C04][C13] | Histories, map and physical action; each requested ledger action costs one forward [C13] | Retain 5,858 IDs, including 3,247 replacement-eligible and 2,611 without outsiders before final truth filtering; later apply the registered 30-valid-frame rule, reporting retained/final/eligible/abstaining counts per model and seed; the raw80-valid training restriction on 387,903 centers is not an evaluation filter [C00][C01][C17] |
| P2 R/A | Native Top-1 is the first maximum of each action's stored scores; J_a = 1000 mean over 30 frames of Euclidean distance between its path and logged SDC future in world metres; ledger → CL436 scoring [C07][C13] | Own scores determine the winner, not cross-action score magnitudes; strictly increasing transforms preserving precision and ties preserve this choice; no additional forward beyond the chosen action [C00] | Outcome units mm, common final support; truth enters J only at authorized scoring [C00]; minADE@6 minimizes whole-path ADE, never per-frame minima; cross-action native slot numbers do not establish mode correspondence [C00][C07] |
| P3 R/A | Position features: translate by raw20 SDC and rotate to x forward/y left; displacement/error/axis vectors rotate without translation; forecast indices 9,19,29 represent 1,2,3 s; feature producer → ridge/residual/correction consumer [C00][C05][C06][C08] | Pose, history and S0 geometry; zero extra forwards [C00] | Corrections are constructed in that heading frame and transformed consistently for world-frame ADE; a frame/sign mismatch changes the tested intervention [C00][N01] |
| P4 A | Keep all six emitted native slots, including legitimate repetitions; unweighted endpoint x/y population SD at raw50 uses ddof=0; CL244 s0_summary → F0 assembly [C06][C33] | Six S0 paths, native winner; zero extra forwards [C00] | Geometric spread is not uncertainty calibration; H_nat = J0 − min_k J(T0k) also uses the native S0 winner; truth-only six-path oracle is not a decision rule [C00][C02] |
| P5 A main | **F0-29** on eligible windows: 18 K31 context + N/100,L/100,v0 + six Top-1 xy coordinates at 1/2/3 s + two unweighted endpoint SDs; CL279 assembly and CL244 s0_summary → CL436 arms [C00][C05][C06][C34] | History/context, S0 geometry and within-S0 winner; zero extra predictor forwards to form the prior [C00] | Original eligible F0 has 36 columns, not 18; omit six numeric scores and the top-two gap, keeping the winner; separate all-window metadata is not the eligible design matrix; fit all dependent arms on this fixed main view [C00][C05][C29] |
| P6 A sensitivity | **F0-36-weight6** restores six q values and largest-minus-second-largest q in original F0 positions; NDP q=s/sum(s) for focal-head sigmoid scores, DenseTNT q=exp(s−logsumexp(s)) over six emitted full-grid log scores after NMS; native producers → F0 consumer [C00][C10][C11][C12][C30][C31][C32][C33][C34] | Normalize each S0 independently, preserve native order/winner and repeated slots; zero extra predictor forwards, additional separate nested fits [C00] | Refit N6 and S separately on the same support/folds and compare W4/W2 with F0-29; never select the main view from outcomes; these are weight conventions, not calibrated probabilities; a unique-candidate conditional reading requires distinct candidate IDs; agreement supports robustness to this one numeric representation; divergence identifies dependence on that representation at the observed resolution. Both priors still see S0/history only. The magnitude comparison addresses neither calibration quality nor ledger H1 [C00][C29][N01] |
| P7 R unavailable | Literal pwADE = sum_k p_k ADE(T_k,y), not ADE(sum_k p_k T_k,y); F1 weighted mixture offsets, dispersion, top weight and entropy depend on a numerical weight law; CL436 scoring and CL248 f1_extra consume it, with the latter dividing by sum [C07][C09][C35][C36] | Legacy six-way law is not supplied by either native score producer [C10][C11][C12] | Mark exact legacy pwADE and probability-derived F1 replication unavailable; q analogues require a separately justified question; no calibration, entropy, reliability, probability-mass or normalization-sweep outputs are assigned [C00][C29] |

## Decision rules and calibration

| ID / status | Rule and source / consumer | Decision inputs and forward budget | Fit, support, baseline and interpretation |
|---|---|---|---|
| D1 R/A | S0 and R_swap: preserve native S0; uniform replacement uses the exact mean over the full eligible R menu, not Monte Carlo; CL156 policy template → physical-action ledger and CL436 items18 [C15][C13][C14] | S0: zero extra; a sampled executed R: one extra; its exact expected outcome requires all nL replacement forwards in the ledger [C00][C15] | All-final reporting with empty-menu gain zero; R_swap measures uniform intervention, not an oracle; CL156 is a nuPlan template rather than an original WOMD registration [C00][C15] |
| D2 R/A | H_cv uses historical relative position/velocity and closed-form minimum separation over 0–3 s; choose the least close incumbent and closest outsider in their registered first-tie order, score their separation difference in metres, act strictly above tau; CL156 P5–P6 [C15] | Raw19/20 valid ego/actor history for scoreable motion, registered roster/outside order; zero candidate-query forwards to choose, at most one extra to execute [C15][C00] | No eligible/scoreable pair means abstain; retain zeros in all-window utility/action rate; tune the gate only on inner-held-out training scenarios [C15]; tau=0 is the named descriptive rule, not a substitute selected after results [C15][N01] |
| D3 R/A | G_direct fits replacement Top-1 gains from histories/context/ranks; P_del fits deletion gains and chooses the maximum-scored deletion only on replacement-eligible windows [C15]; G_rank remains exploratory; CL156 P2–P6 and CL162 features [C15][C28][C00] | Histories and physical ranks, no held-out future or target-action output to select; at most one extra forward to execute; training labels require appropriate action ledgers [C15] | Recompute N=n+L excluding SDC, L, context summaries and slot/31; outside ranks follow actual registered order rather than a new distance/ID sort; do not copy K14 arrays; all-window abstentions contribute zero gain relative to S0 [C00][C04][C28] |
| D4 R/A | First-policy fitting: source MLP LayerNorm→64 SiLU→32 SiLU→1, weighted MSE labels divided by 100 and predictions restored to mm; AdamW lr=0.001, betas=(0.9,0.999), eps=1e-8, weight decay=1e-4, batch 8192, snapshots 1000/3000/10000 from the same path[C425][C410][C411][C412]; CL156 [C15] | Histories/context and training-fold gains only; fitting cost separate from execution budget [C15] | Transfer day hierarchy to scenario-equal weights, equal action weights within scenario; weighted fit-side float64 standardization, near-zero SD below 1e-6 mapped to zero, clip ±10 then float32; source dimensions h16/c6/context18/rank5 remain distinct from F0; this is a labelled WOMD/K31 adaptation [C15][C28][N01] |
| D5 R/A | Gate grid: +infinity; target rates {0.01,0.02,0.05,0.10,0.15,0.25,0.35,0.50,0.75,1.00} via type-7 quantiles with rate 1 mapped to −infinity[C413][C414][C415][C416][C417][C418][C419][C420][C421][C422]; finally zero; strict score>tau; CL156 P6 and A04 section 6 [C15][C02] | Use finite inner-held-out eligible scores, never outer-test score quantiles; no random splitting of ties [C15] | Empty score set means all-abstain; retain duplicate grid entries; maximize zero-extended scene-equal utility, tolerance 1e-6 mm then lower action rate, smaller training budget, smaller grid index for first policies; preserve each A04 arm's own tuning/ties rather than imposing this first-policy tie rule on all arms [C15][C02] |
| D6 R/A | C-train: per-model/per-seed training-SDC error e=t0−y, speed v>=0.5, nine linear-quantile cuts defining P10 with search-right[C311]; median 30×2 error in each stratum, each at least five finite rows; A04 section 5 → CL436 calibration consumer [C02][C08] | S0 and speed, zero extra predictor forwards after fitting [C02] | Needs the seed's actual training-SDC error table and speed cuts, not the center manifest; v<0.5 is uncorrected, otherwise subtract fitted bias[C312]; missing/invalid table leaves C-train, W3 and dependent contrasts pending, never substitute C-eval or a zero table [C00][C02][C08] |
| D7 R/A | C-eval: eligible fit-side native errors, speed P10 median with P3 fallback when the fine stratum is empty; both empty or nonfinite is a stop; apply to all final windows, including ineligible ones; A04 sections 5–6 → CL436 arms [C02][C08] | S0/history/speed, zero extra predictor forwards; future only on permitted calibration-fit scenarios [C02] | e=t0−y, residual r=e−bias; nested training residuals require their own exclusion fits, not one global calibration; C-eval defines the baseline for N6/S and related residual arms [C02] |
| D8 R/A | Fold = integer SHA-256 of UTF-8 concatenation of `womd-fold-v1\|` and scenario ID, modulo 5; fit separately for every model/seed; A04 sections 5–6 [C02] | Decision sees only its fitted objects and permitted inputs; held-out future is used only for outcome scoring [C02] | For outer fold a and inner b exclude both from standardization, calibration residual construction and ridge fitting; choose hyperparameters/gates on the union of inner-held-out predictions, refit excluding a, retain numerical tau; ridge uses fit-side mean/SD, zero constant columns and unpenalized target mean, not the clipped policy-MLP standardizer [C02][C06] |
| D9 R/A | N6: fit the F0 residual ridge, alpha in {0.1,10,1000,100000,10000000}[C313]; per speed stratum obtain first right singular axis of uncentered residuals, orient sum of x components nonnegative and scale mean per-frame norm to 1; step uses median residual norm m_k in mm; A04 section 6 → CL259 controls [C02][C38] | F0-29, speed and fitted r_hat/axis/m_k; zero extra predictor forwards [C00][C02] | Correction = (kappa m_k/1000) sign(inner(r_hat,axis)) axis, subtracted from C-eval path; kappa={0.05,0.1,0.2,0.3,0.5,0.75,1}[C314][C315][C316][C317][C318][C319]; gate abs(inner)>tau; missing stratum or zero inner product receives NaN decision score and abstains before gate construction; inner tuning uses registered utility/ties, not an outcome-selected new grid [C02][C38] |
| D10 R/A | S scores real replacements using pseudo-target t0−lambda r_hat, lambda={0.1,0.2,0.3,0.5,0.7,1,1.5,2}[C320][C321][C322][C323][C324][C325]; first maximum among replacements in numeric (slot,outside-index) order, then strict score>tau; CL243 dhat/best_first → CL436 arms [C02][C27][C37][C08] | Same prior columns/source as N6 but own tuning; reads real candidate Top-1 paths, up to nL extra forwards to execute selection even though prior formation uses only S0 [C00][C02] | Never add S0 to the maximization or depend on SQLite lexical collation; score the fired increment against calibrated residual target t0−r, then add C-eval gain for total gain vs S0; abstain/ineligible returns C-eval with increment zero, not necessarily total zero [C00][C02] |
| D11 R/A | C(F0), CG(F0), N1–N5 retain their A04 transformations and own gates/tuning; C includes lambda=0; CL244 ridge, CL248 CG and CL259 controls → CL436 arms [C02][C06][C09][C38][C08] | Main F0-29 propagates into all parent residual fits; N1 fixed norm, N2 clipping, N3 temporal projection, N4 S0 native-offset span, N5 longitudinal cap; zero real-menu forwards for these corrections [C02][C38] | Report as descriptive controls on all-final support relative to C-eval, with ineligible baseline; their final Top-1 outcome does not make them independent of the prior definition; no weight-sensitivity expansion for these arms [C00][C02] |
| D12 R/A | S_donor selects first different-scenario same-P3 donor by registered speed-rank rule without donor future, applies donor action offset to recipient residual; M1 rescales r_hat direction on N6-active windows, retaining N6 when its norm is zero; M2 transfers residual prediction using fits excluding both recipient outer fold and donor fold, recipient axis/m_k and regating; A04 section 6 → CL436 arms [C02][C08] | S_donor requires donor menu products; M1/M2 require fitted priors and specified donor support; distinguish these decision-time donors from truth-residual placebos [C02] | Missing decision donor means specified abstention; keep same N6 alpha/kappa/numerical tau where required; all inherit F0-29 and return C-eval for ineligible/closed-gate rows [C02][C00] |
| D13 R/A | N6-1se keeps N6 alpha/kappa and chooses among U>=U*−SE the least-active gate then smallest grid index; SE is selected N6 inner-row sample SD/sqrt(n), all scenarios including zeros, n<2 stops [C02]; A04 section 6 [C02] | Same S0 inputs/fits and zero extra forwards as N6 [C02] | Descriptive tuning sensitivity, not a new main endpoint or proof that a gate generalizes across models [C00][C02] |

## Hindsight, contrasts and inference

| ID / status | Definition and source / consumer | Information, products and support | Interpretation / disposition |
|---|---|---|---|
| E1 R/A | g_a=J0−Ja, H=max({0} union {g_R}); H_nat as P4; distinguish Hdel (legal replacement-eligible deletion convention) from Hdelall (all physical deletions), and retain Hcomb/order controls in source roles; base sections 3–4, A04, CL436 items18 [C01][C02][C14] | Truth-only oracle; full replacement/deletion/order ledger as relevant; empty R menu gives H=0 and uniform gain=0; report all-final and eligible-conditional means separately [C00] | Ledger H4 compares hindsight opportunity with signed realized gains under stated decision information. H includes abstention and can be zero. Compare raw single-swap policies to their own raw menu bound. H bounds the unchanged raw S0/R outputs [C00][C16]. It does not bound continuous or calibrated-menu outputs; large H means opportunity in that menu, not realized usable information [C00][C16] |
| E2 R/A | W4 = gain(N6)−gain(C-eval), **primary**; A04 section 7 → CL436 arms/joint aggregation [C02][C08][C19] | Paired all-final mm; same calibration and main prior support; zero candidate-query forwards for N6 [C00][C02] | Tests realized residual-direction correction beyond calibration, not the value of the replacement menu [C00][C16] |
| E3 R/A | W2 = gain(S)−gain(N6), **key secondary**; A04 section 7 [C02] | Paired all-final mm, same prior columns but own tuning and S menu-query cost [C00] | Ledger H10 compares these two specified strategies for executing an S0-informed direction. Their fitted priors, scales and gates may differ. W2 is signed with no prescribed ordering; report its own interval/state regardless of W4. A positive W2 supports this menu strategy against this analytic strategy at the reported cost and resolution. Its sign cannot isolate a pure executor effect or answer ledger H1 [C00][C02][C16][C29][N01] |
| E4 R/A | W1 = gain(S)−gain(C-eval), secondary; W3 = gain(C-train)−gain(S0), secondary; A04 section 7 [C02] | W1 needs S/C-eval, W3 needs actual C-train table; pair within identical final support [C00][C02] | W1 alone does not establish selection's increment beyond N6; W3 is pending without its table; W1=W4+W2 for paired point estimates and each common bootstrap draw, not for marginal CI endpoints [C00][N01] |
| E5 R/A | Native Top-1 vs CV usability gate: the directional gate requires the upper endpoint (bootstrap quantile 0.975) of the central paired 95% interval [0.025,0.975] strictly below zero for ADE(model)−ADE(CV)[C326][C327][C328]; base §4 item 2 and CL436 base/joint consumers [C01][C14][C19][C50][C51] | Common final outcomes for each of the three registered seeds; CV uses permitted history [C01][C55] | Report every instance and gate; three passing seeds give three-seed statements; exactly two give statements over those two, with "two of three registered seeds pass" written at each place [C68]; one passing seed gives that seed's values with no W state [C97]; none gives gates and archive-only errors; no pooled W state or Delta with fewer than two passers [C02] |
| E6 R/A | Scene-equal paired resampling, common rows across arms and seeds; PCG64 seed 20261115, first 2000 rows for base quantities followed by 18000 from the same generator for applicable 20000-draw quantities; base/A04 sections 7–8 [C01][C02] | Scenario-wise seed average before resampling; identical scenario identities/folds and paired support required, no seed-wise independently resampled pooled CI [C02][C19] | W intervals are marginal 95%, not simultaneous and not retraining-variance intervals[C329]; applicable addendum noise intervals use their registered 98.75% convention[C330]; undefined required replicate gives an unavailable addendum CI, not silent finite-row deletion [C02] |
| E7 R/A | Delta_W = 1% of passing seeds' mean all-final native Top-1 ADE in mm, fixed across resamples [C02][C331]; W point d and marginal interval [l,u]: take the first matching state in A–E order, even when d falls outside [l,u] [C451]: A l>0 and d>=Delta; B l>0,d<Delta,u>=Delta; C l>0,u<Delta; D l<=0,u<Delta; E l<=0,u>=Delta; nonfinite dependencies NA; A04 section 7 [C02] | At least two passing seeds for pooled scale/states; each endpoint has its own dependencies, not an all-or-nothing deletion of unrelated finite results [C00][C02] | Preserve endpoint-specific readings: A is not a claim that l>=Delta; only appropriate W1/W4 A supports the source's material positive wording with adaptation qualification [C02]; W2 D bounds advantage below Delta and a wholly negative band favors N6; E is inconclusive, not equivalence [C02][N01] |
| E8 R/A | Scope is the three registered seeds 20261006/20261007/20261008 for each new model under the registered three-seed rules: a scenario-wise mean over passing seeds before scene resampling, and every statement naming how many of the three registered seeds pass [C01][C55][C68][C88] | The registered three-seed joint path applies; the joint consumer requires three completed seed status records [C19][C83] | Before any truth read for a model, all three main ledgers must be complete and their readbacks accepted, unless the owner has already entered that model's fallback decision in the ledger before its first truth read; the applicable training and access requirements still apply [C213][C210]. Before all three authorized main reads in the three-seed path are complete, a two-seed interim summary stays internal and out of paper tables [C96]. The owner may select the fallback if the third seed's training or main ledger fails, or if the owner determines before any truth read that the third seed cannot be completed in time [C90][C91][C210]. Restore r2 lines 56 (E5: two-passer label and reporting scope), 59 (E8: require model-specific signoff for the two-seed adaptation), 69 (K3a: the 06/07 pair only), 70 (K3b: original three-seed transfer unavailable), and 90 (joint/noise dependency: original three-seed uses not authorized) for that model only [C200][C210]. The fallback does not confer new access or turn two seeds into support for any three-seed-only claim [C02][C210] |
| E9 R/A | Truth-residual placebo: registered same-P3/different-scenario donors with J0>0, nearest 20 error-rank donors, rescale to recipient J0; sign and 90/270-degree rotations are recipient-menu rescored; A04 item 12a [C02] | Requires truth residuals and the recipient's real raw menu; no new forward once appropriate menu exists [C02] | Preserve actual donor draws, donor-empty counts and defined-subset numerator versus all-final denominator ratio of means; average per-seed ratios, never pool numerator/denominator across seeds; zero denominator NA; no donor availability shrinkage of unrelated primary outcomes [C02] |
| E10 R/A | Speed/acceleration-stratified signed Top-1 and CV residuals at 1/2/3 s, including C-train's distinct training-SDC input; A04 item 12b [C02] | Outcome-based residual description, not decision-time features; zero new forwards with native/CV outputs [C02] | Keep full-final and specified strata denominators; literal probability-weighted-mean version is unavailable under P7; no substitution of a q analogue without a separate scientific question [C00][C02] |

## Required controls and subsequent hypotheses

| ID / status | Source and rule / consumer | Additional product and cost | Claim boundary and current disposition |
|---|---|---|---|
| K1 R/A | Same-input retest, specified perturbation noise and round two remain owner-required, distinct from order control, cross-seed transfer and truth placebo; base sections 3–4, A04 items 9–10, CL699 [C01][C02][C03] | Same-input repeatability (base §4 item 1) needs repeat outputs on identical inputs. A04 items 9–10 use their specified noise products, including perturbed ledgers for N2 retest stability [C01][C02]. For original-input round-two N6/S, read existing native action ledgers, history/context, folds and authorized futures for nested fitting and evaluation; the source consumer reads Y0, real paths and S0 six paths from the ledger. This analysis adds zero predictor forwards once those ledgers exist. At decision time S still pays for all queried candidates [C00][C02][C03][C08][C52][C53] | Bind retest/noise products separately from the original-input round-two fit; no inference that calibration gain or oracle headroom certifies strategy sensitivity; do not describe an order change as stochastic retest or truth placebo as a perturbation forward [C00][C03]. Noise products are produced after main-ledger production no longer holds a card, whether or not its main readings are available, and scored in separate authorized reads for the reading subset and the display-only curves (T1–T4); this changes the order and the read count, and the owner requirement stands [C57][C58][C89] |
| K2 R/A | Registered additive and count-matched menu controls (D/U1/U32/Uall and adjacent differences), order control O_i and boundary-swap retain original source roles; base section 4/A04 items 9–10 → CL436 items18 [C01][C02][C14] | Additivity/order and available matched R subsets reuse the real ledger; matched noise menus additionally need noise outputs; boundary swap needs valid incumbent/outside history, absent valid pair is NA [C14][C02] | K31 binding follows each registered rule one-to-one rather than K14 numbers [C55][C61]: N1 draws L_w times per non-ego occupied slot, 31 × L_w per replaceable window, 2,996,460 per seed per delta [C74]; N1b moves all 31 occupied slots in each draw with 31 angles in slot order, experiment 3, as many draws as N1, its joint norm sqrt(31) times N1's and disclosed as in the registered N1b clause [C62][C94]; delta in {0.1, 0.3, 1.0, 3.0} m and epsilon in {0.01, 0.1} m are unchanged [C59][C332][C333][C334][C335][C336]; streams are [20261117, experiment, amplitude index, window index] with the 5,858 windows numbered by scenario_id UTF-8 byte order [C64][C98]; N2 takes one angle per object, occupied slots in slot order then outside candidates in K31 roster order, the same draw for both models and all three seeds [C95]; N2 re-runs native, all legal deletions and all legal replacements without O, 3,150,786 forwards per seed per epsilon [C60][C70]; the candidate-matched version uses final scored windows with L_w >= 32; 1,121 is the input count before final filtering [C452][C453], N1 draws 0–31 per slot (31 × 32 = 992) and the first 992 N1b draws, beside the unchanged U32 [C63][C73][C93]; U1/U32/Uall/D keep their definitions on a 31 × L matrix in place of reshape(14, L) [C82]; reading thresholds are unchanged [C59]; for these two models, use the registered WOMD sentences below with only the slot-count substitutions 14L → 31L and √14 → √31 [C210][C211][C212] |
| K3a R/A ordinary passing pairs | Base §4 item 7, CL168/CL176 wrappers. Within each model, for each of the seed pairs (20261006, 20261007), (20261006, 20261008) and (20261007, 20261008) in which both seeds pass, retain A→B and B→A on the pair's common final scenarios, and list the missing pairs [C54][C88]. For directed raw transfer, select the source seed's positive raw hindsight swap, breaking exact positive ties by smallest outgoing slot then incoming ID in UTF-8 byte order. Apply the identical physical swap on the target and record J0_target−JR_target. Genuine source abstention contributes zero; retain negative target gains [C01][C49][C54] | Both original ledgers and authorized futures, same outgoing/incoming identities; zero new predictor forwards once both ledgers exist. Use the registered base pair quantities, support, scales and intervals. Name every available pair with both directions [C01][C49] | Measures action repeatability across trained instances. The source uses its logged future. Independently maximizing each seed's gain would answer a different question. With fewer than two passing seeds the pair is unavailable [C01][C29][N01] |
| K3b R/A three-seed incoming transfer | On the E8 three-seed path, original T uses T1 records alone for a passing target with two passing incoming sources and identity-matched actions [C02][C511][C512]. T_B is the arithmetic mean of the two directed transfer ratios into seed B [C532]. S, T′ and S′ use the applicable T1 and T3 records [C513] | T_B uses the two incoming transfer ratios from permitted keys and scalars saved by the main reads; S_B with the other noise terms is computed only after the applicable noise reads [C02][C66][C511][C513] | Missing known source yields dependency NA; a documented unavailable input is not an integrity stop; for inputs in place apply the A04 Step 1a precedence. An integrity stop at either amplitude suppresses every item 10 sentence. If an original ledger or winner is implicated, withhold both item 9 and item 10 interpretations pending owner disposition and trace every affected quantity, including previously reported T1 results [C454][C455][C514]. Unrelated W results do not automatically fail [C514]; missing action identity is not abstention; with one incoming ratio missing, T_B and S_B are NA and the remaining ratio is not used in its place [C02][C69]. Under the E8 two-seed fallback no original three-seed transfer/noise conclusion is drawn [C02][C90] |
| K4 R/A, sites S5/S6 bound in K5 | Projection–sign: e=baseline whole-path best-mode error, delta=action best-mode minus baseline best-mode, D=1000 mean(norm(e)−norm(e+delta)), g=−1000 mean(unit(e) dot delta), B=1000 mean min(norm(delta)^2/(2 norm(e)),2 norm(delta)); at e=0 use unit(e)=0 and bound 2 norm(delta); g−B<=D<=g; projection addendum and implementation → reader amendment [C41][C42][C43][C44] | All-deletions primary population, not only replacement-eligible; requires all six native baseline/deletion paths, future and applicable fixed donor draws; Top-1 variant separate; reuse ledger, no new forward [C41][C43][C44]; computed in each seed's main-ledger truth read, in the hook after item 12 [C85] | Lloss=share(g<0 among D<−1 mm), Kcert=share(g<0 or g>B among abs(D)>1 mm); best-mode ties prefer native winner when it is an ADE minimizer, otherwise first minimizer; index switches are not physical mode matching; exact bound is not empirical evidence of a mechanism [C41][C43] |
| K5 R/A extension sites | Sites S5 (NDPNet) and S6 (DenseTNT): WOMD evaluation set, seeds 20261006/07/08, new-model extension sites written as architecture-secondary, not original confirmatory sites; site_index 5 and 6 follow S1–S4 = 1–4 [C41][C76][C87][C92][C102][C103] | Bootstrap SeedSequence([20261122,35,site_index]), 1000 draws, reinitialized for each seed; donors are the model's actual item 12a draws from SeedSequence([20261118, 12, sidx, lexical u]) with sidx the seed's position in (20261006, 20261007, 20261008); donor-sequence digests recorded by item 12 and by the hook as for S1 [C75][C80][C81][C99] | Seed rule as S1: site values and readings exist with at least two passers; exactly two carry "two of three registered seeds passed the usability gate" [C84]; one passer gives that seed's values and no reading [C84]. Use the registered Lloss tiers L ≥ 0.80, 0.50 ≤ L < 0.80, and L < 0.50 without change, plus the registered seed-tier discordance qualifier and suppression/unavailable rules [C41][C200][C214][C337][C338]. Apply the S3 architecture-secondary sentence form to the named model and the WOMD evaluation set; use the templates below, not the original nuPlan shared-recordings wording [C210][C214]. Outputs go through rows added by a reader specification amendment, structured as S1's rows 273–286 with the site name and site_index replaced; cells with 4 or fewer supporting scenes keep identifying and suppression metadata; no scene or action key export [C77][C78][C79][C86] |
| K6 R transfer boundary | CL156 addenda 05/06 planted-gain procedures target the original first-policy pipeline, with labels entering fit, tuning and scoring and registered role-independent permutation controls [C39][C40] | Applicable measured evidence must bind the actual pipeline; a procedure or another site's result is not a measured N6/S sensitivity check [C03][C39][C40] | Existing template cannot certify these new-model N6/S readers; report evidence absent/unbound at handback, retain owner-required later strengthening disposition rather than inventing a positive-control run in this assignment [C00][C03]. Before releasing a model’s first main read, require the positive control approved for that access stage [C528]. Bind that model’s final reader, adapters and configuration to per-fault evidence and a full-scale dry run on authorized unlabelled inputs with synthetic outcomes [C529]. Predeclare the planted relation, independent oracle and signal-breaking control; exercise the main view, both policies, nested fits, gates, per-seed scoring and joint reporting through the release entry, with recovery and failures recorded by model [C529]. This condition is for access, not for freezing this text [C528][C529]. |
| K7 A descriptive | For fixed (w,i,j), J0−JR = (J0−JO_i)+(JO_i−JR), O_i and R_ij sharing compacted prefix and tail position; accepted A/B actions → native Top-1 score [C00][C04] | Reuse S0/O/R predictions, zero additional forwards; use two prespecified selectors per model/seed. Hindsight selects K3a's positive raw winner. Decision time uses the actual outer-held-out S(F0-29) replacement after its own D10 gate. Use the exact same (i,j) for all paired terms. For abstention or an empty menu, record zero raw treatment contributions to the all-final mean and no selected action ID. Show selected counts and denominators separately for both selectors [C00][C29][C49][N01] | Aggregate signed terms on identical support within each selector; report all-final and selected-only means with counts (empty selected subset undefined). For the same deletion D_i, JO_i−JR=(JD_i−JR)−(JD_i−JO_i). This is an equivalent description of the tail-identity term. Keep hindsight-selected and decision-selected rows separate; terms concern raw native outputs, not S's calibrated realized outcome; algebra decomposes the selected intervention without identifying an architectural cause [C00][N01] |
| Next-A H (ledger H1) | Compare G(N6[F0-29 + X]) − G(N6[F0-29]), with G the signed all-final realized gain against common S0. For all real replacements form d_R(t)=t_R(t)−t0(t) in the common SDC frame [C00][C09][N01]. Concatenate flattened coordinate means and then population SDs across replacements at each of 30 times (x,y), giving 120 features. Keep N6 execution rule, learner family, menu, folds, residual targets, tuning opportunity and execution budget matched [C00][C09][C16][C29] | Extra information is the real-menu forwards, up to nL per eligible window; if those ledgers already exist, computational reuse does not erase the decision-time information cost [C00][N01] | Future test of incremental information to a fixed executor; report signed realized increment and cost, both arms return C-eval on ineligible windows, so paired increment there is zero. A resolved positive increment supports useful information in X for N6 at this observation cost. A small upper bound limits the tested summary/learner/executor at the stated resolution. A wide interval remains inconclusive. This comparison leaves the information content of other summaries and S execution ability open [C00][C16][N01] |
| Next-B H | Prior information (F0-29 or F0-29 + X) × executor (N6 or real-menu S) [C00][C29] | For each prior information set, give both executors the identical fitted, held-out residual predictions. Keep folds and support common. State which step sizes and gates are matched or tuned by strategy; count each queried forward once when X and S share a menu. Separately tuned gates make the executor contrast conditional on those tuning procedures [N01] | Worth its cost to separate prior quality from execution geometry and their interaction; W2 alone is not this factorial [C00][N01] |
| Next-C H | Six-path correspondence diagnostic across actions [C00][C29] | A candidate matching cost is mean Euclidean separation over the same 30 frames per pair of paths, minimized over one-to-one assignments of all six slots. Retain repeated slots, the native winner and ambiguity among optimal assignments. Specify the analyzed actions and tie treatment before attributing shifts; additional analysis even when predictions can be reused [N01] | Worth its cost to separate winner switching from matched-path displacement; slot identity alone cannot support this claim [C00][N01] |
| Next-D H | Same-cap retraining comparison [C00][C29] | New training plus matched evaluation under its own authority and budget [N01] | Worth its cost only for a question about capacity/representation/training-population confounding; subsampling K31 replacement menus cannot recreate the S0 produced at K14. Match the baseline roster, cap and training populations for a cap claim, and disclose remaining objective/representation differences. Comparisons to earlier models carry the raw80 training-population difference [C00][C17][N01] |

K31 采用 A04 的 WOMD 英文句，除了两处槽位替换外不改字；其余注册句及判据不变。[C219][C211][C212]
Square-bracket evidence tags such as [C211] are annotations, not part of registered wording or any copyable sentence template [N01].
<!-- [C211] --><pre>For each of the three checkpoints, the best of 31L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits, treating scenarios as independent)[C339][C340].
If only N1b qualifies as high, its √31-larger displacement prevents attributing the contrast to direction count.</pre><!-- [C212] -->

S5/S6 按 S3 的架构次要句式，具名模型与 WOMD 评估集，不声称与 nuPlan 的 S2 共用录制。到档子句及各种限定照原登记，不建立新阈值。[C210][C214]

```text
On the WOMD evaluation set, the NDPNet architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})[C341][C342].
On the WOMD evaluation set, the DenseTNT architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})[C343][C344].
```

Further ideas retained from both consultations [C29][C47][C48]. A matched query-budget comparison or real-versus-donor menu under one fitted prior becomes relevant if menu geometry or search cost drives the paper claim. D/U1/U32/Uall, ordinary transfer and S_donor already provide partial comparisons; the proposed comparison would require explicitly matched support and information budgets. DenseTNT pre-NMS basin mass requires the wider grid and a basin definition; an NMS padding mechanism requires candidate IDs and selection traces; reliability requires a prespecified event and evaluation protocol. These become valuable when the paper claims how modes or probabilities are formed. For the present claim about realized trajectory gains, P6 is the planned numeric comparison [C00][C29][N01].

## Truth-read order (r3)

| ID | Rule and source | Products, inputs and timing | Boundary and disclosure |
|---|---|---|---|
| T1 | Each seed's first truth read computes the main-ledger readings: W4 (E2), W2 (E3), the truth placebo E9 and every other row of this contract that needs no noise product, including original-input round two (K1); it has no noise-product prerequisite, including for the main joint analysis [C458] and may open only once the model-level E8 pre-read condition and the applicable access conditions have been satisfied [C57][C58][C210] | The seed's formal main ledger and the reader's main-read entry (R1); E9 needs no new forward once the menu exists [C02] | A04 scores items 9–10 inside the same single read per seed and places their gates before any truth read [C65][C66][C67]; for NDPNet and DenseTNT that placement is replaced by the T1–T4 sequence of up to three reads per seed under the owner's rulings of 2026-12-11 and 2026-12-12; disclose the deviation with these readings [C57][C58][C219][C220][C221] |
| T2 | Noise production follows main-ledger production, not access to the main readings: first the 0.1 m reading subset (N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m), then the N1 and N1b curves at 0.3, 1.0 and 3.0 m[C345][C346][C347][C348][C349]; each model may start when its main-ledger production no longer holds a card and a card is available [C57][C58] | Per seed, the reading subset is 12,294,492 forwards (3.7264 times the main ledger) and the curves 17,978,760 (5.4493 times), with N2 without O [C70][C71][C72] [C350][C351]| K2, the random streams, amplitudes, display form for the curves (the registered per-seed, per-amplitude summaries and applicable intervals, plus the three-passer arithmetic means as points only; where undefined or not all three pass, mark the affected mean unavailable, never average a subset) [C456][C457], gates and thresholds are fixed by this contract before the first main truth read. For each seed, compare its reading-subset seal with its own main read, and each named curve seal separately with its own main and noise reads. Report before or after only for pairs of events that occurred [C515]. Otherwise identify the absent event and its reason in the disclosure, with no access entry for an unperformed read [C515]. No assumption is made that main readings are known during noise production [C210][C215][C219][C220] |
| T3 | On the three-seed path, verify the seed's completed T1 and passing usability result before any T3 access [C459][C511][C516]. Process a passer only after the model-wide requirements and its own separate release are met, with its own access entry [C516][C517]. An interrupted main read follows the stop clause, not the failed-gate disposition [C100][C518]. The per-seed skip and the allocation of the original model-level gates across the separate reads are adaptations specified by this contract, subject to the owner's approval of its exact final bytes [C516][C519]. Score only the registered T2 reading subset (N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m) [C352][C353], including candidate matching as in K2; no dependency on curves [C219]. | Before the model's first T3 access require all three model-level pass receipts, including for any seed that failed usability, and require the exact four T2 reading-subset products for each registered seed to be digest-bound, sealed and individually inventoried by model, seed, method and original amplitude index. A missing inventory entry or an empty scope cannot authorize access [C460][C519][C520]. | Report available numerical results for passing seeds, but issue no item 9 or 10 interpretation unless all three pass. The E8 fallback is separate [C459][C210]. Use only saved, permitted keys and scalars for cross-seed work [C66][C516]; no truth reopen. One run per authorized read; stop on failure, no rerun with changed code [C66][C100][C219]. |
| T4 | Display-only N1 and N1b curves at 0.3, 1.0 and 3.0 m retain the registered T2 display [C354][C355][C356][C456][C457]. Before T4 access check the seed's passing T1 result and its own nonempty, named, sealed curve scope [C521][C522][C530][C531]. Require that seed's successful authorized T3, with separate T4 release and entry [C521][C522]. If its T3 was omitted, leave its curves unscored with no curve access entry, unless the owner expressly records a different sequence for that omission [C521][C522]. Disclose any exception; it changes no other gate or original amplitude index and cannot recast an interrupted read as an omission [C522][C518]. Per-seed gating, the placement of model-level gates, and the omission exception are adaptations specified by this contract, subject to exact-version approval [C519][C522]. Curves enter no reading rule [C217]. | Before the first curve access retain all three model-level pass receipts, including for seeds failing usability, and verify digest-bound seals for the named, nonempty curve scope fixed before release independently of observed readings [C216][C521][C522]. | At most three reads per seed. A block not both sealed and named at the authorized access stays unscored unless the owner separately rules; later arrivals do not authorize another read. Write only authorized scalars and permitted identity keys, not truth coordinates or frame-level errors [C66]; cross-seed work never reopens truth. One run per authorized read; stop on failure, no rerun with changed code. Round two stays in T1 and reuses main ledgers. An unavailable product limits its comparison only for lawfully obtained data and interpretation [C523]; it cannot waive a product gate or the K3b integrity stop [C02][C66][C89][C100][C521][C455][C523]. |

- T1 对 A04 的偏离：A04 原为每颗一次，噪声闸先于任何真值读取；补充 02 为两个新模型先分主读数、噪声读数，本稿再依 CL1035 写明每颗至多三次并披露。负责人原话仅“同意曲线另读一次真值”[C220]；主读数 → 0.1 m 噪声读数 → 曲线，是统筹提出[C357]。[C65][C66][C67][C202][C219][C220][C221]
- T2 的前向次数不含 O [C70][C71][C72]；方案 2.4 中的 12,591,428 是读法子集含 O 的次数，30,570,188 是全套含 O 的前向合计，不是曲线对应数 [C55][C423][C424][C426].

## Dependency disposition and handback

| Product / conflict | Current disposition and exact consequence |
|---|---|
| Native A/B inputs/actions and r4 command erratum | Accepted preparation is the cited review's evidence, not new formal prediction results; retain its CRLF wrapper erratum; no obsolete launch command is reproduced here [C04][C00] |
| Formal prediction ledgers, truth eligibility and per-seed CV gate | Pending separately authorized production/readback and scoring; counts above describe retained input support, not measured final outcomes; no endpoint value supplied in this contract [C00][N01] |
| Training-SDC C-train table | Pending same-seed SDC errors/cuts; W3 and C-train-dependent outputs remain pending; CL436 arm preparation currently requires the external table even for an otherwise C-eval-based analysis, so a future adapter must represent this logical separation without a dummy table [C08][C00] |
| K31 vs legacy reader | CL436 items18 has a reshape using 14, while the dispatch requires K31; copying it would misinterpret the menu; adapt by registered physical identities, preserving source estimands before any authorized scoring [C14][C00] |
| Three seeds and the legacy joint/noise consumers | With three seeds the registered joint path and the three-seed definitions apply (E8) [C19][C83]; read the noise subset under T3 and the display-only curves separately under T4 [C57][C58][C219]; under the E8 two-seed fallback the r2 text returns: pooled two-passer W reporting needs explicit model-specific signoff and the original noise/access conditions stay unresolved for their original uses [C19][C02][C00] |
| Native scores vs probability consumers | Main F0-29 and the sole labelled weight6 sensitivity resolve prior inputs; literal probability-derived results remain unavailable, rather than feeding sigmoid/log scores into probability consumers [C07][C09][C10][C11][C12][C00] |
| Perturbation, retest and round two | Bind repeated/perturbed outputs and their K31 protocol for retest/noise. Original-input round-two N6/S reuses original action predictions plus authorized nested fits and scoring inputs (K1). W3 separately depends on C-train. Noise production follows main-ledger production and may precede the main read; scoring uses separate authorized accesses for the reading subset and the display-only curves (T1–T4) [C57][C58][C210][C219]. A missing product never waives a T3 or T4 access requirement [C523]. For lawfully obtained results, mark only dependent quantities unavailable, subject to K3b and the registered interpretation rules [C523][C455] |
| Projection inputs/sites and planted evidence | S5/S6 site and product binding is fixed in K5; applicable measured planted-sensitivity evidence remains pending; source procedures are preserved without claiming transfer of their measured outcome or confirmatory status [C03][C41][C42][C43][C44][C218] |
| Scientific conflict | No contrary scientific ruling identified beyond the explicitly documented adaptation boundaries; remaining source-specific design/binding questions are not silently resolved by new thresholds or output substitution [C00][C29][N01] |

Document acceptance consists of mapping every dispatch item to the rows above and verifying the bound citations with the adjacent commit receipt; no new production test suite is delivered [C00][N01]. The document review's counterexamples are: relabelling F0-36 as score-free (P5/P6 fail), copying a K14 reshape (D3/K2 fail), using held-out calibration (D8 fails), maximizing S over S0 plus replacements (D10 fails), setting abstention total gain to zero (D10 fails), reading W1 as W2 (E3/E4 fail), calling two seeds the original three-seed noise study (E8/K3b fail), or holding a main reading until noise products exist (T1 fails) [N01]. These are review properties, not claims of executed synthetic tests [N01].

Permissible eventual paper statements must name the model, passing seed coverage, final/eligible population, menu, score view, decision-time information and forward cost, and endpoint resolution [C00][C02][C16]. Large oracle headroom with weak realized gains limits the tested rules at that resolution; discordant models limit a cross-model statement; neither establishes that useful neighbor information cannot exist [C00][C16][N01]. Preparation ends with this document and its source-validation receipt; model-specific signoff and formal prediction/scoring authority are separate events [C00].

```claims
C00 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\DISPATCH_WOMD_NDPNET_DENSETNT_ANALYSIS.md | 452fcfb1210251521bf35f5c7c1afcddd49734bee427623aaa52863b0b4f9967
C38 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C39 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C40 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
C41 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C42 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
C43 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c
C44 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b
C01 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C02 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C03 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\REVIEW_WOMD_AB_R5.md | a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6
C05 | sha | T5\cl279_womd_analysis_port\port\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C06 | sha | T5\cl248_forward_information\code\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C07 | sha | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | f2a090627eb0523e7c958462d00aade395a15e9a5896412285ceb3ef355d02ad
C08 | sha | T5\cl436_womd_reader_implementation\code\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C09 | sha | T5\cl248_forward_information\code\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils.py | a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C14 | sha | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C15 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\SCIENTIFIC_SOURCES.md | 31d08f7a11d93f4407e47beebc561df91c484c97f7f1c725da5b4b8fca3fa533
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\POST_CHECKPOINT_PLAN_WOMD_20261203.md | 65f76845caff08029ea43f45e3925f99b8f33604c379ba07f8cbbadcde1c49bb
C18 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C19 | sha | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | fabbd9d118fdcd67a9feb36b99cb6c1f2ac07ea17aff1b40806bac27f9277448
C23 | sha | T5\cl698_strengthening_cross_model\OPINION_CL698_STRENGTHENING.md | ea4aa2c5af97fdb173799a883d620b3b9933a7c6ae51f996a7df93417f0679d1
C27 | sha | T5\cl259_direction_prior_selection_controls\code\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C28 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C29 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\CONSULTATION_DECISIONS.md | 750faa80fb282ff7fb7405a8a86b37f976126e852ef7f40b610766f412ab3821
C30 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | 89 | contains "scores = out["pi"][center].sigmoid()"
C31 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | 605 | contains "F.log_softmax(scores, dim=-1)"
C32 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils.py | 1003 | contains "pred_probs.append(scores[i])"
C33 | line | T5\cl248_forward_information\code\cl244_core.py | 56 | contains "return np.concatenate([p, [ps[0] - ps[1]], pts, end.std(axis=0)])"
C34 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 89 | contains "_, rep = assemble(common, ctxm, summary, dev.repl)"
C35 | line | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | 57 | contains "math.fsum(float(p[k]) * float(pm[j, k])"
C36 | line | T5\cl248_forward_information\code\cl248_core.py | 18 | contains "p = p / p.sum()"
C37 | line | T5\cl259_direction_prior_selection_controls\code\cl243_core.py | 72 | contains "def best_first(scores):"
C45 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\EXECUTOR_WOMD_ANALYSIS_SPEC.md | 21337c0bfa3edf2324830392350d4c77e029d8d793fecfc93cf98c7741e64ae6
C46 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\CLAIMS_EXECUTOR_WOMD_ANALYSIS_SPEC_2.txt | 9c3b0577b4494aeb4be4d3c9bbe87f8aea84858ca79ef046d577008cb4693314
C47 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\claude-fable-5-2.md | dc7723c84b92e65d23fe107cfb1acf9c8a0039d1c7bd4508d3221e2dc8f2e842
C48 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\gpt-6.2-astra.md | 958df07dbc252bd7d4b5f1c6ffef2be1fc3598fee9baa5c1331bfa009d221dbe
C49 | sha | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244
C50 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | contains "[.025, .975]"
C51 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 228 | contains "ci[1] < 0"
C52 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 97 | contains "arrays, _ = ledger.load(w)"
C53 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 113 | contains "res = X8.score_ext("
C54 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 71 | contains "跨种子分析"
N01 | nocode | Prospective design decisions for these two models, scope of documentary delivery, mathematical deductions and boundaries of interpretation.
C55 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 56d8d5df4e313294fa397ccb5739de4eea862cd3b8b6efebe71d96f6698d1b82
C56 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7091 | contains "同意，但是要加快进度"
C57 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
C58 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C59 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C60 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 55 | contains "原生、全部合法删除、全部合法替换"
C61 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 41 | contains "每个非 ego 占用槽位恰好 L_w 次"
C62 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 43 | contains "同一 δ 下 N1b 的联合位移范数是 N1 的 √14 倍"
C63 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 49 | contains "共 14 × 32 次"
C64 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "N2 的抽取顺序"
C65 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "WOMD 上不另开读取"
C66 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "每颗种子读一次"
C67 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "第 9、10 项的闸先于读真值"
C68 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 390 | contains "只有两颗通过：用这两颗"
C69 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "缺一条时 T_B 与 S_B 记 NA"
C70 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^N2 per eps without O 3150786 \(S0 \+ D \+ R\) | exactly 1
C71 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^reading subset per seed .* 12294492 ratio to main 3\.7264$ | exactly 1
C72 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^curves per seed .* 17978760 ratio to main 5\.4493$ | exactly 1
C73 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^windows with L_w>=32 1121 | exactly 1
C74 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^S0 5858 D 148468 R 2996460 O 148468 total 3299254 | exactly 1
C75 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 25 | contains "SeedSequence([20261122,35,site_index])"
C76 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 25 | contains "S1–S4 用 1–4"
C77 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 28 | contains "273 · S1 · L"
C78 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 41 | contains "286 · S1 · Identity"
C79 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 138 | contains "at 4 or fewer"
C80 | line | T5\cl436_womd_reader_implementation\code\womdr\item12.py | 90 | contains "SeedSequence([20261118, 12, sidx, int(lex[w])])"
C81 | line | T5\cl436_womd_reader_implementation\code\womdr\common.py | 13 | contains "SEEDS = (20261006, 20261007, 20261008)"
C82 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 80 | contains "reshape(14, L)"
C83 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 54 | contains "three completed seed status records are required"
C84 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 145 | contains "Site means and readings exist only with at least two passers"
C85 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 151 | contains "A new hook after item 12"
C86 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 153 | contains "Outputs are written only through rows added"
C87 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 138 | contains "AutoBot, WOMD evaluation set, seeds 20261006/07/08"
C88 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 71 | contains "三颗登记种子中有几颗通过"
C89 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 12 | contains "MTR 及后续模型含第二轮与噪声对照：同意"
C90 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 22 | contains "r2 E8 的两种子适配文字保留作后备"
C91 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 45 | contains "就在看到任何读数之前退到两颗"
C92 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 98 | contains "\| site_index \| 5 \| 6 \|"
C93 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 65 | contains "31 × 32 = 992"
C94 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 61 | contains "联合范数是 N1 的 √31 倍"
C95 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 63 | contains "同一窗口同一次抽取的平移对两模型、三颗种子相同（配对）"
C96 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 20 | contains "two-seed interim"
C97 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 391 | contains "只有一颗通过"
C98 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "按 scenario_id 的 UTF-8 字节序升序，从 0 编号"
C99 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 103 | contains "直接用该模型 item 12a 实际抽到的供体，不重抽"
C100 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "真值运行只做一次"
C102 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 96 | contains "S5：NDPNet，WOMD 评估集"
C103 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 97 | contains "新模型扩展站点"
C200 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C202 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
C210 | sha | T5\cl1026_contract_r3_review\REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md | d90c18844ef04a37afef9fb417e837d4dde754f5801aba77747499f9e543a618
C211 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | contains "best of 14L"
C212 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 248 | contains "larger displacement prevents"
C213 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "三颗种子全部训练结束之后"
C214 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 128 | contains "the second architecture gave"
C215 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 28 | contains "各模型主线读数的生产不再占卡之后"
C216 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "对三颗种子都有签收的通过回执"
C217 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
C218 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 93 | contains "Pending new-model site/product binding"
C219 | sha | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 34d0c8a8786788ff7511fe619ca69d88839780bb8fc7ae20fb6d40f0cd5acb12
C220 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C221 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "三次读取的次序写成统筹的建议经负责人同意"
C310 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
C311 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 541 | ^.{16}(0\.5) | 0.5 | exact | single
C312 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 541 | ^.{16}(0\.5) | 0.5 | exact | single
C313 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{5}(0\.1) | 0.1 | exact | single
C314 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{60}(0\.05) | 0.05 | exact | single
C315 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{66}(0\.1) | 0.1 | exact | single
C316 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{71}(0\.2) | 0.2 | exact | single
C317 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{76}(0\.3) | 0.3 | exact | single
C318 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{81}(0\.5) | 0.5 | exact | single
C319 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{86}(0\.75) | 0.75 | exact | single
C320 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | \u039b = \{(0\.1) | 0.1 | exact | single
C321 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{39}(0\.2) | 0.2 | exact | single
C322 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{44}(0\.3) | 0.3 | exact | single
C323 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{49}(0\.5) | 0.5 | exact | single
C324 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{54}(0\.7) | 0.7 | exact | single
C325 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{64}(1\.5) | 1.5 | exact | single
C326 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 529 | ^.{7}(95) | 95% | exact | single
C327 | value | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | \[(\.025), | 0.025 | exact | single
C328 | value | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | , (\.975)\] | 0.975 | exact | single
C329 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 404 | ^.{13}(95) | 95% | exact | single
C330 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 238 | ^.{82}(98\.75) | 98.75% | exact | single
C331 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 389 | ^.{8}(0\.01) | 1% | exact | single | 100
C332 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
C333 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
C334 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
C335 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
C336 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
C337 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
C338 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
C339 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | ^.{85}(0\.1) | 0.1 | exact | single
C340 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | ^.{157}(98\.75) | 98.75% | exact | single
C341 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
C342 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
C343 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
C344 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
C345 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
C346 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
C347 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
C348 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
C349 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
C350 | value | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | 4 | ^.{88}(3\.7264) | 3.7264 | exact | single
C351 | value | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | 5 | ^.{64}(5\.4493) | 5.4493 | exact | single
C352 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
C353 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
C354 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
C355 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
C356 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
C357 | value | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | ^.{44}(0\.1) | 0.1 | exact | single
C410 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | 学习率 (1)e-3 恒定 | 0.001 | exact | single | 0.001
C411 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | β = \((0\.9), | 0.9 | exact | single
C412 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | β = \(0\.9, (0\.999)\) | 0.999 | exact | single
C413 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = (0\.01)(?=[,：]) | 0.01 | exact | single
C414 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ (0\.02)(?=[,：]) | 0.02 | exact | single
C415 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ (0\.05)(?=[,：]) | 0.05 | exact | single
C416 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ (0\.10)(?=[,：]) | 0.10 | exact | single
C417 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ (0\.15)(?=[,：]) | 0.15 | exact | single
C418 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ (0\.25)(?=[,：]) | 0.25 | exact | single
C419 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ (0\.35)(?=[,：]) | 0.35 | exact | single
C420 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ (0\.50)(?=[,：]) | 0.50 | exact | single
C421 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ 0\.50,\ (0\.75)(?=[,：]) | 0.75 | exact | single
C422 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ 0\.50,\ 0\.75,\ (1\.00)(?=[,：]) | 1.00 | exact | single
C423 | value | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 81 | ^### (2\.4) 成本$ | 2.4 | exact | single
C424 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 83 | contains "12,591,428 次"
C426 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 83 | contains "30,570,188 次前向"
C425 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 127 | contains "抽 8,192 行"
C450 | sha | T5\cl1046_gate_contract_r3_candidate_cl1045\GATE_CL1046_CONTRACT_R3_READ_r3.md | acbc39ce2c19368ef69ef2dfefd8973f26df58fa53227447b03b1b0c6131ab60
C451 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 413 | contains "按下面的顺序判"
C452 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 408 | contains "并列冻结版第 5 项对应的 U32 行及其原有区间"
C453 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 558 | contains "得到最终评估窗口集"
C454 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 226 | contains "因输入缺失而无法连接时"
C455 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 232 | contains "牵涉原输入时，先要用户裁定"
C456 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 406 | contains "第 9、10 项每颗种子的量用 98.75%"
C457 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 407 | contains "第 9、10 项三颗种子的算术平均"
C458 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 111 | contains "R8 joint input paths observed ['NDPNet/main/20261006.access'"
C459 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 262 | contains "搜索读法不适用；只报通过的种子的数值"
C460 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 574 | contains "封存与闸的回执齐全并签收"
C509 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 63 | contains "The freeze record identifies the approved files and review receipts"
C510 | sha | T5\cl1050_gate_contract_r3_post_review_cl1049\GATE_CL1050_CONTRACT_R3_FINAL_READ.md | b73cd921c28637e0207fc07ae01e3e1f7a3ddc8796d6cea92c437cc9ac6c2d0c
C511 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "各支的量词照补充说明 03 第三节"
C512 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 159 | contains "two passing incoming sources required"
C513 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "各自输入的状态之后"
C514 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 32 | contains "withhold both item 9 and item 10 interpretations pending owner disposition"
C515 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 46 | contains "Report before or after only for pairs of events that occurred."
C516 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "可用性门的结果"
C517 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "闸先于读真值"
C518 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "中途失败即停，不改代码重跑"
C519 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 57 | contains "绑定最终批准记录"
C520 | line | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 40 | contains "已封存的读法子集"
C521 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C522 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 42 | contains "A sequence exception changes no other gate."
C523 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 24 | contains "A missing product never waives a T3 or T4 access requirement."
C528 | ruling | T5\cl1054_dispatch_contract_r3_second_review_edits\USER_INSTRUCTION_20261212_2329_POSITIVE_CONTROL_BEFORE_MAIN_READ.md | 5 | contains "同意挡在主读取前"
C529 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 147 | contains "bind its final reader, adapters and configuration to the fault evidence and a full-scale dry run on authorized unlabelled inputs with synthetic outcomes"
C530 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "负责人的原话只有第 5 行那一句"
C531 | line | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 41 | contains "单独放行，单独记访问"
C532 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "N2 的 T_B 是进入种子 B 的两条定向迁移比的平均"
```
===== Material D =====
"""CL298 extended core (SPEC_CL298_v0_2.md ee74e296...): one fit per seed, dataset-independent.

Single entry `score_ext` (the counterpart of CL279 analysis_core.run/score_errors): the caller injects the window table
(dev), the F0 matrix, the stored ledger actions, the error y0 - y (from its own truth source), the aggregator, the keep
masks and the P6 grid.  Nothing here opens a file.  The bound modules are imported unchanged; the statements taken from
cl259_run.run (f3b87a55...) and cl290_run.run (d976dac9...) keep their order, batches and float64 arithmetic:

  tables     analysis_core.correction_tables (shared strict path) -> C-med (P10, P3 fallback) per exclusion set;
             P10 strata of the same build_prior call kept for N6.
  residuals  R_of / Rout / G_c as cl259_run.py:231-236.
  ridge      fit / pred / BASEB (F0) as cl290_run.py:384-414 (= cl259_run.py:254-291).
  C, CG      cl259_run.py:277-313 (F0 branch), selection by cl244_core.select_lam_alpha / cl253_core.select_joint3.
  pass 2     per replaceable window: scoring call (label-free; menu of the source window, prior lam * rhat of the
             receiving window) then a separate realisation call (cl259_core.window_realized with the receiving
             window's residuals).  S: source = the window itself; S_donor: source = first_donor(w).
  S, S_donor cl290_run.py:555-590 (s_arm / lam_keys).
  N1-N6      cl259_run.py:460-529 (F0 only).
  M1, M2     cl290_run.py:777-803 (outer folds only, no tuning).
  N6-1se     SPEC_CL298_v0_2.md section 4 (addendum 04 draft v0.5 section 6; NOT FROZEN in addendum 04).
"""
import math
from types import SimpleNamespace

import numpy as np

from . import analysis_core as AC
from . import cl240_core as C
from . import cl243_core as P
from . import cl244_core as Q
from . import cl245_core as Z
from . import cl248_core as W
from . import cl253_core as K5
from . import cl259_core as K9

N_FOLDS = 5
RSS_LIMIT_GB = 12.0
UNFROZEN = '补充说明 04 未冻结'
N_ARMS = tuple('%s|F0' % nm for nm in K9.N_ARMS)
GATED = ('CG|F0', 'S|F0', 'Sdonor|F0') + N_ARMS + ('M1', 'M2', 'N6-1se')


class ResourceStop(RuntimeError):
    pass


class N6SEStop(RuntimeError):
    """N6-1se: fewer than two units in the inner holdout -> the sample SE is undefined; stop and report."""


def rss_gb():
    try:
        with open('/proc/self/status') as f:
            for line in f:
                if line.startswith('VmRSS:'):
                    return float(line.split()[1]) / 1048576.0
    except OSError:
        return None
    return None


def rss_check(where, chk):
    g = rss_gb()
    chk.setdefault('rss_gb', {})[where] = g
    if g is not None and g > RSS_LIMIT_GB:
        raise ResourceStop('resident memory %.2f GB exceeds %.0f GB at %s' % (g, RSS_LIMIT_GB, where))


def lam_out(v):
    return 'dir' if v == K9.DIR else v


# ------------------------------------------------------------------------------------------------ units for N6-1se
def scenario_units(dev, z, keep):
    """WOMD: one unit per kept scenario (all of them, zeros included)."""
    return np.asarray(z, dtype=np.float64)[np.asarray(keep, dtype=bool)]


def day_units(dev, z, keep):
    """nuPlan form (synthetic checks only): per recording the mean over its kept windows, per vehicle-day the mean over
    its recordings with a kept window; one value per day with a kept window (zeros included)."""
    z = np.asarray(z, dtype=np.float64); keep = np.asarray(keep, dtype=bool)
    by_rec = {}
    for k in np.flatnonzero(keep):
        by_rec.setdefault(int(dev.rec[k]), []).append(k)
    by_day = {}
    for r, ks in sorted(by_rec.items()):
        by_day.setdefault(int(dev.day[ks[0]]), []).append(math.fsum(z[ks]) / len(ks))
    return np.array([math.fsum(v) / len(v) for _, v in sorted(by_day.items())], dtype=np.float64)


def select_1se(rows, u_star, se):
    """N6-1se threshold choice among the 12 original P6 rows of (alpha*, kappa*): U >= U* - SE, then the lowest rate,
    then the smallest grid number.  No SEL_TOL_MM, no new quantile."""
    ok = [c for c in rows if c['U'] >= u_star - se]
    return min(ok, key=lambda c: (c['rate'], c['grid']))


# ------------------------------------------------------------------------------------------------ scoring / realisation
def score_menu(Y, s0, sw, pri, chunk=64):
    """Scoring call (label-free): cl243_core.dhat on the source window's original action axis Y for every prior of pri,
    first maximum over the swap rows in ledger order (cl259_core.pick_dhat).  Returns (score (P,), j (P,))."""
    return K9.pick_dhat(Y, s0, sw, pri, chunk=chunk)[0]


def realize_menu(Y, s0, sw, res5, a_p, j):
    """Realisation call: realised gains of the source menu under the receiving window's residuals res5 (5, 30, 2)
    (cl259_core.window_realized), taken at the already fixed swap index j of each prior (outer fold a_p)."""
    return K9.window_realized(Y, s0, sw, res5)[a_p, j]


_G = None


def _p2(k):
    return pass2_window(_G, k)


def pass2_window(G, k):
    acts, donor, base_of, R_of, fold = G['acts'], G['donor'], G['base_of'], G['R_of'], G['fold']
    a_p, ch = G['a_p'], G['chunk']
    pri = K9.prior_stack(base_of(k), K9.LAM8)[G['pri_run']]
    Y, kind = acts[k]['Y'], acts[k]['kind']
    s0 = int(np.flatnonzero(kind == C.A_S0)[0]); sw = kind == C.A_REP
    sS, jS = score_menu(Y, s0, sw, pri, ch)
    d = int(donor[k])
    if d >= 0:
        Yd, kd = acts[d]['Y'], acts[d]['kind']
        s0d = int(np.flatnonzero(kd == C.A_S0)[0]); swd = kd == C.A_REP
        sD, jD = score_menu(Yd, s0d, swd, pri, ch)
    # ---- realisation (after the winners are fixed); residuals of the receiving window k
    g = int(fold[k])
    res5 = np.stack([R_of[Z.model_key(a, g)][k] for a in range(N_FOLDS)])
    uS = realize_menu(Y, s0, sw, res5, a_p, jS)
    if d >= 0:
        uD = realize_menu(Yd, s0d, swd, res5, a_p, jD)
    else:
        sD = np.full(len(pri), np.nan); jD = np.full(len(pri), -1, dtype=np.int64); uD = np.full(len(pri), np.nan)
    return k, (sS, jS, uS), (sD, jD, uD)


# ------------------------------------------------------------------------------------------------ main entry
def score_ext(dev, X, Y0, E, acts, donor, pc, agg, keep_of, *, strict_tables, external=None, n6_1se_units=None,
              workers=1, chunk=64, folds_run=None, log=print, _debug=None):
    """dev: n, window_id, fold, day, rec, v0, repl.  X (n, 36): F0 matrix (rows of non-replaceable windows unused).
    Y0, E (n, 30, 2): S0 Top-1 and y0 - y.  acts {k: {'Y', 'kind', 'M6', 'k0'}} for every replaceable window k (Y: full
    float64 Top-1 action axis of the ledger).  donor (n,): first_donor.  pc: grid_thresholds, SEL_TOL_MM.
    agg(dev, values, keep) -> {'mean'}.  keep_of(a): windows outside outer fold a.  n6_1se_units: None (skip N6-1se)
    or units(dev, z, keep).  folds_run: outer folds to run (timing only; default all).  _debug: synthetic tests only (a
    dict that receives references to intermediate objects; it changes no computation)."""
    global _G
    chk = {}
    n = dev.n
    fold, day, rec, v0, repl = dev.fold, dev.day, dev.rec, dev.v0, dev.repl
    folds_run = list(range(N_FOLDS)) if folds_run is None else list(folds_run)
    r_idx = np.flatnonzero(repl)
    n_rep = int(len(r_idx))
    pos_r = np.full(n, -1, dtype=np.int64); pos_r[r_idx] = np.arange(n_rep)
    grid_api = SimpleNamespace(grid_thresholds=pc.grid_thresholds, agg3=agg)
    tol = pc.SEL_TOL_MM
    keys = Z.all_keys(3)
    allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}
    elig = {K: repl & allowed[K] for K in keys}
    if not (E.shape == (n, 30, 2) and Y0.shape == (n, 30, 2) and np.isfinite(E).all()):
        raise ValueError('error / S0 arrays')
    # ================================================================ C-med tables (shared strict path), residuals
    tables = AC.correction_tables(dev, E, keys, elig, strict_tables)
    strata10 = {K: P.build_prior(E, v0, day, rec, elig[K], 'P10')['strata'] for K in keys if len(K) <= 2}

    def et(K, k):
        return tables[Z.resid_key(K, fold[k])][k]
    R_of = {K: np.stack([E[k] - et(K, k) for k in range(n)]) for K in keys if len(K) <= 2}
    Rout = np.stack([R_of[frozenset({int(fold[k])})][k] for k in range(n)])
    Etil = np.stack([tables[frozenset({int(fold[k])})][k] for k in range(n)])
    Gc = Q.corr_gain(E, Etil)
    ext_gain = Q.corr_gain(E, external(v0)) if external is not None else None
    del tables
    rss_check('after_tables', chk)
    # ================================================================ ridge fits, BASEB (F0)
    fits = {}

    def fit(K, alpha):
        key = (K, alpha)
        if key not in fits:
            m = allowed[K] & repl
            fits[key] = Q.Ridge(X[m], R_of[K][m].reshape(-1, 60), alpha)
        return fits[key]

    def pred(K, alpha, idx):
        return fit(K, alpha).predict(X[idx]).reshape(-1, 30, 2)
    BASEB = {}
    for alpha in K5.ALPHAS_B:
        BASEB[alpha] = {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)}
    for a in range(N_FOLDS):
        tr = np.flatnonzero((fold != a) & repl)
        for alpha in K5.ALPHAS_B:
            ph = np.empty((len(tr), 30, 2))
            for b in range(N_FOLDS):
                if b == a:
                    continue
                mb = fold[tr] == b
                ph[mb] = pred(Z.model_key(a, b), alpha, tr[mb])
            for g_ in range(N_FOLDS):
                m = np.flatnonzero((fold == g_) & repl)
                BASEB[alpha][a][m] = ph[fold[tr] == g_] if g_ != a else pred(frozenset({a}), alpha, m)
    # ================================================================ C, CG (F0)
    TOT, INC, ACT, PF = {'baseline': Gc}, {}, {}, {}
    incC = np.zeros(n); incCG = np.zeros(n); actCG = np.zeros(n, dtype=bool)
    PF['C|F0'], PF['CG|F0'] = [], []
    for a in folds_run:
        keep = keep_of(a)
        tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
        Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
        cC, cG = [], []
        for alpha in K5.ALPHAS_B:
            ph = BASEB[alpha][a][tr]
            for lam in K5.LAM_C_B:
                inc = np.zeros(n); inc[tr] = K5.c_outer(Rtr, ph, lam)
                cC.append({'lam': lam, 'alpha': alpha, 'U': agg(dev, inc, keep)['mean']})
            for lam in K5.LAM_GATED_B:
                p = lam * ph
                for c in Z.grid_candidates(grid_api, dev, W.gate_score(p), Q.corr_gain(Rtr, p), tr, keep):
                    c['lam'] = lam; c['alpha'] = alpha
                    cG.append(c)
        chC = Q.select_lam_alpha(cC)
        incC[te] = K5.c_outer(Rout[te], BASEB[chC['alpha']][a][te], chC['lam'])
        chG = K5.select_joint3(cG, tol)
        gi, ga, _ = K5.cg_outer(Rout[te], BASEB[chG['alpha']][a][te], chG['lam'], chG['tau'])
        incCG[te], actCG[te] = gi, ga
        PF['C|F0'].append({'outer_fold': a, 'chosen': {'alpha': chC['alpha'], 'lam': chC['lam'], 'inner_U': chC['U']}})
        PF['CG|F0'].append({'outer_fold': a, 'chosen': chG})
    TOT['C|F0'], INC['C|F0'], ACT['C|F0'] = Gc + incC, incC, repl.copy()
    TOT['CG|F0'], INC['CG|F0'], ACT['CG|F0'] = Gc + incCG, incCG, actCG
    rss_check('after_C_CG', chk)
    # ================================================================ pass 2: scoring then realisation (memory only)
    AB = [(a, alpha) for a in range(N_FOLDS) for alpha in K9.ALPHAS]
    ab_pos = {x: j for j, x in enumerate(AB)}
    a_of = np.array([a for a, _ in AB], dtype=np.int64)
    NA, N8 = len(AB), len(K9.LAM8)
    set_run = [j for j, (a, _) in enumerate(AB) if a in folds_run]
    pri_run = np.array([j * N8 + li for j in set_run for li in range(N8)], dtype=np.int64)
    ip_, il_ = pri_run // N8, pri_run % N8

    def base_of(k):
        return np.stack([BASEB[alpha][a][k] for a, alpha in AB])
    SS = {nm: (np.full((NA, N8, n), np.nan), np.full((NA, N8, n), -1, dtype=np.int64), np.full((NA, N8, n), np.nan))
          for nm in ('S', 'donor')}
    _G = {'acts': acts, 'donor': donor, 'base_of': base_of, 'R_of': R_of, 'fold': fold, 'a_p': a_of[ip_],
          'chunk': int(chunk), 'pri_run': pri_run}

    def store(res):
        k, s_, d_ = res
        for nm, v in (('S', s_), ('donor', d_)):
            for t in range(3):
                SS[nm][t][ip_, il_, k] = v[t]
    ks = [int(k) for k in r_idx]
    if workers > 1:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(int(workers)) as pool:
            for cnt, res in enumerate(pool.imap(_p2, ks, chunksize=4)):
                store(res)
                if (cnt + 1) % 500 == 0:
                    log('pass 2 %d/%d windows' % (cnt + 1, n_rep))
                    rss_check('pass2', chk)
    else:
        for cnt, k in enumerate(ks):
            store(pass2_window(_G, k))
            if (cnt + 1) % 500 == 0:
                log('pass 2 %d/%d windows' % (cnt + 1, n_rep))
                rss_check('pass2', chk)
    _G = None
    rss_check('after_pass2', chk)

    # ================================================================ S, S_donor (s_arm / lam_keys)
    def s_arm(store_nm, chooser):
        act = np.zeros(n, dtype=bool); inc = np.zeros(n); jch = np.full(n, -1, dtype=np.int64); sels = []
        for a in folds_run:
            keep = keep_of(a)
            tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
            cands = []
            for alpha in K9.ALPHAS:
                for li, lam in enumerate(K9.LAM8):
                    p_ = ab_pos[(a, alpha)]
                    s_, u_ = SS[store_nm][0][p_, li], SS[store_nm][2][p_, li]
                    for c in Z.grid_candidates(grid_api, dev, s_[tr], u_[tr], tr, keep):
                        c['lam'] = lam; c['alpha'] = alpha
                        c['_x'] = (store_nm, alpha, li, lam)
                        cands.append(c)
            ch = chooser(cands)
            _, alpha, li, lam = ch['_x']
            p_ = ab_pos[(a, alpha)]
            s_, j_, u_ = (v_[p_, li] for v_ in SS[store_nm])
            on = te[np.isfinite(s_[te]) & (s_[te] > ch['tau'])]
            act[on] = True; inc[on] = u_[on]; jch[on] = j_[on]
            o = {k_: v_ for k_, v_ in ch.items() if k_ != '_x'}
            o['lam'] = lam_out(o['lam'])
            sels.append({'outer_fold': a, 'chosen': o})
        return act, inc, jch, sels
    actS, incS, jS, PF['S|F0'] = s_arm('S', lambda cs: K5.select_joint3(cs, tol))
    TOT['S|F0'] = Z.total_with_action(Gc, actS, incS); INC['S|F0'] = np.where(actS, incS, 0.0); ACT['S|F0'] = actS
    actD, incD, jD, PF['Sdonor|F0'] = s_arm('donor', lambda cs: K9.select_s(cs, tol))
    TOT['Sdonor|F0'] = Z.total_with_action(Gc, actD, incD); INC['Sdonor|F0'] = np.where(actD, incD, 0.0)
    ACT['Sdonor|F0'] = actD
    del SS
    rss_check('after_S', chk)
    # ================================================================ N1-N6 (F0)
    n6fit = {K: K9.n6_fit(R_of[K][elig[K]], strata10[K][elig[K]]) for K in keys if len(K) <= 2}
    chk['N6_layers_per_exclusion_set'] = {'min': int(min(len(v_) for v_ in n6fit.values())),
                                          'max': int(max(len(v_) for v_ in n6fit.values()))}
    fcache = {}

    def fields(arm, a, alpha):
        key = (arm, a, alpha)
        if key not in fcache:
            rh = BASEB[alpha][a][r_idx]
            if arm in ('N1', 'N3', 'N4'):
                u = rh if arm == 'N1' else (K9.n3_field(rh) if arm == 'N3' else
                                            np.stack([K9.n4_field(rh[j], acts[int(k)]['M6'], acts[int(k)]['k0'])
                                                      for j, k in enumerate(r_idx)]))
                fcache[key] = {'u': u, 'g': W.gate_score(rh)}
            elif arm in ('N2', 'N5'):
                fcache[key] = {'rh': rh}
            else:
                V = np.zeros((n_rep, 30, 2)); mk = np.zeros(n_rep); has = np.zeros(n_rep, dtype=bool)
                for g_ in range(N_FOLDS):
                    K = Z.model_key(a, g_)
                    m = np.flatnonzero(fold[r_idx] == g_)
                    V[m], mk[m], has[m] = K9.n6_lookup(n6fit[K], strata10[K][r_idx[m]])
                fcache[key] = {'V': V, 'mk': mk, 'has': has, 'ip': K9.n6_inner(rh, V)}
        return fcache[key]

    def corr(arm, a, alpha, prm, sel_):
        F = fields(arm, a, alpha)
        if arm in ('N1', 'N3', 'N4'):
            c, ok = K9.step_corr(F['u'][sel_], prm['p'])
            return c, K9.gate_nan(F['g'][sel_], ok)
        if arm == 'N2':
            c, ok = K9.n2_corr(F['rh'][sel_], prm['p'])
            return c, K9.gate_nan(W.gate_score(F['rh'][sel_]), ok)
        if arm == 'N5':
            c, sd_, ok = K9.n5_corr(F['rh'][sel_], prm['lam'], prm['b'])
            return c, K9.gate_nan(sd_, ok)
        c, aip, ok = K9.n6_corr(F['ip'][sel_], F['V'][sel_], F['mk'][sel_], F['has'][sel_], prm['p'])
        return c, K9.gate_nan(aip, ok)
    grids = {nm: [{'p': s} for s in K9.STEPS] for nm in ('N1', 'N2', 'N3', 'N4')}
    grids['N5'] = [{'lam': lam, 'b': b} for lam in K9.LAM8 for b in K9.STEPS]
    grids['N6'] = [{'p': kp} for kp in K9.KAPPAS]
    forced = {}
    n6 = {}                                                   # per a: chosen row, its 12 rows, tr / te
    c6_out = np.zeros((n, 30, 2))
    for full_nm in N_ARMS:
        arm = full_nm.split('|')[0]
        chooser = K9.select_n5 if arm == 'N5' else K9.select_step
        inc = np.zeros(n); act = np.zeros(n, dtype=bool); sels = []; nforced = 0
        for a in folds_run:
            keep = keep_of(a)
            tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
            Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
            ptr, pte = pos_r[tr], pos_r[te]
            cands = []
            for alpha in K9.ALPHAS:
                for prm in grids[arm]:
                    c, sc = corr(arm, a, alpha, prm, ptr)
                    for cd in Z.grid_candidates(grid_api, dev, sc, Q.corr_gain(Rtr, c), tr, keep):
                        cd['alpha'] = alpha
                        cd.update(prm)
                        cands.append(cd)
            ch = chooser(cands, tol)
            c, sc = corr(arm, a, ch['alpha'], ch, pte)
            gi, ga = W.gated(Q.corr_gain(Rout[te], c), sc, ch['tau'])
            inc[te], act[te] = gi, ga
            nforced += int(np.sum(~np.isfinite(sc)))
            sels.append({'outer_fold': a, 'chosen': dict(ch)})
            if arm == 'N6':
                c6_out[te] = np.where(ga[:, None, None], c, 0.0)
                rows = [cd for cd in cands if cd['alpha'] == ch['alpha'] and cd['p'] == ch['p']]
                n6[a] = {'ch': ch, 'rows': rows, 'tr': tr, 'te': te, 'Rtr': Rtr, 'ptr': ptr, 'pte': pte, 'keep': keep,
                         'c': c, 'sc': sc}
            rss_check('N_%s_a%d' % (arm, a), chk)
        TOT[full_nm], INC[full_nm], ACT[full_nm] = Gc + inc, inc, act
        PF[full_nm] = sels
        forced[full_nm] = nforced
    chk['N_forced_not_acting_outer_windows'] = forced
    # ================================================================ N6-1se (addendum 04 not frozen)
    if n6_1se_units is not None:
        inc1 = np.zeros(n); act1 = np.zeros(n, dtype=bool); sels1 = []
        for a in folds_run:
            x = n6[a]; ch = x['ch']; tr, te = x['tr'], x['te']
            ci, sci = corr('N6', a, ch['alpha'], ch, x['ptr'])
            gii, gai = W.gated(Q.corr_gain(x['Rtr'], ci), sci, ch['tau'])
            z = np.zeros(n); z[tr] = gii
            zu = n6_1se_units(dev, z, x['keep'])
            D = int(len(zu))
            if D < 2:
                raise N6SEStop('N6-1se: outer fold %d has D = %d units (< 2)' % (a, D))
            se = float(np.std(zu, ddof=1) / math.sqrt(D))
            if len(x['rows']) != 12:
                raise RuntimeError('N6-1se: expected the 12 P6 rows of (alpha*, kappa*), got %d' % len(x['rows']))
            ch1 = select_1se(x['rows'], ch['U'], se)
            gi1, ga1 = W.gated(Q.corr_gain(Rout[te], x['c']), x['sc'], ch1['tau'])
            inc1[te], act1[te] = gi1, ga1
            o = dict(ch1)
            o.update({'U_star': ch['U'], 'tau_star': ch['tau'], 'SE': se, 'D_units': D,
                      'agg_z_equals_U_star': bool(agg(dev, z, x['keep'])['mean'] == ch['U']), 'flag': UNFROZEN})
            sels1.append({'outer_fold': a, 'chosen': o})
        TOT['N6-1se'], INC['N6-1se'], ACT['N6-1se'] = Gc + inc1, inc1, act1
        PF['N6-1se'] = sels1
    # ================================================================ M1, M2 (outer only, no tuning)
    incM1 = np.zeros(n); actM1 = np.zeros(n, dtype=bool)
    incM2 = np.zeros(n); actM2 = np.zeros(n, dtype=bool); n_m1_g0 = 0; n_m2_nodonor = 0
    act6 = ACT['N6|F0']
    for a in folds_run:
        ch = n6[a]['ch']
        te = np.flatnonzero((fold == a) & repl)
        pte = pos_r[te]
        F = fields('N6', a, ch['alpha'])
        rh = BASEB[ch['alpha']][a][te]
        on6 = act6[te]
        g_ = W.gate_score(rh)
        use = on6 & (g_ > 0)
        n_m1_g0 += int(np.sum(on6 & ~(g_ > 0)))
        cM1 = np.where(use[:, None, None], (ch['p'] * (F['mk'][pte] / np.where(use, g_, 1.0)))[:, None, None] * rh, c6_out[te])
        cM1 = np.where(on6[:, None, None], cM1, 0.0)
        incM1[te] = np.where(on6, Q.corr_gain(Rout[te], cM1), 0.0); actM1[te] = on6
        dte = donor[te]
        hasd = dte >= 0
        n_m2_nodonor += int(np.sum(~hasd))
        rhd = np.zeros((len(te), 30, 2))
        rhd[hasd] = BASEB[ch['alpha']][a][dte[hasd]]
        ip2 = K9.n6_inner(rhd, F['V'][pte])
        c2, aip2, ok2 = K9.n6_corr(ip2, F['V'][pte], F['mk'][pte], F['has'][pte] & hasd, ch['p'])
        gi2, ga2 = W.gated(Q.corr_gain(Rout[te], c2), K9.gate_nan(aip2, ok2), ch['tau'])
        incM2[te], actM2[te] = gi2, ga2
    TOT['M1'], INC['M1'], ACT['M1'] = Gc + incM1, incM1, actM1
    TOT['M2'], INC['M2'], ACT['M2'] = Gc + incM2, incM2, actM2
    chk['M1_acted_with_g_rhat_0_kept_c6'] = n_m1_g0
    chk['M2_windows_without_donor'] = n_m2_nodonor
    if _debug is not None:
        _debug.update(BASEB=BASEB, fields=fields, act6=act6, c6_out=c6_out, n6=n6, Rout=Rout, donor=donor, pos_r=pos_r)
    else:
        del fcache
    rss_check('end', chk)
    return SimpleNamespace(baseline=Gc, external=ext_gain, totals=TOT, increments=INC, acted=ACT, per_fold=PF,
                           s_choice=jS, donor_choice=jD, checks=chk,
                           calibration=Etil, n6_fixed=c6_out)
===== Material E =====
"""CL259 core (SPEC_CL259_v1_2.md bcb272bb...): pure functions only; no file, truth or ledger access.

Label-free functions (direction fields, limited corrections, gate scores, swap scores, pairings): n3_field, n4_field,
step_corr, n2_corr, n5_corr, n6_corr, gate_nan, dir_scores, prior_stack, pick_dhat, pick_dir, window_scores,
rand_subset, perm_partner, first_donor, in_cheap_set.  None of them takes truth, e, r or a label; their inputs are
stored outputs, ledger identities, window structure and already fitted parameters (the ridge prediction, v_k, m_k).
Fit function (reads the residuals of training windows only): n6_fit.
Evaluation function (takes residuals, returns realized gains): window_realized.
"""
import math

import numpy as np

from . import cl240_core as C
from . import cl243_core as P
from . import cl247_core as N7
from . import cl248_core as W
from . import cl253_core as K5

# ------------------------------------------------------------------------------------------------ fixed grids (spec)
ALPHAS = K5.ALPHAS_B                                               # {0.1, 10, 1e3, 1e5, 1e7}
LAM8 = K5.LAM_GATED_B                                              # CL253 S grid (8 values, up to 2.0)
STEPS = (5.0, 10.0, 20.0, 30.0, 50.0, 75.0, 100.0, 150.0)          # s (N1-N4) and b (N5), mm
KAPPAS = (0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0)                     # N6
LAM_PLUS = LAM8 + (3.0, 5.0, 10.0)                                 # S+ (the pure-direction level is separate)
DIR = math.inf                                                     # lambda key of the pure-direction level (after 10)
RAND_M = 58
RAND_PREFIX = (20261118, 59)
N_ARMS = ('N1', 'N2', 'N3', 'N4', 'N5', 'N6')
T_BASIS = np.stack([N7.T_SEC, N7.T_SEC ** 2], axis=1)              # (30, 2): {t, t^2}, no constant


# ------------------------------------------------------------------------------------------------ direction fields
def n3_field(rhat):
    """N3: least squares of the x and the y component of rhat (..., 30, 2) on {t, t^2}; returns the fitted values."""
    rhat = np.asarray(rhat, dtype=np.float64)
    flat = rhat.reshape(-1, 30, 2)
    rhs = flat.transpose(1, 0, 2).reshape(30, -1)                  # (30, 2 m): one column per window and component
    coef = np.linalg.lstsq(T_BASIS, rhs, rcond=None)[0]
    fit = (T_BASIS @ coef).reshape(30, -1, 2).transpose(1, 0, 2)
    return fit.reshape(rhat.shape)


def n4_field(rhat, M, k0):
    """N4 for one window: rhat (30, 2) as a 60-vector projected on {M[k] - M[k0]: k != k0} (5 vectors) by
    numpy.linalg.lstsq (rcond=None); returns the projection (30, 2).  Six identical modes -> exactly 0."""
    M = np.asarray(M, dtype=np.float64)
    k0 = int(k0)
    B = np.stack([(M[k] - M[k0]).reshape(-1) for k in range(len(M)) if k != k0], axis=1)        # (60, 5)
    coef = np.linalg.lstsq(B, np.asarray(rhat, dtype=np.float64).reshape(-1), rcond=None)[0]
    return (B @ coef).reshape(30, 2)


# ------------------------------------------------------------------------------------------------ limited corrections
def step_corr(u, s):
    """N1 / N3 / N4: c = (s / 1000) * u / mean_t |u_t|, so that gate_score(c) = s (mm).  u (m, 30, 2).
    Returns (c, ok); ok False (and c = 0) where mean_t |u_t| = 0: the window does not act."""
    u = np.asarray(u, dtype=np.float64)
    mu = np.linalg.norm(u, axis=-1).mean(axis=-1)
    ok = mu > 0
    c = (s / 1000.0) * u / np.where(ok, mu, 1.0)[..., None, None]
    return np.where(ok[..., None, None], c, 0.0), ok


def n2_corr(rhat, s):
    """N2: c = rhat * min(1, s / g), g = gate_score(rhat) (mm).  Returns (c, ok); ok False (c = 0) where g = 0."""
    rhat = np.asarray(rhat, dtype=np.float64)
    g = W.gate_score(rhat)
    ok = g > 0
    f = np.minimum(1.0, s / np.where(ok, g, 1.0))
    return np.where(ok[..., None, None], rhat * f[..., None, None], 0.0), ok


def n5_corr(rhat, lam, b):
    """N5: d = rhat with the y component set to 0 (cl243_core.x_only); s_d = gate_score(d); c = d * min(lam, b / s_d).
    Returns (c, s_d, ok); ok False (c = 0) where s_d = 0."""
    d = P.x_only(rhat)
    sd = W.gate_score(d)
    ok = sd > 0
    f = np.minimum(lam, b / np.where(ok, sd, 1.0))
    return np.where(ok[..., None, None], d * f[..., None, None], 0.0), sd, ok


def n6_fit(res_train, strata_train):
    """N6 fit on the training windows of one exclusion set.  res_train (n, 30, 2): their residuals; strata_train (n,):
    their P10 speed layer.  Per layer k: v_k = first right singular vector (numpy.linalg.svd, no centring) of the
    (n_k, 60) residual matrix as (30, 2), sign with sum of the x components >= 0, scaled to mean_t |v_k,t| = 1;
    m_k = median of gate_score(residual) (mm).  Returns {k: (v_k, m_k)}."""
    res_train = np.asarray(res_train, dtype=np.float64)
    strata_train = np.asarray(strata_train)
    out = {}
    for k in sorted(set(strata_train.tolist())):
        rows = res_train[strata_train == k]
        v = np.linalg.svd(rows.reshape(len(rows), 60), full_matrices=False)[2][0].reshape(30, 2)
        if v[:, 0].sum() < 0:
            v = -v
        v = v / np.linalg.norm(v, axis=-1).mean()
        out[int(k)] = (v, float(np.median(W.gate_score(rows))))
    return out


def n6_lookup(fit, strata):
    """Per-window (V (m, 30, 2), m_k (m,), has (m,)) from one fit and the windows' layers; has False (V = 0, m = 0)
    where the layer has no training window."""
    strata = np.asarray(strata)
    V = np.zeros((len(strata), 30, 2)); mk = np.zeros(len(strata)); has = np.zeros(len(strata), dtype=bool)
    for j, k in enumerate(strata.tolist()):
        if int(k) in fit:
            V[j], mk[j] = fit[int(k)]
            has[j] = True
    return V, mk, has


def n6_inner(rhat, V):
    """<rhat, v_k> as 60-vectors, per window."""
    return np.einsum('mtc,mtc->m', np.asarray(rhat, dtype=np.float64), np.asarray(V, dtype=np.float64))


def n6_corr(ip, V, mk, has, kappa):
    """N6: c = (kappa * m_k / 1000) * sign(<rhat, v_k>) * v_k.  Returns (c, |<rhat, v_k>|, ok); ok False (c = 0) where
    the inner product is 0 or the layer has no training window."""
    ip = np.asarray(ip, dtype=np.float64)
    ok = np.asarray(has, dtype=bool) & (ip != 0)
    c = (kappa * np.asarray(mk) / 1000.0 * np.sign(ip))[:, None, None] * np.asarray(V, dtype=np.float64)
    return np.where(ok[:, None, None], c, 0.0), np.abs(ip), ok


def gate_nan(score, ok):
    """Gate score with the windows that are forced not to act set to NaN (before the P6 grid is built)."""
    return np.where(np.asarray(ok, dtype=bool), np.asarray(score, dtype=np.float64), np.nan)


# ------------------------------------------------------------------------------------------------ swap scores
def dir_scores(delta, rhat):
    """Pure-direction score of every action: -1000 * mean_t (delta_a,t . rhat_t / |rhat_t|); a frame with
    |rhat_t| = 0 contributes -1000 * |delta_a,t| / 30 (the limit of cl243_core.dhat in that frame).
    delta (m, 30, 2); rhat (30, 2) -> (m,), or (A, 30, 2) -> (A, m)."""
    delta = np.asarray(delta, dtype=np.float64)
    rhat = np.asarray(rhat, dtype=np.float64)
    one = rhat.ndim == 2
    rh = rhat[None] if one else rhat
    nr = np.linalg.norm(rh, axis=-1)                                # (A, 30)
    pos = nr > 0
    unit = np.where(pos[..., None], rh / np.where(pos, nr, 1.0)[..., None], 0.0)
    proj = np.einsum('mtc,atc->amt', delta, unit)                   # (A, m, 30)
    nd = np.linalg.norm(delta, axis=-1)                             # (m, 30)
    out = -1000.0 * np.where(pos[:, None, :], proj, nd[None]).sum(axis=-1) / 30.0
    return out[0] if one else out


def prior_stack(base, lams):
    """lam * base for every (base row, lam): base (A, 30, 2) -> (A * len(lams), 30, 2), row order [A][lam]."""
    base = np.asarray(base, dtype=np.float64)
    return np.stack([lam * base[i] for i in range(len(base)) for lam in lams])


def pick_dhat(Y, s0, sw, pri, subsets=(None,), chunk=64):
    """For every prior of pri (Pn, 30, 2): cl243_core.dhat on the window's actions, then the first maximum
    (cl243_core.best_first) over the swap rows - once per entry of subsets (None = all swaps; an index array = those
    swap rows in the given order).  Returns [(score (Pn,), j (Pn,) swap index)] per subset."""
    out = [(np.empty(len(pri)), np.empty(len(pri), dtype=np.int64)) for _ in subsets]
    for c0 in range(0, len(pri), chunk):
        dh = P.dhat(Y, s0, pri[c0:c0 + chunk])
        for p_ in range(len(dh)):
            row = dh[p_][sw]
            for (sc, jj), sub in zip(out, subsets):
                if sub is None:
                    j, val = P.best_first(row)
                else:
                    j, val = P.best_first(row[sub])
                    j = int(sub[j])
                sc[c0 + p_], jj[c0 + p_] = val, j
    return out


def pick_dir(Y, s0, sw, base):
    """Pure-direction level: first maximum of dir_scores over the swap rows for every base row.
    Returns (score (A,), j (A,))."""
    sc = dir_scores(Y[sw] - Y[s0][None], base)
    j = np.argmax(sc, axis=1)
    return sc[np.arange(len(sc)), j], j.astype(np.int64)


def window_scores(Y, s0, sw, base, subset, cheap=None, donor=None, perm_base=None, lams=LAM_PLUS, n8=len(LAM8)):
    """All swap scores of one replaceable window (label-free).  Y (n_act, 30, 2): its Top-1 trajectories (float64);
    s0: S0 row; sw: swap mask; base (A, 30, 2): rhat for the A (outer fold, alpha) settings; subset: sorted swap
    indices of S_rand58; cheap: the cheap_Y copy of Y or None; donor: (Y_d, s0_d, sw_d) of the donor window or None;
    perm_base (A, 30, 2): the partner's rhat or None.  lams: the S+ grid, its first n8 values are the CL253 grid.
    Returns {arm: (score, j)} with shapes (A, len(lams)) for 'S' and 'cheap', (A, n8) for 'rand', 'donor', 'perm',
    (A,) for 'Sdir' and 'cheapdir'; j is the swap index (ledger order) within the scored menu."""
    A = len(base)
    nl = len(lams)
    pri = prior_stack(base, lams)
    full, rnd = pick_dhat(Y, s0, sw, pri, (None, subset))
    out = {'S': (full[0].reshape(A, nl), full[1].reshape(A, nl)),
           'rand': (rnd[0].reshape(A, nl)[:, :n8], rnd[1].reshape(A, nl)[:, :n8]),
           'Sdir': pick_dir(Y, s0, sw, base)}
    if cheap is not None:
        ch = pick_dhat(cheap, s0, sw, pri)[0]
        out['cheap'] = (ch[0].reshape(A, nl), ch[1].reshape(A, nl))
        out['cheapdir'] = pick_dir(cheap, s0, sw, base)
    pri8 = prior_stack(base, lams[:n8])
    if donor is not None:
        Yd, s0d, swd = donor
        d = pick_dhat(Yd, s0d, swd, pri8)[0]
        out['donor'] = (d[0].reshape(A, n8), d[1].reshape(A, n8))
    if perm_base is not None:
        pm = pick_dhat(Y, s0, sw, prior_stack(perm_base, lams[:n8]))[0]
        out['perm'] = (pm[0].reshape(A, n8), pm[1].reshape(A, n8))
    return out


def window_realized(Y, s0, sw, res5):
    """Evaluation: realized gains (mm) of every swap of the menu Y under the window's residual of each outer fold,
    res5 (5, 30, 2): cl240_core.gains(Y, s0, Y[s0] - r)[:, swaps] -> (5, n_swaps)."""
    return C.gains(Y, s0, np.stack([Y[s0] - res5[a] for a in range(len(res5))]))[:, sw]


# ------------------------------------------------------------------------------------------------ pairings (label-free)
def rand_subset(dev_index, n_swaps, m=RAND_M):
    """S_rand58: min(m, n_swaps) swap indices drawn without replacement by
    Generator(PCG64(SeedSequence([20261118, 59, dev index]))).choice, returned in ascending order."""
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([RAND_PREFIX[0], RAND_PREFIX[1], int(dev_index)])))
    return np.sort(rng.choice(int(n_swaps), size=min(int(m), int(n_swaps)), replace=False)).astype(np.int64)


def perm_partner(fold, tier, repl):
    """S_perm: replaceable windows of the same fold and the same P3 speed tier in dev order; each uses the next one
    (the last uses the first).  Returns the partner's dev index per window; -1 for non-replaceable windows and for
    lists of length 1."""
    fold = np.asarray(fold); tier = np.asarray(tier); repl = np.asarray(repl, dtype=bool)
    out = np.full(len(fold), -1, dtype=np.int64)
    groups = {}
    for k in np.flatnonzero(repl):
        groups.setdefault((int(fold[k]), int(tier[k])), []).append(int(k))
    for ks in groups.values():
        if len(ks) > 1:
            for j, k in enumerate(ks):
                out[k] = ks[(j + 1) % len(ks)]
    return out


def first_donor(tier, day, v0, window_ids, repl):
    """S_donor: cl240_core.donor_pools among the replaceable windows only (tiers: P3 speed tier; days: day index;
    ordering key 1 + |v0|, no truth); the donor is the first window of the pool.  Returns the donor's dev index per
    window; -1 for non-replaceable windows and for empty pools."""
    repl = np.asarray(repl, dtype=bool)
    r_idx = np.flatnonzero(repl)
    pools = C.donor_pools([int(tier[k]) for k in r_idx], [int(day[k]) for k in r_idx],
                          [1.0 + abs(float(v0[k])) for k in r_idx], [window_ids[k] for k in r_idx])
    out = np.full(len(repl), -1, dtype=np.int64)
    for j, k in enumerate(r_idx):
        if len(pools[j]):
            out[k] = int(r_idx[pools[j][0]])
    return out


def in_cheap_set(j, L, i0, n_occ=C.K):
    """True when swap index j (ledger order o asc, i asc) lies in the sampled row o0 = n_occ (last slot) or column i0
    (cl248_core.cheap_set)."""
    return bool(int(j) in set(W.cheap_set(int(L), n_occ, n_occ - 1, int(i0)).tolist()))


# ------------------------------------------------------------------------------------------------ selection
def _kept(cands, tol):
    umax = max(c['U'] for c in cands)
    return [c for c in cands if umax - c['U'] <= tol]


def select_step(cands, tol):
    """N1-N4 (alpha, s, tau) and N6 (alpha, kappa, tau): maximum U; within tol -> smaller step ('p'), then larger
    alpha, then P6 (lower rate, then smaller grid point)."""
    return min(_kept(cands, tol), key=lambda c: (c['p'], -c['alpha'], c['rate'], c['grid']))


def select_n5(cands, tol):
    """N5 (alpha, lam, b, tau): maximum U; within tol -> smaller b, then smaller lam, then larger alpha, then P6."""
    return min(_kept(cands, tol), key=lambda c: (c['b'], c['lam'], -c['alpha'], c['rate'], c['grid']))


def select_s(cands, tol):
    """S arms: cl253_core.select_joint3 (smaller lam, then larger alpha, then P6); the pure-direction level carries
    lam = +inf, so it sorts after lam = 10."""
    return K5.select_joint3(cands, tol)


# ------------------------------------------------------------------------------------------------ readings (section 6)
def reading_62(states):
    """states: {'K1'..'K6', 'E7'} -> section 6.1 state names ('jia' ... 'wu') or None (band missing)."""
    ks = ['K%d' % j for j in range(1, 7)]
    allk = ks + ['E7']
    missing = [k for k in allk if states[k] is None]
    lt = [k for k in ks if states[k] in ('bing', 'ding')]
    e7 = None if states['E7'] is None else states['E7'] in ('bing', 'ding')
    all_jia = None if missing and all(states[k] == 'jia' for k in allk if states[k] is not None) else \
        all(states[k] == 'jia' for k in allk)
    if all_jia:
        case = 'all_seven_jia'
    elif lt or e7:
        case = 'band_high_below_Delta'
    elif missing:
        case = 'cannot_be_determined'
    else:
        case = 'undetermined'
    return {'all_seven_jia': all_jia, 'K_with_band_high_lt_Delta': lt, 'E7_band_high_lt_Delta': e7,
            'endpoints_without_band': missing, 'case': case}


def retention(num, den):
    """Ratio of two three-system average increments: None when the denominator is 0; 'ge_0.8' is judged only when
    the denominator is > 0."""
    if num is None or den is None or den == 0:
        return {'value': None, 'ge_0.8': None}
    v = float(num) / float(den)
    return {'value': v, 'ge_0.8': bool(v >= 0.8) if den > 0 else None}
===== Material F =====
负责人 2026-12-26 00:44 的原话（对话，主线总表（二）记；引号里是他所针对的我上一轮答复）

针对“主对照换成带门的整段修正，标准写成‘同一先验设计下不换对象的修正一族’。”：同意
针对“第四节的第二次用真值。”：同意，但是要注意流程要干净，不要添加额外的科学问题
针对“MTR WOMD 的更正件签字和首读批示仍在等您”：如果检查没问题的话我就签字

另外，后面的请把后面的方向和路线等都计入主线总表里面，以防你后面忘记细节的东西。
x_10.0.0.9/stdout.txt
