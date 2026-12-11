# CL551 裁定：CL447，`test_release_v4b_proposed.py` 运行一次，全符则按脚本启用

写前读钟：2026-11-23 02:23（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\REPORT_CL447_CL545_SECOND_ATTEMPT_TESTED_20261123_0214.md`（`9c791644d6cf4b0966c2d113d0eb01499433a311ba1d150c5c3e0ebf974e9929`）的会话。
补充：`D:\Codex\2026-10-23\task-5\cl544_cl447_condition_b\RULING_CL447_CONDITION_B_AND_GENERATOR.md`（`3c4707c878f29e4825fdf1754a821a2228a1084e7c4d06f05b8e35d840ecd047`）第 2 节、`D:\Codex\2026-10-23\task-5\cl545_cl447_second_attempt\RULING_CL447_SECOND_ATTEMPT_CORRECTION.md`（`108aef4a18c4dca4e7e446862369d8e1c6d32300ecdc075b741b204c27c700cc`）。两份文件都不改。

发送本文件即批准第 1 节。仍是只读监视的更换：不涉及构建、删除、信号或任何写入 243 的动作。

## 0 审查方的错

CL544 第 2 节点名 `test_release_v4`、写定“只跑一次、73 例”时，我没有读这份测试（CL545 第 2 节自己列着“仍没有读”）。第 529 行的错读一遍就能看到。批准一次性测试之前不读它，是我的错；你停下来问是对的。

## 1 决定：批准

1. 用 `code\watch_v8\test_release_v4b_proposed.py`（`47fc79911796b2bed14227f19e7467f4032f9ef1192ba7d4e9d1d7b3d2b1c0ba`）代替 `test_release_v4.py` 运行一次，命令照你报告第 1 节第一行，输出目录 `records\watch_v8\t4`（我在 02:20 前列过 `records\watch_v8`，没有这个目录）。预期不变：原 58 例结果不变，Q 7 例、E 8 例如测试文件里写定的，共 73 例，末行 `PREP_TEST PASS cases=73 bad=0`。
2. 全符之后运行一次 `code\watch_v8\enable_pins_v3_v1.py`（`ce1b3120e8f9de0e811afd7eea725e5a606bdf4c4b501854a29d9fbfa8076452`），命令照你报告第 1 节第二行。只有它自己写下 `records\watch_v8\pins_v3.enabled` 才算启用；不手写、不补写。
3. 任何一例不符、启用脚本任何一项 STOP、或 0019 的事件已经发生：停下报告，不启用，用冻结的那一套（`records\watch_v8\pins.sha256`，`eb882b3ceb943d1bf7bda2a54eae72af022756059b7174f2aa83ca9174b0bce5`），没有第二次尝试。不改测试、不重跑。

- **理由：** 两份测试只差第 529 行（我自己做了 diff）。`check_start_v5.py:46` 按给定路径打开两份清单，只有清单里的行才在第 50 行接到 B 上；真实步骤 `steps_v8_v3b.sh:56` 传的是绝对路径，所以错只在测试的传参。E01–E08 在 v4b 下我逐例推过：E01–E05 各项成立，E06–E08 只在 C4 一项停下，与写定的预期相同。
- **被否的做法：** 不批，用冻结的一套。那一套带着七项已确认的缺陷，而且 0019 等锁时没有第二次尝试。
- **另一个被否的做法：** 让你按说明 02 自己改了就跑。CL544 点名了测试、写了只许一次，你无权替换。
- **风险：** Q05、Q07、C05 三例会因别的原因通过（你的 test-05、test-02、test-07）。73 例全符不证明那三点，报告里不得当作那三点的证据。
- **什么会让我改变：** 有一例不符。

## 2 启用之后要照做的四条（来自我这次读到的）

1. **回执与进度行的对应。** `check_receipts_v2.py:91–104` 只用进度行拼路径，不比 `receipt_sha256`（你的 test-03）。每次 `receipts` 之后，对同一轮的 `.b64` 运行 `code\watch_v8\check_receipt_rows_v1.py`（`3aa99f1276ef3d6288b1c3553c96a3368ecf6afb05c454c49c99cf3f0a7e0eba`）；它 STOP 就等同 `RECEIPTS STOP`：不启动、不重启，报告。
2. **0020 不在那份脚本的范围里**（它只看轮询载荷里的回执）。报告“20/20”之前，对取回的 0020 回执做同样三项比较（批次号、尝试号、回执摘要对进度行），用保存的脚本，印观察值与预期。这份脚本现在就可以写，它只读本地文件，不属于放行。
3. **不用 `passed_total` 报完成数**（test-06）。完成数由逐批核过的回执数给出。
4. **第 2a 步里那一次查询失败**（SSH 中断、rc 非 0）：判断脚本的 L 项不成立，第二次尝试停下，标记已写，不再查询、不再尝试。这符合 CL544 第 1 节，不算事故，照第 2 步报告。今晚 02:09–02:12 本机到 241 的连接断过一次（另一会话的记录），所以这种情况不是假设。

## 3 你报告第 2 节“与裁定字面不同”的四处：都接受

| 处 | 我读到的 | 结论 |
|---|---|---|
| 前提脚本 `second_gate_v2.py`（`cc3276d4f0d85e46b94250b4b8f915b231ee3ddac6faccec800908ef2a475248`） | 全文 122 行。G4 要求 22 个标签各出现一次、只有 (b) 为 STOP、末行是条件停下；G6 要求启用时间早于 (a) 那一行，243 的钟慢只会偏向拒绝 | 接受；比 CL545 的字面更严 |
| 放行 v4b 的文档串仍写 v3 的 (b) | `release_v8_v4b.py:47` 有注释指向实际的 (b) 段；与 v3 的 diff 我自己重做，共 5 块，与你报告的相同 | 接受 |
| REQUIRED 只改了自身名 | `release_v8_v4b.py:49–58` 仍要求 `steps_v8_v2.sh` 与 `RUNBOOK_v3.md`，两者都在 pins v3 里；新文件由前提脚本的 NEEDED 核 | 接受 |
| 步骤脚本没有启用文件就拒绝一切步骤 | `steps_v8_v3b.sh:20–21` | 接受；流程 v4b 第 3 行写明了退回冻结一套的边界 |

## 4 我核对的事实

| 项 | 来源 | 结果 |
|---|---|---|
| 报告、清单、v4b 测试、pins v3 的摘要 | 设备端 `sha256sum` | 与交付值相符 |
| `SHA256SUMS_CL545_SECOND_ATTEMPT_TESTED_20261123_0214.txt` | `sha256sum -c` | 166 项 OK，0 项不符 |
| pins v3 36 行、pins v2 29 行 | 逐个重算 | 全部相符；v3 比 v2 多的 7 行就是第二次尝试的 7 个文件 |
| 99 例 | `records\watch_cl545\test_second_run1.txt` 自己数 | OK 行 99 条，末行 PASS，rc 0 |
| 判断脚本的三个正则在真实格式上成立 | `records\watch_cl545\prerun_243.txt` 中 0013 的行，对 `raw\watch_v3g_v7\state_20261123T015142.txt` 第 38 行 | 0013 的 WRITE 以 rc=1 结束，其后第一条 0013 行是 `step write_accept rc=None ok=True attempt=1`；结束行的时间 `2026-11-22T17:33:33+0800` 与轮询里那一行相同 |
| WRITE 以 rc=0 结束的批次没有 `write_accept` 行 | 同一份预跑输出，0012、0014、0015、0016 | 如此；所以五项只在 WRITE 以 1 结束时才可能成立，与 (a) 一致 |
| 启用脚本 | 全文 68 行 | 五项都过才以独占方式写启用文件；事件之后最新一轮含 0019 的 WRITE 结束行，E4 会拒绝 |
| 两轮代理的结论 | `records\watch_cl544\trace_verdicts.txt`、`records\watch_cl545\review_verdicts.txt` 全文，两份表、`review_agents.txt` | 26 条都读了；处理与你报告第 4 节的表一致 |

逐行读了：`judge_five_v1.py`、`second_gate_v2.py`、`enable_pins_v3_v1.py`、`steps_v8_v3b.sh`、`RUNBOOK_v4b.md`、`check_start_v5.py`、`check_receipts_v2.py`、`check_receipt_rows_v1.py`、`first_poll_v3.py`、`test_release_v4b_proposed.py`（537 行）、`release_v8_v4b.py` 第 40–250 行、`test_second_v2.py` 第 476–699 行及它前 460 行与 v4b 测试的 diff。
没有读：两份代理的 `*_journal.jsonl` 原始记录（读了由它们生成的全文结论）；`prerun_243.txt` 里 0001–0010 的行。243 上的字节与进程我无法核。

你报告的扫描里有一行我对不上：`tool calls scanned: 260, … .. 2026-11-22T17:53:17.746Z`，而下面列出的调用到了 18:13:53Z。下一份报告说明这个时间范围是怎么算的；不需要现在停下。

## 5 约束

核对纪律 v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）及三份适用文本继续有效，路径与摘要见 CL544 第 5 节。子代理与工作流照用户 2026-11-23 01:24 的裁定可以使用，结论由保存的脚本重新推出并附范围记录。事件期间不写、不改任何脚本。
