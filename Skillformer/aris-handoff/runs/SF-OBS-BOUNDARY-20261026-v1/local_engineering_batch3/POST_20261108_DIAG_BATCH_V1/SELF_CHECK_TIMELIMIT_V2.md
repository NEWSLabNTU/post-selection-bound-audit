# Self-check for the time-limit amendment v2

> 中文摘要：第 1 轮 4 项阻断和披露要求，v2 各自改了哪里，以及对抗性用例。
> - 每一类缺陷都改成一条通用规则，不只修补复审举出的例子。
> - 每个用例都标出 v2 的处理结果，以及对应的条文。

v2 is the entry in `aris-handoff/AMENDMENT_REQUEST.md` from line 1056 (file SHA `8b84bc80…f79e`). v1 is archived in `TIMELIMIT_AMENDMENT_DRAFT_V1.md`.

## Item 1: cause and numerical state at the cutoff

**General rule (v2 §2 (一) A–E).** A truncation needs five things:
- evidence bound to the exact run and admission (A);
- evidence that updates happened (B);
- a time comparison showing that the per-run cap, and not the authorization expiry or the batch deadline, ended it, plus a fixed terminal message or marker (C);
- no verified §3.4 failure up to the certified point (D);
- an explicit split between the last certified update N_c and the unobserved tail (E).

v2 states the unobserved tail openly, explains why it is accepted, and lists what must be reported.

| Case | v2 outcome | Clause |
|---|---|---|
| Only the step-0 row exists, then the cap expires | not a truncation in (一). Handled as "truncated before training" (二) only if C and D hold, and treated like not-started | §2 B, (二) |
| Bounded-call message, but authorization expiry is earlier than T_cap + 600 s | not eligible; current rule applies (not passing) | §2 C, (四) |
| Ended by the batch deadline (TERMINATED_AT_BATCH_DEADLINE) | not eligible (四) | §2 C |
| End time outside [T_cap, T_cap + 600 s] | not eligible | §2 C |
| Evidence from another admission of the same run | not accepted; the files must match the supervisor's pins for that run and admission | §2 A |
| Worker killed in the middle of a failing step, no record, steps buffered | eligible only if everything certified passes D. The tail is reported as unobserved; the rerun with the same seed is expected to reproduce a failure there (not guaranteed bitwise on GPU) | §2 E |
| lraw1001 today | not decided. The prefix to 9,600 is finite; eligibility waits for the readback evidence (A, C, D) | §8 2, §2 |

## Item 2: no second chance after a frozen gate failed; definitive failures take precedence

**General rule.** Any verified §3.4 failure is definitive, whenever it occurs:
- non-finite values (any record error other than the exact budget message);
- an FP32 overflow fallback (any rescale event; the log is fsynced per event, so it covers the run until the kill);
- the deterioration alarm within the committed points;
- a completed run that fails the learning gate;
- class (四).

Definitive beats pending. A candidate passes only with six verified passes. The selection is: L once L passes; Q only if Q passes and L is out; stop if both are out; wait otherwise. Skipped runs keep their actual statuses.

| Case | v2 outcome | Clause |
|---|---|---|
| Finite losses and V0, one rescale event, then the cap | definitive failure, not a truncation; candidate out | §2 D, §4 1–2 |
| Alarm fires on committed points before the cap | definitive failure; candidate out | §2 D, §4 |
| A candidate has one definitive failure and two truncated runs | candidate out at once; the truncated runs are not rerun and keep the status "truncated, candidate out, not rerun" | §4 2 |
| A candidate has one NOT_STARTED run and one definitive failure | out; the not-started run is not requeued | §4 2, §3 4 |
| Q passes with six runs while L has one truncated run pending | wait; Q is not selected | §4 3 |
| L passes after its rerun while Q has pending runs | select L; Q's pending attempts are not started | §4 3, §3 4 |
| Both out | stop under §3.4 rule 3 | §4 3 |
| A rerun is truncated again | exhausted: stop and report to the user | §3 1, §4 1–2 |

## Item 3: one-time diagnostic exception and approval boundary

**General rule.**
- The entry is an explicit one-time exception for `a4_diagb_task_1109` only.
- It leaves both the preregistered retry rule and the original amendment's "not the registered retry" sentence unchanged.
- It needs the user's approval of the amendment, and a separate plan, review and approval for every new action.
- It is outside the readback delegation and the overnight delegation.
- The eligibility rule is the same for L and Q, both heads and every seed.
- The order and the allowed changes (time limit, windows, paths only) are fixed before any replacement result exists.

| Case | v2 outcome | Clause |
|---|---|---|
| The readback delegation's step 5 would run a rerun | not allowed; the delegation excludes retries | §1 4 |
| A rerun with a different cadence, cap or code | not allowed; only the time limit, windows and paths may change | §3 2 |
| Reordering after seeing a result | not allowed; the order is fixed now, and only mechanical skips under §4 apply | §3 4 |
| A Q run truncated under the same conditions as an L run | same treatment | §1 1 |

## Item 4: link to U and to the budget

**General rule.**
- The original readback stays the baseline, and its `verified.selection` is the original 6 h outcome, kept for reference.
- A separately reviewed handoff binds the accepted attempt of every run and applies §4. It then supplies the two selected seed-1001 attempts and their curve pins.
- A new U tool, with the U rule unchanged verbatim, computes only from that handoff and only after a selection. The estimator uses the same handoff.
- `compute_u_v2` run on the original readback is a reference record and not an approval source.

| Case | v2 outcome | Clause |
|---|---|---|
| Original readback selects Q (all six Q passed within 6 h) while L is pending | the handoff says "pending"; no U | §5 2–3, §4 3 |
| The seed-1001 L raw rerun is recorded in a new readback | the handoff binds the accepted attempt from that readback | §5 2 |
| `compute_u_v2` already produced a value from the original readback | reference only; not used to approve U | §5 3 |

## Disclosure

v2 §8 requires:
- both outcomes, and whether the selected candidate changed;
- what was visible at proposal: the lraw1001 prefix values, the sanity round 3 results and the six B failure points;
- what was visible at approval, recorded at that time;
- the per-run status, N_c, the estimated tail and GPU time;
- the wording "meets the original gates under amended completion handling".

## Timing

v2 §6 states that the 16 h cap has no completion guarantee, using the 3.0, 2.25 and 12 s/update figures. Every new action's authorization and quiet window must cover its whole allowance plus closeout; anything beyond 2026-11-12T10:15Z needs the user's renewed confirmation.
