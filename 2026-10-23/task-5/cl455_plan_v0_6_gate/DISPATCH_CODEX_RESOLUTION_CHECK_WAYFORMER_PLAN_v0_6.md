# Dispatch: resolution check of the Wayformer nuPlan plan v0.6 (to the Codex session that wrote `REVIEW_WAYFORMER_PLAN_NUPLAN_v0_5.md`)

Written 2026-11-21 12:23 (UTC+08:00) by the reviewer. Do not use the workflow skill, sub-agents or multi-agent orchestration. Same rules as your review: offline, no server, no label or result, write only the file named below.

## Files (check each SHA-256 first; stop if one differs)

- `cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v0_6_DRAFT.md` — `e5dd820d4bfa97b81749a5b515bba55495b5634cd50b981acc77f7ee57383443`
- `cl443_wayformer_plan_v0_3\out\CHANGES_v0_5_TO_v0_6.md` — `b1b81762741e5e7a722bd35f7addb06b11d69b3f175b07d6b373181fec648420`
- Your review: `cl452_final_reviews\REVIEW_WAYFORMER_PLAN_NUPLAN_v0_5.md` — `817a9a9d0e8b149aca770e13e584ef54510956ea9800459ff4a8cf6bfa6bfa2e`
- Rulings since your review: `cl453_reviews_gate_and_rulings\RULINGS_2026-11-21_1157_wayformer_sentences_L_O17_forecasts.md` — `faf9d8d6d2ef460a5ffb394109db8173b7ac9a7bfb2fa652af8c95857d5c4171`; `cl454_rulings_seeds_repair_concentration\RULINGS_2026-11-21_1205_seeds_repair_concentration.md` — `bae538331834042b0b4ad3468225bbea87882bf6d61289d33835333396bb0416`

## What to do

1. For each of M1–M8 and each v0.3 finding you marked "Not resolved" (6, 7, 9, 12, 18): open the v0.6 lines the change log names and state resolved / resolved differently but equivalently / not resolved / resolved wrongly, with `file:line` and the exact replacement text for anything not resolved.
2. The two ruling records: confirm v0.6 says exactly what each says, with the right attribution. One point departs from your M2 proposal on purpose: the three-system concentration row is the arithmetic mean of the three systems' values (`EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md:226`, "computed separately, then averaged with equal weight"), not a share computed on averaged per-window gains. Say whether the frozen texts contradict this reading.
3. Full-text comparison of v0.5 and v0.6: list any difference that corresponds to no review item, finding or ruling.
4. Any new MUST introduced by the v0.6 text itself (a row that cannot be executed as written, a choice left for after labels, an unsigned sentence used as if signed). The reviewer of this dispatch verified that all thirteen frozen originals in the signing table are verbatim and that the six signed sentences are unchanged from v0.5; the roughly 28,000 characters added for M3–M7 were not read by the reviewer — they are yours to check.

Do not reopen what is ruled. No style commentary, no new safeguards, no new analyses.

## Deliver

Write `D:\Codex\2026-10-23\task-5\cl455_plan_v0_6_gate\RESOLUTION_CHECK_WAYFORMER_PLAN_NUPLAN_v0_6.md`, in English: verdict in two lines (ready to freeze once the listed signatures are given / not ready); the resolution table; any remaining MUST with replacement text; what you did not check. Reply with the SHA-256 and the remaining MUST list only.
