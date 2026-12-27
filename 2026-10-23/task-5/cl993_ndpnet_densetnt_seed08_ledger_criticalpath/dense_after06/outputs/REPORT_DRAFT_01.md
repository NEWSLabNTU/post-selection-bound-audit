# 报告 CL1175 第 3 节第 1、2 项：DenseTNT 06 的主账本，118 重写的对 133 的；附“拆成两件签”的条文核对

Tier 1 - 若写错，噪声对照的基准会按错的数定；恢复：两边的行都在，可重算。

Action: read-only

时间：{{NOW}}。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 批准 CL1175 [C01]；放行 CL1181 [C02]；派发 CL1187 [C03]；118 上那一遍比较的记录 [C10]；登记 v1.0、补充说明 01 和 WOMD 补充说明 04 [C04][C05][C06]。

## 1. 结论

- **首选没有一行不同**，3,299,254 行都一样 [C44]。**但没有一行逐位相同** [C44]。所以和 133 的账本比，N2 的闸 V 过不了；要过闸 V，只能对 118 自己重写的账本 [N02]。
- **绝大多数行只差一点点，少数行整条轨迹跳走。** 超过 1e-3 m 的有 5,071 行，约占 0.15%，落在 1,147 个窗里；最大差不到 14.6 m [C44][C45]。
- **首选轨迹本身也会动，只是很少。** 30 帧平均位移差，99.9% 的行不到 1e-5 m；超过 1 cm 的有 2,174 行，最大不到 0.96 m [C44]。
- **对你要定的事：** ρ 的分母用哪台机器的账本，结果会有差别，差多少要打分才知道；不看标签只能说 H̄ 最多差 0.0113 m（第 2 节末） [C48]。所以我建议分子分母一起换成 118 的，理由在第 3 节 [N02]。

**只比了前 30 帧。** 两边的账本都只有前 30 帧可比 [C02]。

## 2. 06 的全部动作，118 对 133

| 动作 | 行数 | 窗数 | 逐位相同的行 | 超过 1e-3 m 的行 | 超过 1e-3 m 的窗 | 首选不同的行 | 最大差 | 分数最大差 | 出处 |
|---|---|---|---|---|---|---|---|---|---|
| 原生 S0 | 5,858 | 5,858 | 0 | 4 | 4 | 0 | 5.48 m | 0.796 | [C40] |
| 删除 D | 148,468 | 5,858 | 0 | 257 | 216 | 0 | 14.0 m | 1.53 | [C41] |
| 替换 R | 2,996,460 | 3,247 | 0 | 4,624 | 1,026 | 0 | 14.6 m | 2.97 | [C42] |
| 次序对照 O | 148,468 | 5,858 | 0 | 186 | 25 | 0 | 10.2 m | 1.19 | [C43] |
| 合计 | 3,299,254 | 5,858 | 0 | 5,071 | 1,147 | 0 | 14.6 m | 2.97 | [C44] |

- 差指 6 个模态、30 帧里单个坐标的最大绝对差，和闸 R 同一个读法 [C11]。
- 133 的行取自 CL1156 的中转件。整份摘要和逐行比较是同一遍里做的，摘要相符 [C12]。读了这一遍，没有复制，没有改动 [N01]。
- 7 条反例都按要求报错 [C13]。

**首选模态的 30 帧平均位移差：**

| 动作 | 50% | 90% | 99% | 99.9% | 99.99% | 最大 | 超过 1 cm 的行 | 超过 10 cm 的行 | 超过 1 m 的行 |
|---|---|---|---|---|---|---|---|---|---|
| 原生 S0 | 7.65e-7 m | 2.09e-6 m | 4.04e-6 m | 6.75e-6 m | 0.0896 m | 0.150 m | 2 | 1 | 0 |
| 删除 D | 7.35e-7 m | 1.98e-6 m | 3.90e-6 m | 7.05e-6 m | 0.112 m | 0.385 m | 107 | 26 | 0 |
| 替换 R | 6.93e-7 m | 1.83e-6 m | 3.44e-6 m | 5.76e-6 m | 0.106 m | 0.953 m | 1,988 | 376 | 0 |
| 次序对照 O | 7.37e-7 m | 1.97e-6 m | 3.88e-6 m | 6.80e-6 m | 0.120 m | 0.150 m | 77 | 26 | 0 |
| 合计 | 6.97e-7 m | 1.84e-6 m | 3.49e-6 m | 5.98e-6 m | 0.107 m | 0.953 m | 2,174 | 429 | 0 |

**超过 1e-3 m 的 5,071 行是什么样** [C45]：

- 2,894 行里，首选轨迹的平均位移差不到 1e-3 m，动的是别的模态 [C46]。
- 2,177 行里，首选轨迹也动了，落在 519 个窗 [C47]。
- 不是集中在几个窗：行数最多的 10 个窗一共占 772 行 [C49]。

118 上同一份输入重算是逐位相同的 [C30]，所以这些差来自两台机器的计算不同，不是 118 自己不稳 [N02]。为什么会一下跳几米，我没有单独查；我的推断是 DenseTNT 从密集的候选终点里挑点，两处分数很接近时，一点点差就会挑到另一处 [N02]。

**附加读数，你没有要：H̄ 最多会差多少，不看标签的上界** [N01]。收益按首选轨迹的 ADE 算 [C37]，换一台机器，一个窗的 H 最多变“原生的平均位移差 + 各替换里最大的平均位移差” [N02]。

- 列出的 5,071 行，平均到 5,858 个窗是 0.0085 m；467 个窗的上界超过 1 cm，120 个窗超过 10 cm [C50]。
- 没有列出的行，每窗最多再加 0.0029 m；合起来 **H̄ 最多差 0.0113 m** [C48]。
- 这是最坏情形，实际多半小得多；假定 30 帧都有标签，有缺帧的窗这个界不严格 [N02]。

## 3. 拆成两件签：生产和闸上成立，读数上还差一个分母

你让我对着条文核这个拆法，错了直说 [C01]。逐条对过：

| 哪一步 | 条文 | 用到账本的哪些行 |
|---|---|---|
| N1、N1b 的闸 R | 每一行与正式账本的 S0 比 [C20] | 只有原生行 |
| N1、N1b 的收益 | S0 取该种子正式账本里的原生输出 [C21] | 只有原生行 |
| **N1、N1b 的读数 ρ** | ρ = P̄ ÷ H̄ [C22]；分母是同一颗种子、同一批窗口的 H̄ [C23] | **全部合法替换，也就是整份账本** |
| N1 的另两个并列量 | P 与 H 的 Spearman [C24]；U32 [C25] | 全部合法替换 |
| N2 的闸 V | 全账本逐动作逐位一致 [C26][C27] | 全部动作 |
| N2 的保留比和 S | 原账本的最优替换在扰动后账本里的收益 [C28]；跨种子迁移比 [C29] | 全部动作，三颗都要 |
| N2 的 T′、S′（补充说明 03） | 另外两颗在各自原账本里的赢家 [C36] | 全部替换，三颗都要 |

所以 [N02]：

1. **对的部分：** N1、N1b 的生产和闸 R 只要原生行，不必等主账本重写。118 上零幅 N1 的 2,996,460 行已经和 118 自己的 S0 逐位相同 [C30]。
2. **不完整的部分：** ρ 的分母要整份账本。只签 N1、N1b 的 S0 换成 118，分子就是 118 的，分母 H̄ 还是 133 的，一个比值里混了两台机器。
3. **N2 也不只是闸 V 用到重写的账本。** 保留比、S、T′、S′ 的“原账本”也要换成同一份，而且三颗要一起换。

**我的建议：一次签一句，管全部噪声读数** [N02]：“DenseTNT 噪声对照里凡写‘正式账本’的地方，都指 118 重写、三颗齐、已核过的那份；主结果仍用 133 的正式账本。”三颗重写估计 12-15 凌晨就齐 [C31]，比任何正幅结果都早，等它不耽误。

**两个后果，请一起定** [N02]：

- 条文字面写的是“正式账本”，所以这是改登记，要负责人签的补充说明，不能只记一条裁定。
- WOMD 的真值每颗只读一次，噪声的打分都在那一次里算 [C32]。H̄ 换成 118 的，读取程序就要在那一次里多给 118 的三份主账本打分。现在的读取程序收不收得下，我没有查 [N01]。

**另一个办法：** 分母仍用 133 的 H̄，照实写明混了两台机器。我不选它，因为省不了时间，论文里还要多解释一句 [N02]。

## 4. 第 3、4 项已经交过

存放方案你在 CL1192 批了，零幅 N2 的包在 CL1193 批了，都已挂上 [C33][C34]。正幅 0.1 m 的包今天已交 [C35]。

没有读标签，没有删文件，没有动别人的进程 [N01]。

## 5. 文件

| 文件 | 出处 |
|---|---|
| 比较程序；118 上的起跑脚本；真行测试的记录 | [C11][C14][C15] |
| 结果；超限和首选不同的逐行清单；读清单的程序 | [C16][C17][C51] |

```access
READ   | pc  | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path
READ   | pc  | T5\cl1181_release_118_read_cl1156_relay_and_243_order
READ   | pc  | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet
READ   | pc  | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept
READ   | pc  | T5\cl1193_approval_118_dense_zero_n2_by_sha
READ   | pc  | T5\cl275_noise_controls_v0_2
READ   | pc  | T5\cl337_noise_addendum03
READ   | pc  | T5\cl428_womd_addendum04_freeze
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | 118 | /home/thsxw/dense_main118_20261214
WRITE  | 118 | /home/thsxw/dense_checks118_20261214
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
```

```claims
C01 | sha | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md | fc6d94226aa1e913df24b96b9a24d343d4641f46038710cc5df9530b07872723
C02 | sha | T5\cl1181_release_118_read_cl1156_relay_and_243_order\RELEASE_CL1181_118_READ_CL1156_RELAY_AND_243_ORDER.md | d8c92253b30ceba868be7be252c18000b6b315a32a06ce694bea0a48d3e3bac9
C03 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C04 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C05 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C06 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_after06_state_01 | regex ^COMPARE_END 0  | exactly 1
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\code\compare_main_133.py | 6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_after06_state_01 | regex ^ .bin_sha256.: .0b6793ba148d5e2427f713808c79aa84b73b4925d79c6be031c4ccbd14a7677d.,$ | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_after06_state_01 | regex ^  .\w+.: .fails as required.,?$ | exactly 7
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\scripts\compare118_06_01.sh | f4050365f7add4baeac47cb13c749616d1c00b7157ff04f7355f31fad54dfb2d
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_after06_real_02 | regex ^REAL_ROWS PASS exit 0  | exactly 1
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_06.json | f0af7c35fcb2c22522b9d7aa20995a6d7bfd857cd3889ddb374352d97fe4abc7
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_after06_state_01 | regex ^[0-9a-f]{64}  \S+/out/over\.csv$ | exactly 1
C20 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "每一行与该种子正式账本的 S0 比较"
C21 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 32 | contains "S0 取该种子正式账本里的原生输出"
C22 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 46 | contains "**ρ(δ) = P̄(δ) ÷ H̄**"
C23 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 113 | contains "ρ 的分母：同一颗种子、同一批评估窗口、同一单位的场景等权 H̄"
C24 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 48 | contains "窗口级 P_w(δ) 与 H_w 的 Spearman"
C25 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 212 | contains "4. **候选数对齐版**"
C26 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "闸 V 仍是逐位一致，范围是账本里存的 N2 动作字段"
C27 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致"
C28 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 57 | contains "= 原账本的最优替换在扰动后账本里的收益"
C29 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 93 | contains "T_B = 以 B 为目标的两个定向跨种子迁移比的平均"
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | regex ^SEED 2026100[678] .* rows 2996460 bitwise_equal_118_S0 2996460  | exactly 3
C31 | line | T5\cl1193_approval_118_dense_zero_n2_by_sha\APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md | 39 | contains "主账本三颗约 12-15 凌晨 4 点做完"
C32 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "在第 8 节规定的每颗种子唯一的一次读取里，真值留在该进程的内存中"
C33 | sha | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md | 02c88273777d667d4428165765f54a78ec352f51b6566e971a4f5f1f922b936c
C34 | sha | T5\cl1193_approval_118_dense_zero_n2_by_sha\APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md | a977af5aeef7e9e3aac47e79f145178ed27b6c03ccebfe59234750d131ecfcac
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\DELIVERY_CL1187_118_SUBSET_01M_PACKAGE_20261214.md | b068101fb9b25af34020bcb9464725c229385176877a830a2be02fc6eb892d6b
C36 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 35 | contains "取另外两颗来源种子 A、C 在各自**原账本**的逐窗赢家"
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | regex ^TYPE S0 rows 5858 windows 5858 bitwise 0 over3_rows 4 over3_windows 4 choice 0 max 5\.473836692294071 score 0\.7950687408447266 q 7\.645403861581639e-07 2\.0800472129736895e-06 4\.03114511200714e-06 6\.74048366179572e-06 0\.0895229852032896 0\.14994049014437857 over 2 2 1 0$ | exactly 1
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | regex ^TYPE D rows 148468 windows 5858 bitwise 0 over3_rows 257 over3_windows 216 choice 0 max 13\.964128516045093 score 1\.5219874382019043 q 7\.340748030093602e-07 1\.974171700705716e-06 3\.89273873840831e-06 7\.048805777933456e-06 0\.11149338556036453 0\.3848976298421363 over 107 107 26 0$ | exactly 1
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | regex ^TYPE R rows 2996460 windows 3247 bitwise 0 over3_rows 4624 over3_windows 1026 choice 0 max 14\.573194694601625 score 2\.9673218727111816 q 6\.922391466655754e-07 1\.8204405879105453e-06 3\.4366259343991314e-06 5\.758625148938978e-06 0\.10564558736136853 0\.952925061950161 over 1991 1988 376 0$ | exactly 1
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | regex ^TYPE O rows 148468 windows 5858 bitwise 0 over3_rows 186 over3_windows 25 choice 0 max 10\.107521638525213 score 1\.185286521911621 q 7\.365460808302032e-07 1\.9651901914644154e-06 3\.872058307281662e-06 6\.7923939348415516e-06 0\.11953348139477757 0\.14994049014437857 over 77 77 26 0$ | exactly 1
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | regex ^TYPE all rows 3299254 windows 5858 bitwise 0 over3_rows 5071 over3_windows 1147 choice 0 max 14\.573194694601625 score 2\.9673218727111816 q 6\.961024606225902e-07 1\.8339455310062257e-06 3\.4843447138777346e-06 5\.978501559466419e-06 0\.10655714953413208 0\.952925061950161 over 2177 2174 429 0$ | exactly 1
C37 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 32 | contains "（ego Top-1 ADE，mm；评分帧不变）"
C45 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\OVER_06.txt | regex ^ROWS 5071 windows 1147 first_choice_different 0$ | exactly 1
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\OVER_06.txt | regex ^SPLIT first_choice_moved_under_1e-3_m rows 2894 windows 783  | exactly 1
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\OVER_06.txt | regex ^SPLIT first_choice_moved_over_1e-3_m rows 2177 windows 519  | exactly 1
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\OVER_06.txt | regex ^BOUND rows not listed add at most 0\.002828 m a window, .* by at most 0\.011258 m; share of rows listed 0\.1537 %$ | exactly 1
C49 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\OVER_06.txt | regex ^WINDOWS_OF_THE_ROWS top_10 772  | exactly 1
C50 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\OVER_06.txt | regex ^WINDOW_GAIN listed rows only: windows over 1e-2 m 467 over 1e-1 m 120 largest 0\.9529 m, mean over all 5858 windows 0\.008430 m$ | exactly 1
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\tools\read_over.py | 6c10a294d4ed6d3201b7c4f48227e861bbea6fe3b798225730b200c036f4e1f4
N01 | nocode | 本会话的设计、动作和没有做的事；如实列出
N02 | nocode | 由上面几行和条文推出的判断与建议
```

