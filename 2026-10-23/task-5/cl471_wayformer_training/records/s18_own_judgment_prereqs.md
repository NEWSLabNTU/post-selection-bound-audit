# CL555：派出“三条前提”代理之前封存的我自己的判断

写于 2026-11-23（UTC+08:00），派出该代理之前；时间以本文件的 SHA 记录时刻为准（`records\s18_own_judgment_prereqs.sha256`）。
前提原文：`cl528_cl471_hold_and_move\RULING_CL471_HOLD_AND_MOVE.md:45-48`。

用处：三颗种子是论文第二个模型的复现依据；三条前提决定"搬到 /tmp3"之后训练还会不会因为别人写满的盘而中断。

P1 没有任何已冻结或已交付的文件把迁移的路径或由其得出的摘要写成定值：**成立**。依据 `records\s15_prereq1.txt`（3 项 0 不同）与 `records\s17_prereq1_plan.txt`（登记计划，3 项 0 不同）。

P2 训练中写 `/home` 的其他位置：
- 临时文件：r3 之前，导入期（filelock、wandb，`records\s13_import_writes_142_1.txt`）与每个 epoch（数据进程的 `pymp-`，`records\s17_worker_tmp_142_1.txt`）都落在根分区 `/tmp`，两者都写不进时回退到工作目录 `/home/thsxw/wf_train/entry`。r3 给了 `TMPDIR=/tmp3/thsxw_wf/formal_tmp`，标准库先取它（只要可写）。结论：临时文件不再写 `/home` 或根分区，除非 `formal_tmp` 本身写不进。
- `HOME` 下的缓存（`~/.cache`、`~/.config` 等，第三方库可能写）：**未知**，没有 142 上训练全程的写入记录。盘满时：写缓存的库抛 ENOSPC → 训练异常退出 → 守护记中断并重启；同一种子 6 小时内两次则 ALERT、不再重启。
- 训练产物、日志、检查点：全部在 `/tmp3`（`remote\formal_daemon_v3_2.py` 的路径常量）。
- 入口工作目录在 `/home/thsxw/wf_train/entry`：除上面的回退，没有已知写入。

P3 `/tmp3` 是 777 且无 sticky 位：别的用户可以改名或删除 `/tmp3` 下的顶层条目（删除非空目录会失败，改名可以成功）；我们不能加 sticky 位（无 root）。能做的已做：新根与 `formal_tmp` 为 700；切换脚本 `top_ok` 核对属主、设备、非链接；探测记录目录身份，告警 `tmp3_identity_changed`；守护用绝对路径，目录被改名后写入失败会记 loop error、被告警看到。做不到的：防止改名本身。
