# 把关记录 CL966 B 段：开发集标签表读取一次，D2 结果审定，请负责人签字

Tier 1 - 读取已经发生；本件是对其产出的把关与读法，写错的代价是 7b 凭据第 2 项的审定记录与论文披露句建在没核过的数上；恢复途径是按本件所列已取回文件重核（F1 一步可在本机重算，不需再读标签）。
Action: none
写于 2026-12-05 18:02，会话「留出线7b」。对象：`REPORT_CL966_SEGMENT_B.md` [C01]，回执 PASS [C02]；授权文件补充 02 [C03]，设计页 [C04]。[N01]

## 1 核对表（对取回的原始文件，不是对报告的转述）

| 项 | 来源 | 结果 |
|---|---|---|
| 一次读取、两步都返回 0 | 取回的 `rc` [C05] | `s1=0 s2=0` |
| 开表时四个数组的摘要 | 取回的 `run_record.json` 与 CL231 `CONFIG.json` 的 `label_header`，本会话脚本逐个比较 [C06][C07] | 四个相同，`synthetic` 为 False |
| P1 比较器 | 取回的 `compare.json` [C08] | 16 行全过，最大差 0.0 |
| P7 内部检查 | 取回的 `internal_check.json` [C09] | 16 行全过 |
| 日级表 | 取回的 `day_table.csv` [C10] | 在；摘要见声明块 |
| F1 结果 | 取回的 `f1_summary.csv` [C11] | 16 行（3 个系统与三系统均值 × 4 个 θ），无 NA；报告第 3 节的表与该文件相符（三系统均值四行我逐个对过）|
| P2 至 P5、P6 | 报告第 2 节 [C01] | 执行方的验收输出，原始行在 `verdict_b_1.txt`，本会话没有逐行展开，未核 |
| 访问日志第 67 条 | 报告第 1 节第 3 步 [C01] | 日志本身我不打开（交接规则 B），执行方记了追加前后摘要与末条编号，未核 |

## 2 执行方提出的三处

1. 日志路径：`cl149_seed2_usability_gate` 下的开发集真值访问日志是对的，CL231 的第 26 至 29 条也记在那里 [C12]。我的补充 02 与原派发都没写路径，是我的疏漏；以后这类派发写明路径。[N01]
2. CL286 N 演练期间不追加的规则：它管的是 CL286 N 演练运行期间。CL286 这条线 12-03 已经结束，本次追加不受它约束。[N01]
3. 在 CL231 `results\` 下的一次 `grep -r`：在授权读取范围内，命中的是解锁文件里记的表头摘要，不是标签表，接受。[N01]

## 3 结果的读法（只到证据能支撑的范围）

- 三系统均值这一层（登记报告留出集主量时用的层）：车辆方差比 0.918 至 1.194，日期方差比 0.810 至 1.052 [C11]；换成标准误之比，车辆重抽相对车日重抽在 0.958 至 1.093 之间，日期重抽在 0.900 至 1.026 之间（Claude Science 运行 run_4b62rmn5x2n8egv4h6z9s6gqfz）。也就是说，在这份开发集和这个重抽设计下，按字面车辆或日期整簇重抽，四个 θ 三系统均值的标准误比按车日重抽最多大约 9%。[N02]
- 单个系统这一层分散得多：0.212 至 1.548 [C11]。s20261006 的 θ1、θ2 车辆方差比约 1.5，标准误约大 24%；同一系统 θ3 只有 0.21。车辆簇只有十几个，单系统的方差比本身波动大；F1 规格也写明它不能读成纯聚类效应 [C13]。[N02]
- 不能做的推论：这些是开发集的数，不能直接搬到留出集。留出集每个车日只有一段录制，车辆数与日期数在 7b 之前不知道。登记写明，无论 D2 结果如何，正式总体推断都保持关闭 [C14]。[N02]
- 论文里可写的句子（草稿，按设计页第 1 条）：在 40 个开发车日上，按字面车辆（日期）整簇重抽相对按车日重抽，四个 θ 三系统均值的描述性方差比在 0.92 至 1.19（0.81 至 1.05）之间；单系统层面更分散。留出集的日级带没有计入车辆与日期依赖。全部车辆结果附 Boston 只有一辆车的固定披露 [C15]。[N02]

## 4 与设计页封存概率的对照

设计页封存了：正对照通过且方差比有限 0.85，至少一个 θ 的三系统均值车辆方差比大于 1 为 0.65 [C04]。观察：两条都发生（θ3、θ4 的三系统均值车辆方差比大于 1）[C11]。已在 CALIBRATION.md 加一行。[N01]

## 5 请负责人

1. 签字：D2 的执行与审定记录（7b 凭据第 2 项）以本件、B 段报告与取回文件为准 [C16]。[N01]
2. 确认“三系统均值”这一范围：它是本会话加的 [C17]，结果已照算；我的建议是保留，因为留出集主量就是三系统均值。[N01]

```claims
C01 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\REPORT_CL966_SEGMENT_B.md | e7b3213f1dd71f186d4d4be21ed58586b88a0c0e2847263127b081106d9336b5
C02 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\CLAIMS_REPORT_CL966_SEGMENT_B_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl966_heldout7b_d2_dev_dependence\SUPPLEMENT_02_CL966_STEP2_SEGMENT_B.md | 65c1c527240b2f27d621c006a5232e52e3a60e77600f6b57f62d405859e47abd
C04 | sha | T5\cl966_heldout7b_d2_dev_dependence\DESIGN_D2_DEV_DEPENDENCE_20261205.md | c019de96093cca69d03d1139027946a417ac9439b3cb5bb0a2094db9e84366b5
C05 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b\b_real\rc | bb2947655cf6ac476311ad82e35bfe871a63362863f1d6a7f242779c838e595c
C06 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b\b_real\s1\run_record.json | ce16b197d4ffe505c1abac24a040abeb3fead485b581dac2adc15cfb3bada800
C07 | sha | T5\cl231_policy_stage_real_run\results\runs\own\CONFIG.json | b21ff536a89af4bba91791c07f3b20e5d19026baa4cac3ade1923e4b9bd34592
C08 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b\b_real\s1\compare.json | 616ce1ca99ed78c7c7d51040981a2f17f65fc4d5073b2177ccee0bd5d86cc507
C09 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b\b_real\s1\internal_check.json | f52aa25019404bacdb2887b67f7216dff149c6c60153f7f13986e02441696845
C10 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b\b_real\s1\day_table.csv | 27ad18652365ab834d4ca1549e9672b7bfbf01e16e1f07bd4e15fff9d9ae03f8
C11 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b\b_real\s2\f1_summary.csv | 4539f427f11ed36c229d5351923cc050c7676608d985056e1cef8df6d264a24a
C12 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 95 | contains "DEV_TRUTH_ACCESS_LOG.md"
C13 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 43 | contains "不写成「纯聚类效应」"
C14 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 181 | contains "无论结果如何，正式总体推断保持关闭"
C15 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 56 | contains "**固定披露**"
C16 | line | T5\cl93_registration_fill\RULINGS_2026-10-31_1020_C11_C12_C14.md | 11 | contains "必须在 7b 放行及 confirmation 开放前完成并绑定证据、签字"
C17 | line | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 25 | contains "原文没有写三系统均值，这是本会话加的"
N01 | nocode | 把关结论、处置与请求；不是对代码行为的断言
N02 | nocode | 由所引结果文件得出的读法与论文草句，标明范围；不是对代码行为的断言
```
