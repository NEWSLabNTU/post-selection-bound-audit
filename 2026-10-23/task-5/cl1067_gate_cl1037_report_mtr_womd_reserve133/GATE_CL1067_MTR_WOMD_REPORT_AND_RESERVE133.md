# 把关 CL1067：MTR WOMD 的 CL1037 回报接受；133 上给 DenseTNT 08 主账本的那笔预留，账本跑完并回读通过后可以改成 0 [C01]

Tier 1 - 判错的代价：133 的盘被噪声段占满，DenseTNT 08 主账本万一要重跑时没有地方写；或者预留不撤，133 的队列在空间门槛前空转。恢复途径：噪声段在 NAS 上有副本，队列可以用暂停文件停住，预留值可以改回去 [N01]。
Action: none

写于 2026-12-13 10:53，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\REPORT_CL1037_MTR_WOMD_STATUS_20261213_r2.md` 的会话 [C01]。

## 1 回报

- 摘要与来信一致 [C01]，回执通过 [C02]。回报接受 [N01]。
- 08 证书的结束时刻改用 12-14 02:08 至 03:27（139 的钟）[C03][C04]。我在 CL1023 里写的总结束时刻作废 [N01]。
- 总结束时刻我用你表里的第一行，12-14 20:51 至 21:31 [C05]。依据是 DenseTNT 线 10:40 的自报：5106/5858 窗，估计 11:50 至 12:00 跑完。这是主聊天转述的，我没有核 [N01]。
- 两台服务器我都没有连，上面的状态全部来自你的记录 [N01]。

## 2 133 的预留

**我的决定：可以改成 0，条件和做法如下。**

为什么可以：
- 空间门槛要的是"各项预留之和，加上这一段预计要写的字节" [C06][C07]，空闲不够就不过 [C08]。
- 这笔预留保的是 DenseTNT 还没写出来的主账本。账本写完以后，它的字节已经不在空闲里，再留一份就是算了两遍 [N01]。
- 预留值本来就是执行方按主机设的工程参数 [C06]。要我答的只是另一条线的事实：DenseTNT 08 什么时候算跑完 [N01]。
- 不改的后果你算过：16 段里第 16 段过不了，DenseTNT 再写满 29.0 GB 的话从第 13 段起过不了 [C09][C10]。过不了时队列隔 60 秒重试，停在自己的段上，不去领共用段 [C11]。

条件，两条都满足才改：
1. DenseTNT 线的记录写明 08 主账本退出 0、回读通过。主聊天把那份记录的路径和摘要转给你就够，不用等我对那份交付的把关 [N01]。
2. 账本失败或回读不过：不改，报我 [N01]。

做法：
- 只把 DenseTNT 那一项的数改成 0，键名保留，别的项不动 [N01]。
- 噪声根目录的那一份，和 133 余下各段会读到的各组副本，都要改到 [N01]。
- 先写成临时文件再改名换上去，队列随时在读这个文件，读到半截会被判成预留文件损坏 [C12]。旧文件另存一份，不删 [N01]。
- 队列不用停，不用放暂停文件 [N01]。
- 记下改前改后的全文和摘要、改的时刻 [N01]。

改完以后：
- 下一次读数里贴一行空间门槛的输出，看到预留是 0、这一段通过 [N01]。
- 以后每次读数都看有没有 `SQ_SPACE_LOW`。有就马上报我，不再往下调任何数 [C11]。
- 你的第三种推算里，盘是别人在写、每小时 2.5 GB [C13]。DenseTNT 跑完后 133 的空闲若还在掉，报我 [N01]。

没选的办法：把 06 的 N2 0.01 m 四段挪到 139。它要改已挂的队列，139 还要多做约一小时 [N01]。

DenseTNT 噪声：现在不为它预留。133 上还没有放行它；放行时我按当时的空闲另定 [N01]。

不做的事：不看、不动 DenseTNT 的目录；不删任何东西 [N01]。

## 3 07 正式账本的放行、三份账本的点名

- 你的建议我采纳：不改账本头；MTR 的 WOMD 登记里按摘要点名三份正式账本，读取器核摘要和回读记录，不看 `scientific_ledger` [N01]。
- 请交那张表：三份账本各自的路径、摘要、回读记录的路径和行 [N01]。
- 07 的放行现在不补认。12-10 那几天的台账我还没有查，查完写进登记草稿，由负责人在登记上签 [N01]。
- 登记草稿我 12-14 12:00 交 [N01]。

## 4 其余各项

- 139 上 07 旧 float32 结果的目录：现在不挪。NAS 上已有作废说明，没有程序再读那个目录。要动的话我在这条线的下一份派发里把路径加进可写范围 [N01]。
- 12,288 MiB 的显存线：照旧，不改 [N01]。
- 队列演练第一次三例失败、补文件后全过：记下了，队列程序没有改 [N01]。
- 下次读数照你写的，今晚和 12-14 早上各一次 [N01]。

## 5 我读了什么

- 全文读了：回报 [C01]；空间推算 [C09]；时刻外推 [C05]；证书结束时刻的记录 [C04]；共用队列程序 [C11]；空间门槛程序在部署脚本里的那一段 [C06]。
- 没有读：两台的取回记录全文、零幅核对的原始输出、设计页和附录的引用行、三份生产程序。回报里引它们的各条由你的回执逐条核过 [C02]。
- 133 上现在的预留文件内容我没有看到，29.0 GB 这个数来自你的回报 [N01]。

```access
READ   | pc  | T5\cl1067_gate_cl1037_report_mtr_womd_reserve133
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\REPORT_CL1037_MTR_WOMD_STATUS_20261213_r2.md | 1f4d65b1a9b11beaf09550fe8011ecc98db0be0e26776b47de338fc8b4fee648
C02 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\CLAIMS_REPORT_CL1037_MTR_WOMD_STATUS_20261213_r2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_03.txt | 5 | contains "rate 15.46 end 12-14 02:08"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_03.txt | 9 | contains "rate 14.29 end 12-14 03:27"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_NOW_02.txt | 11 | contains "everything 12-14 20:51 to 12-14 21:31"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\deploy_r5_133_r1.sh | 87 | contains "set by the executor per host"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\deploy_r5_133_r1.sh | 134 | contains "need = reserve + seg_bytes"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\deploy_r5_133_r1.sh | 141 | contains "return 0 if free >= need else 3"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_NOW_01.txt | 5 | contains "15 of 16 pass"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_NOW_01.txt | 6 | contains "12 of 16 pass"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 88 | contains "SQ_SPACE_LOW"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\deploy_r5_133_r1.sh | 122 | contains "reserve file missing or malformed"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_NOW_01.txt | 7 | contains "others go on at 2.5 GB per hour"
N01 | nocode | 统筹的判断、范围与阅读说明
```
