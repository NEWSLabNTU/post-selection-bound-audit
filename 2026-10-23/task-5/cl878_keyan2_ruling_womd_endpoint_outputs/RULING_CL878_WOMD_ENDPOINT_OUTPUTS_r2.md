# 裁定记录与派发 CL878 r2：WOMD 一次读取增加两项终点误差输出

级别 1 - 本件记录负责人的指标裁定并交代要保持的性质；判断写错的代价是候选多重建一次。冻结文本的修订、演练 A、正式访问各自另行签字与放行，本件不放行其中任何一项。
Action: none
写于 2026-12-04 15:47，统筹会话「科研（2）」。收件：会话「AutoBot WOMD读真值审查」（最近交付 CL876_REGISTERED_METRICS_DECISION.md [C01]）。research-core 现行版，提交检查 v5。本件取代同目录不带 r2 的那一份；那一份把负责人的话读错了（漏了 W2），没有发出，作废。[N01]

输入：你的指标核对记录 [C01]、dev34 候选 [C02]。写入：由你转给执行方的修订与新候选，落在你们自己的任务目录。下游：读取前的条文修订、A 的放行材料。花费：无服务器、无标签。[N01]

服务的论文句子：WOMD 上 N6 相对 C-eval 的改善（W4）是三秒全程平均误差的改善；选择相对 N6 的增量（W2）同样如此；本件让论文还能回答这两项在三秒终点上是否同向，以及换成终点误差后事后收益空间有多大。[N01]

## 1 裁定的内容（负责人 2026-12-04 15:42 与 15:47）

负责人 15:47 原话：“逐动作存储多留一列 Top-1 末帧误差，W4 和 W2 各加一个三秒 Top-1 FDE 配对均值。”[N01]

1. 逐动作存储多留一列 Top-1 末帧误差。[N01]
2. W4 与 W2 各增加一个三秒 Top-1 FDE 的描述性配对均值。[N01]

## 2 不加的（审查方补充，与你的核对记录一致）

W1 至 W3、第 9 与第 10 项噪声对照、安慰剂比值的 minADE、概率加权与 FDE 版本不加；minFDE@6 不加。理由按你记录里写的：修正作用于所选轨迹，给其余模态定义修正是另一个方法。论文把范围写准。[C01][N01]

## 3 要保持的性质（实现由执行方定）

统筹读过的代码事实：打分器对每个动作已返回 Top-1 末帧误差 [C03]；逐动作存储现在留四列，没有这一项 [C04]。其余代码统筹没有读，下面写的是性质，不是实现。[N01]

1. 存储新增列。[N01]
   - 性质：每个动作一个值，等于打分器对该动作返回的那个末帧误差；与现有 Top-1 ADE 列同序、同长度、同偏移。[C03][C04]
   - 保护的东西：读取后无标签重建原生 E、H、Hdel 的 FDE 版本时，赢家要在同一指标下重新选，所以逐动作的值必须对得上动作。[C01]
   - 必须失败的情形：新列与 ADE 列错开一个动作。[N01]
   - 披露：与现有逐动作 ADE 列同等对待，留在 241；本件不授权任何新的发布。[N01]
2. W4 与 W2 的 Top-1 FDE 配对均值，两项各自成行。[N01]
   - 性质：各自沿用本项现有的场景、两条臂、折与过闸种子（W4 见 [C05]，W2 见 [C06]）；同一场景取两臂所选轨迹末帧欧氏误差之差，正号方向与本项的 ADE 读数相同；先在场景内配对再聚合，聚合单位与本项相同。[C05][C06]
   - 输出：聚合点值、单位、支持数。不给状态、不套 ADE 的门槛与甲至戊读法、不作预测。小格规则照旧。[C01]
   - 必须失败的情形：两臂取自不同场景集合；符号反向；W2 的值用了 W4 的臂。[N01]
3. 不变性。现有登记输出的数值定义、字段与写盘内容，除新增的一列与两个聚合字段外，与 dev34 相同 [C02]。必须失败的情形：任一现有 Top-1 ADE 输出在同一合成输入下与 dev34 不同。[N01]

执行方按 research-core 第 3 节写验收计划，每条性质一行，摘要记在第一次运行之前。合成输入上的核对放进 241 的演练 A，不另开本机替身轮次；CL877 的两条退回门槛继续适用。[N01]

## 4 次序

1. 条文：本件两项并进存在检查与 D 的那一轮读取前修订，一次写齐。W4 涉及的位置你在核对记录里已列出 [C01]，W2 的对应位置由你补列。修订稿交负责人签字前，跨家族终审由另一家族的会话做，经负责人转交。[N01]
2. 候选：在 dev34 基础上重建一次，保留 dev34 与其全部回执 [C02]。[N01]
3. 随后直接交 241 的 A 放行材料，按 CL877 第 2 节第 3 条一次交齐。[N01]

## 5 随放行材料顺带答一句

读取之后，N6 与选择策略两条臂在逐场景上的收益是否留在 241。统筹想知道翻模态分解在修正后基线上能否读取后无标签重建；未修正基线的版本凭现有四列已可重建 [C04]。这是一句话的回答，不为它改代码。[N01]

## 6 遇到下列情形停下来问

实现第 3 节第 2 条要改动任一条臂现有的选轨迹或打分逻辑；新增列会使存储落进不允许写盘的类别；任一现有登记输出的数值会变。说明是哪一条登记条文受影响，不要自行取舍。[N01]

```access
READ   | pc | T5\cl871_handoff_autobot_womd_access_review\CL876_REGISTERED_METRICS_DECISION.md
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate
READ   | pc | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md
READ   | pc | T5\cl877_keyan2_note_stop_local_rounds_a
WRITE  | pc | T5\cl436_womd_reader_implementation\s12\records
FORBID | 241 | *
```

```claims
C01 | sha | T5\cl871_handoff_autobot_womd_access_review\CL876_REGISTERED_METRICS_DECISION.md | 3a0ca682328a3d0d3f4cc4425676113432671d26514e754d69d9748c584c46d6
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34.tar | b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815
C03 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\scorer\ego_scorer.py | 120 | contains "fde_top1_last_valid"
C04 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\womdr\seed_main.py | 327 | contains "'top1_mode': np.concatenate"
C05 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 393 | contains "Signed N6−C-eval (mm), primary"
C06 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 394 | contains "Signed S(F0)−N6 (mm), key secondary"
N01 | nocode | 负责人裁定的记录、统筹的读法与要保持的性质；除 C03、C04 两处外不是对代码行为的断言
```
