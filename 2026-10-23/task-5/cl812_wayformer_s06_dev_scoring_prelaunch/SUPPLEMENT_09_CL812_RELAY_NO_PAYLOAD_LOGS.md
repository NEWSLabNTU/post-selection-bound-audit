# CL812 补充 09：经本机中转的大文件，日志不存正文；本机 D 盘不低于 80 GB

Tier 1 - 写错的代价是下一次中转（证书账本复制到 241）再往本机 D 盘写进几十 GB，压到 CL286 真值阶段的 80 GB 下限，挡住它的预检或正式运行的证据写入；恢复途径是本补充在下一次中转之前定下约束。本补充不涉及标签读取，不改任何已交付文件。
Action: none
写于 2026-12-01 12:32，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5）。收件：交付 `DELIVERY_CL812_S08_PRODUCTION_PREPARATION.md` 的执行会话 [C02]。可能的花费：无。

## 0 发生了什么

- S06 演练把账本从 142 经本机中转到 241 时，两个 SSH 日志工具把每批载荷整份存了下来：241 方向 1,119 份 `request.txt`，142 方向 1,119 份 `stdout.txt`，合计 70,562,313,642 字节 [C03]。这挡住了 CL286 的预检。
- 负责人同意后，我已删除这 2,238 份正文。每份删除前都核对了工具当时记下的摘要，除载荷那一行外的全部内容（含每批的训练护栏读数）存在 `T5\cl830_cl812_relay_log_cleanup\manifest.jsonl` [C04]。目录、`meta.json`、`stderr.txt` 与 241 方向的回执 `stdout.txt` 都没动。账本另有两份完整副本：142 上的原件，以及 241 上已逐文件核对的副本 [C05]。
- 原因不在你的操作：这两个工具本来就记录完整的请求与输出 [C06][C07]，派发没有说大载荷不能走它们。这是我派发时漏写的。

## 1 约束（自收到起适用于之后的每一次经本机的中转，不追溯）

1. 大载荷（单次请求或输出超过 1 MB）的正文不得写进本机任何文件，包括 SSH 日志。每批只记：大小、SHA-256、远端回执、护栏读数，以及你对账所需的元数据。
2. 中转开始前与进行中，本机 D 盘剩余不低于 80 GB（十进制）；低于就暂停中转，记录读数，停下报告。CL286 的真值阶段以这个余量为前提。
3. 逐文件摘要核对、可续传、训练护栏，这些原有要求不变。

怎么做（换一个只记摘要的包装器，或用别的传法）由你按纪律 E 自己定，事后记录。不改 `cl131_post_seed2_tools\phase_b\ssh_log.py` 和 `cl471_wayformer_training\remote\ssh142.py` 本身，别的线还在用它们。

## 2 其余不变

补充 08 及之前的约束、停止条件不变。补充 08 的交付我另行把关。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\DELIVERY_CL812_S08_PRODUCTION_PREPARATION.md | dab447e1a71ab1e12f693bfdd1830fa3a7739486b4a3f5f9375910f91cd05e33
C03 | sha | T5\cl830_cl812_relay_log_cleanup\deleted.jsonl | ec8336d1733980649383ab7eb6b3c0a17281ad3c23fe02ec8d2b8f0c2c97eee6
C04 | sha | T5\cl830_cl812_relay_log_cleanup\manifest.jsonl | bf68de33a533af7646ec43ecd0512858198de8de9fe2ec58f3d7e21da115f70f
C05 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\DELIVERY_CL812_S06_SCORING_ENTRIES_AND_SYNTHETIC_REHEARSAL_r2.md | 32 | contains "逐文件 SHA-256 全部与源端清单相符"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 1 | contains "every remote call is logged (request, stdout, stderr, rc, SHA)"
C07 | line | T5\cl471_wayformer_training\remote\ssh142.py | 53 | contains "(d / 'stdout.txt').write_bytes(so)"
```
