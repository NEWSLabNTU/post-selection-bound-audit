# 补充 CL1017-07：133 GPU0 的空档——先测零幅重现，过了就跑 0.1 m 噪声；08 训完后证书拆成 139、133 两段 [C01]

Tier 2 - 判错的代价是 133 GPU0 白占一天，或噪声与正式账本不在同一数值环境、做出来不能用，或证书分段拖住 DenseTNT 08 主账本；恢复途径：都不读标签，噪声与证书都按窗口段写、可重做，已有账本不改 [N01]。
Action: run [C02]

写于 2026-12-11 22:15，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\STEP0_ADD01_SUPP04_20261211.md` 的会话 [C03]（「MTR WOMD（241）」）。

## 0 依据

- 负责人 22:13 同意这个安排，并要求现在就写派发 [C04][C05]。
- 噪声照 19:27 的原则：不拖主线读数，但照做，先做 0.1 m [C06]。噪声结果以后另读，不进任何主线读数 [C07]。
- 发出本件即是放行，范围以本件写的为限 [N01]。

## 1 第一步：133 GPU0 上的零幅重现（06 证书中段跑完并验收之后）

- **为什么要测：** 噪声的零幅 N2 臂要与该颗正式账本逐动作逐位一致 [C08]。06 的正式账本在 241 上，07 的在 139 上 [C09]。
- **已有线索：** 12-10 你在 133 上重放 06 证书 4 窗、1,440 个动作，`mismatch` 为空、`matches: true` [C10]。所以有希望一致，但零幅 N2 对正式账本还没测过 [N01]。
- **做法：**
  - 选一颗（06 或 07，由你定），取它正式账本里的若干窗；
  - 在 133 GPU0 上算零幅 N2；
  - 与该颗正式账本逐行逐位比对，再照你已有的做法加一个负控。
- **判：**
  - 全部逐位相同：进第二步；
  - 有一行不同：不跑噪声，报告行数、最大差，以及首选是否翻转；133 GPU0 空到第三步。

## 2 第二步：0.1 m 噪声（只在第一步通过后）

- 跑通过的那颗：δ = 0.1 m，N1、N1b、N2 照登记 [C11][C12]，入口用 12-09 吞吐实测跑过的那一套 [C13]。
- 按窗口段跑：每段约 1–2 小时，每段有自己的收据，可续跑。
- 第三步的开始条件一满足，就不再起新段；正在跑的那段跑完就停。剩下的窗口留到以后有空卡再续。
- 不读标签，不打分 [N01]。

## 3 第三步：08 证书拆两段（08 训完、终态检查点照补充 04 核过之后）

- **139：** 先跑 08 正式账本，再跑证书的 A 段 [C14]。
- **133 GPU0：** 08 终态一核过就开始跑证书 B 段，与 139 的正式账本并行。
- **B 段多大：**
  - 用 133 上头一小时实测的速度定 B 段的窗口范围，保证 12-13 01:00 前跑完；
  - 133 证书以前三段实测相差一倍多（每秒 14–31 个动作）[C15]，所以按实测定，不按以前的数定。
  - A、B 两段合起来覆盖 5,858 窗，无洞无重叠，照 06 分段的先例验收 [C16]。
- **到点还没跑完：** B 段在窗口边界停，剩下的窗口交 139 接着跑。
- **12-13 01:00 交卡时（性质，不是建议）：**
  - 133 GPU0 上不剩本线的计算进程；
  - /mnt/p5plus 的可用字节不少于 DenseTNT 07 账本目录的大小，即 29,016,860,839 B [C17]。这是 DenseTNT 08 开跑前核的一项，不够它就不开跑 [C18]。
  - 你的输出要挪走的，挪到你的长期存放处。
  - 交卡后告诉我一声，我转告 DenseTNT 那边。

## 4 不许做的

- 不读标签，不改已有账本，不碰 133 上 DenseTNT 的目录，不碰别人的进程，不用 sudo [N01]。
- 不跑 0.3、1.0、3.0 m 的大幅度曲线 [N01]。

## 5 工程问题与停止

- 以下自行处理，事后记录 [N01]：
  - 环境与路径；
  - 拷权重、拷输入；
  - 分段与续跑；
  - 盘位挪移。
- 停止情形 [N01]：
  - 第一步出现不一致；
  - 任何一步需要读标签；
  - 交卡条件做不到；
  - 08 训练再停、且不属于 12-07 原话允许续跑的停因。

## 6 交付

- 第一步、第二步各交一次简短交付，第三步开跑后交一次首段进度 [N01]。
- 交付末尾附 claims 块，并通过 commit_gate [N01]。
  - 声明写法或转义出错、所说事实未变：改写法，重过闸，列出改动，不停；
  - 事实与出处不符：停下。
- 检查纪律 v4 照旧 [C19]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl275_noise_controls_v0_2
READ   | pc  | T5\cl1018_womd_noise_after_main_reads
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_MTR_WOMD08_LEDGERS.md | 1739366002b1a738219ad06354b7cc1546d619aa25b4887cb0b0d5e9624e3359
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\womd_production_s07_139_20261210.py | 102ff3e833be49e947eeb1ad59d338b9908711fb19ed6dcb8d4ff0dd8ff8f9d0
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\STEP0_ADD01_SUPP04_20261211.md | 26847a7cee7fb7a37ef396e5231258b97c506ac2b1eaac227e71cc1dbd4219da
C04 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_2213_133_GAP.md | 5 | contains "可以，现在可以去测测看，能不能抓住这个机会"
C05 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_2213_133_GAP.md | 9 | contains "回复原文：要"
C06 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "噪声不拖主线读数，但是不代表噪声不做了"
C07 | sha | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4
C08 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\SERVER_TODO_BEFORE_1229_MTR_WOMD_20261211.md | 44 | contains "已完成并读回，139 GPU0"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\MTR06_CERT_REPLAY_133_RESULT_20261210.txt | 18 | contains ""matches": true"
C11 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | contains "δ ∈ {0.1, 0.3, 1.0, 3.0} m"
C12 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 55 | contains "全部合法删除、全部合法替换"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\MTR_WOMD06_GPU0_THROUGHPUT_20261209_EN.md | 11 | contains "442.231"
C14 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_04_MTR08_TERMINAL_COPIES.md | 027114fb8768c074a2645c0f30d2bf7c38a5f0ea6cf0a8b6b092bc02471a1b8f
C15 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\todo_eta_womd_02_out.txt | regex ^S06_MID_END (fastest_part actions_per_s 31\|slowest_part actions_per_s 14) | exactly 2
C16 | line | T5\cl1003_handoff_keyan_6\HANDOFF_CLAUDE_RESUME_20261211_R2.md | 24 | contains "再核三段覆盖 5,858 窗、无洞无重叠"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md | 53 | contains "29,016,860,839 B"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md | 88 | contains "可用字节不少于 07 账本目录"
C19 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹对 133 GPU0 空档的安排：零幅重现测量、条件性 0.1 m 噪声、08 证书分段，以及交卡条件
```
