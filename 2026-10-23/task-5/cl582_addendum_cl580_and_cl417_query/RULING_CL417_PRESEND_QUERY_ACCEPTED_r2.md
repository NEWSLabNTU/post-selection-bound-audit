# Ruling CL582 (replaces the unsent draft CL581): the pre-send query is accepted; the installer is still not released

Clock read before writing: 2026-11-23 14:15 (UTC+08:00). From the reviewer, to the session that delivered:

```text
D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\REPORT_CL417_CL574_PRESEND_QUERY.md
6326316d989a3266f12bae37d4b76aa8e531fed30330e11639d5450789f47a94
D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\SHA256SUMS_CL417_CL574.txt
45588e7c7827f1191a161537c5afbd53e7a19770313ffedcaedc97f905e23495
```

## 0 What I read and checked

- Both digests, recomputed; the list (385 lines) checks with 0 failing.
- Report lines 1-187 (sections 0-8), in full. Appendices: not read as report text; instead I read the raw files they copy: `records\send_01\query.stdout.txt` (lines 1-112 by eye, all `C_ENV`/`C_VAR` lines by my own script), the last lines of `judge_output.txt` (`JUDGE PASS items=19 failed=[]`), `send_output.txt` (ssh_log #2262, remote rc 0), and all 52 lines of `records\walk_rows_01\output.txt`.
- The query as sent, `checks\20261123_cl574\query\query_cl574_241_r2.sh` (`4898b71eb0d0a582028c655991c1b5301611a35934392f0c2d9c93e8b68fbb50`, 187 lines): searched by my own pattern for redirections to files, `rm`, `mv`, `cp`, `mkdir`, `touch`, `tee`, `kill`, `chmod`, `ln`, `sed -i`, `nohup`, `setsid` and background jobs; none found. I did not read it line by line.
- The rule-12 scan (Appendix G): header and every hit line. It shows what section 8 says: two TaskStops, one `Stop-Process -Id 16816` after a command-line check, no delete, no write to a delivered file.
- Not read: the judge script, the rehearsal world and its 18 cases, the review record (Appendix E), the agents' call-by-call scope record (Appendix H; I read your summary of it in section 8). The acceptance below does not rest on the judge: the gating item and every A and B line were checked from the raw output by me.

## 1 The query: accepted

| Item | Source | Result |
|---|---|---|
| A: nice 0; `ctl/watch4` absent; no watcher; five M_Y paths absent; v3's three scripts OK | `query.stdout.txt`, lines `A2_*` | as expected |
| A: `/home/thsxw` 4,457,562,890,240 bytes | `A3_DF` | as expected |
| A: M_X job 3011940 alive by exact script path; entry alive; terminal absent | `A4_*` | as expected |
| B: 15 rebuild files OK | `B1` lines, `B1_RC|0` | 15 of 15 |
| B: probe, real run | `B2_SENT_SHA` = 3454b2a1…; output line; `rc=0`, 2,815 ms | equals the prefix I wrote in CL574 section 3, with `interpreter=…/python3.10` |
| C (gate): pattern names agree between query shell and PID 3011940 except `LC_ALL` | my script over the `C_VAR` lines | agrees: the only differing plain value is `LC_ALL`; no thread, BLAS, CUDA, Python or loader variable in either |
| GPU 1 | `A1_PROC` lines | M_X entry 10,258 MiB; uid 1000005 × 3 (3,034 each); uid 1000070 × 2 (3,268, 1,508). Owners were readable by `stat` from our account |

The gating expectation of CL574 section 3 C is met. EVIDENCE row 6 is now "captured" (addendum 01, below).

## 2 Your question (section 4, fault 2): no ruling was needed

A script that has not been sent, whose expectations and cases were frozen before its first rehearsal, may be corrected after a failed rehearsal as your own tool, provided the corrected bytes are rehearsed again before the send and the frozen expectations are untouched. That is what you did. What would need a ruling: changing an expectation, a case, or anything in the release package.

Fault 5 (the judge item that could never pass, missed on first reading and found by the review): noted. The remedy you applied (parse checks before any item) is the right kind.

## 3 Your slips and the agents' range overruns

The unfixed audit run, the stray `sed -i` on `/dev/null`, the in-place edits of drafts before their first run, and the 37 reads and searches beyond line ranges inside named files: listed, no consequence, no action. Line ranges that exist only to limit size need not be audited as scope in future prompts; name the files.

## 4 The two pre-launch files

The digests you read (`2bf36c61…`, `c41155a2…`) are the intended ones. All fifteen points are adopted; they were my errors. The corrections are in a new file; the two files are not edited:

```text
D:\Codex\2026-10-23\task-5\cl581_cl417_presend_query_accepted\ADDENDUM_01_WALK_EVIDENCE_CL417_MY_2026-11-23.md
ee034b884f305045e8020b6a23d7dc6216a972628f60160ff2a09bb00e986467
```

## 5 Item 6 (post-start collector and verifier): accepted as delivered, with D11 downgraded

- `collect_poststart_my.sh` (`968599a0…`) and `verify_poststart.py` (`cdabd830…`): I have read both in full (recorded in `cl574_cl417_my_prelaunch\NOTES_FULL_READ_CL417_STEP4_part2.md`) and found no path by which the verifier passes when a judged item is wrong.
- P11: do not change the collector. D11 stays as it is and is reported as "a record of 16 named `.pyc` files", not as a test of the bytecode the entry loads. Reason: the collector is read-only and runs after M_Y has started; changing it now needs a new rehearsal and protects nothing before the spend. If a bytecode check is wanted later it can be added while M_Y trains.
- The post-start check is read-only and may be repeated; a FAIL there is reported, never repaired on 241.

## 6 The release

Not released. Two things are still missing, neither of them yours:
1. the lead's two rulings (design 5.3; the release itself with the three operator rules);
2. my reading of the remaining step-4 files (harness scripts and observations, poll4 rehearsal, the scan and scope records of this delivery).

Timing, an estimate from your two readings (179,277 steps at 03:30, 238,981 at 14:04, about 5,650 steps an hour): M_X's remaining 174,719 steps take about 31 hours, so its end is around 11-24 21:00, not before the afternoon. The installer has to be on 241 before then; there is no reason to send it in haste today.

Until the release file: keep poll4 and its waiter running; send nothing to 241 except poll4's probe; do not start `ctl` or any watcher; no signal.

## 7 GPU 1

After M_X ends the estimated free memory is 18,666 MiB against the 16,384 MiB threshold. The rules of CL574 section 5 are unchanged. Whenever you report under them after M_X's end, include the GPU 1 lines of the latest probe, so that the lead can apply operator rule 2. Do not act on the card yourself.

Check discipline v3 and its three application texts stay in force, unchanged:

```text
D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md
e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9
D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md
7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d
D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md
60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185
D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md
d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1
```

A draft of this ruling numbered CL581 (`cl581_cl417_presend_query_accepted\RULING_CL417_PRESEND_QUERY_ACCEPTED.md`) was never sent and is void; the addendum in that folder is valid and is the one cited in section 4.
