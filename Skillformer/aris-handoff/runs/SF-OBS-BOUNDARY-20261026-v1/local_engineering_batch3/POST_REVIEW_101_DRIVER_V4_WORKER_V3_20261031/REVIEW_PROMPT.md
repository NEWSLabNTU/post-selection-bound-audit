You are an independent code reviewer from a different model family than the author. The author is Claude Opus 5.5. Find real defects; do not rubber-stamp, and do not invent findings to appear thorough. Reply in Chinese. You cannot run code, so say what you only read.

## Context

This code runs a sequential data-extraction batch from a Windows machine to a shared Linux server over one SSH process per parent log. Another project ("the other mainline") shares the same account and server. Its launch tool refuses to start if any process of the account references its directory, and a refusal burns its one-shot launch. So our batch must stop starting new parents well before the other project's next action. The server clock was observed about 240 seconds behind the local clock.

Bottom line for the project: nothing may affect the other mainline. Everything fails closed, with no retry and no cleanup.

Old versions are driver v3 and worker v2. Diffs are included. Only the changed behaviour is in scope, plus anything in the changed files that makes the change unsafe.

## Requirements this change must satisfy (from an earlier review)

1. Plan and request both carry the true times, `clock_safety_margin_seconds` fixed at 300, and `server_clock_offset_seconds` (server minus local).
2. The cutoff is computed only once in code: `min(true start deadline, true mainline action - 2880) - 300`. Manual subtraction must not be possible.
3. Refuse an offset that is missing, non-integer, or slower than 300 seconds.
4. `mainline_time_clock_basis` is `server` or `local`; the other project reports server time, so the conversion must be explicit.
5. Local driver stops starting about 53 minutes before the true action; a server slow by about 240 seconds stops about 49 minutes before, still outside the 48-minute rule.
6. The two machines hold different paths for the same evidence; identity across machines is the SHA.

## Please check in particular

- Is the sign of the offset conversion correct for `basis == "server"`? Could any input make the cutoff later than it should be?
- Can driver and worker disagree without being refused? Does each refusal happen before the attempt directory exists and before the extraction starts?
- Are time zones and `parse_time` handled safely? Can a naive time or an odd format pass?
- Could the new `--start-cutoff-utc` value break when passed through ssh's remote command line?
- Are the three parameters the author chose acceptable: 24-hour measurement age, 30-second round trip, no upper bound on a fast offset?
- Do the tests really cover what they claim? Does any test pass for the wrong reason?
- Anything the change breaks in the existing ledger, gate, or failure-record flow.

## Reply format

First line: `唯一总判定：PASS` or `唯一总判定：BLOCK`.

Then findings as P0, P1, P2, P3. Each has: file and line or function, the concrete input and wrong result, and the smallest fix. If you cannot state a concrete failure, label it as a question, not a finding. End with what you did not verify. Do not authorize any execution; that is the user's decision.
