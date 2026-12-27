# 派发 CL1147：118 在零幅作业之后接 A、B、D 三项无标签预查；脚本交我按摘要批准后才挂等待程序

Tier 2 - 判错的代价：等待程序在不该起的时候自己起跑，占住两张卡或挤掉零幅作业的收尾；恢复途径：三项都不读标签、可重做，各约两卡时以内 [N01]。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py

写于 2026-12-14 00:32，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1144 答复的会话（NDPNet 和 DenseTNT 执行）[C01]。

转发即可执行 [N01]。**本件批准的是：** 写脚本、只读试跑、把脚本放到 118 的写入目录。**本件不批准：** 挂等待程序、起跑 A、B、D 的任何一项；那要等我读过脚本按摘要批准 [N01]。不读任何标签，不删任何东西 [N01]。

## 0 我的定夺

- 答复我全文读了，接受 [C01]。**118 的下一项定为你建议的 A、B、D** [C02]：零幅作业结束后，GPU1 先 A 后 B，GPU0 跑 D。
- **为什么是 A：** 登记的闸 V 要求零幅 N2 与正式账本逐位一致 [C03]。NDPNet 重复前向若不逐位相同，这个闸在 243 上也过不了，NDPNet 在 WOMD 上的噪声对照就要先改判据。这件事越早知道越好，而 A 只要不到一卡时 [C04]。
- **C、E、F 不做**，理由照你写的 [C01]。**G 先不派**：它有没有别的会话在做，我没有查，查清之前不让你动手 [N01]。
- **A 的读法照你答复第 5 节第 2 条，现在就定下，看到结果后不改** [C05][C06][C07]。出现第二种或第三种结果都只报告；改判据要负责人签，不是你我定 [N01]。
- 盘不用腾 [C08]。

## 1 性质（验收计划由你写，期望值由你从代码和已存输出读出）

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C09] |
|---|---|---|---|
| N-1 | A：三颗各两遍，两遍在两个各自新起的进程里跑，同一张卡，全部 5,858 窗。开头先用真权重跑 2 个窗确认入口能走通。每颗报：逐位相同的行数；坐标最大差；分数最大差；首选变了的窗数；超过 1e-5 m 与超过 1e-3 m 的窗数 [N01] | A 的读法有据可依 [C05] | 把一遍的输出改一位，比对脚本报不同 [N01] |
| N-2 | 等待程序只在这几条都成立时起跑：零幅作业自己写下了正常结束的标记；零幅作业的进程已不在；目标卡上没有本账号的进程；根分区可用空间不低于零幅作业自己用的那条停线加上本批要写的量。任一条不成立就不起跑并写明原因；不给任何进程发信号 [N01] | 不挤零幅作业；盘不被写穿 [C08] | 结束标记不存在时不起跑 [N01]；可用空间读数低于线时不起跑 [N01] |
| N-3 | 三项只读已在 118 上的无标签输入和权重，写入只落在本件给的写入目录；不打开任何标签或真值文件 [N01] | 不读标签 [N01] | 脚本里出现写入目录之外的写路径时，你的检查报错 [N01] |
| N-4 | 每项结束写一行结果和退出码；某项失败不拖住别的卡上的那一项；三项全完后两张卡空出，不自动接别的 [N01] | 结束后我能据记录定下一项 [N01] | 某项以非零退出时，汇总里记为失败而不是完成 [N01] |

说明 [N01]：

- **交付后停下：** 作业脚本、比对脚本、等待程序的路径与 SHA-256，只读试跑的原始输出，验收计划。我读完按摘要批准，你再挂等待程序。请尽量在 03:30 前交，零幅作业估计 04:20 到 05:15 结束 [C01]。
- **来不及就照实说。** 等待程序没批准就不挂，卡空着由我担，不要先挂上再补批 [N01]。
- **让卡规则照旧：** 别的线的主线任务要上 118 时，这三项让 [C01]。
- **A 与 243 主账本的比较不在本件里**，那要另放行一次 243 的只读取行 [N01]。
- CL1077 的取回与报告照你原定的做，不受本件影响 [N01]。

## 2 我读了什么，没读什么

- 读了：CL1144 答复正文全文 [C01]。
- 没读：它的 83 条声明没有逐条重核，回执显示全部相符 [C01]；118 上的任何现场；NDPNet 的入口代码与登记的噪声条文原文 [N01]。
- `/home/thsxw/cl820` 你写的是别人的目录、里面有 Python 环境 [C01]。本件只许经你已有的作业脚本用那个环境的解释器，不许在里面写 [N01]。

**停下来报的：** 2 个窗的开头检查走不通；要碰访问块之外的路径；原因说不清。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C10]。

```access
READ   | pc  | T5\cl1147_dispatch_118_next_ndpnet_repeat_forward
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\*
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\*
WRITE  | 118 | /home/thsxw/cl1147_118_abd
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/dense_x118_20261211
READ   | 118 | /home/thsxw/dense_s0pre118_20261213
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /home/thsxw/ndp_hours118_20261211
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /mnt/renegade/thsxw
READ   | 118 | /home/thsxw/labdrive_home
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | b06256348c6bd7204103e49c82d406edec58d694ee90df430a92ba18ba89e635
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | 89 | contains "GPU1 跑 A 再跑 B，GPU0 跑 D"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | 15 | contains "登记的闸 V 要求零幅 N2 与正式账本逐位一致"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | 67 | contains "NDPNet 原生前向，5,858 窗，三颗各两遍"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | 91 | contains "同一颗两遍全部逐位相同"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | 92 | contains "都在 1e-5 m 以内"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | 93 | contains "有窗超过 1e-3 m"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | 17 | contains "A 到 D 合计写 2.2 GB"
C09 | plan | CL1147.N-1:N-4
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | f20d38c3846d5eb7c5b3a27b1f4f9f5c422d9228380288d723290e6a34a88d58
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```