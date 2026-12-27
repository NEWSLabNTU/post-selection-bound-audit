# 交付 CL1017-02：撤回各项做到哪一步、DenseTNT 08 主账本的开跑准备与条件读数、合同 r3 草稿

Tier 2 - 若写错，08 主账本会用错的入口、权重或顺序跑完一整份，要重算；或 r3 草稿把噪声又挂回主线读数。恢复：开跑脚本在开跑前逐项核摘要，r3 冻结前还有统筹把关与跨族复审 [C02][N01]。
Action: none
Inputs: 两份补充 [C01][C02]；118、133 上的只读记录；本地脚本、入口副本与 r3 草稿。服务器写入：133 上新建 `$W/entry_s08` 一次 [C56]。下游：统筹把关 r3 草稿；08 主账本等三个条件满足后由本会话开跑。

2026-12-11 20:50，「NDPNet 和 DenseTNT 训练准备（2）」执行会话写。时间为 UTC+08。

## 1 撤回与保留：各项做到哪一步

### 1.1 补充 1 第 1 节：停 118 上的 S7 等待程序（保留项）[C82]

- **偏离：停的时候它已经开跑。** 补充 1 要求停之前确认它还没开跑 [C03]。
- **实际次序：**
  - 20:07:54 等待程序看到 NDPNet 08 训完 [C06]；
  - 冒烟同一时刻开始，20:08:24 以 rc=0 结束 [C07][C08]；
  - 95 窗正式跑 20:08:24 开始 [C09]；
  - 我的停止脚本 20:11:24 才连上 118 [C10]。
- **为什么照停：** 停止脚本把读进程与发信号放在同一次调用里，没有“已开跑就不停”的分支 [N02]。补充 02 第 1 节对已开始的工作也是就地停下、记录、不删 [C04]。所以实际结果是：比开跑前就停多跑了 3 窗。
- **停法：**
  - 对会话 782963 发 TERM [C11]。
  - 停前该会话有 5 个进程 [C13]，其中 GPU1 上做前向的是 2652903 [C12][C83]。
  - 停后同一份记录里，该会话已没有进程 [C13]。
  - 20:12 只读复查，GPU1 为 24 MiB、0 % [C26]。
- **没碰训练：**
  - 停后 DenseTNT 08 训练进程 704281 仍在 [C14]。
  - NDPNet 08 训练在 20:07:54 之前已自己结束 [C06]。
- **做到哪一步：**
  - 正式跑写完 3 窗，三臂各有计时行 [C15]；第 4 窗写到一半，没有退出文件 [C16]。
  - 目录 `/home/thsxw/ndp_hours118_20261211` 留着不删，144,507,622 B [C17]。
- **冒烟里的一个观察，只限 NDPNet、118 GPU1、入口 r1、2 窗 308 行：**
  - 零幅 V0 臂与同次跑的主臂 M 逐位相同的行数为 0 [C18][C24]，最大绝对差 8.58e-6 m [C19]；
  - R0 在 1e-3 m 容差内，最大 3.94e-7 m [C20][C21][C25]；
  - 两条负对照按要求失败 [C22][C23]。
  - 解读：在这张卡上，NDPNet 零幅 N2 没有逐位重现同次的主臂。NDPNet 噪声闸 V 若要求逐位，需要先在 243 自己的环境里测一次。这是观察，不是结论 [N03]。

### 1.2 补充 1 第 2 节：118 上 DenseTNT 零幅重现与测速（已撤回）[C81]

没有开始：没有部署，没有在 118 上写任何目录 [N04]。

### 1.3 DISPATCH_CL1017_DENSETNT_139_PREP.md（已撤回）[C05]

不是本会话的派发；本会话没有读它，也没有做任何事 [N04]。

## 2 DenseTNT 08 主账本（133 GPU0）：截至交付未开跑

### 2.1 开跑条件读数

| 条件 | 读数 | 判断 |
|---|---|---|
| 1 118 训完，回执写 30 轮 [C41] | 20:13 已完成第 13 轮 [C27]，回执不存在 [C28]；20:33 仍不存在 [C34]。按已测的每轮 6122.4–6332.8 秒、余 17 轮推算，训完约在 12-13 01:04–02:04，回执在那之后才写；这是估计 [C29][C30] | 未满足 |
| 2 133 GPU0 上 MTR 06 证书结束 [C42] | 20:13 与 20:33 卡上都是 MTR 06 证书进程 3777192 [C31][C35] | 未满足 |
| 3 盘够一份主账本，按 07 账本目录算 [C43] | 07 账本目录 29,016,860,839 B [C33]；/mnt/p5plus 可用 20:13 为 93,082,529,792 B [C32]，20:33 为 82,153,177,088 B [C36] | 满足，余 53.14 GB [C38] |

- **条件 3 在变：** 20 分钟里可用空间少了 10.93 GB [C37]。同时段 133 上在跑的是 MTR 06 证书 [C35]；谁在写盘，我没有查 [N05]。
- 若空间一直这样减少，条件 1 满足之前就可能不够。开跑脚本在开跑前会再核一次，不够就不开跑，我报告统筹 [C60][N05]。

### 2.2 入口不认 08，以及修法

- **问题：** 133 上绑定的入口只认 06、07 两颗种子。
  - `run_ledger_133.sh` 的种子 case 只放 20261006、20261007，别的种子以退出码 2 结束；它由 adapt.sh 第 17 行写出 [C45]。
  - `predict_ledger_133.py` 第 53 行的 expected_order 只有 06、07 两个顺序摘要 [C46][C47]。用 08 跑，会在载入权重时 KeyError [N06]。
  - 所以补充 02 说的“入口与 06、07 相同，只换种子” [C44]，用原入口做不到。
- **修法：**
  - 不动 `$W/entry`（06、07 用的那份）。
  - 新建 `$W/entry_s08`：8 个文件照抄，其中两个文件共换 3 行 [C53]：
    - `predict_ledger_133.py`：expected_order 加上 20261008 的顺序摘要，摘要值与下面三处出处相同 [C51][C48]；
    - `run_ledger_133.sh`：case 加 20261008，cd 改到 `$W/entry_s08` [C52]。
  - 前向代码、动作表、窗口表与环境都没动。
- **08 顺序摘要的出处，三处一致：**
  - census 的 coverage_total.json [C48]；
  - 118 上 08 训练自己记下的 run 字段 [C49]；
  - 118 上 order_20261008.jsonl 文件本身 [C50]。
- **核对：**
  - 本地静态核对 PASS [C54]。
  - 133 部署 20:32 PASS [C56][C57]：部署脚本先核 `$W/entry` 的 8 个文件与 133 manifest 一致，再写 entry_s08 并核摘要。
- **定性：** 我把这一处当作工程修理，因为改的是种子准入与顺序证书表，不是前向。统筹若要别的做法，在开跑前告诉我即可，最早开跑在 12-13 01:04 之后 [C29]。entry_s08 留在 133 上，不删。

### 2.3 开跑做法，照 07 [C44]

- **拷贝（S4）：** 用 `transfer08.py` [C61]，由 transfer07.py 改了路径、种子、记录目录与回执检查模块。
  - 118 上读权重与回执的 sha256。
  - 回执按 `receipt_check08.py` 核 [C62]：exit_code 0；30 轮；adam 最大步 727,320 [C84]；run 字段含 08 的顺序摘要；checkpoint_sha256 与字节数等于权重。
  - 文件写到 133 的 `checkpoints/densetnt/20261008/`；已有文件必须逐字节相同。
  - 回执由 118 上的 seed_control.py 写，字段与 07 的回执相同 [C58][C59]。
- **开跑：** 用 `launch08_01.sh` [C60]，与 launch07 同一套：PYTHONPATH、GPU UUID、脱离会话、launch.json。
  - supervise 文本与 07 相比，只差种子与入口目录 [C55]。
  - 开跑前再核五项：entry_s08 的摘要；133 上的回执与权重；卡上没有计算进程；可用字节不少于 07 账本目录；输出目录不存在。任何一项不过就不开跑 [C60][N10]。
- **首段进度与之后：**
  - 用 `read08.sh solo` 读首段进度 [C63]，它由 07 的 read133.sh 只改了种子列表。
  - 看到第一窗提交后放开等待，之后约每 60 分钟只读一次，直到出现 exit_code.txt 并完成回读 [C64]。
  - 回读沿用 07 的 readback133.sh 与 check_readback.py，种子是参数 [N07]。
- **失败：** 不重跑，报告日志尾、退出码、已提交窗数 [C65]。

### 2.4 等条件的办法

- **本地只读等待程序：** `wait08.py`，20:33:19 起跑 [C39][C40]。
  - 每 60 分钟读一次 118 与 133；回执出现后，改为每 30 分钟一次。
  - 条件 1、2 都满足时退出，叫醒本会话；由本会话传权重并开跑。
  - 以下情况也退出：回执异常；训练进程没了而没有回执；连续三次连不上；到 12-14 12:00。
  - 它不传文件，也不开跑。
- **依赖：** 它跑在这台 PC 的 Claude 应用里。应用关掉，它就停，也就没有东西叫醒本会话 [N08]。
- **读的范围：** 每次在 133 读 nvidia-smi 与 MTR 进程 3777192 的一行 ps，不碰 MTR 的文件 [N08]。
- **20:33 两台机器上的全部运行：**
  - 118 GPU0：DenseTNT 08 训练（704273、704281）；
  - 118 GPU1：空，24 MiB、0 % [C66]；
  - 133 GPU0：MTR 06 证书 [C35]。

## 3 合同 r3 草稿

- **文件：** `contract_r3\DRAFT_CONTRACT_R3_20261211.md`，sha256 `08b8c54d4f7cbafdfc60c028f08b541d316c5f863f6506faf11dd9e6e78fc0f4` [C67]；commit_gate 回执 `CLAIMS_DRAFT_CONTRACT_R3_20261211_2.txt`，PASS [C68]。
- **内容：**
  - 改动 R3-01 至 R3-14：每处列 r2 原文行与新文本。
  - 读取器 R1 的规格 R1-1 至 R1-7，只写规格，不写代码。
  - 草稿第 4 节是交统筹定的点和我的判断 [C69]：E8 后备条件的改写；T1 偏离 A04（单次读取、噪声闸在先）是否另记；N0 入口的 N2 含 O。
- **第一次过闸被拒：**
  - REFUSE，5 处 [C70][C71]。全是标注问题：四处缺标签，一处 claims 行里的竖线没转义。没有 NO MATCH [C72]；有一条失败的声明，是 C92 的解析错误，闸没能比较 [C90]。
  - 被拒版留作 `DRAFT_CONTRACT_R3_20261211.refused01.txt` [C73]，被拒回执留作 `CLAIMS_DRAFT_CONTRACT_R3_20261211.txt`。
  - 改动的是第 57、190、197、203、329 行，共五处，都是补标签或转义竖线，没改实质 [C74]。
- **N2 不含 O 对 N0 入口的影响：**
  - 补充 02 定 N2 不含 O [C75]。
  - 现有 N0 入口 r1–r3 的 N2 臂直接用主账本的动作表，含 O [C69]，噪声生产前要改。
  - 改入口不在本件范围；本件也没有跑任何噪声前向 [C76]。

## 4 读写范围

- 补充 02 的访问块只列了 PC 上的读写 [C77]。118、133 上的读写都按第 3 节做，那里写明“发出本件即是放行” [C78]。
- **访问块以外读的本线旧文件（为第 2.2 节）：**
  - `cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\` 下的 adapt.sh、manifest.txt、predict_ledger_133.py [C45][C46]；
  - `...\ndpnet_densetnt_prep\census\coverage_total.json` [C48]。
- **118：** 只读三类（条件、顺序与回执格式、等待程序每次的读数）。
- **133：**
  - 只读：条件；
  - 写：`$W/entry_s08` 一次 [C56]。
- **没有做的事：** 没读标签；没发信号给别人的进程；没用 sudo [N09]。

## 5 文件与摘要

摘要全部由 delivery_facts08.py 读出 [C79]，输出见 `dense08_ledger\outputs\DELIVERY_FACTS_08_20261211.txt` [C80]。

## 6 还开着的

- 08 开跑：等条件 1、2；条件 3 在开跑时再核。
- r3：等统筹把关。
- 撤回项留下的 118 目录，以及 133 上的 entry_s08，都留着不删。

## 7 本件第一次过闸被拒

- 第一次过闸被拒 2 处，都是标注问题；没有 NO MATCH，也没有失败的声明 [C85][C86][C91]。
- 被拒版留作 `DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.refused01.txt` [C87]，被拒回执留作 `CLAIMS_DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.txt`。
- 改动的两行（第 67、88 行）[C88][C89]：
  - 第 67 行去掉手写的顺序摘要，改为指向第 2.2 节的三处出处，并补上 [C48]；
  - 第 88 行补上 [C60] 与 N10。
- 另外三处改动：第 7 行的时间行恢复为占位符，由过闸重填 [C87]；新增本节 [C87]；claims 块加了 N10 与 C85–C89 [C87]。

## 8 第二次过闸被拒，统筹答复后改正

- 第二次过闸被拒 1 处，是 C86 NO MATCH [C95]。
  - C86 数的是 commit_gate 不会打印的词 MISMATCH [C98]，数到的是 C72 回显的正则文本。它所说的事实成立：第一次被拒没有失败的声明。
  - 我按补充第 63 行停下 [C97]，写了停止报告 `STOP_CL1017_02_DELIVERY_GATE_20261211.md`。
- 统筹答复 05 定为写法问题，要我照停止报告第 3 节的修法改 C86、C72，重过闸后交出 [C92][C93]。
- 答复 05 另外认可 entry_s08，并定 08 主账本照常开跑、不等交付 [C99][C100]。
- 被拒版留作 `DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.refused02.txt` [C94]，被拒回执留作 `CLAIMS_DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211_2.txt`。
- 与 refused02 相比的改动，逐块见差异输出 [C96]：
  - 第 7 行：时间行恢复为占位符 [C96]；
  - 第 117 行：C72 那句改为没有 NO MATCH，另记 C92 的解析错误 [C96]；
  - 第 149 行：C86 那句改为没有 NO MATCH、没有失败的声明 [C96]；
  - 新增本节；
  - claims 块：C72、C86 两行改为数以 NO MATCH 结尾的行，新增 C90–C100。

SUPERSEDED-OK CLAIMS_DRAFT_CONTRACT_R3_20261211.txt the refused receipt is kept by the supplement's rule; the _2 receipt is the PASS one and is cited separately
SUPERSEDED-OK DRAFT_CONTRACT_R3_20261211.refused01.txt the refused draft is kept on purpose; the gated draft is DRAFT_CONTRACT_R3_20261211.md

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_CL993_TASK3_REPLACED.md | 15be8f4b7555bd6b583a03cdd7bf2ccec8864bddf51915c4924338488660d5d4
C02 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
C03 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_CL993_TASK3_REPLACED.md | 21 | contains "停之前确认它还没开跑"
C04 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 18 | contains "已经开始的部署或测试就地停下"
C05 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 16 | contains "DISPATCH_CL1017_DENSETNT_139_PREP.md"
C81 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 17 | contains "118 上的 DenseTNT 零幅重现与测速"
C82 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 19 | contains "停掉 118 上 NDPNet 工时实测的等待程序"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_stop118_01.txt | 16 | contains "2026-12-11T20:07:54+08:00 SEED_COMPLETE_SEEN"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_stop118_01.txt | 62 | contains "2026-12-11T20:07:54+08:00 SMOKE_START"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_stop118_01.txt | 63 | contains "2026-12-11T20:08:24+08:00 SMOKE_END rc=0"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_stop118_01.txt | 67 | contains "2026-12-11T20:08:24+08:00 RUN_START"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_stop118_01.txt | 1 | contains "PC_START 2026-12-11T20:11:24"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_stop118_01.txt | 95 | contains "SIGNAL_TERM 782963"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_stop118_01.txt | 92 | contains "/home/thsxw/ndp_hours118_20261211/code/n0_ledger.py --model ndpnet --seed 20261006"
C83 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_stop118_01.txt | 10 | contains "GPU-911e7491-9515-5b40-860a-2a3e24c60be8, 2652903"
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_stop118_01.txt | regex ^ *\d+ +\d+ +\d+ +782963 +thsxw  | exactly 5
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_stop118_01.txt | 104 | contains "formal_20261008_gpu0/seed_worker.py"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 94 | contains "RUN_WINDOW_SETUP_LINES 3"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 109 | contains "RUN_EXIT_FILE absent"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 126 | contains "144507622"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 55 | contains ""bitwise_equal": 0"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 56 | contains "8.579617087889346e-06"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 63 | contains "3.941687509723124e-07"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 64 | contains ""outside_tolerance": 0"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 49 | contains ""R0": "fails as required""
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 50 | contains ""V0": "fails as required""
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 54 | contains ""rows": 308"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 15 | contains ""tolerance_m": 0.001"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 7 | contains "1, GPU-911e7491-9515-5b40-860a-2a3e24c60be8, 24 MiB, 0 %"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\cond118_dense08_01.txt | 33 | contains ""epoch": 13, "seconds": 6219.435902024619"
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\cond118_dense08_01.txt | 35 | contains "COMPLETE_JSON absent"
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\ETA08_20261211.txt | regex ^estimated training end 12-13 01:04 to 12-13 02:04 \(\+0800\), before the completion receipt is written$ | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\ETA08_20261211.txt | regex ^epoch seconds min 6122\.4 max 6332\.8; remaining epochs 17 of 30$ | exactly 1
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cond133_dense08_01.txt | 8 | contains "3777192, /mnt/p5plus/thsxw/mtr_womd06_certificate_133_replay_20261210/env/bin/python, 1018 MiB"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cond133_dense08_01.txt | 12 | contains "93082529792  91% /mnt/p5plus"
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cond133_dense08_01.txt | regex ^29016860839\t/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261007$ | exactly 1
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_20261211_01.log | 8 | contains "COMPLETE_JSON absent"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_20261211_01.log | 16 | contains "MTR_PID 3777192"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_20261211_01.log | 17 | contains "AVAIL 82153177088"
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DELIVERY_FACTS_08_20261211.txt | regex ^available 20:13 reading 93,082,529,792 B; first wait poll \(2026-12-11T20:33:20\+08:00\) 82,153,177,088 B; drop 10,929,352,704 B = 10\.93 GB$ | exactly 1
C38 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DELIVERY_FACTS_08_20261211.txt | regex ^07 ledger directory 29,016,860,839 B; margin at first poll 53,136,316,249 B = 53\.14 GB; ratio 2\.831$ | exactly 1
C39 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_20261211_01.log | 1 | contains "WAIT08_START 2026-12-11T20:33:19"
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08.py | 1de8578ac0166390eca3df50a5569674f88ef74a9cfc5b858889b4420dc15cfe
C41 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 36 | contains "完训回执写着 30 轮"
C42 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 37 | contains "MTR WOMD 06 证书的计算已经结束"
C43 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 38 | contains "按 07 账本目录大小算"
C44 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 41 | contains "只换种子、权重和输出目录"
C45 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\adapt.sh | 17 | contains "case "$SEED" in 20261006\|20261007) ;; *) exit 2;; esac"
C46 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 53 | contains "expected_order={20261006:'0ac5dd553f093291dc618f186bba06f6e3b7b1b9e0f6a9992a285342bead653d',20261007:'2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611'}"
C47 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
C48 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\coverage_total.json | 49 | contains ""sha256": "9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d""
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\order118_dense08_01.txt | 15 | contains ""order_sha256": "9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d""
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\order118_dense08_01.txt | 90 | contains "9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d  /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final/order_20261008.jsonl"
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\run_ledger_133.sh | 50467547be0081e452ea91eaac6b567b13a5914d535ecaf03382e0cb88ca541c
C53 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\ENTRY_S08_DIFF_20261211.txt | regex ^\+[^+] | exactly 3
C54 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_ENTRY_S08_20261211.txt | regex ^RESULT PASS$ | exactly 1
C55 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_S08_SCRIPTS_20261211.txt | regex ^supervise text equals launch07 after substitutions: True$ | exactly 1
C56 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\deploy_entry_s08_01.txt | 9 | contains "DEPLOY_PASS"
C57 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\deploy_entry_s08_01.txt | 1 | contains "PC_START 2026-12-11T20:32:29"
C58 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\order118_dense08_01.txt | 82 | contains "record=dict(epoch=state["epoch"],run=state["run"],bytes=checkpoint.stat().st_size,"
C59 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\order118_dense08_01.txt | 85 | contains "write_receipt(launch/(name+".complete.json"),receipt)"
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts\launch08_01.sh | 1f1b6e12bdb4b7f5a45427a6ea903631bcc5e6fa0029c85514d24343cf15fb2b
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\transfer08.py | fe33e75cb4f6816af7c5e8e0af57524755e2f0bd299368f42556b5c09b504155
C62 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\receipt_check08.py | 6f74e68fa9cad617d4b7dd75342a5ee82243aa6ed673a1a92571cbec4c4c9969
C84 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\receipt_check08.py | 24 | contains "('adam_max_step', r.get('adam_max_step'), 727320)"
C63 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts\read08.sh | 1ada849dc773255fb06c1693f90a03df76d4530d71d16e16d0e0ccccb01c9ba5
C64 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 42 | contains "看到首段进度后放开等待"
C65 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 43 | contains "不重跑，停下报告日志尾、退出码、已提交窗数"
C66 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_20261211_01.log | 4 | contains "1, GPU-911e7491-9515-5b40-860a-2a3e24c60be8, 24 MiB, 0 %"
C67 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 08b8c54d4f7cbafdfc60c028f08b541d316c5f863f6506faf11dd9e6e78fc0f4
C68 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_DRAFT_CONTRACT_R3_20261211_2.txt | regex ^RESULT: PASS$ | exactly 1
C69 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 282 | contains "N2 不含 O 对噪声入口的影响"
C70 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_DRAFT_CONTRACT_R3_20261211.txt | 89 | contains "flags: 5"
C71 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_DRAFT_CONTRACT_R3_20261211.txt | 95 | contains "RESULT: REFUSE"
C72 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_DRAFT_CONTRACT_R3_20261211.txt | regex NO MATCH$ | exactly 0
C73 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.refused01.txt | 98a732ba183a450ad1ef42cca97f895e683dfe4c2c278d419e4b1c56ec2d5b1c
C74 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_REFUSED_DIFF_20261211.txt | regex ^changed blocks 5: replace refused 57-57 gated 57-57; replace refused 190-190 gated 190-190; replace refused 197-197 gated 197-197; replace refused 203-203 gated 203-203; replace refused 329-329 gated 329-329$ | exactly 1
C75 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 30 | contains "N2 不含 O，照登记第 55 行"
C76 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 65 | contains "本件范围内跑任何噪声前向"
C77 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 71 | contains "analysis_spec"
C78 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 44 | contains "发出本件即是放行"
C79 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\delivery_facts08.py | 54392480f6ea09bf62a2ea248df60db0893eb36ad960447306a286de7d0533b8
C80 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DELIVERY_FACTS_08_20261211.txt | regex ^08b8c54d4f7cbafdfc60c028f08b541d316c5f863f6506faf11dd9e6e78fc0f4 contract_r3/DRAFT_CONTRACT_R3_20261211\.md$ | exactly 1
C85 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.txt | 98 | contains "flags: 2"
C86 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.txt | regex NO MATCH$ | exactly 0
C87 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.refused01.txt | a9077e8b9947d4125757fef9df5a07fdfb4f42befb7638a25a7527b0eeee8559
C88 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.txt | 99 | contains "line 67: digest 9e516fca6f47"
C89 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.txt | 100 | contains "line 88: code assertion without claim"
C90 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_DRAFT_CONTRACT_R3_20261211.txt | regex ^claim C\d+ failed$ | exactly 1
C91 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.txt | regex ^claim C\d+ failed$ | exactly 0
C92 | sha | T5\cl1017_ndp08_243_and_118_reuse\REPLY_CL1017_05_NDP_DENSE_STOP.md | 695763a8d2bc1cc4ff4277c0b59dc3a2136c6e43f51abc45fd1be0a5042f9a0d
C93 | line | T5\cl1017_ndp08_243_and_118_reuse\REPLY_CL1017_05_NDP_DENSE_STOP.md | 15 | contains "照你第 3 节的修法改 C86、C72"
C94 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.refused02.txt | 946da8dd132c0aa2042fd044fd214be7655afc1de5edc73c63437086edaf0326
C95 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211_2.txt | 105 | contains "claim C86 failed"
C96 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\DELIVERY_REFUSED02_DIFF_20261211.txt | regex ^changed blocks 7: replace refused 7-7 gated 7-7; replace refused 117-117 gated 117-117; replace refused 149-149 gated 149-149; insert refused 155-154 gated 155-169; replace refused 235-235 gated 250-250; replace refused 245-245 gated 260-260; insert refused 249-248 gated 264-274$ | exactly 1
C97 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 63 | contains "出现 MISMATCH 仍须停下"
C98 | line | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 145 | contains "'NO MATCH'"
C99 | line | T5\cl1017_ndp08_243_and_118_reuse\REPLY_CL1017_05_NDP_DENSE_STOP.md | 25 | contains "认可，开跑就用它"
C100 | line | T5\cl1017_ndp08_243_and_118_reuse\REPLY_CL1017_05_NDP_DENSE_STOP.md | 20 | contains "不用等我"
N01 | nocode | Tier wording is the executor's own risk statement for this delivery.
N02 | nocode | Describes the executor's own stop script s7_stop118_01.sh as recorded; the record's lines 87 to 101 show the read and the signal in one call.
N03 | nocode | Interpretation of the two-window smoke; scope stated in the same sentence; no conclusion is drawn for other hosts.
N04 | nocode | Negative statement about the executor's own actions; no deployment record or directory exists for these items in the critical-path folder.
N05 | nocode | The cause of the free-space drop was not looked up; the launch script re-checks free bytes before launching.
N06 | nocode | Reading of the cited line: expected_order is indexed by the seed when the checkpoint is checked; no run was made with seed 08.
N07 | nocode | readback133.sh and check_readback.py take the seed as an argument; their 08 use is not yet run.
N08 | nocode | Operating condition of the executor's local waiter and its read scope; stated from the script wait08.py and poll133_08.sh.
N09 | nocode | Statement about the executor's own actions in this scope.
N10 | nocode | Lists the assert statements of launch08_01.sh, whose bytes C60 binds; the script has not been run.
```
