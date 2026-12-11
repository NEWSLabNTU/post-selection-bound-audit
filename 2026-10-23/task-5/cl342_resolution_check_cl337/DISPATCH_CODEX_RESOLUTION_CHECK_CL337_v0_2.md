# Dispatch: resolution check of the CL337 drafts v0.2 (Codex, the session that wrote REVIEW_CODEX_CL337_v0_1)

Paste only the text below the line into the Codex session that wrote `REVIEW_CODEX_CL337_v0_1.md`.

---

The drafter has revised the three CL337 drafts to v0.2 in response to your review. Check only whether each of your findings is resolved and whether the revision introduced new errors or inconsistencies; do not repeat the full review. You write one report only. Do not edit any file, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration. Your earlier rules on what you may open still apply: no truth files, no prediction shards, no per-window result files, and never read, list or search for WOMD evaluation labels.

## Inputs

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first; stop if one differs.

**Under check**, in `cl337_noise_addendum03\`:
- `NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_DRAFT_v0_2.md` — `c2b6b99cbce49045e35f4eac4e027e3a11f6a0407b2c842aa2fb2939e6f59b3f`
- `SPEC_CL286_AMENDMENT_01_v0_2.md` — `6612c6cd9d61d6d9777e251a2ca93a01f9ff7b2fb795101c43a2dad3010370bf`
- `WOMD_CARRYOVER_FOR_ADDENDUM04_v0_2.md` — `d481a2e1c5be74fe0534f2415c18d18fd18f14197830647f527a2993004b2057`

**Drafter's supporting files** (to check, not to trust):
- `CHANGES_v0_1_to_v0_2.md` — `e8b987b562fd16c182c635d23d72ddf6fe7197a68d32c1170c518831ae64a6da`
- `CONSISTENCY_CHECK_v0_2.md` — `d02b1afe68d22006dea2974fdd3427f522e1f7ce3bf777c57e6525ae050dfbf0`
- `SOURCES_v0_2.txt` — `fd761da3b581b7f5de536c2fd8ff9f112c0883bd623c24e3dbf61276ddb8a37f`

**To compare against:** the v0.1 files in the same folder: A `85bc909be0dfc55c05352b37ec31358d76262a076597b29ff73a1ab25362e3f6`, B `46646721a10f0e427495bd5c853dbc36ccbee7dc4735ef495224dfd84791c096`, C `db898632f08235e3b4126e12a7421ad334d9a98aa61e51137d078b95e5f97fa7`.

**Your review and the reviewer's handling:**
- `cl339_review_cl337\REVIEW_CODEX_CL337_v0_1.md` — `8a285f4590d782853c639678cf8aea5b0b9a55d33038f5d9b6dc6b233fea78bf`
- `cl341_gate_cl337_review\GATE_RECORD_CL337_REVIEW_AND_CL307.md` — `a4c2b38855ded6d57166b7ae1eaa38d9f4685423c2c73d69cbe428b2cfa6beb3` (section 一)
- `cl341_gate_cl337_review\DISPATCH_CODEX_REVISE_CL337_v0_2.md` — `465d6946b6c0fee7f6bd487e5c49d529df278a3d3951611d0ecf03fee6e161cd`

The frozen texts and code listed in your review dispatch still apply.

## What to check

1. **Each finding.** Classify each of your findings (A1–A3, B1–B5, C1–C2) as resolved, partly resolved, not resolved, or not applied. Give the v0.2 line and the evidence (`file:line`).
2. **The truth-stage driver (B1).** Does the specified launch path now cover every step of your walk-through table? Check that no step's code remains unspecified before the first truth read. Check that the stub run's assertions would catch a hash mismatch before any H5 open, a ≤4-window cell before a prohibited write, a wrapper failure before promotion, and an extra truth open. Check that nothing in it requires a new forward pass, an additional truth read or a change to a sealed file.
3. **The branch-2 literals (A1/B2).** Are they inserted verbatim as in the gate record, identically in A and B, with the ordering rule? Do the exact-output tests cover S-only, S′-only and multiple witnesses?
4. **Nothing else changed.** Compare v0.1 and v0.2 in full and list every difference that is not in the change log.
5. **Consistency.** Is any number, rule or term now stated two ways within or across the three documents?

## Output

Write `D:\Codex\2026-10-23\task-5\cl342_resolution_check_cl337\RESOLUTION_CHECK_CL337_v0_2.md`, then print it in your reply with its SHA-256.

The report contains, in this order:
1. One table per document, with one row per finding: finding, status, v0.2 line, evidence.
2. New findings, each with:
   - severity (MUST, SHOULD or NOTE);
   - the line;
   - the evidence (`file:line`);
   - the smallest fix.
3. What you did not check.
4. One closing line per document: "No MUST finding" or the count.

No praise, no summary of the project.
