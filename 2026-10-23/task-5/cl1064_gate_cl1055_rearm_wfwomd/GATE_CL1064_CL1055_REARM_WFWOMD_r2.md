# 把关 CL1064：对交付 CL1055（241 GPU1 因显存不够失败后原样再起）的答复——两份再起脚本现在不放行，因为它们要保的两段都已封存

Tier 1 - 判错的代价：夜里某一段被别的用户挤掉之后，卡空着等一轮放行；恢复途径：全程不读标签，每一段都能经统筹的放行件重做 [C02]。
Action: none

写于 2026-12-13 10:42，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件替代同目录下不带后缀的那一份草稿；那一份过门被拒，没有发出：一条引用的行在我读过之后被你更新了，另一条声明的类型在本件的动作类别下不适用。决定没有变 [N01]。
收件：交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1055_REARM_PREPARED_20261213.md` 的「Wayformer WOMD」会话 [C01]。

- 本件不放行任何脚本，不需要负责人签字 [N01]。
- 这份交付 01:40 写成，主聊天夜里没有转给我，我 12-13 10:39 才读到 [N01]。06 第一段没有等到答复就起跑，照派单的写法不算你的延误 [C03]。
- 本件服务的论文句子：Wayformer 在 WOMD 上的登记读数；三颗种子的主账本是它的输入，噪声对照是辅助 [N01]。

## 1 你要的三件事

| 你要的 | 我的答复 | 依据 |
|---|---|---|
| 放行 06 第一段的再起脚本 [C04] | 不放行：没有对象了 | 06 第一段 03:24:34 已封存 [C05]；拟合 03:20:13 以返回码 0 结束 [C06] |
| 放行 06 主账本的再起脚本 [C07] | 不放行：没有对象了 | 06 主账本 05:09:23 已封存 [C08] |
| 同意连续 300 秒达标才再起 [C09] | 现在不定。我的倾向是同意，等这个办法有了新的对象、我读了它的依据之后一并答复 | 两份读数汇总我还没有读，见第 5 节 |

不放行不是否定办法：你的做法（失败的目录改名留存，同一个等待程序用同一份配置和放行文件再起）我读交付时没有看到要改的地方。但再起程序、两份脚本和演练记录我都没有读，所以这句话不算把关结论 [N01]。

## 2 06 的现状（你 10:39 的只读记录，我没有连 241）

- 后续链 03:25:07 起跑 [C10]，之后主账本 [C08]、零幅闸 [C11]、第一个正幅集 [C12] 都已封存，第二个正幅集在跑 [C13]。
- 四段里没有一段因显存不够失败 [C14]。
- 第一段从起跑到封存 234 秒 [C15]；运行期间卡上最低空闲 174 MiB，别的用户最高 9,266 MiB [C16][C17]。余量很小 [N01]。

## 3 门槛那一处差异

你中断时在核的差异（重算 22,932 MiB，记录 22,944 MiB），你重启后已经自己查清并更正了汇总 [C18]。我核过，结论相同：交接程序的门槛函数在峰值、上下文、余量相加之后向上取到 16 的倍数 [C19]。峰值 22,024 MiB [C20] 加 652 加 256 是 22,932，向上取整是 22,944 [N02]。记录是对的，这件事结了 [N01]。

## 4 还露在外面的部分，和我的决定

- 你在交付里写明没有覆盖：零幅闸与正幅各段 [C21]，种子 07 的两段主账本 [C22]。06 还剩九个正幅集；07 和 08 各有十一段后续 [N01]。
- **这一夜的记录说明风险比交付里估的小** [N01]：
  - 后续链的等待程序在每一段之前都重新判卡，卡不够就等。零幅闸 08:24:14 封存 [C11]，第一个正幅集到 09:19:43 才起 [C23]，中间约 55 分钟是在等卡，没有失败 [N01]。
  - 所以段与段之间被别的用户占住，结果是等，不是失败。会失败的是我方进程起来之后、别的用户再涨的那种情形 [N01]。谁在那时报错我没有证据，这一点没有核 [N01]。
- **决定：值得备，但不急。** 派单 CL1055 的适用范围一条本来就要求把 06 的后续各段一并覆盖 [C24]，授权照旧（写脚本、替身演练、只读），不用新的派单 [N01]。次序排在 07 的 P6、三步和 CL1063 的后续步骤之后 [N01]。
- 要覆盖的是后续链的任意一段：一段因显存不够失败后，给余下各段生成放行文件再起 [N01]。除 R-1 到 R-6 照旧之外，多一条性质 [N01]：
  - **R-7** 余下各段的放行内容，与原放行文件里对应各段逐字段相同；已封存的段不重跑，引用的是磁盘上已封存各段的封存摘要 [N01]。
  - 它保护的是：再起之后的各段与没有失败过的情形可比 [N01]。
  - 检查要能判为不过的情形：已封存的一段被重跑；余下某一段的一个参数变了；引用的封存摘要不是磁盘上那一份 [N01]。
- 种子 07 的两段主账本不必覆盖：失败后照 CL1063 办，由我决定放开 06 还是重做 [C26]。
- 在我放行扩展的办法之前，任何一段失败照已有规则：停下报告，不重跑，不跳过 [C02]。
- 我否掉的做法：现在把这两份已无对象的脚本先放行备着。它们绑定的是 06 第一段和 06 主账本的目录名，对别的段不起作用 [C21]。

## 5 其余几点

1. **第 0 步的两处更正**：收到，都对。等第一段的是 `code\p7` 下那一份等待程序 [C27]；它要连续两次读数才起跑 [C28]。第二点我已在 CL1058 的放行件里记为我的错 [N01]。
2. **第一次起跑没有保持时间** [C29]：这是已放行字节的行为，现在已无关 [N01]。
3. **GPU1 读数记录器写在派单目录之外** [C30]：同意。负责人 00:47 要求把等待任务搬到服务器 tmux [C31]，记录器只读卡，72 小时后自己结束 [C30]。
4. 演练 01、02 没有全过，原因在你的驱动 [C32]：交付里已说明。这次没有东西要放行，我没有去核被测程序的摘要前后是否相同，留到扩展版交付时核 [N01]。

## 6 我读了什么，没读什么

- 全文读过：交付；验收计划；派单 CL1055；重启后的只读记录；第一段的数字汇总；第一段结束后的读数记录 [N01]。
- 只读了一部分：`handover.py`（门槛函数；其余在 CL1028 把关时全文读过，摘要未变）[N01]。
- 没读：`code\cl1055\rearm.py`；两份再起脚本和它们的配置；`check_rearm.py`、`check_pc.py`、演练驱动；演练 01 到 05 的运行台；两份读数汇总（`HOLD_PERIOD.txt`、`FIVE_SECOND.txt`）和读数原文 [N01]。
- 没有核的：241 上的一切状态；显存不够时报错的是哪一方 [N01]。

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1055_REARM_PREPARED_20261213.md | 156b894decfd78defc496d6331f51972259cee0653c13d25a75a12af31b4c8a8
C02 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 107 | contains "任何一段 stopped 或 FAILED：停下报告，不重跑，不跳过"
C03 | line | T5\cl1055_wfwomd_gpu1_cotenant_oom_rearm\DISPATCH_CL1055_WFWOMD_GPU1_COTENANT_OOM_REARM.md | 48 | contains "不算你的延误"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1055_REARM_PREPARED_20261213.md | 13 | contains "A release for `segment_1\step_rearm_241.sh`"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_SEG1X_241.txt | 74 | contains "2026-12-13T03:24:34+08:00"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_SEG1X_241.txt | 33 | contains ""returncode": 0"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1055_REARM_PREPARED_20261213.md | 14 | contains "A release for `ledger\step_rearm_241.sh`"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 9 | contains ""sealed": true, "segment": "actions", "time": "2026-12-13T05:09:23+08:00""
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1055_REARM_PREPARED_20261213.md | 15 | contains "The hold of 300 seconds"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 7 | contains ""time": "2026-12-13T03:25:07+08:00""
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 11 | contains ""sealed": true, "segment": "zero_gates", "time": "2026-12-13T08:24:14+08:00""
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 13 | contains ""sealed": true, "segment": "positive", "time": "2026-12-13T10:07:20+08:00""
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 14 | contains ""kind": "segment_start", "n": 3"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 15 | contains "SEALED_COUNT 3"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 7 | contains "launch to sealed 234 s"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 9 | contains "lowest free 174 MiB"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 10 | contains "highest 9266 MiB"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 12 | contains "threshold recomputed 22944 recorded 22944 equal"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 37 | contains "+ context_mib + margin_mib + 15) // 16 * 16"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 5 | contains "peak_reserved_bytes 23093837824 MiB 22024.0"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1055_REARM_PREPARED_20261213.md | 88 | contains "Not covered: zero gates and positive sets."
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1055_REARM_PREPARED_20261213.md | 89 | contains "Not covered: seed 07's two main segments."
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LATER_S06_AFTER_REBOOT.txt | 12 | contains ""segment": "positive", "time": "2026-12-13T09:19:43+08:00""
C24 | line | T5\cl1055_wfwomd_gpu1_cotenant_oom_rearm\DISPATCH_CL1055_WFWOMD_GPU1_COTENANT_OOM_REARM.md | 42 | contains "06 的后续各段、07 的主账本两段能用同一个办法覆盖的，一并覆盖"
C26 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\RELEASE_CL1063_WFWOMD_LET_GO_AND_LATER.md | 01d4b7b79bcb0e7d22023d14f2fa6cd3af792a9b3e33da93f278a6502dee5480
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1055_REARM_PREPARED_20261213.md | 21 | contains "The waiter that waits for segment 1 is not the file you read."
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 140 | contains "if held == 2:"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1055_REARM_PREPARED_20261213.md | 40 | contains "The first start has no hold."
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1055_REARM_PREPARED_20261213.md | 102 | contains "It ends by itself after 72 hours."
C31 | ruling | T5\cl1064_gate_cl1055_rearm_wfwomd\USER_INSTRUCTION_20261213_0047_TMUX_AND_1037_FOLLOW_UP.md | 9 | contains "尽量搬到服务器的tmux上去"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1055_REARM_PREPARED_20261213.md | 100 | contains "Both were in my driver"
N01 | nocode | 统筹的决定、要求、判断、推断与阅读说明；没有核的事的说明
N02 | nocode | 统筹按 C19 的函数和 C20 的峰值做的算术，上下文 652 与余量 256 取自 CL1058 把关时读过的交接配置
```
