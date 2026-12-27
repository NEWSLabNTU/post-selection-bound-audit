# CL1056 合成正对照交回

Tier 1 - 判错的代价：把构造混合误报为接线故障，或把本机通过误当作正式读取通过；恢复途径：保留两轮证据，可单独复核 [N01]。
Action: none
Kind: disclosure

本机正交构造四个情形通过。首轮停止不改；正式联合入口与生产条件仍在本件证明范围之外 [C01][C02][C05][C19][C20][C22][C24][C26]。

## 首轮额外收益的来源

- [C02][C06][C07][C15][C18] 旧生成器、检查器摘要核对后另存只加打印。两幅的 W4/W2 与首轮逐值一致，诊断高幅仍按原判据退出。
- [C07][C41][C42][C43][C44] 高幅 S 为 605.982 mm：C-eval 0.190 mm，选中替换相对原预测增益 89.381 mm，外折残差计分的交互项 516.410 mm。原始菜单无噪最佳为 554.995 mm [C45]，与 S 不是同一口径。逐窗复算对齐到浮点舍入误差。
- [C07][C46][C47] 低速负向最明显：所选动作相对原预测净增益为 -309.058 mm，改在校正残差上计分后增益 1809.025 mm；加回该组 C-eval 后，S 总收益为 564.017 mm [C48]。不是臂符号改变。
- [C06][C07] 每幅的原始回执逐组记录 CE/N6/S、无噪理想路径收益、菜单最优、选槽计数、弃权和残差交互。

## 正交合成复核

- Q1：四次共用同一合成窗、折和动作库，摘要一致、单独退出成功 [C19][C20][C21][C22][C23][C24][C25][C26][C27]。
- Q2：P1 方向和基线偏移在 y，替换只走 x，P2 植在替换轴。事前独立无噪计算：允许弃权时，原菜单能拿的最大非负增益为 0.0 [C49]；把一个替换移到信号轴即被拒 [C03][C04][C13][C14][C16][C17]。
- Q3：原判据不变。P0 的 W4 下界为负；P1 两幅 W4 下界为正、W2 为负，W4 随幅度增大；P2 的 W2 下界为正 [C03][C08][C09][C10][C11][C40]。

| 情形 | W4 点值、下界（mm） | W2 点值、需要的下界（mm） | 理想收益恢复比例 |
|---|---|---|---|
| P0 [C08][C34][C40] | 近零、下界为负 | 近零 | 0.999992 |
| P1a [C28][C29][C35][C38] | 285.002、278.726 | −285.002 | 0.574326 |
| P1b [C30][C31][C36][C39] | 570.677、558.063 | −570.677 | 0.573004 |
| P2 [C11][C32][C33][C37] | 见原始输出 | 382.184、365.339 | 0.888383 |

- Q4：四个情形均执行 A1/A2 对调与 A4 反向计算。P1 的 A1/A4 翻坏 W4；A2 分别对负向 P1、正向 P2 产生相反判定。P0 仅诊断。A1/A2 仍在对比调用处注入，不证明生产联合输出 [C03][C08][C09][C10][C11][C12]。
- Q5：下表是各组无噪植入路径收益减 N6 总收益。P2 仍列 N6 差额作诊断，不与 P2 取 S 的恢复比例混算。不设新门槛 [C08][C09][C10][C11][C12]。

| 速度×符号（单位 mm） | P0 | P1a | P1b | P2 |
|---|---:|---:|---:|---:|
| 低速正 [C08][C09][C10][C11][C50][C51][C52][C53] | 0.002 | 2.093 | 2.093 | 453.306 |
| 低速负 [C08][C09][C10][C11][C54][C55][C56][C57] | 0.003 | 793.243 | 1599.781 | 453.791 |
| 高速正 [C08][C09][C10][C11][C58][C59][C60][C61] | 0.002 | 0.002 | 0.002 | 456.124 |
| 高速负 [C08][C09][C10][C11][C62][C63][C64][C65] | 0.002 | 47.925 | 96.213 | 457.526 |

[C09][C10][C11] P1 差额主要来自低速负向组：N6 增量抵回部分负的外折基线收益，末值仍为负。高速负向有次要差额，正向组基本追回；P2 植入菜单轴，N6 与 C-eval 接近，主要是 S 获益。

记录：首稿拒绝仅涉诊断数字、分组数字和结论行的标注；本版补绑定，旧回执保留，未更改计算、判据或观察结果 [C03][N01]。

阅读范围：补充、首轮报告、诊断与正交构造原始回执。仅本机代表种子与几何视图。未连服务器，未开真值、留出、封存数据或确认集，未做生产三种子联合回放、未放行读取 [C01][C02][C03][N01]。

```claims
C01 | sha | T5\cl1056_supp_cl1053_p1_construction\SUPP01_CL1053_P1_CONSTRUCTION.md | b7a0b3a89133136a12af991aee8a379865e805b60e924eaa2e8a97b2aa4af8c3
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\REPORT_CL1053_PC_STOP_R3.md | 8dbc3132303d2c16f1ae1e98316032c47fbf3f397971a9055f541fd788e88de4
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\ACCEPTANCE_CL1056.md | 330630ec7806700b6a820c6da6b2c8edb1ae94c4129e36219afe10a51dfcc37a
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\before_run.txt | f92310ea725fcb30df6a7a6332f0f611a09da327ff5dc1fbf3ccf4c81d457c1a
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\suite_exit.txt | 6953ab7eab272fe662a6466d420ebed9b192313593a5d6be3e32ec3ce5962333
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1a.stdout.txt | d7aed9937c18fb890ff2120baf654927496c735bb99d0ea200aea9c53080126f
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stdout.txt | 1e8be57b8183991dcb77851ad7dc2ea3571c22ed42b8c04ab166bd02d4a470b1
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P0.stdout.txt | 533f0a4aa9c2b55610e8086c377ee183b1cae07da833a3c9ece663284e11b66e
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.stdout.txt | 45c3a46eec95bb8fccc22135ccf1d41bc6cddd596e60f70809c503822ef464bd
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.stdout.txt | 3736d1ead6e3e9e5953419512bbd48ca5d6604ea04a7b3107341bf54c5bae3a9
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P2.stdout.txt | daa18ba6ba3d4c33bb8f2c7fe8fbda2402637a7b868b2052a309e0d9510a2ca7
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\check.py | 9ed86ca64a748bed4f7a7693acb4690405d530b3a5f63a8771ec499a6c173b94
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\generate.py | 2ebcc5fa849cf4c877085a53bea650c6b410db36d05a7b16338a47b3e6652c9d
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\verify_geometry.py | c28aaf27c1e1e0322080906206045c8dbc5fdefff646f1951ac986d584c462b8
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\diagnose.py | 9e48e9e5a1e86b613f604138be84e72d802a15ec1b8563fc4c394229adb1f44c
C16 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\Q2.stdout.txt | regex ^CL1056_Q2_ORTHOGONAL_PASS$ | exactly 1
C17 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\Q2.stdout.txt | regex ^CL1056_Q2_WRONG_AXIS_REJECTED$ | exactly 1
C18 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.exit.txt | regex ^1$ | exactly 1
C19 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\suite_exit.txt | regex ^CL1056_ORTHOGONAL_COMPLETE 5cd8b268fa7c9c290d8390df2a7a9ac238d670b44ce972d8ee166fb65bda1cb6$ | exactly 1
C20 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P0.exit.txt | regex ^0$ | exactly 1
C21 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P0.stdout.txt | regex ^CL1056_INPUT_ROSTER_SHA 5cd8b268fa7c9c290d8390df2a7a9ac238d670b44ce972d8ee166fb65bda1cb6$ | exactly 1
C22 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.exit.txt | regex ^0$ | exactly 1
C23 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.stdout.txt | regex ^CL1056_INPUT_ROSTER_SHA 5cd8b268fa7c9c290d8390df2a7a9ac238d670b44ce972d8ee166fb65bda1cb6$ | exactly 1
C24 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.exit.txt | regex ^0$ | exactly 1
C25 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.stdout.txt | regex ^CL1056_INPUT_ROSTER_SHA 5cd8b268fa7c9c290d8390df2a7a9ac238d670b44ce972d8ee166fb65bda1cb6$ | exactly 1
C26 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P2.exit.txt | regex ^0$ | exactly 1
C27 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P2.stdout.txt | regex ^CL1056_INPUT_ROSTER_SHA 5cd8b268fa7c9c290d8390df2a7a9ac238d670b44ce972d8ee166fb65bda1cb6$ | exactly 1
C28 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.json | 1 | "W4": \{"band": \[[-0-9.e]+, [-0-9.e]+\], "mean": (-?[0-9]+(?:\.[0-9]+)?) | 285.002 | point | single
C29 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.json | 1 | "W2": \{"band": \[[-0-9.e]+, [-0-9.e]+\], "mean": (-?[0-9]+(?:\.[0-9]+)?) | -285.002 | point | single
C30 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.json | 1 | "W4": \{"band": \[[-0-9.e]+, [-0-9.e]+\], "mean": (-?[0-9]+(?:\.[0-9]+)?) | 570.677 | point | single
C31 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.json | 1 | "W2": \{"band": \[[-0-9.e]+, [-0-9.e]+\], "mean": (-?[0-9]+(?:\.[0-9]+)?) | -570.677 | point | single
C32 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P2.json | 1 | "W2": \{"band": \[[-0-9.e]+, [-0-9.e]+\], "mean": (-?[0-9]+(?:\.[0-9]+)?) | 382.184 | point | single
C33 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P2.json | 1 | "W2": \{"band": \[(-?[0-9]+(?:\.[0-9]+)?) | 365.339 | point | single
C34 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P0.json | 1 | "ratio": (-?[0-9]+(?:\.[0-9]+)?) | 0.999992 | point | single
C35 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.json | 1 | "ratio": (-?[0-9]+(?:\.[0-9]+)?) | 0.574326 | point | single
C36 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.json | 1 | "ratio": (-?[0-9]+(?:\.[0-9]+)?) | 0.573004 | point | single
C37 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P2.json | 1 | "ratio": (-?[0-9]+(?:\.[0-9]+)?) | 0.888383 | point | single
C38 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.json | 1 | "W4": \{"band": \[(-?[0-9]+(?:\.[0-9]+)?) | 278.726 | point | single
C39 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.json | 1 | "W4": \{"band": \[(-?[0-9]+(?:\.[0-9]+)?) | 558.063 | point | single
C40 | output | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P0.stdout.txt | regex ^CL1053_CASE .*"property_pass": true | exactly 1
C41 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stdout.txt | 20 | "S": (-?[0-9]+(?:\.[0-9]+)?) | 605.982 | point | single
C42 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stdout.txt | 20 | "CE": (-?[0-9]+(?:\.[0-9]+)?) | 0.190 | point | single
C43 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stdout.txt | 20 | "raw": (-?[0-9]+(?:\.[0-9]+)?) | 89.381 | point | single
C44 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stdout.txt | 20 | "interaction": (-?[0-9]+(?:\.[0-9]+)?) | 516.410 | point | single
C45 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stdout.txt | 20 | "weighted_noiseless_best": (-?[0-9]+(?:\.[0-9]+)?) | 554.995 | point | single
C46 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stdout.txt | 17 | "selected_raw": (-?[0-9]+(?:\.[0-9]+)?) | -309.058 | point | single
C47 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stdout.txt | 17 | "selected_residual": (-?[0-9]+(?:\.[0-9]+)?) | 1809.025 | point | single
C48 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\records\P1b.stdout.txt | 17 | "S": (-?[0-9]+(?:\.[0-9]+)?) | 564.017 | point | single
C49 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\Q2.stdout.txt | 1 | max_positive_noiseless_menu_gain (-?[0-9]+(?:\.[0-9]+)?) | 0.0 | point | single
C50 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P0.stdout.txt | 25 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 0.002 | point | single
C51 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.stdout.txt | 17 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 2.093 | point | single
C52 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.stdout.txt | 17 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 2.093 | point | single
C53 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P2.stdout.txt | 17 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 453.306 | point | single
C54 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P0.stdout.txt | 26 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 0.003 | point | single
C55 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.stdout.txt | 18 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 793.243 | point | single
C56 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.stdout.txt | 18 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 1599.781 | point | single
C57 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P2.stdout.txt | 18 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 453.791 | point | single
C58 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P0.stdout.txt | 27 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 0.002 | point | single
C59 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.stdout.txt | 19 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 0.002 | point | single
C60 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.stdout.txt | 19 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 0.002 | point | single
C61 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P2.stdout.txt | 19 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 456.124 | point | single
C62 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P0.stdout.txt | 28 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 0.002 | point | single
C63 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1a.stdout.txt | 20 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 47.925 | point | single
C64 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P1b.stdout.txt | 20 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 96.213 | point | single
C65 | value | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\records\P2.stdout.txt | 20 | "N6_missing": (-?[0-9]+(?:\.[0-9]+)?) | 457.526 | point | single
N01 | nocode | 仅本机合成范围、分解解释和未采取动作
```
