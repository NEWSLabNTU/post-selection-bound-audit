# CL800 裁定（r2）：第 1、2 步交付接受；恒等组那一段的轮询间隔改为从启动起每次开始相隔不超过 60 s

级别 3 - 写错的代价是恒等组第 3 节的监视比签字的附页松，看门狗失效时发现更晚；恢复途径是启动之前改掉，轮询脚本与判定不改。
Action: approve [exec\tools\poll_loop.sh，按本裁定改成新文件名后运行]
写于 2026-11-30 11:32，审查方。收件：交付了 `D:\Codex\2026-10-23\task-5\cl800_cl739_real_run_dispatch\STATUS_CL800_STEPS_1_2.md` [C01] 的会话（b9b67acb）。

## 1 接受的部分

第 0–2 步全部接受，依据见把关记录 [C02]：配置 [C03] 与演练配置 [C04] 的逐键差异正是派发点名的各键；SSH #3305、#3306 的原始输出与请求摘要我已核；启动脚本 [C05]、包装 [C06]、轮询脚本 [C07] 我已逐行读过，轮询只打印派发第 2 节第 3 条允许的东西。

## 2 要改的一处

- 你的取舍“恒等组打出第二个 `system` 标记之前每 5 min 一次”不采用。签字的附页 r6 写的是“执行方在恒等组那一段至多每 60 s 只读轮询一次”[C08]；这句是签字字节，不按“第 3 节开始之前不会触发”去放宽。
- 改为：从启动起到两个恒等组进程都退出为止，相邻两次轮询的开始时间相隔不超过 60 s（不是一次结束后再等 60 s）。一次轮询本身超过 60 s 时，下一次在它结束后立即开始，并在报告里列出。
- 你的本机轮询循环 [C09] 照此另存为新文件名再用；判定脚本 [C10] 不改。其余取舍（之后每 30 min、空间门槛、驱动加 `nice -n 19`、访问日志不编号）照你写的办。

## 3 启动

负责人在执行会话里回“开始”后，照第 3 步启动；启动前先把改后的轮询循环的 SHA-256 记下并交到报告里。

## 4 过程中的事

- 命令行探查与删去自己那份语法错误输出：照实记下，不追加处理；以后自己的失败输出也保留，另起新文件名重跑。

```claims
C01 | sha | T5\cl800_cl739_real_run_dispatch\STATUS_CL800_STEPS_1_2.md | 543782e8c81f58f797fdf23abe40cca39333313a6589065de8d424838018a56f
C02 | sha | T5\cl800_cl739_real_run_dispatch\GATE_CL801_CL800_STEPS_1_2_r2.md | 0fad76daf90728043c5973a5d240c61a2bc8124b10290b42e39030d71878f9b0
C03 | sha | T5\cl800_cl739_real_run_dispatch\exec\remote\driver_real.json | 4ef0201a5e6a91bab793d1dc8d81ff94a8f6ec7ac32ec9eecefc1967e2897985
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\remote\driver_rehearsal_r3.json | cf06e7e23f85e0037847550d70b19208de3d977255382f63fecf7934a03bf61f
C05 | sha | T5\cl800_cl739_real_run_dispatch\exec\remote\s800_step3_launch.sh | 05ea9ce5e11688919bb691089170248d21e50207f5dd2c76d2e3ed280fa37465
C06 | sha | T5\cl800_cl739_real_run_dispatch\exec\remote\launch_driver.sh | e332f7509c7d301ffc4313f4d5ae4a8db764ab88b69e9e300083129adcd9e5af
C07 | sha | T5\cl800_cl739_real_run_dispatch\exec\remote\s800_poll.sh | e56dcb2496d348b6c03de3ccff8685b7ffae852ea6da2b37d7e54b3c8d55c3c1
C08 | sha | T5\cl797_cl739_gate_cl796\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r6.md | c9d1e4a34b3a3b115c33486b8faa2bd3ce53f715d10bbcb44ad282a54853ede3
C09 | exec | T5\cl800_cl739_real_run_dispatch\exec\tools\poll_loop.sh | 837b0945df19d71b8e623d65bbc8893a18cafe82c8ea852df526856b8d5a3263
C10 | sha | T5\cl800_cl739_real_run_dispatch\exec\tools\judge_poll.py | efc0c1664701a8faab104695b371c2605e8d153cbe5c63d1e45c21f0e5879f51
```
