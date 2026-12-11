# CL804 第 1 步：CL683 模态身份与装批评估 会话的结果源文件说明

级别 1 - 写错的代价是登记表指向不对的数；恢复途径是登记表由脚本按定位重读，可随时重核。
Action: read-only
写于 2026-11-30 15:14，CL683 模态身份与装批评估 会话（写出设计页 r7 的审查会话）。依据：第 1 步指令 r2 [C01]。写入目标：本目录。

## 1 列了什么

共 3 行 [C02]，都出自 CL684 这条线：AutoBot 开发集正式账本的装批方式（每个窗口的动作排成一列、原始输入在最前、批大小 128、批不跨窗口）在 nuPlan 开发集上的计数核对。

- CL683M-001（核对）：按这种装批从逐窗对象数重建的窗数、批数、动作数，与噪声对照代码冻结记录里三颗种子的读数是否逐数相同。脚本里比对的那一行 [C03]，原始输出 [C04]。
- CL683M-002（描述）：与本窗原始输入不在同一批的动作个数 [C05]，即每窗第 128 个动作之后的部分 [C06]。
- CL683M-003（描述）：动作数多于一批的窗口个数 [C07][C08]。

每窗动作数的算式 [C09] 对应账本工具的动作枚举：原始输入一个 [C10]，每个占用槽一个删除 [C11]，每个占用槽乘每个候选一个替换 [C12]。占用槽数在有槽外对象时等于 14、无槽外对象时候选数为 0，所以替换数与算式里的 14 乘槽外对象数相等；CL683M-001的逐数相同就是这一点的实测（推断与实测的分工照此）。每一行我都在原始输出的定位处看到了那个数，并用定位里的正则重读过一遍。

## 2 填写上的两处说明

- **seed 列写 `pooled`。** 这三个数只由逐窗对象数与批大小决定，不随种子变；CL683M-001比对的是三颗种子共同的记录。照指令的可选写法填了 `pooled`。
- **gate_ref 写 `none`。** 这些数没有经过一份单独的把关记录接受；它们写在设计页 r7 第 8.3 节 [C13] 与台账 11-28 08:40 条里，供数值偏差这条竞争解释使用。若负责人认为应指向设计页，改这一列即可。

## 3 没列的及原因

- 同一份输出里 31 槽的各行：对应 MTR 与 Wayformer，不在第一版范围。
- WOMD 的各行、WOMD 账本头的批大小核对：WOMD 不在范围。
- MTR 先建一批的把关（CL707）、地图段数与覆盖距离：MTR，不在范围。
- 本会话没有产出 AutoBot 开发集上的打分、策略、对照或稳健性读数。

## 4 拿不准的

无。

```claims
C01 | sha | T5\cl804_results_register\INSTRUCTION_STEP1_RESULT_SOURCES_r2.md | a25576ba8d24dda8609d989df0f2b44b2d0ca1e1dc3c84be0458bbaceda3a6ea
C02 | sha | T5\cl804_results_register\sources\CL683 模态身份与装批评估\RESULT_SOURCES.csv | a94ea07f6a466fde01488006206c2bb323eb7a4166c575f2a1e689619e66b6ba
C03 | line | T5\cl684_design_r7_section8\count_forwards_cl684.py | 28 | contains "print('NUPLAN_DEV reference from CODE_FREEZE_CL286.md:275'"
C04 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex NUPLAN_DEV reference from CODE_FREEZE_CL286\.md:275 \[2915, 14828, 1688922\] equal True | exactly 1
C05 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex NUPLAN_DEV K=14 batch=128 .*"actions_not_in_first_batch": 1382526 | exactly 1
C06 | line | T5\cl684_design_r7_section8\count_forwards_cl684.py | 14 | contains "actions_not_in_first_batch=sum(max(a - batch, 0) for a in per),"
C07 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex NUPLAN_DEV K=14 batch=128 .*"windows_more_than_one_batch": 2200 | exactly 1
C08 | line | T5\cl684_design_r7_section8\count_forwards_cl684.py | 13 | contains "windows_more_than_one_batch=sum(a > batch for a in per),"
C09 | line | T5\cl684_design_r7_section8\count_forwards_cl684.py | 9 | contains "per = [1 + o + K * l for o, l in zip(occ, L)]"
C10 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 31 | contains "acts = [(A_S0, -1, -1)]"
C11 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 32 | contains "acts += [(A_DEL, o, -1) for o in range(1, nv)]"
C12 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 36 | contains "acts += [(A_REP, o, i) for o in range(1, nv) for i in range(len(cand_ids))]"
C13 | sha | T5\cl684_design_r7_section8\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r7.md | 06e6827c97d2f44100fe6650a7784ce4b6f111bc2d0934f303039e8aa7b9d356
```
