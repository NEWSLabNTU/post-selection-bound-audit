# 把关记录 CL1016：CL1005 AutoBot 多对象开发集补充分析；NDPNet 08 正式账本的排卡核查 [C01][C02]

Tier 1 - 判错的代价是把一个只能读出“未定”的构造原样用在 WOMD 与留出集那两次只开一次的标签访问上，或把 NDPNet 08 账本排到要重新移植的机器上；恢复途径：本件不放行任何运行，读法改动与排卡另请负责人定 [N01]。
Action: none
写于 2026-12-11 18:16，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

SUPERSEDED-OK SERVER_WORK_TO_1229_20261211.md 更正件 CORR01 只更正首小时共卡那一句，本件引用的 S6 行未变 [N01]

## 1 CL1005 核对表

| 项 | 原件 | 结果 |
|---|---|---|
| 报告与目录清单 | 报告 [C01]，75 行清单 [C03] | 清单逐行核对，无失败 [N01] |
| 设计页摘要 | 设计页 [C04] | 与报告所写一致 [N01] |
| 报告数值与 SUMMARY.json | SUMMARY [C05] | 主读数、S_k − S(F0)、增量、敏感性臂、事后比值都由我用 Claude Science 从 SUMMARY 读出，与报告一致；三系统均值等于三个系统点值的算术平均 [N01] |
| 读法套用 | 设计页读法 [C06]；状态表 [C07] | 没有甲；三个 k 的带上端都高于 Δ；所以读为“未定”，套用正确 [N01] |
| 同一运行重建的 S(F0) − N6 | CL259 存档 [C08] | 点值与带的两端都和 CL259 的 K6 逐位相同。这是本次聚合与带计算的阳性对照 [N01] |
| 运行检查 | RUN_CHECKS [C09] | 没有为假的标志；三颗的空供体池窗口都是 0 [N01] |
| avg_tree 的改动 | 本线代码 [C10] | 真实运行的三系统平均里，没有一个叶子取到缺值。缺的键全是带均值字典的子键，原版 avg_tree 对它们也一样跳过。所以这项改动没有改变任何真实输出 [N01] |
| BLAS 线程改回 4 | 报告第 6 节 [C01] | 与 CL253、CL259 一致，属工程问题；改后回归逐位通过 [N01] |
| 访问记录第 84 条 | 访问记录（只核摘要） | 现文件的前 388,831 字节等于第 84 条开启时的摘要；前 392,735 字节等于 CL1015 的快照摘要。第 84 条的结束记录在文件末尾 [N01] |

## 2 结果的读法（我的分析）

- **登记读法只能落在“未定”，这一点在设计时就已注定。** k = 1 的锚点 S(F0) − N6 在 CL259 里已是乙，带上端高于 Δ [C08]。主读数要读出“阴性”，三个 k 的带上端都得低于 Δ [C06]；这只有在多对象明显不如单次时才可能发生。设计页却给“阴性”定了 0.50 的事先概率 [C11]。这是 12-11 设计页的分辨力缺陷，不是执行问题 [N01]。
- **真正回答“多对象是否多出东西”的是 S_k − S(F0)。** 三个 k 的点值是 −0.070、+0.071、−0.046，带分别为 [−1.598, +1.458]、[−1.773, +1.914]、[−2.441, +2.348]，两端都落在 ±Δ（Δ = 3.185）之内。按状态表这是丁 [C07]。结论：在 AutoBot nuPlan 开发集上，决策时的多对象选择相对单次选择没有多出 Δ 量级的收益，也没有少掉 Δ 量级的收益 [N01]。
- **边界：**
  - 这是探索性的补充分析，S_k − S(F0) 也不是设计页登记的主读数；
  - 按种子看，20261008 在 k = 5 只有 +0.923，另两颗是 +3.763 和 +2.680，种子之间差异不小 [C05]；
  - 敏感性臂按 k 重调参后也没有高出 Δ，所以“没按 k 调参”这个解释被挡住了 [N01]。
- **事后与安慰剂：** H_k ÷ H_1 是 1.11、1.16、1.20，事后空间随 k 变大；H′_k ÷ H_k 从 0.78 升到 0.81，多出来的事后空间大多用供体的误差也拿得到。这符合设计页第 4 节的对立解释“事后量来自在更多候选里取最大” [N01]。
- **多删除，对应 Beyond Accuracy 的做法：** 按本窗真实收益删前 k 个，得 +36.6 到 +42.7 mm；按供体误差排序只有 +4.7 到 +2.9 mm；随机删为负。所以底部 k 个的大收益依赖本窗自己的未来 [N01]。
- **可加近似：** 决策时臂的收益差中位接近 0，Pearson 在 0.83 到 0.89 之间。但事后臂上可加近似系统性高估，均值 +12.8 到 +27.1 mm。所以事后量必须报真实前向值，不能报可加值 [N01]。

## 3 对 WOMD 与留出集的建议（待负责人定）

- **我的决定与做法：** 在 WOMD、留出集各自开标签之前修订设计页的读法。把 S_k − S(F0) 列为并列主读数，判据定为“三个 k 的带两端都落在 ±Δ 之内，才写‘多对象不比单次多出收益’”；原 S_k − N6 读法保留不动。修订稿写明它是看过开发集结果之后才加的 [N01]。
- **理由：**
  - 原读法能不能读出“阴性”，取决于各集 S(F0) − N6 的带，而不是多对象本身；
  - S_k − S(F0) 直接回答设计页第 1 节问的那个问题 [C04]；
  - 这两个集合的标签都还没开，此时改是事前改，不算事后挑读法 [N01]。
- **主要风险，以及什么会改变我的判断：** 修订是看过开发集之后做的。如果开 WOMD 标签之前，就核到 WOMD 的 S(F0) − N6 带上端已低于 Δ，原读法在 WOMD 上本身就有分辨力，修订只作为补充 [N01]。
- **不选的另一种：** 不改读法，照原设计跑。代价是两次只开一次的标签访问，大概率只换来“未定” [N01]。

## 4 NDPNet 08 正式账本：有没有安排（只据文件）

- **没有安排。** 12-11 的交接件写的是 NDPNet 08 “不自动上 08 正式账本” [C12]；NDPNet/DenseTNT 执行会话 15:27 的清单把三颗主账本的机器写成“不确定，待统筹定” [C13]。
- **那份清单对 06、07 的描述与实况不符：**
  - NDPNet 06 正式账本在 243 的 RTX 5090 上跑完：12-09 17:26 开始，12-11 16:10 回读完成，退出 0 [C14][C15][C16]；
  - 07 正式账本在 243 上还在写，17:48 时为 1,803/5,858 窗 [C17]；
  - 交接件也记了这两本账本在 243 [C18]。
  所以执行会话说的“NDPNet 没有主账本可比”与实况不符 [N01]。
- **用时（推断）：**
  - 06 整本约 46.7 小时，其中一段与 07 同卡并跑；
  - 07 在 06 结束后的 16:18–17:48，每小时约 54,000 个动作；06 结束前的 12:18–15:48，每小时约 76,600 个。06 结束后 07 并没有变快，可见同卡并跑不是 243 上的瓶颈 [N01]。

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\REPORT_CL1005.md | 1f5297c60e7d39cdf4070401078d9e9e4eba056d5900b48c8004e98d0b0dfaa5
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211.md | ce4c95e2d0eae0f8ec852ac109344eaf1d2402cfa4f03d9da36e1474126a9924
C03 | sha | T5\cl1005_multi_object_autobot_dev\SHA256SUMS_CL1005.txt | f92d1b503d4f772574bb229011dbea2814705bb711517b4802a2e5c644a71586
C04 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C05 | sha | T5\cl1005_multi_object_autobot_dev\results\real\out\SUMMARY.json | 20fb218956715a64ae06853da2bc9c0a8c6e8b81d7a58a66dde57dd7fcf4cd34
C06 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 28 | contains "阳性：任一 k 的状态为甲"
C07 | line | T5\cl1005_multi_object_autobot_dev\code\cl253_core.py | 201 | contains "return 'ding' if high < delta else 'wu'"
C08 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 27 | contains "+2.501 [+0.630, +4.373]"
C09 | sha | T5\cl1005_multi_object_autobot_dev\results\real\out\RUN_CHECKS.json | fbae9ba89fdbffac94947ee6920f0c6975851a805a3e1dd08ff21ef1f688c69f
C10 | line | T5\cl1005_multi_object_autobot_dev\code\cl1005_run.py | 53 | contains "def avg_tree(rep, per):"
C11 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 56 | contains "0.50 / 0.55 / 0.50"
C12 | line | T5\cl1003_handoff_keyan_6\HANDOFF_CLAUDE_RESUME_20261211_R2.md | 32 | contains "不自动上 08 正式账本"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211.md | 32 | contains "不确定，待统筹定"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6805_10.4.42.243\stdout.txt | 13 | contains "NDP06_FORMAL_START 2026-12-09T17:26:36+08:00"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6805_10.4.42.243\stdout.txt | 16 | contains "NDP06_FORMAL_READBACK_COMPLETE 2026-12-11T16:10:04+08:00"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6805_10.4.42.243\stdout.txt | 2 | contains "EXIT 0"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6817_10.4.42.243\stdout.txt | 6 | contains "windows=1803"
C18 | line | T5\cl1003_handoff_keyan_6\HANDOFF_CLAUDE_RESUME_20261211_R2.md | 34 | contains "NDPNet 06 正式账本 / 243"
N01 | nocode | coordinator's gate of an exploratory dev analysis and a placement check; my reading, recomputation in Claude Science and recommendations
```
