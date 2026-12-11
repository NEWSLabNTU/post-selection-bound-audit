# Dispatch: resolution check of the nuPlan exposure design v0.5 (to the session that reviewed v0.4)

Written 2026-11-20, after 12:32 (UTC+08:00), by the reviewer. Send to the same Codex session that wrote `REVIEW_EXPOSURE_DESIGN_v0_4.md`. If that session is gone, open a fresh Codex session that has not drafted or reviewed any version of this design or of the held-out registration, and have it read the v0.4 review first. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The drafter revised the design in response to your review. Check whether each finding is resolved and whether the revision introduced new faults. Once this design is frozen, two predictors are retrained for 100 epochs each and a rule in it decides whether to train two more; none of that can be redone cheaply.

## Rules

All rules of your review dispatch still apply: an offline document review. Do not run study code, connect to any server, or open split lists, held-out or sealed data or results, WOMD evaluation labels, prediction shards or per-window result files. Write only your output file. Check each SHA-256 below first; stop if one differs.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

- Your review `cl395_reviews_three_drafts\REVIEW_EXPOSURE_DESIGN_v0_4.md` — `8e7f9c3d75eec503d1bb7feb336a3f41981557ce45f24ccc174a9617ea4ffdcd`
- The revise dispatch `cl398_gate_three_reviews\DISPATCH_CODEX_REVISE_EXPOSURE_DESIGN_v0_5.md` — `4c429e79aa9ca4cafb920339d89af5315df0b6368fc64f8981b53105e8cbe6a5`
- The questions put to the lead `cl398_gate_three_reviews\QUESTIONS_FOR_LEAD_2026-11-20_1204.md` — `07486342044f709265206f614b607b368f7fc151e6183b65b8e8cc38507c03d6`
- The lead's rulings of 11:36 `cl396_rulings_six_items_and_gate_cl250_seed3\RULINGS_2026-11-20_1136_six_items.md` — `5e3a161a4e0c3e12dfac4d987f6c383582c2e966bcd00c1e952d0e6b7a2b1c5b`
- The lead's rulings of 12:19 `cl399_rulings_1219_gate_cl268\RULINGS_2026-11-20_1219_thirteen_items.md` — `12e739dc7c3bb50bf4386825670df4a368700ef8612fbb31bbcb9ca3f2c7cc15`
- The reviewer's gate record `cl401_gate_v0_5_drafts_and_cl286_resolution\GATE_RECORD_V0_5_DRAFTS_AND_CL286_RESOLUTION.md` — `edca0330aa87971e632663b9acf03f3abf58a37d3fbb8924e3c7a8fdf729a528` (section 3 only)

In `cl393_draft_exposure_design_v0_4\out\`:
- `EXPOSURE_TEST_DESIGN_v0_5_DRAFT.md` — `1ed4030f6e41450abf89c520fc8978763d4d595e9a031c0e7cdce90a7bfd40ab`
- `CHANGES_v0_4_to_v0_5.md` — `0a8a51153f2ad279cc9fee1f46c650e33b16c1a425a5fa221458fa6900b10d6a`
- `PENDING_CONFIRMATIONS_EXPOSURE_v0_5.md` — `affa58755f55419e951b9e6de54239392e934a9e04078e5dfdff50fc4afa1e43`
- `BINDINGS_EXPOSURE_v0_5.md` — `2254bb469be359b7f801443286ad648488f10f52361e5b7dfd5e4225389286fc`
- `REPORT_CL398_EXPOSURE.md` — `0597292cd190b708b58ab3ec0d40bb0df8681c2e05b239c81330fcae968ffdb5`

You may open any source the draft cites, as in your review.

## Status of the "pending" paragraphs

The draft marks four groups of paragraphs "待确认" (Q5b, Q6, Q7, Q8). At 12:19 the lead adopted all four as written in the questions file. Treat their content as ruled; the markers will be removed in the next version and are not findings. The companion held-out registration is still being revised; its cross-references will be rebound at freeze and are not findings either, unless a rule in this design depends on a held-out rule that does not exist.

## What to check

1. **Each finding, 1–12.** One status each: resolved; partly resolved, with what is missing; not resolved; or resolved differently from your edit, with whether the difference is sound. Give the v0.5 line.
2. **T3, end to end (§5.4, §5.6, §5.7).** Redo your decision audit on the v0.5 text. Are the rows of both tables mutually exclusive and exhaustive, including every failure you listed? Can any quantity that reveals e, L, U or their sign reach a person before the trigger decision is sealed? Is the numeric rule still exactly the ruled one: seed 20261007 pair only, seven-ID 26-day main domain, equal-block e(J), nominal 95%, add the 20261008 pair if and only if the unrounded half-width is strictly greater than 3.1852250056378315 mm, at most once?
3. **Reproducibility of every band (§5.5).** Given the same day-level inputs, could two careful implementers following the text produce different endpoints? Check in particular:
   - the generator construction, the day ordering, and the order and number of `integers` calls. The gate record notes that line 137 does not say whether a band that uses only the "other" block still draws X and Y first; say whether you agree this is an ambiguity and whether there are others (blocks with zero effective days; the known-city subset; the placebo a_s; the four-model combination);
   - the discard rule for degenerate replicates and the quantile on the retained t*;
   - whether anything computed before the trigger band can change the trigger band.
4. **Abstention arithmetic (§3, §7 item 3)** against the cited specification and code.
5. **The census rule (Q8, §4, §7)**: is every window and every day assigned exactly one of the three states, for each scale and each list?
6. **Two drafter choices** stated in the report: the T2 percentage is not printed; the two-pair difference is first minus added. Say whether either conflicts with a ruling or with your review.
7. **New faults.** Anything the revision broke, any rule carried over from the held-out split or from WOMD into the development analysis or the reverse, and any place where a sentence about what "can be concluded" goes beyond the two fixed fits.

## Output

Write `D:\Codex\2026-10-23\task-5\cl401_gate_v0_5_drafts_and_cl286_resolution\RESOLUTION_EXPOSURE_DESIGN_v0_5.md`, then print it in your reply with its SHA-256.

1. A resolution table, one row per finding 1–12.
2. New findings: severity (MUST, SHOULD or NOTE), section and line, evidence with file:line, the smallest edit.
3. Your answers to items 2–6.
4. What you did not check, and why.
5. A last line: "Ready to freeze after the listed edits: N MUST" (N may be 0).
