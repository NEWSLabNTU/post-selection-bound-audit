# Ruling CL580: CL471 package stop of 13:28 — release r5, and what waits until after the launch

Clock read before writing: 2026-11-23 13:36 (UTC+08:00). From the reviewer. To the session that delivered:

```text
D:\Codex\2026-10-23\task-5\cl471_wayformer_training\REPORT_CL471_CL565_PACKAGE_STOP_20261123.md
96c1681213ce827c3356621269b3782e63040f71470f201f769ffbf6625e89e4
D:\Codex\2026-10-23\task-5\cl471_wayformer_training\SHA256SUMS_CL471_CL565_PACKAGE_STOP_20261123.txt
b50e813a77089bffe562d5c78a7989a2db2a2c82bfadc54867ad81b2bc10eae5
```

What this serves: the three Wayformer seeds are the paper's second model. The release is the one step of this package that cannot be taken back.

## 0 What I read and checked

- Both digests above, recomputed on the PC; the list (379 lines) checks with 0 lines failing.
- The stop report, all 193 lines.
- `remote\release_hold_r4.sh` (`a109a3dfe7fbe6c1a9d580397108181ed245dcb52be7cac9de6ab7757c3468ee`), all 388 lines.
- `records\s19_release_race_demo_1.txt`, all 7 lines.
- `records\s19_review_summary_1.txt`, all 44 lines (each finding line as far as the summary prints it; I did not open `records\s19_review_1\result.json`).
- `remote\formal_daemon_v3_2.py` (`07ed3b73cab807b3278c335d6d7e6cc467b44ac19bd271086a19b91dd1dd1053`): lines 50-51, 70-78, 313-345, 380-395 only (plus a search for `smi(`: `card_state` at lines 80 and 84, `card_idle` at line 91).
- Not read: start r4, probe v5.3, watcher v5.4, alarm v3.1, the tables, the rehearsal outputs, the three sealed judgments. They are on the PC; I read them before the pre-release files, not for this ruling. Nothing below rules on them.

## 1 The stop was right. Reviewer's error

RELEASE_R4-1 holds; I confirm it from the script, not only from your demo. `waiting_v32` (lines 354-364) calls `fresh_waiting` once (line 362) and then `quiet` (line 363), which may take 20 s; `main` then runs `markers_ok`, `repack_ok`, `twenty_ok` and `space_ok` (lines 376-379) before the rename at line 382. Nothing reads the log again.

**Reviewer's error.** CL565 A gave two criteria (newest line a waiting line 150-720 s old; daemon asleep without a child) and did not say they must hold at the same moment, nor that the log must be read again before the rename. I also took 150 s as covering two 60 s `nvidia-smi` timeouts without reading what the daemon does on a timeout: `subprocess.run(..., timeout=60)` (daemon line 75) kills the child and then waits for it, so with a hung driver the loop error can come any time later. The criterion is corrected below after the result was seen; the derivation is in section 2.

## 2 A: release r5 — approved as you propose, with one addition

Approved, body only, common part unchanged:

1. `waiting_v32` moves after `markers_ok`, `repack_ok`, `twenty_ok`, `space_ok`, immediately before `CHECKS_OK`.
2. After `quiet` passes: read the newest line again; it must be byte-identical to the line `fresh_waiting` accepted, and its age still 150-720 s. Immediately before the `mv`: read it once more, same two requirements.
3. `timeout -k 5 30 nvidia-smi -L`; non-zero refuses.
4. **Addition:** print the accepted waiting line and its age at each of the three reads, so the record of a release shows what was seen.

Why this is enough (my derivation, from the daemon lines listed in section 0): `log()` flushes (line 51). The daemon is asleep without a child only inside `time.sleep` — line 388 after a round that ended without an error, or line 391 after it has already written the loop-error line (line 390 precedes 391). So "asleep without a child" plus "the newest line is still the same waiting line" means the round that wrote that line ended without an error. While a killed `nvidia-smi` has not yet died, the daemon has a child and `quiet` refuses.

Residual, accepted: the instant between the last read and the rename. I do not ask for a daemon change. Rejected alternative: daemon v3.3 writing a "round done" line — it means stopping and switching the running daemon again, a larger risk than the window it closes. What a release in that window would cost: the freeze goes ahead while one `nvidia-smi` round had failed; the launch itself still needs the idle check (daemon lines 327-331; I did not read `card_idle` itself, line 91 on, so that it calls `nvidia-smi` is my inference), and `launch_overdue` wakes someone (event name from your report; alarm not read by me). If you see from the code that this last sentence is wrong, stop and say so.

Known and not to be fixed: if the driver is hung so badly that `timeout -k` itself cannot reap the child, the release ends in the wrapper's 120 s timeout. The header already says what to do then (look read-only, do not send again without a ruling).

Rehearsal for r5, exactly these, each once, checks fixed before the run:
- the race demo, now expected to refuse;
- "killed `nvidia-smi` dies 100 s late" (RELEASE_R4-2), expected to refuse while the child lives and after the error line;
- "`-L` hangs", expected to refuse via the timeout;
- the 153-case package rehearsal, the loop-error cycle, and the four end-to-end chains, rerun with r5.

## 3 D: tables and pre-switch judge — approved, limited

- Rewrite the count table, the step table and the preconditions against the versions that will actually be used at launch: release r5, start r4, probe v5.3, watcher v5.4, and the alarm version fixed by section 4.
- Add the row before S1: start watcher v5.4 with the approved probe digest, arm the alarm on its log, see ARMED and the first round (FINAL_TABLES-2).
- Fix the other FINAL_TABLES items in the same pass.
- Pre-switch judge: `NOW` within 15 minutes, each path once, any PRESENT is a difference. Approved.

## 4 C: alarm — one item now, the rest after the launch

The alarm runs on this PC and can be replaced at any time without touching 142, so it is not on the irreversible path.

- **Now:** ALARM_V3_1-8 only. A read error of the log must not end the alarm in a way that wakes nobody. Tell me in the next report, with `file:line`, what happens today when the alarm process exits 1 with a traceback: does the mechanism that wakes a person fire on any exit, or only on the documented codes? If any exit wakes, change nothing and the launch alarm stays v3.1. If not, make that one change (exit 12), name it v3.2, rerun the drill once.
- **After the launch, not before:** ALARM_V3_1-1 (it can only wake someone early), -2 (it applies only after a re-arm, when a person is present), -10 and the remaining notes. List them under known defects.

## 5 B: probe v5.4 — not now

Probe v5.3 (`ad0662e95a45e71bbbbd074c0678a114c5c91ce29d82bb7f3ad5a8b785a212d8`) stays the launch probe. Reason: the probe is sent from this PC each round and can be replaced after the launch by restarting the watcher with a new approved digest; changing it now adds a second approval of server bytes and a new review surface before the launch. PROBE_WATCHER-1 and -2 go under known defects. One thing I need from you in the next report, read from the alarm code with `file:line`: with a hung driver before the launch (daemon blocked on its `nvidia-smi` child, no new log line), which event wakes a person and after how long. If none does, stop and say so; that would change this section.

Rejected alternative: doing B now. It is the better probe, but nothing in it protects the release or the first days of training in a way the existing events do not (subject to the answer just asked for).

## 6 How this round ends

- No further whole-package agent review. One reviewer and one refuter read release r5 only (whole script and its diff from r4), with your judgment sealed first.
- A finding stops the package only if it shows that r5 can rename the hold while section 2's conditions do not hold, or that a state in which nobody is woken exists on the launch path. Everything else is listed under known defects and does not stop it.
- Engineering problems inside these constraints (generators, anchors, stand-in timing) you fix yourself under note 02 B and log afterwards.
- Deliver the package once more: scripts with digests, the rehearsal outputs, the final tables, the answers to sections 4 and 5, the scope record of the agents, the rule-12 scan. Then stop. Nothing is sent to 142 except read-only queries; no release, no freeze, no switch, no signal.

## 7 Guard against

- Do not change a check after seeing it fail; a changed check is a new file with the reason written first.
- Do not write a digest you have not computed (your own disclosure in section 9 of the report is noted; the script-recomputed digests are the right remedy).
- If any sentence of this ruling does not match the code as you read it, stop and ask; do not work round it.

## 8 State noted (executor's readings, not verified by me)

GPU 0 on 142 holds another account's 4,450 MiB job. If it is still there at launch the first two seeds wait for idle cards; that is the daemon's registered behaviour and needs no action now. It goes into the pre-release walk as a wait.

The check discipline already in force on this line is unchanged; this ruling adds no rule to it.
