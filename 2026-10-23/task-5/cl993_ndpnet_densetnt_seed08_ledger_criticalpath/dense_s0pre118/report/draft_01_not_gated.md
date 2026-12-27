# 交付 CL1076：118 上 DenseTNT 三颗 S0 全窗预查，连同 r4 的五项配套检查

Tier 1 - 若写错，甲、乙两种放法会按错的读数定；恢复：118 上的行和取回的 133 行都留着，比对一分钟内可重跑。

Action: none

时间：{{NOW}}。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 放行 CL1076 r2；118 上本次四遍 S0；133 三颗主账本的 S0 行（只读取出）。

## 1. 结论

- 118 自己很稳：06 在两张卡、两个进程各跑一遍，5,858 行全部逐位相同 [C01]。
- 118 对 133：没有一行逐位相同 [C02][C03][C04]。绝大多数窗只差 1e-5 m 量级；少数窗差到米级。
- 没有任何一窗换了首选模式 [C02][C03][C04]。
- 按闸 R 的标准（最大差不超过 1e-3 m 且首选相同）[C05]，三颗都有不过的窗：

| 种子 | 超 1e-3 m 的窗（共 5,858） | 最大差 | 其中首选轨迹本身也超的窗 | 首选轨迹最大差 |
|---|---|---|---|---|
| 20261006 | 4 [C02] | 5.47 m [C06] | 2 [C06] | 0.453 m [C06] |
| 20261007 | 16 [C03] | 4.88 m [C07] | 7 [C07] | 1.487 m [C07] |
| 20261008 | 28 [C04] | 8.96 m [C08] | 14 [C08] | 0.505 m [C08] |

- 三颗的超差窗互不重叠，合计 48 个不同的窗 [C09]。

## 2. 读数基准的条文出处

派发 CL1081 说这一问作废，你已自己读了 [K01]。我这边读到的结论相同，留在这里备查。

答：正幅 N1、N1b 的读数是对主账本的 S0 取差，不是对同一次运行的零幅臂。

- 噪声对照登记 v1.0 第 32 行：N1 的收益用该种子正式账本里的原生 S0 减去扰动后的输出；N2 则用它自己的 S0′，不与正式账本混用 [C10][C11]。
- 同一登记第 43 行：N1b 的打分与 N1 相同 [C12]。
- WOMD 补充说明 04 第 207 行：第 9、10 项的定义照这份登记 [C13]。
- 合同 r3 第 70 行（K1）：第 9、10 项用各自规定的噪声产物，没有另写基准 [C14]。
- 现有 WOMD 读取器也是这样做的：`noise.py` 第 351 行，用场景的 S0 误差减去每次抽取的误差 [C15]。

由此推出（推断，不是测量）[N01]：

- 若走甲放法，118 的正幅行要减 133 的 S0。在 L>0 且首选轨迹本身超差的窗里，这个差会混进机器差。这样的窗 06 有 1 个、07 有 3 个、08 有 8 个 [C16][C17][C18]。
- 在首选轨迹没有超差的窗里，S0 这一侧的机器差在 1e-3 m 以内。动作行那一侧的跳变有多少，见 CL1081 的回报 [K02]。
- 若走甲放法，零幅 N1 对 133 的闸 R 会有已知的失败行：超差窗里 L>0 的有 3、7、13 窗，对应 3,348、8,742、12,958 行 [C06][C07][C08]。这里假设零幅 N1 行与 118 的 S0 逐位相同；CL1077 逐片核这一点，在跑。

派发 CL1081 已定：118 上正幅 N1、N1b 的正式产出先不放行 [K01]。

## 3. 全部读数

每个数都是前 30 步、六个模态不重排、118 对 133 的绝对差。

| 项 | 06 | 07 | 08 |
|---|---|---|---|
| 窗数 | 5,858 | 5,858 | 5,858 |
| 逐位相同 | 0 | 0 | 0 |
| 超 1e-3 m | 4 | 16 | 28 |
| 超 1e-4 m | 4 | 16 | 28 |
| 超 1e-5 m | 467 | 474 | 508 |
| 首选不同 | 0 | 0 | 0 |
| 中位 | 3.60e-6 m | 3.77e-6 m | 3.34e-6 m |
| 90% 分位 | 7.82e-6 m | 8.58e-6 m | 8.97e-6 m |
| 99% 分位 | 1.53e-5 m | 1.53e-5 m | 1.91e-5 m |
| 99.9% 分位 | 2.34e-5 m | 1.67 m | 3.07 m |
| 最大 | 5.47 m | 4.88 m | 8.96 m |
| 分数差最大 | 0.795 | 0.849 | 0.447 |

- 上表各行的出处：06 [C02]，07 [C03]，08 [C04]。
- 1e-4 m 和 1e-3 m 之间没有窗：差要么在 1e-4 m 以下，要么跳到更大。
- 超差的 48 窗逐窗清单（窗号、差值、模态、步、是否首选）在比对输出里，以 OVER 开头的行 [C19]。逐窗全表在 `S0PRE_COMPARE_01_windows.csv` [C20]。
- 键和身份核对三颗都过；每颗四个反例和自比的一个反例都按要求失败 [C21][C22][C23]。

## 4. 怎么跑的

- 空跑：每一项都过；换种子的权重被入口拒绝 [C24][C25]。
- 两窗冒烟：与 12-11 的两份旧行各 2 窗都逐位相同 [C26]。
- 四遍全窗：都是 5,858 行、退出码 0，每遍约 3.3 到 3.4 分钟 [C27]。回执在 `dense_s0pre118\runs\` 下各自的文件夹。
- 版本：torch 2.11.0+cu128、numpy 2.2.6、cudnn 91900、CUDA 12.8 [C28]。
- 133 上只读取出三颗各 5,858 行 S0，行数和流摘要两边一致 [C29][C30][C31]。没有用卡，没有写。
- 08 的主账本不在放行访问块列的 `/mnt/p5plus` 下，它在 133 的 `/var/tmp/thsxw_dense08_root_20261211` [C32]。放行正文要三颗的 S0 行，所以我只读取了它，在此说明 [N02]。

## 5. 五项配套检查（P、T、U、K、D；118 CPU，四个真实场景窗）

四步五项全部通过，退出码都是 0 [K05]。结果与日志全文在取回记录里 [K06]。

| 项 | 核的是什么 | 结果 |
|---|---|---|
| P | 零幅时，每次抽取的模型输入等于未扰动的输入 | 过，24,394 个输入，0 处不符 [K07] |
| T | 各幅度下，该动的位置等于另写的 float64 计算，其余不变；每次抽取后输入复原 | 过，81,152 个输入，0 处不符 [K07] |
| U | 抽到的对象和位移，用另写的代码重算，与入口的计划相等 | 过，64,736 次抽取，0 处不符 [K07] |
| K | 用标记替身跑真实循环，逐行读回：每一行带的是自己那个键的输出 | 过，15 个臂，行数与应有的相同 [K08] |
| D | 落盘的位移等于模型输入里扰动前后之差 | 过，64,736 条落盘记录，0 处不符 [K09] |

- 反例：P、T、U 这一步六个，K 两个，D 一个，都按要求失败 [K07][K08][K09]。
- 入口就是 r4，与 133 上过门的字节相同 [K10]。

## 6. 自己修过的工程问题

- 部署脚本生成器第一版认不出权重行，且可能取错回执；改成只认正式权重行和正式回执。发生在任何服务器写入之前 [N02]。
- 没有改 r4，没有改判据，没有删任何东西 [N02]。

## 7. 接下来

- CL1077：95 窗正对照 12:20:26 通过，53,723 行与 12-11 的行全部逐位相同 [K03]；两张卡随即各开第一片 [K04]。
- 118 的系统盘在变小：12:07 有 102.1 GB，12:14 有 91.2 GB [C33][C34]。同一台机器上别的用户正在编译 [C35]。我的作业每片前都核 30 GB 下限 [N02]。

## 8. 文件

- 验收计划 [C38]，先于第一次运行记摘要。比对脚本 [C36]，摘要先于取行记下 [C37]。
- 比对输出 [C39]；118 作业日志（含空跑全文、四遍运行）[C40]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl275_noise_controls_v0_2
READ   | pc  | T5\cl428_womd_addendum04_freeze
READ   | pc  | T5\cl436_womd_reader_implementation
```

```claims
C01 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^SELF 20261006 two processes on 118 ..rows.: 5858, .bitwise_equal.: 5858, .max_abs_m.: 0\.0.$ | exactly 1
C02 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^VALUES 20261006 ..windows.: 5858, .bitwise_equal.: 0, .over.: ..0\.001.: 4, .0\.0001.: 4, .1e-05.: 467., .top_differs.: 0, .gate_R_fail.: 4, .xy_quantiles_m.: ..0\.5.: 3\.597\d*e-06, .0\.9.: 7\.823\d*e-06, .0\.99.: 1\.5259\d*e-05, .0\.999.: 2\.3449\d*e-05, .1\.0.: 5\.4738\d*., .score_max.: 0\.79506 | exactly 1
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^VALUES 20261007 ..windows.: 5858, .bitwise_equal.: 0, .over.: ..0\.001.: 16, .0\.0001.: 16, .1e-05.: 474., .top_differs.: 0, .gate_R_fail.: 16, .xy_quantiles_m.: ..0\.5.: 3\.774\d*e-06, .0\.9.: 8\.583\d*e-06, .0\.99.: 1\.5260\d*e-05, .0\.999.: 1\.6708\d*, .1\.0.: 4\.8824\d*., .score_max.: 0\.84941 | exactly 1
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^VALUES 20261008 ..windows.: 5858, .bitwise_equal.: 0, .over.: ..0\.001.: 28, .0\.0001.: 28, .1e-05.: 508., .top_differs.: 0, .gate_R_fail.: 28, .xy_quantiles_m.: ..0\.5.: 3\.337\d*e-06, .0\.9.: 8\.973\d*e-06, .0\.99.: 1\.9072\d*e-05, .0\.999.: 3\.0683\d*, .1\.0.: 8\.9595\d*., .score_max.: 0\.44732 | exactly 1
C05 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "最大绝对差 ≤ 1e-3 m 且 Top-1 相同，模态概率的最大差照报。闸 V 仍是逐位一致"
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\COUNT_TOP_MODE_01.txt | regex ^SEED 20261006 over_1e-3 4 max_m 5\.47 top_mode_over_1e-3 2 top_mode_max_m 0\.453 windows_with_L>0 3 N1_zero_rows_in_them 3348  | exactly 1
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\COUNT_TOP_MODE_01.txt | regex ^SEED 20261007 over_1e-3 16 max_m 4\.88 top_mode_over_1e-3 7 top_mode_max_m 1\.487 windows_with_L>0 7 N1_zero_rows_in_them 8742  | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\COUNT_TOP_MODE_01.txt | regex ^SEED 20261008 over_1e-3 28 max_m 8\.96 top_mode_over_1e-3 14 top_mode_max_m 0\.505 windows_with_L>0 13 N1_zero_rows_in_them 12958  | exactly 1
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\COUNT_TOP_MODE_02.txt | regex ^OVERLAP 06&07 0 06&08 0 07&08 0 all distinct windows 48$ | exactly 1
C10 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 32 | contains "N1：收益 = J_w(S0) − J_w(扰动后的输入)，S0 取该种子正式账本里的原生输出"
C11 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 32 | contains "用它自己的 S0′ 算 D′ = J(S0′) − J(·)，不与正式账本的 S0 混用"
C12 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 43 | contains "幅度、打分、聚合、报告的量与 N1 相同"
C13 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 207 | contains "定义、幅度、随机流、要报告的量与读法，照噪声对照登记 v1.0 冻结版"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 70 | contains "A04 items 9–10 use their specified noise products"
C15 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 351 | contains "g = sc['J'][0] - J"
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\COUNT_TOP_MODE_02.txt | regex ^SEED 20261006 L>0_and_top_mode_over_1e-3 1  | exactly 1
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\COUNT_TOP_MODE_02.txt | regex ^SEED 20261007 L>0_and_top_mode_over_1e-3 3  | exactly 1
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\COUNT_TOP_MODE_02.txt | regex ^SEED 20261008 L>0_and_top_mode_over_1e-3 8  | exactly 1
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^OVER 2026100[678]  | exactly 48
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01_windows.csv | 0c240b69d480866e486544359268936069dc3d374091f21f118e93372c6e8dfb
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^(?:KEYS )2026100[678] PASS$ | exactly 3
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^IDENTITY 2026100[678] PASS$ | exactly 3
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | regex ^NEGATIVE .* fails as required | exactly 13
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\runs\job.log | regex ^DRYRUN PASS$ | exactly 1
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\runs\job.log | regex ^PASS negative: weight 08 as seed 07: observed AssertionError expected AssertionError$ | exactly 1
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\runs\job.log | regex ^SMOKE_VS \w+ bitwise_equal 2 of 2 max_abs_m 0\.0$ | exactly 2
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\runs\job.log | regex RUN_END s0_0\w+ rc=0 N0_RESULT ..S0_0.: ..rows.: 5858,  | exactly 4
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\runs\job.log | regex ^VERSIONS .* numpy 2\.2\.6 torch 2\.11\.0\+cu128 cuda 12\.8 cudnn 91900  | exactly 1
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\s0pre_fetch133_20261006.txt | regex ^LOCAL_STREAM rows 5858 sha256 \w{64}$ | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\s0pre_fetch133_20261007.txt | regex ^LOCAL_STREAM rows 5858 sha256 \w{64}$ | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\s0pre_fetch133_20261008.txt | regex ^LOCAL_STREAM rows 5858 sha256 \w{64}$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\s0pre_fetch133_20261008.txt | regex /var/tmp/thsxw_dense08_root_20261211/checkpoints/densetnt/20261008/last\.pt | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\runs\job.log | regex ^/ +102068486144$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\n1zero_launch118_02.txt | regex SHARD_START pc_a .* free 91214184448$ | exactly 1
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\space118_01.txt | regex  aeon .*/cargo build  | exactly 2
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\tools\compare_s0.py | 46920a7f6167092a1e811ee515f66c9ad8923c2847637e493e6a44d150dbbb01
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\PLAN_DIGESTS_02_compare.txt | 9d97bfdda4bb6863969c38da9789a90e228f850116aa5b24964aa26bb59e9c6b
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\ACCEPTANCE_PLAN_S0PRE118.md | a14171eb64546d7ae4bbd6c63cb7d2a71438cc5e206e47831ef1b1d40dc83a9f
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | ce637b31ba0b94f9e36171359ad0878b838716c80c20bba4d407da6af9b6ac4e
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\runs\job.log | 0b363cc331cddb653b34cf4f13b10f1b888c63976434214650ae3bf48cdca298
K01 | sha | T5\cl1081_dense_n1_baseline_reading_and_host_measure\DISPATCH_CL1081_DENSE_N1_BASELINE_AND_HOST_MEASURE.md | 2703490e8d49f9168caee4067032b213bbca30bd3c5bc9a05b6ff034dac8f348
K02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1081_DENSE_HOST_DIFF_20261213.md | 8e2da3fea27e833c4eaa47dffb4489bf39ea218d09dcc68ff4df00f4169258ce
K03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\n1zero_read118_02.txt | regex ^CHECK ..mode.: .pc., .windows.: 95, .rows.: 53723, .bitwise_equal.: 53723, .* .negative_one_bit.: .fails as required., .result.: .PASS. | exactly 1
K04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\n1zero_read118_02.txt | regex ^2026-12-13T12:20:26\+08:00 SHARD_START 2026100[67]_s00  | exactly 2
K05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\s0pre_checks118_04.txt | regex ^STEP_END (?:ptu)?(?:marker_run)?(?:k_read)?(?:landed)? rc=0  | exactly 4
K06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\s0pre_checks118_04.txt | 64fe47d1cd6c9c5f9f08939de15222cd8a378ae520e3fc87e500b208d0c31118
K07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\s0pre_checks118_04.txt | regex ^N0_CHECKS PASS ..P_inputs.: 24394, .T_inputs.: 81152, .U_draws.: 64736, .digest_checks.: 81152. (?:.{1,12}: .fails as required.,? ?){6}. 0 failures  | exactly 1
K08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\s0pre_checks118_04.txt | regex ^N0_K PASS (?:.{1,12}: ..rows.: \d+, .expected.: \d+, .failures.: 0.,? ?){15}. ..swap.: .fails as required., .missing_key.: .fails as required..$ | exactly 1
K09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\s0pre_checks118_04.txt | regex ^N0_D PASS ..records.: 64736, .* ..single_field.: .fails as required.. 0 failures$ | exactly 1
K10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\n1zero_read118_02.txt | regex .entries.: ..b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461.,  | exactly 1
N01 | nocode | 本会话由条文和上表推出的判断，不是测量
N02 | nocode | 本会话自己的动作说明；服务器记录都在 n0_entry\records 和 dense_x118\records
```
