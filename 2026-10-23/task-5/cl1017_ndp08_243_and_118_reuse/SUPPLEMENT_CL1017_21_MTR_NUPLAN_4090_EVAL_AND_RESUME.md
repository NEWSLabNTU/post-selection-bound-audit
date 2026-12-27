# 补充 CL1017-21：三颗 MTR nuPlan 的评估全部改到 118 的两张 4090；07、08 加服务器端自动续训 [C01]

Tier 2 - 判错的代价是评估在不一致的卡上跑、读数混进卡间差别，或续训程序在不该续时重开训练；恢复途径：生产前先在 4090 上做逐位核对，续训程序交统筹把关后才挂，只在登记过的停因下续，不重跑 [N01]。
Action: run tools/mig_cert_r2.py [C02]

写于 2026-12-12 12:24，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\REPORT_CL1017_19_B_118_AND_QUESTIONS_20261212.md` 的会话（「MTR nuPlan 执行会话」）[C01]。与补充 20、放行件 CL1017-20 一起生效 [N01]。

## 0 负责人的决定

负责人同意两件事 [C03]：
- 三颗的评估全部改到 118 的两张 4090；
- 07、08 的训练加上服务器端自动续训。

## 1 评估卡：118 的两张 RTX 4090

**范围：** 三颗种子都在这一种卡型、同一软件栈上做 [C04]，包括：
- 开发集与留出集；
- 正式账本与证书。

142 上不再做评估前向 [N01]。

**进生产前，在 4090 上先做三项核对，都用开发集里固定的 32 个窗口，取法照 133 零幅检查的先例 [C05]：**
1. **确定性：** 开与不开各算一遍，逐位比。全部相同，三颗都不开；有一处不同，三颗都开 [N01]。
2. **两张卡之间：** GPU0 与 GPU1 各算一遍，逐位比。全部相同，同一颗种子可以拆到两张卡上；有不同，每颗的两份账本留在同一张卡上 [N01]。
3. **登记要求的检查：** 换批与装批检查，在 4090 上做 [C04]。

三项都比正式账本与证书两类行，报：逐位相同数、最大绝对差、top-1 变化数 [N01]。

**生产：**
- 全量输入按补充 20 的准入过了、上面三项核完以后，交我一份生产放行包。我把关后出放行件 [N01]。
- 06 的权重已在，输入一到就能先跑 06，不等 07、08 训完 [N01]。

**存储：** 账本写到 lab drive；本地盘只放正在写的分片 [C06]。

**披露：** 论文附录按颗写训练卡型（06、07 整卡 A100，08 为 A100 MIG）和评估卡型（三颗都是 RTX 4090），以及软件栈与精度 [C04][N01]。

**118 的卡：** GPU0 在 DenseTNT 08 训完后空出，DenseTNT 08 的账本改在 133 上跑 [C07]。占卡前照旧先 nvidia-smi，不碰别人的进程 [N01]。

## 2 07、08 的服务器端自动续训

**做法：**
- 照负责人 12-07 给 MTR WOMD 07、08 定的续跑规则办 [C08]：
  - 停因是 CUDA 启动超时：从最后一个已归档的检查点续，作为新的尝试，沿用同一种子与配置，绝不重跑；
  - 第一个 batch 就爆显存、没留下新检查点：等卡上空出足够显存，再从同一个检查点续；
  - 别的停因：停下，向我报告，不续。
- 写法参照 241 上 MTR WOMD 08 那个只续一次的看守 [C09]。
- 程序在 142 上用 tmux 或 setsid 跑，不靠本机 [N01]。

**要求：**
- 07 只在 GPU1 上续，08 只在 MIG 上续，中途不换卡型 [C13]。
- 每次续之前，先把停因与依据写进运行记录。这条照 CL824 对 WOMD 续训的写法 [C10]，用在 nuPlan 上是我的要求 [N01]。
- 每颗自动续最多 3 次。这是防循环的工程上限，不是科学判据；用满就停下报告 [N01]。
- 训练进程还活着、或已有一个续训进程时，不起第二个 [N01]。

**交付前演练（CPU 替身）：**
- 应过：CUDA 启动超时后从已归档检查点续一次 [N01]。
- 应失败，各列入你的验收计划 [C11]：
  - 别的停因；
  - 训练进程还活着；
  - 用满 3 次；
  - 最后的检查点没有归档。

**交付与挂起：** 续训程序交我把关，过关后出放行件再挂。目标是 08 开训前挂好，约 12-13 16:30 [C12]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl824_mtr_4090_determinism_and_hardware
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\REPORT_CL1017_19_B_118_AND_QUESTIONS_20261212.md | 5f3e60177a4c35426f6811a769ca5060c5e7dc78616d55fa3a77c27011bc5b87
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\tools\mig_cert_r2.py | eaa9060324b8cf85b34008edc30f7bade06f36fb9ae3a7a5db7c67ceedb5ce37
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261212_1221_4090_RESUME.md | 4 | contains "要，马上安排"
C04 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 45 | contains "同一数据集三颗种子在同一卡型、同一软件栈上做"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 26 | contains "共 32 窗"
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\read_118_c1_final.txt | regex ^57897582 bytes .* (49\.5 MB/s\|71\.5 MB/s)$ | exactly 2
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_16_DENSE08_SERVER_WAITER_20261212.md | 71afc06f24dc8dca96fb11ad55f757e8256a4273d489d7a4334d5200e33a036e
C08 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\USER_INSTRUCTION_20261207_1944_S07_S08_MANUAL.md | 5 | contains "遇到 CUDA 启动超时就从最后一个已归档的检查点续跑，绝不重跑"
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\watch_s08_extra_once_20261210.py | 1200bb604b0b24b8ca34652c556f6bd5ac95baff1fc7b9b24ea46bdf818c6283
C10 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 43 | contains "重启理由在重启前写进运行记录"
C11 | plan | S21.A2-mustfail
C13 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 42 | contains "中途把一颗种子迁到别的卡型"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\DELIVERY_CL1017_19_A_MTR0708_CHAINS_20261212.md | 10 | contains "08 最早约 16:30 就能开训"
N01 | nocode | 统筹对评估卡、核对与续训程序的安排
```
