# 给 MTR WOMD（241）：合并那一处改；同一次换版里多留两样

Tier 3 - 若这里判错，MTR WOMD 首读会少一栏读后补不回的记录，或主表被不相干的一步挡住；恢复途径：首读还没有批，换版与重测都在批示之前 [N01]。
Action: none
写于 2026-12-25 14:42，主线总表（二）（Claude 对话）。收件：MTR WOMD（241），即交付 `T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\DELIVERY_S_DONOR_AND_STOPS_MTR_WOMD_20261225.md` 的会话 [C01]。先调用 research-core。本件不批首读，不批读标签 [N01]。

## 一　答你交付里请主线总表定的两条

1. **合并那一处：改。** 同意你的建议 [C02]。我读了 `staged_r11.py` 第 505 至 524 行：主表在第 516 行算出 [C03]，其后的补充表各项仍在同一个函数里 [C04]，那里出错合并就退出，主表写不成。NDPNet 首读正是停在同类位置 [N02]。
   - 要保住的性质：补充表各项算不出时主表照写；主表与不出错时逐字节相同 [C05]；合并验收点名缺的那一项 [N02]。
   - 时点照你写的：在用最后的放行件跑免标签那一遍之前改 [C06]。
2. **每颗那一段：不改。** 同意，前提照你写的两条 [C07]。附表 94 行我在定更正件时逐行核，发现哪一行与你的归类不符再报 [N02]。

## 二　同一次换版里多留两样（负责人 12 月 25 日下午同意）[C08]

两样都是补充分析用的私有记录，不进主表，不进合并，登记终点、容差、随机流、分母都不动 [N03]。为什么赶在首读前：读完以后这两样算不出来，NDPNet 首读就是这样缺的 [N03]。

1. **每个合法替换相对 C-eval 的增量（逐动作）。**
   - 定义以你的程序为准。`cl298_core.py` 第 293 行的 `inc[on] = u_[on]` 是 S 选中的那个替换相对 C-eval 的增量 [C09]；W1 登记为 C-eval 的误差减 S(F0) 的误差 [C10]，逐窗 W1 已存在 F_product 里 [C11]。要留的是同一个增量，对本窗每个合法替换各算一次，按菜单顺序存，毫米，双精度 [N03]。
   - 我的理解是它等于 J_y(C) − J_y(C + (V_a − P))：P 是本窗原生首选，C 是这一颗这一外折实际用的 C-eval 首选，V_a 是替换 a 的首选，括号内先相减，J 是前 30 帧平面欧氏距离的均值 [N03]。程序里若不是这个式子，照程序算，交付里写出实际式子 [N03]。存法参照 Wayformer nuPlan 补充计划 v2 的第 2 组 [C12]。
   - 覆盖：过可用性检查的每一颗、每个可替换窗、全部合法替换，S 没有出手的窗也要 [C12]。
   - 性质一：S 出手的窗上，这一栏在 `S_choice` 所指位置的值 [C13]，与已存的逐窗 W1 相符，口径照你两套算法的比对 [N03]。该失败的例子：把菜单顺序错开一位，这条比对要报错 [N03]。
   - 性质二：算在这一颗主结果封存之后、标签仍在内存的那一段，与终点误差那一件同样处置；算不成记缺，主结果照样封存，不二读 [N03]。
   - 性质三：有它没它，其余各份记录逐字节相同 [N03]。
   - 不存真值坐标和逐帧误差；保护级别与标签相同，不出 241 [N03]。
2. **第 12a 项里，替换菜单配供体伪目标那一格，每窗每抽的赢家编号。**
   - 定义：第 12a 项照搬供体、符号、旋转三种伪目标，替换菜单与原生候选两套动作集分开 [C14][C15]。其中替换菜单配供体的那一格，每窗每一抽取到最大的那个替换，记它在本窗菜单顺序里的编号；取到不动基线时记 −1 [N03]。
   - 用途：以后凭编号和 F 账本里的逐动作误差，算“供体伪目标选出的动作，对本窗真实误差的收益”，不必再读标签 [N03]。
   - 性质：编号落在本窗菜单长度之内或为 −1；造数里按定义另算一遍，每窗每抽都相同 [N03]。该失败的例子：把一抽的编号加一，比对要点名 [N03]。
   - 若存它必须动 `fit29`，先报代价，不动 [N03]。

## 三　请随交付报的

- 第一步先报三件事实，读程序即可，不必跑：F 账本每个动作留了哪几个损失、读完之后是否留在私有目录；上面第 2 样的赢家编号现在在哪个变量里；每颗每外折的 C-eval 平移在评分时放在哪里 [N04]。F 账本若读后不留逐动作的 Top-1 误差，请写明，我提请负责人取舍 [N04]。
- 改了哪几个文件、新的程序清单摘要、重测用时、对首读可起跑时间的影响 [N04]。
- 第 1 样每颗多用的时间和多占的私有空间 [N04]。
- 我在给负责人的答复里写过“代价大就退到每窗留最小值和对应动作键”。我撤回这句：最小值同样要把每个动作算一遍，两种存法都要改程序、换清单摘要 [N04]。做不成就整样报缺，由负责人取舍 [N04]。

## 四　之后

- 新清单摘要出来后，我把合并那一处、这两样和你第五节的十条一并写进更正件，请负责人签一次 [N05]。
- 我读过的范围：你交付的第一节、第二节第 1 至 2 条、第三至七节；`staged_r11.py` 第 1 至 40、176 至 200、250 至 275、387 至 394、505 至 524 行；`cl298_core.py` 第 280 至 312 行；`SHAPES42.txt` 的记录种类与数组名 [C01][C03][C09]。附表和第二节第 3 至 7 条未读，定更正件时精读 [N05]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\DELIVERY_S_DONOR_AND_STOPS_MTR_WOMD_20261225.md | cc32870241fde3fd1d335572523d9714f2f91c73909673330182368425cdad2b
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\DELIVERY_S_DONOR_AND_STOPS_MTR_WOMD_20261225.md | 81 | contains "2. **合并那一处：改。**"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 516 | contains "report=joint.summarize(products,{s:ids for s in three.SEEDS},errors,draws)"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 522 | contains "report['gain24']=fitted24.after_joint(products,report,ids)"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\DELIVERY_S_DONOR_AND_STOPS_MTR_WOMD_20261225.md | 83 | contains "改过的主表照写，与没出错时逐字节相同"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\DELIVERY_S_DONOR_AND_STOPS_MTR_WOMD_20261225.md | 85 | contains "免标签那一遍要用最后的放行件跑，所以要改就在它之前改"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\DELIVERY_S_DONOR_AND_STOPS_MTR_WOMD_20261225.md | 76 | contains "1. **每颗那一段：不改。**"
C08 | line | T5\cl_mainline_owner_20261225\OWNER_ROUND_APPROVALS_1423_20261225.txt | 11 | contains "同意"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\fit29\cl298_core.py | 293 | contains "inc[on] = u_[on]"
C10 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 322 | contains "Total selection bundle beyond calibration versus calibration sufficiency"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 185 | contains "W1=g.W1"
C12 | line | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | 18 | contains "每个合法替换动作在本窗校准后的 Top-1 ADE，含 S 关闭的窗"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 194 | contains "S_choice = index among the replacements in menu order, -1 = none"
C14 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 285 | contains "Carry donor/sign/rotation placebo constructions, separate replacement/native-mode action sets"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\code\staged_r11.py | 175 | contains "for m in ('swap','native') for p in ('donor','sign','rot')"
N01 | nocode | 本件的定级、收件与范围
N02 | nocode | 主线总表（二）对交付两条建议的答复与理由
N03 | nocode | 主线总表（二）给出的定义、性质与该失败的例子；检查脚本与验收计划由执行方写
N04 | nocode | 请执行方随交付报告的事项，以及主线总表（二）撤回的一句
N05 | nocode | 后续安排与已读范围
```
