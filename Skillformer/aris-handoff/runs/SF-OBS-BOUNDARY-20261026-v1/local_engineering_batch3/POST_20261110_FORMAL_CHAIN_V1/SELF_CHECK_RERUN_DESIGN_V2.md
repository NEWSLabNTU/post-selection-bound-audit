# Self-check: rerun chain design v2

> 中文摘要：v2 送审前的自查。逐项核对第 1 轮的 5 项阻断和 3 项继承要求，并列出对抗性用例表：每一行是一种可能出错的情况，以及 v2 中挡住它的具体规则。末尾列出仍然存在的残余风险。

Author: Claude Opus 5.5, 2026-11-10. This is a design-level self-check: no code exists yet, so each row cites the rule in `RERUN_CHAIN_DESIGN_V2.md` that must stop the case. The implementation's server tests will turn these rows into test cases (design §9, step 3).

## 1. Round-1 items

| Item | Closed by (design v2 section) |
|---|---|
| 1 Exact profile | §2: the 12 L/Q IDs only; cap equality in manifest, request and policy; exact request/policy/spec diff against the original plan, which is pinned by a code constant; closure and purpose fixed; separate profiles for E and formal |
| 2 Stop rule and ledger | §3: one run per action; `amended_state_v1` before every action; entry name fixed by run ID; accounting check over all `a4_dr_*` entries |
| 3 Evidence contract | §4: re-verification of the saved wire by the reviewed acceptor; source and binding of every operand; final-admission linkage; receipt bounds on D; directory route unavailable for the original batch; (四) on missing or contradictory evidence; non-terminal outcomes kept apart |
| 4 Approval and coexistence | §5: `RERUN_APPROVAL.json` with the request and reply verbatim, bound to all plan SHAs and to a per-action review PASS; no reuse of the old delegation texts; coexistence on the V3 decision with the observed process list; original readback and occupancy release as preconditions (§3) |
| 5 Window and guard | §6: T + 660 s against both deadlines at every admission; separate GPU-wait allowance; per-action window; fresh quiet confirmation; §3.3 reconciled in addendum v5.1 (§7) |
| Carry-forward | §8: gate/runner v24 with the v23 checks; accept v15 with the v14 checks; `estimate_budget_v3`; original 6 h result kept |

## 2. Adversarial cases

| # | Case | Expected result | Rule |
|---|---|---|---|
| 1 | A manifest or spec names `braw1001` | refused | §2, eligible IDs |
| 2 | Cap 50,000 s, or 57,600 s in the request but 21,600 s in the policy | refused | §2, cap equality |
| 3 | Rerun request changes the learning rate, the seed, the diagnostic block, `a4_designated` or the codec-1 reference | refused | §2, exact request diff |
| 4 | Policy purpose changed, or tool SHAs differ from the original | refused | §2, exact policy diff |
| 5 | Spec holds two runs (L and Q, or two L) | refused | §2, exactly one run |
| 6 | The original readback shows lraw1002 as a definitive failure; the next manifest names lraw1003 | refused: `amended_state` says L out, so `NEXT_ATTEMPT(qraw…)` | §3, precondition 1 |
| 7 | lraw1001's rerun is accepted as exhausted; a manifest for lraw1002 follows | refused: L is stopped, so the output is `STOPPED_EXHAUSTED` | §3; amendment §4 table |
| 8 | L passes all six; a manifest for qraw1001 follows | refused: `SELECT_L` | §3 |
| 9 | A second rerun of lraw1001 under a new entry name `a4_dr2_lraw1001` | refused: the profile admits only `a4_dr_<run_id>` | §2, entry names |
| 10 | A second rerun of lraw1001 under the same entry name | refused: the entry already exists in the policy (one-shot check), and the record folder exists | §3, precondition 5 |
| 11 | A rerun entry exists in the policy, but its readback is missing from `amended_state`'s inputs | no output: the accounting check fails | §3 |
| 12 | `amended_state` was computed before the latest accepted readback | refused: policy SHA mismatch | §3, precondition 2 |
| 13 | The original readback outcome is `WATCHDOG_KILLED`, or the readback has not completed | no rerun prepared; reported to the user | §3, precondition 3 |
| 14 | The previous rerun's occupancy is not released | refused: existing active-occupancy rule | §3, precondition 4 |
| 15 | The approval text is assembled from `USER_DELEGATION_READBACK_V1.md` | refused: `RERUN_APPROVAL.json` absent or not bound to the plan SHAs | §5 |
| 16 | The user's approval names the plan SHAs of lraw1001 but is used for lraw1002 | refused: the plan SHAs in `request_verbatim` differ | §5 |
| 17 | No per-action review, or a review without PASS | refused | §5 |
| 18 | The probe shows a same-account process outside our roots and outside the other mainline's root | not covered by the coexistence decision; handled by the unknown-process scope (pid, comm, ppid, starttime only), never signalled; recorded in the approval record | §5 |
| 19 | Free GPU memory at the probe is 9,419 MiB | launch refused before init; the attempt is not used; Claude probes again later | §5 |
| 20 | Quiet answer covers 30 h | W lowered to fit, but never below 4 h; if even 4 h does not fit, the launch is refused | §6 |
| 21 | After GPU waits, an admission would leave T + 300 s to D | not admitted; status `NOT_STARTED_DEADLINE` (the window W makes this a late event) | §6, guard |
| 22 | D is far off, but the run authorization expires in T + 300 s | not admitted: the guard also checks the expiry | §6, guard |
| 23 | A readmission after a post-load refusal | guard applied again | §6 |
| 24 | The classifier reads the stderr of admission 1 while the final admission is 2 | (四) unless the stderr is `child_a2_stderr.bin`; the linkage requires k = n | §4.2 |
| 25 | `batch_state.json` returned differs from the terminal's `batch_state_sha256` | readback not accepted, so no classification | §4.1 |
| 26 | Gaps in the admission numbering, or an extra `child_a3` log beside `admissions` 1–2 | (四) | §4.2 linkage |
| 27 | Original batch: T_cap = S + I − 300 − 400 s | (四): §2.C needs T_cap ≤ D_lo − 600, which fails | §4.2 (D lower bound) |
| 28 | Rerun: `supervised_deadline_utc` outside [S + I − 300, S + I] | (四) | §4.2 |
| 29 | Rerun: the recorded guard values disagree with the recomputed ones | (四) | §4.2 |
| 30 | Original batch: training/ absent, no `diagnostics.jsonl`, scheduler status `CHILD_FAILED` | (四): the directory route is unavailable for v14 | §4.2; amendment §2 (二) |
| 31 | Rerun: `training_dir_present = false`, stderr ends "extraction time budget exceeded; child terminated", end within [T_cap, T_cap + 600 s] | (二), hence exhausted for an extra attempt | §4.2; amendment §2, §3.1 |
| 32 | Rerun readback returns `RUNNING_BY_READBACK` | not a classification; readback `_r2` later | §4.4 |
| 33 | `_r3` also non-terminal | `UNRESOLVED_ACTION`; reported to the user; no further launch | §4.4 |
| 34 | Launch transport failure (`LAUNCH_UNKNOWN`), and the readback cannot resolve it | `UNRESOLVED_ACTION`; the entry is used; the user decides | §4.4 |
| 35 | Original run admitted with T + 400 s left and then ended by its own cap | (四) by the v5 rule; Claude stops before using it and reports to the user | §4.3; addendum v5.1 |
| 36 | `SELECT_L`, but the seed-1001 raw run's accepted attempt is the original 6 h attempt (complete within 6 h) | U uses that attempt's curve pins; the handoff names it | §8; amendment §5.2 |
| 37 | Budget estimate drawn from the original 6 h batch timings only | not allowed: `estimate_budget_v3` uses the accepted attempts of the amended selection | §8; amendment §5.4 |
| 38 | E or a formal batch spec labelled `diag_rerun` | refused: one run from the 12 L/Q IDs, the diagnostic closure and purpose only | §2 |

## 3. Arithmetic

- Guard: T + 660 = 58,260 s.
- Child end bound under the guard:
  - the child grace is 120 s, the overdue grace 10 s, the log join 2 s, and the scheduler's poll while one run is running at most 5 s;
  - so the end ≤ T_cap + 137 s < T_cap + 600 s;
  - and T_cap ≤ D − 600 s, provided the time from the guard check to the stamp is ≤ 60 s. Only `Popen` and one state write lie between them.
- Window: W + 58,260 s. The default W = 86,400 s gives 144,660 s = 40 h 11 min; the minimum W = 14,400 s gives 72,660 s = 20 h 11 min.
- Receipt bound: `server_started_at` is stamped after the monotonic origin and before origin + `HANDSHAKE_SECONDS` (300). So D_utc lies in [S + I − 300, S + I].

## 4. Residual risks (disclosed, not closed by design)

1. **Exhaustion by GPU contention.** If other users hold GPU memory through five post-load refusals, or through the whole W, the rerun is not started. It then counts as exhausted (amendment §3.1).
   - Mitigations: launching only with 10,240 MiB free at the probe, and the 24 h W.
   - `max_admissions` stays 5, as amendment §3.2 requires.
2. **Clock drift at the lower edge of [T_cap, T_cap + 600 s].**
   - The child's own deadline is monotonic. It starts δ seconds after the admission stamp: interpreter start plus the closure pins, about 1–3 s.
   - If the server's wall clock ran slower than its monotonic clock by more than δ over 16 h (above about 50 ppm sustained), a cap-ended run could appear to end just before T_cap and fall in (四).
   - Typical NTP-disciplined drift is under 1 ppm, so this is noted, not engineered around.
3. **Per-action user approval.** Each rerun waits for one user message, so a reply delayed overnight delays the next run. The amendment (§1.3) requires this approval.
4. **`UNRESOLVED_ACTION` consumes the run's extra attempt.** The entry exists, so the ledger blocks a second launch. Any recovery is a new decision for the user, outside this amendment.
