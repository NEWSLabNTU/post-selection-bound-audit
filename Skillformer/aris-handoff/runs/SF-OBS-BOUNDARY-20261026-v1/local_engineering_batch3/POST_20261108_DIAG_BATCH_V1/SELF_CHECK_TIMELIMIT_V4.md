# Self-check for the time-limit amendment v4

> 中文摘要：针对第 3 轮剩下的 2 项阻断和 2 处措辞，v4 的改法，以及对抗性用例。

v4 is the entry in `aris-handoff/AMENDMENT_REQUEST.md` from line 1056 (file SHA `f4d238b9…0ff6`). v3 is archived as `TIMELIMIT_AMENDMENT_DRAFT_V3.md`.

Code facts used:
- Trainer v6 completes an update, sets `completed_updates`, and only then buffers the step row (lines 615–622).
- Scheduled diagnostic rows, anomaly rows and validation rows are written immediately.
- The curve point at a validation step is committed after that step's V0 evaluation.
- The recorder drains step rows in whole chunks of `flush_rows=50` (recorder v1, lines 63 and 94–100; run v15 uses the default).

## Item 1: three-way progress and an explicit full-H branch

**General rule (§2, progress evidence and the decision order).**
- Every attempt falls into exactly one of: **H reached**, **H provably unfinished**, or **unknown**.
- **H reached** means any authenticated evidence that update 19,200 completed: a step, diagnostic, anomaly or validation row at 19,200; the curve point at 19,200; a record with last 19,200 or a phase from finalization onwards; or a completion receipt.
- **H provably unfinished** requires one of:
  - (i) a corroborated budget record in phase training with last < 19,200;
  - (ii) complete lines in `steps.jsonl`, no `TRUNCATED.json`, and a last step row N_s ≤ 19,150. Chunking leaves at most 49 unwritten rows, so completed ≤ N_s + 49 < 19,200.
- **The decision order** has four explicit branches:
  1. a definitive failure (D);
  2. H reached: no retry; pass only with a completion receipt and both gates, otherwise a definitive failure;
  3. one of the exception classes;
  4. class (四).

  Only "provably unfinished" can reach (一).

| Case | v4 outcome |
|---|---|
| Killed during the final V0 evaluation: step row 19,200 exists, no final curve point, no record | H reached (step row 19,200): no retry. No completion receipt, so a definitive failure |
| A clean file ending at 19,150, no 19,200 evidence anywhere | (ii) holds, correctly. Update 19,200 fills a 50-row chunk, so its row is drained before the final evaluation starts. A cut during the final evaluation therefore always leaves a 19,200 row, and that is the first case above. |
| Last step row 19,100, clean file, no H evidence | (ii): completed ≤ 19,149, unfinished; eligible if the rest holds |
| Partial last line in `steps.jsonl` | unknown: (四) |
| `TRUNCATED.json` present | unknown: (四) |
| Record phase finalization (budget error in `_finish`) | H reached: no retry, judged by the gates; no completion, so a definitive failure |
| Completed H, completion present, gates pass | pass (branch 2) |
| Completed H, gates fail | definitive failure (branch 2) |

## Item 2: record agreement on every cutoff route

**General rule (G, §2).** When a failure record and a recorder failure row both exist, they must agree exactly on error, phase and `last_completed_update`, whichever evidence proves the cutoff. Progress evidence must not contradict the record; for example, no step or diagnostic row may have an update above the record's last. Any disagreement places the attempt in (四). G is a condition of (一) and (二).

| Case | v4 outcome |
|---|---|
| Valid bounded-call stderr; budget record says last 9,600; failure row says last 9,550 | G fails: (四) |
| `overdue_terminated`; record and row agree; a step row at 9,650 while the record says 9,600 | G fails: (四) |
| Bounded-call stderr; no record; no failure row | G holds trivially; continue with the other conditions |
| Budget failure row without a record | (四) (§2 C) |

## Wording

- **Tail (§2 E).** A returned partial rescale line is already a definitive failure under D3. Only an interrupted event that left no durable bytes is unknown. The consequence sentence says "including a fallback that left no bytes".
- **Directory absence (§2 (二)).** This now requires the accepted readback to attest explicitly that `training/` is absent. Supervisor v14 does not attest it, so the route is unavailable for the original batch. A step-0 row without update evidence still goes to (四).
- **N_c.** It is now the maximum over committed validation points, written step rows and diagnostic or anomaly rows. An anomaly row can be up to 49 updates beyond the last drained step row, and is still at or below the true progress.
