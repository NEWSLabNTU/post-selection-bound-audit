# 设计页第五版补充 02 第三版（提议）：修正与替换的权重一起重学，另加一行“学生”

Tier 3 - 机制读取是第二次用真值，读完不能再加项；不补这一节，第 2 项可能把有用的替换读成亏的，也答不了“那份好处能不能不跑替换就拿到”；恢复途径：放行之前都能改，本件不批读取 [N01]。
Action: none
写于 2026-12-26 23:05，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。**接替补充 02 第二版，那一版作废** [C01][N01]。**这仍是提议，负责人同意才生效** [N01]。本件不含 DenseTNT 的数 [N01]。

## 一　比第二版改了什么

1. **性质 17 的反例换掉。** N6 权重为零时，把它的符号取反，结果一点不变，查不出错；Codex 指出，对 [C02][C03][N02]。
2. **权重一律不许为负，** 免得好处来自反着用某一路 [C04][N02]。
3. **第一种读法改字。** 本窗胜过借来的，不等于“借来的做不到”；两者可以都有好处 [C05][N02]。
4. **多报两行对照：** 底减 CG(F0)，合用减单用 S [C06][N02]。底若比主对照差，在它上面多出来的好处就不能算数 [N02]。
5. **新加一行“学生”，** 取自 Codex 的模拟器想法，换了判法 [C07][N02]。见第三节。

## 二　权重重学

记号沿第五版 [C08]。位移用各臂**实际执行**的，没出手就是零 [N02]：x_G 是带门整段修正，x_6 是 N6，x_S 是 S，x_B 是 S_donor（用它自己调好的参数）[N02]。

- 每颗、每个外折 a，在另外四折的可替换窗上学权重，目标是平均误差最小 [N02]：
  - 底：x_G 纵、横两轴各一个权重，x_6 一个权重 [N02]。
  - 底加本窗：再加 x_S 一个权重，全部一起重学 [N02]。
  - 底加借来：再加 x_B 一个权重，同样 [N02]。
  - 底加学生：再加 x_T 一个权重，同样；x_T 见第三节 [N02]。
- 权重都不小于零。最优解不止一个时，取平方和最小的 [N02]。
- **训练行的特征不许见过 a 折：** f 折的窗由排除 a 与 f 的模型预测，沿原程序 [C09][C10]。
- 在 a 折上逐窗存各份误差。带：权重固定，沿第五版的场景配对重抽 [N02]。

## 三　学生：不跑替换，能不能拿到同样的好处

- **问什么：** 本窗替换多出来的那份好处，是不是一个只看“替换前就有的量”的规则也能给 [N02]。
- **怎么学：** 输入是 F0、S 的 60 维先验、速度层、可否替换。目标是 x_S 本身，没出手的窗记零。**训练它不用真值** [N02]。
- **用哪种学生：** 随机特征岭回归，纯 numpy。带宽取训练窗两两距离的中位数乘 0.5、1、2；岭系数沿原网格；按训练折内的模仿误差选。种子与特征数在登记时写死 [N02]。
- **先过造的数：** 造一个“替换只是先验换个说法”的世界，学生要能把好处拿回来；再造一个“替换带来先验没有的东西”的世界，学生要拿不回来。前一个过不了，这一行不读 [N02]。
- 真实数据上，先报它模仿得多像（不用真值），再看误差 [N02]。
- 造数里这一行分得开 [N03]（单位任意）：

| 造的世界 | 底加本窗多降 | 底加学生多降 | 学生之上再加本窗 |
|---|---|---|---|
| 替换只是先验换个说法 | 217.2 | 217.2 | 0.0 [N03] |
| 新东西在位移大小里 | 238.8 | −0.8 | 239.6 [N03] |
| 新东西在出手门里 | 124.8 | 52.6 | 72.2 [N03] |
| 替换没用 | −0.1 | −0.1 | −0.1 [N03] |

## 四　怎么读（写在结果之前，逐格读）

| 底减底加本窗 | 本窗与两路对照 | 可以写的 [N02] |
|---|---|---|
| 带在零以上 | 胜过借来（带在零以上） | 在列出的两条直接修正之外，加入本窗替换再降 x 毫米，也好于加入借来的 [N02] |
| 带在零以上 | 与借来分不开 | 再加一份位移有用，没有分出必须来自本窗 [N02] |
| 带在零以上 | 学生那行带也在零以上，且本窗减学生含零 | 这份好处，一个不跑替换的规则也能拿到，至少没分出差别 [N02] |
| 带在零以上 | 本窗减学生在零以上 | 这一个学生没拿全；**不写“替换带来先验没有的东西”** [N02] |
| 含零 | 不论 | 对着这个底，没有分出换对象的额外好处；学生那行不读 [N02] |
| 零以下 | 不论 | 照报；先查权重是不是过拟合 [N02] |

- 底减 CG(F0) 的带在零以下时，这一格的前四行都不写 [N02]。
- “更强的合用策略”要同时胜过 CG(F0) 与单用 S，两条带都在零以上 [N02]。
- 不推到没选中的替换、整份菜单，或更复杂的修正 [N02]。
- 五行机制表不动；第 2 项原来那一行照报，旁边写明是整段相加 [C11][N02]。

## 五　它值不值

- **服务的论文句子：** 第三项审计，直接修正用足以后，换对象还能多给什么 [N02]。
- **哪种结果会改论文：** 本窗有额外好处而学生追不上，多一条正面结论；学生追上了，论文就能说明这份好处不必付候选前向的钱；本窗没有额外好处，主句更硬 [N02]。
- **花费：** 不多读真值，不占卡；学生的计算时间没有实测 [N02]。
- **不做会丢什么：** 审稿人问“你的修正都从线性先验来，换个非线性的是不是就追上了”，现有 N1 到 N6 都由同一个线性先验导出 [C12][C13][C14][C15]，答不上来；事后补要第三次用真值 [N02]。

## 六　两条性质

| # | 性质 | 它护的是什么 | 该失败的例子 |
|---|---|---|---|
| 16 | 改动 a 折的真值，外折 a 的训练特征、学生与权重一个字节也不变 [N04] | 没有泄漏 | 训练行改用别的外折的最终预测 [N04] |
| 17 | 固定权重的手例，结果与手算一致 [N04] | 位移、符号、起点都没有拿错 | 一维残差 3，x_G、x_6、x_S 为 2、1、1，权重都是 1：加入本窗的改善是 −1；x_6 符号取反会变成 +1；x_S 换成大小不同的 x_B 也会变 [C16][N04] |

第二版里“整段修正权重为一、N6 为零时逐窗等于第五版 a_o”那条核对照旧保留 [C08][N04]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 本件是它的补充 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md 仍然有效，与本件并用 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_OWN_MENU_INFORMATION.md 早已作废 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r2_ADD_SWAP_WITH_WEIGHT.md 由本件接替 [N01]

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r2_ADD_SWAP_WITH_WEIGHT.md | 8c8d744fc0e59f1bb6d6cfa644ed0bf8aef648012b5bac7f277ea06035965489
C02 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 177 | contains "性质 17 的反例无效"
C03 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r2_ADD_SWAP_WITH_WEIGHT.md | 47 | contains "x_6 的符号取反"
C04 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 164 | contains "若允许负权重"
C05 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 170 | contains "不能写“借来的做不到”"
C06 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 173 | contains "还需对原 CG、单用 S 做同窗比较"
C07 | line | T5\cl_mainline_private_20261226\menu_value_20261226\PRIOR_AND_CANDIDATE_VALUE_20261226_r2.md | 120 | contains "优先做模拟而非近邻冒充"
C08 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C09 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 196 | contains "ph = np.empty((len(tr), 30, 2))"
C10 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 201 | contains "pred(Z.model_key(a, b), alpha, tr[mb])"
C11 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 51 | contains "a_o 叠"
C12 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl244_core.py | 60 | contains "Closed-form ridge, 60 outputs"
C13 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | 35 | contains "component of rhat"
C14 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | 75 | contains "N5: d = rhat"
C15 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | 120 | contains "sign(<rhat, v_k>)"
C16 | line | T5\cl_mainline_private_20261226\menu_value_20261226\records\swap.txt | 78 | contains "observed -2 expected -2"
N01 | nocode | 本件的定级、收件、接替关系
N02 | nocode | 要量的项、读法与我的科学判断
N03 | nocode | 本轮 Claude Science 的造数：run_w8xc5s1x5m0fb5dhz4mg9qhb8m，单位任意
N04 | nocode | 交给执行方的两条性质
```
