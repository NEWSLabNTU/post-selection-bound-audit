# 交付 CL1081：DenseTNT 在 118 与 133 之间的差出在哪里（已存行上的只读测量）

Tier 1 - 若写错，0.1 m 读数子集能不能放 118 会按错的数定；恢复：两边的行都留着，一分钟内可重跑。

Action: none

时间：2026-12-13 12:22。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1081 [C01]；12-11 那次 95 窗比对的两边行；CL1076 的三颗原生行与 133 主账本的 S0 行。没有前向，没有读标签 [N01]。

## 1. 结论

- **超差多数不在首选模态。** 12-11 的 95 窗共 58,756 行，75 行超过 1e-3 m；其中 57 行的首选模态没有超，18 行的首选模态也超了 [C02]。
- **替换动作（R，53,723 行）里，首选模态超差的有 16 行，约万分之三** [C03]。其余行的首选模态差在 1e-5 m 量级：99.9% 分位是 1.35e-5 m [C03]。
- **一旦超，就跳得大。** 这 16 行首选模态的最大差都在 0.1 m 以上，最大 1.05 m [C03]。按 30 帧平均算，最大 0.369 m [C04]。
- **首选序号没有一行不同** [C05][C06][C07][C08]。
- **全窗原生行：** 首选模态超差的窗，06、07、08 各有 2、7、14 个（每颗 5,858 窗）[C09][C10][C11]。

## 2. 第 1 项：超过 1e-3 m 的行

| 行 | 超差行数 | 首选模态也超 | 首选模态没超 | 最大差就在首选模态 |
|---|---|---|---|---|
| 95 窗，全部动作 [C02] | 75 | 18 | 57 | 1 |
| 其中 R [C12] | 67 | 16 | 51 | 0 |
| 其中 D [C13] | 8 | 2 | 6 | 1 |
| 其中 O [C14]、S0 [C15] | 0 | 0 | 0 | 0 |
| 06 全窗原生行 [C16] | 4 | 2 | 2 | 0 |
| 07 全窗原生行 [C17] | 16 | 7 | 9 | 1 |
| 08 全窗原生行 [C18] | 28 | 14 | 14 | 0 |

- 最大差几乎都出在最后一帧（从 0 数的第 29 帧）；例外是 07 的一行，在第 23 帧 [C02][C16][C17][C18]。
- 逐行清单（窗号、动作键、类别、最大差、模态、帧、是否首选）共 123 行，在 `HOST_DIFF_01_over.csv` [C19][C20]。

## 3. 第 2 项：首选模态前 30 帧的最大绝对差（m）

| 行 | 0.5 | 0.9 | 0.99 | 0.999 | 1 | >1e-3 | >1e-2 | >1e-1 | >1 |
|---|---|---|---|---|---|---|---|---|---|
| 95 窗 R（53,723）[C40] | 1.91e-06 | 6.46e-06 | 9.96e-06 | 1.35e-05 | 1.05 | 16 | 16 | 16 | 1 |
| 95 窗 D（2,469）[C41] | 1.83e-06 | 6.89e-06 | 1.11e-05 | 1.50e-05 | 0.779 | 2 | 2 | 2 | 0 |
| 95 窗 O（2,469）[C42] | 1.76e-06 | 7.62e-06 | 1.14e-05 | 1.30e-05 | 1.45e-05 | 0 | 0 | 0 | 0 |
| 95 窗 S0（95）[C43] | 1.77e-06 | 6.49e-06 | 1.09e-05 | 1.14e-05 | 1.14e-05 | 0 | 0 | 0 | 0 |
| 06 全窗 S0（5,858）[C44] | 1.91e-06 | 7.62e-06 | 1.14e-05 | 1.91e-05 | 0.453 | 2 | 2 | 2 | 0 |
| 07 全窗 S0（5,858）[C45] | 1.96e-06 | 7.62e-06 | 1.52e-05 | 0.0655 | 1.49 | 7 | 7 | 6 | 1 |
| 08 全窗 S0（5,858）[C46] | 1.91e-06 | 7.62e-06 | 1.53e-05 | 0.221 | 0.505 | 14 | 14 | 13 | 0 |

## 4. 第 3 项：首选模态有超差行的窗口

95 窗里有 7 个 [C21]：

| 窗口 | 超差行数 | 该窗总行数 | 类别 | 30 帧平均位移的最大值（m） |
|---|---|---|---|---|
| `5b6e16614f5c47b5` [C60] | 1 | 39 | D | 0.0613 |
| `75c6952d0332413d` [C60] | 1 | 15 | D | 0.3849 |
| `889d2da30b446178` [C60] | 1 | 435 | R | 0.0570 |
| `956403380d72df50` [C60] | 1 | 2574 | R | 0.3688 |
| `c515c71abfe3de14` [C60] | 1 | 962 | R | 0.0432 |
| `e087f8c7979e737f` [C60] | 6 | 2047 | R | 0.0654 |
| `f2d17088c55320dc` [C60] | 7 | 621 | R | 0.0646 |

三颗全窗原生行每窗一行，所以窗数就是行数：2、7、14 [C09][C10][C11]。逐窗见输出文件里 ITEM3_WINDOW 开头的行 [C20]。

## 5. 第 4 项：首选模态逐帧位移取 30 帧平均（m）

| 行 | 0.5 | 0.9 | 0.99 | 0.999 | 1 | >1e-3 | >1e-2 | >1e-1 | >1 |
|---|---|---|---|---|---|---|---|---|---|
| 95 窗 R（53,723）[C50] | 8.36e-07 | 1.95e-06 | 2.75e-06 | 3.30e-06 | 0.369 | 16 | 16 | 1 | 0 |
| 95 窗 D（2,469）[C51] | 7.31e-07 | 1.87e-06 | 3.30e-06 | 4.34e-06 | 0.385 | 2 | 2 | 1 | 0 |
| 95 窗 O（2,469）[C52] | 6.92e-07 | 1.83e-06 | 2.91e-06 | 4.41e-06 | 4.57e-06 | 0 | 0 | 0 | 0 |
| 95 窗 S0（95）[C53] | 6.61e-07 | 1.68e-06 | 2.85e-06 | 3.71e-06 | 3.80e-06 | 0 | 0 | 0 | 0 |
| 06 全窗 S0（5,858）[C54] | 7.65e-07 | 2.08e-06 | 4.03e-06 | 6.74e-06 | 0.15 | 2 | 2 | 1 | 0 |
| 07 全窗 S0（5,858）[C55] | 8.06e-07 | 2.03e-06 | 4.18e-06 | 0.0351 | 0.531 | 7 | 7 | 2 | 0 |
| 08 全窗 S0（5,858）[C56] | 7.20e-07 | 2.12e-06 | 4.62e-06 | 0.0849 | 0.179 | 14 | 14 | 4 | 0 |

## 6. 额外一项（你没有要）：对“每窗取最大收益”的影响有多大上界

- 由三角不等式，不管标签是什么，同一行在两台机器上的首选轨迹误差之差，不超过第 4 项那个平均位移 [N02]。
- 所以每窗 R 行里最大收益的变化，不超过该窗 R 行平均位移的最大值。这个上界对 95 窗取平均是 6.31 mm；超过 1 mm 的窗有 5 个 [C22]。
- 这个数主要来自一个窗：`956403380d72df50`，单窗 368.78 mm [C22][C23]。
- 这是上界，不是估计值。真实影响要看超差的那一行是不是该窗的最大值，这需要标签 [N02]。

## 7. 这些数不能说明什么

- 动作行的数据来自种子 06 的 95 窗 [C05]。07、08 的动作行没有两台机器的对照。原生行上 07、08 的超差窗是 06 的 3.5 倍和 7 倍 [C09][C10][C11]，所以 06 的比例放到 07、08 上可能偏低 [N02]。
- R 行是原生的替换动作，不是加了 0.1 m 扰动的输入。拿它代表正幅 N1 是推断，没有直接量过 [N02]。
- 两边差的不只是显卡：torch、numpy 的版本也不同，这里分不开各占多少 [N02]。
- 若要直接量扰动后的输入：在这 95 窗上用 r4 跑 N1 0.1 m，两台机器各一遍，共 53,723 次前向一遍。这要前向、也要你放行，我没有做 [N02]。

## 8. 怎么核的

- 统计脚本和验收计划的摘要记在第一次运行之前 [C24][C25][C26]。
- 内置对照：在首选模态一个坐标上加 2e-3 m，第 1、2 项各多数到一行，且模态、帧、坐标都报对；加在别的模态，第 1 项多一行、第 2 项不变；首选模态 30 帧 x 全加 2e-3 m，平均位移等于 2e-3 m。四组数据各三个对照都按要求 [C27]。
- 两边的键逐窗相等，行数与应有的相同 [C28]。
- 与旧记录对得上：R 67 行、D 8 行 [C29]。
- 没有自行修理的工程问题；从 118 拉回 12-11 的主臂行一份，摘要两边一致 [C30]。

## 9. 文件

- 输出 `HOST_DIFF_01.txt`、逐行清单 `HOST_DIFF_01_over.csv`、脚本 `measure_host_diff.py`，都在 `host_measure_cl1081\` 下 [C20][C24]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1081_dense_n1_baseline_reading_and_host_measure
READ   | 118 | /home/thsxw/dense_x118_20261211
```

```claims
C01 | sha | T5\cl1081_dense_n1_baseline_reading_and_host_measure\DISPATCH_CL1081_DENSE_N1_BASELINE_AND_HOST_MEASURE.md | 2703490e8d49f9168caee4067032b213bbca30bd3c5bc9a05b6ff034dac8f348
C02 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM1_COUNT fh95_06 ALL \{.rows_over.: 75, .largest_in_first_choice.: 1, .first_choice_over_too.: 18, .only_other_modes.: 57, .steps.: \{.29.: 75\}\}$ | exactly 1
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM2 fh95_06 R first_choice_max_abs \{.rows.: 53723, .quantiles_m.: \{.0\.5.: 1\.9138788047712296e-06, .0\.9.: 6\.457459221564947e-06, .0\.99.: 9\.962500180336018e-06, .0\.999.: 1\.346336705319113e-05, .1\.0.: 1\.05365042761332\}, .over.: \{.0\.001.: 16, .0\.01.: 16, .0\.1.: 16, .1.: 1\}\}$ | exactly 1
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM4 fh95_06 R first_choice_mean_displacement \{.rows.: 53723, .quantiles_m.: \{.0\.5.: 8\.356431606648176e-07, .0\.9.: 1\.953061241512082e-06, .0\.99.: 2\.7487374310825234e-06, .0\.999.: 3\.300818672662667e-06, .1\.0.: 0\.36877966574359283\}, .over.: \{.0\.001.: 16, .0\.01.: 16, .0\.1.: 1, .1.: 0\}\}$ | exactly 1
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^PAIR fh95_06 rows 58756 expected 58756 windows 95 seed 20261006 weight 3483cbf8639b first_choice_differs 0$ | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^PAIR s0_06 rows 5858 expected 5858 windows 5858 seed 20261006 weight 3483cbf8639b first_choice_differs 0$ | exactly 1
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^PAIR s0_07 rows 5858 expected 5858 windows 5858 seed 20261007 weight 9835d5fcee32 first_choice_differs 0$ | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^PAIR s0_08 rows 5858 expected 5858 windows 5858 seed 20261008 weight 205d819a7d18 first_choice_differs 0$ | exactly 1
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM3 s0_06 windows_with_first_choice_over_1e-3 2 of 5858$ | exactly 1
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM3 s0_07 windows_with_first_choice_over_1e-3 7 of 5858$ | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM3 s0_08 windows_with_first_choice_over_1e-3 14 of 5858$ | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM1_COUNT fh95_06 R \{.rows_over.: 67, .largest_in_first_choice.: 0, .first_choice_over_too.: 16, .only_other_modes.: 51, .steps.: \{.29.: 67\}\}$ | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM1_COUNT fh95_06 D \{.rows_over.: 8, .largest_in_first_choice.: 1, .first_choice_over_too.: 2, .only_other_modes.: 6, .steps.: \{.29.: 8\}\}$ | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM1_COUNT fh95_06 O \{.rows_over.: 0, .largest_in_first_choice.: 0, .first_choice_over_too.: 0, .only_other_modes.: 0, .steps.: \{\}\}$ | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM1_COUNT fh95_06 S0 \{.rows_over.: 0, .largest_in_first_choice.: 0, .first_choice_over_too.: 0, .only_other_modes.: 0, .steps.: \{\}\}$ | exactly 1
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM1_COUNT s0_06 ALL \{.rows_over.: 4, .largest_in_first_choice.: 0, .first_choice_over_too.: 2, .only_other_modes.: 2, .steps.: \{.29.: 4\}\}$ | exactly 1
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM1_COUNT s0_07 ALL \{.rows_over.: 16, .largest_in_first_choice.: 1, .first_choice_over_too.: 7, .only_other_modes.: 9, .steps.: \{.23.: 1, .29.: 15\}\}$ | exactly 1
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM1_COUNT s0_08 ALL \{.rows_over.: 28, .largest_in_first_choice.: 0, .first_choice_over_too.: 14, .only_other_modes.: 14, .steps.: \{.29.: 28\}\}$ | exactly 1
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01_over.csv | regex ^\w+_0[678],\w+, | exactly 123
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | 55d9e8112d60a352c864b84a0e151a024ea283bc6d5fd4182daa289f47ef54a6
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM3 fh95_06 windows_with_first_choice_over_1e-3 7 of 95$ | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^EXTRA fh95_06 windows 95 with_R 53 mean_of_window_max_mean_disp_mm 6\.3061 over_windows_with_R_mm 11\.3034 windows_over_1mm 5 largest_mm 368\.78$ | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM3_WINDOW fh95_06 956403380d72df50 rows_over 1 of 2574 kinds \{.R.: 1\} max_mean_disp_m 0\.36878$ | exactly 1
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\measure_host_diff.py | d3da9ea1421ea5d553f237d64d30328fa097876ba371ba1ca983fbf16baf4400
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\ACCEPTANCE_PLAN_CL1081.md | 2841f8d696b5124967bbbfc31b4e61f511fd40eac90a3fc4b4178d8eb4f11d61
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\PLAN_DIGESTS_CL1081_01.txt | 5768c5972d3c857c173874db1a2bc0619de024e02e20410ab9002083391338fa
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^CONTROL \w+ \S+ counted as required$ | exactly 12
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^RESULT PASS keys, row counts and controls$ | exactly 1
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | regex ^KIND [DR] rows \d+ over_1e-3_m (?:67)?8? top_flips 0  | exactly 2
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\cl1081_pull118_main0.txt | regex ^RESULT OK$ | exactly 1
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM2 fh95_06 R first_choice_max_abs \{.rows.: 53723, .quantiles_m.: \{.0\.5.: 1\.9138788047712296e-06, .0\.9.: 6\.457459221564947e-06, .0\.99.: 9\.962500180336018e-06, .0\.999.: 1\.346336705319113e-05, .1\.0.: 1\.05365042761332\}, .over.: \{.0\.001.: 16, .0\.01.: 16, .0\.1.: 16, .1.: 1\}\}$ | exactly 1
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM2 fh95_06 D first_choice_max_abs \{.rows.: 2469, .quantiles_m.: \{.0\.5.: 1\.8255650502396747e-06, .0\.9.: 6\.888101574986651e-06, .0\.99.: 1\.1101195696028299e-05, .0\.999.: 1\.5029329852041048e-05, .1\.0.: 0\.7794924841833222\}, .over.: \{.0\.001.: 2, .0\.01.: 2, .0\.1.: 2, .1.: 0\}\}$ | exactly 1
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM2 fh95_06 O first_choice_max_abs \{.rows.: 2469, .quantiles_m.: \{.0\.5.: 1\.7606230358069297e-06, .0\.9.: 7\.6194992288947105e-06, .0\.99.: 1\.1442541622272983e-05, .0\.999.: 1\.3014565371122895e-05, .1\.0.: 1\.4475224816123955e-05\}, .over.: \{.0\.001.: 0, .0\.01.: 0, .0\.1.: 0, .1.: 0\}\}$ | exactly 1
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM2 fh95_06 S0 first_choice_max_abs \{.rows.: 95, .quantiles_m.: \{.0\.5.: 1\.7667638303464628e-06, .0\.9.: 6\.48777272544976e-06, .0\.99.: 1\.0910232995229308e-05, .0\.999.: 1\.1390461990231418e-05, .1\.0.: 1\.1443820767453872e-05\}, .over.: \{.0\.001.: 0, .0\.01.: 0, .0\.1.: 0, .1.: 0\}\}$ | exactly 1
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM2 s0_06 S0 first_choice_max_abs \{.rows.: 5858, .quantiles_m.: \{.0\.5.: 1\.9104538750980282e-06, .0\.9.: 7\.624205471756795e-06, .0\.99.: 1\.1447803950659364e-05, .0\.999.: 1\.9072983249543542e-05, .1\.0.: 0\.45297613324964914\}, .over.: \{.0\.001.: 2, .0\.01.: 2, .0\.1.: 2, .1.: 0\}\}$ | exactly 1
C45 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM2 s0_07 S0 first_choice_max_abs \{.rows.: 5858, .quantiles_m.: \{.0\.5.: 1\.9631561372079886e-06, .0\.9.: 7\.621541969626833e-06, .0\.99.: 1\.5201903952402068e-05, .0\.999.: 0\.06550988576420033, .1\.0.: 1\.4874654634972444\}, .over.: \{.0\.001.: 7, .0\.01.: 7, .0\.1.: 6, .1.: 1\}\}$ | exactly 1
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM2 s0_08 S0 first_choice_max_abs \{.rows.: 5858, .quantiles_m.: \{.0\.5.: 1\.9074659576290287e-06, .0\.9.: 7\.624720683452324e-06, .0\.99.: 1\.5258764460668316e-05, .0\.999.: 0\.2211144558374287, .1\.0.: 0\.5051312879670604\}, .over.: \{.0\.001.: 14, .0\.01.: 14, .0\.1.: 13, .1.: 0\}\}$ | exactly 1
C50 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM4 fh95_06 R first_choice_mean_displacement \{.rows.: 53723, .quantiles_m.: \{.0\.5.: 8\.356431606648176e-07, .0\.9.: 1\.953061241512082e-06, .0\.99.: 2\.7487374310825234e-06, .0\.999.: 3\.300818672662667e-06, .1\.0.: 0\.36877966574359283\}, .over.: \{.0\.001.: 16, .0\.01.: 16, .0\.1.: 1, .1.: 0\}\}$ | exactly 1
C51 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM4 fh95_06 D first_choice_mean_displacement \{.rows.: 2469, .quantiles_m.: \{.0\.5.: 7\.305576612153305e-07, .0\.9.: 1\.8746504989168048e-06, .0\.99.: 3\.2984115675718084e-06, .0\.999.: 4\.337205146497184e-06, .1\.0.: 0\.3848976298421363\}, .over.: \{.0\.001.: 2, .0\.01.: 2, .0\.1.: 1, .1.: 0\}\}$ | exactly 1
C52 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM4 fh95_06 O first_choice_mean_displacement \{.rows.: 2469, .quantiles_m.: \{.0\.5.: 6\.918492231350725e-07, .0\.9.: 1\.831067218235391e-06, .0\.99.: 2\.911653124482514e-06, .0\.999.: 4\.407599627558328e-06, .1\.0.: 4\.568319148826071e-06\}, .over.: \{.0\.001.: 0, .0\.01.: 0, .0\.1.: 0, .1.: 0\}\}$ | exactly 1
C53 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM4 fh95_06 S0 first_choice_mean_displacement \{.rows.: 95, .quantiles_m.: \{.0\.5.: 6\.612885044961621e-07, .0\.9.: 1\.6837261343370704e-06, .0\.99.: 2\.84758765908669e-06, .0\.999.: 3\.706867187171797e-06, .1\.0.: 3\.802342690292358e-06\}, .over.: \{.0\.001.: 0, .0\.01.: 0, .0\.1.: 0, .1.: 0\}\}$ | exactly 1
C54 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM4 s0_06 S0 first_choice_mean_displacement \{.rows.: 5858, .quantiles_m.: \{.0\.5.: 7\.645403861581639e-07, .0\.9.: 2\.0800472129736895e-06, .0\.99.: 4\.03114511200714e-06, .0\.999.: 6\.74048366179572e-06, .1\.0.: 0\.14994049014437857\}, .over.: \{.0\.001.: 2, .0\.01.: 2, .0\.1.: 1, .1.: 0\}\}$ | exactly 1
C55 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM4 s0_07 S0 first_choice_mean_displacement \{.rows.: 5858, .quantiles_m.: \{.0\.5.: 8\.059574413083598e-07, .0\.9.: 2\.0321866135674793e-06, .0\.99.: 4\.1764003912847265e-06, .0\.999.: 0\.03505091938896038, .1\.0.: 0\.531254241832054\}, .over.: \{.0\.001.: 7, .0\.01.: 7, .0\.1.: 2, .1.: 0\}\}$ | exactly 1
C56 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM4 s0_08 S0 first_choice_mean_displacement \{.rows.: 5858, .quantiles_m.: \{.0\.5.: 7\.199137545311818e-07, .0\.9.: 2\.1179493081791164e-06, .0\.99.: 4\.620324785262046e-06, .0\.999.: 0\.08487709966687311, .1\.0.: 0\.17860532353657177\}, .over.: \{.0\.001.: 14, .0\.01.: 14, .0\.1.: 4, .1.: 0\}\}$ | exactly 1
C60 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\host_measure_cl1081\HOST_DIFF_01.txt | regex ^ITEM3_WINDOW fh95_06  | exactly 7
N01 | nocode | 本会话这次的动作：从 118 拉回一份已存的行，其余在本机读已存文件
N02 | nocode | 由测量结果推出的判断或限定，依据写在同一条里
```
