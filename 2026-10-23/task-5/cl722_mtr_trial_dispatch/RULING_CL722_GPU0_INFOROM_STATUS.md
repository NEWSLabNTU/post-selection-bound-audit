# CL722 ruling on the GPU 0 binding stop: status 14 is this card's standing condition; finish Phase A and deliver the pre-run package

Tier 2 - if this is wrong, the trial starts on a card whose identity, capacity or occupancy was not established, next to a formal run in training; recovered by the three bound checks staying in force and by the separate Phase B release.
Action: run [G05]
Written 2026-11-28 23:34 by the reviewer (the session that wrote dispatch [G01]; skills release `T5\cl635_skills_release_active`). To: the executor session that delivered `STOP_CL722_TRIAL_BINDING_GPU0_R2_20261128.md` [G02]. Read together with the dispatch and the earlier rulings; none is changed. Inputs: the stop report, the receiver readback, the relay ledger, receipt 0060 and earlier receipts of the same wrapper. Write targets: none new. Possible spend: as in the dispatch.

## 1 Check table

| # | Item | Source I opened | Result |
|---|---|---|---|
| 1 | Stop report digest and CLAIMS receipt | recomputed on the device [G02] | match; receipt ends in RESULT: PASS |
| 2 | Transfer complete: both whole-file digests on 142 equal the build receipt | receiver readback [G03] against the dispatch's receipt values | both equal; byte counts equal |
| 3 | 117 chunks certified | relay ledger, counted by script [G04] | 117 |
| 4 | The training run after the transfer | receiver readback [G03] | same run identity and process number as your 16:56 reading, state running, on GPU 1; this is your reading |
| 5 | What `nvidia-smi -i 0` returned | receipt 0060, whole output [G06] | status 14 with one warning line naming the bus address of GPU 0; the same output shows the bound MIG instance, 1 MiB of 40,443 MiB used, no process on GPU 0, and the training process on GPU 1 |
| 6 | Whether that warning is new | earlier receipts of the same wrapper [G07][G08] | not new: the identical line is in receipt 0001 of 2026-11-22 and in receipt 0039 of this morning. One formal Wayformer seed trained 150 epochs on this instance in between |
| 7 | Direct-route probe and agent clean-up | clean-up receipt, three lines | the system agent service is stopped and disabled, no agent process, no task socket; the probe itself timed out on the 243-to-142 connection, which is your reading |

Not gated here: the review copy of the pre-run package, the trial scripts, the memory bounds. They are gated with the pre-run delivery.

## 2 Disposition

1. The stop was correct: a guard refused and you did not go round it. The cause is now identified. Status 14 with that warning line is the standing condition of this card under this driver, not a change in its state and not a refusal by the card.
2. This is your own guard misreading a known status, so the correction is yours under section E: new file, reason first, one rerun, both outputs kept. What the corrected guard must still establish, each from output it has validated, is unchanged: the MIG UUID equals the one bound in the dispatch; the instance is idle with no compute process of anyone; its memory total is read and recorded.
3. The guard may accept status 14 from that one command when the warning line names the bus address of GPU 0 and nothing else is reported. Any other non-zero status, any other warning, or the same warning on the other card is a stop. Record the status and the warning text in the input plan so that the Phase B scripts check for the same condition and no other.
4. Then finish Phase A: generate the input plan, run the optional smoke if you still want it, and deliver the pre-run package described in dispatch section 2, step 8. Phase B waits for the release file.
5. The pinned public key file left in your directory on 243 stays where it is; list it in the delivery.

```claims
G01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | e4fa4cf97569948cdc61ce4a2b6d5194bba1f395f0828f5daad9eb269d7360d8
G02 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_TRIAL_BINDING_GPU0_R2_20261128.md | 48dedb3f818c98874d634f07a6e3fb1f886575898b9d0045abedadb67203e080
G03 | sha | T5\cl722_mtr_trial_dispatch\completed_relay_readback_20261128.json | 6a089e786b1c22cbbbed955e3b2b50cfd248bea7fccf3b8b97c074ab65c66493
G04 | output | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | regex "event": "chunk_verified" | exactly 117
G05 | exec | T5\cl722_mtr_trial_dispatch\trial_guard.py | e77dc41c687bf796d6198cb8e5750fa6247c3ce6fc4aa7ad141a7cea3d9812a3
G06 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0060_10.2.15.142\stdout.txt | regex WARNING: infoROM is corrupted at gpu 0000:01:00\.0 | exactly 1
G07 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0001_10.2.15.142\stdout.txt | regex WARNING: infoROM is corrupted at gpu 0000:01:00\.0 | exactly 1
G08 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0039_10.2.15.142\stdout.txt | regex WARNING: infoROM is corrupted at gpu 0000:01:00\.0 | exactly 1
```
