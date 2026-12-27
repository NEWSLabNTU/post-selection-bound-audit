# 设计页第五版补充 02 第九版（合并定稿）：五种组合，写在一份里

Tier 3 - 机制读取是第二次用真值，读完不能再加项；少写一行读法，存好的数就变成事后说法；恢复途径：放行之前都能改，本件不批读取 [N01]。
Action: none
写于 2026-12-27 11:43，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。**接替六份：补充 02 第五版、改错页 01、改错页 02、第六版、第七版、第八版，那六份作废** [C01][C02][C03][C15][C22][C26][N01]。您签一份就够，执行方也照这一份 [N01]。同意以后不再加东西，只改错 [N01]。本件不含 DenseTNT 与 MTR 的数 [N01]。

## 一　改了什么

**第九版对第八版，改两处，都是 Codex 复核指出的，我核过属实** [C27][C28]。拟合与组合没动 [N01]：
- 辛行的正负写明。第八版写“照丁行的写法”，会读反：丁为正，是换成学生有损失；辛为正，是底加学生胜过单用 S [C27][N02]。这是我的错 [N02]。
- 性质 16、18 写明改动发生在哪一层。S 的强度、倍率、门槛本来就用全部非 a 折来选，f 折的数会影响别折的模仿目标，这是设计允许的；照第八版的写法去验，会把它误判成泄漏 [C28][N04]。

**第八版对第七版，改三处读法，加一行现成的差。照 Codex 审阅的第 7.1 节** [C23][C24][C25]。拟合、组合、学生都没动 [N01]：
- “底与 S 用同样的信息”写错了：两边共用的是同一份先验特征和训练窗，S 在评价时另外看本窗候选的输出，底不看 [C23][N02]。这是我的错 [N02]。
- 三份减两份的变化，甲、乙两行是两边都改分组，丙行是一边改；两种写法分开 [C24]。
- 丁行给出替下查询的代价，不写“替得下”：我们没有事先定过能容忍多大的损失 [C25]。
- 加一行“辛”：单用 S 减底加学生。它等于戊减丙，用存下的逐窗误差就能配对出带，不多拟合 [C25][N02]。
- 性质 19 补上恒等式丁 = 甲 − 戊、辛 = 戊 − 丙 [C25][N04]。

**第七版对第六版，改的都是读法，照 Codex 审阅第三版的意见** [C16]。拟合、组合、学生、性质 16 到 19 都没动 [N01]：
- 甲、乙两行都为正，说明查询在两个指定的起点上都还有增量；学生能不能替下查询，看丁行。它的反例我重算相同：甲、乙、丙三行一样，丁行可以是 −4、0、+2 [C17][N03]。
- 丁行报点估计和配对带，不把带的上端叫“最大损失” [C18]。
- 两份与三份权重的区间结论不同，不等于效应依赖分组 [C19]。**我多加半步：** 既然抽号相同，就把“三份减两份”的变化也直接配对出带，三行各一个数 [N02]。不多拟合，不多读；少了它，这一项敏感性读完仍答不了“分得更细，S 的增量是不是缩小” [N02]。
- 并列继承写明等号：训练误差降幅不超过 1e-6 毫米，就继承 [C20]。
- 加一条核对用的恒等式：丁 = 甲 − 戊 [C21]。

**第六版对它之前那三份：**

1. **补回一行：底减底加本窗。** 它问的是“用了便宜修正以后，再查本窗还多给什么”，就是第三项审计的原话 [N02]。第二版、第三版都有它，第三版拿它当主行 [C04][C05]；第四版改成五种组合时被我漏掉，第五版跟着漏 [N02]。这是我的错 [N02]。
2. **删掉“便宜修正够用”。** Codex 指出，底胜过单用 S，不等于查询多余；它的例子我重算相同 [C06][N02][N03]。
3. **等式核对补一个手例。** 两边同时拿错同一列，等式照样成立；Codex 与统筹都指出，对 [C06][C07][N02]。
4. **加一项敏感性：权重分三份再算一遍。** 这一项是我加的，不同意就删第五节那一条 [N01][N02]。
5. 其余是原样合并：改错页 01 的两处、改错页 02 的一行与分段 [C02][C03][N01]。

## 二　五种组合

位移用各臂**实际执行**的，没出手就是零；记号沿第五版设计 [C08]。

| 组合 | 里面有什么 [N02] |
|---|---|
| 底 | 带门整段修正（纵、横两轴）、N6 |
| 底加本窗 | 再加 S 的位移 |
| 底加借来 | 再加 S_donor 的位移，用它自己调好的参数 |
| 底加学生 | 再加学生的位移 |
| 合用 | 底、学生、S 的位移都进来 |

- **每一路两份权重：** 最低三个速度层一份，其余七层一份。速度层用 S 与 N6 现用的分层，按外折各自的切点 [N02]。
- 每颗、每个外折 a，在另外四折的可替换窗上重学权重，目标是平均误差最小，两个速度组按窗数合在一起算；权重不小于零 [N02]。
- **继承：** 底先学，有并列时取离全零最近的。底加本窗、底加借来、底加学生从底的权重出发，新的一路从零起；合用从“底加学生”出发，S 从零起。训练误差降幅不超过 1e-6 毫米，逐项继承，新的一路记零；降幅更大，取最优，并列时取离出发点最近的 [N02]。1e-6 沿原程序选参的并列容差，是数值容差，不是“差不多一样”的界线 [C09][N02]。
- 训练行的特征不许见过 a 折：f 折的窗由排除 a 与 f 的模型预测，沿原程序 [C10][C11]。
- S 与主对照的岭强度、倍率、门槛，沿原程序用全部非 a 折选。所以只声称 a 折干净，不声称训练行逐层干净 [N02]。
- 在 a 折上逐窗存五份误差，连同 CG(F0)、单用 S 的误差。带：权重固定，沿第五版设计的场景配对重抽 [N02]。

## 三　学生

- 输入：F0、S 的 60 维先验、速度层。目标：S 实际执行的位移，没出手记零 [N02]。
- 用随机特征岭回归，纯 numpy，平方损失。输入先按训练子折标准化；带宽取训练窗两两距离的中位数乘 0.5、1、2；岭系数沿原网格；按训练折内的平方误差选。特征数、种子、分布在看任何评价结果之前写死 [N02]。
- 给 f 折准备的学生，不拿 a 与 f 的窗训练；到 a 折才用另外四折重训 [N02]。每颗 25 组小回归 [N04]。
- 训练学生用过候选，也间接用过训练标签。论文写“训练时查候选作示范，预测时不再查” [N02]。
- **先过造的数：** “替换只是先验换个说法”的世界里，学生要能把好处拿回来。过不了，凡是用到学生的行都不读；恢复到什么程度算过，登记时先写死 [N02]。
- 先报它模仿得多像：折外平方误差比“一律猜零”降了百分之几，不用真值；再看误差 [N02]。

## 四　怎么读（写在结果之前，逐格读，可替换窗）

表里都是误差相减，正数表示后者更准。每行都报点值和配对带 [N02]。

| # | 问什么 | 看哪个差 | 可以写的 [N02] |
|---|---|---|---|
| 甲 | **用了便宜修正以后，再查本窗还多给什么** | 底，减去，底加本窗 | 带在零以上：在这套按速度配好的修正之上，加入本窗替换并重学权重，还能再降 x 毫米 |
| 乙 | **有了不查候选的学生，再查本窗还值不值** | 底加学生，减去，合用 | 带在零以上：在这个学生之上，加入本窗替换并重学权重，还能再降 x 毫米 |
| 丙 | **按速度配好的便宜修正，赶不赶得上单用的 S** | 底，减去，单用 S | 带在零以上：单用 S 胜过这套修正，不只是胜过单条固定修正。零以下：这套修正胜过单用 S；**只说这一句，不说查询多余** |
| 丁 | **用学生替下查询，赔不赔** | 底加学生，减去，底加本窗 | 点估计 y 毫米，95% 配对带两端都报。零以上：替下查询有损失；零以下：替下以后反而更准；含零：没有分出，不写“追平” |
| 戊 | 学生本身有没有用 | 底，减去，底加学生 | 带在零以上才写学生改善了这个底 |
| 己 | 必须是本窗的菜单吗 | 底加借来，减去，底加本窗 | 带在零以上：好于借来的。含零不等于一样 |
| 辛 | 学生这条路径能不能换掉单用的 S | 单用 S，减去，底加学生 | 点值与带的两端都报。带在零以上：底加学生比单用 S 准；零以下：单用 S 更准；含零写“没有分出”。正负的含义与丁行不同 [C27] |
| 庚 | 合用是不是更强的策略 | CG(F0) 减去合用；单用 S 减去合用 | 两条带都在零以上才写。合用事先指定，不看完再挑 |

- **哪一行含零，都写“没有分出”，** 照报点值和带的上下端。原因可能是：便宜修正已把好处拿回来；候选里有新东西，但对平均误差没有用；窗数不够；不同的窗一赚一赔抵掉；拟合有误差。分不开，所以不写“查询多余”“学生等效”或“信息无用” [N02]。零以下照报 [N02]。
- **甲、乙两行合起来读：** 都为正，查询在这两个起点上都有增量，不说明非查不可，也不说明学生替不下查询，那要看丁行 [C17][N02]。甲行为正、乙行含零，学生之后没有再分出；甲行含零、乙行为正，照报，写明限于“已有这个学生” [N02]。
- 底加本窗换成底加学生，赔的是丁行；从合用里拿掉查询，赔的是乙行。两句不混 [C18][N02]。
- 甲、乙、丙三行各答各的，方向可以相反，不互相替代 [C06][N02]。
- 甲、乙两行为正，也限于“这套底、这个学生”；不写“替换带来先验没有的信息” [N02]。
- 带是把权重固定后重抽的，没有算进重新训练和事后选分组的波动 [N02]。
- 底多学了几份权重，论文里写明；它与 S 用同一份先验特征、同样的训练窗；S 在评价时另外看本窗候选的输出，它不看 [C23][N02]。
- 底若比 CG(F0) 差，照报；这时相对底的好处不单独写，同时给出“底加本窗”与 CG(F0) 的直接配对差 [N02]。
- 低三层的分组是看过结果才提的，各格都写明“读后的机制分析” [N02]。
- 五行机制表不动；第五版设计第 2 项原来那一行照报，旁边写明是整段相加 [C08][N02]。

## 五　分段描述与一项敏感性

- **分段：** 甲、乙、丙三行另按 v0–v2、v3–v6、v7–v9 报窗数、每窗均值和带。只作描述，不配读法 [N02]。
- **敏感性：** 每一路改成三份权重，分界同上，再报甲、乙、丙三行的点值和带 [N02]。学生不重训，只重学权重 [N02]。主读法以两份为准 [N02]。另报“三份减两份”的变化，同一抽号直接配对出带 [N02]。变化的带在零以下，甲、乙两行写“两边都分得更细以后，S 的增量变小”，不把原因说成对手变强；丙行里单用 S 没有动，才写“对手分得更细以后，S 的优势变小” [C24]；两套各自的带一个含零一个不含，写“区间结论不同” [C19][N02]。
  - 为什么要：Codex 这一轮算出，AutoBot 上对手分得越细，S 越吃亏：全体一条时领先 0.689，分两段落后 0.693，十层各选落后 3.276 毫米 [C12][C13][N03]。读完就不能再补，审稿人一定会问“再分细一点呢” [N02]。
  - 会差多少：造数里，照 AutoBot 的样子，三份比两份多降 0.1 到 0.6 毫米；本来没有可多降的世界，反而少降 0.05 到 0.14 [N03]。所以差别不大，两份作主、三份作旁证就够 [N02]。

## 六　它值不值

- **服务的论文句子：** 第三项审计。实际改变输入对象，在直接修正之外还多给什么 [N02]。
- **哪种结果会改论文：** 甲、乙两行为正，多一条正面结论；甲行含零，报点估计和带；丁行给出用学生替下查询要赔多少 [C25]；丙行决定“S 胜过修正”这句话的对手能放到多强 [N02]。
- **花费：** 不多读真值，不占卡；拟合比第五版多一套权重，没有多学生 [N02]。时间没有实测 [N05]。
- **不做会丢什么：** 事后补，要第三次用真值 [N02]。

## 七　四条性质

| # | 性质 | 它护的是什么 | 该失败的例子 |
|---|---|---|---|
| 16 | 改动 a 折的真值，外折 a 的训练特征、学生与权重一个字节也不变。另外，先固定教师 S 的动作与参数、别折的模仿目标，再改 f 折自己的模仿目标，给 f 折的学生预测也不变 [C28][N04] | 没有真值泄漏；学生没有在自己的窗上训练过 | 训练行改用别的外折的最终预测；学生用全部四折训练再回头预测 f 折 [N04] |
| 17 | 固定权重的手例，结果与手算一致；学生与本窗完全相同时，合用的权重等于“底加学生”，S 为零 [N04] | 位移、符号、起点都没有拿错 | 一维残差 3，三路位移 2、1、1，权重都是 1：加入本窗的改善是 −1；N6 符号取反会变成 +1 [C14][N04] |
| 18 | 先固定可替换名单与先验特征，再在评价折里抹掉全部替换输出、S 的动作号与出手位，“底加学生”的预测一个字节也不变 [N04] | 学生没有偷看候选 | 学生用 S 的出手位决定自己记不记零 [N04] |
| 19 | 丙行直接由“底”与“单用 S”两列取数，手例核数值和符号；再核逐窗等式：丙行 = 戊行 + 乙行 −（单用 S 减合用），丁行 = 甲行 − 戊行，辛行 = 戊行 − 丙行 [N04] | 底没有错拿成 CG(F0) | 手例误差：底 9、单用 S 10、底加学生 8、合用 7、CG 11，丙行该得 −1。两边同时把底换成 CG，等式仍成立而丙行变成 +1，这一条必须拒 [N03][N04] |

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 本件是它的补充，仍是现行版 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md 仍然有效，与本件并用 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_OWN_MENU_INFORMATION.md 早已作废 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r2_ADD_SWAP_WITH_WEIGHT.md 早已作废，只作出处 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r3_SWAP_WEIGHT_AND_STUDENT.md 早已作废，只作出处 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r4_FIVE_FITS.md 早已作废 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md 由本件接替 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md 由本件接替 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.md 由本件接替 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r6_MERGED_FINAL.md 由本件接替 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r7_MERGED_FINAL.md 由本件接替 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r8_MERGED_FINAL.md 由本件接替 [N01]

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md | e90bf999a9de1a74882c9bdebe1b6aa0ebb699685c1b512a9101d991a729089e
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.md | 9aed0eab34f54019c21e11ff580967d7a3188144cbbe8fe274513b27a267fd6a
C04 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r2_ADD_SWAP_WITH_WEIGHT.md | 26 | contains "底减底加本窗"
C05 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r3_SWAP_WEIGHT_AND_STUDENT.md | 46 | contains "底减底加本窗"
C06 | line | T5\cl_mainline_private_20261226\speed_response_20261227\SPEED_POLICY_REVIEW_20261227.md | 60 | contains "删去“便宜修正够用”的泛化"
C07 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\REVIEW_BASE_S_20261227.md | ae4b125f489530de041905503e0e90ade23b84ead3719cb66eb9e37c3f2471c9
C08 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C09 | line | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 112 | contains "并列容差为"
C10 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 196 | contains "ph = np.empty((len(tr), 30, 2))"
C11 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 201 | contains "pred(Z.model_key(a, b), alpha, tr[mb])"
C12 | line | T5\cl_mainline_private_20261226\speed_response_20261227\SPEED_POLICY_REVIEW_20261227.md | 30 | contains "+0.689"
C13 | line | T5\cl_mainline_private_20261226\speed_response_20261227\SPEED_POLICY_REVIEW_20261227.md | 33 | contains "−3.276"
C14 | line | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 78 | contains "observed -2 expected -2"
C15 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r6_MERGED_FINAL.md | 7f35a79d8884a232ca1487323528b6bec21e67bab3f2084e5cdc51f3de1664a3
C16 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md | 25dd9892d50df094b02269286ab532373cebf9e728d99fd8a0f0e0e9acc21658
C17 | sha | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\records\examples.txt | 4bcd6244fb8dfa3b5b125a07a423d4b93995d020f0d2a600f5bcbea6b465112a
C18 | line | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md | 84 | contains "不是绝对最坏损失"
C19 | line | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md | 86 | contains "不据此认定效应随分组改变"
C20 | line | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md | 120 | contains "并列继承写回"
C21 | line | T5\cl_mainline_private_20261226\mtr_sci_review_1227_01\MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md | 88 | contains "丁 = 甲 − 戊"
C22 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r7_MERGED_FINAL.md | f1304e9730b733fd2f348b4e41981b3b370d28d4b88dec9fac3e9433558a4cec
C23 | line | T5\cl_mainline_private_20261226\dg_review_1227_a1\DIRECTION_AND_MENU_REVIEW_20261227.md | 211 | contains "S 在评价时另外访问本窗候选输出"
C24 | line | T5\cl_mainline_private_20261226\dg_review_1227_a1\DIRECTION_AND_MENU_REVIEW_20261227.md | 212 | contains "行 80 的甲乙是两边都改成三份权重后再作差"
C25 | line | T5\cl_mainline_private_20261226\dg_review_1227_a1\DIRECTION_AND_MENU_REVIEW_20261227.md | 213 | contains "替掉单用 S 要另有相应的直接差"
C26 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r8_MERGED_FINAL.md | 3383d392790f93f9e19f37b171481d7ec0b84e7505d0ff9070ba870f0c9702d2
C27 | line | T5\cl_mainline_private_20261226\dg_revisit_1227_a1\MENU_SCALE_REVIEW_20261227.md | 67 | contains "照丁行的写法"
C28 | line | T5\cl_mainline_private_20261226\dg_revisit_1227_a1\MENU_SCALE_REVIEW_20261227.md | 69 | contains "先固定在非 a 窗确定的教师"
N01 | nocode | 本件的定级、收件、接替关系
N02 | nocode | 要量的项、读法与我的科学判断
N03 | nocode | 本轮 Claude Science 的复算与造数：run_p2hpm9t21q1fgvwd7fa44e0ahg、run_de4qa0fga9byt4xgdf00zesj2f、run_ydcd93teqwfgmfy75etkw9ksxy、run_wvnpnc10t1hht07bbwwbfkv42s、run_ac2v09ea2h634dnc2zeakkmqse；造数的场面由汇总配成，不是真实窗
N04 | nocode | 交给执行方的四条性质与拟合组数
N05 | nocode | 没有核到的事
```
