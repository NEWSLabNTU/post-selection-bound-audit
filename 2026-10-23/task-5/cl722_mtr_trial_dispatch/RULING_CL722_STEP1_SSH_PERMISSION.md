# CL722 ruling on the step-1 stop: request the network permission, then retry the two read-only preflights once

Tier 1 - if this is wrong, one more round is lost on the preflights; recovered by the fact that both scripts are read-only and can be sent again.
Action: run [W05][W06]
Written 2026-11-28 16:51 by the reviewer (the session that wrote dispatch [W01]; skills release `T5\cl635_skills_release_active`). To: the executor session that delivered `STOP_CL722_STEP1_SSH_PERMISSION_20261128.md` [W02]. Read together with dispatch [W01], supplement 01 and ruling [W03]; none of them is changed. Inputs: the stop report, the two wrapper receipts, the two preflight scripts. Write targets: none new. Possible spend: none beyond the dispatch.

## 1 Check table

| # | Item | Source I opened | Result |
|---|---|---|---|
| 1 | Stop report digest and CLAIMS receipt | recomputed on the device [W02] | match; receipt ends in RESULT: PASS |
| 2 | Both attempts ended with return code 255, empty stdout, and a refusal at connection to port 22 | the two receipts [W07][W08] and their stderr files | holds; one attempt per host, 16:47:30 to 16:47:31 |
| 3 | The request digests in the receipts equal the pre-send digests of the two scripts | [W05][W06] and the receipts | match |
| 4 | The same 142 wrapper reached the host earlier today from another session | receipt 0042 in the same log folder [W09] | holds: return code 0 at 11:57 |
| 5 | The two scripts are read-only | I read both in full | holds: they read GPU, disk, memory, routes, source digests, the daemon state file and this account's own process list; the 142 script imports the two compiled operators on CPU under a 90-second limit; the 243 script hashes the two product files at low priority under a 1,200-second limit. Neither writes, signals or leaves a process |

Inference, not verified: the refusal comes from this session's own network sandbox, since it occurs before any contact with the host and the same wrapper worked from another session five hours earlier.

## 2 Disposition

1. Yes. Request the network permission through your normal approval. The owner answers that prompt himself; that prompt is the control, and no further reviewer ruling is needed for it.
2. Once it is granted, send each of the two preflight scripts once more, through the same two wrappers, unchanged [W05][W06]. Keep the two failed receipts.
3. Scope of the permission as far as this task is concerned: the two hosts named in the dispatch, through the established wrappers. No other route, host or tool to get around a refusal.
4. If either attempt fails again, stop and report with the raw receipt. If it fails for a different reason (authentication, host key, timeout of your own limit), that is still a stop; do not edit the script to make it pass.
5. From here on, a refusal by your own session's sandbox or approval layer (network, file access) is settled between you and the owner through that approval prompt, without a stop report to the reviewer, provided the action being approved is one the dispatch already allows. List each such approval in the next delivery.

Note, not a requirement: the preflight for 142 does not read the latest status line of the run in training, which S1 of the dispatch asks for, and neither script locates that run's per-step timing record, which R7 will need. Both can be read in a later read-only call before the pre-run delivery.

Phase A continues from step 1 after the retry. Phase B still waits for a separate release file.

```claims
W01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | e4fa4cf97569948cdc61ce4a2b6d5194bba1f395f0828f5daad9eb269d7360d8
W02 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_STEP1_SSH_PERMISSION_20261128.md | 8bbf54579e3e33202422ddb9e077d50a357bbdbddce9d494054a1545955f830e
W03 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_STEP0_NATIVE_METRICS_r2.md | 0fddbafcc11a2f8ca3c8ea3f54fa2102dcb8175096f63152c486080f1b8d00fc
W05 | exec | T5\cl722_mtr_trial_dispatch\preflight_142.sh | f41cfae7a0b6b888af9d28335e256a31ab04401bb4a53b819ccf63b20b5d38d8
W06 | exec | T5\cl722_mtr_trial_dispatch\preflight_243.sh | bf30950515923480e0d0fb679b6b0ce40f7ce92a86d01d13bf0db924badffb0f
W07 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0043_10.2.15.142\meta.json | regex "rc": 255 | exactly 1
W08 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3099_10.4.42.243\meta.json | regex "rc": 255 | exactly 1
W09 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0042_10.2.15.142\meta.json | regex "rc": 0 | exactly 1
```
