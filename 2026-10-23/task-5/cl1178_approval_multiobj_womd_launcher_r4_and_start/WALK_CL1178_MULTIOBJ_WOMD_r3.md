# 走查表 CL1178（第 3 版）：AutoBot 多对象 WOMD 正式运行，起跑脚本换成第 4 版以后，从总日志开始行走到结束行 [C01]

Tier 3 - 判错的代价：WOMD 评估标签为这项分析追加的那一次访问花在中途失败的程序上，不能重读；恢复途径：本表自己不批准任何运行，批准写在同目录的批准件里 [N01]。
Action: none

写于 2026-12-14 12:27，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练副本 [N01]

**本件取代走查表第 2 版 [C02] 的第 0 到 6 步、第 14、15 步、第 3 到 6 节。** 第 2 版的第 7 到 13 步是标签进程自己的步骤，冻结包和正式配置的字节没有变，照旧有效，不重抄 [C03][C04]。

**结论：可以起跑。** 访问记录写下之后的各步里，没有演练而又能不用标签演练的，没有剩下；残余三条写在第 4 节 [N01]。

路径简写：`L` = `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch`；`S6` = `L\s06` [N01]。

## 1 我读了什么

- **全文：** 第 4 版回报 [C01]；第 3 版到第 4 版的差异 [C05]；第 4 版的 `call_formal.sh`、`wmo_start_common.sh`、`wmo_evidence.py`、`shared_log.py`、`make_release.py`、`fill_ruling_sha.py`、`verify_release.py` [C06][C07][C08][C09][C10][C11][C12]；两段演练的原始输出 [C13][C14]；A、B 与摘要的原始输出 [C15]；核对输出 [C16]；验收计划 [C17]；签字单第 2 版 [C18]。
- **部分：** `wmo_label.py` 的 330 到 372 行（全文读过，摘要没变）[C03]；正式配置的 60 到 110 行 [C04]；演练采证目录里的卡、盘、内存读数与标准输出 [N01]。
- **没读：** 演练用的 `t_gate.sh`、`t_notstarted.sh`、`lib_s06.sh`、`chain_a.sh`、`chain_b.sh` 和核对脚本 `check_s06.py`、造日志的 `test_log_s06.py` [N01]。它们的输出我逐行看了，每一行都同时印出写定的值和观测值 [C13][C14]。
- **没有打开：** 真的总日志；评估集目录 [N01]。

跨家族复审做过两轮，对象是第 2 版和第 3 版，两轮都是 REVISE [C19][C20]。第 4 版只改第二轮里我认定相关的三处，没有再送第三轮；差异由我逐行读 [C21][C05]。

## 2 逐步表（第 0 到 6 步、第 14、15 步）

| 步 | 做什么（进程、位置） | 留给下一步的状态 | 这里会怎样失败 | 失败的代价 | 演练过没有 |
|---|---|---|---|---|---|
| 0 | 241：放上 `call_formal.sh`；重做 A、B；核 `env.sh` 等摘要；看三个门的量和正式三个目录在不在 [N01] | 241 的 `s06` 多一个文件 | 任一项不符 | 访问没用掉；不写开始行，报我 | A、B 在 12:08 用同样的脚本走过，两项都通过 [C22][C23] |
| 1 | 放行生成脚本已经填好，和签字记录一起在 241 的 `s03/sign/` [C24][C25] | 无 | 字节不同 | 生成脚本自己拒绝，访问没用掉 [C26] | 12:08 摘要仍相符 [C24][C25] |
| 2 | PC：`shared_log.py start` 先写本机记录并落盘，再往总日志追加开始行；`readback` 读回 [C27] | 总日志多一行，以后要配一行结束行 | 日志末行无换行；已有没闭合或已用的行；记录文件建不成 | 退出 3：日志没动。退出 4：日志可能动过，只许用 `readback` 看 [C28][C29][C30] | 自造日志上走过 [C16]；**真日志的格式没有试过**，读不通时在写之前就退出 [C28] |
| 3 | 241：填好的生成脚本写放行文件；`verify_release.py` 调冻结包自己的放行门 [C12] | 放行文件与它的摘要，都不覆盖 [C31] | 任一摘要不符；文件已在 | 不写或被拒，访问没用掉 | 正式那份没有运行过；演练那份只差字面量，接受与拒绝都走过 [C16][C32] |
| 4 | 241：`call_formal.sh` 外层。核参数、放行摘要、采证程序摘要、主机名，过门，建采证目录，开 tmux 会话 [C33] | 采证目录在运行目录之外；目录只给这一次内层用 | 门不过；会话已在 | 退出 3，没有启动。**没要过“没有启动”报告的话，同一条开始行可以再调用** [C34] | 正式那份没有运行过；演练那份差模式、配置、配置摘要、运行目录四行字面量 [C35]。拒绝、拒绝后再起都走过 [C34][C36] |
| 5 | tmux 里同一脚本的内层：独占领取目录，忽略挂断与终端按键，之后不再往终端写；加载环境脚本、核解释器、采卡与盘、再过一次门，紧接着启动标签进程 [C37][C38][C39] | 标签进程是这个外壳的子进程；标准输出与标准错误都进文件 | 环境脚本失败；门不过；见到“已关闭”标记 [C40] | 退出 3，没有启动；运行根未建 | 走过，同一份公共文件 [C14] |
| 6 | 外层最多等约 120 秒：拒绝文件、进程记录加第一条事件、或退出文件 [C41] | 无 | 三样都没有，而目录还没人领 | 外层把目录领走关死，迟到的内层进不去，退出 3；目录已被领走则退出 4，不再拉起 [C42][C43] | 正常起来、立刻退出、相撞三种都走过 [C14][C13] |
| 14 | 内层外壳：等到标签进程自己的退出状态，写退出文件；写运行目录清单、服务器侧日志副本、退出报告；再采一次卡；检查采证；写完成或残缺标记 [C44][C45][C46] | 采证齐全 | 采卡命令卡住 | 退出文件与退出报告都已先写下。残缺时可用 `again` 补采，进新的子目录，只认本次调用的运行目录 [C47] | 走过，采证检查通过 [C48]；给错目录被拒也走过 [C49] |
| 15 | PC：取回退出报告与放行文件，`shared_log.py end` 写结束行，`readback` 读回 [C50] | 开始行有了配对 | 报告属于别次运行；开始行找不到 | 退出 3：不写，报我 | 自造日志上走过，闭合时打开数是 1 [C51] |

## 3 等待、共用资源、重来规则

- **等待：** 外层约 120 秒 [C41]。标签进程从启动到开标签，演练里用了约两分半，照这个速度，外层回读会在开标签之前完成 [N01]。子进程每个请求 300 秒、启动 900 秒，照第 2 版 [C02]。
- **卡：** 门是 GPU0 空闲 8,192 MiB，外层、内层各判一次 [C52]。演练过门时空闲 22,785 MiB，运行中最低 17,379 MiB [C53][C54]。
- **盘与主存：** `/mnt/evo` 可用 123,323,011,072 字节，门是 70,000,000,000 [C53]。可用内存起跑前 99,250,908 kB，退出后 96,860,688 kB，门是 25,165,824 kB；运行中的峰值没有记 [C55][C56][N01]。
- **总日志：** 别的任务在此期间追加完整的行，不影响写成与否 [C57]。
- **重来规则：**
  - 停在第 0、1 步：什么都没有发生 [N01]。
  - 写了开始行以后，因为卡、盘、内存三个门之一被拒：先不要“没有启动”的报告，等量够了用同一条开始行再调用 [C34]。
  - 要一份“没有启动”的报告，就等于永久关掉那条开始行，报告不成立也一样 [C58]。
  - 退出 4：先看现状，不再拉起 [C43]。
  - 标签进程停在开标签之前：访问没用掉，但运行根已建，要新目录、新脚本、新批准 [C59]。进程在建运行根之前就退出，打开数记“未知”，由我带证据请负责人定 [C21]。
  - 访问记录写下之后：不重启、不重读，只报告 [C18]。
- **只用 `s06` 里的程序。** `s05` 的“没有启动”程序还在 241，它不写关闭标记 [N01]。

## 4 没有演练、也无法不用标签演练的

1. **评估集场景文件上的扫描。** 同一份清单、同一批文件、同一份读取代码在 12-06 三颗各跑完一次，见第 2 版第 5 节 [C02]。文件自那以后没有变，是用状态信息间接看的 [C23]。
2. **原生代码加载的两个包。** 改动时间都早于登记读取，整树摘要两次相同；登记读取当时没有留下这两棵树的摘要 [C22]。
3. **读完标签后的两项登记值核对。** 不同就停，没有结果，签字单第 3 节已写明 [C18]。

另外，掉电和磁盘写满没有演练 [N01]。

## 5 判定

签字单的三个起跑条件：（一）无标签预检 b 已通过，我在批准 CL1158 里收下 [C60]；（二）起跑脚本我读过，按摘要批准写在同目录；（三）显存由起跑脚本当场判 [C52]。签字人要求的三条到此齐备，第三条在起跑那一刻成立才算 [C18][N01]。

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1174_LAUNCHER_R4.md | 1300d27d678524c1212327cd934d06e6b74193aa4b163f9b79084cb6b9feb97e
C02 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\WALK_CL1158_MULTIOBJ_WOMD_r2.md | 5bd4ad4e08af23ba80dc27e842dc6d639b41e9ef1145dfbda914cecd39926ffe
C03 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 60711482a0bf1425452b24aecbd4159a756d823b0278e89eb07cd4159e51107a
C04 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
C05 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\DIFF_r3_r4.txt | 90680d4218f772aed4cbc51b5d7e77690cc763ea79814b72c0643585e124b0ab
C06 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\call_formal.sh | 36e874b9afbff46b9729214322039c9155c98e47c814ca88547cee676dd0c7f5
C07 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 0195ca616b9da3e34558607853cc4388517454e2b1afb575b8d77d9896ab6e9d
C08 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | c83294c81a6bdb31a3add2db8631dbba0debd04fec1c389e893b9d9cdc14b0bb
C09 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 4eea7f0e06251081d6eca41b401a65f591b6de9a790964b24f5a59d3bea39833
C10 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\make_release_filled_85f3acd5.py | eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721
C11 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\fill_ruling_sha.py | 184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7
C12 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\verify_release.py | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef
C13 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | d841511377aa009511b6446402c3afafd53eb570ca73a1fe900c0d29dc68a8c5
C14 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | c19e021f0e9b91c64bccfbe1efbf6ba7852050bb3178d7779b757abbb7f421bd
C15 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | e291be12d72c635d913d0d4c4a13270f10c35ba7ea3971b602439de0742fc9ba
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\CHECK_S06.txt | 24 | contains "CHECK_S06 23 items, 0 different PASS"
C17 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1174_R4.md | f5afd7cd56921d06dc5449b80ca7d5d48e7aec8487d34df9b98573d8e76ef228
C18 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SIGN_SHEET_CL1142_MULTIOBJ_WOMD_LABEL_ACCESS_r2.md | c7e0992a14a834eded43c66a9cede05f24db8d72a97011de6ac5513f116f87d5
C19 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\REVIEW_CL1158_MULTIOBJ_WOMD_WALK_R2.md | 7c93f44191057efad6d2cb61114baafdc59ba6c225a22446410e794accfe15ee
C20 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\REVIEW_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md | 5a66790b085f62fd1d9b89cad491fd56e3a8315e4f364cf8f4c7ece764cbb494
C21 | sha | T5\cl1174_ruling_multiobj_womd_launcher_r3_codex_review_disposition\RULING_CL1174_MULTIOBJ_WOMD_R3_REVIEW_DISPOSITION.md | be8b182b165535abe4bd762323b5a26dd5ec121357cad35e0a6ae42d0877bad4
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 36 | contains "A PASS"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 61 | contains "B PASS"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 76 | contains "eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 77 | contains "85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\make_release.py | 45 | contains "if sha(ruling) != RULING_SHA256:"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 8 | contains "It is written and synced with the line and its digest BEFORE the log is touched"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 51 | contains "the last line of the log has no line end"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 107 | contains "the log was not touched"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 9 | contains "4 the log was touched and the result is not as it must be"
C31 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\make_release.py | 51 | contains "if os.path.lexists(OUT) or os.path.lexists(OUT + '.sha256'):"
C32 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | 3 | contains "release file exists"
C33 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 125 | contains "tmux new-session -d -s"
C34 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | 9 | contains "the same call again, with the new start line"
C35 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\call_formal.sh | 3 | contains "differ in the four lines between the marks and nowhere else"
C36 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | 8 | contains "refused at the card gate"
C37 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 98 | contains "trap '' HUP INT QUIT TSTP"
C38 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\call_formal.sh | 18 | contains "wmo_gate"
C39 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\call_formal.sh | 19 | contains "ionice -c2 -n7 nice -n 19 python -B wmo_label.py --mode"
C40 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 60 | contains "this start line is closed"
C41 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 126 | contains "for i in $(seq 1 60); do"
C42 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 133 | contains "it is closed now and no later start can use it"
C43 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 138 | contains "NOT CONFIRMED: do not start again, look first"
C44 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 157 | contains "ended=$(date -Iseconds)"
C45 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 158 | contains "before the card is read: that reading can hang"
C46 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 164 | contains "EVIDENCE_INCOMPLETE"
C47 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 224 | contains "before anything of RUN_DIR is read"
C48 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | 37 | contains "EVIDENCE COMPLETE"
C49 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 68 | contains "NOT READ: the run folder given"
C50 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 5 | contains "POST_EXIT.json RELEASE.json"
C51 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\LOG_THIRD.txt | 5 | contains "L2 closed from the report"
C52 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 53 | contains "the gate is $MIN_FREE_MIB MiB"
C53 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | 10 | contains "gpu0_free_mib=22785 gate=8192 evo_bytes=123323011072"
C54 | output | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\ev\DURING.txt | regex ^gpu0 free_mib=17379 used_mib=14772$ | exactly 2
C55 | output | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\ev\BEFORE.txt | regex ^ram_available_kb 99250908$ | exactly 1
C56 | output | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\ev\AFTER.txt | regex ^ram_available_kb 96860688$ | exactly 1
C57 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 132 | contains "seen['own line in the log'] != 1"
C58 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 6 | contains "closes the start line for good"
C59 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 349 | contains "run root exists: a second start is not possible"
C60 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\APPROVAL_CL1158_MULTIOBJ_WOMD_LAUNCHER_BY_SHA.md | 518f1d1a9c1fe352b36f703d0b5f4efb7d235e1e17042e9b187aba1140e9c980
N01 | nocode | 统筹的判定、阅读范围、未核事项与对代码行为的归纳；代码行为的依据在同行或上文的 C 标签里
```
