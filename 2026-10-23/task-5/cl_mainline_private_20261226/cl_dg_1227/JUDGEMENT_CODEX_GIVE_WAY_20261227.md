# 判断件：Codex 对补充 03 第六版、对 MTR 便条的审阅

Tier 1 - 判错会把“替直接修正省配权”写成新方向，或把能证明的归因白白删掉；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-27 16:48，主线总表（二）（Claude 对话）。对象：他的审阅稿 [C01]。不含 DenseTNT 与 MTR 的数 [N01]。

## 结论

**他的反例对，第六版第 97 行后半句撤掉 [C02]。他给的处理我收大半，有一处不收：不必把归因交给按折对照，也不必删掉归因。** [N01]

- 他拆出两项：最好的直接修正之上的新方向，和加了 S 以后省下的配权误差 [C03]。拆得对 [N01]。他的处理是：Z 只当两项的合计来报，超出重配能力的部分交给按折对照去查 [C31]。
- **其实分得开，办法就在他自己的图里。** 他枚举出训练窗加倍、斜率减半 [C04]。新方向不随训练窗数变，省配权与窗数成反比 [N01]。所以把训练窗减半再量一次，两倍的全量减半量，就是新方向 [N01]。他的反例从 262、235、95 批降到 1、8、13 批 [C05][C06][C07]。
- 他说完全重配的曲线不享有全程的切线保证 [C08]。对训练出来的起点成立；起点换成“最好的直接修正”，全程都有上限 [N01]。这一步把 D ≤ g 从管一次替换，推到管一整族重配过的对手 [N01]。补充 03 出第七版 [N01]。

## 逐条

| Codex 说的 | 核对 | 我的处理 | 否掉的另一种做法 |
|---|---|---|---|
| 训练与评价同分布，最优处斜率为零，仍判正 262、235、95 批 [C09][C10][C11] | 成立。另写代数、用他的抽号，三个数相同；三颗完全相同时 91、77、50 也相同 [N02] | 第 97 行后半句撤掉；两项分开量 [N01] | 删掉那半句、不量第二项：审稿人问“是不是对手没调好”时，论文没有答案 [N01] |
| 恢复反射带也缺一般保证 [C12] | 实测：他这一族 32 种设定，第六版的 Z 加两条带最多误判 300 批 16 批，第七版一条带最多 12 批，名义 7.5 批 [N02] | 不用两条带 [N01] | 两条带：不多花计算，误判也降得下来；但说不出省配权有多少，答不了“多给训练窗，好处还在不在” [N01] |
| 嵌套例子里 Z 与五分之一同时判正 [C13] | 数值重算相同，0.135425 [C14]。毛病在配权用三折模型、打分用四折模型 [N01] | 配权行与打分行改用同一组模型，原程序已有这些预测 [C15][N01] | 只加一行“两档列的相关”：要另立门槛。他的例子里相关到 0.87，误差剩 0.0024 [C16] |
| 五分之一降为假设下的敏感性 [C17]；原反例里实际占比是 11.59% [C30] | 成立，枚举相同 [N02] | 比他再进一步：整个撤掉，改报一个事实，训练窗减半直接修正的误差多出多少 [N01] | 留作敏感性：审稿人会追问五分之一从哪来，而它在原反例里就差了 0.09 毫米 [N02]。换成减半法来判胜：谷底很平时它偏低，0.040 对真值 0.124 [N02] |
| 甲、Z、按折对照分开解释 [C18] | 同意 [N01] | 照收 [N01] | 让按折对照当归因的依据：仿真格里真斜率 2.04 毫米，它 600 批过 1 批 [N02] |
| “900 批真有好处”应为 600 批 [C19] | 成立 [N01] | 改正 [N01] | — |
| 全零的列、误差为零的帧、按折对照的读法 [C20][C21][C22] | 成立 [N01] | 三处照收 [N01] | — |
| MTR：同意并趟，限定范围，CG 按来源核，速度单另案 [C23][C24] | 成立。按来源核拦得住主程序拿错键，拦不住封存文件自己的列名对调；后一种由关门核对拦，前提是 CG 有可换却没出手的窗 [N02] | 便条出第二版，两道都写，速度单移出 [C25][N01] | 照第一版补“出手而总量没变”的窗数：他的六窗例子拦不下 [C26] |

## 推导

记 L(w, t) 为三路权重 w、S 份数 t 时的平均误差，F(t) 是对 w 取最小 [N01]。

1. **上限。** 在 t = 0 的最优点 w*，误差方向与三路位移的平均内积为零。对任何 w 与 t ≥ 0，把冻结的那条界用在位移 X(w − w*) + tS 上并取平均：F(0) − L(w, t) ≤ t·σ，σ = 误差方向与 S 的平均内积 = −F′(0) [C27][N01]。σ ≤ 0 时整族都不会更好；σ > 0 时小份数一定更好 [N01]。随机造 24,000 个组合，越过上限 0 个，其中 2,987 个真的比最好的直接修正更准 [C28]。
2. **拆账。** 用 n 个训练窗配权，留出窗上的平均误差 = F(t) + c(t) ÷ n + 1/n² 级。对 t 求导取负：Z 的平均 = σ − c′(0) ÷ n + 1/n² 级 [N01]。n 减半，第二项翻倍；2·Z(n) − Z(n/2) = σ + 1/n² 级 [N01]。
3. **条件。** 第 2 点要求配权的窗与打分的窗同分布。给定“排除 a 与 b”的那四个模型，b 折与 a 折的窗对它们都是没见过的，同分布成立 [N01]。

## 我多量的

- 照真实嵌套结构造的格：六十维特征、按折排除的岭回归、八个候选，三种信号强弱各 240 份数据 [N02]。同一组模型打分，新方向减真斜率 +0.002 到 +0.017 毫米，误差 0.02 到 0.03；起伏比部署档打分小一成到两成 [N02]。
- 带的覆盖：真斜率 0.7 毫米的那一种再造 160 份，新方向的带盖住真斜率 148 份，第六版的 Z 是 144 份，名义 152 份 [N02]。推断是带把上游模型当成固定的，不含它们重训的起伏 [N01]。补充 02 各行的带连权重也固定 [C32]，情形相同。论文方法节写明“带不含重训”就够，不用改算法 [N01]。
- 分辨力：仿真格里与第六版相同（48.2% 对 48.0%，99.2% 对 99.2%） [N02]。
- 最坏的角落：他的构造里专找 18 个世界，各 600 批，新方向误判 4 到 19 批，名义 15 批；第六版 113 到 427 批 [N02]。随机造 1,600 个小世界，从偏得最多的里测了 17 个，各 200 批，新方向最多 11 批，名义 5 批 [N02]。

## 我的错

1. 第六版第 97 行后半句 [C02]。上一份判断件第 23 行已经写了“剩下的虚高是代价随 S 变了多少” [C29]，没有带进读法。他点得准 [N01]。
2. “900 批”写错，三组里有一组是打平 [C19][N01]。
3. 我上一轮造的 22 个世界里，这笔账没有冒头，我就没有追下去。原因是推断：他的世界里九套权重朝同一个方向省，我的没有 [N01]。
4. MTR 便条第一版补的那道窗数核对，拦不住他的例子 [C26][N01]。

## 没核的

- 真实模型上这些量都没有数，要等第二次读真值 [N01]。
- 第七版每格两到四小时是由造数推算的，没有实测 [N01]。
- 拆半去偏、正交估计的出处，写进论文前要查新 [N01]。
- 谷底很平时，新算法分辨力明显下降：真斜率 6 毫米，300 批分出 61 批，第六版 300 批都分出 [N02]。真实四格的谷底有多平，没有量 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md 本件判的就是它 [N01]
SUPERSEDED-OK JUDGEMENT_CODEX_CROSSFIT_20261227.md 上一轮的判断件，引它的一句 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 已签，现行版 [N01]
SUPERSEDED-OK ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md 冻结件，文件名保留候选字样 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | ed2249c43432dfdbf09928c1a1ba5a4e715ca7d400c13373a3b644fe16326dbd
C02 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r6_THREE_TABLES.md | 97 | contains "这份好处不是直接修正没配好造成的"
C03 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 26 | contains "配权损失随 S 的变化"
C04 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 61 | contains "前者降到 +0.032385"
C05 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_slope_check.txt | 8 | contains "new direction: above   1, below 0"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_slope_check.txt | 9 | contains "new direction: above   8, below 0"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_slope_check.txt | 10 | contains "new direction: above  13, below 5"
C08 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 30 | contains "不享有同一条全程切线保证"
C09 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 53 | contains "262/300"
C10 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 54 | contains "235/300"
C11 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 55 | contains "95/300"
C12 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 14 | contains "恢复反射带也缺一般保证"
C13 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 84 | contains "Z 和校正后的对照却都过线"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_slope_check.txt | 12 | contains "scored by the deployed model +0.135425"
C15 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 204 | contains "BASEB[alpha][a][m] = ph[fold[tr] == g_]"
C16 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_slope_check.txt | 16 | contains "correlate 0.87: deployed-model slope +0.002443"
C17 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 16 | contains "五分之一降为假设下的敏感性"
C18 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 86 | contains "同页只留三层陈述"
C19 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 39 | contains "两个正差世界合为 3/600"
C20 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 91 | contains "无从判定"
C21 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 92 | contains "收益右导数取"
C22 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 90 | contains "用可行下界扣清求解误差"
C23 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 98 | contains "同意并趟的科学目的"
C24 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 102 | contains "按原表头独立定位带门 CG"
C25 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227_r2.md | 8a34cd55e4d7b579a3ba48341664cd8ab76e2aae6522a3d3098b601dbc102cb2
C26 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\records\controls.txt | 8 | contains "-0.8333333333333334"
C27 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 27 | contains "Identity and bound."
C28 | line | T5\cl_mainline_private_20261226\cl_dg_1227\split_slope_check.txt | 22 | contains "24000 combinations tried, 2987 of them beat the best direct correction, ceiling broken 0 times"
C29 | line | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_CROSSFIT_20261227.md | 23 | contains "剩下的虚高是“代价随 S 变了多少”"
C30 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 71 | contains "11.59%"
C32 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 52 | contains "带：权重固定"
C31 | line | T5\cl_mainline_private_20261226\astar_r6_review_1227_01\REVIEW_GIVE_WAY_20261227.md | 94 | contains "我们用折外比较衡量二者的合计"
N01 | nocode | 我的判断、推导、处理与定级
N02 | nocode | Claude Science 运行，都是造数，不是实测：run_1ff2r513vwjqpgmz1zw7y7t6z4、run_9krhwqzhpmas0q7jx3q97cp3zp、run_jymhyd6tsqegk21nw4nq89khdm、run_jkvg2t8n8pv1s0v50gmv5c94sj、run_7qhkry1g0eyqy5qy7vs27gk39y、run_yvfq1bhdn2a9xe37kagjz4znvq、run_1pkds18yww7fva7es659f080eb、run_jmn41mtm8wpqds834t1n2fsmm8、run_msbm66f1fk4k2d0ywpkymedfp7、run_8vc61fkk6v90fdssy3bgxy1w27、run_m6ezhz6c5a4c42avw363tf6pve
```
