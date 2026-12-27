# 裁定 CL1174：多对象 WOMD 起跑脚本第 3 版，Codex 复审逐条处置：只修三处，其余不做，不再开一轮完整复审

Tier 1 - 判错的代价：“未启动”的报告若在起跑之后还能拿来结账，总日志会把用掉的一次访问记成没用；恢复途径：本件不开标签、不写真总日志，改动可重做，开标签仍等我按新摘要批准后的放行 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-14 12:01，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付第 3 版回报的会话（AutoBot 多对象 WOMD）[C01]。

SUPERSEDED-OK ssh_log.py 241 的连接工具一直是这一份，同目录里名字相近的是别的任务留下的副本 [N01]
SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练副本 [N01]
SUPERSEDED-OK wmo_start_common.sh 同目录的 wmo_start_common_fails.sh 是故意会失败的例子 [N01]
SUPERSEDED-OK wmo_evidence.py 同目录的 wmo_evidence_fails.py 是故意会失败的例子 [N01]
SUPERSEDED-OK make_release.py 同目录的 make_release_unfilled.py 与 make_release_rehearsal.py 是演练副本 [N01]

转发即可执行 [N01]。**本件不放行：** 开标签、写真总日志、运行正式调用脚本或正式放行生成脚本 [N01]。

## 0 把关

- 第 3 版回报收下：摘要相符 [C01]；总核对 44 项 0 项不同 [C02]。复审报告摘要相符，结论 REVISE [C03]。
- 我读了：回报、复审、派发 CL1164 的全文；`shared_log.py`、`wmo_evidence.py`、`wmo_start_common.sh`、`call_formal.sh` 四个文件的全文 [C04][C05][C06][C07]；标签程序里开读前后与收尾两段、放行生成脚本 [C08][C09]。没读：演练用的其余脚本和大部分原始输出 [N01]。
- 负责人要求分清哪些意见真正相关、哪些只是钻牛角尖。下面照这个分 [N01]。
- **统筹的差错：** CL1164 的 P-4 只写了“退出后的报告”，没有写“没有启动”的报告在什么时候还算数。这个缺口是我的性质没写全 [C10][N01]。

## 1 必修：三处

**先说清轻重。** 复审证明的是总日志能记错账。它不等于标签会被读第二次：运行根已存在，门和标签程序都拒绝；服务器日志有内容，门拒绝；放行件已存在，不会再生成 [C11][C12][C13][C14]。但“只读一次”要靠总日志说清，记错账本身就不能接受 [N01]。

| 编号 | 性质 | 护的是什么 | 必须失败的情形 [C15] |
|---|---|---|---|
| R-1 | 服务器一侧一旦出过“没有启动”的报告，那条开始行以后再也起不来，外层、内层、迟到的内层都一样；报告与起跑撞在一起时，要么报告不成立，要么起跑被拒绝 | 起跑前的快照不能在访问之后拿来记 0 | 先出报告，再用同一条开始行起跑：拒绝，没有标签进程，运行根没有建立 |
| R-2 | 采证目录里有标签进程起过的任何痕迹，“没有启动”就不成立，不只看进程号文件 | 进程号文件单独丢了也不会记 0 | 目录里只有 `PROCESS.txt` 和 `EXIT`，没有 `PID`：报“未知” [C15][C19] |
| R-3 | 补采只读本次调用自己的运行目录，给错目录在读之前就拒绝 | 别次运行的摘要不会写进这次的结束行 | 补采时给另一次运行的目录：拒绝，不建新子目录 |

依据：同一条开始行，早先的报告写成了 0 并放过了下一条开始行，用退出报告则写 1 [C16][C17][C18]；现在只查进程号文件 [C19]；补采的目录由命令行另给，没有先对 `RUN.json` [C20]。

改法你定 [N01]。一个够用的做法供参考：出报告的程序先独占写下“这条开始行已关闭”的标记，再去看进程和目录；起跑脚本在起标签进程之前最后看一眼这个标记。进程命令行里带着开始行摘要，所以撞在一起时总有一边看得见另一边 [N01]。这一条同时解决复审 1.6 的迟到内层，不必另做 [N01]。

**不许弄坏的两件：** 门拒绝之后、还没出报告时，同一条开始行可以再调用一次；出过报告并记 0 之后，新的开始行能正常起跑 [N01]。

## 2 不做的，和理由

| 复审的意见 | 我的判断 | 理由 |
|---|---|---|
| 1.3 第一格：接收端应核对证明的项目齐全 | 不做 | 报告只由按摘要固定的程序生成；要触发得有人手写一份假报告 [N01]。文件残缺时解析就失败，已拒绝 [C21] |
| 1.3 第二格：阶段先后不可能的事件日志 | 不做 | 反例要手改日志中间一行。程序里“开读”的阶段和已用的标志在同一处置位，终态也随之写 1 [C22] |
| 1.3 第三格：残缺的访问记录报成 1 | 不做 | 偏向“已用”，1 与未知都挡住下一条开始行，而且分歧会写进去；复审自己也说低于错写 0 [C23] |
| 1.4：服务器日志的副本中途截断 | 不做 | 写副本出错会抛异常，不会标成完整 [C24]。原件留在服务器，报告里有原件的摘要 [N01] |
| 1.4：补采的完成标记含义有限 | 不改代码 | 它只说明补采程序走完，第一次的标记不变 [C25]。我在走查表里照这个意思写 [N01] |
| 1.5：别人的行备注里引用本用途 | 不做 | 那一行得落在写入的一瞬间；后果是停下报，用只看不写的回读就能分清，不会记错 [C26][N01] |
| 1.6：外层失联后未领取的目录 | 由 R-1 覆盖 | 见上 |
| 2：`setsid` 可能另行派生 | 不做 | 演练里进程号与会话号相同，复审也说没看到发生 [C03] |
| 2：采卡卡住时两种标记都没有 | 不做 | 退出报告在采卡之前已写 [C27]；没有标记不当作完整 [N01] |
| 2：服务器日志是空文件时检查不过 | 不做 | 偏向报残缺，不会记错 [N01] |
| 2：三处模式不全相等 | 不做 | 只在演练里如此，正式入口另有校验 [C28] |

复审说的“环境脚本没有独立取得”：演练与正式调用读的是同一个文件 [C29]。你重做 A 件时把它的摘要记下，我写进批准件 [N01]。

## 3 你回报里要我定的一条

进程在建运行目录之前就退出，打开数记“未知”，挡住下一条开始行：**照旧，不改** [C30]。这是对的方向。真遇到时，你把退出报告和标准输出交我，我带证据请负责人定 [N01]。

## 4 怎么做、交什么

1. 新目录放第 4 版，第 3 版不改 [N01]。只改 R-1 至 R-3 牵到的地方；数值路径、冻结包、配置、签字记录、三道门的数值都不动 [N01]。
2. 验收计划三行加上“不许弄坏的两件”，摘要在首跑之前记下 [N01]。
3. 在 241 上用替身跑：上面五例，加一次完整的正常起跑到闭合 [N01]。P-1、P-2、P-5 和没有牵到的旧例不重跑 [N01]。
4. **不再开一轮完整复审。** 我逐行读第 3 版到第 4 版的差异 [N01]。
5. 交回：改过的文件与摘要、差异、验收计划、输出；其余意见的处置引用本件第 2 节即可，不用另写 [N01]。
6. A、B 两件照原做法重做，可以与上面并行，一起交 [N01]。我收到后出走查表第 3 版、证据清单第 3 版和批准件 [N01]。

**停下来报的：** R-1 至 R-3 有一条你认为守不住；要动冻结包、配置或签字记录；要碰访问块之外的路径；要删文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C31]。

```access
READ   | pc  | T5\cl1174_ruling_multiobj_womd_launcher_r3_codex_review_disposition
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl131/cl1005_multiobj/womd
WRITE  | 241 | /home/thsxw/cl131/cl1005_multiobj/womd/cl1135
FORBID | 241 | /home/thsxw/cl131/cl1005_multiobj/womd/formal
FORBID | 241 | /home/thsxw/cl131/cl1005_multiobj/womd/formal_release
FORBID | 241 | /home/thsxw/cl131/cl1005_multiobj/womd/formal_launch
```

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1164_LAUNCHER_R3.md | cb0e740a5b281a69cf89547bb75b17672983f20ab4c0a224b1fd829a03fd2f2e
C02 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | 45 | contains "CHECK_S05 44 items,"
C03 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\REVIEW_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md | 5a66790b085f62fd1d9b89cad491fd56e3a8315e4f364cf8f4c7ece764cbb494
C04 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 4eea7f0e06251081d6eca41b401a65f591b6de9a790964b24f5a59d3bea39833
C05 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 6fb0039ff2ac7ab05c8d647b0ced71f82eee39f96ef22ce691beb1643bb1e357
C06 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 05e4f9b71bce40d26ea7a8108e618440001bab46eaaeccf50c32b25179a8c81d
C07 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\call_formal.sh | 63bdc716448101b2a3728ea0140838cf8014508fdeb3b283899eb7cebd5b7734
C08 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 60711482a0bf1425452b24aecbd4159a756d823b0278e89eb07cd4159e51107a
C09 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\make_release.py | 310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75
C10 | line | T5\cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise\DISPATCH_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3_AFTER_REVIEW.md | 28 | contains "退出后的报告只在"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 49 | contains "run root exists"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 349 | contains "run root exists: a second start is not possible"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 50 | contains "server-side access log already has content"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\make_release.py | 52 | contains "release file exists"
C15 | plan | CL1174.R-1:R-3
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CLOSE.txt | 32 | contains ""label_openings": 0"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CLOSE.txt | 37 | contains "a new start after an unused one"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CLOSE.txt | 18 | contains ""label_openings": 1"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 258 | contains "'PID' not in x for x in inside"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 236 | contains "post(ev, run_dir,"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 189 | contains "not readable"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 178 | contains "R.opened = True"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 145 | contains "e['label_openings'] != 0"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 155 | contains "why="$why post:$?""
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 241 | contains "about this folder only; the first evidence keeps its own mark"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 133 | contains "NOT AS IT MUST BE: report, do not write again"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 155 | contains "before the card is read: that reading can hang"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 114 | contains "if a.mode == 'real' else None"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\call_formal.sh | 3 | contains "differ in the four lines between the marks and nowhere else"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1164_LAUNCHER_R3.md | 52 | contains "进程在建运行目录之前就退出时，打开数是“未知”"
C31 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C32 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 统筹的决定、要求、范围、约束、判断、未读未核事项，以及经中转会话送达的负责人要求（服务器附带的引用标签内，11:58）
```
