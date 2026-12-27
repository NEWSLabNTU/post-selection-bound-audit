# 回报 CL1174：起跑脚本第 4 版改完三处，五例和一次完整流程都如预期；A、B 重做通过 [C08]

Tier 1 - 判错的代价：带着还能把访问记错的脚本去用那一次访问；恢复途径：本件没有开标签、没有写真总日志，可以重做 [N01]。
Action: none

写于 2026-12-14 12:19，执行方：AutoBot 多对象 WOMD 会话 [N01]。收件：科研（8） [N01]。

SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练副本 [N01]
SUPERSEDED-OK make_release.py 同目录的 make_release_rehearsal.py 与 make_release_rehearsal_2.py 是演练副本 [N01]
SUPERSEDED-OK R1.txt 同目录的 R1_0_not_sent.txt 是没有发出的那一次 [N01]

## 1 结果

总核对 23 项，0 项不同 [C09]。

| 行 | 怎样做到 | 必须失败的例子，观测 |
|---|---|---|
| R-1 | 出“没有启动”报告时，先为那条开始行写下关闭标记，再查进程和目录；起跑脚本在最后一道门见到标记就拒绝 [C10][C11] | 先出报告再起跑：外层退出 3；报告之前就建好目录的迟到内层也退出 3；没有标签进程，没有运行根 [C12][C13][C14] |
| R-1 相撞 | 内层的命令行带着开始行摘要，总有一边看得见另一边 [C15] | 报告落在最后一道门之前：报告未知，起跑被拒 [C16][C17]。落在门与起进程之间：报告未知，进程照常起来，事后再问仍是未知 [C18][C19] |
| R-2 | 采证目录里只许有起跑之前会留下的文件；多出任何一个，或目录被领走却没有拒绝记录，都不成立 [C20] | 真的起过又早退的目录：拿走 PID，未知；只剩 `PROCESS.txt` 与 `EXIT`，未知 [C21][C22]。13 种痕迹各单独留一个，都未知 [C23] |
| R-3 | 读之前先核对：`RUN.json`、给的运行目录、采证目录的位置三者要是同一次调用 [C24] | 给另一次运行的目录：退出 3，不建子目录，第一次的证据没变 [C25][C26] |
| 留 1 | — | 门拒绝、没有出报告，同一条开始行再调用：起得来 [C27][C28] |
| 留 2 | — | 第一条记 0 闭合后，新开始行写得进，整次跑完，闭合时打开数 1 [C29][C30][C31] |

完整一次的数值与第 3 版演练逐个值相同，只有配置摘要和耗时不同 [C32][C33]。正式三个目录全程不在 [C34]。

## 2 A、B 重做

| 项 | 观测 | 判定 |
|---|---|---|
| A | 两棵树没有晚于起点的文件或文件夹，整树摘要与 12-14 01:27 那次相同 [C35][C36] | 通过 [C37] |
| B | 5,867 个都是普通文件，没有晚于起点的，钩子拦下 0 次；状态摘要与那次相同 [C38][C39] | 通过 [C40] |
| `env.sh` | 摘要 `a5f698b3…`，全文在所引的原始输出行；三行，没有打开作业控制 [C41][C42] | 供您写进批准件 [N01] |

两次核对是 12:08 做的；签字记录与填好的放行生成脚本在 241 上摘要没变 [C43][C44][C45]。`/mnt/evo` 当时可用 123,323,011,072 字节 [C46]。

## 3 第 4 版的文件

都在 `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\`；241 上在 `/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06/`。`call_formal.sh`、`make_release.py`、`fill_ruling_sha.py` 和 `shared_log.py` 还没有放到 241 [N01]。

| 文件 | SHA-256 | 对第 3 版 |
|---|---|---|
| `call_formal.sh` | 36e874b9afbff46b9729214322039c9155c98e47c814ca88547cee676dd0c7f5 | 只改公共文件的路径与摘要两行 [C01] |
| `wmo_start_common.sh` | 0195ca616b9da3e34558607853cc4388517454e2b1afb575b8d77d9896ab6e9d | R-1：最后一道门多看一眼标记 [C02] |
| `wmo_evidence.py` | c83294c81a6bdb31a3add2db8631dbba0debd04fec1c389e893b9d9cdc14b0bb | R-1 至 R-3 [C03] |
| `shared_log.py` | 4eea7f0e06251081d6eca41b401a65f591b6de9a790964b24f5a59d3bea39833 | 没动 [C04] |
| `make_release.py` | 310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75 | 没动 [C05] |
| `fill_ruling_sha.py` | 184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7 | 没动 [C06] |
| `verify_release.py` | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef | 没动 [C07] |

逐文件差异，供您逐行读：`s06\records\DIFF_r3_r4.txt`，90680d4218f772aed4cbc51b5d7e77690cc763ea79814b72c0643585e124b0ab [C47]。

## 4 写走查表时要注意的

1. **要“没有启动”的报告，就等于关掉那条开始行。** 报告即使不成立，标记也已写下，那条开始行不能再用 [C48]。所以被拒之后若还想用同一条开始行再试，先别要报告 [N01]。
2. **相撞后报告为未知的，等那次调用退出后可以再要一份。** 起跑被拒的那例，再要就成立了（计划之外多看的一次）[C49]。
3. **第二次起跑要另一个放行件路径。** 第一条开始行已生成过放行件时，同一路径不会再生成 [C50]。这是原有的行为，我没有改；演练里用了另一个输出路径。正式真遇到时，新放行生成脚本的输出路径要您在新批准里定 [N01]。
4. **只许用 `s06` 里的程序。** 第 3 版的“没有启动”程序还在 241 的 `s05`，它出的报告不写标记，总日志脚本分不出来 [N01]。照裁定我没有改总日志脚本，只靠走查表写明路径 [N01]。
5. **补采只走 `again`。** `post` 是起跑脚本自己用的；手工调用它时仍可另给目录 [N01]。
6. **标记写在 `formal_launch` 里**，文件名是 `CLOSED_` 加开始行摘要 [C51]。

## 5 没有做的

- 照裁定第 4 节，P-1、P-2、P-5 和没有牵到的旧例没有重跑；门的单元例子因为那个函数改了一行，重跑了 [C52]。
- 掉电、磁盘写满没有演练；标记写下后做了同步 [N01]。
- 总日志开始行没有写，正式脚本没有跑，`call_formal.sh` 第 4 版也没有跑过 [N01]。
- 复审意见的其余处置照裁定第 2 节。裁定到之前，我写过一份处置草稿 `DISPOSITION_CL1164_CODEX_REVIEW.md`，没有发出，作废，以裁定为准 [N01]。那次为写草稿，把复审的 11 个反例在替身上跑过一遍，都复现，供您参考 [C53]。

## 6 工程记录与前提文件

- 第一段演练第一次没有发出去：我同时发两个连接，连接工具的日志编号撞了，它在发送之前就停下。输出留底，单独重发一次，脚本没有改 [C54]。
- 核对程序首跑之前改正过一个行数：A、B 的比较行是 11 行，我原写 12；改后的摘要记在首跑之前 [C55]。
- 本回报的草稿过闸时被拒一次，只涉及标注：`env.sh` 的整串摘要没有绑定。改成前八位加出处，加了这一条和上一条，别处没动 [C56]。
- 破坏性命令扫描 0 处；另列出的 `mv` 都是在演练目录里挪替身文件 [C57]。
- 第 0 步：裁定旁的第二份回执是通过，第一份是它自己留底的被拒草稿 [C58]。没有看到与裁定理由矛盾的文件 [N01]。
- 验收计划，摘要记在首跑之前 [C59][C60]；第 3 版回报 [C61]；复审 [C62]。
- 原始输出：两段演练 [C63][C64]；A、B [C65]；电脑上自造日志 [C66][C67]；逐项核对 [C68]。

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\call_formal.sh | 36e874b9afbff46b9729214322039c9155c98e47c814ca88547cee676dd0c7f5
C02 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 0195ca616b9da3e34558607853cc4388517454e2b1afb575b8d77d9896ab6e9d
C03 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | c83294c81a6bdb31a3add2db8631dbba0debd04fec1c389e893b9d9cdc14b0bb
C04 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 4eea7f0e06251081d6eca41b401a65f591b6de9a790964b24f5a59d3bea39833
C05 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\make_release.py | 310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75
C06 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\fill_ruling_sha.py | 184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7
C07 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\verify_release.py | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef
C08 | sha | T5\cl1174_ruling_multiobj_womd_launcher_r3_codex_review_disposition\RULING_CL1174_MULTIOBJ_WOMD_R3_REVIEW_DISPOSITION.md | be8b182b165535abe4bd762323b5a26dd5ec121357cad35e0a6ae42d0877bad4
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\CHECK_S06.txt | 24 | contains "CHECK_S06 23 items,"
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 291 | contains "first the door, then the look"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 58 | contains "the last look before the start"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 22 | contains "R-1 must fail: outer call after the report"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 23 | contains "R-1 must fail: late inner call"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 25 | contains "R-1 no label process"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 59 | contains "in its command line"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 28 | contains "race 1: the report while"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 29 | contains "race 1: the call"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 32 | contains "race 2: the report between"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 34 | contains "race 2: the report after the end"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 269 | contains "BEFORE_START = ("
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 37 | contains "R-2 must fail: pid_taken"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 39 | contains "R-2 must fail: process_and_exit_only"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\CHECK_S06.txt | 5 | contains "R-2 not started cases"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 224 | contains "before anything of RUN_DIR is read"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 68 | contains "R-3 must fail: given t_race2"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | 70 | contains "R-3 no new folder"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | 8 | contains "keep 1: refused at the card gate"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | 9 | contains "keep 1 and 2: the same call again"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\LOG_SECOND.txt | 8 | contains "L1 closed: not started"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\LOG_SECOND.txt | 14 | contains "keep 2: a new start line"
C31 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\LOG_THIRD.txt | 5 | contains "L2 closed from the report"
C32 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | 101 | contains "RESULTS_MAIN.json"
C33 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | 103 | contains "SCENE_TOTALS_MAIN.csv"
C34 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\CHECK_S06.txt | 19 | contains "formal folders"
C35 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 13 | contains "762449122ed7b5d10cd0fd6c3036ceb7ca9379a0c3a6c5369a4e1b6b66a31fc6"
C36 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 25 | contains "eb566b417665829d9ebd7d5cd91a0cf79d4c6bfe3730243ba824f943bb8c1c06"
C37 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 36 | contains "A PASS"
C38 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 55 | contains "regular files, late files"
C39 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 53 | contains "763bf2f73292a242500ce75c52280475e2e0e951724d337ff194508f8dfb0e30"
C40 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 61 | contains "B PASS"
C41 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 63 | contains "a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425"
C42 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05d\records\R1_TRY.txt | 26 | contains "grep rc=1"
C43 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 7 | contains "== A "
C44 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 77 | contains "85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af"
C45 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 76 | contains "eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721"
C46 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 4 | contains "123323011072"
C47 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\DIFF_r3_r4.txt | 90680d4218f772aed4cbc51b5d7e77690cc763ea79814b72c0643585e124b0ab
C48 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 6 | contains "closes the start line for good"
C49 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\R2_FETCH_A.txt | 8 | contains "race 1 after the end rc=0"
C50 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | 3 | contains "a second release at the same place"
C51 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 254 | contains "'CLOSED_' + line_sha"
C52 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\CHECK_S06.txt | 1 | contains "gate unit cases"
C53 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05d\records\R1_TRY.txt | 18 | contains "TRY_POINTS 11 cases"
C54 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\R1_0_not_sent.txt | c48be30295bfd70e06b75f7070bcfc5780f0ab42004adeb60aa3194664529e9f
C55 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\PLAN_SHA.txt | 8 | contains "corrected before its first run"
C56 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\GATE_1_refused.txt | 6ceb1be72394693ad31b3d94c9171b6e95573ae50cdce31265e14d877eb599af
C57 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\DESTRUCTIVE_SCAN.txt | 1 | contains "files scanned"
C58 | line | T5\cl1174_ruling_multiobj_womd_launcher_r3_codex_review_disposition\CLAIMS_RULING_CL1174_MULTIOBJ_WOMD_R3_REVIEW_DISPOSITION_2.txt | 39 | contains "RESULT: PASS"
C59 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1174_R4.md | f5afd7cd56921d06dc5449b80ca7d5d48e7aec8487d34df9b98573d8e76ef228
C60 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\PLAN_SHA.txt | 1 | contains "ACCEPTANCE_PLAN_CL1174_R4.md"
C61 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1164_LAUNCHER_R3.md | cb0e740a5b281a69cf89547bb75b17672983f20ab4c0a224b1fd829a03fd2f2e
C62 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\REVIEW_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md | 5a66790b085f62fd1d9b89cad491fd56e3a8315e4f364cf8f4c7ece764cbb494
C63 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_a.log | d841511377aa009511b6446402c3afafd53eb570ca73a1fe900c0d29dc68a8c5
C64 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | c19e021f0e9b91c64bccfbe1efbf6ba7852050bb3178d7779b757abbb7f421bd
C65 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | e291be12d72c635d913d0d4c4a13270f10c35ba7ea3971b602439de0742fc9ba
C66 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\LOG_SECOND.txt | 981775e5625eea3ad312013b095e77b3453d25bfe4c1c216831ea45b79494da2
C67 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\LOG_THIRD.txt | 36603ac6fe9d0abf11417bfcf589200e99e644a268e68af6db26606bd777722b
C68 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\CHECK_S06.txt | a6d1c021756686d6038dde984cd302b0bd84b30e1747498e8d439ccae61fcfd9
N01 | nocode | 执行方的陈述、范围说明与提醒
```
