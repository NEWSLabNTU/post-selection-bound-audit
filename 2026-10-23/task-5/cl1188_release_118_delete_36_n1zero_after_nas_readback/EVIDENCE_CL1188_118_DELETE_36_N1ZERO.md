# 证据清单 CL1188：36 个零幅 N1 结果库删掉以后还要用到的东西

Tier 3 - 判错的代价：删掉以后才发现缺一样要用的东西，重算约 30 卡时；恢复途径：lab drive 上的备份 [N01]。
Action: none

写于 2026-12-14 14:00，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

| 谁要用 | 证据 | 在哪 | 删除以后拿不拿得到 | 状态 |
|---|---|---|---|---|
| 零幅 N1 的逐行结果：日后比对、抽查、写附录 | 36 个结果库，共 29,752,688,640 字节 [C01] | lab drive 上 `cl1077_dense_n1zero118/runs/` 下同名的片目录 [C02] | 拿得到，从那里读 | 删除前整份重读核对 [C03] |
| 证明备份就是当时算出来的那一份 | 每片的字节数和摘要，入口写完那一刻记下的 | 本机的分片结果表 [C04]；118 上每片的 `receipt.json`，不删 [N01] | 拿得到 | 已写死在删除程序里 [C05] |
| 闸 R 等核对的结论 | 三颗合计和每片结果，都是 PASS | 本机 [C04][C06] | 拿得到 | 已有 |
| 证明删的恰好是点名的那些 | 删除日志：每份的回读行、每个文件的先记后删两行、删前删后的文件数 | 118 上 `cl1188_delete/delete.log` [C07] | 拿得到 | 由程序保留，执行方取回本机 |
| 负责人的授权 | 13:55 的原话快照 | 本机 [C08] | 拿得到 | 已有 |
| 备份文件的改动时间、属主 | 源文件的时间戳 | 13:44 的清点里有每个文件的时间 [C09] | 源文件删后只剩这份记录 | 已有 |

删除以后，每个结果库只剩 lab drive 上的一份 [N01]。以后要用零幅 N1 逐行结果的程序，路径改指那里 [N01]。

```claims
C01 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | regex ^TOTAL = 29752688640;  | exactly 1
C02 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | regex ^NAS = MOUNT . '/ndpnet_densetnt_evalprep_20261203/cl1077_dense_n1zero118' | exactly 1
C03 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | 100 | contains "for x in FILES: read_back(*x)"
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\SHARD_RESULTS_CL1077.tsv | 386be428460a397088ff564990edc8d6cc1313ae3db7f59a70d7544d34eb7c02
C05 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | regex ^    \('2026100[678]_s[01][0-9]_20261213T121409_a1', [0-9]{9}, '[0-9a-f]{64}'\),$ | exactly 36
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\SHARD_RESULTS_CL1077.tsv | regex ^2026100[678]\ts[01][0-9]\t.*\tPASS$ | exactly 36
C07 | output | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\code\delete_n1zero118.py | regex OUT = '/home/thsxw/dense_main118_20261214/cl1188_delete' | exactly 1
C08 | line | T5\cl1188_release_118_delete_36_n1zero_after_nas_readback\USER_INSTRUCTION_20261214_1355_118_DELETE.md | 5 | contains "先把备份通过NAS放到lab drive再删掉腾出空间"
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1185_nas_survey_01 | regex ^[0-9]{9} 2026-12-1[34]T[0-9:]{5} /home/thsxw/dense_n1zero118_20261213/runs/2026100[678]_s[01][0-9]_20261213T121409_a1/N1_0\.sqlite$ | exactly 36
N01 | nocode | 统筹的判断、估计与说明
```
