# 派发 CL1164：多对象 WOMD 起跑脚本按复审意见修订（七条性质），改完自己调 OpenAI 接口复审一次，再交我按摘要批准

Tier 1 - 判错的代价：改过的起跑脚本若仍把用掉的访问记成没用，或留下配不上的总日志行，那一次访问就说不清；恢复途径：本件全部不开标签、不写真总日志、可重做，开标签仍等我按新摘要批准后的那一行放行 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-14 01:50，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1158 三件回报的会话（AutoBot 多对象 WOMD）[C01]。

SUPERSEDED-OK ssh_log.py 241 的连接工具一直是这一份，同目录里名字相近的文件是别的任务留下的副本，不用 [N01]。

转发即可执行 [N01]。本件不放行：开标签、写真总日志、运行正式调用脚本或正式放行生成脚本 [N01]。

## 0 统筹的差错与现状

- **统筹的差错：** 我在走查表第 2 版和批准件里写过“总日志脚本失败的方向是不写”。不对：开始行先追加、后建本机回执，回执建不成时行已经在日志里 [C02][C03]。复审指出的，我核过代码，属实 [C04]。
- **批准 CL1158 里按摘要批准的那七个文件，现在不再是可起跑的版本** [C05]。第 3 节各步都不做。A、B、C 三件的结果留用；新一轮放行之前 A、B 照原做法重做一次 [C01]。
- 冻结包 v4、配置、签字记录、三道门都不动 [N01]。

## 1 要守的七条性质

改法你定，属于工程；我只写性质、它护的东西、和一个核对它时必须不过的情形 [N01]。数值路径、冻结包里的任何文件、访问次数、登记的量都不许动 [N01]。

| 编号 | 性质 | 护的是什么 | 必须失败的情形 [C06] |
|---|---|---|---|
| P-1 | 写开始行或结束行的那次调用无论怎样返回，要么日志里没有多出这个用途的行，要么本机已有一份落盘的记录写着那一行的摘要 | 总日志每一行都配得上 | 回执路径的上级目录不存在：日志不多一个字节 |
| P-2 | 写的窗口里别的任务追加了完整的别用途行：自己的行在日志里出现一次、原有字节没变，就算写成；自己的行缺或有两次，拒绝并报 [C06] | 共用日志不因别人的正常追加而误报 | 自己的行被写了两次 |
| P-3 | 结束行只接受同一次运行的报告：模式、运行根、放行件摘要、开始行摘要与未闭合的开始行一致 | 结束行不记成别次运行的结果 | 拿演练的报告去闭合正式的开始行 |
| P-4 | 退出后的报告只在**正面证明**没有用掉时才写“打开数 0”；运行目录不在、给错、证据缺或残缺，一律写未知 | 一次性访问：残缺与冲突按已用对待 [C04] | 运行目录不存在而退出码为 0 |
| P-5 | 标签进程写标准输出和标准错误时，不会因为终端堵住、终端丢失或旁路程序退出而被卡住或出错 | 访问用掉之后进程不被观测手段伤到 | 演练里把会话的终端断开、旁路读的程序结束，替身进程照常跑完 |
| P-6 | 只凭环境里带着一个变量，进不了内层那一段；内层只认本次外层调用刚建的采证目录 | 不跳过外层的门、会话与回读 | 外层调用时环境里预先放了指向旧目录的变量：拒绝，旧目录一个字节不变 |
| P-7 | 完成标记只在退出后采证与检查都成功时写；不成功时写另一种标记。补采进新的子目录，只读退出后的现状，不碰第一次的证据 | 证据不被覆盖，残缺不被标成完整 | 采证程序中途失败：没有完成标记 |

现在的代码在这五处各差一步，供你定位，不是改法 [C02][C07][C08][C09][C10]。

**我不采纳复审的几处，你不用做：** 与别的写者之间建共同互斥；把 B 扩成预读或预先取摘要；为真日志的编码与换行另做探查（开始行的调用本身先读先判，判不过就不写）[C04][C02]。

## 2 演练与验收计划

- 新目录放新版，旧版不改 [N01]。演练仍用替身：自造的日志、演练配置、演练根；真总日志不开、不写 [N01]。
- 验收计划你写：七条性质各一行，每行一个该通过的例子和上表最后一栏那一个例子，观测值与写定的值并排打印，计划的摘要在首跑之前记下 [C06]。
- 241 上的整链演练照第二次那样再走一遍，正式的三个目录全程不存在 [C01]。

## 3 改完后的复审：你自己调 OpenAI 接口，一次

负责人 12-14 01:42 的原话：“cl253修改后可以让它自己调用openai API去复审，模型选GPT6.3astra，本机终端已有API key” [N01]。

- **复审包自足：** 新旧两版的逐文件差异；上一轮复审报告 [C04]；改后每个脚本的路径与摘要；本件第 1 节七条性质；演练输出 [N01]。
- **问三件：** 七条里哪一条仍然能被破坏，给出代码路径；差异有没有弄坏原来成立的东西；还缺哪些事实 [N01]。
- **不进包的：** 任何标签或真值、真总日志的内容、我的封存判断、密钥 [N01]。密钥只从本机环境读，不写进任何文件、命令行记录或日志 [N01]。
- 只对最终差异复审这一次，不逐轮送 [N01]。接口返回的原文原样存下。它的意见你逐条写：采纳、不采纳、理由；涉及第 1 节性质的照改并重演练，其余记下 [N01]。

## 4 交回

新版每个文件的路径与摘要、差异、验收计划与输出、241 演练输出、复审原文与你的逐条处置 [N01]。我据此出走查表第 3 版、证据清单第 3 版和新的批准件；开始行在那之后才放行 [N01]。

**盘：** 241 那块盘的安排见裁定 CL1162，照旧 [C11]。

**停下来报的：** 某条性质你认为守不住或与冻结包冲突；要动冻结包、配置或签字记录；要碰访问块之外的路径。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C12]。

```access
READ   | pc  | T5\cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise
READ   | pc  | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\*
READ   | 241 | /home/thsxw/cl131/cl1005_multiobj/womd
WRITE  | 241 | /home/thsxw/cl131/cl1005_multiobj/womd/cl1135
FORBID | 241 | /home/thsxw/cl131/cl1005_multiobj/womd/formal
FORBID | 241 | /home/thsxw/cl131/cl1005_multiobj/womd/formal_release
FORBID | 241 | /home/thsxw/cl131/cl1005_multiobj/womd/formal_launch
```

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1158_ABC.md | e2404162b63e4585ab031f71c335b38647341f8f878537abe49d94d448c23a3b
C02 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\shared_log.py | fa86691a3ead4f47b426c1e4ef6a9a30c35f8c114fce9a1666a2cd59224d701c
C03 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\shared_log.py | 106 | contains "with open(record, 'x'"
C04 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\REVIEW_CL1158_MULTIOBJ_WOMD_WALK_R2.md | 7c93f44191057efad6d2cb61114baafdc59ba6c225a22446410e794accfe15ee
C05 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\APPROVAL_CL1158_MULTIOBJ_WOMD_LAUNCHER_BY_SHA.md | 518f1d1a9c1fe352b36f703d0b5f4efb7d235e1e17042e9b187aba1140e9c980
C06 | plan | CL1164.P-1:P-7
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_evidence.py | 93 | contains "openings = 1 if acc else"
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\call_formal.sh | 23 | contains "tee"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 17 | contains "EV=${WMO_EV:-}"
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 130 | contains "COMPLETE"
C11 | sha | T5\cl1162_ruling_multiobj_womd_abc_accepted_and_241_evo_space\RULING_CL1162_MULTIOBJ_WOMD_ABC_ACCEPTED_AND_241_EVO_SPACE.md | 365fdb0e759c5401bc8c265ffaafb9bbed0fe43cb717fca3255ee253fbf9f2ab
C12 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项，以及经中转会话送达的负责人原话（服务器附带的引用标签内，01:42）
```
