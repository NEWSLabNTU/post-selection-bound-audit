# Dispatch: confirmation of the edits in WOMD addendum 04 v0.14 (to the session that checked v0.13)

Written 2026-11-20 16:58 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `RESOLUTION_WOMD_ADDENDUM04_v0_13.md`. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The drafter applied your four MUST and three SHOULD findings and the lead's rulings of 12:19 and 12:54. Confirm the edits. After your confirmation one last revision collects your edits, the status updates and the lead's remaining rulings; the lead then decides on the scientific freeze, after which the WOMD evaluation labels are read once per seed under this text.

## Rules

An offline document review: no study code run, no server, no WOMD evaluation label, prediction shard, per-window or per-scene result, split-list entry, held-out or sealed data. You may read the specifications and reports the draft cites. Write only your output file. Check each SHA-256 first and stop if one differs.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

- Your resolution check `cl402_gate_womd_v0_13\RESOLUTION_WOMD_ADDENDUM04_v0_13.md` — `953f4db96fa5aa74f6df6bbbc20c8b9e1fd3c958859f24890f72ffb95c7e2ede`
- The revise dispatch `cl406_gate_womd_resolution\DISPATCH_CLAUDE_CODE_REVISE_WOMD_ADDENDUM04_v0_14.md` — `0f0c216f05750165f13800bf50527599d0d68ba57ab8a5b343bc4b87dea7ce48`
- The rulings `cl399_rulings_1219_gate_cl268\RULINGS_2026-11-20_1219_thirteen_items.md` — `12e739dc7c3bb50bf4386825670df4a368700ef8612fbb31bbcb9ca3f2c7cc15`; `cl405_rulings_1254\RULINGS_2026-11-20_1254_Q4_Q10_Q11.md` — `1e4c682d551bdaaaa7d33992f8e3e5922276bb5a457b62e517ce77d170f546f3`; `cl407_rulings_1306\RULINGS_2026-11-20_1306_two_confirmations.md` — `d9e8f3e949b60303b08707747b88ab91055e5ce323a0499d42628360a969928f`

In `cl366_draft_womd_addendum04_v0_11\out\`:
- `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_14.md` — `a17e5c2b403f1c3baa22237fd19a9a0c5e6b4d4602d65c16fe68bebed35648d4`
- `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_13.md` — `b3620f8919338c55b5181d86e5db703af7d7a22d4171267b93ca83cd7512d072`
- `CHANGES_v0_13_to_v0_14.md` — `4bc14fc58fd43715e2596a8130a84cd172c0a712271e31e64a5b17c0c89af3b7`
- `PENDING_CONFIRMATIONS_v0_14.md` — `694d24ef4000b76bd0e486499e7cc9ae4eb4c6d63dc8cdc23a43739e8741da82`
- `REPORT_CL406_WOMD.md` — `ce6d5137ae3bc07552026a350e5833dfa34c345057dcabab697b918157e95924`

## What the reviewer already checked

A zero-context diff of v0.13 against v0.14 has 23 blocks. The four external citations of the equality table (`SPEC_CL308_v0_2.md` lines 49 and 120, `SPEC_CL247_v1_0.md` line 38, `cl168_cross.py` lines 108–110) say what the table says. Do your own checks; do not rely on these.

Three things the reviewer will correct in the last revision whatever you find, so do not report them as findings: the version table gives the writing time of v0.14 as "16:4x"; the status column says that the push of v0.12 and v0.13 is unverified (both went out with push 53, commit `50dc6308b45ba53bb7deb6decf549abe5a61e390`, 2026-11-20 16:45:58); and the two passages marked "审查方补充，待确认" (the disclosure of the two yes/no results of CL268, and the split of the step-1a row) were confirmed by the lead at 13:06 (the cl407 record above), after the revise dispatch was written.

## What to check

1. **Your four MUST and three SHOULD findings.** For each: resolved or not, with the v0.14 line.
2. **Nothing else changed.** Diff v0.13 against v0.14 yourself. Confirm that every changed line belongs to one of the thirteen items of the revise dispatch, and that the eight English paper sentences, the two diagnostic sentences and the eight disclosures of appendix A are byte-identical.
3. **MUST 1 in context (the Q12 paragraph of items 9 and 10).** Read the new sentence together with the rule on integrity failures at 0.01 m and with section 7's missing-number rules. Is there any combination of a missing R point, a missing 0.1 m band, a defined negative witness and a step-1a integrity failure for which two readers would act differently?
4. **MUST 2 and MUST 3: the "when required" column of section 9.** For every row, say whether its deadline is consistent with the five-step order of section 8 item 9, with `SPEC_CL308_v0_2.md` lines 9–11, 41, 49–52 and 106, and with the 12:54 ruling. Name any row whose deadline cannot be met in the stated order, and any prerequisite of a step that has no row.
5. **MUST 4.** Is the order "prerequisite rows complete, then the lead approves the exact bytes, then the timestamp push completes step 2" now free of circularity everywhere it is stated (section 8 item 9 step 2, the "when required" paragraph, the two rows at the end of the table)?
6. **The scientific-freeze prerequisites as a list.** List every row marked "科学冻结" with its present status. The reviewer reads this list as the work that remains before the lead can approve: the execution amendments of CL306 and CL308 (reviewed and pushed), the step-1a field and output contract, the final `WOMD_PREDICTIONS`, the binding of the final ranking rule, the P2 status sentence. Say whether anything is missing from it or does not belong on it.
7. **The equality table.** Are the five qualified rows consistent with the body, and does every row's section-and-item reference lead to one place only?
8. **The three open choices** (`PENDING_CONFIRMATIONS_v0_14.md`, C1, C2, C6). Give your recommendation on each in two sentences at most. The lead decides.
9. **New faults**, limited to the changed lines and their immediate consequences.

## Output

Write `D:\Codex\2026-10-23\task-5\cl415_gate_push53_cl286_rev04_womd_v0_14\CONFIRMATION_WOMD_ADDENDUM04_v0_14.md`, then print it in your reply with its SHA-256. A seven-row table for item 1; one short paragraph, list or table for each of items 2–9; what you did not check; and a last line: "Ready for the last revision: 0 MUST" or "Edits required: N MUST".
