# 把关与判读 CL1183：AutoBot 多对象 WOMD 收货，主读数为未定，只报数值 [C01]

Tier 1 - 判错的代价：论文把一个未定的结果写成有方向；恢复途径：两份结果文件在本机、带摘要，判读可重做，不再开标签 [N01]。
Action: none

写于 2026-12-14 13:20，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

## 0 结论

1. **收货。** 正式运行 12:36:52 起、13:08:50 正常退出，标签打开一次，矛盾项为零 [C02][C03][C04]。总日志的开始行和结束行都读回成功 [C05][C06]。这一次访问已经用掉，不再重读 [N01]。
2. **主读数 S_k − N6：未定。** 照设计页第 28 行判：没有一个 k 为甲，三个 k 的带上端又不都低于 Δ，两种带都是这样 [C07][C08][C09]。照设计页第 58 行，只报数值，不写方向句，不扩到别的模型 [C10]。
3. **同时有一个描述性的读数很清楚：允许换到 5 个对象，比只换 1 个，多出的收益在三个 k、两种带上的上端都低于 Δ** [C11][C12]。开发集上同样如此 [C13][C14][C15]。这一项不是设计页写的主读数，只能标“描述” [N01]。

## 1 核对表

| 项 | 怎么核的 | 结果 |
|---|---|---|
| 报告摘要和回执 | 重算；回执末行 | 相符，PASS [C01][C16] |
| 两份结果文件 | 重算摘要，对退出报告里的值 | 相符 [C17][C18][C04] |
| 登记值重现（S − N6、S − C_eval；三颗与逐颗） | 我的脚本把报告的重算值和登记值 18 对逐字比较，再到登记读取的原文件里找同样的数 | 18 对全同，原文件里都找到 [C19][C20] |
| 每颗六项前置核对（S(F0) 与一个动作的臂逐位相同等） | 读结果文件 | 三颗全为真 [C21][C22][C23] |
| Δ | 重算三颗平均误差的百分之一 | 3.7893 mm，与登记相同 [C24] |
| 主表点值 | 重算三颗平均；再核 (S_k − S) + (S − N6) = S_k − N6 | 差在 1e-15 以内 [C25][N01] |
| 状态和判读 | 我从带端点自己判 | 与程序相同 [C07][C08] |

没核的：带本身没有重新抽样，用的是登记读取的同一段代码；逐窗总收益表留在 241，没有取回 [N01]。

## 2 数值（mm）

| k | S_k − N6 | A95 | AF | S_k − S(F0) | A95 | AF |
|---|---|---|---|---|---|---|
| 2 | +1.671 [C26] | [−0.201, 3.618] | [−0.659, 4.054] [C27] | +0.462 [C28] | [−0.522, 1.428] | [−0.735, 1.643] [C29] |
| 3 | +1.984 [C30] | [+0.018, 4.022] | [−0.440, 4.513] [C31] | +0.775 [C32] | [−0.480, 2.020] | [−0.776, 2.282] [C33] |
| 5 | +1.560 [C34] | [−0.575, 3.708] | [−1.004, 4.232] [C35] | +0.351 [C36] | [−1.231, 1.917] | [−1.583, 2.285] [C37] |

带端点向外取整 [N01]。k = 3 在 A95 下端略高于零，在 AF 下不是；不单独拿出来说 [N01]。

## 3 对立解释逐条看

| 对立解释 | 观测 | 结论 |
|---|---|---|
| 没有按 k 重新调参 | 开发集重新调参的臂比沿用参数的臂多 +0.262、−0.044、−0.142，带上端都低于那里的 Δ [C38][C39][C40] | 照设计页第 35 行，不用加“沿用单次替换的参数时”这个限定 [C41] |
| 可加近似太差，组合挑得弱 | H_k ÷ H_1 为 1.12、1.18、1.25，随 k 上升 [C42] | 事后臂没有比单次更差，所以不是构造失效 [N01]。可加收益与真实收益的 Pearson 随 k 下降，k = 5 时约 0.80 到 0.84 [C43][C44][C45]，论文要照实写 [N01] |
| 事后收益来自在更多候选里取最大 | 供体误差挑出的组合，在供体误差下拿到真实事后收益的 0.79 到 0.81 [C46] | 事后收益的大半不说明真实未来；与单次替换的比值接近 [N01] |

多删除 [C47][C48][C49]：照真实单次收益删前 k 个，收益 +58 到 +67；随机删为负；照供体误差排序删，三颗符号不一致。只作描述 [N01]。

## 4 论文里能写什么（建议，由负责人定）

- 可以写（描述）：在开发集和 WOMD 上，AutoBot 把可换对象从 1 个放到 5 个，决策时多出的收益，带上端都在误差的百分之一以下 [C11][C12][C13][C14][C15][N01]。
- 不能写：“WOMD 上多对象选择不优于一次前向修正” [N01]。主读数未定 [C07]。
- S_k − N6 未定，主要因为 S − N6 本身就是 +1.209、带宽约 3.6 mm [C50]，不是因为多对象加了多少 [N01]。

## 5 给留出集的一处提醒，开标签之前要定

留出集上，单次替换 S − N6 已经是 +3.794 mm，点值超过 Δ，零在两条带下方 [C51]。多对象若和单次差不多，S_k − N6 几乎必然判为阳性 [N01]。照设计页第 57 行，阳性的下一步是扩到别的模型 [C52]，可那个阳性来自单次替换，不来自多对象 [N01]。

我的处理：S_k − N6 仍是主读数，一字不改；另把 S_k − S(F0) 写成“要不要扩到别的模型”的依据，在开标签之前写定 [N01]。这改了设计页的下一步规则，要负责人签；我会放进留出集的签字单，并写明是看过 WOMD 结果和留出集单次结果以后提的 [N01]。

事先概率与结果：设计页给 WOMD 的是阴性 0.55、阳性 0.08、未定 0.37 [C53]，落在未定 [N01]。

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\DELIVERY_CL1178_MULTIOBJ_WOMD_FORMAL_RUN.md | 43266ac6611c17c1b4ca6de12a27fdc54f1ee0e8b94a1fdd1f43dd00aee619c8
C02 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\EXIT | 1 | contains "rc=0 signal=none ended=2026-12-14T13:08:50+08:00"
C03 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\EVIDENCE_CHECK.txt | 2 | contains "disagreements reported: []"
C04 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\POST_EXIT.json | 32ffb978407fafec1c262a519783125c8c8938e9a471e4612f82b608fe8e976a
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F2_READBACK.txt | 1 | contains "READBACK OK start"
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\F7_READBACK.txt | 1 | contains "READBACK OK end"
C07 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 14 | contains "all three upper ends below Delta False -> undetermined program undetermined"
C08 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 16 | contains "all three upper ends below Delta False -> undetermined program undetermined"
C09 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 28 | contains "其余：未定，只报数值"
C10 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 58 | contains "只报数值，不写方向句"
C11 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 15 | contains "[1.4271, 2.0197, 1.9164]"
C12 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 17 | contains "[1.6429, 2.2817, 2.2845]"
C13 | line | T5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md | 53 | contains "−0.070 [−1.598, +1.458]"
C14 | line | T5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md | 54 | contains "+0.071 [−1.773, +1.914]"
C15 | line | T5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md | 55 | contains "−0.046 [−2.441, +2.348]"
C16 | output | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\CLAIMS_DELIVERY_CL1178_MULTIOBJ_WOMD_FORMAL_RUN_2.txt | regex ^RESULT: PASS | exactly 1
C17 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\root\RESULTS_MAIN.json | aa00ae4e9c0579b62bd6be6c835ac3f02c3e808ed16592c0bb5b2594b3441b3a
C18 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\root\RESULTS_DESCRIPTIVE.json | 34450c3bc1297182171054d534580f4e7b9ad65f3e212e9520af8205b448ebbc
C19 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 21 | contains "REGISTERED PAIRS 18 equal after the word recomputed/registered 18"
C20 | output | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | regex ^IN REGISTERED .* found True | exactly 5
C21 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 25 | contains "all true True 6"
C22 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 27 | contains "all true True 6"
C23 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 29 | contains "all true True 6"
C24 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 1 | contains "DELTA 3.7892810716184755 registered 3.7892810716184755 equal True"
C25 | output | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | regex ^CLOSURE k | exactly 3
C26 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 2 | contains "point 1.6708 band [-0.2004, 3.6178]"
C27 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 3 | contains "band [-0.6584, 4.0533]"
C28 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 8 | contains "point 0.4622 band [-0.5211, 1.4271]"
C29 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 9 | contains "band [-0.7349, 1.6429]"
C30 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 4 | contains "point 1.984 band [0.0185, 4.0215]"
C31 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 5 | contains "band [-0.4392, 4.5124]"
C32 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 10 | contains "point 0.7754 band [-0.4794, 2.0197]"
C33 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 11 | contains "band [-0.7754, 2.2817]"
C34 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 6 | contains "point 1.5595 band [-0.5748, 3.7072]"
C35 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 7 | contains "band [-1.0039, 4.2312]"
C36 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 12 | contains "point 0.3509 band [-1.2303, 1.9164]"
C37 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 13 | contains "band [-1.5823, 2.2845]"
C38 | line | T5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md | 63 | contains "+0.262 [−0.283, +0.807]"
C39 | line | T5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md | 64 | contains "−0.044 [−1.155, +1.068]"
C40 | line | T5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md | 65 | contains "−0.142 [−1.013, +0.730]"
C41 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 35 | contains "沿用单次替换的参数时"
C42 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 35 | contains "'2': (1.121"
C43 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 30 | contains "'S_5': (0.799"
C44 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 31 | contains "'S_5': (0.808"
C45 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 32 | contains "'S_5': (0.835"
C46 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 36 | contains "'1': (0.789"
C47 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 37 | contains "DELETION donor"
C48 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 38 | contains "'2': (-3.756"
C49 | line | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\CHECK_CL1183_01.txt | 39 | contains "'2': (58.242"
C50 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\TABLE.txt | 28 | contains "S_minus_N6 three seeds A95 registered [-0.5734251959133233, 3.0702974815678545]"
C51 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 12 | contains "三系统均值 +3.794 mm"
C52 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 57 | contains "扩到别的模型"
C53 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 56 | contains "0.50 / 0.55 / 0.50"
N01 | nocode | 统筹的判读、建议、未核事项与阅读说明
```
