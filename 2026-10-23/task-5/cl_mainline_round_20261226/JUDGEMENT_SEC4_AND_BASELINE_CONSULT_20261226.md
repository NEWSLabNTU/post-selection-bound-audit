# 判断：做强第二批四格的把关；基线角色咨询的逐条判断；统筹三问

Tier 1 - 若这里判错，主对照的改法和下一批安排会跟着错；本件不动任何正式数，可改 [N01]。
Action: none
写于 2026-12-26 00:39，主线总表（二）（Claude 对话）。先调用 research-core 与 Claude Science。本件不含 DenseTNT 的数；它们在受限文件里，我已读，只报负责人 [N01]。

## 一　科研（11）第四节交付的把关

| 条目 | 出处 | 结果 |
|---|---|---|
| 交付文件与门检 [N02] | 交付件 [C01] | 摘要与统筹转来的相同；它自己的门检末行是 PASS |
| 第 1 项与总表（六）是否对得上 [N02] | 复算 run_dvp3g87bhkvwjxk6vmyds8hhnd | 相对原生的增益减校准增益，等于原表的 W1 与 W4；四格八个数的差都在两位小数的舍入内 |
| 第 2 项，S 选中的替换在原始菜单上拿到上界的多少 [N02] | 交付件 [C02][C03] | NDPNet 0.017 [0.005, 0.029]，AutoBot 共同窗 0.244 [0.211, 0.275]；Wayformer 没存选中编号 |
| 第 3 项，S 减折外选出的直接修正 [N02] | 交付件 [C04][C05][C06] | NDPNet 0.71 [0.06, 1.36]，AutoBot 共同窗 2.41 [-0.48, 5.38]，Wayformer 1.77 [0.70, 2.85] |
| 第 3 项的选法 [N02] | 交付件第 3 项说明 | 用其余四个外折的增益来选，不是内折效用。其余四折的拟合见过本折的标签，所以直接修正这一侧略偏乐观，S 的差值偏保守 |
| 第 4 项，键能对上的三个模型 [N02] | 交付件 [C07] | NDPNet 与 Wayformer 的键对上 99.0%，赢家相同的窗占 0.025，照搬后留下 0.087 与 0.033 |
| 第 4 项，含 AutoBot 的各行 [N02] | 交付件 [C08][C09] | 键对上 45.2%（NDPNet 一侧）与 63.7%（AutoBot 一侧）。这些行和 0.582 现在不读，见第四节 |
| 第 5 项，出手率 [N02] | 交付件第 5 项；同一次复算 | 精确数与下界相同；三颗均值与总表（六）一致 |

## 二　封存判断的结算

- 做强第二批那一份（cf8bcaad…）里已能结算的：AutoBot 原始回放落在 10% 到 35%，发生。折外选直接修正后，AutoBot 的带含零，发生；Wayformer 高于零，发生；NDPNet 含零，没有发生，它的带在零以上。“NDPNet 与 Wayformer 原始回放都低于 10%”：NDPNet 发生，Wayformer 没有数，不结算。其余各条等补充项和 MTR [N03]。
- 基线角色咨询那一份（5dfecb0c…）九条：发生六条，没有发生两条，部分一条。没有发生的是“答复点出 S 减别窗位移的 S 最接近真换对象的增量”和“答复提出事后那一侧也要一个不换对象的对照” [N03]。

## 三　咨询答复的逐条判断

采纳：

1. **各臂并不共用同一份拟合出来的先验。** 核对代码属实：带门整段修正与 S 各自调用同一个选参函数，各选各的 [C10][C11]。总表（六）第二版第 3 节和我上一轮答复里的“一起选参”是我读错了函数名。准确的说法：同一组特征、同一批岭回归、同一折分；每条臂各自选岭强度、尺度和门 [N04]。
2. **S 的直接对应物可以推出来。** S 给每个替换位移打的分，是“若残差等于预测残差，这个位移能赚多少”。去掉“位移只能来自真实替换”的限制，这个打分的最优解是把预测残差整段加上去，也就是带门的整段修正，不是 N6 [C12]。这与我读答复之前的独立推演一致 [N04]。
3. **同参数的三臂配对实验。** 固定同一份预测残差、同一个尺度和门，比“真实位移”“整段修正、用 S 的门”“整段修正、用自己的门”三条，差值拆成位移受限、弃权不同、参数不同三项 [C13]。它要预测残差场和真值，已读四格上要第二次用真值 [N04]。
4. **一条比 4.8% 更准的界。** 记 e 为预测修正自己的误差、q 为预测修正到最近真实位移的距离，真实位移相对整段修正的优势 δ 满足 −q ≤ δ ≤ min(q, 2e − q) [C13]。我用四十万个随机窗复算没有越界，两端都取得到（同一次复算）[N04]。
5. **N6 的主轴取的是残差能量最大的方向，不是可预测部分最大的方向** [C14]，所以不能指望它跨模型都有代表性 [N04]。
6. **直接修正超过原始事后上界，是不靠选择器的结论**，优先级高于做新选择器 [C13][N04]。
7. 其余采纳的：M1 减 N6 是只改方向的干净对比；把预测修正缩放到所选位移的长度这一诊断；机制检验不按已实现的量分层；各格实际用的是 29 列还是 36 列特征要核；NDPNet 的 W4 带跨零，研究逻辑一页里“四格下端都高于零”要改 [C13][N04]。

保留意见：

- “审计若要量化可用机会，就得处理被测选择器与最好选择器之间的差距”：对宽的说法成立。处置是把论文的说法分层，不是去做选择器；答复自己也把选择器排在七项的末位 [C13][N05]。
- 一个学出来的动作价值选择器：不进主线，留作可选的稳健性检查 [N05]。
- 给 N6 的代表性另设容差检验：不做，N6 不再担代表性 [N05]。

## 四　统筹三问

1. **两个出处。** AutoBot nuPlan 留出的登记汇总在 `T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\`。其中 `o11_totals.json` [C15] 给各臂相对原生的总量，`difficulty.json` [C16] 有分格的原生误差。我只看了键名，没有读数。D_A 的定义与原行在总表（四）[C17][C18]，写进给统筹的便条 [N06]。
2. **含 AutoBot 的各行先不读。** 对不上的键记零，会把“照搬后留下的比例”和 0.582 往下压，压多少取决于菜单重合多少，与架构是否共享赢家无关。先出一张键的结构表，再把含 AutoBot 的各行在共同键上重算，分子分母都限在共同键上 [N06]。
3. **旧版读取程序不逐个追。** 改成按总表里的行来追：凡是描述 DenseTNT 预测本身、又进了总表的行，各报一句它那次运行读的是哪一份流 [N06]。

## 五　主对照怎么改（我的主张，待负责人定）

- 论文里的标准写成一族：同一先验设计下不换对象的修正。主对照取 S 自己的打分去掉菜单限制后的那一条，即带门的整段修正；它由 S 的目标推出来，也由“换对象等于给输出一个位移”这条机制推出来，不靠 AutoBot 的开发集结果 [N07]。
- N6 的登记读数照旧报，它回答的是“只用主轴上的一位方向够不够”；N6 不再当标准 [N07]。
- 负责人指出：事先登记只回答“是不是看了结果才挑的”，不回答“是不是对的对照”。他说得对，我上一轮把两件事混在一起了 [N07]。

## 六　我的错

- “一起选参”读错了函数名，写进了总表（六）第二版和上一轮答复 [N08]。
- 把事先登记列为 N6 当基线的理由之一 [N08]。
- 负责人对两个 nuPlan 格说了“留”，我拿我们自己写的收口条款把它拆成了两半 [N08]。

## 七　没核的

- AutoBot 的键为什么对不上：我推断是名册位数不同，没有回账本清单核 [N09]。
- B 账本为什么另建：查了 `cl1308_keyan10` 与 `cl1312_keyan10` 顶层的说明文件，未查到 [N09]。
- 咨询答复里“每可替换窗约 923 次替换前向”和合同条目的编号，我没有回合同逐条核 [N09]。

```claims
C01 | sha | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013
C02 | line | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | 86 | contains "0.017 [0.005, 0.029]"
C03 | line | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | 88 | contains "0.244 [0.211, 0.275]"
C04 | line | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | 98 | contains "0.71 [0.06, 1.36]"
C05 | line | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | 101 | contains "2.41 [-0.48, 5.38]"
C06 | line | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | 103 | contains "1.77 [0.70, 2.85]"
C07 | line | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | 112 | contains "2965782 / 2996460"
C08 | line | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | 111 | contains "1353240 / 2996460"
C09 | line | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | 118 | contains "共同最优之和 115566.8 mm"
C10 | line | T5\cl_mainline_consult_baseline_20261226\materials\cl298_core.py | 226 | contains "chG = K5.select_joint3(cG, tol)"
C11 | line | T5\cl_mainline_consult_baseline_20261226\materials\cl298_core.py | 298 | contains "s_arm('S', lambda cs: K5.select_joint3(cs, tol))"
C12 | line | T5\cl_mainline_consult_baseline_20261226\exec\ANSWER.md | 224 | contains "continuous relaxation of S's scoring problem is a CG-type direct correction, not N6"
C13 | sha | T5\cl_mainline_consult_baseline_20261226\exec\ANSWER.md | df9520bad1de7ac4af9c059e66952fe91c590a703808b44e075af2f06cd537bf
C14 | line | T5\cl_mainline_consult_baseline_20261226\exec\ANSWER.md | 430 | contains "maximizes residual energy"
C15 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o11_totals.json | 966fce49e5e4f708e49a5c6441ff85062c1d24d4253a3973084b5117cca77e91
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\difficulty.json | be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc
C17 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 75 | contains "D_A=E[1_A(X-Y)]"
C18 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 46 | contains "N6 默认，S 出手时改用 S，相对 N6"
N01 | nocode | 本件的定级与范围
N02 | nocode | 交付把关各行的结果
N03 | nocode | 两份封存判断的结算
N04 | nocode | 咨询答复里采纳的各条与我的核对
N05 | nocode | 咨询答复里保留意见的各条
N06 | nocode | 对统筹三问的判断
N07 | nocode | 主对照的改法，是我的主张，不是裁定
N08 | nocode | 我的错
N09 | nocode | 没核的事项与找过的地方
```
