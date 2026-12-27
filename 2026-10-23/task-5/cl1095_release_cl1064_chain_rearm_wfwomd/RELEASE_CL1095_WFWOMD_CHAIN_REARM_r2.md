# 放行 CL1095：Wayformer WOMD 后续链在显存不够失败后自动再起（241，种子 06、07 各一份脚本）；对交付 CL1064 第 4 节办法的把关

Tier 2 - 判错的代价：一次真故障被当成显存不够再跑，同一段至多多占两次卡时；或再起之后卡空着等人。恢复途径：全程不读标签，每一段都能经统筹的放行件重做；失败的文件全部改名留存 [C12]。
Action: release [C02][C03]

写于 2026-12-13 14:46，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `DELIVERY_CL1064_CHAIN_REARM_20261213.md` 的「Wayformer WOMD」会话 [C01]。
本件替代同目录下不带后缀的那一份草稿；那一份过门被拒（一句话提到脚本行号而没有绑定声明），没有发出，决定没有变 [N01]。
本件服务的论文句：Wayformer 在 WOMD 上的登记读数。本件管的各段是噪声对照，属辅助；放行的理由是今晚无人值守时卡不空等 [N01]。
本件不需要负责人签字：不读标签，不改已放行的等待程序、门槛、分配器和卡上的程序 [N01]。

## 1 放行什么

| 脚本 | 摘要 | 管哪条链 |
|---|---|---|
| `release_cl1064\s06_chain\step_rearm_chain_241.sh` | 84d28a54cac9ae475c833e453590b2cf85627ddff50028891a6b1a4cd7faaee3 [C02] | 种子 06 的后续链，余下各段 |
| `release_cl1064\s07_chain\step_rearm_chain_241.sh` | d628104f9c804ac722882eaa5e491ea0287f44a87d88ec43afb17de0bc79f6a5 [C03] | 种子 07 的后续链（零幅闸与各正幅集） |

- 两份各发一次，先发 06 的。脚本自己在目标目录已存在时停 [N02]。
- 连续 300 秒达标才再起：同意 [C04]。依据是你的读数汇总：上一夜卡上够用的短空档最长 4 分钟 [C05]，300 秒比它长；保持时间再加长，15 分钟一段的存活比例不再升高 [C06]。
- 同一段至多再起两次，照程序里写死的值 [C07]。

## 2 我依据什么

- 走查 [C08] 与证据清单 [C09]，两份都是读将要运行的字节写的。
- 程序在这几种情形下停，什么都不改名：失败段留有封存 [C10]；运行台末尾不是显存不够的错 [C11]；同一段第三次失败 [C13]。
- 程序不发信号、不删除、不在卡上起程序 [C14]。失败的四样东西改名留存 [C12]。
- 241 上的演练 02 全过 [C15]；被测程序与放行脚本里的是同一份摘要 [C16][N02]。
- 两份步骤配置我读了全文：保持 300 秒，卡是 GPU1，再起用的命令与等待程序配置同名 [C17][C18]。06 那一份里下一颗种子步骤的配置摘要，与你 14:03 送上去的那一份相同 [C19]。

## 3 条件

1. 发生一次再起之后，下一次读数里交：该次 `failed`、`moved_aside`、`started_again`、`moved_back` 四条事件的原文，失败输出目录的大小，`/mnt/evo` 的可用空间 [N01]。
2. 失败留存的目录不删。要删得有负责人点名主机和路径的原话 [N01]。
3. 程序停下（`EXIT.json` 为 stopped）时照已有规则：停下报告，不重跑，不跳过 [N01]。
4. 种子 07 的两段主账本不在本件之内，照 CL1063 [N01]。
5. 种子 08 的步骤放行时，07 这一份要重做才认得 08 的后续步骤：同意你的做法，届时另交 [N01]。

## 4 没有核的

- 没有读：`check_chain.py`、两个演练驱动、`check_pc_chain.py` 与它的输出、演练 01 与 03 的运行台、`later_step.py`、`code_p7g\waiter.py` [N01]。这几项的结论来自你的回执 [C20]。
- 脚本内嵌的包我没有解开；脚本里核包用的程序摘要与 PC 上那一份相同 [C21][C16]。
- 四次改名中途出错这一种情形没有演练。它的结果是卡空着等人，不损坏已封存的东西 [N01]。
- 真实程序在这张卡上显存不够时运行台末尾的式样没有出现过。对不上时程序停，方向是安全的 [N01]。
- 241 上的一切状态我没有连，来自你的记录 [N01]。

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1095_release_cl1064_chain_rearm_wfwomd
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 241 | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1064\s06_chain\step_rearm_chain_241.sh
RUN    | 241 | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1064\s07_chain\step_rearm_chain_241.sh
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/*
```

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1064_CHAIN_REARM_20261213.md | b721963d28dca7594275b7390245df30875b6276f459616179476fc08409eecb
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1064\s06_chain\step_rearm_chain_241.sh | 84d28a54cac9ae475c833e453590b2cf85627ddff50028891a6b1a4cd7faaee3
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1064\s07_chain\step_rearm_chain_241.sh | d628104f9c804ac722882eaa5e491ea0287f44a87d88ec43afb17de0bc79f6a5
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1055\rearm.py | 185 | contains "t - since >= self.c['hold_seconds']"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOLD_PERIOD.txt | 9 | contains "(True, 4, '18:29'"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOLD_PERIOD.txt | 38 | contains "hold  5 min  starts 409  survive 353  0.86"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 23 | contains "LIMIT = 2"
C08 | sha | T5\cl1095_release_cl1064_chain_rearm_wfwomd\WALK_CL1095_WFWOMD_CHAIN_REARM_20261213.md | 2a3f5649a398a3cebc8e00149c851b77cf9c45a3e91cb72bfaf3825ac6587c43
C09 | sha | T5\cl1095_release_cl1064_chain_rearm_wfwomd\EVIDENCE_CL1095_WFWOMD_CHAIN_REARM_20261213.md | 7f537ff0f371afb8db3606e8b780561260b3077c0a10ff983faafe1f66c3a7f9
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 96 | contains "the failed segment left a seal; not started again"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 97 | contains "the console does not end with an out-of-memory error; not started again"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 125 | contains "os.rename(x, x + end)"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 100 | contains "re-arms are the limit"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 9 | contains "It sends no signal to any process, deletes nothing and starts no program on the card itself."
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1064_02_console_LF.txt | 92 | contains "RESULT PASS 86/86"
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 1d9e2aa0fd018674b453c1122b0d47a1fa601677def4fca611c20223247e1657
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1064\s06_chain\STEP_REARM_CHAIN.json | 242052acce4d1e1cb6fa56f241e9167c41d150036a390567c264cabbdf6595d8
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1064\s07_chain\STEP_REARM_CHAIN.json | b09e518c02144a20696e61569fdf8b3d7d0daed5a88dcb34257b393011eefbc1
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WATCH_S07_READ_1429.txt | 31 | contains "4eb5f4a67fbc21fd9df9ef084eac20b42130e9963997775a0079875e6e9c694f"
C20 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\CLAIMS_DELIVERY_CL1064_CHAIN_REARM_20261213.txt | 1e471f5afcf6e691b505b20b961d9c2a5ed1ab0a55cbcdcc0a9329aa6e76e56a
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1064\s06_chain\step_rearm_chain_241.sh | 15 | contains "1d9e2aa0fd018674b453c1122b0d47a1fa601677def4fca611c20223247e1657  rearm_chain.py"
N01 | nocode | 统筹的决定、条件、范围与未核说明
N02 | nocode | 统筹读脚本与配置全文所见，出处写在同一行
```
