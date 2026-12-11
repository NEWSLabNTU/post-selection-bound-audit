# 本会话无范围内结果

级别 1 - 写错的代价是登记表漏掉本会话把关过的 AutoBot nuPlan 开发集结果；恢复途径是补交一份新的 RESULT_SOURCES.csv。
Action: none
写于 2026-11-30 15:11，“CL667 与 NDPNet 核查”审查会话（11-27 晚接手第三模型两项，后写 MTR 设计页 r3 至 r6；11-28 08:28 已把设计页交给新会话）。依据：CL804 第 1 步 r2 [C01]。

本会话无范围内结果。

## 本会话负责或把关过的线，都不在第一版范围内

- 第三模型：MTR 设计页草稿 r3 至 r6、确定性偏离并入、NDPNet 航向损失决定与检查点超参数核实。设计与决定文本，模型不是 AutoBot。
- 两份场景库摸查（nuPlan 与 WOMD）、142 只读检查、MTR 在 nuPlan 上先建一批的派发与第 0 步裁定：工程与数据位置，不是结果。
- 241 的 WOMD 正式窗口计数把关：WOMD，不在范围。
- AutoBot 账本装批方式的读码发现 [C02]：代码结构，不是数值结果。

## 考虑过、没有列的两处

1. **nuPlan 开发集逐窗对象数按槽数的计数** [C03]，由本会话的脚本 [C04] 从登记的 7a 逐窗表 [C05] 算出（无标签，不经模型）。没列，理由两条：槽数 31 与 63 两行是为 MTR 定槽数算的，MTR 不在第一版；槽数 14 一行里“有槽外对象的窗口数”与登记的 7a 工具自己的汇总 [C06] 是同一个量，后者是该量的原始出处，属 AutoBot 主线，由产出它的线登记，本会话再列会造成同一量两行 current。槽数 14 时“只在有槽外对象的窗口上取的分位数”是 7a 汇总里没有的另一种口径，但本会话只用它为 MTR 作比较，没有作为 AutoBot 的结果报告过。
2. **AutoBot 开发集账本的动作总数与批数**：本会话 11-28 按读到的装批规则重算过，与噪声对照代码冻结记录的闸 V 一节相同 [C07]。那次重算是对话里的临时命令，没有存成脚本；该数的出处属噪声对照线，由那条线登记。

拿不准、需要登记表负责方定的：若登记表要收“数据描述”类条目（与模型无关、只依赖开发集窗口），上面第 1 处槽数 14 的计数应由 7a 汇总那一行代表，不由本会话的文件代表。

```claims
C01 | sha | T5\cl804_results_register\INSTRUCTION_STEP1_RESULT_SOURCES_r2.md | a25576ba8d24dda8609d989df0f2b44b2d0ca1e1dc3c84be0458bbaceda3a6ea
C02 | sha | T5\cl681_autobot_batch_layout_and_womd_counts_gate\FINDINGS_CL681_BATCH_LAYOUT_AND_GATE_WOMD_COUNTS.md | 169370fb73150b0ae9144ff75125f553abe1a31cd9f1de42a888564f6d46eeda
C03 | sha | T5\cl665_third_model_142_checks_and_ndpnet\DEV_WINDOW_COUNTS_BY_K_run2.txt | 1f4cb639cdc6a4e2cc948fdde6f6e23ad1c775bbae02324312e1e16d3bd8f3e2
C04 | sha | T5\cl665_third_model_142_checks_and_ndpnet\dev_window_counts_by_K_cl664.py | 085ff4d723d155cf82f844e3b13f698c6da10ea9f3b7ea50b72ac5e4cd57e2e1
C05 | sha | T5\cl135_seed2_formal_labelfree\results\sevena\out\window_details_dev_all_scoring_ego.csv | 46241fb10578f1acacb24d0e14b6461ae1bd2f30ad8e78e07aeef648264ad1f6
C06 | output | T5\cl135_seed2_formal_labelfree\results\sevena\out\seven_a_dev_all_scoring_ego\seven_a_summary.json | regex "windows_legal_swap": 2455 | exactly 1
C07 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 275 | contains "2,915 窗、14,828 批、1,688,922 个动作"
```
