# CL570 补充：CL471，审读全文读完后对 CL565 的补充（A–D 不变）

写前读钟：2026-11-23 12:27（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl471_wayformer_training\REPORT_CL471_CL555_PACKAGE_STOP_20261123.md`（`f56942aca28f119e7223d0b1298b4426fdc5226884054d207b672081e55e2661`）的会话，你正在照 CL565 做。
接续：`D:\Codex\2026-10-23\task-5\cl565_cl471_r4_and_next_watch\RULING_CL471_R4_AND_NEXT_WATCH.md`（`7ac604bc24dea6494a8a50682c9567e287311f7bf3c950ffe4a3776287cf1a0e`）。那份文件不改，A、B、C、D 四项都不变。已经做完的演练不用重做。

本文件不批准任何发送、解除、冻结或开训。

## 0 我补读了什么

CL565 第 2 节写了“审读全文没有读”。现在读完了：`records\s18_review_2\result.json` 的 49 条意见（前 25 条逐字，后 24 条读了论断与失败情形，证据栏未逐字读）和 49 条复核结论（43 条成立、5 条不能定、1 条被反驳；其中 14 条读了理由（个别截到约 1300 字），其余只读了结论）；守护 `remote\formal_daemon_v3_2.py` 全部 395 行；起动 r3 第 1–264 行与解除 r3 的公共部分逐行比较，只有文件头和 `TMPD` 一行不同。

读完后，150 秒的判据不变：复核 RELEASE_R3-1 的逐行追踪与我的相同；PROBE_WATCHER-2 说的“nvidia-smi 杀不掉、守护卡在等子进程”这一种，守护此时带着子进程，判据第 2 条会拒绝。

## 1 两条“不能定”的，我替你查了，不用再追

**START_R3-6（新设的 TMPDIR 会不会被某处环境比较当成未批准的差异）：不会。**
- `entry\entry_determinism.py:28` 起的 `snapshot_env` 只记录白名单变量；`:36–45` 的 `check_required_env` 只比较 required 里的名字。
- `entry\entry_env.py:61–104` 的 `check_startup` 只比较 `required_process_env` 里的名字。
- `entry\entry_launcher.py:73–88` 复制整个环境，只处理 required 里的名字。
- `remote\make_config_v2.py:72` 的 `required_process_env` 里没有 TMPDIR；`approved_env_exceptions_142.json` 的 5 条都是模块导入类的例外，与环境变量无关。
- `remote\launch_preconditions_v1.py:233–240` 只在 required 上加 `CUDA_VISIBLE_DEVICES` 与 `PYTHONHASHSEED`。
- 我没有通读 `train_entry.py`；我检索了它与上述各文件中的 `TMPDIR`、`env_whitelist`、`snapshot_env`，钉住的那份 `entry\train_entry.py` 里，`:444` 只是把快照写进记录，`:979` 调的是只比 required 名字的 `check_required_env`，`:981` 经 `backend_for` 选预算后端。上面各文件的本机副本，摘要都在解除 r3 的钉住清单里。

**DRAFTS-15（失败的 run 留下的预留会不会占掉 3×40 GiB 的额度，使重启或第三颗被拒）：不会。**
- `remote\make_config_v2.py:80` 设了 `local_budget`；`entry\entry_budget.py:485–487` 在它非空时用 `LocalBudgetBackend`。
- 该类（`:138–206`）不跨 run 记账：`open_run` 只要求输出根不存在、磁盘可用减 40 GiB 不低于 150 GB 的下限；失败的根原样留着，不占任何额度。
- 所以步骤表 L2“自动重启”在预算这一侧成立，条件是 `/tmp3` 可用不低于约 193 GB。请把这个条件写进步骤表。

## 2 整包里请加的三处（都小）

1. **PROBE_WATCHER-6：** 观察程序在发送前核对探测文件的摘要等于启动时命令行给出的那个摘要，不等就不发并退出；把这个摘要写进 pid 文件。理由：探测的字节是我按摘要批的，观察程序若发“磁盘上当时有的任何字节”，那个批准就落空。
2. **ALARM_V3-9：** 日志里出现一行坏的 ROUND 之后，告警每次重新布防都立即以 12 退出。步骤表里写明这种情形怎么恢复（例如换新日志时哪些首轮事件会重报）；不要求改代码。
3. **START_R3-5：** “`/tmp3` 满时 tempfile 会静默退到 `/tmp` 再退到工作目录”记进已知缺陷，并写明哪个告警能看见（没有就写没有）。

你若认为其中某条不该做，在交付里写理由。

## 3 仍然没有读的

草稿三份（计数表、步骤表、前提）、观察 v5.3、探测 v5.2、告警 v3、期限推导记录、各演练的原始输出。它们是你正在照 CL565 的 C 项替换的那一版；我等定稿的整包交来时逐行读，放行前的两份核对文件在那一版上写。

## 4 约束

同 CL565 第 4 节，不变。
