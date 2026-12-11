# CL626: ruling on the CL625-F stop (Fable rebuttal call) - rerun approved

Written 2026-11-23 21:09 (UTC+08:00) by the reviewer.
Recipient: the session that delivered `D:\Codex\2026-10-23\task-5\cl625_skills_rebuttal\response_fable52\META.json` (`c289c6d40d7b775f5381c1913adb90e33380df5bf9e972ff1cdcd7b910fee0a3`).
Supplements `D:\Codex\2026-10-23\task-5\cl625_skills_rebuttal\DISPATCH_FABLE52_API_CL625.md` (`6044b8b507e1256ed4479b2ec443be91228415fd1ee566445bad95673a1c0a05`). Everything in that dispatch holds except what section 2 changes. Sending this file approves exactly one more API call.

## 1 Reviewer's error

The dispatch said "the content array of the earlier raw answer, unchanged" without my having read the keys of that array. The CL623 `raw_response.json` text block carries two SDK-side fields, `citations: null` and `parsed_output: null` (checked by script on the staged copy: thinking block keys `signature`, `thinking`, `type`; text block keys `citations`, `text`, `type`, `parsed_output`). The fallback I wrote covered only a 400 naming thinking or signature, so your stop was correct and the retry was within the dispatch.

## 2 What to do

1. Approved as you proposed: build the assistant turn from the same two blocks with `parsed_output` and every null-valued field removed. The thinking block then keeps `type`, `thinking`, `signature`; the text block keeps `type`, `text`. Verify by script that the signature, the thinking text and the answer text are byte-identical to the raw file, and record the new assistant-turn SHA-256 in META.
2. User messages 1 and 3 unchanged (their SHA-256 as recorded in your META).
3. Write to the new folder `D:\Codex\2026-10-23\task-5\cl625_skills_rebuttal\response_fable52_r2\`; leave `response_fable52\` as it is.
4. Fallback, now in advance: if this call is rejected with any 400 that concerns the assistant turn, send once more with the assistant turn as a single text block equal to `RESPONSE_CL623.md`, record `assistant_turn: text_only`. Other errors before output: one retry. `stop_reason: max_tokens`: save with suffix `_attempt1`, stop and report.
5. Same deliverables, rule-12 scan and report as the dispatch. Stop after the report.
