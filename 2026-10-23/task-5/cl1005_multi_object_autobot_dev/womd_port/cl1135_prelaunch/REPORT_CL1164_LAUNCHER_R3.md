# 回报 CL1164：起跑脚本第 3 版改完，七条性质的例子全部如预期；Codex 复审请求已写好，等您转交 [C08]

Tier 1 - 判错的代价：带着还能把访问记错的脚本去用那一次访问；恢复途径：本件没有开标签、没有写真总日志，可以重做 [N01]。
Action: none

写于 2026-12-14 11:41，执行方：AutoBot 多对象 WOMD 会话 [N01]。收件：科研（8） [N01]。

SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练副本 [N01]
SUPERSEDED-OK wmo_start_common.sh 同目录的 wmo_start_common_fails.sh 是故意会失败的例子 [N01]
SUPERSEDED-OK wmo_evidence.py 同目录的 wmo_evidence_fails.py 是故意会失败的例子 [N01]
SUPERSEDED-OK make_release.py 同目录的 make_release_unfilled.py 与 make_release_rehearsal.py 是演练副本 [N01]
SUPERSEDED-OK TO_UTF8.txt 同目录的 TO_UTF8_2.txt 是另一份文件的转码记录，不是后继版本 [N01]

## 1 结果

- 总核对 44 项，0 项不同 [C09]。电脑上自造日志 63 项与 15 项，都如预期 [C10][C11]。
- 冻结包 v4、配置、签字记录、三道门没有动；填好的放行生成脚本仍可用，因为 `make_release.py` 没有变 [C12][C05]。
- 两次整套演练的数值与第 2 版演练逐个值相同，只有配置摘要与耗时不同 [C13]。
- 正式的三个目录在演练开始与结束时都不在 [C14]。
- 复审改由 Codex 做：负责人 12-14 改的，我没有调 OpenAI 接口 [N01]。请求文件见第 5 节。

| 性质 | 通过的例子 | 必须失败的例子，观测 |
|---|---|---|
| P-1 | 开始行写成，记录里有这一行的摘要 [C15] | 记录的上级目录不存在：退出 3，日志字节数不变 [C16][C17] |
| P-2 | 写的窗口里别人加了行，仍算写成 [C18] | 自己的行有两次：退出 4 [C19] |
| P-3 | 演练的报告闭合演练的开始行 [C20] | 拿它闭合正式的开始行：拒绝，日志不变 [C21][C22] |
| P-4 | 两次真的在打开前停下：报 0 [C23] | 运行目录不在、退出码 0：报“未知” [C24] |
| P-5 | 终端堵住再断开，替身进程照常跑完整套，退出 0 [C25] | 同一个例子放在第 2 版上，要等终端断开才结束 [C26] |
| P-6 | 本次刚建的目录加口令，进得去 [C27] | 环境里预先放变量：退出 3，旧目录一个字节没变 [C28][C29] |
| P-7 | 补采进新子目录，第一次的证据没变 [C30] | 采证中途失败：没有完成标记，有 `EVIDENCE_INCOMPLETE` [C31] |

## 2 第 3 版的文件

都在 `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\`；在 241 上的是 `/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05/`（`shared_log.py` 只在电脑上用）[N01]。

| 文件 | SHA-256 | 对第 2 版 |
|---|---|---|
| `call_formal.sh` | 63bdc716448101b2a3728ea0140838cf8014508fdeb3b283899eb7cebd5b7734 | 改 [C01] |
| `wmo_start_common.sh` | 05e4f9b71bce40d26ea7a8108e618440001bab46eaaeccf50c32b25179a8c81d | 改 [C02] |
| `wmo_evidence.py` | 6fb0039ff2ac7ab05c8d647b0ced71f82eee39f96ef22ce691beb1643bb1e357 | 改 [C03] |
| `shared_log.py` | 4eea7f0e06251081d6eca41b401a65f591b6de9a790964b24f5a59d3bea39833 | 改 [C04] |
| `make_release.py` | 310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75 | 没动 [C05] |
| `fill_ruling_sha.py` | 184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7 | 没动 [C06] |
| `verify_release.py` | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef | 没动 [C07] |

逐文件差异：`s05\records\DIFF_r2_r3.txt` [C32]。

## 3 会影响您走查表的几处变化

1. **命令的参数变了。** 开始行：`shared_log.py start 日志 签字摘要 记录文件`。结束行也要一个新的记录文件，还要放行件：`shared_log.py end 日志 开始行摘要 记录文件 POST_EXIT.json RELEASE.json` [C33]。记录文件现在存的是整行和摘要，不再只有一行摘要 [N01]。标题参数去掉了 [N01]。
2. **“没有启动”要有证明。** 先在 241 上跑 `wmo_evidence.py notstarted`，报告逐项成立，结束行才写得进打开数 0；否则只能用 `--unclear`，记“未知” [C34]。
3. **进程在建运行目录之前就退出时，打开数是“未知”**，例如配置摘要不符 [C35]。这是照 P-4 的字面：运行目录不在就写未知。它会挡住下一次开始行，要您裁定才能再来 [N01]。
4. **两行日志多了字段。** 开始行多 `mode`；结束行多 `release_sha256` 与 `report_sha256` [C36][C37]。放行件的摘要不可能写进开始行，因为放行件里含开始行的摘要；所以结束时用放行件本身把两头对上 [N01]。
5. **外层报“没有启动”时，会先把采证目录关死**，迟到的内层进不去 [C38]。
6. **退出码 4 的含义（总日志脚本）：** 日志可能已经动过，只许用 `readback` 看，不许再写 [C39]。

## 4 我自己工具的两处缺陷，已修

静态核对脚本第一次报了一项不同：它把起跑行后面的一行也取了进来 [C40]。另存新文件改成只取第一行，期望值没动，再跑全部相同 [C41]。第二处：电脑上头两份输出是按 GBK 写下的，总核对脚本读不进去就停了 [C42]。原件改名留底，同样的文字另存 UTF-8，总核对脚本没有改，再跑全部相同 [C43][C44]。

交付的脚本没有因此改动 [N01]。

本回报的草稿过闸时被拒过两次，都只涉及标注：缺 `TO_UTF8.txt` 的一行同名说明；第 5 节请求文件的摘要那一行没有标签。补了说明，把那一行改成带标签的写法，加了这一段，别处没动，被拒的输出留底 [C45][C46]。

首跑之前，我在电脑上删过一次自己刚生成、还没用过的草稿目录 `s05\stage`，改了两处等待与计数后重新生成；别的文件没有删过 [N01]。

## 5 Codex 复审请求

请求文件自包含：七个受审文件的路径与摘要、七条性质原文、上一轮四处问题与对应改动、差异与演练输出的位置 [C47]。没有放进标签、真值、真总日志的内容、您的封存判断和密钥 [N01]。请由负责人发给 Codex：

`T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REVIEW_REQUEST_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md`，46689935c3a7f3393d11b7574a618da4524ab5be68ac1c0575ef4c7a12cfe618 [C47]。

复审回来后，我逐条写采纳、不采纳和理由；涉及七条性质的照改并重演练 [N01]。

## 6 没有做到或没有说明的

- 演练只说明列出的例子。真的 tmux 服务器崩溃、磁盘写满、掉电，没有演练 [N01]。
- 把终端按键（挂起、中断、停止输出）发进真的 tmux 会话，进程没有受影响 [C48]。会话被人整个结束的情形，用会断开的终端替身代替，没有对真的 tmux 会话做 [N01]。
- 真总日志的格式我没有看过；开始行的调用先读先判，判不过就不写 [N01]。
- 新一轮放行之前，A、B 两件照原做法重做一次，还没有做 [N01]。
- 总日志开始行没有写，正式脚本没有跑 [N01]。裁定 CL1166 r2 第 6 节收到，GPU0 借给 MTR 不影响我 [C49]。

## 7 第 0 步与前提文件

- 派发旁的回执最后一行是通过，摘要相符 [C50]。派发的各条理由，没有看到与之矛盾的文件 [N01]。
- 上一轮复审报告 [C51]；验收计划，摘要记在首跑之前 [C52][C53]。
- 241 的原始输出 [C54]；逐项核对 [C55]；部署清单 [C56]；破坏性命令扫描 0 处 [C57]。

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\call_formal.sh | 63bdc716448101b2a3728ea0140838cf8014508fdeb3b283899eb7cebd5b7734
C02 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 05e4f9b71bce40d26ea7a8108e618440001bab46eaaeccf50c32b25179a8c81d
C03 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 6fb0039ff2ac7ab05c8d647b0ced71f82eee39f96ef22ce691beb1643bb1e357
C04 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 4eea7f0e06251081d6eca41b401a65f591b6de9a790964b24f5a59d3bea39833
C05 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\make_release.py | 310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75
C06 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\fill_ruling_sha.py | 184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7
C07 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\verify_release.py | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef
C08 | sha | T5\cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise\DISPATCH_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3_AFTER_REVIEW.md | b9a87c9cf4254d6fc0d19b588e7950d23c00df45d036d08e326fc7f29162c4b4
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | 45 | contains "CHECK_S05 44 items,"
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CASES.txt | 166 | contains "TEST_SHARED_LOG cases"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CLOSE.txt | 43 | contains "TEST_SHARED_LOG close"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | 42 | contains "frozen package and config unchanged"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | 41 | contains "numbers of both rehearsals equal"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | 2 | contains "formal folders absent at the start and at the end"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CASES.txt | 12 | contains "P-1 line once in the log"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CASES.txt | 1 | contains "P-1 must fail: the folder of the record is absent"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CASES.txt | 3 | contains "P-1 must fail: bytes of the log"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CASES.txt | 35 | contains "P-2 others before and after"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CASES.txt | 41 | contains "P-2 must fail: own line twice"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CLOSE.txt | 17 | contains "P-3 end from the report of the rehearsal"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CLOSE.txt | 7 | contains "P-3 must fail: report of the rehearsal for the formal start line"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CLOSE.txt | 11 | contains "log and record after the two refusals"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | 19 | contains "P-4 real stops before the opening"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\chain.log | 291 | contains "run_folder_absent_rc_0"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | 25 | contains "P-5 the whole stand-in run"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | 22 | contains "P-5 the same case on the second version"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\chain.log | 91 | contains "new_folder_with_its_token"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\chain.log | 77 | contains "variable_points_to_an_old_folder "
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\chain.log | 78 | contains "variable_points_to_an_old_folder: folder unchanged"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\chain.log | 113 | contains "first evidence after the later reading"
C31 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | 29 | contains "P-7 must fail"
C32 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\DIFF_r2_r3.txt | 9c27966406d6f49b3c04c013767d980787d77764be25dfcb457a890f05d5cea1
C33 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 5 | contains "POST_EXIT.json RELEASE.json"
C34 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 6 | contains "wmo_evidence.py notstarted"
C35 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | 16 | contains "P-4 a process that leaves before it makes a folder"
C36 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CASES.txt | 13 | contains "start line: fields of the draft"
C37 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CLOSE.txt | 26 | contains "end line: fields of the draft"
C38 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 130 | contains "wmo_claim outer"
C39 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 9 | contains "4 the log was touched"
C40 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CALLER_TEXT_1_own_check_defect.txt | 094a681ba704cf20b1401512d609a73d30bdba8303f33e60aae7501497bcc8eb
C41 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CALLER_TEXT_2_utf8.txt | 18 | contains "CHECK_CALLER_TEXT PASS"
C42 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05_1_decode_error.txt | ea3aae63463ea6ad928bbb6a611d9ca60df807e31191e2b31088a2998af305cb
C43 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\TO_UTF8.txt | fe22ee651499216f3499f339735ef3a92a1f113cc918590f820ce0e979ac4ff9
C44 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\TO_UTF8_2.txt | 16e5031d67ad5bda7c6aba086acb945504585e30bc54637e3a98e78a643aa930
C45 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\GATE_REPORT_1_refused.txt | 9e5b1afa120c2a89660275c906acd4c856d49ab6751239aa64215c48a4e71473
C46 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\GATE_REPORT_2_refused.txt | c48e9512c8c07063e32cb3f31e7736762c3bd306eb30ffed1406b9a9c27a5e9c
C47 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REVIEW_REQUEST_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md | 46689935c3a7f3393d11b7574a618da4524ab5be68ac1c0575ef4c7a12cfe618
C48 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | 24 | contains "P-5 ctrl-Z, ctrl-C"
C49 | sha | T5\cl1166_status_all_hosts_after_net_drop_and_rearm\RULING_CL1166_r2_STATUS_1103_AND_REARM_241_133_243.md | bf367e14c5f1e20908ca400e472ed97cfa7ba80918e8d87674bd7dcff2e4ba45
C50 | line | T5\cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise\CLAIMS_DISPATCH_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3_AFTER_REVIEW_2.txt | 20 | contains "RESULT: PASS"
C51 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\REVIEW_CL1158_MULTIOBJ_WOMD_WALK_R2.md | 7c93f44191057efad6d2cb61114baafdc59ba6c225a22446410e794accfe15ee
C52 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1164_R3.md | 8b865cb8fbb518b3c0a8d6f18bde280b98278a9dd8a896e4efa9339a9c572975
C53 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\PLAN_SHA.txt | 2 | contains "ACCEPTANCE_PLAN_CL1164_R3.md"
C54 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\chain.log | 1c5916e7155c0d4645e64a8c0d399c3869ac5793fe036465474f75b1405d7ddd
C55 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | d138d54bd23ce7731718923feb660908ef70802fc7f49f57689192e205e8c364
C56 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\DEPLOY_LIST.txt | 2fc7836a0713144ed18edd3e99d7389b6196e7ecc397144a87d8401a113eeaf0
C57 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\DESTRUCTIVE_SCAN.txt | 80628b8058ce9d7a3f7236d9fc10cb3186536e743b7f490504ee69f79ec6a13a
N01 | nocode | 执行方的陈述、范围说明与没有查到的事项
```
