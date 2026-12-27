# 裁定 CL1200：GPU0 不算 08 的零幅段；收尾程序照做；等待和搬段程序读完，收下；133、139 做完以后交给 NDPNet

Tier 1 - 判错的代价：夜里两张卡多空几小时；恢复途径：全是前向，按行认领，不读标签，可重做 [N01]。
Action: read-only

写于 2026-12-14 18:05，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：会话「MTR WOMD（241）」，交付 CL1191 回报 01 的那个 [C01]。

转发即可执行 [N01]。

## 1 你问的两处

1. **GPU0 不算 08 的零幅段，采纳你的建议** [C02]。算式不改的三种情形，全部做完都还是 03:25 [C03]；要改算式、另做一次 32 窗核对，最多换来约 55 分钟，而且不挡主线 [N01]。
2. **`last_row_241.py` 同意，让它照挂** [C04]。这是 CL1190 的意思，补得对 [N01]。

## 2 收下的

- 8 行、8 次主机核对、06 第 750 到 1500 段的原因核对，都收下 [C05][C06]。
- 今晚要自己动的程序我都读完了，**不用改** [N01]：08 等待和它的三轮外壳、挂起脚本、补量的改动、搬段两端、NAS 收发、算式的改动、占段程序。看过的要点 [N01]：
  - 06 以 0 以外的码结束，08 就不起 [C07]。旧结束行不会再被当成这一次的 [C08]。
  - 空走用的假段表在单独的文件夹，进不了真的搬段 [C09][C10]。
  - 241 没有新读数、06 没满 8 段、剩不到 30 分钟，这三种都不占段 [C11][C12][C13]。
  - 段只在等待到限、没有放段表、也没有认领过的时候才归还 [C14]。
  - 搬段用的算式、占段、三份读数脚本，和 `s08_move_r3` 里的逐字节相同 [C15][C16]。

## 3 夜里若停了

08 的等待或搬段若以“报告”结束，**不用连夜修，也不用叫人**。没有占走的段还在共用表里，133 和 139 会接着做 [N01]。早上一起报。

若段已经占走而 241 又没算，共用表里就没人做它。早上先看这一种，有就立刻报我 [N01]。

## 4 早上 09:00 前请交

1. 补量的数字 [N01]。
2. 06 的 8 段和整颗的 R，08 的 32 窗核对、搬了几段 [N01]。
3. 80 行和零幅表各缺哪几行 [N01]。
4. **133 和 139 的队列各在几点结束，结束那一行怎么写、在哪个日志** [N01]。NDPNet 的作业要靠它接上。
5. 两台上你还要留的文件夹和大小。不删，只列 [N01]。

## 5 后面的卡

- **133 和 139：MTR 的队列做完，就交给 NDPNet 的 08 噪声。** 我另发派发给「NDPNet和DenseTNT训练准备（2）」 [N01]。它等你的队列正常结束才上卡，不和你抢 [N01]。你在这两台若还有要上卡的，现在就告诉我。
- **241 GPU0：补量之后先留给留出集的多目标那一步** [N01]。那一步要负责人签字，所以中间可能空一段。它要用卡之前，我先告诉你 [N01]。
- 241 GPU1：08 的段做完以后没有已排的任务，我来排 [N01]。

**停下来报的：** 32 窗核对不过；某段的正式核对有“原因不明”的窗；段表的回执不符；要停别人或别的会话的进程；要删任何文件；要碰标签。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C17]。CL1190、CL1191 第 2 版的其余各条不变 [C18][C19]。

## 6 我读了什么

- 全文：回报；第 2 节列的程序；`last_row_241.py`；三份差异；`move_s08.py`、`run_241_s08.sh`；估时输出；搬段测试的输出；两台挂起和空走的原始输出 [N01]。
- 只看了相关行：241 的现状读数 [N01]。
- 没读：四个测试程序的代码，只看了输出；`s08_run.py` 和 `zero_queue.py` 这次没有重读 [N01]。
- 服务器现场是你的读数，我没有连接 [N01]。

```access
READ   | pc  | T5\cl1200_ruling_mtr_womd_241_gpu0_no_s08_rows
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/mtr_formal_241
READ   | 133 | /var/tmp/thsxw_mtr08_move_133_20261214
READ   | 139 | /mnt/wd/thsxw
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\REPORT_CL1191_01_SERVER_WAITERS_ROWS_DONE_GPU0_PLAN_20261214.md | d7d0f26c0303c315b7d4f22892834354aebd945edbe4b085b6af639aeb3330e7
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\REPORT_CL1191_01_SERVER_WAITERS_ROWS_DONE_GPU0_PLAN_20261214.md | 67 | contains "我建议不做"
C03 | output | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | regex with GPU0, same N .* all zero rows 12-15 03:25$ | exactly 3
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\last_row_241.py | 66b943dc3e9867c2ea935656744b48c1237233b1863b0129b1ff45369fc16d58
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\OWN80_01.txt | 4 | contains "host checks passed 8, the same eight rows as claimed True"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1190_run\records\w_241_1214_1748.txt | 30 | contains "CAUSE seg_0750_1500 FOUND"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\wait_241_s08_r2.py | 88 | contains "refused: seed 06 ended with "
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\wait_241_s08_r2.py | 60 | contains "ZQ_START"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\CONF_133_DRY.json | 28 | contains "s08_move_20261214/dry"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\CONF_133.json | 28 | contains "s08_move_20261214","
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_133.py | 36 | contains "if self.changes < 2 or age > self.fresh_s"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_133.py | 67 | contains "if eight(text) != 8"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_133.py | 66 | contains "no row is taken"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_133.py | 52 | contains "and not placed"
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_count.py | 269c7ea00b3a312a20d6ca9e6bfcc48cb6490ceef9fe56230b58b753d76506d3
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r3\move_count.py | 269c7ea00b3a312a20d6ca9e6bfcc48cb6490ceef9fe56230b58b753d76506d3
C17 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C18 | sha | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count\RULING_CL1190_MTR_WOMD_241_GPU0_ZERO_ROWS_AND_S08_COUNT.md | 40ad7216c291314edb7ece73cf579d584beb853dce6d1e32cd1ec9340de6a228
C19 | sha | T5\cl1191_ruling_mtr_womd_241_server_side_pad_and_s08_arming\RULING_CL1191_R2_MTR_WOMD_241_SERVER_SIDE_PAD_AND_S08_ARMING.md | afe13223665c51f030bb11da4bad55ab79d8341dea4e76622461507233f1933f
N01 | nocode | 我的裁定、安排、阅读记录和推断；如实列出
```
