# 课题逻辑一页：问题、假设、设计、证据、结论

Tier 1 - 若这条逻辑链有误，面谈汇报和后两个模型的读法会跟着错。可从所列原件重写。
Action: none

2026 年 12 月 22 日，台北。Claude 对话写给负责人，供 12 月 23 日与施教授面谈前自用。本件是第 2 版，替换同目录的 RESEARCH_LOGIC_ONEPAGE_20261222.md：改了第 4 节“不能说的”一段和第 6 节的两条，其余不变。改的原因是第 1 版只引了六路指标的负值，漏了同一来源里终点误差的正值。只整理已有裁定和已读结果，没有新读数，没有连服务器。含 DenseTNT 内部数值，同级保护。改善为正，单位 mm。〔[N01]〕

## 1　课题是什么

负责人定的核心命题：预测器固定、输入对象的数目固定时，看过真实未来再挑对象能把误差降下多少，这个事后上界在多大程度上代表决策时真正用得上的选择机会。〔[C01]〕

为什么值得问。已有工作拿这种事后收益说明“挑对输入对象有潜力”。文献核查读了 13 篇轨迹预测论文，其中 4 篇报告了正的事后收益，该行是竖线分隔的表格行，两个数由我另用脚本核对。各领域合计 12 篇报告正收益的论文里，没有一篇对“从许多候选里取最大”做数值校正。如果上界主要来自“用未来去挑”，照着它去造选择器就是把方向看错了。〔[C02][C03]〕

## 2　三个问题，各自的假设、检验和现状

工作主线是 12 月 7 日负责人同意的一句话：事后挑输入得到的空间，主要来自用已实现的未来去挑；决策时拿得到的那部分，大体能被同样信息下对输出的一次修正取得。下表把它拆成三个可以各自被推翻的假设。〔[N02]〕

|问题|假设|用什么检验|什么观测会改变写法|已读四格的现状|
|---|---|---|---|---|
|一、事后上界有多少是这一幕的真实未来所特有的|上界不小，但把本窗误差换成别的窗的误差再挑一次，仍留下大半|供体安慰剂比。另有删除效应符号的投影与符号分析，登记站点|新格的供体比明显离开已见范围|上界占原生误差 7.3% 到 20.2%，供体比 .732 到 .791，四格同向。AutoBot WOMD 登记站点 L 为 0.893，达到 0.80 线〔[C04][C18][C05][C19][C06][C07]〕|
|二、决策时不换对象，对输出做一次修正能拿到多少|同一先验下的一次修正优于校准|W4，即 N6 相对校准，主终点|任一新格 W4 的带跨零|四格下端都高于零。点值相差很大：0.588、15.406、12.100、2.530〔[C08][C20][C21][C22][C12]〕|
|三、真去换对象，比这一次修正还多多少|增量小，低于原生误差的 1%|W2，即 S 相对 N6，关键次要终点。两臂同先验、同折|任一新格 W2 的上端达到本格参照|三个 WOMD 模型一正、一未定、一负，上端都低于各自参照。nuPlan 留出为正，点值 3.794 高于参照 3.185，带跨参照〔[C09][C23][C24][C25][C10][C26][C13]〕|

第三问的另一条证据：第一轮学出来的选择器在 AutoBot nuPlan 留出上，四个终点的三系统均值为 −0.271、−0.236、−0.095、−0.134，零在带内。〔[C11]〕

## 3　实验设计的共同部分

- 5 个模型、2 个数据集、共 8 格，每个模型 3 颗种子。AutoBot、Wayformer、MTR 两个数据集都做，DenseTNT 与 NDPNet 只做 WOMD。〔[C14][N03]〕
- 每个模型内部，各臂共用同一份特征、同一份预测残差、同一套折分。所以 W2 比的是“把同一个先验用来换对象”和“把它直接加到输出上”。
- 终点和读法在读真值之前登记，每颗种子的评估真值只读一次。
- 对照有四类：供体安慰剂、等搜索次数的噪声扰动、次序对照、植入信号的正控。

## 4　现在能下的结论

已读 4 格，涉及 3 个模型。

1. 事后上界不小，但大半不依赖这一幕的真实未来。它本身不能当作选择有价值的证据。
2. 不换对象，同样信息下的一次修正在四格都有正收益。它是任何选择方法都应当先比过的基线。
3. 换对象相对这一次修正的增量没有稳定方向。Wayformer 为正，AutoBot 在 WOMD 未定、在 nuPlan 留出为正，DenseTNT 为负。

不能说的：五个模型的普遍规律；直接修正总是更好；上界是假的；六路类指标也如此。

换指标的描述性读数已有三格，都没有合并带。首选轨迹的三秒终点误差上，点值与主结果同号：AutoBot nuPlan 留出的 W4、W2 为 +3.127、+10.616〔[C27]〕，AutoBot WOMD 的终点 W4、W2 合并点为 37.069、6.818〔[C28]〕，Wayformer WOMD 从原生到 S 的首选终点误差由 792.063 降到 787.739〔[C29]〕。六路最优和概率加权的指标不随之改善：留出上 W4 为 −2.071 和 −1.280〔[C15][C27]〕，Wayformer 的 minADE6 由 114.138 升到 114.488〔[C30]〕。所以主结论限于首选轨迹，不限于平均位移这一个指标。

论文的两条贡献按 12 月 7 日的裁定：一是诊断，用安慰剂未来校准事后上界，加上 D ≤ g 这条界；二是把一次修正立为同信息基线。〔[N02]〕

## 5　剩下两个模型回答什么

MTR 和 NDPNet 不带来新问题，只回答上表三行在第四、第五个模型上是否重复。结果怎样落到论文句子上，现在就写定。

|读数|若如此，论文写|若不然，论文写|
|---|---|---|
|供体比|仍在已见范围：五个模型上事后上界大半不特定于真实未来|按模型报告，主句只覆盖支持它的格|
|W4|下端高于零：一次修正在五个模型上都是有效基线|方向句只限已支持的格，反例单列〔[C16]〕|
|W2|上端低于本格参照：已测 WOMD 模型的额外增量都低于 1%|撤下“都低于”的全称句，按模型报告〔[C13]〕|
|W2 的符号|现在是一正、一未定、一负。再来两个，决定正文写“方向随模型而变”还是“个别模型例外”|同左|

所以这两套检查点的用处是确定的：它们决定摘要里能不能写“五个模型”。首读前要做的只有一件，把上表用到的字段在同一次读取里导出齐。

## 6　要如实告诉施教授的弱点

- DenseTNT 的原生误差约 502.8，另两个模型是 270.2 和 378.9〔[C17]〕。三颗都过了可用性门〔[C31]〕，但按原生误差看它是三个模型里最弱的。负的 W2 出在这一格，所以“方向随架构而变”和“方向随预测器拟合得好坏而变”现在分不开。它与公开成绩的比对没有查到，正控是按单次例外接受的。
- nuPlan 留出目前只有 AutoBot 一格。
- 主结果登记在首选轨迹的三秒平均误差上。终点误差只有描述性点值，六路类指标不随之改善。
- MTR 的 nuPlan 两颗种子还在训练。

## 7　面谈时的顺序建议

1. 一句话课题，加第 1 节的理由。
2. 第 2 节的三问表。第三问那一行要明说是“换对象对一次修正，谁更好”的直接对比，12 月 7 日组会上这一行没有被认出来。〔[N02]〕
3. 第 4 节三条结论和两条贡献。
4. 第 6 节的弱点，以及剩下两个模型何时读完。
5. 请他定的事：投稿目标与时间，五个模型读完之前是否先动笔，署名。

```claims
C01 | line | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | 47 | contains "在固定输入对象预算下，轨迹预测的事后最优对象选择上界"
C02 | line | T5\cl473_lit_oracle_headroom_usage\REPORT_CL473.md | 15 | contains "Motion"
C03 | line | T5\cl473_lit_oracle_headroom_usage\REPORT_CL473.md | 78 | contains "Zero of the 12 positive input-selection papers correct the gain numerically"
C04 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 75 | contains "7.3%"
C18 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 75 | contains "20.2%"
C05 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 76 | contains ".732"
C19 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 76 | contains ".791"
C06 | line | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 95 | contains "0.8929839434706445"
C07 | line | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 1308 | contains "L>=0.80"
C08 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "0.588 [0.203, 0.962]"
C20 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "15.406 [13.006, 17.788]"
C21 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "12.100 [10.467, 13.758]"
C22 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 36 | contains "2.530 [0.396, 4.664]"
C09 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "1.445 [0.828, 2.086]"
C23 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "1.209 [−0.574, 3.071]"
C24 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "−3.739 [−5.182, −2.301]"
C25 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 37 | contains "3.794 [1.981, 5.608]"
C10 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 34 | contains "3.185"
C26 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 34 | contains "5.028"
C11 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 38 | contains "−0.271、−0.236、−0.095、−0.134，零在两条带内"
C12 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09
C13 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 17 | contains "任一上端 ≥ Δ 即撤下全称句"
C14 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 22 | contains "5 模型、8 格中"
C15 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 64 | contains "minADE@6 为 −2.071"
C16 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 16 | contains "任一新格 W4 带跨零，方向句限于已支持的格"
C17 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 90 | contains "它的原生误差约 502.8，另两个模型是 270.2 和 378.9"
C27 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 47 | contains "W4 为 −2.071 / −1.280 / +3.127，W2 为 +2.642 / −0.894 / +10.616"
C28 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 208 | contains "AutoBot WOMD 的终点 W4、W2 合并点为 37.069、6.818"
C29 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 47 | contains "首选 FDE 从 792.063 降到 787.739"
C30 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 47 | contains "minADE6 从 114.138 增至 114.488"
C31 | line | T5\cl_mainline_dense_role_20261222\SUMX_READ.md | 68 | contains "passed"
N01 | nocode | 日期与用途是本对话的说明，面谈时间出自负责人 12 月 22 日的话
N02 | nocode | 出自写作备忘 8.21 与记忆文件里负责人 12 月 7 日的原话和组会记录，本机没有另存原件
N03 | nocode | 各模型做哪些数据集按总表（五）第 2 节的八格表转述
```
