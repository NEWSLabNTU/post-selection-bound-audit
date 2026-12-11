# 32 h window (2026-11-13)

中文摘要：
- **来源：** 用户在 2026-11-13 台北时间约 04:00 的委托消息中确认 32 小时窗口，原文见 POST_20261110_SITE241_V1/USER_DELEGATION_20261113_V1.md。
- **时间：** 窗口起点 2026-11-12T20:00:00Z（台北 11-13 04:00），终点 2026-11-14T04:00:00Z（台北 11-14 12:00）。
- **登记方式：** 校验器要求答复只是一个时长，所以 user_answer_verbatim 登记为"32小时"。
- **如实说明：** 用户这次没有收到标准问句；"32小时"出现在一条更长的消息里，原话如下。
- **不涉及旧窗口：** 不追溯修改 LIVE3 的旧窗口；11-12 的 60 小时记录（WINDOW_60H_20261112）被本窗口取代，不再使用。

## The user's words (verbatim, from the one message)
- 我确认本次后续服务器工作窗口为32小时，不需要再次向我询问同一时长。
- 请以本条交接消息实际发送时间作为窗口起点，记录台北时间及 UTC：若在2026-11-13台北时间04:00发送，窗口至2026-11-14台北时间12:00结束。
- 窗口时间为32小时（从本条信息发送的时间开始）

## Recording
- `user_answer_verbatim` = "32小时": the validator (coexistence_evidence_v2.WINDOW_ANSWER) accepts a bare duration only. The duration and its unit are verbatim; the surrounding words are quoted above. The standing question text in `question_verbatim` was not sent again this time; the user's message states that the same question need not be asked again.
- `window_start_utc` = 2026-11-12T20:00:00Z. The message arrived before 20:02:09Z by the local clock; the user's own example names 04:00 台北时间. The earlier start gives the earlier end, 2026-11-14T04:00:00Z.
- `listed_gpu_jobs`: CL125 and CL129 with their reply records, as in LIVE3; to be re-verified by the batch's probes.
