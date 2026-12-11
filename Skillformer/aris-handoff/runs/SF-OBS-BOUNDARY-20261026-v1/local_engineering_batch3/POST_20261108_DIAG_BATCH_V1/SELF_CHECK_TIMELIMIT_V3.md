# Self-check for the time-limit amendment v3

> 中文摘要：第 2 轮剩下的 3 项阻断和未观测尾段的写法，v3 分别怎么改的，并附对抗性用例。
> - 每一项都改成一条通用规则，不只修补复审给的例子。
> - 每个用例都写明 v3 的处理结果和对应条款。

v3 is the entry in `aris-handoff/AMENDMENT_REQUEST.md` from line 1056 (file SHA `41e1ef74…56bd`). Earlier drafts are archived as `TIMELIMIT_AMENDMENT_DRAFT_V1.md` and `_V2.md`. Facts used:
- trainer v6 updates the parameters before a step row is buffered (rows flush every 50);
- the step-0 row is written, and flushed at once, before the training loop starts;
- a skipped recorder write leaves `TRUNCATED.json`;
- run v15 loads the data before it creates `training/`, the recorder and the trainer call (lines 228, 276, 291);
- the rescale event is appended in memory before its log write (trainer v6 line 604).

## Item 1: "before training" needs affirmative evidence

**General rule (§2 (二)).** "Before training" requires D clear, A and C, and positive proof that the training loop never began. That proof is one of:
- no `training/` directory;
- `diagnostics.jsonl` present, no `TRUNCATED.json`, no step-0 row, no step rows and no prefix.

A step-0 row with no update evidence cannot be resolved, so it goes to (四).

| Case | v3 outcome |
|---|---|
| Killed during data loading | no `training/`, so (二) if C holds |
| Killed during the step-0 evaluation, recorder present | no step-0 row and no `TRUNCATED.json`, so (二) |
| Killed after 20 updates: only the step-0 row, rows still buffered | not (二); B fails; goes to (四), not passing |
| Step-0 row write skipped by the byte cap | `TRUNCATED.json` present, so not (二); goes to (四) |

## Item 2: C and D agree; unfinished H is required; definitive failures are checked first

**General rule (§2 order).**
- **Order.** D is checked first. Any established §3.4 failure, or a completed H judged by the gates (D5), settles the attempt before eligibility is considered.
- **Recorder failure rows.** A row is allowed only when it carries exactly the budget error and matches the failure record on error, phase and last_completed_update (C). Any other failure-row or record error is D1. A budget row without a record goes to (四).
- **Unfinished H.** F requires that there is no committed update-19,200 point and that the record (if any) has phase training with last_completed_update < 19,200.

| Case | v3 outcome |
|---|---|
| Trainer's own check raises the budget error in training; record and failure row both say so | eligible (一), if A–C and F hold |
| Same, but the failure row's last_completed_update differs from the record | not eligible: (四) |
| Budget failure row, record missing (killed between the two writes) | (四) |
| Deadline fires in finalization after update 19,200 | D5: judged by the gates on the completed H; never another attempt |
| Killed during the update-19,200 validation commit | no 19,200 point committed, so F holds; eligible only if A–C and D hold |
| Partial line in the rescale log | D3: definitive failure |
| Alarm in committed points, then the cap | D2: definitive failure |
| Cap hit during the step-0 evaluation via the trainer's check (record phase step0_evaluation) | C accepts phase step0_evaluation for (二); (二) if the affirmative evidence holds |

## Item 3: exhaustion carried through to selection

**General rule.**
- **Classify each attempt on its own evidence.** Every attempt is classified with its own authenticated readback and its own approved cap T (21,600 s for the original attempt, 57,600 s for an additional one).
- **Exhaustion.** An additional attempt that again falls in (一) to (三) makes the run exhausted.
- **Candidate precedence.** out, then stop, then pass, then pending.
- **Selection table.** It makes stop an explicit row and never selects Q while L is pending or stopped.
- **The handoff's outputs.** It must output one of: select L, select Q, wait, stop under §3.4, or stop for exhaustion.

| Case | v3 outcome |
|---|---|
| L's replacement hits its 16 h cap again; Q has passed | L stop: stop and report; Q not selected |
| L's replacement never starts (second NOT_STARTED); Q passed | exhausted: stop and report |
| L has a definitive failure plus a pending run; Q passed | L out: select Q; L's pending run is not attempted |
| L passes; Q has an exhausted run | select L (first row) |
| L out; Q exhausted | stop and report |
| L pending; Q out | wait for L |
| Can waiting last forever? | no: one extra attempt per run, and each ends as pass, definitive failure or exhausted |

## Unobserved tail (informed approval)

§2 E now says:
- **The consequence, stated plainly:** the original attempt may already have failed numerically in the tail (including an interrupted, unwritten rescale event), and the replacement may still pass.
- **What the seed does and does not do:** the same seed and data order constrain the rerun but do not prove that a hidden failure would recur.
- **What fsync covers:** only completed rescale writes.
- **Reporting:** N_c is reported as the last verified progress point, with the tail estimate given separately. The disclosure in §8 4 lists N_c and the tail separately, per run and per attempt.
