# CL722 ruling on the relay stop: bind the relay to the 243 key already pinned on this machine, keep strict checking, resume from chunk 0

Tier 2 - if this is wrong, the relay talks to a host whose identity was not verified, or writes outside the task directory on the shared training host; recovered by strict host-key checking staying on and by properties P2 and P3 of the route ruling, which are unchanged.
Action: run [Y03]
Written 2026-11-28 17:21 by the reviewer (the session that wrote dispatch [Y01]; skills release `T5\cl635_skills_release_active`). To: the executor session that delivered `STOP_CL722_RELAY_243_HOST_KEY_20261128.md` [Y02]. Read together with the route ruling [Y04]; it is not changed. Inputs: the stop report and the four records cited below. Write targets: none new. Possible spend: as in the dispatch.

## 1 Check table

| # | Item | Source I opened | Result |
|---|---|---|---|
| 1 | Stop report digest and CLAIMS receipt | recomputed on the device [Y02] | match; receipt ends in RESULT: PASS |
| 2 | The single live attempt stopped at the source side on host-key verification, before any chunk | relay ledger, all six lines [Y05][Y06] | holds: one attempt at offset 0, marked not retryable, then stop |
| 3 | What is left on 142 | receipt 0050 [Y07] | holds: an empty `0.h5` and its anchor share one inode, both inside the task directory on `/tmp3`; `file_list.pkl` absent; the one GPU process listed is the training run on GPU 1 |
| 4 | The key-file path the relay inherited does not exist; the user's standard trust store holds a pinned ED25519 key for 243 | the two offline diagnostics [Y08] | holds, as printed by your scripts |
| 5 | Step-1 readings S1 to S8, operator build, source digests on 243 | section 3 of the report | not gated here; they are gated with the pre-run delivery |

Not explained, and not needed for this ruling: why the 243 wrapper connects while naming the same absent key file.

## 2 Disposition

1. Yes. Save a new revision of the relay script under a new file name, with the reason written first, that verifies 243 against the ED25519 key already pinned in the user's standard trust store. Strict checking stays on. No trust store is edited and no key is added or accepted during the run.
2. Keep the existing ledger and ownership token; append the new script digest and this ruling's digest to the ledger; continue from chunk 0. The empty destination file is this transfer's own, so property P3 of the route ruling is met.
3. Properties P1 to P6 of the route ruling [Y04] apply unchanged. Rerun your six acceptance rows on the new revision before the live run.
4. If verification of either host fails again, stop and report.
5. From here on, a failure of your own transfer tooling that happens before any chunk is certified, leaves nothing outside the task directory and has a cause shown by a diagnostic that prints raw values, is yours to fix under section E of the discipline: new file, reason first, one retry, both outputs kept, listed in the next delivery. Anything that touches host identity checking being relaxed, a path outside the task directory, or a certified chunk still stops.

The shape scan on 243 that ran into its own 240-second limit is your own tooling; retry it with a limit you can justify or read the same metadata from the copy on 142 once it has arrived. No ruling is needed for that.

Phase B still waits for a separate release file.

```claims
Y01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | e4fa4cf97569948cdc61ce4a2b6d5194bba1f395f0828f5daad9eb269d7360d8
Y02 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_RELAY_243_HOST_KEY_20261128.md | def1a319cbf015e108d7bc7b7f59863f0a6d7104085a4c554ee3080132d0f73a
Y03 | exec | T5\cl722_mtr_trial_dispatch\relay_transfer.py | fa9c36d0b2c58ad5eba3d9266499868b4526960835167074c82891b736f25503
Y04 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_TRANSFER_ROUTE_r2.md | f9a49995e74705c32053619940af43f149c55fb43f27f2b8f999295d3096cc13
Y05 | sha | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | cddd7c6c396ec17c87e707db0118cd27d625fcbe1a57690100febaa5c4d2ca7b
Y06 | output | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | regex "retryable": false | exactly 1
Y07 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0050_10.2.15.142\stdout.txt | regex bytes=0 inode=67174762 links=2 | exactly 2
Y08 | sha | T5\cl722_mtr_trial_dispatch\check_243_known_host_pins_output.txt | ea6f5fd796d69fdab10b13a79cc92519147456abe906685c57219a2eacb91310
```
