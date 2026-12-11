# CL772 补充 03：R 项不再等完全空闲的卡，现在在 GPU0 上重建（负责人 2026-11-29 21:41 决定）

级别 1 - 写错的代价是重建条件与比较的含义不符，结论写错一句，或干扰同卡上我们自己的另一条线；恢复途径是重建无标签、可在空卡上重做。
Action: run [C01]
写于 2026-11-29 21:42，审查方。收件：交付了 `REPORT_CL715_FINAL_20261129.md` 的执行会话，正在执行补充 02 [C02]。补充 02 只改第 2 节“选卡”一段，其余不变。

## 1 改什么

- 负责人看了服务器面板，决定不必等到有一张卡完全没有计算进程。你 21:38 的读数 [C03]：GPU0 上只有本账号另一条线的 `cl162.run_planted` [C04]，利用率 1% [C05]；GPU1 上是别人的进程与本账号 CL417 的评估账本 [C06][C07]，利用率 100% [C08]。
- 现在就在 **GPU0** 上做 R 项的 28 窗重建。**不用 GPU1**：那里是 CL417 的正式评估账本，不往它的卡上加我们的进程。
- 停掉你自己的只读等卡脚本 s34 [C09]（它只读、不写，停它不涉及别人的进程）。
- 不向 GPU0 上的 `run_planted` 或任何别的进程发信号，不改它的任何文件。

## 2 比较的含义改了一句（写进报告）

- 原来的设计是“独占卡重建 对 共卡期写成的分片”。现在重建时 GPU0 上有一个占着显存、计算很少的进程，所以比较变成“对方空闲时的重建 对 对方满载（ftm.py，约 8 GB、利用率 100%）时写成的分片”；两个对照窗是“独占时写成 对 这次重建”。
- 重建前、重建期间每 30 秒、重建后，各记一次 GPU0 的利用率、显存与计算进程，原样存档。重建期间 `run_planted` 若进入高利用率的阶段，照实记下，不中断、不重做。
- 三种结果的判法不变（补充 02 第 2 节）。结果是 (c)（有对照窗不同）时停下报告：那时分不开“不可重现”与“卡上有别的进程”，要等空卡重做，由负责人定。

## 3 不变的

窗口名单的规则与写定次序、逐位比较、M 项与 N 项、全部科学约束与停下类别，照补充 02。

```claims
C01 | exec | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C02 | sha | T5\cl772_cl715_rulings_1936_supp02\DISPATCH_CL772_CL715_SUPP02_REBUILD_AND_BAND_BOUNDS_r2.md | 8db79d0dab2a5ebd2d3c13e2ca85c8f57b927d23048c4710028d8507de35f3df
C03 | sha | T5\cl715_autobot_single_sample_ledger\records\s33_step1_cl772_out.txt | 01088e860c6f1c910e5f3cb7077edba16d4cf8f519fd6f945738da05f749b00a
C04 | line | T5\cl715_autobot_single_sample_ledger\records\s33_step1_cl772_out.txt | 37 | contains "867978 thsxw"
C05 | line | T5\cl715_autobot_single_sample_ledger\records\s33_step1_cl772_out.txt | 31 | contains "0, 00000000:02:00.0, 1 %"
C06 | line | T5\cl715_autobot_single_sample_ledger\records\s33_step1_cl772_out.txt | 38 | contains "700094 waynech+"
C07 | line | T5\cl715_autobot_single_sample_ledger\records\s33_step1_cl772_out.txt | 39 | contains "793103 thsxw"
C08 | line | T5\cl715_autobot_single_sample_ledger\records\s33_step1_cl772_out.txt | 32 | contains "1, 00000000:04:00.0, 100 %"
C09 | sha | T5\cl715_autobot_single_sample_ledger\records\s34_wait_free_card.sh | 00044d4cecc7a72ab4701cb578e021014fbddb85901942148486736e6732472f
```
