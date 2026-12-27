# 批准 CL1193：118 上 DenseTNT 零幅 N2 按摘要批准，现在就挂；CL1185 和 CL1188 的回报收下

Tier 2 - 判错的代价：118 两张卡白跑约 10 到 12 小时；恢复途径：零幅度，不读标签，只写新目录，可重算 [N01]。
Action: approve T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\scripts\arm118_n2zero_01.sh

写于 2026-12-14 15:17，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet和DenseTNT训练准备（2）」，交付零幅 N2 起跑包的会话 [C01]。

转发即可执行 [N01]。**和裁定 CL1192 一起看**：全窗核对用 r7 重跑、C-train 搬到 241 都在那一份里 [C02]。

## 1 批准

| 文件 | SHA-256 |
|---|---|
| `dense_n2zero118\scripts\arm118_n2zero_01.sh` | 8f903f1b8e5de0cf487980987db1811d393ff4ac8bbcebd1ad09213cef545c6a [C03] |
| `dense_n2zero118\scripts\again118_n2zero_01.sh` | a55e6a3e52b376c9990a1e033b17f02846b92bcdd5cf949b59675b423b59f42b [C04] |
| `dense_n2zero118\scripts\yield118_n2zero_01.sh` | b68522f7b1abdb876a83d5196aa7921aa3268c1be64f5913f1ee0a0812575fb9 [C05] |

- **现在就挂上**，它自己等主账本 [C06]。新目录 `/home/thsxw/dense_n2zero118_20261214` 已放进访问块 [N01]。
- 走查表和证据清单在同一文件夹 [C07][C08]。
- 我核过的：起跑脚本里嵌的 6 个文件解开求了摘要，都和清单一致 [C09]；作业里没有删除、杀进程的命令 [C10]；它要读的主账本那两窗目录，你演练时列出来是在的 [C11]。

## 2 几件要你留意的

1. **118 的主账本从现在起不许搬、不许删**，直到闸 V 的报告写完 [N01]。相同的行只存了摘要，复核全靠它。
2. **有一行不同就当场报我**，作业照跑 [C12]。每张卡开头两窗有一行不同，它自己会停。
3. **日志里出现 `WAIT_CARD` 超过 10 分钟就报我** [N01]。它见到卡上有别人的进程就等，最多等 12 小时 [C13]。负责人的意思是显存够就不用等别人。这次字节不改，正幅的包请改成看剩余显存 [N01]。
4. **GPU1 可能空一阵，至多差一片左右** [N01]。主账本作业先等 GPU0 结束，才去写 GPU1 的结束行 [C14]。这次接受。你这份 N2 作业也是同样写法 [C15]，所以正幅的包不要只靠那一行接卡，请改成每张卡各自判断 [N01]。
5. 写给负责人的话里，零幅 N2 一律写“对 118 自己的主账本”，基准没定以前是候选件 [N01]。

## 3 CL1185 和 CL1188 的回报：收下

- 36 个零幅库删完了，删前整份重读全部一致 [C16][C17]。`runs/` 下另外 159 个文件没动 [C17]。那条许可到此用完 [N01]。
- 243 的零幅 N1 挂好了，两窗读数在门限内 [C18]。08 的 `S0` 小文件要赶在 08 第一片之前核完，核完报一句 [N01]。
- 主账本变慢的实测收下 [C19]。没有核对时也比零幅 N1 那次慢约三成，原因没查清，照实留着，不用专门去查 [N01]。

## 4 时刻跟着往后推

06 若 17:50 前后做完，照同样的速度，主账本三颗约 12-15 凌晨 4 点做完，零幅 N2 约 12-15 下午 2 点到 4 点做完。都是估计，没算核对的拖慢 [N01]。所以 [N01]：

| 包 | 原来 | 现在 |
|---|---|---|
| DenseTNT 正幅 0.1 m 子集 | 12-15 07:00 | 仍以 07:00 为准；赶不上，最晚 12-15 11:00 |
| NDPNet 07 零幅 N1（118 上补位用） | 12-15 09:00 | 最晚 12-15 12:00 |
| 06 的 118 对 133 对比表 | 06 做完后两小时内 | 不变，最要紧 |

别的照 CL1187 和 CL1192 [C20][C02]。

**停下来报的：** 起跑脚本拒绝；卡上两窗不过；某一片核对不过；要碰访问块以外的路径；要停别人或别的会话的进程；要删任何文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C21]。

## 5 我读了什么

- 全文：交付、回报；起跑、再起、让卡、进度脚本；作业；逐片核对；合计；r6 的差别；验收计划；演练的原始输出 [N01]。
- 没读：作业测试和合计测试的程序，只看了它们的输出；243 那几份连接日志，只用了你回报里绑的读数 [N01]。
- 服务器现场是你的读数，我没有连接 [N01]。

```access
READ   | pc  | T5\cl1193_approval_118_dense_zero_n2_by_sha
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/dense_n2zero118_20261214
READ   | 118 | /home/thsxw/dense_main118_20261214
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\DELIVERY_CL1187_118_ZERO_N2_PACKAGE_20261214.md | 73c59e958e759e50903931c350653aa10f0fd2f0f236f0fc0e79e17c1b1ccad9
C02 | sha | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md | 02c88273777d667d4428165765f54a78ec352f51b6566e971a4f5f1f922b936c
C03 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\scripts\arm118_n2zero_01.sh | 8f903f1b8e5de0cf487980987db1811d393ff4ac8bbcebd1ad09213cef545c6a
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\scripts\again118_n2zero_01.sh | a55e6a3e52b376c9990a1e033b17f02846b92bcdd5cf949b59675b423b59f42b
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\scripts\yield118_n2zero_01.sh | b68522f7b1abdb876a83d5196aa7921aa3268c1be64f5913f1ee0a0812575fb9
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 17 | contains "lane_over() {"
C07 | sha | T5\cl1193_approval_118_dense_zero_n2_by_sha\WALK_CL1193_118_DENSE_ZERO_N2.md | b743f6356a84418fd296c9a34f841b2d9967de5432c7ea3c9a579a364ce7061c
C08 | sha | T5\cl1193_approval_118_dense_zero_n2_by_sha\EVIDENCE_CL1193_118_DENSE_ZERO_N2.md | 94d03bf49131bf1888cdef24c80e41ff6b413bf41235f0bcd25842aff8322ef2
C09 | output | T5\cl1193_approval_118_dense_zero_n2_by_sha\CHECK_CL1193.txt | regex ^ARM \S+ [0-9a-f]{16} SUMS same | exactly 6
C10 | output | T5\cl1193_approval_118_dense_zero_n2_by_sha\CHECK_CL1193.txt | regex ^RISKY words in the job \[\]$ | exactly 1
C11 | output | T5\cl1193_approval_118_dense_zero_n2_by_sha\CHECK_CL1193.txt | regex ^REH /home/thsxw/dense_main118_20261214/runs/card_gpu[01]_20261214T123809/$ | exactly 2
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 45 | contains "GATE_V_HIT $tag rows not bitwise equal"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 48 | contains "-ge 720 ] && return 10"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 78 | contains "log "LANE_END gpu0 rc=$r0"; wait "$p1""
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 86 | contains "log "LANE_END gpu0 rc=$r0"; wait "$p1""
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1188_delete_log_01 | regex ^2026-12-14T14:22:01\+0800 ALL_36_READ_BACK_SAME$ | exactly 1
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1188_delete_log_01 | regex DELETE_END rc=0 deleted 36 files 29752688640 bytes; other files under runs 159 untouched | exactly 1
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1185_report\REPORT_CL1185_CL1188_243_ARMED_118_DELETED_20261214.md | a91b5f8896c141e97ccc407d7bd746195b682cad6a49c7d7c63b213c15951b88
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_rate_after_stop | 113aa2d2e9d0a224a71d12ab684187e1229afd0250c7ec0b64533834113c284d
C20 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C21 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 我的裁定、安排、阅读记录和推断；如实列出
```
