# CL159B: closing confirmation of the policy-stage registration (v0.3)

You reviewed draft v0.2 in this session and wrote `REVIEW_CL159.md` (27 findings). The author has produced v0.3 and a disposition table. This task is a closing confirmation only. Write in English.

## 1. What you may read

Verify each SHA-256 first; stop if any does not match.

| File | SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v0_3_FREEZE_CANDIDATE.md` | `ee8cd9600ab9779af269a748de6305c9d11c9b7491f0d82fae2c79d60eaeb9b4` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\DISPOSITION_CL159.md` | `7758c608fd1c12173ad12e0b598512eccacb52a53eed0aa74495d8e692224d87` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\RULINGS_2026-11-13_1801_1806_post_review.md` | `b9164603b4f6b8cf60190009320c133fb9bd31c255822fcd095121b4b2b8c87a` |
| `D:\Codex\2026-10-23\task-5\cl159_policy_registration_cross_review\REVIEW_CL159.md` (your own review) | `49e8c3b019a3d8c3e3efc252047b801d0db7fb3aa9140f7716f8e1d3ba7e4397` |

You may also re-read any file on the reading list of `PROMPT_CL159_policy_registration_cross_review.md` (same SHA checks). Nothing else. The hard limits of that prompt still apply: no other files, no network, no servers, no code written or run, no file modified, only the one output file below created.

## 2. What has changed in status

The user has now ruled on every pending item (see the rulings file). Design choices covered by those rulings are settled. In particular the user chose, after considering your review: a fallback rule for ego speed instead of stopping on an invalid ego frame (F2); action-level shares only for R_swap, without mixture quantiles (F12); keeping the author's original wording on what nesting removes, with one added sentence (F22); removing four reporting items (the joint secondary-metric share, the boundary-swap comparator row, S0-loss tertiles, score quintiles); leaving the gradient-clipping value to the frozen training script, fixed before any label is joined (F6); and not stating that the update budget is tighter for G_direct.

Do not re-argue these choices. For each of them, judge only whether v0.3 states the chosen rule faithfully, consistently and in a way that can be implemented uniquely.

## 3. What to do

**C1.** For each of your 27 findings give one status: RESOLVED; RESOLVED DIFFERENTLY (the author used another fix; say in one sentence whether that fix removes the defect you identified); NOT RESOLVED (quote the v0.3 text that still has the defect); NO LONGER APPLICABLE (the criticised content was removed).

**C2.** List any new defect that v0.3 introduces and that would let two careful implementers produce different outputs, contradict an upstream document, or leak held-out labels. Only defects of that kind, each with an exact quote from v0.3 and a proposed one-sentence fix. Matters of preference, additional caveats and additional reporting are out of scope.

**C3.** One line: is v0.3 freezable as written, or freezable after the C1/C2 items you marked are fixed?

## 4. Output

Write `D:\Codex\2026-10-23\task-5\cl159_policy_registration_cross_review\CONFIRM_CL159.md` containing: the files read with computed SHA-256; the C1 table (27 rows); the C2 list (or "None"); the C3 line. Then reply in the chat with the SHA-256 of that file, the count of each C1 status, the number of C2 items, and the C3 line.
