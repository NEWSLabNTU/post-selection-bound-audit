# N0 首小时交付：DenseTNT 零幅三臂实测结果、噪声工时（含与不含 O，含落地位移开销）、落地位移检查、存储、241 核对

Tier 1 - 若写错，噪声的工时与存储会按错的数排，代价是 133 的卡天；改正靠重算或重跑首小时。本线不读任何标签。
Action: none
Inputs: 统筹 12-07、12-08、12-11 的消息 [C01][C02][C03]；首小时在 133 上的 7 个结果文件，12-11 只读取回 [C04]；133 CPU 替身 standin_03、standin_04 的输出。写本文件时服务器写入次数为零。下游：统筹定噪声工时与正幅派发。

2026-12-11 15:44，NDPNet/DenseTNT 执行会话写。时间为 UTC+08。

## 1 首小时：做了什么，结果

- 作业按 12-08 的约定未改 [C05]：入口 r1（`n0_entry\n0_ledger.py`，4 KB 页，只跑零幅臂，不记落地位移）[C06][C07]；DenseTNT 20261006 权重，用模型预测器，95 窗 [C08][C09][C10]。
- 时间：作业 01:38:13 读到 07 账本 exit 0（账本 01:37:31 结束）[C11]；01:38:14 开跑 [C12]，02:05:36 结束且 rc=0 [C13]，共 27.4 分钟 [C14]；比较 02:05:43 退出 0 [C15]。
- 共卡：开跑时卡上有他人 teacup1117 的 CarlaUE4 与 python，卡已用 15,740 / 32,607 MiB [C16][C17][C18]。
- 三臂前向数：主臂 main_0 为 58,756，零幅 R0（N1_0）为 53,723，零幅 V0（N2_0）为 58,756 [C19][C20]。
- 与 06 主账本比：95 窗全部比过 [C21]；三臂逐行逐位相同，失败 0 [C22][C23][C24][C25]；权重一致 [C26]；R、V 两个负控按要求失败 [C27][C28]；闸 R、V 的部分检查 PASS [C29][C30]；主臂复现主账本 YES，总结果 PASS [C31][C32]。
- 首小时不读任何标签。

## 2 噪声工时（DenseTNT，133，按入口外推）

规则在首小时结果读出之前定好，写在 `n0_entry\first_hour\estimate_hours_r2.py` 里 [C33][C34]；下面的数由 `tools\first_hour_delivery_numbers_20261211.py` 从它的输出读出 [C90][C91]。规则是：按 L 分层算每次前向的秒数，加每窗准备时间，外推到全部窗；N1b 比 N1 多出的输入时间取 CPU 替身；正幅按零幅速率算。

- 实测速率：主臂每秒 105.82 次前向，R0 106.94，V0 104.44；每次前向墙钟里模型占 84.0%，输入占 15.5% [C35][C36][C37]。
- 检查“正幅与零幅速率相同”这一假设：替身上正幅与零幅的输入秒数之比，N1 为 0.9940，N1b 为 1.0008，N2 为 1.0111 [C38]。
- 每遍小时数（含落地位移）：M 8.794，N1 7.932，N1b 8.670，N2 含 O 8.919、不含 O 8.485，闸 R 7.929，闸 V 含 O 8.918、不含 O 8.484 [C39]。
- 方案 A 每颗：含 O 51.29 h，不含 O 49.98 h；三颗分别 153.86 h 与 149.95 h [C40][C41][C42]。
- 方案 B 每颗：含 O 101.09 h，不含 O 99.79 h；三颗分别 303.28 h 与 299.37 h [C43][C44][C42]。
- 落地位移的写入开销已算进上面各数：方案 A 每颗多 0.34 h，方案 B 每颗多 1.27 h [C40][C41][C43][C44]。按臂算，N1 每次前向 0.0227 ms，N1b 0.3530 ms，N2 每窗 1.473 ms [C45]。
- **这组数还不能直接用。** 同一批前向，入口外推的主臂一遍是 8.794 h，而 06、07 主账本实测 20.42 h、28.37 h，是它的 2.322–3.226 倍 [C46][C47]。若噪声跑按主账本的每次前向耗时，三颗方案 A 含 O 要 357.3–496.4 h [C48]。原因按统筹 12-11 第（2）件只读去查，另交文件；按哪个数排卡等那份文件 [C03]。

## 3 落地位移记录（统筹 12-08 第 2 点）

- 不改模型输入精度。从入口 r2 起，每次抽取按物体记录模型输入里实际落地的位移 x、y：存在表 landed 里，objects 为 <i8 [m]，dxy 为 <f4 [m, 21, 2]，没移动的帧为 NaN；N2 每窗一行；零幅不存，并断言每个被移动帧都恰好落地为 0 [C49][C50]。r3 在 r2 上只加了 64 KB 页，行内容和其余各行不变 [C51][C52][C83]。正幅跑用 r3 [C53]。
- 检查 D（记录的位移 = 写回后坐标减原坐标，`n0_entry\n0_landed_check_r2.py`）在 133 CPU 替身 standin_04（入口 r3）上跑过：DenseTNT 与 NDPNet 各 64,736 条记录，失败 0，单字段负控按要求失败 [C54][C55][C56][C57][C58][C59]。入口 r2 的 standin_03 上也是 PASS [C60][C61][C62][C63]。
- 同一替身上，P/T/U 检查与 K 检查对两个模型也都 PASS [C64][C65][C66][C67]。

## 4 存储

- 4 KB 页时，N1b 的每一行落地记录都超出索引页的本地容量 1,002 B [C68]，所以 r3 改为 64 KB 页：本地容量 16,422 B，N1b 无一超出 [C69][C83]。
- 逐页模拟的文件大小，在两种页大小下都与替身实测逐字节相等 [C70]。
- 64 KB 页时每颗：方案 A 含 O 82.47 GB、不含 O 81.00 GB；方案 B 含 O 201.63 GB、不含 O 200.16 GB [C71][C84][C72][C85]。估计器按替身每行字节数算，方案 A 含 O 为 83.44 GB [C73]。
- 133 在 12-11 15:11 可用 107.67 GB [C74]：方案 A 一次只放得下一颗，方案 B 一颗也放不下。腾挪的目标盘方案另交 [C86]。

## 5 241 窗口序号（统筹 12-08 第 1 点）

12-08 00:46 在 241 上只读核对过 [C75]。`WINDOWS.jsonl`（cde6c99c…）共 5,858 行，含 5,858 个不同的 scenario_id；集合摘要与文件顺序摘要都等于本线窗口表 [C76][C77][C78][C79][C80][C87][C88]。两边一致，正幅前向可以开始，但还要等正幅派发。

## 6 NDPNet 工时（统筹 12-08 第 4 点）

统筹 12-11 已定：NDPNet 08 训完后在 118 GPU1 实测，写前先查盘和环境 [C89]。这件还没做。NDPNet 08 推断约 12-11 20:05 训完 [C81]。

## 7 还开着的

- N2 是否含 O：留给合同 r3。上面含 O、不含 O 两个数都给了 [C02]。
- 三条大 δ 曲线（0.3、1.0、3.0 m）：在首小时实测之后、第一次正幅前向之前定 [C82]。
- 正幅跑：还没有派发。

## 8 引用的旧版文件

SUPERSEDED-OK n0_ledger.py the first hour ran entry r1 by the coordinator's 12-08 instruction; r2 and r3 are for positive runs and are cited separately
SUPERSEDED-OK SERVER_LIST_NUMBERS_20261211.txt the _02 output holds other numbers; this file stays the source of the numbers cited from it

```claims
C01 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261207_N0_RANGE_A.txt | 6 | contains "在 133 上做零幅三臂首小时实测"
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261208_N0_ACCEPT.txt | 5 | contains "工时含 O 和不含 O 两个数都给"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261211_THREE_TASKS.txt | 2 | contains "(1) 首小时交付现在写"
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\fetch_first_hour_01.txt | regex  OK$ | exactly 7
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261208_N0_ACCEPT.txt | 7 | contains "首小时作业按现有条件等 07 账本，不改"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\run_copy\receipt.json | 23 | contains ""n0_sha256": "dac5ce251557084fccfc90524eb5e4955852ea41f84622fe2303c285f1bc9a59""
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | dac5ce251557084fccfc90524eb5e4955852ea41f84622fe2303c285f1bc9a59
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\run_copy\receipt.json | 2 | contains ""model": "densetnt""
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\run_copy\receipt.json | 4 | contains ""predictor": "model""
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\run_copy\receipt.json | 5 | contains ""windows": 95"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 2 | contains "2026-12-09T01:38:13+08:00 LEDGER07_EXIT 0 finished_at 2026-12-09T01:37:31+08:00"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 46 | contains "2026-12-09T01:38:14+08:00 RUN_START"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 49 | contains "2026-12-09T02:05:36+08:00 RUN_END rc=0"
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\SERVER_LIST_NUMBERS_20261211.txt | regex ^first hour run .* = 27\.4 min \(measured\)$ | exactly 1
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 51 | contains "2026-12-09T02:05:43+08:00 COMPARE_EXIT 0"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 17 | contains "15740MiB /  32607MiB"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 30 | contains "1955709, /var/tmp/teacup1117_carla0916/CarlaUE4"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 31 | contains "1956027, /home/teacup1117"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\run_copy\receipt.json | 8 | contains ""rows": 58756"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\run_copy\receipt.json | 13 | contains ""rows": 53723"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 3 | contains ""windows_compared": 95"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 14 | contains ""bitwise_equal": 58756"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 20 | contains ""bitwise_equal": 53723"
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 26 | contains ""bitwise_equal": 58756"
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | regex "failing": 0 | exactly 3
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 5 | contains ""checkpoint_match": true"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 8 | contains ""R": "fails as required""
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 9 | contains ""V": "fails as required""
C29 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 31 | contains ""gate_R_partial": "PASS""
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 32 | contains ""gate_V_partial": "PASS""
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 33 | contains ""main_reproduces_ledger": "YES""
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 34 | contains ""result": "PASS""
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\estimate_hours_r2.py | b634e3b89ddabfff647b976ec31466097d8d9888fd66324a36262c195eb2ffc5
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\estimate_hours_r2.py | 6 | contains "fixed before the first hour"
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex ^arm main_0: forwards 58756 wall 555\.3 s rate 105\.82 fwd/s share model 84\.0% input 15\.5%$ | exactly 1
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex ^arm N1_0: forwards 53723 wall 502\.4 s rate 106\.94 fwd/s | exactly 1
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex ^arm N2_0: forwards 58756 wall 562\.6 s rate 104\.44 fwd/s | exactly 1
C38 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex ^stand-in positive/zero input seconds per forward: N1 0\.9940, N1b 1\.0008, N2 1\.0111$ | exactly 1
C39 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex ^hours per pass with landed: M 8\.794, N1 7\.932, N1b 8\.670, N2_with_O 8\.919, N2_without_O 8\.485, gate_R 7\.929, gate_V_with_O 8\.918, gate_V_without_O 8\.484$ | exactly 1
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex ^option A per seed with_O: 51\.29 h with landed, 50\.95 h without landed, landed adds 0\.34 h$ | exactly 1
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex ^option A per seed without_O: 49\.98 h with landed, 49\.65 h without landed, landed adds 0\.34 h$ | exactly 1
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex ^three seeds with landed: A_with_O 153\.86 h, B_with_O 303\.28 h, A_without_O 149\.95 h, B_without_O 299\.37 h$ | exactly 1
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex ^option B per seed with_O: 101\.09 h with landed, 99\.82 h without landed, landed adds 1\.27 h$ | exactly 1
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex ^option B per seed without_O: 99\.79 h with landed, 98\.52 h without landed, landed adds 1\.27 h$ | exactly 1
C45 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex ^landed cost: N1 0\.0227 ms/fwd, N1b 0\.3530 ms/fwd, gate R 0\.0198 ms/fwd, N2 1\.473 ms/window, gate V 1\.103 ms/window$ | exactly 1
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\SERVER_LIST_NUMBERS_20261211_02.txt | regex ^entry-inferred main pass M 8\.794 h; measured ledgers 06 20\.423 h, 07 28\.372 h$ | exactly 1
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\SERVER_LIST_NUMBERS_20261211_02.txt | regex ^ratio measured ledger / entry-inferred M: 06 2\.322, 07 3\.226$ | exactly 1
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\SERVER_LIST_NUMBERS_20261211_02.txt | regex scaled by the ratios 357\.3 to 496\.4 h | exactly 1
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 32 | contains "Stored in table landed(window_id, key, objects <i8 [m], dxy <f4 [m, 21, 2])"
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 35 | contains "at zero amplitude every moved frame is asserted to land exactly 0"
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 27 | contains "Added in r2, nothing else changed"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 42 | contains "Row content, keys and every other line are unchanged"
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 05657435c8ebc7aab1b301273521e0e5c9fb64d4713d2aaacbb65ea13c674061
C54 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R4_SUMMARY_20261208.txt | 38 | contains "d_dense result PASS failures 0"
C55 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R4_SUMMARY_20261208.txt | 39 | contains "d_dense count records 64736"
C56 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R4_SUMMARY_20261208.txt | 57 | contains "d_dense negative single_field fails as required"
C57 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R4_SUMMARY_20261208.txt | 103 | contains "d_ndp result PASS failures 0"
C58 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R4_SUMMARY_20261208.txt | 104 | contains "d_ndp count records 64736"
C59 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R4_SUMMARY_20261208.txt | 122 | contains "d_ndp negative single_field fails as required"
C60 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R3_SUMMARY_20261208.txt | 38 | contains "d_dense result PASS failures 0"
C61 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R3_SUMMARY_20261208.txt | 57 | contains "d_dense negative single_field fails as required"
C62 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R3_SUMMARY_20261208.txt | 103 | contains "d_ndp result PASS failures 0"
C63 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R3_SUMMARY_20261208.txt | 122 | contains "d_ndp negative single_field fails as required"
C64 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R4_SUMMARY_20261208.txt | 9 | contains "checks_dense result PASS"
C65 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R4_SUMMARY_20261208.txt | 73 | contains "checks_ndp result PASS"
C66 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R4_SUMMARY_20261208.txt | 21 | contains "k_dense result PASS"
C67 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_R4_SUMMARY_20261208.txt | 86 | contains "k_ndp result PASS"
C68 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\STORAGE_SIM_20261208.txt | 3 | contains "page 4096: index b-tree max local payload 1002 B; N1b forwards whose landed row exceeds it 2996460 (100.00%)"
C69 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\STORAGE_SIM_20261208.txt | 4 | contains "page 65536: index b-tree max local payload 16422 B; N1b forwards whose landed row exceeds it 0"
C70 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\COMPARE_SIM_R4_20261208.txt | regex ^RESULT EQUAL$ | exactly 1
C71 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\STORAGE_SIM_20261208.txt | 17 | contains "option A 82.47 (without landed 62.37)"
C72 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\STORAGE_SIM_20261208.txt | 18 | contains "option A 81.00 (without landed 60.90)"
C73 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | regex option_A_with_O_GB 83\.44, | exactly 1
C74 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\SERVER_LIST_NUMBERS_20261211.txt | regex ^133 /mnt/p5plus available at the 12-11 status 107,672,694,784 B = 107\.67 GB$ | exactly 1
C75 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\winidx241_01.txt | 6 | contains ""start": "2026-12-08T00:46:39+08:00""
C76 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\winidx241_01.txt | 19 | contains "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"
C77 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\winidx241_01.txt | 20 | contains "lines 5858"
C78 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\winidx241_01.txt | 22 | contains "unique scenario_id 5858"
C79 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\winidx241_01.txt | 23 | contains "sorted_set_sha256 d17eee363ad0de511a7b275c21651005f2b524c5d3fd9d5d792bfb77515feb30"
C80 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\winidx241_01.txt | 24 | contains "file_order_sha256 1c6343c6a135806e727b80ddaac05d77fa589aa2b96bf7949277f11ae9c026e4"
C81 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\SERVER_LIST_NUMBERS_20261211.txt | regex ^  rate since start: 4,099 updates/h -> end est\. 12-11 20:05  | exactly 1
C82 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261207_N0_RANGE_A.txt | 2 | contains "三条曲线等首小时实测之后、第一次正幅前向之前再定"
C83 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 400 | contains "db.execute('PRAGMA page_size=65536')"
C84 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\STORAGE_SIM_20261208.txt | 17 | contains "option B 201.63"
C85 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\STORAGE_SIM_20261208.txt | 18 | contains "option B 200.16"
C86 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261211_THREE_TASKS.txt | 2 | contains "133 盘位腾挪的目标盘你提方案"
C87 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\WINIDX_LOCAL_20261208.txt | 4 | contains "sorted_set_sha256 d17eee363ad0de511a7b275c21651005f2b524c5d3fd9d5d792bfb77515feb30"
C88 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\WINIDX_LOCAL_20261208.txt | 5 | contains "file_order_sha256 1c6343c6a135806e727b80ddaac05d77fa589aa2b96bf7949277f11ae9c026e4"
C89 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261211_THREE_TASKS.txt | 2 | contains "写前先查盘和环境"
C90 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\tools\first_hour_delivery_numbers_20261211.py | 95ef1552dffdbb4a39c04bebb8d5d7e9586bcaea4f646093b2bafee166f466a5
C91 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\FIRST_HOUR_DELIVERY_NUMBERS_20261211.txt | 5992645713ce61aaff28dee06ca57f324c6cdf5e2c91e984bd4ce2c046783643
```
