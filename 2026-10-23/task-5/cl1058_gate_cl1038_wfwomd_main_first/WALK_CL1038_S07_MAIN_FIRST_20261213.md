# 逐步表：Wayformer WOMD 种子 07 的主账本两段插到种子 06 的后续段之前（241 GPU1）

Tier 2 - 判错的代价：种子 06 的链丢掉余下各段的一次机会，或种子 07 的主账本晚出；恢复途径：全程不读标签，任何一段都能经统筹的放行件重做，丢的是卡时 [C01]。
Action: none

写于 2026-12-12 23:54，会话「科研（8）」（统筹）。本表从将要运行的程序读出，不从测试或差异读出 [N01]。服务器状态都来自执行方的记录，我没有连服务器 [N01]。

程序：步骤程序 `card_step.py` [C02]；后续段等待程序 `code\p7g\waiter.py` [C03]；第一段等待程序 `code\p7\waiter.py` [C04]；交接程序 `handover.py` [C05]；只写主账本一段的放行件工具 `make_main_release.py` [C06]；在 PC 上生成各脚本的工具 `make_main_first.py` [C07]。演练记录：02 [C08]、03 [C09]、长时一次及其复核 [C10][C11]。

| 步 | 谁在跑、在哪 | 读什么 | 留给下一步的状态 | 这里会怎样失败 | 失败丢什么 | 演练里对应哪一步 |
|---|---|---|---|---|---|---|
| 1 | 执行方，142，只读 | 种子 07 的训练结束记录、末个检查点的摘要与大小 | 无 | 训练未结束 | 无，稍后再读 | 种子 06 做过同样的事，本次不另演练 [N01] |
| 2 | 执行方，142 到 PC 到 241 | P6 的 33 个文件 | 241 上 `wf_p6_cl1020/s07` 与落地回执 | 摘要不符、断网 | 重发一块；回执只写一次 | 种子 06 的 P6 已做过 [N01] |
| 3 | 执行方，PC | 落地的清单 | 用 [C07] 生成的种子 07 脚本包；M-6 核对记录 | 核对不是 RESULT PASS | 无，停下报告 | 示例包上 9 项全过 [C12] |
| 4 | 执行方，241，CPU | P6、评估输入 | `preflight_s07_console.txt` | 严格加载失败 | 无，不占卡 | 03：CPU 预检通过 [C13] |
| 5 | 步骤一，241 tmux，[C02] 的 pause | 种子 06 后续链的 events、decisions、放行文件 | 放行文件改名为 `….held_for_s07`；本步 EXIT 为 completed、result 为 held | 链已失败、等待程序不在、放行文件不是起跑那一份：不改名，停 [C14] | 文件没动，链照原样；种子 07 不起 | 02 的 a、b、c、d 四种时机 [C15]；长时一次用生产间隔 [C10] |
| 5a | 同上，改名的时机 | 有段在跑：立刻改名 [C16]。两段之间：等待程序刚写完一行读数、进入休眠时改名 [C17] | 同上 | 等待程序先查文件在、再读文件 [C18]；改名恰好落在这两步之间，等待程序会异常结束，链丢失 | 种子 06 余下各段，要我另行放行重做 | 02 的 x：不停改名时 1,109,797 次读取里出错 6,162 次 [C19]；正常用法只改名一次，没有量过它的概率，我判断可以接受 [N01] |
| 5b | 种子 06 的等待程序，长期进程 | 每 15 秒：放行文件不在，记“no release file with sidecar”，继续等 [C20] | 不退出、不写失败记录 | 无上限的等待，没有会到期的计数 [C21] | 无 | 长时一次：停了 3,919 秒 [C22] |
| 6 | 步骤二，241 tmux，[C02] 的 start | 步骤一的 EXIT；链是否停住；P6 回执与清单摘要；预检记录；两个子脚本的摘要 [C23] | 起种子 07 第一段的等待程序（先起、读回分配器设置、再放放行文件），再起交接程序 | 链没停住、P6 或预检不对、脚本摘要不符：不起任何东西，停 | 无；卡空着 | 02 的 i：没有预检记录时什么都不放 [C24] |
| 6a | 种子 07 第一段的等待程序 [C04] | 卡：没有我方进程且空闲不低于 22,928 MiB，连续两次读数（间隔 15 秒）才起 [C25] | 第一段封存、头里有保留显存峰值 | 段失败（含显存不够）：不重跑 | 这一段的一次机会；链保持停住，卡空着等我 [C26] | 02 的 g [C27]；03 用真实程序、7 个虚构窗、CPU [C09]。真实卡上的显存未演练，种子 06 的第一段先跑，是同一份程序 [N01] |
| 6b | 交接程序 [C05]，另一个 tmux | 第一段的 EXIT 与封存、输入闸的封存 | 用 [C06] 写种子 07 第二段的放行件并起它的等待程序；门槛按第一段峰值算 [C28] | 工具或清单摘要不符、第一段没完成：停，不放任何文件 | 第二段不起；链保持停住 | 03 与长时一次 [C09][C10] |
| 6c | 种子 07 第二段的等待程序 [C03] | 同 6a 的卡规则，门槛是 6b 算出的 | 全量动作账本封存 | 段失败 | 这一段的一次机会；链保持停住 | 同上 |
| 6d | 步骤二，收尾 | 两个封存文件存在且只读 [C29] | 本步 EXIT 为 completed | 交接程序进程被杀而没写事件：步骤二一直等 | 卡空着，直到有人看 | 未演练 [N01] |
| 7 | 步骤三，241 tmux，[C02] 的 resume | 步骤二的 EXIT；链停住；挪开的文件摘要等于起跑那一份；旁注文件点的是同一份 [C30] | 文件改回原名；种子 06 的等待程序两次读数达标后接着跑下一段 | 步骤二没完成、摘要不符：不改名，停 | 无；链保持停住 | 02 的 h：改过的放行文件被拒 [C31]；长时一次：改回后链跑完 12 段 [C32] |

## 各段之间的等待

| 等待 | 等什么 | 多久 | 到期怎样 | 等的时候已经花掉什么 |
|---|---|---|---|---|
| 步骤一等链起跑 | 种子 06 后续链的第 0 段开始 | 无上限 | 不到期 | 无 |
| 步骤一等链停住 | 在跑的那一段结束 | 那一段的时长，数小时 | 不到期 | 无 |
| 步骤二等两段封存 | 种子 07 的两段 | 数小时 | 不到期 | 卡时 |
| 等待程序等卡 | 没有我方进程且空闲够，连续两次 | 无上限 | 不到期 | 无 |

## 共用的东西

- **241 GPU1 上别的用户。** 起跑条件只管起跑那一刻；段在跑的时候对方涨上来，段会因显存不够失败 [C26]。门槛不能挡住这件事。处置见放行件。
- **`/mnt/evo` 的磁盘。** 各段自己有 20 GB 的空闲下限 [C33]；步骤脚本只写几个小文件 [N01]。

## 表里“未演练”的行

- 6a 在真实卡上的显存：种子 06 的第一段在步骤一之前必然已经跑完（步骤一等的是后续链的第 0 段），所以种子 07 起跑时这份程序已经在真实卡上跑过一次 [N01]。
- 6d 交接程序被杀：后果是卡空着，不丢数据。由执行方的定时读数发现 [N01]。
- 5a 的竞态：见该行 [N01]。

这三行都不在任何不可重做的步骤之后，不挡放行 [C01]。

```claims
C01 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 3 | contains "全程不读标签，每一段都能经统筹的放行件重做"
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 896d36d039faaf7c52d8f45928a47bef6b54905231437937b76ea3fb7cb39930
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 3431505206ec72a0a2a28b94f8cc382b61aa485b3333e8d0223158ef59766ba2
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_release.py | 3d76d496af28dc76c54338d9e4e97d196029b9c88b2692c0a2584e62ad44170f
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_first.py | 28a45f7d587cf9869cf67c78ce7b9b78f0d2281ab0eaa08812ee18a503fc7c26
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | ab7fe25596d30bb84e5b26476fb7cf90e2679f1ef30666f8c7cc18af4fd91347
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_03_console.txt | 2ee4eb9e577299bb38233c7d4369b1b155d66c3fba20db628d29c5c680a9c235
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LONG_241.txt | b6f500337772f67daf66f98c92491a369ac22733ec13c26422c5fc4eb6e48370
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\RECHECK_LONG_241.txt | dbba1a911cee48ae37fc72651416b123ba1b21818b76b2dc6595005747c8eaae
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\M6_2_console.txt | 10 | contains "RESULT PASS 9/9"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_03_console.txt | 8 | contains "PREFLIGHT_PASS"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 135 | contains "the release file is not the launched one; nothing was moved"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 62 | contains "RESULT PASS 53/53"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 144 | contains "if started != ended:"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 149 | contains "!= 'launch'"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 106 | contains "if not path.is_file() or not side.is_file():"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 57 | contains "raises in 6162 of 1109797 readings"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 107 | contains "return None, 'no release file with sidecar'"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 193 | contains "if cfg['max_polls'] is not None and polls >= cfg['max_polls']:"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LONG_241.txt | 5 | contains "PASS 3919 s"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 174 | contains "'the chain is not held'"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 56 | contains "PASS no record of the CPU preflight"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 140 | contains "if held == 2:"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 191 | contains "a main segment or its hand-over stopped"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 50 | contains "g_07_fails_and_the_chain_stays_held"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 105 | contains "free = threshold(peak, c['context_mib'], c['margin_mib'])"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 196 | contains "0o444"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 208 | contains "the file that was moved aside is not the launched release"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 52 | contains "h_resume_refuses_an_altered_release"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\RECHECK_LONG_241.txt | 17 | contains "RECHECK PASS 7/7"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_release.py | 21 | contains "FLOOR = 20 * 10 ** 9"
N01 | nocode | 统筹的读法、判断与未演练说明
```
