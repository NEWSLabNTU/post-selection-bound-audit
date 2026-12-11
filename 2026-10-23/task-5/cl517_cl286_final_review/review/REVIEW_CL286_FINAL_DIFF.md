# CL517: cross-family final-diff review of the CL286 truth-stage package

Written 2026-11-22, finished about 22:29 (UTC+08:00; clock read by script at 22:24:36 and 22:28:37). Reviewer: a new Claude Code session (Claude family; the package was written by a Codex session). Read-only: no file in the packet was edited, no server was contacted, nothing in the package was run. I did not open `SEALED_JUDGEMENT_CL286_FINAL_DIFF.md`, `GATE_CL286_FINAL_REPORT.md` or `DEV_TRUTH_ACCESS_LOG.md`.

What this serves: the truth stage decides which registered sentence of registration section 5 is written about whether 0.1 m content-free translations reproduce H (N1/N1b) and how much of each seed's own excess survives a 0.1 m retest (N2). The package has 15 accesses and one run directory to do it with.

**Result in one paragraph.** The seven changed functions do not alter truth-mode numerics, windows, opens, receipts, paths or return codes. I found no path that opens the H5 twice for one role. I found one defect outside the diff that I judge necessary to fix before the truth run: after the first CL168 step the truth-stage parent keeps a changed `sys.path`, and the next role child (B2) will fail its import-identity check, ending the run as `failed` with five accesses spent and no way to continue under the same freeze (finding A1). It is the same mechanism the executor fixed in `module_identity` during revision 07; neither the 241 rehearsal nor the tests can show it. Three further items need an operator precondition or a paperwork step, not a package change (A2, B1–B3). For a lost controller, a read-only watch outside the package is enough.

## 1 Packet digest check

`review\verify_packet_sha.py`: 79 listed, 79 match, 0 mismatch, 0 missing. SHA-256 of `PACKET_SHA256SUMS.txt` itself: `7cd63a62406c892acfd748a8f2370e566c3890be90f59a5f8ed893f5d74fc34a`. Prompt SHA matched the value given (`6e3e252c…cb4a`).

Two files exist under `amendment04\` and are not in the sums file: `vendor\cl168_cross.py`, `vendor\wrap_cl168.py`. Their digests equal `config.json` lines 38–39 (`review\hash_local_bound_code.py`).

## 2 Findings

"Verified" means I read the lines named. "Inferred" means the code path is verified but a premise about 241, the real log or real data is not.

### (a) Would spend an access without a usable result, or open the H5 more often than authorised

**A1. The truth-stage parent leaves `sys.path` changed after CL168; the next role child fails. Necessary before the truth run.**

- `cl286_truth.py:958` calls `cross_transaction` in the parent process after C1 is acknowledged; `:863` calls `roles.cross`.
- `cl286_roles.py:332–338`: `Roles.cross` loads the CL168 copy of `reference_predictors`, runs `self.W.main(argv)` with `--scorer-dir` = `paths['cross_scorer']` (`:324`), and in `finally` restores only `sys.modules['reference_predictors']`. It does not restore `sys.path`.
- The wrapper runs the original in the same process (`vendor\wrap_cl168.py:124`, `:147`). There `vendor\cl168_cross.py:450–451` runs `SC.load_ego_scorer(a.scorer_dir)`; the bound `cl131\scoring.py:36–37` does `sys.path.insert(0, directory)` when the directory is not yet on the path. The parent's path now starts with `/home/thsxw/cl131/cl168_cross_seed/cl100_f3_scorer` (`config.json:15`), ahead of `/home/thsxw/cl131/cl151_scoring/cl100_f3_scorer` (`config.json:16`) that `Roles.__init__` put there (`cl286_roles.py:35`).
- The next role is B2 (`cl286_truth.py:951–952`), started by `child_role` with the `spawn` method (`:701–704`). A spawned child takes the parent's `sys.path`.
- In the child, `run_role` builds `Roles` (`cl286_truth.py:641`). `load_ego_scorer(paths['scorer'])` finds its directory already on the path and inserts nothing; `ego_scorer.py:20` does `import reference_predictors`, which now resolves to the CL168 copy; `cl286_roles.py:37` then raises `resolved import differs`.
- Consequence: B2 ends `stopped` with `opens` 0 before its draft (`cl286_truth.py:641` precedes `:659`); the parent raises (`:941–942`); terminal status `failed` (`:439`). A failed run cannot be continued (`:327–329`), and B2's `actual.json` is not `completed` (`:322–326`). Spent by then: A1, A2, A3, B1, C1. Their results are persisted, but recovery requires the same freeze (`:920–921`), and that freeze can never get past this point. Even after a hypothetical continue, each new generation would get exactly one more pair before the same failure.
- Why nothing showed it: in the 241 rehearsal each kind ran in its own child and CL168 was the last one (`cl286_preflight.py:622–626`, `:582–589`), so no role was spawned from a parent that had run the cross step. In the tests the two scorer directories are the same path (`tests\fixture.py:114–115`), so the identity check passes whatever the order.
- This is the mechanism the executor met and fixed for `module_identity` only (diff lines 55 and 63; report line 166: "h 的 fresh spawn 误导入 CL168 reference_predictors"; `CHANGELOG_REV07.md:7`).
- Verified from code: every step above. Not verified by me: that the two scorer directories are distinct real paths on 241 (a symlink would make `resolve()` equal). The executor's revision-07 incident on 241 is evidence that they are.
- Smallest fix: save `sys.path` before the cross call and restore it in the `finally`, the same two lines as the `module_identity` fix. Either at `cl286_roles.py:333–338`, or around `cl286_truth.py:863`. `cl286_roles.py` is on the amendment-04 "do not change" list (dispatch line 41), so the placement needs your ruling. Because my finding comes from reading, confirm it first with one truth-free probe on 241 of the shape the executor already has (`IMPORT_SPAWN_PROBE.json`): parent builds `Roles`, calls `SC.load_ego_scorer(paths['cross_scorer'])`, then spawns a child that builds `Roles`.

**A2. The 1 TB free-space refusal is also applied after the access. Necessary as an operator precondition; no package change needed.**

- `cl286_truth.py:104–105` refuses to persist the continuation payload when free space on the DATA root is below `cfg['free_bytes']` = 1,000,000,000,000 (`config.json:93`). It runs at `:692`, after the read and close (`:660–680`).
- On refusal the receipt becomes `stopped` (`:694`); for an A role the scalar result is not written (the raise at `:105` precedes `:107`) and the parent discards it (`:941–942`). The access is spent with no result. For B/C the products exist but the run is `failed`.
- The pre-access guards use the same line (`:903–904`, `:914–915`), so the exposure is a drop below 1 TB during one role: 4,427 s for A1, 1,143 s for B1, 1,622 s for C1 in the rehearsal (report lines 71–73). A drop between roles stops the run before the next open, but as `failed`, which cannot continue.
- `paths.run` and `paths.data` are both under `/home/thsxw/cl131` (`config.json:3–4`); that they share a filesystem is inferred.
- Verified from code. Likelihood not assessable: the current free space and what else writes there are not in the packet.
- Smallest fix: before launch, record `df` for that filesystem and require a margin above 1 TB that covers what other jobs can write over the whole run; watch it read-only. The 1 TB line itself is fixed by dispatch line 44 and I do not propose changing it.

**A3. A1's whole-file digest is first checked inside the access. Minor.**

- `cl286_runtime.py:150–158`: the open is counted (`:150`), the marker written (`:153`), then the digest is computed and compared. A mismatch or read error leaves A1 spent with 0 gets and stops the run. This is what SPEC section 6 specifies (`SPEC_CL286_v0_3.md:131`).
- No truth-free check precedes it: `cl286_runtime.py:26` refuses any `.h5` path, and preflight step a only stats the file (`cl286_preflight.py:459–461`). The expected value in `config.json:85` appears once in the SPEC (search), so the two agree.
- Smallest fix: none in the package. Before launch compare the file's size and mtime with step a's evidence and with the last logged access that measured `ab698b23…`.

**H5 opened more often than authorised:** I found no such path (see question 4).

### (b) A written number, entry or reading would disagree with the registration, the specification or the release procedure

**B1. The release procedure pins the last-reviewed bytes, not the final candidate. Necessary before the freeze.**

- `RELEASE_PROCEDURE_AMENDMENT_04.md:22, 23, 26` list `bc8f67c7…`, `52aad52a…`, `a79f3f53…` for controller, preflight and truth. The final candidate is `b9c95f82…`, `86f7af12…`, `b741787d…` (`review\hash_local_bound_code.py`: 3 of 14 members differ, 11 the same).
- The build, verify and post-install commands (`:40`, `:41`, `:462`) pin `--snapshot-sha cc0cb963…`, the old source snapshot; the builder refuses any changed member (`:44`).
- Verified by script. Smallest fix: a new source snapshot of the final candidate and a superseding procedure file (new name) carrying the three final digests and the new snapshot digest.

**B2. Entry numbering has not been shown against the real log by this candidate. Necessary check, no package change.**

- `cl286_controller.py:44–48` takes the last header matching `^##\s*第\s*(\d+)\s*条`; `:100` numbers the new entry from it and `:55` writes "上条 N−1". If the newest real entries use a header that this pattern does not match, CL286 would number from an older entry without any error. SPEC `:145` requires numbering from the current last entry.
- The rehearsal's desktop side used an isolated synthetic log (report lines 62, 65, 97: `17cdd0cb…` against the formal `017709bb…`). Other tasks added 3,473 bytes to the formal log during that window (report lines 91, 96).
- Inferred: I may not open the log. Smallest fix: in the production preflight the controller records `last` in `access_start.json` (`cl286_controller.py:354–359`); compare that number with the log's true last entry before approving the truth run.

**B3. Bytes appended to the formal log by anyone else during the run can stop every later acknowledgement. Necessary operator rule, no package change.**

- In truth mode `append_receipt` runs for every receipt on every poll, before the "already confirmed" skip (`cl286_controller.py:495`, then `:500–503`). For an entry already present it calls `existing_receipt` (`:102–108`), which requires the bytes from that entry's header to the next header or end of file to equal the regenerated entry exactly (`:65–76`). A section starts at the newline before `##` (`:65`).
- So an entry of another task appended directly after a CL286 entry without a blank line first, or any line that is not a numbered header, makes every later poll and every attach raise `same receipt key has different authoritative content`. The controller can then never acknowledge the next receipt; the run ends `ack_timeout` after the next access, and continuation is blocked until that acknowledgement exists (`cl286_truth.py:330–334`), which would need an edit of the log.
- A whole-file rewrite by another tool that drops a just-appended entry fails closed the same way (`cl286_controller.py:109–110`, `:176–179`).
- No test puts a non-CL286 entry after a CL286 entry (search of `tests\`: the only foreign-bytes case is the torn tail at `revision01.py:48`).
- Verified from code; that another writer will append in that form is inferred. SPEC `:145` expects others to append, and the code handles the numbering under its lock but not this.
- Smallest fix: from truth launch until the fifteenth acknowledgement nobody else writes to `DEV_TRUTH_ACCESS_LOG.md`.

**Readings.** I spot-checked `cl286_analysis.py:169–201` against registration section 5 (`:88–101`) and found no disagreement; that file is not in the diff and I did not re-derive its numerics.

### (c) A check that cannot fail, or a truth-mode line never executed by any test

- **C1 (necessary, same item as A1).** A role child spawned after a parent-side cross step with two distinct scorer directories is executed by no test and no rehearsal (`tests\fixture.py:114–115`; `cl286_preflight.py:622–626`).
- **C2 (minor).** The truth acknowledgement branch (`cl286_controller.py:492–496`, `:570–572`, `:642–644`) has never run on Windows with the native `exclusive_writer` (`:22–41`) and a real SSH. The lifecycle tests replace the writer with a Linux `flock` (`tests\controller_fixture_entry.py:15–21`) and SSH with a stub; the native Windows tests call `append_receipt`, `inspect_journal` and `append_success` directly on disposable journals (`tests\windows_journal.py:26`, `tests\m5_windows.py:32, 53, 57, 64`); the 241 rehearsal took the preflight branch (`:483–491`). Each piece is covered separately.
- **C3 (minor).** `cl286_truth.py:879–884` runs only when `create_roles is Roles`; every test passes a fixture class (`tests\fixture_entry.py:69–71`). The same checks ran in preflight (`cl286_preflight.py:443–446`).
- **C4 (minor).** The real digest loop `cl286_runtime.py:164–174` has only run on a 32-integer toy file (`cl286_preflight.py:243–262`), so one iteration.
- **C5 (minor).** The packet holds no test results for the final bytes of `cl286_truth.py`; the report says the desktop suite was not re-run (line 164). By reading the diff, the `synthetic_root=None` path used in truth mode is byte-identical to the reviewed one.
- **C6 (minor).** `cl286_controller.py:431–432` cannot be true: it needs a counter of at least 10^24.

### (d) Anything else

1. Report line 202 cites `cl286_controller.py:488` for the idempotent append; that line is in the preflight branch. The truth append is `:495`.
2. Report line 200, "只接受匹配的 ack": a non-matching ack file is not ignored. `validate_ack` raises (`cl286_truth.py:488`, `:504–517`), the run ends `failed`, and `failed` cannot continue (`:327–329`).
3. The remote `ack` operation does not look at the deadline (`cl286_truth.py:578–586`); acknowledgements after expiry are written. The continue path depends on this.
4. The controller's 60-second startup deadline starts before the reconcile, ack and launch calls (`cl286_controller.py:586`, used at `:609`). A slow `--continue` can stop the controller while remote generation 2 is running; `--attach` recovers. Minor.
5. A child that exits non-zero after sending a completed receipt is journaled as `stopped` while `actual.json` says `completed` (`cl286_truth.py:695–697`, `:714–716`). Minor.
6. A child killed between its draft and its open is booked as an uncertain access although nothing was opened (`cl286_truth.py:659`, `:746–751`). For C that stretch includes the pre-write guard and CL152 preflight (`cl286_roles.py:282–288`). It costs a budget slot under release procedure line 483. Minor.
7. Any role ending `stopped`, including the registered pre-write stops (`cl286_roles.py:275–276`, `:311–312`), ends the run as `failed` with no continuation. By design; stated because the pre-write counts are first computed on real scores.
8. `amendment04\manifest.json` in the packet is a predecessor placeholder (`tests\README_AMENDMENT04.md:3–5`); 20 of its 32 entries differ from or are absent in the current tree. The final manifest does not exist yet.

## 3 Answers

### Question 1: the diff

No truth-mode change. Per function:

| Function | Truth mode effect | Evidence |
|---|---|---|
| `bounded_evidence` (new) | For the production root the names are unchanged: launch 70 + 72 = 142, attach/continue 126 + 72 = 198, both ≤ 240, so the hashed names are never used. For `truth_run_01` with no reconnect nothing can be shortened; a longer root would raise before any connection. | `cl286_controller.py:406–418`; `review\path_lengths.py`; root fixed by release procedure line 57 |
| `ShortConnections.call` | Folder names identical (`%06d_label`). All call sites use whitelisted labels: `nvidia-smi` (`:575`), `reconcile` (`:589`, `:602`), `launch` (`:595`), `poll` (`:600`), `ack` (`:504`), `fetch` (`:632` via `:286`). No other caller in the package (search). | `cl286_controller.py:426–433`, `:451–458` |
| `main` (controller) | Only the evidence path now comes from `bounded_evidence`; no other reference to the removed variable. | `:552` |
| `module_identity` | Preflight step f only. | `cl286_preflight.py:265–296`, called at `:471` |
| `rehearsal_worker` | Preflight step h only. | `cl286_preflight.py:598–599` |
| `persist_role_result` | With `synthetic_root=None` the added block is skipped; root, token, target, capacity check and digests are as before. | `cl286_truth.py:88–110` |
| `run_role` | `child_role` calls it without `synthetic_root` (`:703`), so the disposition line (`:657–658`) is skipped and `:692` passes `None`. Numerics, windows, open, close and receipt fields are untouched. | `cl286_truth.py:634–697` |

I could not check that nothing else changed: the last-reviewed sources are not in the packet. That rests on the executor's function digests.

### Question 2: lines that only run in truth mode

"Tests" means files under `amendment04\tests`, read not run. The lifecycle tests run the real CLI route with stub SSH (`ssh_stub.py`), a Linux `flock` in place of the Windows writer, and `MemoryRoles` in place of `Roles` (`fixture.py:222–297`): its truth source returns zeros of shape (30, 2) with an all-true mask and a fixed "identity".

| Lines | What | Executed by a test? Stand-in |
|---|---|---|
| `cl286_truth.py:229–231` | truth run directory and id | yes, lifecycle04; fixture paths |
| `:320–326`, `:336–339` | truth continuation conditions | yes, `lifecycle04.py:183–195`, `revision01.py:140–151` |
| `:354–371` | orphan receipts | yes by search (revision01/02 scenarios in `fixture_entry.py:62–64`); not read in full |
| `:465–493` for roles, `:516–517` | receipt and wait per role | yes, lifecycle04; ack wait shortened to seconds (`lifecycle04.py:57–60`) |
| `:634–697` with `synthetic_root=None`, `:700–717` | role child | yes; `MemoryRoles`, in-memory truth |
| `:728–755` | interrupted receipt | yes, `lifecycle04.py:198–207` |
| `:825–866`, `:869–997` except `:879–884` | cross step, stage, report | yes, 15-role runs (`lifecycle04.py:121–130`); same scorer path for both sides |
| `:879–884` | production-only checks | no (C3) |
| `:1038` | entry | yes |
| `cl286_runtime.py:135–159`, `:176–193` | counted open, get, close | yes; in-memory truth |
| `:164–174` | real digest | toy file only (C4) |
| `cl286_roles.py:193–231`, `:233–238`, `:279–297`, `:315–346` | real role bodies | yes through `MemoryRoles` and in the 241 rehearsal with the synthetic teacher; never with a role child after a parent-side cross on distinct scorer paths (A1) |
| `cl286_controller.py:51–58`, `:61–82`, `:96–122`, `:189–212` | log entry, idempotent check, append | yes: Linux through lifecycle04; native Windows directly on disposable journals |
| `:313–328`, `:297–304` | success report append, 15-receipt check | append: `m5_windows.py:57–58`; the 15-receipt check through lifecycle04 fetch |
| `:331–335`, `:570–572` | recovery at start | lifecycle04 (Linux lock) |
| `:492–496`, `:642–644` | truth acknowledgement, publication | lifecycle04 (Linux lock, stub SSH); never native Windows with real SSH (C2) |

`cl286_runtime.py` has no other mode-dependent line.

### Question 3: the wait-point table (report lines 195–204)

| Row | Verdict |
|---|---|
| 197 | Correct. Add: a role that fails before opening and is not uncertain gets no receipt, no wait and no log entry (`cl286_truth.py:933`). |
| 198 | Correct. The payload is persisted (`:692`) before the receipt (`:695`). |
| 199 | Correct. The CL168 step of pair i also waits for C_i's acknowledgement (`:954–958`). |
| 200 | One overstatement: see (d) 2. Also, a heartbeat write failure ends the wait as `failed` (`:484–485`). |
| 201 | Correct. There is no budget counter in code; the report says so at line 208. |
| 202 | Wrong line number: see (d) 1. Missing: the idempotent check re-runs for every acknowledged receipt on every poll and fails closed on any byte difference (B3). |
| 203 | Correct for a run that ended `ack_timeout` or without a terminal record. Overstated in general: continuation is refused after any `failed` terminal (`:327–329`). |
| 204 | Correct. Add: with no draft and no marker the receipt records `opens` 0 (`:752–753`); an acknowledged `stopped` or uncertain receipt still blocks continuation (`:336–339`). |

Line 206 (fifteen roles: one A, two B, two C per seed) matches `:461–463` and `:948–955`.

### Question 4: after an acknowledgement timeout in truth mode

Left on 241, for a timeout at role X: the run directory with `launch.json`, `launches/0001.json`, `prepared.json`, last `heartbeat.json`, `terminal.json` and `terminals/0001.json` (`ack_timeout`, rc 1), `STOP_REPORT_CL286.md` (`cl286_truth.py:999`), `run.log`; for X its draft, opened marker, completed `actual.json`, `X.result.json` and the payload under `DATA/continuation/<token>/` (`:100–109`), and `journal/NNN_X.receipt.json` with no ack; no `X.acknowledged.json` (`:939–940` not reached); for earlier roles the same plus ack and acknowledged files; B/C products under `DATA/N2/…`. No H5 handle is held during the wait (closed at `:678`).

Left on the desktop: the controller's evidence directory up to its last poll, earlier roles' entries in the formal log with their pending records, and possibly X's entry if the append happened and the ack call did not.

`--continue truth_run_01` then does, in order: reconcile (`cl286_controller.py:589`); append X's entry if absent and write the ack (`:590`, `:495`, `:504`); refuse if the remote is alive (`:591–592`); launch with `continue`. The remote requires: the same freeze and binding; no living run, group or starter (`cl286_truth.py:555–556`, `:401–402`); every draft/opened/interrupted marker matched by a completed `actual.json` (`:242–247`); every attempted role completed and journaled (`:322–326`); terminal status `ack_timeout`, `paused_training`, `interrupted` or none (`:327–329`); every receipt acknowledged and valid (`:330–335`); `prepared.json` equal to this identity (`:889–890`). The dispatch also requires your review first (line 80).

Completed roles are restored without opening: `:917–924` loads the receipt and checks the payload and product digests, `:938` returns the stored ack at once (`:469–472`, `:486–490`), `:944` loads the payload. JSON round-trips finite doubles exactly, so the recovered A rows equal the piped ones. `timeout_continue` (`tests\revision01.py:140–151`) walks this path on fixtures; the packet has no result for the final bytes.

An access spent whose result cannot be recovered by the package:

- A1 and A2 above.
- Any exception during the role after the open (`cl286_truth.py:673–674`).
- A failure of `:692` (payload validation, capacity, write) or of `:695`. In the second case the payload is on disk, but with no `actual.json` continuation refuses.
- A child killed after its open.

A second open for the same role: none found. Guards: `cl286_runtime.py:136–137`; `cl286_truth.py:926–927`; `:242–247` with `:896`; `:920–921`. Reconciliation reads metadata only (`:342–371`). The CL152 preflight inside C runs before the constructor is swapped (`cl286_roles.py:287–290`); the rehearsal's zero development opens show it constructs no truth reader.

### Question 5: a lost controller

With the controller dead after launch: the remote prepares (11,583 s in the rehearsal), runs A1, publishes receipt 001 and waits at most 24 hours. Nothing else is opened. With no ack, the run ends `ack_timeout`; A2 never starts. The same holds at each of the fifteen waits: one access per episode, the rest blocked, not spent.

The earliest consequence that cannot be undone by `--attach` is the process exit at receipt + 24 hours. After that the only route is a reviewed `--continue`, which has never run on 241 with this candidate. No access and no result is lost at any point; the log entry is appended late, with its own append time. Up to that exit, an attach restores everything.

No package change is needed for this. A read-only watch outside the package is enough, provided someone looks well inside the 24 hours.

| Report line | Verdict |
|---|---|
| 212 local process watch | Minor. It cannot see a controller that is alive but not acknowledging (retrying SSH at `cl286_controller.py:444–449`, or stopped on a log conflict). |
| 213 remote read-only check of heartbeat and unacknowledged receipts | The necessary one: an unacknowledged receipt is the only state that matters, whatever the cause. The 60 s and 3 min figures are not needed for safety; any interval well under 24 hours works. |
| 214 independence and a second notification channel | Independence from the controller's process group is necessary for whichever watch is used, since the cause of the loss is unknown. The second channel is minor. |
| 215 alert content; no automatic action | The prohibition (no automatic rerun, continue, reopen, forged ack or changed deadline) is necessary. The content and once-per-event rules are minor. |

### Question 6: stand-in against real

I read the bound `cl131\scoring.py`, `cl131\common.py` and `cl100_f3_scorer\ego_scorer.py` from local copies whose digests equal `config.json:25, 32, 46`. They are outside the packet.

| Real-only item | Where it can fail | Before or after the access is recorded |
|---|---|---|
| Split gate, `h5py.File` | `scoring.py:59–61` through `cl286_runtime.py:141` | before: `f` is unset, `opens` stays 0 (`:143`) |
| Cache mapping after the open | `scoring.py:62–67` | after: counted at `cl286_runtime.py:144–147` |
| A1 whole-file digest | `cl286_runtime.py:154–158`, `:164–174` | after (`:150`, `:153`); A1 spent with 0 gets. Duration unknown: file size not in the packet |
| Real `get`: full arrays, not (30, 2) | `scoring.py:69–71`; consumed at `cl286_analysis.py:25, 35, 41`, `ego_scorer.py:106–116` | after. I see no failure: `score_draws` makes the same call as `score_window` (`scoring.py:80–90`), which has scored these arrays before |
| Mask not all valid in the first 30 frames | `cl286_analysis.py:26–27`, then `cl286_roles.py:225–226` | after. The roster requires `scorable` (`cl286_roles.py:58`), set by the same test (`scoring.py:80–82`) |
| J0 against the stored `J_S0_mm`, 1e-6 mm | `cl286_roles.py:225–226` | after, at the first window. Same call and exact CSV round-trip, so it holds if the stored table came from this `scoring.py`; `config.json:243` says that attestation cannot be found |
| `gate` in the receipt | `cl286_runtime.py:151–152` | no risk: the stand-in used the real `check_split` on the real unlock (`cl286_preflight.py:528`) |
| Role child after the cross step | `cl286_roles.py:37` | before B2's open, but after five accesses (A1) |
| Free space | `cl286_truth.py:914` before; `:104` after (A2) | both |
| Append to the formal log | `cl286_controller.py:495`, `:96–122`, `:22–41` | after the remote receipt is persisted; the access is certain and waits for its entry |
| Sizes and memory | B1 peaked at 1.80 GB and wrote 475 MB (report line 72); the estimate for the stage is 2.9 GB of output (line 83) | no line found where real sizes change behaviour. Each log entry carries the receipt twice (`cl286_controller.py:57–58`), so the log grows by several times its present 97,707 bytes; not measured |

### Question 7: uncertain accesses

Under release procedure line 483 an access is uncertain when the physical open count is unknown. In code that is `access_uncertain` true (`cl286_truth.py:746–751`): a draft exists and there is no complete opened marker and no `actual.json`.

Between `Access` (`:660`) and the persisted receipt (`:695`), paths that end there:

1. The child is killed, or the host fails, between the draft (`:659`) and the marker write (`cl286_runtime.py:153`). This covers a kill before the constructor starts (nothing opened, still booked uncertain: (d) 6) and a kill inside it after `h5py.File`.
2. The marker write fails (`cl286_runtime.py:132–133`) and `:695` also fails, as on a full disk: no marker, no receipt.
3. The marker is torn (`cl286_truth.py:742–747`).

Paths that are certain, not uncertain:

- Any exception after a completed open gives a `stopped` receipt with `opens` 1 (`cl286_truth.py:673–680`, `:695`).
- A kill after the marker gives `opens` 1 with an unknown read count (`:748–750`).
- A failure of `:695` with a marker gives the same.
- A parent that dies before journaling is repaired by reconciliation from the retained files (`:354–371`).

Between the remote receipt and the desktop append (`cl286_controller.py:465–508`), no path makes an access uncertain: the receipt is already durable. Each of these stops the controller and leaves the access logged late or, if unresolved, never, with the remote waiting to its deadline:

- identity, sequence or digest mismatch (`:469–477`, `:480–481`, `:493–494`);
- the log held open by another writer for more than 2 s (`:31–38`);
- a pending record that no longer fits the log (`:171–179`);
- no numbered entry (`:46–47`);
- an existing entry that differs, or foreign bytes after it (`:75–76`, `:80–81`, B3);
- a remote ack with no entry (`:109–110`);
- a failed pending write (`:116`);
- conflicting local evidence (`:376–377`);
- a remote ack call that fails or is not confirmed (`:460–461`, `:506–507`).

A crash between the pending record and the end of the write is completed at the next start (`:571`, `:180–185`), unless someone else appended in between (`:178–179`).

### Question 8: missing facts

1. Whether the two scorer directories on 241 are distinct real paths (A1 rests on the executor's incident record).
2. Free space on the filesystem holding `/home/thsxw/cl131`, and what else writes there (A2).
3. The real log's header forms and last number (B2, B3); I was told not to open it.
4. The H5's size, for the duration of A1's digest; step a's evidence is not in the packet.
5. Test results for the final candidate bytes.
6. The last-reviewed sources, to confirm that only seven functions changed.
7. The final manifest, freeze and `BINDINGS_CL286_TRUTH_v3.json`; they do not exist yet.
8. The cause of the controller loss on 2026-11-21.
9. Which `scoring.py` produced the three stored `windows.csv` (`config.json:243`).

## 4 What I did not read

- By instruction: `SEALED_JUDGEMENT_CL286_FINAL_DIFF.md`, `GATE_CL286_FINAL_REPORT.md`, `DEV_TRUTH_ACCESS_LOG.md`, any truth file.
- Hashed and searched, not read through: the report's appendices (lines 266–991); `FINAL_FUNCTION_DIGESTS.json`, `REAL_MODE_SOURCE_RANGES.json`, `COMPLETED_COLLECTION.json`, `LOCAL_COMPLETION_RECONCILIATION.json`, `FULL_SYSCALL_AUDIT.json`, `FINAL_DELIVERY_MANIFEST.json`; the four `authority` documents; `cl286_constructed.py`. For the rehearsal's outcome I relied on the facts in section 3 of the prompt.
- Read in part: `SPEC_CL286_v0_3.md` lines 129–151; `RELEASE_PROCEDURE_AMENDMENT_04.md` lines 1–78 and 455–495; the report lines 1–265.
- Tests read in full: `lifecycle04.py`, `fixture.py`, `fixture_entry.py`, `controller_fixture_entry.py`, `windows_journal.py`, `m5_windows.py`, `windows_recovery01.py`, `windows_concurrent_revision02.py`, `README_AMENDMENT04.md`; `revision01.py` lines 136–155. The other 42 of the 52 files under `tests\` were searched by pattern only.
- Outside the packet, read because their digests equal `config.json`: `cl131_post_seed2_tools\tools\cl131\scoring.py` (all), `common.py` lines 20–81, `cl100_f3_scorer\ego_scorer.py` lines 106–170 and its imports; `vendor\wrap_cl168.py` lines 96–170 and `vendor\cl168_cross.py` lines 436–485; searched: the rest of the two vendor files, `cl152_desc.py`, `cl167_wrap.py`.

## 5 Scripts saved under `review\`

- `verify_packet_sha.py`: the digest check.
- `hash_local_bound_code.py`: local bound-code copies against `config.json`; the release table and the packet manifest against the current tree.
- `path_lengths.py`: the path arithmetic for question 1.
