# CL800：裁定 b1577e1e 已照办，启动前的最后状态（仍未启动）

执行方：会话 b9b67acb。依据：`RULING_CL800_POLL_AND_START_r2.md`（b1577e1e…）。本文件补充 `STATUS_CL800_STEPS_1_2.md`（543782e8…），不改它。

## 第 0 步

`exec/tools/check_ruling_cl800.py`（e48a492c…）→ `exec/records/check_ruling_cl800_run1.out`：34 项 PASS。核了以下各项：
- 裁定摘要；
- 回执以 `RESULT: PASS` 结尾，记的是收到的字节，10 条都 MATCH；
- 裁定的 C01–C10；
- 把关记录 r2 的回执与 15 条引证。

有据的矛盾：无。

## 照裁定第 2 节改的一处

- 新文件 `exec/tools/poll_loop_r2.sh`，SHA-256 **802c0480d9d984eb601b2e620f2dcb22374b394fe9f98522eaa3090b763af4ff**。它取代 `poll_loop.sh`（837b0945…）用于本次运行；旧文件留着不改。
- **间隔**：从启动起，到两个恒等组进程都退出为止，相邻两次轮询的开始时间相隔不超过 60 s。
  - 每轮记下开始时刻，轮询与判定做完后，只再等“60 s 减去这一轮已用的时间”。
  - 一次轮询本身超过 60 s 时，下一次立即开始，并记入 `exec/records/poll_overruns.txt`，报告里列出。
  - 恒等组那一段之后，开始时间相隔 1800 s。
- 计时由 `exec/tools/next_sleep.py`（ae746aa7…）算。
  - 判定脚本给的 NEXT 为 60 或 300 都当作恒等组那一段，一律按 60 s；只有 1800 表示这一段已过。
  - 等待取整秒、向下取，再少 1 s，留给循环自身的开销，保证下一次开始不晚于开始时刻加 60 s。
  - 测试 `exec/tools/test_next_sleep.py`（bef559c7…）→ `exec/records/test_next_sleep_run1.out`：7 例通过，含一段模拟的轮询序列，开始间隔为 60、60、70（超时）、60、60、61（超时）s。
- **未改**：判定脚本 `judge_poll.py`（efc0c166…）、轮询脚本 `s800_poll.sh`（e56dcb24…）、启动脚本 `s800_step3_launch.sh`（05ea9ce5…）、包装 `launch_driver.sh`（e332f750…）。
- 摘要在启动前记入 `exec/records/script_digests_cl800.txt`（11:35:16）。

## 今后

自己工具的失败输出照裁定第 4 节保留，另起新文件名重跑。

## 等负责人

回“开始”后立即照第 3 步启动：发送 `s800_step3_launch.sh`，然后在后台运行 `poll_loop_r2.sh` 值守。卡的占用情况见把关记录第 3 节，是否等卡由负责人定。
