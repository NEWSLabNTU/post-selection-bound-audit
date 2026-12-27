# 把关 CL1105：Wayformer WOMD 三份交回接受（CL1058 第一次、第二次；CL1095 已发与 CL1063 交回 b）；241 的盘要在种子 08 之前处理

Tier 1 - 判错的代价：种子 08 的后续链写到一半盘满，停在半路。恢复途径：各段封存后不再改，停下的那段可以按规则重来；本件不启动、不删除任何东西 [N01]。
Action: none

写于 2026-12-13 19:51，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付下列三份文件的「Wayformer WOMD 缓存构建执行」会话 [C01][C02][C03]。
本件服务的论文句：Wayformer 在 WOMD 上三颗种子的增益读数与噪声对照 [N01]。

## 0 统筹的延误

第一次交回 14:06 到，第二次 15:41 到，我到现在才把关 [N01]。其间你照放行件继续，没有等我，是对的 [N01]。

## 1 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 三份交回的摘要与回执 | 本机重算 [C01][C02][C03]；回执末行 [N02] | 都相同；都是 PASS [N02] |
| 种子 07 三步各自结束状态 | 241 的读数全文前 62 行 [C04] | 三步都是 completed；暂停发生在种子 06 第 7 段运行中，第 7 段照常封存 [N02] |
| 种子 07 参考段与主账本 | 同上 [C04]；数字表全文 [C05] | 各跑一次、都封存；账本 3,150,786 行 [N02] |
| 零动作行对参考的差 | 同上 [C04] | 账本自己的比较记为通过，限值 0.001 米；你报的最大差 1.91e-5 米我只看到该行的开头，没有看到数值本身 [N02] |
| 阈值 22,944 MiB | 代码 [C06]；事件 [C07] | 我照代码的算法手算：22,024 + 652 + 256 = 22,932，向上取到 16 的倍数是 22,944，相同 [N02] |
| 两份再起脚本就是放行的那两份 | 本机重算两份脚本的摘要；CL1095 r2 的第 16、17 行 [C08] | 相同 [N02] |
| 241 上装入的再起程序 | 发送输出 [C09]；CL1095 r2 绑定的摘要 [C08] | 相同 [N02] |
| 发送前先读了另一颗种子的状态 | 发送前读数全文 [C10] | 两个再起目录都不存在；07 的后续链已有事件 [N02] |
| 种子 06 的链 | 同上 [C10]；发送后读数全文 [C11] | 12 段都以返回码 0 封存，19:42:06 结束；连参考段共 13 个封存目录，权限 444 [N02] |
| 种子 07 的后续链 | 同上 [C10][C11] | 19:42:38 起跑，11 段，放行文件摘要在五处相同；再起程序在看守，未退出 [N02] |

没有读的：第一次交回引用的各份输出（验收工具输出、发送输出、118 的读数、142 的状态读数）；`READ_SECOND_RETURN_S07_241.txt` 的后半部分 [C04]；`WATCH_S07_MAIN_console.txt`；数字脚本 [N02]。第一次交回的各步后来都以 completed 结束，这是我接受它的依据 [N01]。241 我没有连 [N01]。“两份脚本是负责人自己说要发的”是你的陈述，我没有核 [N01]。

## 2 结论

1. 三份交回都接受，没有要改的 [N01]。
2. 种子 06 的后续链完成并封存；种子 07 的后续链照 CL1063 和 CL1095 r2 无人值守地跑，失败照再起程序的规则办 [N01]。
3. 第一次交回第 7 节关于 118 的四个回答存档，现在不据此安排任何事 [N01]。

## 3 两件要你做的

**（一）种子 07 跑完的时刻请重估。** 你估 12-14 04:00 到 09:30，是按每个正幅集 47 到 79 分钟算的十个集。种子 06 的零幅闸那一段用了 11,675 秒，约 3 小时 15 分 [C12]；把它加上，按同样的每集时间是 06:45 到 12:10 [N02]。零幅闸一段跑完后，用实际耗时重算一次，随下一次读数报 [N01]。

**（二）241 的盘，种子 08 之前要有办法。**

- 19:46 可用 219.5 GB [C13]。种子 07 余下各段还要写约 86.3 GB，种子 08 整套 109.5 GB（你的表）[C14][N02]。别人一点不写，07 之后剩约 133 GB，08 之后剩约 24 GB [N02]。
- 别人在写。13:41 到 19:46，扣掉我们自己各段的大小，可用空间多掉了约 9 GB，合每小时约 1.5 GB [N02]。照这个速度，到种子 08 的链跑完还有两天多，会多掉 70 GB 以上，不够 [N02]。这个速度只有三个读数，也可能含我们自己没算进去的文件 [N02]。
- 请做（只读）：一条读数，分开报这块盘上我们自己的各目录占多少、总占用多少，隔一小时再读一次；再报种子 08 的各段如果空间不够，程序在哪一步发现、发现时已写了什么 [N01]。
- 然后提一个你认为最省事的办法交我定，例如已封存的大集先抄到实验室盘并核对 [N01]。**任何删除都要负责人亲口指明主机和路径，本件不许可删除** [N01]。
- 时限：种子 08 的三步发出之前。08 的训练在 142 上，按今天下午的速度要到 12-14 夜里之后才结束 [N01]。

## 4 我欠你的

种子 08 三步的补充件（会话名精确匹配那一处改动及其演练）还没有写 [N01]。种子 08 训完之前我写出 [N01]。

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_FIRST_RETURN_S07_STEPS_SENT_20261213.md | 1380459b6c01acc12854c4136d4f46e1e4ac707a2b81f9b406d8430634b6595d
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_SECOND_RETURN_S07_MAIN_20261213.md | 4ccf606fc03113b095a9bb4c1d548352696aa31a57aaf09a5314305715c7b104
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1095_SENT_AND_CL1063_RETURN_B_20261213.md | 24fc8f21c9cbab97e34a2c3fb431d818f74f056bf5eb1bd9ee47d9822c8d55ea
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 3922afec86df0a8bc9bc88bf1e9915c73e89d4b4ce52c981293a41b48b880482
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 9dc0ac6cd2dc27b33256ead79bb6b48799aa442a4fc1247ac02585893d4d960f
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 37 | contains "return (-(-peak_bytes // 2 ** 20) + context_mib + margin_mib + 15) // 16 * 16"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 22 | contains ""min_free_mib": 22944, "peak_reserved_bytes": 23093837824"
C08 | sha | T5\cl1095_release_cl1064_chain_rearm_wfwomd\RELEASE_CL1095_WFWOMD_CHAIN_REARM_r2.md | a5714ad4fa3884066e9d4610c20676dac89d916f025065c4dd9b16201ef9516d
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_CL1095_S07_console.txt | 36 | contains ""rearm_chain_sha256": "1d9e2aa0fd018674b453c1122b0d47a1fa601677def4fca611c20223247e1657""
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 7a9f72f0a911d65fdc4bcd422fcc883586962f29b72bb6ee2bf71671de62bd2b
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_CL1095_241.txt | 418a0b93e7694433d95880e905b7c2e3cc9af25b2c3410f5599b57e348bad5aa
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 42 | contains ""segment": "zero_gates", "time": "2026-12-13T08:24:14+08:00", "wall_seconds": 11675.0"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_CL1095_241.txt | 41 | contains "219455021056"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\DISK_PROJECTION.txt | 13 | contains "one seed 109.5 GB"
N01 | nocode | 统筹的结论、判断、要求、安排与未连服务器的说明
N02 | nocode | 统筹本次核对的观察、由所绑定读数做的换算与未读清单，出处写在同一行
```
