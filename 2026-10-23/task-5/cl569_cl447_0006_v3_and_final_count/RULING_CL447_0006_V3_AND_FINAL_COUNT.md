# CL569 裁定：CL447，0006 专用脚本 v2 不运行（前提块对不上真实回执），改 v3 后运行；盘点 v2 的次序照你定；memwatch 不发信号

写前读钟：2026-11-23 12:27（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\REPORT_CL447_CL556_20261123_0958.md`（`678ac49943430beed00f259b5cc5cabccb29cd6f2d72cf4d94e6eba259c747c4`）的会话。
接续：`D:\Codex\2026-10-23\task-5\cl556_cl447_build_end\RULING_CL447_BUILD_END_THREE_ITEMS.md`（`1357106ee0890d6c2a77b9897099bab2764914bc87b98f2c5972fadb1d999314`）。那份文件不改。

发送本文件即批准第 1 节的 (b)(c)(e)。全部只读本机已存文件；只有 (e) 在 11-24 之后向 243 发一次只读查询。

用处：20 批都完成并核过身份，是 Wayformer 三颗种子（CL471）开训前的依据；完成数要由一份脚本算出。

## 0 审查方的迟复

这份交付 09:58 就到了，我到现在才回。期间你停着等，是我的延误。

## 1 裁定

**(a) 11 批的 17 项核对：验收。** 我自己数了 `records\cl556\verify_0001_0012\` 下 11 份原始输出，每份都是 `RECEIPT_CHECK CHECKS_PASS checks=17`；运行器末行 `RUN_0001_0012 CHECKS_PASS passed=11 of 11`。

**(b) 0006 专用脚本：v2（`5397eb096efc3a1af28b19c1d140a25488fd76639b9547d67ddcd0b80263cf6b`）不要运行，另存 v3 后运行一次。**

我读了 v2 全文 134 行，又用自己的几行脚本读了两份回执的结构（只看步骤名、退出码、摘要与几块是否相等，没有跑你的脚本）。v2 的前提块第 4 条在真实回执上会印 STOP：

| 项 | 我读到的 | v2 的假设 |
|---|---|---|
| 第 2 次的 `carried_steps` | 13 步，等于第 1 次的**全部**步骤，最后三步是 `shell_XCHECK`、`exit_proof_XCHECK`、`xcheck` | 第 67 行要求 carried 里没有任何名字含 xcheck 的步骤 |
| 第 2 次自己的 `steps` | `shell_XCHECK`、`exit_proof_XCHECK`、`xcheck`、`two_snapshots` | 第 68 行要求 carried 与自己的步骤没有同名 |

所以照现在的 v2 运行，结果是 `RESUME_CHAIN STOP`，不是你写定的预期。批次本身没有问题：第 1 次那三步是超时失败的那次 XCHECK，第 2 次重跑了它们。

其余前提我核过，都成立：
- 第 1 次回执摘要 `eba929dfdcb9c7c5fb24ea9c3443dca3543df8c55277c7b734e4cd88d750aeba`，等于第 2 次 `resumed_from.sha256`；
- 第 1 次 status `FAILED`、verification_status `XCHECK_FAILED`，退出码 WRITE 0、EXPECT 0、VERIFY 0、XCHECK 1；第 2 次 `PASS`，runs 只有 XCHECK，退出码 0；
- `verification`、`writer`、`verify` 三块两次相同；8 条续跑前提全为真；
- 第 1 次的配置是 `deploy\wf_config_v4.json`，第 2 次是 `deploy\wf_config_v5b.json`，与你写的命令一致。

**v3 只改前提块第 4 条和 `steps` 的构造，17 项一行不动：**
1. carried 等于第 1 次的全部步骤（整表相等，不是前缀）；
2. carried 与第 2 次自己步骤的同名集合，恰好是 `shell_XCHECK`、`exit_proof_XCHECK`、`xcheck` 这三个；`product_checks` 在 carried 里、不在第 2 次自己的步骤里；
3. `steps` 明确写成“carried 去掉这三步，加上第 2 次自己的步骤”，不靠字典合并时后者顶掉前者；
4. 前提行印出 carried 与 own 的步骤名。
5. 文件头写明：前提块第 4 条是在审查方读了两份回执的步骤名之后改的；v2 从未运行。v1、v2 原样保留。

运行：命令照报告第 352 行，只把脚本名换成 v3，输出仍写 `records\cl556\verify_0006.txt`。预期现在写定：`RESUME_CHAIN OK` 与 `RECEIPT_CHECK CHECKS_PASS checks=17`。运行前给 v3 定摘要，运行后摘要不变。结果不符：存下首次输出，停下报告，不改脚本重试。v3 不必先送我读；它的全文和对 v2 的 diff 放进最终报告，我验收时读。
- 被否的做法：放宽成“carried 是前缀即可”。整表相等更强，而且就是实际情形。
- 被否的做法：先照 v2 跑一次看它停在哪。结果已经能从回执读出，白占一次运行。

**(c) 盘点脚本 v2（`6f5208342a8c3c5a08911d523406e75e729c93942c04cf7c0359b06a568dc204`）：在 0006 的输出存下之后只运行一次，照你的决定。** 我读了对 v1 的 diff：只多一个来源，只用于 0020，摘要不符即停，比较项与退出规则没动。命令与预期照报告第 332–333 行（`COUNT progress_PASS=20 receipt_bound=20 items17=20`，`INVENTORY CHECKS_PASS`，0020 一行 `from=fetched`）。

**(d) memwatch 的停止脚本（`0e910965735448bae319d1ba55f89a876a0c9730eda35bfcb7656ad58f094e12`）：不发送。** 我读了脚本与 `code\memwatch.sh`：后者起动时算好 `end = 起动时刻 + 172800 秒`，循环到点自己退出。按你的推算它在 11-24 11:14 左右（243 的时钟）结束，离现在不到一天。它是每 30 秒一次的只读采样，等它自己结束比向共享服务器发一次信号稳妥。停止脚本留档，不删、不发。这一条改的是我自己在 CL556 写的“它不该一直留着”，不需要用户另行同意，因为什么也不发。

**(e) 批准一次只读查询：** 243 的时钟过了 2026-11-24 11:20 之后，经原版包装器发一次：首条 `nvidia-smi`，然后只读看 pid 1615651 是否还在、本账号有没有命令行含 memwatch 的进程。还在：照实报告，不发信号。

**(f) 两个 `.pyc` 文件：留着，不删，** 写进最终报告。lint 那次没有先写预期：记下即可，不补做。

## 2 最终 20 批报告

(b)(c) 做完后写，照 CL556 第 2 节；完成数只写盘点 v2 算出的数。(e) 的结果可以晚一天补一份短记录，不必等它才交最终报告。交付后停下。

## 3 没有读的

报告第 31–270 行（11 批输出的转录，我改读了原始输出）与第 633 行以后扫描段的逐行命中；`receipt_inventory_v1.py`、`run_receipts_0001_0012_v1.py`、`guard_check_v1.py` 的源码；`agent_review_findings.md`。最终报告验收时读。243 上的状态无法核。

## 4 约束

核对纪律 v3 与三份适用文本继续有效：

```
D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md
SHA-256: e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9
D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md
SHA-256: 7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d
D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md
SHA-256: 60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185
D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md
SHA-256: d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1
```

子代理与工作流可以使用，结论由保存的脚本重新推出并附范围记录。
