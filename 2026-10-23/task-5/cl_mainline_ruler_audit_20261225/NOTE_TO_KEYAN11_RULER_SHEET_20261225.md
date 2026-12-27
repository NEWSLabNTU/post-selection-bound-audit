# 给统筹转科研（11）：尺子表（已读各格各量到底怎么量的），不读标签

Tier 1 - 若这里判错，多填或错填几张定义表和几组条件均值，可在已存记录上重做；不碰标签，不改任何正式数 [N01]。
Action: none
写于 2026-12-25 15:04，主线总表（二）（Claude 对话）。收件：统筹，转科研（11），即交付 `T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md` 的会话 [C01]。先调用 research-core。排期归统筹；我建议排在 NDPNet 主表补导出之后、做深第一批之前 [N01]。

## 一　为什么做

- 负责人要求回头复查已正式出数的结果：并排比较的数是不是同一把尺子量的，再看读法怎么改 [C02]。
- 我对照总表（五）[C03] 查到一处：第 4 节把各模型的事后上界占原生误差并排 [C04]，它们是全部窗的均值，而有对象可换的窗各模型占比不同 [C05]。合同 R3 要求全部窗与可替换窗两种均值分开报 [C06]，论文句子要写明用的是哪一种 [C07]。AutoBot、Wayformer 两格怎么定的，我没有查到 [N02]。
- 代码层面的事实我核不了，要你按代码填 [N02]。

## 二　填什么

对象五格：AutoBot WOMD、Wayformer WOMD、DenseTNT、NDPNet、AutoBot nuPlan 留出。前四格填表并取数；AutoBot nuPlan 留出只填定义，不取数，不开留出的私有记录 [N03]。

**表一　定义。** 每格每个进总表的量一行：B、W4、W2、W1、十一条臂各一行、事后上界、供体比、照搬比例 T、S 出手窗内的均值、S 出手率、N6 出手率、参照 Δ。每行九栏，出处写到文件和行 [N03]：
1. 起点：相对谁量（原生、哪一种校准）。
2. 动作集：菜单怎么来；含不含不动、删除；每窗动作数的中位与最大。
3. 均值的窗范围与分母。
4. 不可替换窗上这个量取什么值：零、基线、不计。
5. 权重：场景等权、日等权或别的。
6. 特征视图，以及这条臂自己调了什么。
7. 出手的门槛怎么定，出手率的分母是什么。
8. 颗怎么合并，几颗通过。
9. 带的水平与重抽单位。

**表二　三组数，从已存记录取。**
1. 每条臂在不可替换窗上，相对校准的增量不为零的窗数 [N04]。合同 R3 写 S 在这类窗上增量为零 [C08]，其余各臂写的是 with ineligible baseline [C09]，我读作不动，请按代码核 [N04]。
2. 主表各行、十一条臂、事后上界：全部窗均值与可替换窗条件均值并列 [N04]。
3. S、N6 的出手率用三种分母各报一次：全部窗、可替换窗、决策分数有限的窗 [N04]。

- 该失败的例子：把一个不可替换窗的某臂增量人为改成非零，第 1 组须报出 1；把分母从可替换窗换成全部窗，第 3 组的两个数须不同 [N04]。
- 查不到的栏写“未查到”并写找过哪里，不猜 [N04]。

## 三　约束与交回

- 不读真值、标签、标注；私有记录在受限目录内读，向外只出汇总；DenseTNT 的数值照旧只交主线总表（二），不进台账 [N05]。
- 已签的登记、已出的正式数都不动；表二是并列的补充读法，标“事后描述” [N05]。
- 经统筹转我；哪些并排比较要改读法，归我判 [N05]。

```claims
C01 | sha | T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md | 6ca23974fd16c318d0469b1db24627548414f1c1eb244e3a75afc596713565ae
C02 | line | T5\cl_mainline_owner_20261225\OWNER_RULER_AUDIT_1457_20261225.txt | 3 | contains "先回去复查和检查看看是否也犯了这个错误"
C03 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09
C04 | line | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 75 | contains "占原生误差"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 25 | contains "3,247 replacement-eligible"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 55 | contains "report all-final and eligible-conditional means separately"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 125 | contains "final/eligible population"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 46 | contains "abstain/ineligible returns C-eval with increment zero"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 47 | contains "with ineligible baseline"
N01 | nocode | 本件的定级、收件与排期建议
N02 | nocode | 主线总表（二）已查到与未查到的范围
N03 | nocode | 表一的对象、行与栏
N04 | nocode | 表二的三组数、该失败的例子与缺项写法
N05 | nocode | 约束与交回
```
