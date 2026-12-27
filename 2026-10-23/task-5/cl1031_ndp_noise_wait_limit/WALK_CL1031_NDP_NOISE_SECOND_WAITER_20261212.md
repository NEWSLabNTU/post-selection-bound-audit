# WALK CL1031: a second waiting supervisor for the NDPNet noise on 243 GPU0, with a longer wait limit

Scope of this walk: the difference from release CL1017-36 and what consumes it. The difference is one config field, `wait_limit_seconds` (43,200 to 172,800), read at one place, supervisor line 214. The supervisor bytes are the released ones (061bd8ef…). Everything from line 226 on runs with unchanged bytes and unchanged config fields; that part was released by 科研（7） in CL1017-36 and I did not walk it again.

Code read for this walk: `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py` (344 lines, in full) and `REHEARSAL_NDP_NOISE_CL1017_34_R2.py` (86 lines, in full). Server state below is the executor's report or the main chat's relay; I connect to no server.

## Steps in the real order

| Step | What runs, where | Inputs | State left for the next step | Can fail here | If it fails | Exercised by |
|---|---|---|---|---|---|---|
| W0 | Executor, read-only on 243 | `runtime/STARTED` present or not; 07 `exit.txt` present or not; first waiter alive; digests of the deployed supervisor and deployed config | none | STARTED already exists (noise already started); deployed supervisor is not 061bd8ef… | Nothing was changed. STARTED exists: do nothing more, report. Digest differs: stop, report | read-only, nothing to exercise |
| W1 | Executor copies two new files into `/home/thsxw/ndpnet_noise_CL1017_33_a01` under new names, reads their digests back | `CONFIG_NDP_NOISE_CL1031_WAIT172800.json` 5e5ea03a…, `RELEASE_CL1031_NDP_NOISE_WAIT.json` | two new files; no existing file overwritten | digest after copy differs; a file of that name exists | stop, report; nothing started | same copy-and-read-back the executor used for CL1017-36 |
| W2 | Executor starts a second supervisor, detached, console saved to a file | the released supervisor file already on 243, `--config`, `--release`, `--release-sha` | one more idle python process; no GPU context while waiting | wrong argument | process exits at W3; first waiter unaffected | first waiter was started the same way (executor's report) |
| W3 | Second supervisor, lines 199–215: release digest (200), config and supervisor digests against the release (202), all bound files hashed (203), environment (204), window index and slice totals (205–211), `end = now + wait limit` (214) | new release JSON, new config, bound files of the config | `end` in process memory | any assertion | process exits before the loop; nothing written; first waiter unaffected; report | not run by the rehearsal (it imports the module and calls `claim`, `complete`, `confirmed`, `per_arm`, `next_block`, never `execute`). Run once in production by the first waiter with the same bytes except the limit (executor's report) |
| W4 | Both supervisors, lines 216–224, every 120 s: 07 exit receipt (`exact_exit`, lines 31–42), GPU compute apps (218–221), 08 already terminal (222–223) | 07 `exit.txt`, 07 log tail, 07 receipt; `nvidia-smi` | none | 07 exit text or receipt fields differ (AssertionError); 08 terminal before handoff (RuntimeError, line 223) | that supervisor exits; no noise start; report | the branch "07 exit absent" has been polled by the first waiter since the afternoon. The branch after the 07 exit appears has never run: not exercised |
| W4a | First supervisor at its own limit: line 225 `handoff expired` | its `end` (start + 43,200 s) | none; it writes nothing | n/a | this is the expected end of the first waiter, not a failure | not exercised |
| W5 | Whichever supervisor first sees the handoff condition: line 229 creates `STARTED` exclusively (`exclusive`, lines 74–76, mode `xb`), line 230 logs `NDP_NOISE_ARMED` with its release digest | start token path from the config (same in both configs) | `STARTED` holding the release digest of the supervisor that armed | the other supervisor, at its next poll, either (a) sees the 08 worker plus a noise process on the card, so line 220 is false and it keeps waiting until its limit (line 225) or until 08 is terminal (line 223); or (b) sees only the 08 worker (between two noise segments), reaches line 229 and gets `FileExistsError`. In both cases it exits before any claim | none: exactly one supervisor continues; the three endings of the other one (line 223, line 225, `FileExistsError` at 229) are expected | `exclusive` refusing a second creation was exercised in rehearsal #7033 through `claim` (REHEARSAL_DUPLICATE_REFUSED). Line 229 itself: not exercised |
| W6 | The armed supervisor, lines 231–335 | unchanged config fields | as in CL1017-36 | as in CL1017-36 | as in CL1017-36 | not walked again here |

## Waits

| Wait | For what | How long | On expiry | Spent when the wait begins |
|---|---|---|---|---|
| First supervisor | 07 exit receipt and GPU holding only the 08 worker | 43,200 s from its start | RuntimeError `handoff expired`, exit | nothing |
| Second supervisor | the same | 172,800 s from its start | the same | nothing |

Basis of 172,800 s: the wait is for the 07 ledger. Its end was put at about 12-13 01:07 in the afternoon and is now put after the first limit; an estimate that moved by hours within hours cannot bound the wait. The wait has a second, built-in end that does not depend on the limit: once the 08 ledger is terminal before the handoff, line 223 stops the supervisor. 48 hours from tonight ends on the evening of 12-14. If the 07 ledger has not ended by then, something other than speed is wrong and a report is due anyway. I did not derive a tighter number: the only cost of a limit that is too long is one idle python process.

## Shared resources

- 243 GPU0: if any compute process other than the 08 worker is on the card when 07 ends, the condition at line 220 stays false and both supervisors wait to their limits. No noise starts; nothing is damaged. This is unchanged from CL1017-36.
- `/home` and `/mnt/disk1`: checked at admission (lines 303–320), unchanged.

## Attempt state

Units are noise segments; each can be rerun; no truth is read. The start token is created once. Stops before arming (W3, W4) leave no file and can be repeated by a new release. A second supervisor that fails at W3 leaves the first waiter as it was; the outcome is then the same as without this release.

## Stand-in against real

| Thing | Rehearsal #7033 | Real |
|---|---|---|
| `execute()` wait loop and arming | not called | the path this release changes |
| device, predictor | CPU, marker predictor | cuda:0, trained checkpoints |
| segments | two one-window segments | 340 zero and 465 positive segments per seed |

## Rows not exercised

W3 (in rehearsal), W4 after the 07 exit, W4a, W5 at line 229. All lie before any card time is used; a failure there means no noise start and a report. None reads truth, deletes or overwrites.
