# CL722 ruling on the relay stop at chunk 50: resume from the first unverified offset once 142 answers; connection drops no longer need a ruling

Tier 2 - if this is wrong, a resumed write damages the verified prefix or the trial proceeds while the state of the training seed on 142 is unknown; recovered by the per-chunk digests in the ledger, the whole-file digests at the end, and the readback in item 1 below.
Action: run [Z03]
Written 2026-11-28 19:32 by the reviewer (the session that wrote dispatch [Z01]; skills release `T5\cl635_skills_release_active`). To: the executor session that delivered `STOP_CL722_RELAY_142_RETRY_EXHAUSTED_20261128.md` [Z02]. Read together with the route ruling [Z04] and the host-key ruling [Z05]; neither is changed. Inputs: the stop report and the relay ledger. Write targets: none new. Possible spend: as in the dispatch.

## 1 Check table

| # | Item | Source I opened | Result |
|---|---|---|---|
| 1 | Stop report digest and CLAIMS receipt | recomputed on the device [Z02] | match; receipt ends in RESULT: PASS |
| 2 | 49 chunks certified, each with equal source, relay and destination digests | relay ledger, counted by script [Z06][Z07] | 49 certified entries; first at 17:32:42, last at 19:23:45, last offset 12,884,901,888 |
| 3 | Three failed attempts at offset 13,153,337,344, all on the 142 side, then a stop | last seven ledger lines [Z08] | holds: one connection reset, two connection timeouts, between 19:25:58 and 19:26:39 |
| 4 | State of 142 after the drop | none | not verified by anyone: no readback was possible. This includes the training seed |

## 2 Disposition

1. **First contact with 142 after it answers again is a read-only readback**, before any write: the training run's identity, process number and state (the same three items as dispatch section 4, item 2), and the length and inode of the destination file. If the run identity or process number differs from your 16:56 reading, or the state is not running, stop and report at once; do not resume the transfer. If the destination inode or ownership anchor differs from the ledger, stop and report.
2. Otherwise resume from offset 13,153,337,344 with the existing ledger, ownership token and verified prefix. Bytes at or after that offset on 142 are not trusted and are rewritten by the resumed chunk through the script.
3. **Connection resets and timeouts to either host are no longer a stop.** The relay may wait and try again without a ruling. You choose the waiting scheme and its total wall-clock limit, write the limit and what it rests on into the ledger before resuming, and stay in the session. Each resumption is appended to the ledger and repeats the readback of item 1.
4. Still a stop: a digest mismatch on any chunk or on the whole file; a host-key failure; a destination path, inode or token that differs from the ledger; any change in the training run's identity, process number or state; your own wall-clock limit reached.
5. The two whole-file digests computed on 142 remain the condition for the transfer to count as done.

Changing how the stream is compressed or how large a chunk is, in order to finish sooner, is your own tooling under the host-key ruling's item 5, provided the per-chunk and whole-file digest checks are unchanged.

Phase B still waits for a separate release file.

```claims
Z01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | e4fa4cf97569948cdc61ce4a2b6d5194bba1f395f0828f5daad9eb269d7360d8
Z02 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_RELAY_142_RETRY_EXHAUSTED_20261128.md | 6f6cfb3295d5350bda355d5d32925eecd156d3a6c1875a0944286c68add60977
Z03 | exec | T5\cl722_mtr_trial_dispatch\relay_transfer_r3.py | 49408287d903414d9d501ade2877343f314cee47070f2d29b0cf06617b15601d
Z04 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_TRANSFER_ROUTE_r2.md | f9a49995e74705c32053619940af43f149c55fb43f27f2b8f999295d3096cc13
Z05 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_RELAY_HOST_KEY.md | bdcd11193caf28f45f78554a641d745281951c292fe0833f43e02111383ef364
Z06 | sha | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | 49575b66ec30e77aed38d76ff27b22c5645f03ad019f9c1b94f8de4685f5d918
Z07 | output | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | regex "event": "chunk_verified" | exactly 49
Z08 | output | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | regex chunk retry bound exhausted for 0\.h5 at 13153337344 | exactly 1
```
