# CL851 pre-send review of PACKET_CL851_REV12_CAPACITY_r3.md + APPENDIX_A_CL851.md — verdict: REVISE (not sent)

Written 2026-12-01 by the Claude Code executor session (the one that delivered `REPORT_CL839_FABLE.md`) for `DISPATCH_CL851_FABLE_PRESEND_AND_CALL.md` (sha256 21cd13350fa645ed38d5ac8027f70c823115a198003756c1c2663fc2c9acddab).

- Packet r3: sha256 88404070cef6f8d8f2a09458994c19281eb555069d8c8b3719f3b1549e32c75c.
- Appendix A: sha256 9e78c936100dc4cd3c07f7e79d9208a07dccf97b0358acdf9cd13001fd477a6f.

Per the dispatch's access block I read only these two files. I did not open `cl286_truth.py` or any other source, so I could not check the appendix excerpts against the original file.

**Verdict: REVISE.** The appendix leaves out the code for several write and acknowledgement steps that question 1 (the core question) and question 4 depend on. The respondent would have to guess exactly the behaviour being asked about. Under dispatch §1 I stopped: **no API call was made**, and neither text was changed.

Probe output: `records\check_packet_cl851.py` (sha256 5c813390e403eb1e6edcb65167eda55905e627bd0d0e5680f0fd1fb455d61167, the same after the run), output in `records\check_packet_cl851.stdout.txt`. See the note in section 4 about one false OK.

## 1 Missing facts (substantive)

Q1 asks for every path where an environment failure (capacity, write failure, kill, desktop disconnect) before or after a label read leaves a run that cannot resume, or a spent access unrecorded. The appendix shows the callers but not the callees on those paths. None of the following has its definition in the appendix (probe lines `PROBE …: definition in appendix False`).

| # | Missing | Why it matters for the questions | Where to add it from |
|---|---|---|---|
| G1 | `write_json` | It writes `<role>.draft.json` (line 736), the first evidence that a role is about to open. Whether it is atomic and fsynced, and whether a full disk can leave a truncated draft, decides whether a capacity failure **before** the open becomes "possibly opened, never reopen" (lines 242–247, 1023–1024). This is the central Q1/Q2 case for property 1. | `cl286_truth.py` rev 11 (eacdf274…), its definition |
| G2 | `Access` (constructor, opened marker, `finish`, `close`) | It writes `<role>.opened.json` and performs the actual H5 open (lines 737–738, 745, 755). The order of "write marker" versus "open file", and how the marker is written, decide `access_uncertain` (lines 839–846) under ENOSPC or a kill. | Same file, the `Access` class |
| G3 | `persist_raw_gains` | A capacity- and write-dependent step after the read for A roles (line 771). Its failure turns a completed read into `stopped` (lines 772–773). Property 2 says the gains NPZ records `not_written` instead, but the current behaviour is not shown, so Q1 and Q3 cannot be checked against it. | Same file |
| G4 | `cross_transaction`, plus the main flow after line 1062 (report and publication) | The parent's label-free CL168 step runs between role pairs (line 1059) and writes products. A capacity or write failure there falls between spent roles, a Q1 path, and properties 1 and 2 do not cover it. F4a needs "the report and publication records exist", but that code is not shown. | Same file: `cross_transaction`; `run_truth_stage` from line 1063 to the end |
| G5 | The `journal` callable and desktop transport (`FileJournal` beyond `exchange`, `validate_ack`, how `.ack.json` arrives) | Q1 names "desktop disconnect". Lines 1036–1041 depend on how `journal(receipt)` writes and returns, and on what the remote ack writer does on a full disk. | Same file: `FileJournal`, `validate_ack`, and the transport section |
| G6 | The value of `cfg['free_bytes']` and its relation to "1 TB"; whether the run directory and DATA are one filesystem with one line or two | The packet speaks of one 1 TB line on `/home`. The property text (appendix line 499) speaks of "两条容量线" (two capacity lines), and the code compares both the run directory (lines 1000, 1011) and DATA (line 104) against the same `cfg['free_bytes']`. Q3 cannot be weighed without the actual numbers and layout. | The frozen config or bindings that hold `free_bytes`; spec supplement 01 line 16 (cited in N01) |
| G7 | Scale of B: the bytes in the three continuation records at full scale (8 shares × all windows), or at least the window count | Q3 asks whether a bounded completion write is a reasonable compromise against the 1 TB rule. Whether B is kilobytes or gigabytes decides the answer. | The existing synthetic full-scale rehearsal output, or the window count of the dev roster |

Minor:

- `save_new`, `no_role_attempt`, `startup_lock`, `reconcile_launch`, `starter_present`, `recover_role_result` and `verify_products` are also undefined in the appendix. They matter less, but `save_new` (the stop report, line 447) and `recover_role_result` (the resume branch, line 1045) bear on Q1.
- The packet does not say how a continuation is started: who passes `continuing=True`, and what the owner's consent step is. Property 1 assumes it.

## 2 Lean

No lean of substance.

- Q3's "比如开访前预留" ("for example, reserving space before the open") offers one alternative by name. That is mild; it is phrased as an example and asks for the costs of each.
- Q1 and Q2 ask whether failure paths exist. That presupposes the search, not the answer. Fine.

## 3 What a revision needs (for the reviewer; I changed nothing)

1. Extend appendix part 1 with the definitions in G1–G5. It should be generated by the same build script, verbatim with line numbers, so the "script-extracted, verbatim" claim still holds.
2. Add the facts in G6 and G7 to the packet, with sources.
3. Optional: the minor items in section 1.

## 4 Notes on my probe

- The probe line "cfg free_bytes value given … OK" is a **false positive in my own regex**. The follow-up grep (session record) shows `free_bytes` only as `cfg['free_bytes']` in comparisons (appendix lines 73, 431, 442), and no value anywhere in either file. G6 is therefore a real gap. Under discipline E this is my own tool: I report it here and did not rerun or edit the probe.
- Not compared: whether the appendix excerpts match `cl286_truth.py` rev 11 byte for byte. The dispatch's access list does not allow opening it.
