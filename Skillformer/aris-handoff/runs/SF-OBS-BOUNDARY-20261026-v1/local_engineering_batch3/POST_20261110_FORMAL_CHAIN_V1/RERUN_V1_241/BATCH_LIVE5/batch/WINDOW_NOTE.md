# 32 h window, extended (2026-11-13, from item 3)

中文摘要：
- **来源：** 用户 2026-11-13 台北时间 08:13 的消息："等会第三条的时候可以把窗口延长，延长到我现在发出信息后的32小时，如果需要复审的话由我发给codex"。全文见 POST_20261110_SITE241_V1/USER_WINDOW_EXT_20261113_V1.md。
- **时间：** 起点 2026-11-13T00:13:00Z（台北 08:13），终点 2026-11-14T08:13:00Z（台北 11-14 16:13）。
- **用途：** 只从第 3 项 qout1001 起使用（新的批次规格）；第 1、2 项仍按原 32 小时窗口（到 2026-11-14T04:00Z），不追溯修改。
- **如实说明：** 用户这次也没有收到标准问句；"32小时"出现在一条更长的消息里。

## Recording
- `user_answer_verbatim` = "32小时": the validator accepts a bare duration only; the duration and unit are verbatim from the message quoted above. The standing question in `question_verbatim` was not sent again; the user's 11-13 04:00 message said the same question need not be asked again, and this message extends that window.
- `window_start_utc` = 2026-11-13T00:13:00Z: the app recorded the message at 00:13:26.552Z; floored to the minute so the end is not later than the user's words.
- `listed_gpu_jobs`: CL125 and CL129 with their reply records, as in LIVE3/LIVE4; re-verified by every probe of the new batch.
- The old window folder WINDOW_32H_20261113 stays untouched and remains the window of BATCH_LIVE4.
