# 派发 CL1081：DenseTNT 正幅 N1 的读数基准（条文我已自己读过）；118 上正幅的正式产出先不放行，先在已存的行上量一项 [C01]

Tier 1 - 判错的代价是 118 上产出的正幅读数混入两台机器之间的数值差，登记的判读带着它；恢复途径：本件只要求在已存的预测行上做只读统计，不前向、不读标签，可以重做 [N01]。
Action: read-only

写于 2026-12-13 12:17，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet 和 DenseTNT 训练准备（2）」，即交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_ENTRY_R4_20261213.md` 的会话 [C01]。
转发即可做第 3 节。它排在把关 CL1076 的预查之后，与预查的报告一起回；不打断正在跑的东西 [C02]。把关 CL1076 第 6 节请你给出处的那一问作废，我已自己读了 [C02]。

## 1 条文怎么写的（我自己读的）

1. **正幅 N1、N1b 减的是什么。** 噪声对照登记：N1 的收益是正式账本里该种子的原生输出的误差，减去扰动后输入的误差 [C03]。WOMD 补充登记 04 写明第 9、10 项的定义照这份登记 [C04]。所以被减的一项来自主账本（DenseTNT 的主账本在 133 上产出），不是同一次运行里的零幅臂 [N01]。
2. **N2 不同。** N2 用扰动后账本自己的原生输出作基准，不与正式账本混用 [C03]。
3. **登记怎样保证两边可比。**
   - N1、N1b：零幅时走正幅的生产路径，每一行与正式账本的原生输出比 [C05]；WOMD 上的范围是 6 个模态前 30 帧，最大绝对差不超过 1e-3 m 且首选相同 [C06][C07]。
   - N2：零幅时每个动作与正式账本同键的动作逐位一致 [C08]。
4. **合同 r3** 把噪声分成进判读的 0.1 m 读数子集和只作展示的曲线；曲线不进任何判读规则 [C09][C10]。

## 2 机器差怎样进读数，我的判断

- 收益里被减的一项是 133 的主账本，固定不变。减去的一项是扰动后的前向，在哪台机器跑就带哪台机器的数值 [N01]。
- 登记的闸 R 只在零幅上比，零幅的输入就是原生输入。12-11 的 95 窗里，原生行两台机器最大差 1.53e-5 m [C11]。所以 118 很可能过闸 R [N01]。
- 但闸 R 量不到扰动后的输入。同一批窗的替换动作里，53,723 行有 67 行两台机器相差超过 1e-3 m，最大 10.76 m，首选序号都没变 [C12]。正幅 N1 的输入是扰动后的，更像这一类行 [N01]。
- 所以「118 过了闸 R」只说明合乎登记的字面，不说明 118 的正幅读数与 133 产出的相同。差多少，取决于那些超差出在首选模态还是别的模态：评分只用首选模态 [N01]。这一点现有记录没有，要量 [N01]。

**我的决定** [N01]：
- 118 上正幅 N1、N1b 的正式产出现在不放行。判据不改，也不把基准换成 118 自己的零幅臂；那是改登记的定义。
- N2 的正式产出留在 133：闸 V 要逐位一致，118 的原生行已有 1e-5 m 量级的差，过不了 [C08][C11]。
- 把关 CL1077 的零幅分片照旧，它是候选，不含正幅 [C13]。
- 第 3 节的数回来后我再定 0.1 m 读数子集能不能放在 118。只作展示的曲线（0.3、1.0、3.0 m）另定，披露机器 [C10]。

## 3 请你量的（只读已存的行；不前向，不读标签）

对象：12-11 那次 95 窗比对的两边行，即记录第 16 行那次比对的输入 [C12]；预查做完后，对三颗种子全窗的原生行再做同样的统计 [C02]。

要报的 [N01]：
1. 超过 1e-3 m 的每一行：窗号、动作类别、最大差出在第几个模态第几帧、那个模态是不是首选。
2. 只看首选模态前 30 帧：两台机器最大绝对差的分位数（0.5、0.9、0.99、0.999、1），超过 1e-3、1e-2、1e-1、1 m 的行数，按动作类别分开。
3. 首选模态有超过 1e-3 m 的行的窗口有多少个；每个这样的窗口里有几行。
4. 首选模态的逐帧位移差取 30 帧平均（这是无标签下最接近评分量的量）：同样的分位数和计数。

统计脚本由你写，摘要记在第一次运行之前；它在一行上人为加 2e-3 m 时要能数到这一行 [N01]。
这是测量，不设通过线；数字回来由我判断，需要时带着数字请负责人裁定 [N01]。

工程问题自己修了接着做，逐次列出；要前向、要读标签、要写到访问块以外时停下报 [N01]。报告过门时只因标注被拒，属工程问题：补标注、重过门、留下被拒回执并列出改动行；MISMATCH 仍然停 [N01]。检查纪律照旧 [C14]。

## 4 我读了什么

- 读了：噪声对照登记 v1.0 第 1 节、第 2 节、第 5 节；补充说明 01 的核对各条；WOMD 补充登记 04 第 207、211、212、234、240、280、527、528 行；合同 r3 的 T2、T3、T4 三行里与噪声有关的部分；12-11 的对照摘要 [C03][C05][C04][C06][C09][C12]。
- 没读：噪声对照补充说明 02、03 的全文（按补充登记 04 的说明，03 只改论文判读并加算迁移对照）[C04]；合同 r3 其余各行。118 和 133 我没有连 [N01]。

SUPERSEDED-OK noise_ready118_02.txt 就绪报告绑定的就是这一份
SUPERSEDED-OK GATE_CL1076_DENSE_R4_AND_S0_PRECHECK_118_r2.md 过门通过并发出的就是这一版
SUPERSEDED-OK DISPATCH_CL1077_DENSE_N1_ZERO_118_r3.md 过门通过的就是这一版

```access
READ   | pc  | T5\cl1081_dense_n1_baseline_reading_and_host_measure
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | 118 | /home/thsxw/dense_x118_20261211
READ   | 118 | /home/thsxw/dense_s0pre118_20261213
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_ENTRY_R4_20261213.md | 94132bf0a9adf3bd315e2f825fd15f5ee9cf7cf5d86aa5b2d0bdeb29cde414a7
C02 | sha | T5\cl1076_gate_ndp_p2_and_dense_r4_s0_precheck\GATE_CL1076_DENSE_R4_AND_S0_PRECHECK_118_r2.md | 23e5f5bf67e12922faf6949d662cceda45159c837cf2f92cc9c883911405f056
C03 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 32 | contains "S0 取该种子正式账本里的原生输出"
C04 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 207 | contains "照噪声对照登记 v1.0 冻结版"
C05 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "每一行与该种子正式账本的 S0 比较"
C06 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "最大绝对差 ≤ 1e-3 m 且 Top-1 相同"
C07 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N1/N1b 的零幅按补充说明 01 的 R 门执行"
C08 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "每个动作与正式账本同键的动作逐位一致"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 103 | contains "Score only the registered T2 reading subset"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 104 | contains "Curves enter no reading rule"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | 16 | contains "KIND S0 rows 95 over_1e-3_m 0 top_flips 0 max_abs_m 1.5259126485034358e-05"
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | regex ^KIND R rows 53723 over_1e-3_m 67 top_flips 0 max_abs_m 10\.75706305805852$ | exactly 1
C13 | sha | T5\cl1077_release_dense_n1_zero_candidate_118\DISPATCH_CL1077_DENSE_N1_ZERO_118_r3.md | de7bf2f2da7af65c9b08fd5a368a5053bd84d0cbbe067412d7e37d6eefc553d6
C14 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的判断、决定、要求、范围与阅读说明
```
