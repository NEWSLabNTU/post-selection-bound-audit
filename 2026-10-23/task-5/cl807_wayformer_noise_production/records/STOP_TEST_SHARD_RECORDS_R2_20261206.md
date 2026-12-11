# Stop: local record-module test harness failed twice on the same item (2026-12-06 19:56, session 「CL462 接续」)

Dispatch: `DISPATCH_CL807_S07_S08_GATES_20261206.md` 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b, section 3 (S1, S2, S3, S6 checks).
Rule applied: application note 02 r2, section C, third bullet ("同一项修正后第二次仍不符") and section B item 3 (one rerun only).

## What failed

| Run | Script | Digest | Result | Output file |
|---|---|---|---|---|
| 1 | records/test_cl807_shard_records.py | 6de97d2fae9472a23a08f00059208ed49b421d023c9714abf0bb6e2aa5c89ecf | 14 cases OK, then TypeError at the S1_unregistered_window call: `record_for()` got `wid` twice | TEST_SHARD_RECORDS_RUN1_LOCAL_OUTPUT.txt 931ec5f2d9c60ec27576721816467f22d8afc1be2c390d424d2d3fe83b356f59 |
| 2 (the one rerun) | records/test_cl807_shard_records_r2.py | 083914110680eeb045cf0fb7977b2e874418ae98c2631518dd4a6e931b078a05 | 19 cases OK, then TypeError at the S2_position_differs call: `record_for()` got `position` twice | TEST_SHARD_RECORDS_R2_LOCAL_OUTPUT.txt c5801ef7ff9edc38b73ff08d7ffdf1bf7398acf869bc406b8e2317daf5381d51 |

Both runs were local, on synthetic counters, with the directory fsync replaced by a no-op (Windows cannot fsync a directory; printed in each output). Both temporary directories were removed by the harness (0 left in the scratchpad).

## Cause (raw diagnostic, no verdict)

`def record_for(position, wid, **override)` (r2 line 86) takes the position and window id positionally and also lets a case override them by keyword. Every call, as grep printed it:

```
98:  record_for(position, wid)
194: record_for(position, wid)
205: record_for(5, 'w_foxtrot', ordinal=1)
211: record_for(1, 'w_bravo')
212: record_for(1, 'w_bravo')
217: record_for(2, 'w_charlie')
223: record_for(2, 'w_charlie', ordinal=1)
229: record_for(2, 'w_charlie', position=1)        <- the run-2 failure; the only remaining clash
234: record_for(2, 'w_charlie', identity=dict(IDENTITY, wave_sha256='e' * 64))
240: record_for(3, 'w_delta')
258: record_for(position, wid)
261: record_for(4, 'w_echo')
273: record_for(position, wid)
280: record_for(4, 'w_echo')
```

Run 1's fix (r2) moved the window-id override to a positional argument but left the same mechanism in place for `position`. The failing calls are in the harness; the module `code/cl807_shard_records.py` was not reached by either failing call. Every case that ran gave the expected answer (outputs above).

## Proposed fix (not written, not run; awaiting a ruling)

r3 under a new name: `record_for(position, wid, *, as_position=None, as_wid=None, ...)`, so a case changes the recorded field through a keyword that cannot collide with the positional ones; the S2_position_differs case passes `as_position=1`. Before the run, a static scan of the r3 file (AST, prints every `record_for` call and its keywords) checks that no call passes a keyword that collides. No case dropped, no expected value changed; one run.

## State

- Nothing written on 142 for CL807; no process started. 08 untouched.
- Done locally: `code/run_cl807_s07.py` ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722 (AST check PASS, self-test 4/4 caught); `code/cl807_shard_records.py`.
- Not yet built: acceptance plan, 07 WAVE, bundle, install scripts, S4 harness. These do not depend on this test and could be prepared locally while the ruling is pending.
