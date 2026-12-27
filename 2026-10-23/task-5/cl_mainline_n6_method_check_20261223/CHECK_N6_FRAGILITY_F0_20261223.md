# 核对记录：N6 的三个脆弱点数字，与 F0 的 18 个场景上下文列

Tier 1 - 若有错，面谈文档和论文里对 N6 的描述会带着读错的数；改文档即可改正 [N01]。
Action: none

写于 2026-12-23 10:53，主线总表（二）（Claude 对话）。负责人 10:43 要求回原文件核对这三个数，并再去找 F0 的定义文件 [C01][C02]。先调用 research-core 与 Claude Science [N03]。

## 一　三个脆弱点数字

| 条目 | 原文件与行 | 结果 |
|---|---|---|
| 去掉贡献最大的 3% 窗口后，N6 减校准的总均值还剩多少 | 第 0 部分报告第 45、49 行 | 属实。总均值 +5.118463 mm，去掉后 +0.264282 mm [C03][C04] |
| “3%”指什么 | 同报告第 20、53 行 | 在值不为 0 的 2206 个窗口里，按“权重乘值”从大到小取前 67 个 [C05][C06] |
| 40 天里为正的天数 | 同报告第 39 行 | 属实，33 天 [C07] |
| 约 57% 时不赚不亏 | 第 21 轮 Fable 答复第 40 行；第 1 部分报告第 76、80 行 | 数属实，但它是推算：按“方向信息保留的比例”在 M2 与 N6 之间线性内插得到 [C08][C09][C10] |

复算（Claude Science，12 月 23 日，只用上表的数）[N02]：

- 1 − 0.264282 ÷ 5.118463 = 0.9484，即这 67 个窗口占净值的 94.84% [N02]。
- 67 ÷ 2206 = 3.04%；按全部 2915 个窗口计是 2.30% [N02]。
- 6.74 ÷ 11.86 = 0.5683 [N02]。

读法上的两处更正 [N03]：

1. “净收益 95% 来自 3% 的窗口”不能当作收益集中在少数窗口的证据。同一份报告登记了七条集中度触发线，这一条的触发线是去掉后总均值不大于 0，没有触发；另外六条的 A 列也都写着不成立 [C04][C07][C11][C12][C13][C14][C15]。台账 12 月 20 日 18:27 条里我自己已经写过这条异议，10:36 的答复没有回看它，是我的疏漏 [N04]。
2. 按等权近似复算：每个非零窗口的平均净收益约 6.76 mm；若逐窗收益是标准差 90 mm 的正态分布，前 67 个窗口同样占净值的 94.5%；标准差取 60 mm 时是 64.0%，取 120 mm 时超过 100% [N02]。所以这个数说的是逐窗收益有正有负、离散度远大于净均值，不是集中 [N03]。逐窗的实际离散度我没有读，90 mm 是能复现该数的取值，不是实测 [N03]。

面谈文档里“脆弱点”一段据此改写 [N03]。

## 二　F0 的 18 个场景上下文列

定义文件找到了：策略流程代码包里的特征文件。本机副本的摘要，与 CL259 真实数据配置里绑定的摘要相同 [C16][C17]。上一轮只按文件名在四层目录内找，没有先看调用它的脚本从哪个包导入，是找法不对 [N04]。

| 条目 | 原文件与行 | 结果 |
|---|---|---|
| 18 列的组成 | 特征文件第 54 行 | 16 个逐对象历史特征各取一个均值，再加自车的 2 列 [C18] |
| 均值怎么取 | 特征文件第 28、55、204 行 | 对原生输入的 14 个周边对象位取平均 [C19][C20][C21] |
| 16 个逐对象特征 | 特征文件第 35 至 37 行 | 末帧位置的 x、y；平均速度的 x、y；末帧到原点的距离、历史最小距离、历史平均距离；三个类型标志（车、行人、骑行者）；末两帧的速率；路径长度除以时长；末帧航向的正弦、余弦；有效帧占比；有效时长 [C22][C23][C24] |
| 自车的 2 列 | 特征文件第 56 行 | 末两帧的速率；历史路径长度 [C25] |
| F0 怎样拼成 | 第 245 号任务的运行脚本第 73、88 行 | 18 列上下文、N 除以 100、L 除以 100、初速度、原生输出摘要，依次拼接 [C26][C27] |
| 计数 N | 特征文件第 253、325 行 | N 是窗口里参与排序的周边对象总数，候选的名次从 15 排到 N；N 超过 14 的窗口才算可替换 [C28][C29] |

这 18 列都是历史运动的摘要，不含地图，也不含预测器的输出 [N03]。预测器的输出只经那 15 列摘要进入 F0 [N03]。

## 三　没有核的

- 逐窗收益的实际离散度。逐窗文件不在本对话可读的范围内 [N03]。
- L 与 N 的精确关系式。只核到候选名次从 15 排到 N，没有逐行读完做一致性检查的那个函数 [N03]。

```claims
C01 | line | T5\cl_mainline_n6_method_check_20261223\OWNER_N6_1043_20261223.txt | 3 | contains "我建议你原文件核对。"
C02 | line | T5\cl_mainline_n6_method_check_20261223\OWNER_N6_1043_20261223.txt | 4 | contains "再去找一下"
C03 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 49 | contains "+5.118463 \| +2.501494"
C04 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 45 | contains "+0.264282"
C05 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 20 | contains "在值不为 0 的窗口中按贡献从大到小取前 ceil(0.03 × 个数) 个"
C06 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 53 | contains "值不为 0 的窗口 2206 个，去掉 67 个"
C07 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 39 | contains "33 \| < 26 \| 不成立"
C08 | line | T5\cl297_external_view_round21\response_fable52\RESPONSE_ROUND21.md | 40 | contains "11.86 = 0 at f = 0.57"
C09 | line | T5\cl290_own_swap_override\part1\REPORT_CL290_PART1.md | 76 | contains "+11.86 [+7.96, +15.76]"
C10 | line | T5\cl290_own_swap_override\part1\REPORT_CL290_PART1.md | 80 | contains "-6.74 [-10.20, -3.28]"
C11 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 40 | contains "0.8795 \| < 0.60 \| 不成立"
C12 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 41 | contains "0.0833 \| > 0.20 \| 不成立"
C13 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 42 | contains "7 \| < 7 \| 不成立"
C14 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 43 | contains "0.3178 \| > 0.35 \| 不成立"
C15 | line | T5\cl290_own_swap_override\part0\REPORT_CL290_PART0.md | 44 | contains "0.5237 \| > 0.55 \| 不成立"
C16 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C17 | line | T5\cl259_direction_prior_selection_controls\code\config_real.json | 84 | contains "aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5"
C18 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 54 | contains "for j, n in enumerate(H_NAMES)] + ['ego_speed_last2', 'ego_path_len']"
C19 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 28 | contains "PAST, ANCHOR, DT, K = 21, 20, 0.1, 14"
C20 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 55 | contains "mean over S0 slots 1-14 of h column"
C21 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 204 | contains "H.mean(axis=0)"
C22 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 35 | contains "H_NAMES = ['last_x', 'last_y', 'vavg_x', 'vavg_y', 'dist_last', 'dist_min', 'dist_mean', 'type_vehicle',"
C23 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 36 | contains "'type_pedestrian', 'type_cyclist', 'speed_last2', 'path_rate', 'heading_sin', 'heading_cos',"
C24 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 37 | contains "'valid_frac', 'time_span']"
C25 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 56 | contains "'ego displacement / time between its last two valid frames', 'ego history path length (valid frames joined across gaps)']"
C26 | line | T5\cl259_direction_prior_selection_controls\code\cl245_run.py | 73 | contains "ctx_pos = [FV.X_O_NAMES.index('ctx_' + nm) for nm in FV.CTX_NAMES]"
C27 | line | T5\cl259_direction_prior_selection_controls\code\cl245_run.py | 88 | contains "'rep': np.column_stack([ctx, Nw / 100.0, Lw / 100.0, dev.v0, S0S])"
C28 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 253 | contains "list(range(K + 1, int(w['N_w']) + 1))"
C29 | line | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | 325 | contains "repl = [wid for wid in wids if int(metas[wid]['N_w']) > K]"
N01 | nocode | 定级理由由本件作者写
N02 | nocode | 本对话在 Claude Science 里的复算输出，不在 T5 内
N03 | nocode | 作者的读法、改写，或对自己读了什么、没读什么的说明
N04 | nocode | 作者对自己疏漏的说明；台账是 Google 文档，没有存快照
```
