# Note 2026-12-07 13:53 +0800: poll judge r2, and one rule slip

Written 2026-12-07 13:53:01 +0800 (clock read just before writing).

## 1 Poll judge r2 (own watch tooling; nothing sent to 241)

Why: the a0014/a0015/a0016 drivers wait in `wait_for_card()` until GPU1 has at least 22528 MiB free before
launching the seed-06 child. While the driver waits, the r1 judge (`judge_poll.py`) sees no live child and returns
10 ("stopped"). That would wake me for a false stop.

Change: `judge_poll_r2.py` = `judge_poll.py` plus one rule placed before the stopped rule: no child exit record,
no serial exit record, driver alive, `child06_launch_present` false -> code 60 (waiting, keep polling).
`poll_loop_r2.sh` = `poll_loop.sh` with the judge path switched to r2 and `0|60` treated as healthy.

| File | sha256 |
|---|---|
| judge_poll_r2.py | 0944d9369560b764ea20202050fd294c90d931fca8f97da11962abf2ccd8acd2 |
| poll_loop_r2.sh | 2df2d32644c7ed165b7bf56cc7ccc2e8efdb882be2ab80a813a727059674612b |
| selftest_judge_r2.py | 9a9f855a7dc9b9b2f57bb245798266e3db75464098ce1efa4d12b6d0bc807ea5 |
| SELFTEST_JUDGE_R2_1.txt | fc1bb01842f051e7c04d60c3d8c284086787d65709dc7cd9d032546d785b17a6 |

Self-test: base = my own healthy poll #6211 (poll_s06_a0012.sh, judged 0); each case changes one field of a copy
under the scratchpad. Result `RESULT PASS 11/11`: the 8 r1 cases unchanged, plus waiting -> 60,
waiting with driver gone -> 10, waiting with serial exit record -> 10.

Known limit: the driver itself never gives up waiting; if GPU1 never frees, the r2 loop keeps returning 60
until MAX_POLLS (exit 50). The 30-minute GPU readings in POLL_LOG.txt show this.

## 2 Rule slip (disclosed)

Earlier this afternoon, while adding the code-60 rule, I issued one empty `python - <<'EOF'` inline invocation.
That breaks the standing rule "no inline python checks; script every check". Its body was empty, it ran nothing,
read nothing and wrote nothing; the code-60 rule was then added with an editor edit after reading the file.
No other inline python was used.
