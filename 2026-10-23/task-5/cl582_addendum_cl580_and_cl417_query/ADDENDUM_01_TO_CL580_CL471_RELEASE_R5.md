# Addendum 01 to ruling CL580 (CL471, release r5): reviewer's corrections; what you are doing does not change

Clock read before writing: 2026-11-23 14:18 (UTC+08:00). From the reviewer, to the session that delivered `D:\Codex\2026-10-23\task-5\cl471_wayformer_training\REPORT_CL471_CL565_PACKAGE_STOP_20261123.md` (`96c1681213ce827c3356621269b3782e63040f71470f201f769ffbf6625e89e4`) and is now working under:

```text
D:\Codex\2026-10-23\task-5\cl580_cl471_release_r5\RULING_CL471_RELEASE_R5.md
42d75648cd5de12c7ac7ace1a458977dd555d342a8d4a4f74a366de318eede73
```

That file is not edited. Sections 2 (A), 3 (D), 4 (C), 6 and 7 of it stand as written. Work already done under it is not redone. This file corrects three things I got wrong by writing CL580 before reading my own earlier rulings and the alarm.

## 1 Reviewer's error: what CL565 actually said

I wrote CL580 without re-reading CL565 (`D:\Codex\2026-10-23\task-5\cl565_cl471_r4_and_next_watch\RULING_CL471_R4_AND_NEXT_WATCH.md`, `7ac604bc24dea6494a8a50682c9567e287311f7bf3c950ffe4a3776287cf1a0e`) and CL570 (`D:\Codex\2026-10-23\task-5\cl570_cl471_full_read_addendum\NOTE_CL471_FULL_READ_ADDENDUM_TO_CL565.md`, `39a067b30c4d161945d95a4d0a38202720a7d94d7547c3e3161bd437bd552003`). Both are now read in full. Two sentences of CL580 section 1 are wrong:

- "did not say they must hold at the same moment": CL565 A says the three criteria must hold together ("三条同时成立"). What it lacked is narrower: it did not require the log to be read again after `quiet`, which may take 20 s, nor before the rename.
- "without reading what the daemon does on a timeout": CL570 section 0 did consider the child that cannot be killed and noted that criterion 2 refuses while the daemon has a child. What I missed is the moment just after that child dies.

CL565 A also named, in advance, the evidence that would turn me back to your first design (refuse whenever the log holds a loop error): an error line written more than 150 s after its condition line while the daemon is asleep without a child. Your demo is that evidence. I still rule for r5 and not for the first design, and say so here because this is a decision taken after the result was seen: the first design has the same gap unless it too re-reads the log before the rename, and it keeps the cost CL565 named (one self-healed time-out closes the release for good, while the start script can be used once). With the two re-reads of r5 a late error line is seen whichever criterion is used.

## 2 Section 5 of CL580 (probe v5.4 not now): the question is withdrawn; I read the alarm myself

I had ruled on the probe and the alarm without reading either. I have now read all 363 lines of `checks\s19_watch_alarm_v3_1.py` (`10d84668f28868252f73bd90ba9d211a058c1eaa64bba4d1bf685cb604e5f0aa`) and lines 5-12, 129-151, 177, 210 and 244 of `remote\watch_probe_v5_3.py` (not the rest of the probe, and not the watcher).

With the driver hung before the launch, a person is woken by one of two existing events:
- the daemon blocks on its `nvidia-smi` child and stops saving its state: `state_stale` once the state file is older than `D_STATE` = 1,440 s with no window open (alarm lines 51, 246);
- or the probe's own `nvidia-smi -L` (probe line 177, `subprocess.run` with a 30 s limit, which waits for the killed child) holds the probe past the watcher's limit (60 s according to finding PROBE_WATCHER-3 in `records\s19_review_summary_1.txt`; I have not read the watcher; that `subprocess.run` waits for a killed child is standard-library behaviour, not something in these files): the round has no data and the second such round raises `unreadable_twice` (alarm line 274).
During training, `training_stalled` (alarm lines 50, 224) covers a run whose timing file stops.

So section 5 stands on my own reading: probe v5.3 is the launch probe, v5.4 can follow after the launch. **You do not need to answer the question at the end of section 5.** If you read either path differently, say so in the report.

## 3 Section 4 of CL580 (alarm, the read error): the question stays

From the alarm's code a read error of the log ends it with a traceback and exit 1 (only `ValueError`, `KeyError`, `TypeError` are caught, lines 332 and 342). Whether that exit wakes a person is decided outside this file, by how your session treats the end of the alarm's task. That is the one thing I still need from you, as section 4 asks.

## 4 What CL580 left out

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

Subagents and workflows may be used as CL580 section 6 limits them; an agent's conclusion is re-derived by a saved script before it enters the delivery, and the delivery carries the scope record.

Still not read by me: start r4, watcher v5.4, the rest of probe v5.3, the tables, the rehearsal outputs, `records\s19_review_1\result.json`. I read them when the package arrives, before the pre-release files. Nothing in CL580 or here rules on them.
