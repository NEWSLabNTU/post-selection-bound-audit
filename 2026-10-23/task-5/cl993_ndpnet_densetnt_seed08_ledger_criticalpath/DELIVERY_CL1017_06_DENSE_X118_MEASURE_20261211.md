# 交付 CL1017-06：118 GPU1 上 DenseTNT 零幅重现的测量结果 [C01]

Tier 1 - 若写错，统筹与负责人会按错的数判断闸 V 能否改判据、或整颗种子能否放 118。恢复：118 上的运行目录与对照行都留着，可以重算；结果不进任何读数 [N01]。
Action: none
Inputs: 补充 06 [C01]；133 上只读取出的 06 主账本 95 窗行 [C20]；118 GPU1 上的本次运行 [C30]。服务器写入：118 上新目录一处 [C27]；133 上不写 [C19]。下游：统筹与负责人判断闸 V。

写于 2026-12-11 22:05，「NDPNet 和 DenseTNT 训练准备（2）」执行会话。时间为 UTC+08。

## 1 结果

### 1.1 跨卡比对（首小时比对脚本原样）

- **逐位相同：三臂都是 0 行。** 主臂 58756 行里 0 行 [C40]，R0 53723 行里 0 行 [C41]，V0 58756 行里 0 行 [C42]。
- **首小时比对脚本的判定：** R 部分 PASS，V 部分 FAIL，总结果 FAIL [C43]。R0 全部在 1e-3 m 以内、首选相同，所以失败行数是 0 [C41]。主臂与 V0 是按逐位判，所以每一行都算失败 [C40][C42]。
- **两个负控照首小时的做法，都按要求失败 [C44]。**

### 1.2 选择翻转

- **三臂的首选模式（top_index）与 06 主账本不同的行数都是 0 [C45][C46][C47]。**
- 补充里说的“该臂的胜者”，我只按每行的首选模式数了 [C02]。动作之间谁胜要用选择规则或标签，这次没有算 [N02]。
- **首选模式不变，不等于首选轨迹不变。** 主臂与 V0 各有 18 行，首选模式本身的轨迹差超过 1e-3 m，最大 1.054 m [C48][C49]。

### 1.3 差多少

- **每行六个模式中最大的 |Δxy|（主臂，V0 与它相同）：** 中位 3.38e-6 m，99.9% 分位 0.626 m，最大 10.76 m [C50]。
- **超过 1e-3 m 的行：**
  - 主臂与 V0 各 75 行，R0 0 行 [C50][C51][C52]；
  - 分布在 95 窗中的 18 窗 [C53]；
  - 按动作类型：R 类 67 行、D 类 8 行，S0 与 O 类没有 [C54][C55]。
- **按模式拆：**
  - 首选模式超过 1e-3 m 的 18 行，最大 1.054 m [C48][C49]；
  - 其余五个模式超过 1e-3 m 的 74 行，最大 10.76 m [C56][C50]；
  - 六个模式按分数的排序，没有一行与 06 主账本不同 [C57]；
  - 75 行里有 5 行，六条轨迹作为一组仍一一对得上（在 1e-3 m 内），只是换了位置 [C58]。
- **分数：** 每行最大的分数差中位 9.9e-5，最大 0.859 [C50]。
- **R0：** 对 06 主账本 S0 行，最大差 1.53e-5 m [C41]。

### 1.4 118 自洽

- **同一次 118 运行里：**
  - V0 对主臂：58756 行全部逐位相同 [C59]；
  - R0 对主臂 S0：53723 行全部逐位相同 [C60]；
  - 这项自查的两个负控都按要求失败 [C61]。

### 1.5 速度、盘、08 训练

- **每秒前向数（三臂合计 171235 次前向）：**
  - 118：按墙钟 85.66，按纯模型时间 103.4 [C62]；
  - 133 首小时：按墙钟 104.28，按纯模型时间 125.7 [C63]；
  - 118 是 133 的 0.821 倍（墙钟）[C64]；95 窗用时 1999 s 对 1642 s [C65][C66]。
- **118 两块盘的可用字节（跑完）：** /home 125438930944，/mnt/renegade 52704628736 [C67][C68]。
- **118 GPU1 显存峰值：** 716 MiB；同期 GPU0 训练的平均利用率 71.1% [C69]。
- **DenseTNT 08 训练的用时：**
  - 开跑前读到第 13 轮，6219.4 s [C70]；
  - 跑完读到第 14 轮，6182.7 s [C71]；
  - 本次作业与第 14 轮重叠 1703 s，占该轮的 27.5% [C72]。
  - 第 14 轮没有变慢 [C70][C71]。但重叠只占该轮约四分之一，不足以说明整轮并行时的影响 [N02]。

### 1.6 额外读数与负控

- “按模式拆”一项是跑完后另加的只读读数，脚本 x118_modes.py 自带负控，按要求失败 [C73][C74]。它先在合成数据上测过，换位与平移两种情形都按预期计数 [C77]。
- 选择翻转脚本 x118_flips.py 也带负控，按要求失败 [C75]。
- 每一窗的输入摘要都与 133 首小时记录的相同，差异 0 窗 [C76]。

## 2 怎么读（这一节是推断）

- **这次比的不只是卡。** 两边有五处不同（第 4 节）[C80]，所以量到的是“118 这套环境”对“133 那套环境”的差别，分不出卡与软件各占多少 [N02]。
- **118 自洽只测了同一进程内三臂轮转的情形 [C59]。**
  - 主账本若在 118 上另起一次运行写，之后的 N2 是否与它逐位相同，这次没测 [N02]。
  - 133 上测过跨运行：首小时与主账本是两次运行，三臂逐位相同 [C81]。
- **闸 V 能不能改判据，我不判断，本件只测量 [C03]。**

## 3 做了什么（次序）

- 21:14 只读探查 118 [C10]：
  - GPU1 空着，24 MiB [C11]；
  - 08 训练第 13 轮 [C70]；
  - 可用 /home 127028576256 B，/mnt/renegade 52704632832 B [C12][C13]。
- 21:23 从 133 只读取出 95 窗的 06 主账本行：
  - 58756 行 [C20]；
  - 本地解压后行数与流摘要都与 133 报的一致 [C21][C22]；
  - 133 上什么也没写 [C19]。
- 21:23 在 118 部署 [C23]：
  - 新目录 /home/thsxw/dense_x118_20261211 [C27]；
  - 入口 r1 与 25 个文件过摘要 [C23]；
  - 9 个 DenseTNT 源文件与 118 训练用的那份逐一相同 [C24]；
  - 06 权重、95 窗输入 windows.jsonl 的摘要也对得上 [C25][C26]；
  - CPU 试跑 1 窗，rc=0 [C28]。
- 21:24 上传对照行，118 上摘要相同 [C29]；随后在 118 上重建对照账本 [C31]：
  - 58756 行 [C31]；
  - 流摘要与回读摘要都等于 133 报的 [C32]；
  - 账本里的权重摘要与 118 上的 06 权重相同 [C33][C25]。
- 21:24:51 作业起跑，PID 404596 [C30]：
  - 21:25:03 冒烟 2 窗 rc=0，正式跑开始 [C34][C35]；
  - 21:58:22 结束，rc=0 [C36]；
  - 随后三项比对依次跑完 [C37]。
- 22:01 加跑“按模式拆”的只读读数 [C73]。

## 4 两边环境的差别

| 项 | 133（06 主账本与首小时） | 118 GPU1（本次） |
|---|---|---|
| 显卡 | RTX 5090 [C82] | RTX 4090 [C83] |
| torch | 2.8.0+cu128 [C84] | 2.11.0+cu128 [C85] |
| numpy | 1.26.4 [C84] | 2.2.6 [C86] |
| cuDNN | 91002 [C84] | 91900 [C87] |
| utils_cython .so | 133 编的那份 [C88] | 118 训练编的那份 [C89] |
| 9 个 Python 源文件与配置 | 相同 [C24] | 相同 [C24] |
| 入口、权重、输入 | 入口 r1、06 权重、同一 windows.jsonl [C25][C26][C90] | 同左 |

## 5 边界

- 没读标签，没跑正幅，结果不进任何读数 [N01]。
- 没碰 08 训练的进程，只读了它的日志 [C70][C71]。
- 133 上只读 06 主账本，没碰 MTR 06 证书的进程与文件 [C19]。
- 没改闸 V，也没改合同 r3 [C03]。
- 本件的三种停止情形都没出现 [C04][N01]。
- 08 主账本的等待与开跑照补充 02 第 3 节进行，不受本件影响 [C05]。

## 6 工程记录（自行处理）

- **上传第一次失败。** Git Bash 把远程路径改写成了 Windows 路径，118 上的目录检查没过，没有写任何东西 [C91][C92]。加 `MSYS_NO_PATHCONV=1` 重传，成功 [C29]。
- **x118_flips.py 本地合成测试时报语法错误：** 字典键名带连字符。改成字符串键后，合成测试 6 项全过 [C94]；部署的是改后的版本 [C93]。
- **make_x118_scripts.py 第一次生成停在自己的断言上：** setup.py 被算进了比对清单。第一次没写出部署脚本；改为比对时不算 setup.py，因为 run03 里没有这个文件 [N03]。
- **对照行的取法：** 133 上只读查询，gzip 流到 PC，再传到 118 重建 [C19][C29]。补充允许“从 133 取比对所需的行”[C06]。
- **118 上的运行目录保留，没有删 [N03]。**

## 7 文件

- 结果汇总：`outputs\X118_SUMMARY_20261211.txt` [C95]，派生数 `outputs\X118_FACTS_20261211.txt` [C96]。
- 从 118 取回的结果：`dense_x118\results\` 下的 compare.json [C97]、flips.json [C98]、self_check.json [C99]、modes.json [C100]、job.log [C101]。
- 作业与脚本：
  - x118_job.sh [C102]；
  - x118_flips.py [C103]；
  - x118_modes.py [C104]；
  - build_ref.py [C105]；
  - make_x118_scripts.py [C106]；
  - xfer_x118.py [C107]；
  - summarize_x118.py [C108]；
  - facts_x118.py [C109]。
- 服务器调用记录：`seed08_prep\records\` 下的 probe118_x118_01、deploy118_x118_01、buildref118_x118_01、launch118_x118_01、read118_x118_01、modes118_x118_01；`dense_x118\records\` 下的取行、上传、取回记录 [N03]。

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_06_DENSE_X118_MEASURE.md | 58cf77a9f51b5c4edae3bcbfc70689afc372b4fb5bbdf985c0a5dca72de16434
C02 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_06_DENSE_X118_MEASURE.md | 29 | contains "每臂选出的首选模式（或该臂的胜者）"
C03 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_06_DENSE_X118_MEASURE.md | 46 | contains "不改闸 V，也不改合同 r3；本件只测量"
C04 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_06_DENSE_X118_MEASURE.md | 56 | contains "这三种都停下问我"
C05 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_06_DENSE_X118_MEASURE.md | 65 | contains "08 主账本的等待与开跑照补充 02 第 3 节"
C06 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_06_DENSE_X118_MEASURE.md | 54 | contains "从 133 取比对所需的行"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\probe118_x118_01.txt | 8 | contains "NOW 2026-12-11T21:14:48+08:00"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\probe118_x118_01.txt | 7 | contains "1, GPU-911e7491-9515-5b40-860a-2a3e24c60be8, 24 MiB"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\probe118_x118_01.txt | 50 | contains "127028576256"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\probe118_x118_01.txt | 51 | contains "52704632832  98% /mnt/renegade"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\scripts\fetch133_rows_01.sh | 2 | contains "read-only on 133: the 06 main-ledger rows of the 95 first-hour windows, gzip on stdout; nothing written"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\fetch133_rows_01.txt | 29 | contains "ROWS 58756 STREAM_SHA256 30218efeebdc7162d884ec8961ecaee2b276ee964f5e1f9818510ef51f2b4538 WINDOWS 95 ZERO_ROW_WINDOWS 0"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\fetch133_rows_01.txt | 33 | contains "LOCAL_STREAM rows 58756 sha256 30218efeebdc7162d884ec8961ecaee2b276ee964f5e1f9818510ef51f2b4538"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\fetch133_rows_01.txt | 34 | contains "RESULT OK"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\deploy118_x118_01.txt | 10 | contains "BUNDLE_FILES_OK 25"
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\deploy118_x118_01.txt | regex ^SAME [a-z] | exactly 9
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\deploy118_x118_01.txt | 22 | contains "CHECKPOINT 3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\deploy118_x118_01.txt | 23 | contains "WINDOWS_JSONL 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\scripts\deploy118_x118_01.sh | 4 | contains "J=/home/thsxw/dense_x118_20261211"
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\deploy118_x118_01.txt | 25 | contains "CPU_DRYRUN_END rc=0"
C29 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\push118_rows_02.txt | 5 | contains "REMOTE_SHA256 bd5b7fb954a6ea055af160285ad27f166319d45f2b9908546266858fb1e687ca BYTES 263952794"
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\launch118_x118_01.txt | 10 | contains "JOB_PID 404596"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\buildref118_x118_01.txt | 10 | contains "ROWS stream 58756 readback 58756 expected 58756 windows 95"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\buildref118_x118_01.txt | 14 | contains "REF_BUILD PASS"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\buildref118_x118_01.txt | 12 | contains "3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\job.log | 50 | contains "2026-12-11T21:25:03+08:00 SMOKE_END rc=0"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\job.log | 52 | contains "2026-12-11T21:25:03+08:00 RUN_START"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\job.log | 54 | contains "2026-12-11T21:58:22+08:00 RUN_END rc=0"
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\job.log | regex _EXIT 0$ | exactly 3
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 7 | contains "CROSS_ARM main_0 rows 58756 bitwise_equal 0 failing 58756 max_abs_m 10.75706305805852"
C41 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 8 | contains "CROSS_ARM N1_0 rows 53723 bitwise_equal 0 failing 0 max_abs_m 1.5259126485034358e-05"
C42 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 9 | contains "CROSS_ARM N2_0 rows 58756 bitwise_equal 0 failing 58756"
C43 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 6 | contains "checkpoint_match True result FAIL gate_R_partial PASS gate_V_partial FAIL"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 10 | contains "CROSS_NEGATIVES {"R": "fails as required", "V": "fails as required"}"
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 12 | contains "FLIPS_ARM main_0 rows 58756 top_flips 0"
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 13 | contains "FLIPS_ARM N1_0 rows 53723 top_flips 0"
C47 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 14 | contains "FLIPS_ARM N2_0 rows 58756 top_flips 0"
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\modes.json | regex "top_over_1e3": 18, | exactly 2
C49 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\modes.json | regex "top_mode_max_abs_m": 1.05365042761332, | exactly 2
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 12 | contains "over_1e-3_m 75 xy_q [3.3768861271710193e-06, 7.630129402969033e-06, 1.1444955816841684e-05, 0.6255709989449911, 10.75706305805852] scores_q [9.918212890625e-05, 0.0002079010009765625, 0.00034332275390625, 0.0005436754226685395, 0.8593649864196777]"
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 14 | contains "over_1e-3_m 75"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 13 | contains "over_1e-3_m 0"
C53 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\modes.json | regex "over_1e3_windows": 18, | exactly 2
C54 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\modes.json | regex "R": 67, | exactly 2
C55 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\modes.json | regex "D": 8$ | exactly 2
C56 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\modes.json | regex "other_over_1e3": 74, | exactly 2
C57 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\modes.json | regex "score_order_differs": 0, | exactly 3
C58 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\modes.json | regex "set_match_rows": 5, | exactly 2
C59 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 16 | contains "SELF_V0 rows 58756 bitwise_equal 58756 top_differs 0"
C60 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 17 | contains "SELF_R0 rows 53723 bitwise_equal 53723 outside_tolerance 0"
C61 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 15 | contains "negatives {"R0": "fails as required", "V0": "fails as required"}"
C62 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 3 | contains ""forwards": 171235, "model_s": 1655.479, "forwards_per_model_s": 103.435, "forwards_per_wall_s": 85.66"
C63 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 4 | contains ""forwards": 171235, "model_s": 1362.419, "forwards_per_model_s": 125.684, "forwards_per_wall_s": 104.284"
C64 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_FACTS_20261211.txt | 4 | contains "RATE_RATIO_118_OVER_133 per_model_s 0.823 per_wall_s 0.821"
C65 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 1 | contains "wall_s 1999.0 rc 0"
C66 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 2 | contains "wall_s 1642.0 rc 0"
C67 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 22 | contains "DF / avail_B 125438930944"
C68 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 23 | contains "DF /mnt/renegade avail_B 52704628736"
C69 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 24 | contains "gpu1_mem_MiB_max 716 gpu0_util_mean 71.1"
C70 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 18 | contains "EPOCH08_BEFORE epoch 13 seconds 6219.435902024619"
C71 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 19 | contains "EPOCH08_AFTER epoch 14 seconds 6182.679221028462"
C72 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_FACTS_20261211.txt | 3 | contains "OVERLAP_JOB_EPOCH14 seconds 1703 share_of_epoch14 0.275"
C73 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\modes118_x118_01.txt | 8 | contains "START 2026-12-11T22:01:16+08:00"
C74 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\modes.json | regex "negative_top_move": "fails as required" | exactly 1
C75 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 11 | contains "FLIPS windows_read 95 input_digest_mismatch 0 negative fails as required"
C76 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 11 | contains "input_digest_mismatch 0"
C77 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\outputs\TEST_X118_MODES_20261211.txt | 2 | contains "TEST_X118_MODES PASS"
C80 | nocode | 第 4 节表中五行不同（显卡、torch、numpy、cuDNN、.so），各行另有出处声明
C81 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 14 | contains ""bitwise_equal": 58756"
C82 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 16 | contains "NVIDIA GeForce RTX 5090"
C83 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\job.log | 16 | contains "1  NVIDIA GeForce RTX 4090"
C84 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\fetch133_rows_01.txt | 28 | contains "numpy 1.26.4"
C85 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\probe118_x118_01.txt | 16 | contains "PKG torch 2.11.0+cu128"
C86 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\probe118_x118_01.txt | 15 | contains "PKG numpy 2.2.6"
C87 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\probe118_x118_01.txt | 20 | contains "TORCH_CUDA 12.8 cudnn 91900"
C88 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\manifest.txt | 1 | contains ""sources/densetnt/formal/native/utils_cython.cpython-310-x86_64-linux-gnu.so": "3df59765c2d2c50882095ad8c42b0aeafab5dc898eab30aad9728ea0c61c5e4e""
C89 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\probe118_x118_01.txt | 28 | contains "ed24a156c39f6b7a81c09a9a74cb7a9c2a39ed6d9548b6f220484c10fb9178e3  ./native/utils_cython.cpython-310-x86_64-linux-gnu.so"
C90 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\code\n0_ledger.py | 37 | contains "WINDOWS_SHA = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'"
C91 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\push118_rows_01.txt | 2 | contains "REMOTE C:/Program Files/Git/home/thsxw/dense_x118_20261211"
C92 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\push118_rows_01.txt | 8 | contains "RESULT FAILED"
C93 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\scripts\deploy118_x118_01.sh | 6315 | contains "d8c6b98dde8171549bbddc4d8bd7f242c01c229b3964aadd152a31d0ed9e5386  code/x118_flips.py"
C94 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\outputs\TEST_X118_TOOLS_20261211.txt | 7 | contains "TEST_X118_TOOLS PASS"
C95 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | e0d2e2167fd8709ed41bfd690a2c19f9b3006859fbe12102dea7b261e00ca65c
C96 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_FACTS_20261211.txt | 96dd35596750d4726725f35d2d90db22cb1f7d2c0091ca1a0758ab0885c086e8
C97 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\compare.json | c62ff849d8ed650c8f323367520bc2b389fbecc1c5a55fc1ec21982eb0dc201b
C98 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\flips.json | 97c840332a7c250f0ddc8916b1513db33edcef01e594db47815016877b703772
C99 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\self_check.json | b079d4ee4d2d28053c14162fe4a9fb022c9387c2b3f4ea29bab6a2d937e7545e
C100 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\modes.json | 9849fd5651aaea2f8579b29ab949a12879a21c621b37e334f1c82b538b737b4b
C101 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\results\job.log | b51d07a6dcfc9e8102ec8bad57763155819c5a916de5758f79cfcd4c9861de9b
C102 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\code\x118_job.sh | ea7c91cc2d959b5893f4b7093e716e3e44ed1cbc7c365ef89f8761f368dcc800
C103 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\code\x118_flips.py | d8c6b98dde8171549bbddc4d8bd7f242c01c229b3964aadd152a31d0ed9e5386
C104 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\code\x118_modes.py | 5d3204096c599b50fdb97373e7d2a0a09d93f4a46e9e09dadfb881fd031c36b3
C105 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\code\build_ref.py | 5867f4e764b6cfe0e8eb360b6e84ba646ed52611d48c9c8159ca26cfa5d025fa
C106 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\tools\make_x118_scripts.py | fd1db7527755f6a014b87b8ef353b09ff6e8339ff978d16342ac54e7d072dcee
C107 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\tools\xfer_x118.py | 3bc929cb12f20958d66545e73b796cc1939c34ec7046645e443a9fcf2105c95a
C108 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\tools\summarize_x118.py | e4b87f312563127f81f1682434c2b38e9829393214b23f54d5951262d7baf31f
C109 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\tools\facts_x118.py | d114ca155dbd25f403db4852d8d9bdd39c40c4f469a402d21c737f972f1d8d02
N01 | nocode | 补充 06 的范围与边界由统筹给出，本会话照做；结果只是测量，不进读数
N02 | nocode | 执行会话对测量结果的推断，已在正文标明是推断
N03 | nocode | 执行会话自己的工程处理与文件放置，事后记录
```
