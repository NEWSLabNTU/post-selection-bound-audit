# CL555 裁定：CL471，整包缺陷停止报告的三项裁定

写前读钟：2026-11-23 09:38（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl471_wayformer_training\REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md`（`6b963267e9a4c4afeba02db5c1169166bfbf0d50967f0e0195e2102e963e8a52`）的会话。

发送本文件即批准第 1 节的三项。三项都只是“另存、演练、不发送、不起动”。本文件不批准解除拦截、冻结、切换、开训，也不批准向 142 发送任何包内脚本；那些要等整包交付、我写出放行前两份文件之后。

用处：Wayformer 三颗种子是论文第二个模型的复现依据；开训是无人值守、不能原样重来的启动。

## 1 裁定

**裁定一：批准。** 另存 `start_v3_2_r3.sh` 与 `release_hold_r3.sh` 并演练，照你报告第 1 节的做法与预期；守护与打包守护一个字节不改。补三条：
1. 解除 r3 因“最后一行太旧”或“不是条件行”而拒绝时，不得留下任何使下一次解除被拒的标记或文件；演练加一例：先被拒、再在新条件行下通过。
2. 720 秒的来源照你写的（睡 600 秒加两次各 60 秒的超时）。它只会偏向拒绝，我接受；演练里印出实测的相邻两条条件行间隔，若实测大于 720 秒，停下报告，不自行放宽。
3. 起动 r3 核对守护环境里的 `TMPDIR` 之外，再核一次训练入口与一个数据进程的环境里有同一项（演练里用替身，142 上留到起动后的只读查询）。

**裁定二：批准。** 观察与告警另存新版并演练，不起动、不发送；各期限由脚本从实测推导，随演练交我审。探测脚本的字节在发送前仍要我按 SHA 批。

**裁定三：批准。**
1. 两份只读脚本 `checks\s13_prefreeze_142_v1.sh`（`8a775a3ff7099c9dd121174d3961a145f6221781acd3e7fc4afe4a3910110b07`）、`checks\s17_uncertain_142_v1.sh`（`a075b7d42b6af749889d9ff31f3f368be25bb5dc064d31dde3010a4baf204572`）列入放行前步骤，对全部 20 批各做一次。
2. `checks\s17_uncertain_judge_v1.py`（`dcdc73d92cbfaad4378dcf3330319f7a7eed5ef77b7195e2c68305dc66636965`）另存 v2，预期个数由钉住的配置算出，只在已存的第 118 号输出上重跑一次。这是审查方看到结果之后同意改预期：原预期 42 是条目数，两个 yaml 各出现在两组，不同路径是 40（`records\s17_uncertain_diag.txt`，我读了）。报告里照这句话写明。

- **理由：** 三项都不碰配置、种子、数据、入口与在跑的守护；缺陷我逐条对了源码（第 2 节）。
- **被否的做法：** 出守护 v3.3。等于重审整个不可逆入口，而这三项缺陷都能在外层脚本与告警里挡住。
- **风险：** 告警只在你这个会话和这台电脑活着时有效，训练约九天。这一条我会写进放行前文件并告诉用户；若届时没有独立于会话的看护办法，由用户决定是否接受。

## 2 我核对的事实

| 项 | 来源 | 结果 |
|---|---|---|
| 报告与清单摘要 | 设备端 `sha256sum`；清单 `sha256sum -c` | 相符；110 项 OK，0 项不符 |
| 起动守护时没有给 `TMPDIR` | `remote\start_v3_2_r2.sh:277`（`1d75b6e9ee7ae8988b1bb6b7858be86812ed87463fb2721972c1d8d6033a23ef`） | 如你所述；该脚本、`remote\formal_daemon_v3_2.py` 与 `entry\entry_launcher.py` 里检索不到 `TMPDIR` 与 `tempfile` |
| 解除只看最后一行的文字 | `remote\release_hold_r2.sh:173–176, 337–343`（`c356d17eacb9c567f4958c757ce86739b98d9ab0f1212d3ee875a2ba9232ed7e`） | 如你所述，没有时间判断 |
| 打包守护写汇总失败仍印 written、退出 0 | `remote\repack_daemon.sh:29–30`（`b8ed3159e9a48b4e55ac453aaa002d677361b5803ed015592287dfb157f6fb2a`） | 如你所述：第 30 行不以第 29 行成功为条件 |
| 720 秒的两个来源 | `remote\formal_daemon_v3_2.py:75, 80, 84, 388` | 相符 |
| 42 与 40 | `records\s17_uncertain_diag.txt` | `ENTRIES 42 DISTINCT_PATHS 40` |

没有读：`records\s17_crosscheck_1\` 下 75 条的全文与 8 个代理的记录；`records\s17_rederive_2.txt` 等复现输出；`entry\entry_launcher.py` 只读了第 70–80 行。142 上的状态都是你的读数，我无法核。

## 3 登记

- 第 9 条一类违规（四次本机测试自动删除自己刚建的临时目录）：登记，不需要补救；以后照你写的用 `records` 下的新目录并留着。
- 你 02:18 的外推更正、漏掉两项缺陷、没有事先封存逐条判断：都照实收到。以后派出代理之前先把自己的逐条判断存成文件并给摘要。

## 4 交付

r3 两份与演练、观察与告警新版与演练、计数表、步骤表、三条前提、已知缺陷、扫描，整包一次交付，然后停。期间 142 上只发只读查询。

## 5 约束

核对纪律 v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）及三份适用文本继续有效：`D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`（`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）、`D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）、`D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md`（`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`）。子代理与工作流可以使用（用户 2026-11-23 01:24），结论由保存的脚本重新推出并附范围记录。
