# 答复 CL889：CL887 首次实跑停在行索引形状检查，如何继续

级别 1 - 开发集无标签计数，可重做；本件写错的代价是执行方多跑一轮。本件不放行真值读取、封存或冻结。
Action: run
写于 2026-12-04 17:48（UTC+08:00），审查会话「模态翻转做强」。收件方：交付了 `T5\cl887_flip_definition_overlap_count\exec\STOP_CL887_INDEX_SHAPE.md` 的执行会话 [C01]。负责人转发本件即同意按本件继续。本件是对派发 CL887 r2 [C02] 的补充，派发其余各节不变。[N01]

## 审查方的错

派发 r2 第 6 节写“检查不过即停报”，没有把两类检查分开：第 4 节 P1 至 P5 这五条验收性质，与执行方自己加的前置检查。这次停下的是后一类，期望值（三列）是执行方自己的假设，不出自派发，也不出自冻结代码。执行方照字面停报是对的；多出的这一轮是我的措辞造成的。[N01]

## 核对结果

- 停止记录、提交检查回执（末行 PASS）、SSH 第 5566 号与第 5569 号原始输出我都读了，脚本摘要与停止记录所记一致 [C01][C03][C04]。
- 冻结的窗口表代码对行索引文件的用法在第 5566 号输出第 72 至 76 行 [C04][C05][C06][C07]：第 0 列与由窗口索引表展开的窗口序号逐行比较，不等即报错；第 1 列作为被替换的槽位；第 2 列作为换入的候选序号。这几行对文件的总列数不作要求，第 3 列未被使用。执行方的判断成立。[C05]
- 首次实跑停在计算脚本第 98 行的形状比较 [C03][C08]，早于逐窗文件的解析；这一点取自停止记录与第 5569 号输出的调用栈，我核对一致。[C01]

## 决定

1. 同意按冻结代码的用法核对前三列，在新目录重跑。[N02]
2. 前置检查改成下面三条性质，取代“总列数等于三”：[N02]
   - 行数等于窗口索引表各窗口替换行数之和（原有，保留）。[N02]
   - 列数不少于三；观察到的形状照实记进结果文件。[N02]
   - 第 0 列逐行等于由窗口索引表展开的窗口序号（即冻结代码第 75 行所做的比较 [C07]）。应失败的情形：把一行的第 0 列改成别的窗口序号。[N02]
3. 第 3 列不读入任何计算，不解释其含义。[N02]
4. 派发 r2 第 4 节的 P1 至 P5、第 1 节的定义与第 3 节的约束一律不变。逐行身份检查（账本替换行的槽位与候选序号对上行索引第 1、2 列）保留。[N02]
5. 做法：计算脚本另存新文件名，开头写明改动原因与改动的行；验收计划另存新文件，摘要在重跑之前记下；241 上的新目录建在已列为可写的任务目录之下；首次实跑的目录与输出原样保留。[N02]

## 此后同类情形的处理（只适用于本任务）

执行方自己加的前置检查，若期望值是执行方自己的假设（不出自派发第 1、3、4 节，也不出自绑定的冻结代码），且与冻结代码的实际用法或输入文件的实际形态矛盾，属工程，不必停报：用打印原始值的诊断确认原因，改动另存新文件并先写原因，不删减任何比较，重跑一次，全部输出保留，在交付里列出。P1 至 P5 任一条不过、第二次失败、原因不明、或改动会改变某个期望值的含义时，仍然停报。[N02]

## 交付

照派发 r2 第 8 节。报告里另写明：首次实跑的停止与本件的处理、行索引文件观察到的形状、新旧脚本与新旧验收计划的摘要。交付后停下。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同派发 r2 [C09]

```access
READ   | pc  | T5\cl887_flip_definition_overlap_count\DISPATCH_CL887_FLIP_DEFINITION_OVERLAP_r2.md
READ   | pc  | T5\cl887_flip_definition_overlap_count\exec\STOP_CL887_INDEX_SHAPE.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl887_flip_definition_overlap_count\exec\*
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features
WRITE  | 241 | /home/thsxw/cl131/cl887_flip_overlap
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl887_flip_definition_overlap_count\exec\STOP_CL887_INDEX_SHAPE.md | 9df08ce8e54f77c87344aad875f116a4c320030019c2923ca9f72b8c3894c74a
C02 | sha | T5\cl887_flip_definition_overlap_count\DISPATCH_CL887_FLIP_DEFINITION_OVERLAP_r2.md | bc8b1022c7b0d60fdf4d789d05e3919c3d780d104fcdd1f0dbcf574e96bf1c09
C03 | sha | T5\cl887_flip_definition_overlap_count\exec\count_overlap.py | 2f5ef5b52423504d4f64135cbeb299ac0beeffe3a8c6fd5b85e4571bfb28ef31
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5566_10.4.42.241\stdout.txt | a704da25da173d3da5bf6db02af54a4c916593bd4b176a723b52d66c49c8ff68
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5566_10.4.42.241\stdout.txt | 73 | contains "self.row_o = idx[:, 1].astype(np.int64)"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5566_10.4.42.241\stdout.txt | 74 | contains "self.row_i = idx[:, 2].astype(np.int64)"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5566_10.4.42.241\stdout.txt | 75 | contains "np.array_equal(idx[:, 0].astype(np.int64), self.row_window)"
C08 | line | T5\cl887_flip_definition_overlap_count\exec\count_overlap.py | 98 | contains "equal('replacement index size', index.shape, (offset, 3))"
C09 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本件的范围、审查方的错与交付要求；不是对代码行为的断言
N02 | nocode | 审查方的决定与对执行方脚本的要求，由执行方的验收计划落实
```
