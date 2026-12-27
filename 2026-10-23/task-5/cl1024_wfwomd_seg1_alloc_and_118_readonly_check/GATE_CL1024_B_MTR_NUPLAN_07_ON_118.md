# 把关记录 CL1024-B：MTR nuPlan 07 不搬到 118；两支新写的只读脚本追认；118 从 06 噪声做完到 07、08 训完之间记为空档

Tier 0 - 判错的代价：07 多等一天半到两天，或者 118 的空档没有被再看一次；恢复途径：原排法没有动，142 上已挂的链照旧，这个决定随时可以重开 [N01]。
Action: none

写于 2026-12-12 18:58，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
对象：MTR nuPlan 执行会话对问询 CL1024-B 的回报 [C01]，回执 PASS [C02]。问询件 [C03]。

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 回报摘要 | 本会话重算 | 与转来的摘要相同 [C01] |
| 06 整颗训练的显存峰值 | 142 读回的原始输出 [C04] | 张量占用 20,377,240,576 B，分配器保留 24,203,231,232 B，与回报第 1 节相同 |
| 4090 上的余量 | 执行方算式的输出 [C05]，我手算复核：24,163.1 − 23,689 = 474.1 MiB | 相符。整颗训练没有在 4090 上跑过，余量约 2% |
| 训练缓存大小与位置 | 142 读回的原始输出 [C06] | 306,890,286,088 B，20 个目录 |
| 直写 lab drive 的用时 | 执行方算式的输出 [C07]，我手算复核：306.89 GB 除以 60.3 和 27.0 MB/s | 1.41 到 3.16 小时，相符。样本是 8 个 784 MB 的文件，属推断 |
| 卡型条款 | 负责人裁定原文 [C08] | “07 仍在 GPU1”，在 |
| 两支新脚本做了什么 | 我逐行读了两支脚本 [C09][C10] | 只有查看类命令（nvidia-smi、date、uname、ls、grep、stat、du、find、readlink、df、free、nproc），没有写入、没有信号、没有留进程 |
| 脚本摘要记在运行之前 | 运行前摘要记录 [C11] | 18:50:09 记，142 读取 18:50:19 开始 [C12] |
| 118 一侧的读回、链条估计（12-22 至 12-26 接标签）、4090 上 24 步短测 | 回报所引文件 | 没有打开，未核；回执对这些行的核对是 PASS [C02] |

## 2 决定

1. **07 不搬，维持 142 GPU1。** 理由 [N01]：
   - 最多早一天半到两天，因为 08 在 MIG 上要到 12-17 晚至 12-18 中午才训完（执行方估计，未核）。
   - 要先过的事有五件：负责人改卡型条款；4090 上重做确定性验收；环境例外；配置与启动器重新绑定、走查、放行；307 GB 写到 lab drive 并整份核对。
   - 两个风险都没有实测：显存余量约 2%；训练两到三天一直从密码挂载的 lab drive 读数据，断线不会自动重连 [C13]。
   - 没选的办法：先在 4090 上补一次长显存测试再定。它本身要一张 4090 和 307 GB 数据到位，做完也只回答五件事里的一件。
   - 什么情况重开：142 GPU1 上 Wayformer WOMD 08 训完的时间比现在的估计晚两天以上，07 成了三颗里最晚的一颗。届时带着数字请负责人定。
2. **两支只读脚本：追认。** 脚本只读、范围在本线已有目录内、摘要先于运行、执行方自己写进了回报 [C14]。
3. **本会话的错：** 问询件一面要显存峰值和缓存大小，一面只准用已放行的状态脚本 [C15]。已放行的脚本读不到这两个数。两条要求互相抵触，是我写的。TALLY +1（已有规则：同一件里的两条要求要互相对一遍）。以后的只读问询写成：范围内可以新写只读脚本，摘要记在运行之前，回报里列出。
4. **118 的空档。** 06 的噪声做完之后，到 07、08 训完之前，两张 4090 没有本线的任务。原因 [N01]：
   - 这两张卡是 MTR nuPlan 三颗评估的指定卡型，评估要等训练。
   - 别的线的账本和噪声都绑在各自的卡型上（零幅要与正式账本逐位相同），4090 接不了。
   - 现在有一个候选没有核：MTR WOMD 的共享队列让 118 当第三个领取方。它要先在 118 上做一次零幅逐位核对，过了才行。这是辅助实验，今晚不做，12-13 18:00 与 139 的下一项一起定。

## 3 没有核的

- 06 噪声在 118 上的结束时刻。主聊天说约 12-13 10:00，我没有读到出处 [N01]。
- 回报第 4 节列的八项缺口，我没有逐项对出处；决定不搬以后它们不进入任何判断 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\REPORT_CL1024_B_MTR_NUPLAN_07_ON_118_20261212.md | f168e8977a866dcfa159bfad1e47808898a75daa282d4bdef16037d039db152e
C02 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\CLAIMS_REPORT_CL1024_B_MTR_NUPLAN_07_ON_118_20261212_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl1024_wfwomd_seg1_alloc_and_118_readonly_check\QUESTION_CL1024_B_MTR_NUPLAN_07_TRAINING_ON_118.md | d150b9acb50919e40e21803abc0feb57262e67d0c3e724a1f15e1a8d1c9f35e5
C04 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\read_142_peak_and_inputs_out.txt | 8 | contains ""max_memory_allocated":20377240576,"max_memory_reserved":24203231232"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | 6 | contains "MEM margin with the same reserved amount 474 MiB (2.0 percent)"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\read_142_peak_and_inputs_out.txt | 21 | contains "306890286088"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | 10 | contains "COPY direct 1.4 to 3.2 h"
C08 | line | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | 10 | contains "07 仍在 GPU1"
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\remote\read_142_peak_and_inputs.sh | 1ba847dc946bb1dc4db911fec39bc1026e7c8c4ea63c0eb3a255eff77163c4aa
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\remote\read_118_inputs_and_env.sh | 106b9797e70064a6f5685491459ff67f08e2db3db24860629e3ed37bdf76d4be
C11 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\PRE_RUN_SHA_reads_01.txt | 1 | contains "2026-12-12 18:50:09"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\read_142_peak_and_inputs_out.txt | 3 | contains "2026-12-12T18:50:19+08:00"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\REPORT_CL1024_B_MTR_NUPLAN_07_ON_118_20261212.md | 63 | contains "断线不会自动重连"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\REPORT_CL1024_B_MTR_NUPLAN_07_ON_118_20261212.md | 69 | contains "我跑之前没有先告诉你"
C15 | line | T5\cl1024_wfwomd_seg1_alloc_and_118_readonly_check\QUESTION_CL1024_B_MTR_NUPLAN_07_TRAINING_ON_118.md | 25 | contains "服务器读取只用你这条线已放行的只读状态脚本"
N01 | nocode | 统筹的把关结论、决定、理由与未核项的说明
```
