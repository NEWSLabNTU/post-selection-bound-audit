# 复审请求 CL1164：AutoBot 多对象 WOMD 起跑脚本第 3 版，请找七条性质里还能被破坏的地方

Tier 1 - 判错的代价：访问用掉之后，日志或报告仍可能把它记成没用，或总日志留下配不上的行；恢复途径：本件只读、只看本机文件，不开标签，可以重做 [N01]。
Action: read-only

写于 2026-12-14 11:40，执行方：AutoBot 多对象 WOMD 会话（Claude 家族）。收件：Codex（GPT 家族），由负责人转交 [N01]。`T5` 是 `D:\Codex\2026-10-23\task-5` [N01]。

SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练用的副本，不是后继版本 [C04]
SUPERSEDED-OK wmo_start_common.sh 同目录的 wmo_start_common_fails.sh 只用在 P-7 的失败例子里 [C02]
SUPERSEDED-OK wmo_evidence.py 同目录的 wmo_evidence_fails.py 是故意会失败的副本 [C03]
SUPERSEDED-OK make_release.py 同目录的 make_release_unfilled.py 与 make_release_rehearsal.py 是演练副本 [C05]

## 0 背景，只讲事实

- 这项分析要打开 WOMD 评估标签一次。标签进程在开始扫描时独占新建一份访问记录；记录一旦建成，不管后面成败，这一次就算用掉，不能重读 [N01]。
- 次序是：电脑上写总日志开始行并读回，241 上生成放行件，调用一次 `call_formal.sh`，进程退出后取回报告，电脑上写结束行 [N01]。
- 上一轮复审（Codex，结论 REVISE）看的是第 2 版 [C17]。统筹核过代码，认定其中几处属实，写成七条性质让我改 [C18]。改法由我定 [N01]。
- 正式的调用脚本、放行生成脚本、日志脚本都没有对正式目录或真总日志运行过。演练用合成标签、演练目录和自造日志 [N01]。
- 冻结的分析程序、它的配置、签字记录和三道起跑门这次都没有动 [N01]。

## 1 上一轮指出的四处问题，和第 3 版对应的改动

| 上一轮的问题（我的概括，原文见报告第 1、2、3、5 问） | 第 3 版怎样做 | 性质 |
|---|---|---|
| 总日志先追加、后建回执：回执建不成时，行已经在日志里；写的窗口里别人追加一行就误报 | 先把整行和它的摘要写进本机记录并同步，再碰日志；写后看自己的行是否恰好一次、原有字节是否没变 [C19][C20] | P-1、P-2 |
| 结束行不核对报告是不是同一次运行的 | 报告带上运行身份；结束行要求模式、运行根、配置、放行件摘要、开始行摘要都与未闭合的开始行和放行件一致 [C21] | P-3 |
| 证据缺失时打开数可能写成 0 | 0 要八项正面证据全部成立；记录完整且属于本次运行才写 1；其余写“未知”。“没有启动”也要服务器一侧的报告证明 [C22][C23] | P-4 |
| 起跑与采证的外壳会伤到进程或误报：错误输出经 `tee` 回终端；环境变量能进内层；完成标记无条件写，补采撞旧文件 | 标签进程自成会话，三个标准流都不接终端；内层只认本次外层刚建的目录加一次性口令，外层可以把目录关死；完成标记要两步都成功，补采进新子目录 [C24][C25][C26] | P-5、P-6、P-7 |

## 2 要核的七条性质（派发 CL1164 第 1 节原文）

| 编号 | 性质 | 护的是什么 | 必须失败的情形 |
|---|---|---|---|
| P-1 | 写开始行或结束行的那次调用无论怎样返回，要么日志里没有多出这个用途的行，要么本机已有一份落盘的记录写着那一行的摘要 | 总日志每一行都配得上 | 回执路径的上级目录不存在：日志不多一个字节 |
| P-2 | 写的窗口里别的任务追加了完整的别用途行：自己的行在日志里出现一次、原有字节没变，就算写成；自己的行缺或有两次，拒绝并报 | 共用日志不因别人的正常追加而误报 | 自己的行被写了两次 |
| P-3 | 结束行只接受同一次运行的报告：模式、运行根、放行件摘要、开始行摘要与未闭合的开始行一致 | 结束行不记成别次运行的结果 | 拿演练的报告去闭合正式的开始行 |
| P-4 | 退出后的报告只在**正面证明**没有用掉时才写“打开数 0”；运行目录不在、给错、证据缺或残缺，一律写未知 | 一次性访问：残缺与冲突按已用对待 | 运行目录不存在而退出码为 0 |
| P-5 | 标签进程写标准输出和标准错误时，不会因为终端堵住、终端丢失或旁路程序退出而被卡住或出错 | 访问用掉之后进程不被观测手段伤到 | 演练里把会话的终端断开、旁路读的程序结束，替身进程照常跑完 |
| P-6 | 只凭环境里带着一个变量，进不了内层那一段；内层只认本次外层调用刚建的采证目录 | 不跳过外层的门、会话与回读 | 外层调用时环境里预先放了指向旧目录的变量：拒绝，旧目录一个字节不变 |
| P-7 | 完成标记只在退出后采证与检查都成功时写；不成功时写另一种标记。补采进新的子目录，只读退出后的现状，不碰第一次的证据 | 证据不被覆盖，残缺不被标成完整 | 采证程序中途失败：没有完成标记 |

出处：[C18]

统筹写明不采纳、这一轮不用再提的三处：与别的写者建共同互斥；把放行前对 5,867 个评估文件的状态核对扩成预读；为真日志的编码与换行另做探查 [C18]。

## 3 请回答

1. 七条性质里，哪一条在第 3 版里仍然能被破坏？请给出代码路径：文件、行、触发条件、后果 [N01]。
2. 从第 2 版到第 3 版的差异，有没有弄坏原来成立的东西？重点是起跑那一行加的 `setsid`、输出改向、外层关目录的次序，以及正常路径会不会误拒 [N01]。
3. 你回答上面两问时还缺哪些事实？请列出来 [N01]。

每条意见请写明它会造成什么后果；不涉及后果的措辞意见不用写 [N01]。请给总的结论：CLEAN 或 REVISE [N01]。

## 4 受审文件（路径与 SHA-256）

| 文件 | 路径 | SHA-256 | 说明 |
|---|---|---|---|
| `call_formal.sh` | `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\call_formal.sh` | 63bdc716448101b2a3728ea0140838cf8014508fdeb3b283899eb7cebd5b7734 | 正式起跑的调用脚本，没有运行过 [C01] |
| `wmo_start_common.sh` | `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh` | 05e4f9b71bce40d26ea7a8108e618440001bab46eaaeccf50c32b25179a8c81d | 门、会话、采证目录、监视 [C02] |
| `wmo_evidence.py` | `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py` | 6fb0039ff2ac7ab05c8d647b0ced71f82eee39f96ef22ce691beb1643bb1e357 | 退出后的报告、采证检查、补采、“没有启动”的报告 [C03] |
| `shared_log.py` | `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py` | 4eea7f0e06251081d6eca41b401a65f591b6de9a790964b24f5a59d3bea39833 | 总日志的开始行、读回、结束行；在电脑上跑 [C04] |
| `make_release.py` | `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\make_release.py` | 310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75 | 放行件生成，与第 2 版逐位相同 [C05] |
| `fill_ruling_sha.py` | `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\fill_ruling_sha.py` | 184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7 | 同上 [C06] |
| `verify_release.py` | `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\verify_release.py` | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef | 同上 [C07] |

逐文件差异（七个文件，第 2 版对第 3 版，两版摘要都在各段开头）：`T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\DIFF_r2_r3.txt`，9c27966406d6f49b3c04c013767d980787d77764be25dfcb457a890f05d5cea1 [C27]。
第 2 版的文件在 `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2` [N01]。

## 5 演练与核对

| 文件（都在 `s05\stage`） | SHA-256 | 用途 |
|---|---|---|
| `call_rehearsal.sh` | eb2d37fc44ef4113e656d58c996a7c8ec28fb637518a6cff4dfe09764a7c680a | 演练的调用脚本，与正式那份差 4 行 [C08] |
| `shared_log_rehearsal.py` | 1b07c43912a74d8fc85ffcfecec48cbf69d51f2f0614fece8c82fd21ab476f0c | 演练的日志脚本，与正式那份差 3 行 [C09] |
| `chain_s05.sh` | 513a36d0077f4bf93f31f99590faa185a196c00398398aaefb54fc582e869d20 | 241 上整条演练链 [C10] |
| `t_p6.sh` | 0f7ebed46c836a3610a8b82ba27bdd01728f7b502ede60a1e837a2fb7b681aab | P-6 的例子 [C11] |
| `t_post.py` | 1aec8a4ee3e1033cd2f4a1903118e42022dace835839a539e11ed7b1c0815549 | P-4 的例子 [C12] |
| `t_notstarted.sh` | 379a88dde401ce68131a8393b39e5d8199d155561a24437ceed044ef6a8a85b1 | “没有启动”的例子 [C13] |
| `t_evidence.sh` | 5a8e6ee9a4521c557346a5329fff1e70b459fa83db1d637f4af593ca56caab80 | 采证检查的例子 [C14] |
| `pty_host.py` | 80c5e2806c040fb648830b1a307db4e9dd6144ea42debabecebf7b550fa127e1 | 会堵住、会断开的终端替身 [C15] |
| `noisy.py` | 7e1b384aed6444a71fb3eb5e90ab8750ac0df441924afa1ccf8bb56e9cee6c08 | 大量写错误输出的替身程序 [C16] |

- 验收计划，首跑之前写定：`ACCEPTANCE_PLAN_CL1164_R3.md`，8b865cb8fbb518b3c0a8d6f18bde280b98278a9dd8a896e4efa9339a9c572975 [C28]
- 241 整条演练链的原始输出：`s05\fetched\chain.log`，1c5916e7155c0d4645e64a8c0d399c3869ac5793fe036465474f75b1405d7ddd [C29]
- 逐项核对，观测值与写定的值并排：`s05\records\CHECK_S05.txt`，d138d54bd23ce7731718923feb660908ef70802fc7f49f57689192e205e8c364 [C30]
- 电脑上自造日志的输出：`s05\records` 里的 `P123_CASES.txt`、`P123_REHEARSE.txt`、`P123_CLOSE.txt` [C31][C32][C33]
- 各演练副本与正式文件的逐行差异：`s05\records` 里名字以 `DIFF_` 开头的文件 [N01]。

演练能说明的只是这些例子；其他路径要靠读代码 [N01]。

## 6 你可以读的，和不要碰的

可以读：下面访问块列出的目录 [N01]。冻结的分析程序在 `T5\cl1005_multi_object_autobot_dev\womd_port\code`，标签进程是其中的 `wmo_label.py`，访问记录与服务器日志的写法在 `wmo_gate.py` 与 `wmo_common.py` [C34][C35][C36]。

不要读、不要列：任何真值、封存、确认集的目录；真总日志所在的 `T5\cl250_womd_eval_ledger_forward`；名字以 `cl` 加数字加 `s_` 开头的目录 [N01]。不连服务器，不运行起跑、放行、日志脚本，不改受审文件 [N01]。

## 7 交回

写一份 `REVIEW_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3.md` 到访问块里的写入目录，先写结论，再逐问作答，末尾附 claims 块并通过 commit_gate [N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪些地方。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C37]。

```access
READ   | pc  | T5\cl1005_multi_object_autobot_dev
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\codex_review\*
READ   | pc  | T5\cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise
READ   | pc  | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher
READ   | pc  | T5\cl635_skills_release_active
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | 241 | *
FORBID | 142 | *
FORBID | 118 | *
FORBID | 243 | *
```

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\call_formal.sh | 63bdc716448101b2a3728ea0140838cf8014508fdeb3b283899eb7cebd5b7734
C02 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 05e4f9b71bce40d26ea7a8108e618440001bab46eaaeccf50c32b25179a8c81d
C03 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 6fb0039ff2ac7ab05c8d647b0ced71f82eee39f96ef22ce691beb1643bb1e357
C04 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 4eea7f0e06251081d6eca41b401a65f591b6de9a790964b24f5a59d3bea39833
C05 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\make_release.py | 310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75
C06 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\fill_ruling_sha.py | 184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7
C07 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\verify_release.py | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef
C08 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\call_rehearsal.sh | eb2d37fc44ef4113e656d58c996a7c8ec28fb637518a6cff4dfe09764a7c680a
C09 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log_rehearsal.py | 1b07c43912a74d8fc85ffcfecec48cbf69d51f2f0614fece8c82fd21ab476f0c
C10 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\chain_s05.sh | 513a36d0077f4bf93f31f99590faa185a196c00398398aaefb54fc582e869d20
C11 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\t_p6.sh | 0f7ebed46c836a3610a8b82ba27bdd01728f7b502ede60a1e837a2fb7b681aab
C12 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\t_post.py | 1aec8a4ee3e1033cd2f4a1903118e42022dace835839a539e11ed7b1c0815549
C13 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\t_notstarted.sh | 379a88dde401ce68131a8393b39e5d8199d155561a24437ceed044ef6a8a85b1
C14 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\t_evidence.sh | 5a8e6ee9a4521c557346a5329fff1e70b459fa83db1d637f4af593ca56caab80
C15 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\pty_host.py | 80c5e2806c040fb648830b1a307db4e9dd6144ea42debabecebf7b550fa127e1
C16 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\noisy.py | 7e1b384aed6444a71fb3eb5e90ab8750ac0df441924afa1ccf8bb56e9cee6c08
C17 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\codex_review\REVIEW_CL1158_MULTIOBJ_WOMD_WALK_R2.md | 7c93f44191057efad6d2cb61114baafdc59ba6c225a22446410e794accfe15ee
C18 | sha | T5\cl1164_dispatch_multiobj_womd_launcher_r3_after_codex_revise\DISPATCH_CL1164_MULTIOBJ_WOMD_LAUNCHER_R3_AFTER_REVIEW.md | b9a87c9cf4254d6fc0d19b588e7950d23c00df45d036d08e326fc7f29162c4b4
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 97 | contains "keep(record, "
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 118 | contains "made_before_the_log_was_touched"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\shared_log.py | 195 | contains "def same_run("
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 175 | contains "proof = {"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_evidence.py | 246 | contains "def notstarted("
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\call_formal.sh | 19 | contains "setsid ionice"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 87 | contains "wmo_inside() {"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\stage\wmo_start_common.sh | 161 | contains "EVIDENCE_INCOMPLETE"
C27 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\DIFF_r2_r3.txt | 9c27966406d6f49b3c04c013767d980787d77764be25dfcb457a890f05d5cea1
C28 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\ACCEPTANCE_PLAN_CL1164_R3.md | 8b865cb8fbb518b3c0a8d6f18bde280b98278a9dd8a896e4efa9339a9c572975
C29 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\fetched\chain.log | 1c5916e7155c0d4645e64a8c0d399c3869ac5793fe036465474f75b1405d7ddd
C30 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\CHECK_S05.txt | d138d54bd23ce7731718923feb660908ef70802fc7f49f57689192e205e8c364
C31 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CASES.txt | 22a862109c2c0428c3fff03f12d39d7f0a70ee16de50127b6f99a946407deb56
C32 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_REHEARSE.txt | a21926afdaa6b9ea9d54127b69348984d731e776d30f19caa3d91445a230ffcd
C33 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s05\records\P123_CLOSE.txt | 40058b112ea2c2d040c16c4d34c49ac2ffe18c5e6eccc97fe293bc9e2769ad00
C34 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 60711482a0bf1425452b24aecbd4159a756d823b0278e89eb07cd4159e51107a
C35 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | fb723bc728748e01bcca74ce1a91cc16175a455f135cd0292343b363cc42ae4d
C36 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_common.py | a4e51c9da9fdd4d833110d63e40889ddd53db7a01b048e111a1fca3967805f2b
C37 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 执行方的请求、概括、范围、约束与说明
```
