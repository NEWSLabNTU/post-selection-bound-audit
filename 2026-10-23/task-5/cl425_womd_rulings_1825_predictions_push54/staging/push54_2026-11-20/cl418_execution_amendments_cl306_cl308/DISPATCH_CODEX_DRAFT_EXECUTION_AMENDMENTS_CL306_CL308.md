# Dispatch: draft the execution amendments of CL306 and CL308 for WOMD addendum 04 (to a fresh Codex session)

Written 2026-11-20 17:26 (UTC+08:00) by the reviewer. Open a fresh Codex session that has not drafted or reviewed WOMD addendum 04, CL306 or CL308. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

WOMD addendum 04 cannot be frozen until two execution specifications say what the addendum now requires. Both exist as v0.2 and were written before several rulings. Write one amendment for each. An amendment is a short document that changes named clauses of its specification and leaves everything else in force. After your delivery another Codex session reviews both, the reviewer gates them, and they are pushed for a timestamp; only then does the lead approve the addendum, after which the WOMD evaluation labels are read once per seed.

## Rules

- A drafting task on documents. Run no study code, connect to no server, and open no WOMD evaluation label, prediction shard, per-window or per-scene result, split-list entry, held-out or sealed data.
- Check each SHA-256 below first and stop if one differs.
- Every clause you write must rest on a line of a source listed here, cited as `file:line` after you have opened it. Where the sources leave a choice open, do not choose: list it under "Open choices for the lead" in the notes file, with the options and what each implies.
- Do not change any rule on the production side of CL308 (its sections 2–5: rosters, gates, positive production, sealing). The lead has ruled that the amendment touches the downstream reader contract only.
- Do not restate the addendum's science. Refer to its sections and items by name; give the addendum's version and SHA-256 as "bound at scientific freeze", because the addendum has one more revision to come.
- If two sources conflict, stop on that clause and report both; do not reconcile them yourself.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

- `cl306_womd_wrapper_port_and_window_order\SPEC_CL306_v0_2.md` — `0bc77729cd21eeb438cda8ba6f5c9e86e7cf022a91427f992a8d33b65e7bf863`
- `cl308_womd_noise_controls_presealing\SPEC_CL308_v0_2.md` — `5e17c74b63200563d022682f3b3bcd22d02fe2ac136e584b7d89c6e81d43c88b`
- `cl366_draft_womd_addendum04_v0_11\out\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_14.md` — `a17e5c2b403f1c3baa22237fd19a9a0c5e6b4d4602d65c16fe68bebed35648d4`
- Its confirmation `cl415_gate_push53_cl286_rev04_womd_v0_14\CONFIRMATION_WOMD_ADDENDUM04_v0_14.md` — `8ecb29a6ae4ffbfd10aa4863e5d297281732a8d3e0a78c9030675204681ec640` (sections 4 and 6 list what the amendments must supply)
- The rulings: `cl390_rulings_rounds_29_31\RULINGS_2026-11-20_1047_rounds_29_31.md` — `09d7a48693e3f3f36f1e523a821b65384c2ea60a027146b590374d5fd843de23`; `cl399_rulings_1219_gate_cl268\RULINGS_2026-11-20_1219_thirteen_items.md` — `12e739dc7c3bb50bf4386825670df4a368700ef8612fbb31bbcb9ca3f2c7cc15`; `cl405_rulings_1254\RULINGS_2026-11-20_1254_Q4_Q10_Q11.md` — `1e4c682d551bdaaaa7d33992f8e3e5922276bb5a457b62e517ce77d170f546f3`; `cl407_rulings_1306\RULINGS_2026-11-20_1306_two_confirmations.md` — `d9e8f3e949b60303b08707747b88ab91055e5ce323a0499d42628360a969928f`
- The frozen noise-controls addendum 03 (step 1a, T′ and S′): `cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` — `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504`
- The files the two specifications bind are listed in `BOUND_FILES_CL306_v0_2.txt` and `BOUND_FILES_CL308_v0_2.txt` in their folders; open the ones a clause of yours depends on.

## What the amendments must contain

Section 9 of the addendum (the rows on the cross-seed wrapper specification, on the two execution amendments, and on the step-1a field and output contract) and sections 4 and 6 of the confirmation state the requirements. In the reviewer's reading they are the following; check each against the sources and report any that you cannot find there.

**Amendment 01 to CL306 (wrappers and window order)**

1. **The resampling matrix.** `SPEC_CL306_v0_2.md` line 21 generates 2,000 rows. The addendum uses one shared matrix of 20,000 rows; quantities of the frozen registration's items 1–8 use its first 2,000 rows, the addendum's own bands use all 20,000. State the generation call, the binding of its bytes, and the requirement that the first 2,000 rows be verified to equal the matrix the frozen registration specifies. Do not assert that equality from the generator's documentation; require it as a check with its own receipt.
2. **The final ordering rule.** The rule that orders the final evaluation windows, and through it the window ordinals of the random streams of the frozen items 4, 5 and 8 and the row order of the scene resampling, is bound here in words. The actual list of windows arises only in the authorized reads; say so.
3. **The wrapper threshold `m_mm`.** For every ordinary seed pair and every N2 pair: its source, population, unit and reference seed, kept apart from the endpoint margin Δ_W, as the addendum's items 9 and 10 (clause 5) decide. Replace the literal selector `day-equal mean` of the two nuPlan wrapper tables by its scene-equal counterpart and bind it at every output, selection and check. State that the CL168 tables T3 and T4 are produced before CL176 runs.
4. **The step-1a field and output contract** (ruled 13:06 to belong to this amendment and to be due before scientific freeze): the roles of source and target seed; the scene table of the final evaluation set; the original winner or an explicit abstention; the mapping of candidate IDs to slots; per-scene action gains and per-scene H′ on the perturbed ledger and per-scene H on the original ledger; the stable scene row order and the 20,000-row indices; which fields may be written to disk and which aggregates and fixed sentences may be output. The implementation and its stand-in verification are not part of this amendment; they are due at final code freeze.
5. **Reader behaviour ruled as P5, P6 and P9** (10:47), including the integrity counts of step 1a and the rule on missing inputs ruled as Q12 (12:19), as the addendum states them.

**Amendment 01 to CL308 (downstream reader contract only)**

6. Line 110 (the 2,000-row matrix) and line 120 (the rule on missing inputs), both in section 6: bring them into line with items 1 and 5 above. Cite the ruling record that locates these two lines and states that nothing on the production side changes (`RULINGS_2026-11-20_1254_Q4_Q10_Q11.md`, the entry on execution amendments).
7. State that the gates before any label is read and the two scorer checks remain governed by CL308 as they stand, and that the time limits of 24 hours per seed and 48 hours for the first pair, already ruled, are the ones in force; cite where.
8. A list of every clause of CL308 v0.2 that the amendment changes, and a statement that all others are unchanged.

## Output

Write in a new folder `D:\Codex\2026-10-23\task-5\cl418_execution_amendments_cl306_cl308\out\`:

- `AMENDMENT_01_SPEC_CL306_v0_2.md`
- `AMENDMENT_01_SPEC_CL308_v0_2.md`
- `BINDINGS_AMENDMENTS_CL306_CL308.md`: for every clause, the source `file:line` you opened, and the SHA-256 of every file cited.
- `NOTES_FOR_REVIEWER_AMENDMENTS.md`: open choices for the lead; anything in items 1–8 above that the sources do not support or contradict; anything the addendum requires of these two specifications that items 1–8 omit; what you did not check.

Write the amendments in English, like the specifications they amend. Print the notes file in your reply with the SHA-256 of all four files.
