# CL788 补充 07 AutoBot 14 槽噪声输入越界报告

Tier 1 - 出错会使两模型的噪声输入披露失准，签字前可以重算。
Action: none
写于 2026-11-30 18:38（台北时间）。补充 07 及同摘要回执。[C01][C02]

AutoBot 的 2,915 个开发集窗口完成 10 组无标签统计，逐窗表有 29,150 行。三颗种子的逐窗输入摘要一致，合用这一次测量。Wayformer 的 31 槽回归在 10 组和三种窗口范围的汇总统计逐字段相等，逐窗 CSV 字节也一致。[C03][C04][C05][C06][C07][C08]

## 1 输入与随机流

241 上的 CL286 扰动输入来自 `/home/thsxw/cl131/formal_s20261007/cache_v2`。冻结清单与 30 份正幅运行记录绑定同一原始头。241 实测原始头和索引，三颗正式账本索引分别命中 2,915 个缓存分片摘要，差异各为 0。输入路径与完整 SHA-256 见[241 源输入清单](records/s07_autobot_input_01/AUTOBOT_SOURCE_SHA256_241.txt)，其中列出缓存与账本的 8 个头和索引，以及 5,830 个历史窗口文件。[C09][C10][C03][C11][C04][C12][C13]

241 在 18:30:22 至 18:33:34 执行一次只读采集。脚本验证原分片 SHA-256 和缓存成员名，再提取锚帧历史字段，保留源 dtype。回传归档为 4,424,519 字节，本机 SHA-256 与返回值一致。提取采用单进程、单线程、空闲 I/O 优先级。两次全量统计均在本机 CPU 运行。[C14][C15][C16][C17][C04][C18][C19][C05]

补充 06 的度量脚本参数化为 14 或 31 个非目标槽。冻结的 CL286 函数体原样调用，幅度序号和实验号沿原定义，窗口按 `window_id` 的 UTF-8 字节序编号。AutoBot 的 N1、N1b 每个候选窗各取 14L 条输入。N1b 每条输入的联合位移范数为单对象幅度的 √14 倍。14 槽替身的锚帧统计与完整冻结位移逐项一致。[C20][C21][C22][C23][C24]

## 2 越界

分母为 L>0 窗的输入数。向外比较扰动后的槽内最大有效距离与原槽外最小有效距离。N2 向内比较扰动后的槽外最小有效距离与原槽内最大有效距离。双侧新增以同一个未扰动动作作基线。替换动作先从槽外集合移除换入对象。有效距离沿原生写入器的锚帧 xy 范数和有效掩码，等距计为并列。逐窗表的 `boundary_comparable` 记录槽内外都有有效距离的输入数。[C25][C26][C27][C28][C24][C06]

| 实验 | 幅度 m | L>0 输入数 | 向外 数量 / 份额 | N2 向内 | N2 双侧扰动 | N2 双侧新增 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| N1 | 0.1 | 1,647,996 | 5,762 / 0.350% | — | — | — |
| N1 | 0.3 | 1,647,996 | 18,939 / 1.149% | — | — | — |
| N1 | 1 | 1,647,996 | 66,090 / 4.010% | — | — | — |
| N1 | 3 | 1,647,996 | 191,126 / 11.597% | — | — | — |
| N1b | 0.1 | 1,647,996 | 78,157 / 4.743% | — | — | — |
| N1b | 0.3 | 1,647,996 | 234,258 / 14.215% | — | — | — |
| N1b | 1 | 1,647,996 | 632,479 / 38.379% | — | — | — |
| N1b | 3 | 1,647,996 | 1,140,686 / 69.217% | — | — | — |
| N2 | 0.01 | 1,684,821 | 1,260,941 / 74.841% | 1,261,123 / 74.852% | 1,261,346 / 74.865% | 1,122 / 0.067% |
| N2 | 0.1 | 1,684,821 | 1,274,891 / 75.669% | 1,276,173 / 75.745% | 1,279,994 / 75.972% | 21,102 / 1.252% |

上表 N2 的原动作为 1,260,378 / 74.808%。双侧新增分别为 1,122 / 0.067% 和 21,102 / 1.252%。表中保留原生、删除和替换动作，替换动作为槽外候选进入最后一个占用槽的登记操作。[C24][C06][C29]

## 3 槽内名次违反

总体以输入数为分母，逐窗分位数对有输入的窗口等权。该度量用于描述 AutoBot 输入的排列。扰动前十组的名次违反计数均为 0。460 个 L=0 窗贡献每个 N2 幅度的 4,101 条原生或删除输入，两个幅度各有 31 条和 252 条名次违反。N1 被移动对象的名次差直方图随逐窗表与汇总交付。[C24][C30][C06][C29]

| 实验 | 幅度 m | 输入数 | 违反输入数 | 总体份额 | 窗中位数 | 窗 P90 | 窗最大值 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| N1 | 0.1 | 1,647,996 | 119,340 | 7.242% | 3.896% | 13.374% | 39.792% |
| N1 | 0.3 | 1,647,996 | 307,914 | 18.684% | 11.508% | 28.371% | 69.487% |
| N1 | 1 | 1,647,996 | 703,224 | 42.671% | 32.143% | 57.143% | 86.130% |
| N1 | 3 | 1,647,996 | 1,110,534 | 67.387% | 60.169% | 79.182% | 90.298% |
| N1b | 0.1 | 1,647,996 | 744,417 | 45.171% | 33.851% | 75.000% | 98.553% |
| N1b | 0.3 | 1,647,996 | 1,277,070 | 77.492% | 71.978% | 96.657% | 100.000% |
| N1b | 1 | 1,647,996 | 1,599,922 | 97.083% | 98.214% | 100.000% | 100.000% |
| N1b | 3 | 1,647,996 | 1,646,509 | 99.910% | 100.000% | 100.000% | 100.000% |
| N2 | 0.01 | 1,688,922 | 104,971 | 6.215% | 0.000% | 0.000% | 100.000% |
| N2 | 0.1 | 1,688,922 | 662,401 | 39.220% | 0.000% | 85.861% | 100.000% |

## 4 既有固定置换记录

AutoBot 的原始记录是 CL135 的 [s4_invariants.json](../cl135_seed2_formal_labelfree/results/s4_invariants.json)。第 4610–4611 行给出种子 20261007、epoch 100 的 checkpoint 路径和 SHA-256。第 4623 行起是固定置换记录，第 15434 行起是 7b-T 窗口名单。逐行验回名单中 100 个有候选的原生 S0 窗。每窗保持目标槽，依次反转非目标槽和应用三个固定的随机顺序，共 400 次。第 10432 行记录最大 xy 欧氏距离 **2.289378971909173 × 10⁻⁵ m**，Top-1 变化 **0 / 400**。本次复核使用原文件，模型调用次数为 0。[C31][C32][C33][C34][C35][C36][C37][C38]

## 5 验收与交付

- [AutoBot 逐窗 CSV](records/s07_autobot_rates_01/RANK_RATES_BY_WINDOW.csv)、[完整汇总](records/s07_autobot_rates_01/RANK_RATES_SUMMARY.json)及[独立读回输出](records/S07_AUTOBOT_READBACK_RAW.txt)。用原有窗口编号与 CL286 计数验回十组分母、计数、份额、分位数与 N1 直方图。[C30][C24][C06][C39]
- [验收计划](ACCEPTANCE_PLAN_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md)、[入口更正记录](ACCEPTANCE_PLAN_CL788_SUPP07_ENTRYPOINT_FIX_20261130.md)、[脚本及原始输出的 SHA-256 清单](SHA256SUMS_CL788_SUPP07_AUTOBOT_BOUNDARY.txt)。清单中 39 个文件读回摘要一致。[C40][C41][C42][C43]
- 初次第 0 步的本机清单解析将 CL286 的说明行误作数据，修正版跳过说明行后复核 30 份记录。首次 31 槽入口省略槽数参数，修正版补传参数后通过回归。首次输出和修正差异随交付保留。[C44][C03][C45][C46][C07]

| 角色 | 前提、背景和工具 | 用于 |
| --- | --- | --- |
| 前提 | 补充 07、同版回执和补充 06 汇总。[C01][C02][C47] | 输入范围和 31 槽回归基线 |
| 前提 | CL286 冻结函数、原始缓存与账本摘要、241 回执。[C20][C12][C11][C48] | 样本、随机流和分母 |
| 前提 | CL135 原始记录、7b-T 名单与运行脚本。[C31][C49][C50] | checkpoint、固定置换覆盖和差异 |
| 背景 | 噪声登记补充 03 的槽序原句及 CL137 原位换入对照。[C51][C52] | 历史记录来路 |
| 工具 | 参数化统计、241 提取与本机接收、替身和读回脚本。[C21][C53][C54][C55][C42] | 运行及验收 |

[本会话原始扫描](records/S07_CODEX_SCAN_RAW.txt)覆盖从收到补充 07 的第 6,611 行至第 7,107 行，共 60 次父层调用。删除、移动与进程信号命中均为 0。23 项写入匹配和 15 项重定向匹配来自本机编辑及记录，包含代码文本中的写操作。包装器本机记录由 241 第 3527 号请求、退出和回传原件补齐。扫描截点后新增本机清单、报告与提交检查回执。[C56][C57][C11][C53]

```claims
C01 | sha | cl805_wayformer_amendment_04/SUPPLEMENT_07_CL788_AUTOBOT_BOUNDARY.md | 36bc76682998d98a7bfb31e5a57c77fc110f6890e017a324ae9220ad08e5e0b5
C02 | sha | cl805_wayformer_amendment_04/CLAIMS_SUPPLEMENT_07_CL788_AUTOBOT_BOUNDARY_2.txt | 6a42d0f51ade7cd23c69f110122ea62702fd29b76fb63fe9d28db5d9db0a9eea
C03 | output | cl788_wayformer_ledger_stage_b/records/S07_STEP0_R2_RAW.txt | regex ^S07_CL286_LAUNCH_BINDINGS_PASS seeds=3 positive_runs=30 cache_headers=1$ | exactly 1
C04 | sha | cl788_wayformer_ledger_stage_b/records/S07_RECEIVE_RAW.txt | 9dad6fb504a5d6a7e34949b818c4a4a22cdd313de178aa2d1ce7bb64380095ef
C05 | output | cl788_wayformer_ledger_stage_b/records/S07_AUTOBOT_FULL_RAW.txt | regex ^S07_DONE .*"windows": 2915, "rows": 29150 | exactly 1
C06 | output | cl788_wayformer_ledger_stage_b/records/S07_AUTOBOT_READBACK_RAW.txt | regex ^S07_READBACK_PASS groups=10 partitions=30 rows=29150$ | exactly 1
C07 | output | cl788_wayformer_ledger_stage_b/records/S07_WAYFORMER_REGRESSION_RAW.txt | regex ^S07_REGRESSION_PASS groups=10 partitions=30 windows=2915 csv_bytes_equal=true$ | exactly 1
C08 | sha | cl788_wayformer_ledger_stage_b/records/s07_wayformer_regression_02/RANK_RATES_BY_WINDOW.csv | b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c
C09 | sha | cl286_noise_controls_execution/CODE_FREEZE_CL286.md | c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f
C10 | sha | cl286_noise_controls_execution/SPEC_CL286_v0_3.md | 4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3527_10.4.42.241/meta.json | e94e88b3b2d05309061c137ca6f51c1ae96dcf9deb6ccc44555fd84d931d4145
C12 | sha | cl788_wayformer_ledger_stage_b/records/s07_autobot_input_01/AUTOBOT_SOURCE_SHA256_241.txt | 153902b01f657ee9847e79d0afff2931b12ca7425fd8714ebbf761cb31e11233
C13 | output | cl788_wayformer_ledger_stage_b/records/S07_SOURCE_DIGESTS_RAW.txt | regex ^S07_SOURCE_DIGESTS_PASS root_files=8 window_files=5830 windows=2915$ | exactly 1
C14 | output | cl131_post_seed2_tools/phase_b/ssh_log/3527_10.4.42.241/stdout.txt | regex ^S07_REMOTE_DONE .*"bytes": 4424519 | exactly 1
C15 | output | cl788_wayformer_ledger_stage_b/records/S07_EXPORT_241_RAW.txt | regex ^\[ssh_log\] #3527 host=10\.4\.42\.241 rc=0$ | exactly 1
C16 | line | cl788_wayformer_ledger_stage_b/records/s07_export_autobot_241.sh | 1 | contains "nice -n 19 ionice -c 3"
C17 | line | cl788_wayformer_ledger_stage_b/code/export_autobot_s07.py | 75 | contains "def project"
C18 | sha | cl788_wayformer_ledger_stage_b/records/s07_autobot_input_01/autobot_anchor_history.tar.gz | a945540fce437b88f8d39216b568c41e686291d671d9ecf03a58f666b94cf144
C19 | sha | cl788_wayformer_ledger_stage_b/records/S07_WAYFORMER_FULL_R2_RAW.txt | 9260a2e2434ee4edc6ceec25d5009334cc30fe0b7b6b432daf4dd298de99130c
C20 | sha | cl286_noise_controls_execution/stageB/code/cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C21 | exec | cl788_wayformer_ledger_stage_b/code/rank_rates_s07_r2.py | 601799763ef02a3971f5991b71d3cddda3683cc968768d7bf326afe2efabb7a2
C22 | output | cl788_wayformer_ledger_stage_b/records/S07_FIXTURE_R2_RAW.txt | regex ^S07_FIXTURE_PASS$ | exactly 1
C23 | sha | cl788_wayformer_ledger_stage_b/code/rank_rates_s06.py | 00bb2dde60f5ace0667752af5a6b72b1af272510a06ff3b5f48ed92c15787af0
C24 | sha | cl788_wayformer_ledger_stage_b/records/s07_autobot_rates_01/RANK_RATES_SUMMARY.json | 2da116ee2ac3f074043fca9c829bf25b8771640cae8dfb4c119000aa20e41d58
C25 | line | cl788_wayformer_ledger_stage_b/REPORT_CL788_SUPP06_RANK_RATES_20261130.md | 39 | contains "向外事件用扰动后槽内最大有效距离与原槽外最小有效距离比较"
C26 | line | cl788_wayformer_ledger_stage_b/code/rank_rates_s07_r2.py | 229 | contains "def boundary"
C27 | line | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 627 | contains "object_dist_to_center = np.linalg.norm"
C28 | line | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 629 | contains "object_dist_to_center[obj_trajs_mask[..., -1] == 0] = 1e10"
C29 | line | cl788_wayformer_ledger_stage_b/code/rank_rates_s07_r2.py | 312 | contains "# A replacement appends the chosen candidate"
C30 | sha | cl788_wayformer_ledger_stage_b/records/s07_autobot_rates_01/RANK_RATES_BY_WINDOW.csv | 95322526ba6b582fb21ba991e70ac82571ff1079e48712a30049fbbf7861f60e
C31 | sha | cl135_seed2_formal_labelfree/results/s4_invariants.json | 95482a7bfe24e9ad72394c6efb11aaaeb5ed65c0545dc7be82cf1458fabf983e
C32 | line | cl135_seed2_formal_labelfree/results/s4_invariants.json | 4610 | contains "epoch=100-b32f9d9371c094e85.ckpt"
C33 | output | cl135_seed2_formal_labelfree/results/s4_invariants.json | regex ^ "permutation": \{$ | exactly 1
C34 | line | cl135_seed2_formal_labelfree/results/s4_invariants.json | 10432 | contains "2.289378971909173e-05"
C35 | output | cl135_seed2_formal_labelfree/results/s4_invariants.json | regex ^ "windows": \[$ | exactly 1
C36 | line | cl135_seed2_formal_labelfree/REPORT_CL135.md | 209 | contains "0 / 400"
C37 | line | cl131_post_seed2_tools/tools/cl131/invariants.py | 26 | contains "xy = np.hypot"
C38 | output | cl788_wayformer_ledger_stage_b/records/S07_CL135_PERMUTATION_RAW.txt | regex ^S07_CL135_FIXED_PERMUTATION .*"permutations": 400, "top1_changes": 0, "windows": 100 | exactly 1
C39 | sha | cl286_noise_controls_execution/stageB/fetched/s29/gates/GATE_K.json | aaa496a92b76132ad9750b313f49eebca6304b89daf882f60fd386943bdab0ff
C40 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md | d91bc4e0a84940a33c2ec702a59d4a1aba51d8a95b1d10dde5043d63652edf55
C41 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_SUPP07_ENTRYPOINT_FIX_20261130.md | e8d36d9cc88e165c29ec4176c927fc6400cfc753da9d91e947ec5f57d0950eb2
C42 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_SUPP07_AUTOBOT_BOUNDARY.txt | fee2d64b29b940fe75a5df09d46f9f23fcfad44913e3c4bb3cff36e0e43bbc7b
C43 | output | cl788_wayformer_ledger_stage_b/records/S07_MANIFEST_RAW.txt | regex ^S07_MANIFEST_PASS files=39$ | exactly 1
C44 | sha | cl788_wayformer_ledger_stage_b/records/S07_STEP0_RAW.txt | e1ccbaa97ee319f901780ea20faf5a05716c78209819ef2dec29d440e972ed27
C45 | sha | cl788_wayformer_ledger_stage_b/records/S07_WAYFORMER_FULL_RAW.txt | ca2e51e4e77a76c2f11ef86f3d93d9b2d0aa2e1eaf7bab9d6946f1c02b836fbe
C46 | sha | cl788_wayformer_ledger_stage_b/records/S07_ENGINEERING_CORRECTIONS.diff | 89ecb35058feb35be3d385010f9fa3ab142d614df35a79db0f74825d097aa5ab
C47 | sha | cl788_wayformer_ledger_stage_b/records/s06_rank_rates_01/RANK_RATES_SUMMARY.json | 5100458985aecef7a669d2ff7148185c2effc01b78170c5ed0476d56882e553c
C48 | sha | cl788_wayformer_ledger_stage_b/records/S07_EXPORT_241_RAW.txt | 5db47b135300d7363fafc4e5381ed82172b5eafe6a2ace48909637cf1272275b
C49 | sha | cl135_seed2_formal_labelfree/THROUGHPUT_7bT_WINDOWS.txt | cc7d9d5d92180c753437182d5f1b7a50d487d17f9de88b421e8d4b2b694217de
C50 | sha | cl135_seed2_formal_labelfree/s4.sh | d5f0f820d1cfcfd8e6fec298f88f163ad0b6ae50f628d80d2720878552296e63
C51 | sha | cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504
C52 | sha | cl137_inplace_equivalence/REPORT_CL137.md | 322025ec5684451214b784645d9fdeb9139849f0d0ab784df55921507bd1e5d7
C53 | exec | cl788_wayformer_ledger_stage_b/records/s07_export_autobot_241.sh | 6310faf3a9ea765c8fd309e16bb821a92bf1588e65a6105bca0659d16e75a298
C54 | exec | cl788_wayformer_ledger_stage_b/records/receive_autobot_s07.py | 52e98b12c7db5db20ee11978385b40ea0d7fbb0200f401a185419acf35c6e2c3
C55 | exec | cl788_wayformer_ledger_stage_b/records/check_rank_rates_s07_r2.py | 85f3989bf3e212dca55916420644dee9943450f80252414becacaa05fca71941
C56 | output | cl788_wayformer_ledger_stage_b/records/S07_CODEX_SCAN_RAW.txt | regex ^User marker line 6611; snapshot through line 7107; tool calls 60$ | exactly 1
C57 | exec | cl788_wayformer_ledger_stage_b/records/scan_cl788_s07.py | c62b36fe9d57507de61e87dae9cf580c5b97b7bd6927086411690a4652b20b97
```
