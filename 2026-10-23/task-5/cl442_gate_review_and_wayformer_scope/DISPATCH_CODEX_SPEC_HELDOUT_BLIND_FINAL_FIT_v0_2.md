# Dispatch: revise the blind final-fit specification to v0.2 (to the Codex session that wrote `SPEC_HELDOUT_BLIND_FINAL_FIT_v0_1.md`)

Written 2026-11-20 23:45 (UTC+08:00) by the reviewer. Do not use the workflow skill, sub-agents or multi-agent orchestration. Same rules as the drafting dispatch (`cl439_heldout_blind_final_fit\DISPATCH_CODEX_DRAFT_SPEC_HELDOUT_BLIND_FINAL_FIT.md`, `946b7554d2895f9a648686579770af81407c9d650f4b2ce05401d9eb4093ed6a`): offline, no server, no development label or result, write only the files named below.

## Inputs

- Your v0.1: `cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_1.md` — `56e8065cb28fcb949061f2da35f32fb7777d32f0e84372105d05748d1943a289`
- Independent review: `cl440_gate_heldout_blind_final_fit_spec\REVIEW_SPEC_HELDOUT_BLIND_FINAL_FIT_v0_1.md` — `5153b951def9ef3765f1c5d9cdb80504b600174507481876653d38b3ae2b6f80`

Check both SHA-256 values first; stop if one differs.

## What to change

The reviewer has verified the factual basis of every finding against the cited code. Apply all of them:

1. **MUST 1** (ridge keep-mask from the computed SD, `cl244_core.py:64–78`): replace the sentence at v0.1 line 30 with the review's text.
2. **MUST 2** (SE reduction order, `cl298_core.py:78–88,397`): replace the SE sentence at line 34 with the review's text. Add `cl298_core.py` (`a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6`) to the Source register.
3. **MUST 3** (in-process read-back of the serialized handoff against the actually selected rows; the digest must cover the interpretation metadata, not only the `.bin`): replace the instructions at line 56 with the review's text and make sections 3, 8 and "To write" consistent with it.
4. **MUST 4** (truth-access journal): replace the recording instructions in section 7 with the review's text. Keep the standing rule that every access is logged; what changes is that partial coverage, failure position, fine timing and diagnostic text stay out of the readable entry.
5. **MUST 5** (file length, existence, publication time, exit status, timing as outputs): append the review's text to section 4 and add the corresponding fixture to the observability row of section 8.
6. **SHOULD 6** (no account topology): replace the account requirement in sections 3, 8 and Open O2 with the review's text. Do not describe a service account, ACL or denied-access demonstration as required.
7. **SHOULD 7 / O1**: the counting convention is settled by the reviewer as the review proposes — one P10 miss per distinct (calibration-table key, window) pair actually looked up by the registered procedure, repeated uses counted once, no extra keys or windows probed, stop on a required double-empty lookup before assignment. Write it into sections 2 and 4 and remove O1 from Open.
8. Review check 6 (clause 11.14 item 3 against clause 11.6): state in section 3 that the numeric verification happens inside the deployment process and that 7b verifies code identity, overall status and the digest of the checked bytes. This is not an Open item.
9. From the review's check 5: add the omitted outputs it lists to the corresponding rows of the static audit (returned objects, exit code 4, creation of the failure directory, the extra RUN_CHECKS fields, the extra per-window columns, the extra return values of the legacy training and scoring functions). From its check 4: note that the legacy P_diff prediction wrapper that stops a batch on one non-finite output (`162/core.py:565–572`) cannot implement the matching-only missing-score branch.

## What stays open

- **O2** and **O4** go to the lead. In v0.2 write them as the review states them — for O4 keep the four-case table and mark (a) and (d) as decided by the texts, (b) and (c) as awaiting a ruling. Do not propose a ruling.
- **O3** and **O5** unchanged.

Change nothing else. No new safeguards, no new tests, no restructuring.

## Deliver

Write `D:\Codex\2026-10-23\task-5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md` and `CHANGES_v0_1_TO_v0_2.md` in the same folder (one row per change: item above, v0.1 line, v0.2 line). Reply with the two SHA-256 values and the remaining Open list only.
