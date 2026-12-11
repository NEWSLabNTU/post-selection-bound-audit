# 派发 CL922：对照留出登记全文复核候选稿 r5 与版本页候选 r2

级别 1 - 文档复核；写错的代价是留出登记 v1.1 冻结后才发现不实或相抵的句子，冻结前可由修订改正。本件不冻结任何文本，不放行任何运行或真值读取。
Action: read-only
写于 2026-12-05 00:27（UTC+08:00），统筹会话「科研（2）」。收件方：审查会话「模态翻转做强」。在 skills 发布 `T5\cl635_skills_release_active` 下写成。[N01]

发送条件：负责人 12-05 00:23 同意由你复核，并要求我把自己犯的错和原因写给你。他转发本件即是他的要求。[N01]

输入：第 1 节所列文件。写入：你自己新建目录下的一份复核记录。下游：负责人对留出登记 v1.1 的冻结裁定。花费：不连服务器，不读标签。[N01]

```access
READ   | pc | T5\cl920_keyan2_heldout_supplement_candidate_r5
READ   | pc | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md
READ   | pc | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md
READ   | pc | T5\cl900_excess_over_displacement_bands\exec\RESULTS_CL900.json
READ   | pc | T5\cl922_keyan2_dispatch_recheck_heldout_r5
READ   | pc | T5\cl915_autobot_independent_review
READ   | pc | T5\cl921_keyan2_erratum01_womd_addendum05_draft
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl915s_keyan2_sealed_prior
FORBID | pc | T5\cl905s_keyan2_sealed_prior
FORBID | 241 | *
```

## 1 复核什么

候选稿 r5 [C01] 与版本页候选 r2 [C02]。r5 是我由你的 r3 改成的，改动列在它第 5 行；其中一句是我新加、没有经过终审的：第 6 节“标签之前三项核对的处置”一段。[N01]

## 2 我犯的错，和为什么犯

负责人 12-05 00:08 因为下面的错没有批准冻结。写给你是为了这次复核不再出同样的错。[N01]

1. 已推送的 WOMD 补充说明 05 冻结件里，披露写“第三个系统的点值为零”，执行方原始报告里是 −0.01878722 mm [C03]。
2. 同一处的带写成 0.111 至 1.781，下端原始值 0.11092149 [C04]，被向内取整了；区间端点要向外取整。
3. 同一份冻结件把“不为前一种位移改读取器”写成“负责人已裁定”。台账里负责人 21:02 的原话是对改用新位移回“同意”[C05]；不改读取器是我建议里的理由。
4. 同一份冻结件写“WOMD 的评估真值在本稿冻结时没有被读过”，我没有直接核对过，访问日志对我是不打开的路径。
5. 写更正时我又把另一个带的下端向内取整了一次，当场改掉。

原因：我核了摘要与行声明，却没有把披露里的每个数对到原始报告，用的是把关记录里的文字与取整；原始报告一直在本机，我每一轮都把它列在“没读”里。第 3 处是把建议里的话写成了裁定。第 4 处是把没核的事实写成了陈述句。这四条规矩 skills 里都有，我没有照做。[N01]

请你在这次复核里照下面做：数字只认原始报告或结果文件，不认任何把关记录、设计页或我的文字；区间端点向外取整；写“负责人裁定”的句子只认台账快照里的原话 [C06]；核不到的写“未核”和原因，不写成陈述句；“没读”清单里不留本机上、且有句子依赖它的文件。[N01]

## 3 四项任务

1. **数字。** r5 与版本页里的每个数，逐个对到原始报告 [C07] 或结果文件；r5 第 9 节披露第 1 条我已绑了行声明，请独立再核一遍，并查有没有我漏绑的数（含设计页沿用的数）。
2. **裁定与状态。** r5 第 0 节与版本页第 4 节里每一句“负责人……”，对到台账快照的行 [C06]，看是否把建议写成了裁定、有没有超出原话。负责人 12-05 00:00 的答复在快照第 4761 行 [C09]；他 00:08 不批准冻结的一条在快照之后，以本件第 2 节所述为准。
3. **我新加的那句。** 对照冻结件第 11.6 节“留出读取之前不读任何一臂是否全不出手的标志”[C08] 与 7b 的封存次序，看它是否成立、是否与别处相抵、“合并的通过或失败位”会不会泄露出手情况。
4. **我没读的几节。** 冻结件第 5、6、7 节与第 11 节除 11.5、11.6、11.14 之外的各条，我没有读。请逐节看 r5 有没有与它们相抵，或把 WOMD 的规则带了进来。

## 4 交付与边界

一份复核记录：第一行写结论（无误 / 有须改之处）；一张表，逐项列句子或数、出处的文件与行、结果（相符 / 不符 / 未核及原因）；不符的给替换句；读了什么、没读什么。过提交检查。[N01]

边界：只查对错与相抵，不重新设计，不改 r5 与版本页的字节，不为措辞偏好提改写。拿不准时先查台账快照与冻结件原文；仍拿不准就写“未核”，不猜。你不同意我的某处改动，写明理由即可。[N01]

```claims
C01 | sha | T5\cl920_keyan2_heldout_supplement_candidate_r5\CANDIDATE_CL920_HELDOUT_SUPPLEMENT_DISPLACEMENT_r5.md | 5f279456e6ca423921acaa8a6c88f60f9c087693b5a25c9fa1838dfa53732d1a
C02 | sha | T5\cl920_keyan2_heldout_supplement_candidate_r5\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r2.md | 9b6abf471f3e6af24ab6353d629746443d58fc9c2e991c36dabb748869a0342c
C03 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 26 | contains "-0.01878722"
C04 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "0.11092149"
C05 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4658 | contains "负责人 21:02 原话"
C06 | sha | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 85f8060c4f05529db746a8b35e236f2e2baa9a33db2fc698e6668beeb2cb03ba
C07 | sha | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 58b619ed131b6f9065bfb51837f5f5dcca6cccf63492c91f3ee317b32100332f
C08 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 226 | contains "选出的行是否全不出手"
C09 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4761 | contains "2026-12-05 00:03"
N01 | nocode | 复核的范围、任务、统筹的错误说明与交付边界；所引的事实各有 C 声明
```
