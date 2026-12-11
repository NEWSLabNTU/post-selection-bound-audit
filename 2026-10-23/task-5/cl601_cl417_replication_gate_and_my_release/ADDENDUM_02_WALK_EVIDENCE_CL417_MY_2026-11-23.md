# Addendum 02 to the pre-launch walk and evidence inventory of CL417 M_Y

Clock read before writing: 2026-11-23 19:03 (UTC+08:00). Reviewer. Adds to, and does not replace:

```text
D:\Codex\2026-10-23\task-5\cl574_cl417_my_prelaunch\WALK_CL417_MY_2026-11-23.md
2bf36c61f9327ae7e932386ff9a38ddad440d7fbcf3f714f82aec3f61d0d5d38
D:\Codex\2026-10-23\task-5\cl574_cl417_my_prelaunch\EVIDENCE_CL417_MY_2026-11-23.md
c41155a2b88cba6f318dd6ca363f520ad4cf325e9586905a7b7a333d7c8f4b20
D:\Codex\2026-10-23\task-5\cl581_cl417_presend_query_accepted\ADDENDUM_01_WALK_EVIDENCE_CL417_MY_2026-11-23.md
ee034b884f305045e8020b6a23d7dc6216a972628f60160ff2a09bb00e986467
```

Sources of this addendum: my reading record `D:\Codex\2026-10-23\task-5\cl588_cl417_owed_reading\NOTES_FULL_READ_CL417_STEP4_part4.md` (`a53e87e7cc60a40455beac19a15a1ee6a6ad7b0ad86dfa75ced50390ae2d05d0`) and my gate record of the replication result, in this folder.

## A Walk: rows that change

| Step | Exercised by (updated) |
|---|---|
| Installer on 241 | Real bytes, through `bash -s` as it will be sent, in the local harness (136 cases). Not exercised: the real `nvidia-smi`, `pgrep` and file system of 241; covered by the read-only query of 13:59 (19 of 19 expectations met). |
| Watcher v4 waiting for M_X's end, the gate on `terminal.json` | Real source in process, real job `finish()`/`main()` writing the record, every state the job's source can write (listed by the driver's own syntax-tree walk of the job). Not exercised: real waiting time. |
| Start checks b2/b3 and their stop by signal | Stand-in job in the harness (`os.kill` recorded, not sent). Real precedent: M_X's b1 on 11-20, whose 64 step rows are now shown bit-identical to M_X v2's first 64. |
| Arm start script, steps 1-6b | Real bytes at their 241 paths; `diag_init.py`, torch and the job are stand-ins. Real precedent for the rebuild: 11-22 on 241 (54 checks PASS). Step 6b repeats it for M_Y on the day and stops on any difference. |
| Job card gate and the entry | Not exercised locally (stand-in job). Real precedent: the same job and entry bytes started M_X three times on 241. |
| Post-start collector and verifier | Verifier rehearsed on a synthetic output (206 cases); the collector's commands ran on M_X v2's real files (v31). First real use is M_Y. |

No row after the first spend is "not exercised" without a real precedent on 241 or a stop-on-difference check in the script itself.

## B Evidence: rows that change

| Needed by | Evidence | Written by | Exists only at | Compared by | Status |
|---|---|---|---|---|---|
| Frozen design line 116, "另核实际初始化" (M_X) | Initial weights of M_X at its start | Nothing in the `train` flow (`train_entry.py:845, 931`) | Before M_X's first step, 11-21 | — | **Not obtainable as a direct measurement.** Replaced by two measurements and one stated inference: (1) three launches of M_X's configuration are bit-identical in seeded states, data order, every step's loss and learning-rate bytes over 16,478 steps and the full state at epochs 1-3 (CL587 result, raw output `cfcfe3a27dee66b89e35671ed9f5d20aee302c935dd90516bd3e512eb308b567`); (2) their seeded states equal those of the 11-22 CPU rebuild, which gives identical parameter bytes for M_X, M_Y and seed 2; inference: M_X's actual initial weights are the rebuilt ones. Needs the lead's confirmation (release file, section 3). |
| Same clause (M_Y) | M_Y's rebuilt initial state on the day; its seeded event | Arm start script step 6b (`prestart/rebuild/nocuda/initial_model_state.pt`); entry `seeded` event | Kept by the run | Verifier checks D10 and D7s after the start | Kept by the run |
| Same clause, replication for M_Y | Step and exposure rows of M_Y's start check and of M_Y's formal run | Entry (`train_entry.py:515-522`, `entry_samples.py:198-200`) | Kept by the run | A variant of the CL587 script with only the run table changed, sent once after the post-start check passes (release file, section 4) | Kept by the run; comparison to be built |
| Design line 116, data order | `shuffle_trace`, exposure rows | Entry | Kept by the run | Verifier D8; replication E2/E4 | Kept by the run |

## C Shared resources (unchanged in substance, one number updated)

GPU 1 of 241: 25,065 MiB used at 18:50:20 (executor's reading), M_X's entry 10,258 MiB of it. Estimated free once M_X ends: about 17,800 MiB, against the 16,384 MiB the watcher requires. The margin is about 1,400 MiB and depends on other accounts. This is not protected by a threshold of ours: if the card does not qualify, the watcher waits and nothing starts, and operator rule 2 has a person look when M_X ends.
