# Dispatch: confirmation of the edits in the nuPlan exposure design v0.6 (to the session that checked v0.5)

Written 2026-11-20, after 13:25 (UTC+08:00), by the reviewer. Send to the same Codex session that wrote `RESOLUTION_EXPOSURE_DESIGN_v0_5.md`. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The drafter applied your one MUST and three SHOULD findings. Confirm the edits and nothing else. After your confirmation the lead decides on the freeze; two predictors are then retrained under this text.

## Rules

As before: an offline document review; no study code, no server, no restricted data or results. Write only your output file. Check each SHA-256 first; stop if one differs.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

- Your resolution check `cl401_gate_v0_5_drafts_and_cl286_resolution\RESOLUTION_EXPOSURE_DESIGN_v0_5.md` — `c653064ffc4d396240ddae69915077ba740ccc95b9352969ab7cff52acad4db8`
- The revise dispatch `cl404_gate_exposure_resolution\DISPATCH_CODEX_REVISE_EXPOSURE_DESIGN_v0_6.md` — `e87860178b0efe1862eb0d957ae85ee47fe6c60a8f423688cf153fff1ab792a7`
- The reviewer's gate record `cl408_gate_exposure_v0_6_heldout_resolution\GATE_RECORD_EXPOSURE_v0_6_AND_HELDOUT_RESOLUTION.md` — `acf5e55335dd29888a965613e213f7fbcc2019b160eae63cdfd500e5709ba556` (section 1 only)

In `cl393_draft_exposure_design_v0_4\out\`:
- `EXPOSURE_TEST_DESIGN_v0_6_DRAFT.md` — `1e3a11ff6b0b1f31f435c1ff1a4d07574f5658fcb1a4e45f56fafacdce0def6c`
- `EXPOSURE_TEST_DESIGN_v0_5_DRAFT.md` — `1ed4030f6e41450abf89c520fc8978763d4d595e9a031c0e7cdce90a7bfd40ab`
- `CHANGES_v0_5_to_v0_6.md` — `0daf97ae5e05f73daf5789828e3be49044b57cabacee8938d05549a13b20d879`
- `BINDINGS_EXPOSURE_v0_6.md` — `d052e4aa6015ddd5d74fbba95544e9c3fe2334a17d5961dc47a965d94ef46748`
- `REPORT_CL404_EXPOSURE.md` — `a31aa6555ab3b33cf03126f977821ee284b48286cae7248bea059ab3684c22d0`

## What to check

1. **Your four findings.** For each: resolved or not, with the v0.6 line. For finding 1, state whether two careful implementers following line 137 must now obtain identical endpoints for every band in the report-column table, and name any band for which they still could differ. For finding 4, say whether the variance call and the zero test at lines 173 and 175 leave any numerical choice open that could move the strict comparison of the half-width with 3.1852250056378315 mm.
2. **Nothing else changed.** Diff v0.5 against v0.6 yourself. Confirm that every changed line belongs to one of the seven items of the revise dispatch, and that the T3 rule (v0.5 line 171) is byte-identical.
3. **Marker removal.** The four "待确认" groups became "〔裁定：11-20 12:19 记录〕". Confirm that no rule text changed in those paragraphs apart from the rewrite of the random-stream paragraph.
4. **Held-out references.** Four citations of the held-out draft's line numbers were replaced by section names with "version and SHA-256 bound by 7b". Confirm that no rule of this design now depends on a held-out rule that the design itself does not state or delegate. The gate record notes that line 235 still refers to "Q9"; say whether that label should be replaced by a section name.
5. **New faults**, if any, limited to the changed lines and their immediate consequences.

## Output

Write `D:\Codex\2026-10-23\task-5\cl408_gate_exposure_v0_6_heldout_resolution\CONFIRMATION_EXPOSURE_DESIGN_v0_6.md`, then print it in your reply with its SHA-256. Keep it short: a four-row table for item 1, one paragraph each for items 2–5, what you did not check, and a last line: "Ready to freeze: yes" or "Ready to freeze after the listed edits: N MUST".
