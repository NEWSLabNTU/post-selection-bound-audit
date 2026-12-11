# Dispatch: resolution check of the round-29, round-30 and round-31 packets, v2 (to the CL379 pre-check session)

Written 2026-11-20 00:59 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `PRECHECK_R29_R31_v1.md`. If that session is gone, open a fresh Codex session that has not drafted, reviewed, audited, verified or answered any consultation round of this project, and have it read the pre-check dispatch and the pre-check first. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The drafting session has revised the three packets in response to your pre-check. Check whether each of your findings is resolved, and whether the revision introduced new errors. The packets will then go, unchanged, to two outside respondents who can answer only from the packet.

## Rules

All rules of the pre-check dispatch still apply, in particular the list under **Do not read**, the ban on editing any existing file, and the rule that you write only your output file. Check each SHA-256 below first; stop if one differs.

## Inputs

All in `D:\Codex\2026-10-23\task-5\` unless stated.

Your pre-check and its dispatch:
- `cl379_precheck_rounds_29_31\DISPATCH_CODEX_PRECHECK_ROUNDS_29_31.md` — `0578d4643ccbc6a0acbc4e09d13312cfe82f8c2b3b148ea4749936ee01676d58`
- `cl379_precheck_rounds_29_31\PRECHECK_R29_R31_v1.md` — `7f9ffd4fb5b58f7678e93904e3f45fc0f2e06531ff29f2c9481e188751c61be3`

The revision dispatch the drafter followed:
- `cl382_revise_packets_r29_r31\DISPATCH_CODEX_REVISE_PACKETS_R29_R31_v2.md` — `be51427d62dc66311048146ed053c1e15d4276b39b158f34941c88f95ffb91a7`
- Correction from the reviewer: its line 8 says three SHOULD findings. Your pre-check has four (20–23), and its line 22 asks for all four. The drafter applied all four, which is what was intended.

The drafting dispatch (question list, sources, structure, eight mandated facts):
- `cl373_draft_packets_rounds_29_31\DISPATCH_CODEX_DRAFT_PACKETS_ROUNDS_29_31.md` — `d983980d8f9eae07a418f910ed7869b7d1703c8ee6115c8f224c7ba87194533c`

v1, unchanged, in `cl373_draft_packets_rounds_29_31\out\`:
- `PACKET_ROUND29.md` — `eca5801bb1c313ea1f7d173d77a4925e7101d64727abce476a160252e0b1d6ef`
- `PACKET_ROUND30.md` — `d82ea2d77ea5a0192036d3385c65fb9443e3331dc5c11f774889757df98dda98`
- `PACKET_ROUND31.md` — `5f5e705ad7f7547a50b92ce9a80815db56d812b06b42c839a5afa0be59e1e7e8`
- `SOURCES_R29_R31.md` — `582c555ed6c1040e659adaa48c0920d86c450df1bb683515557b186bf6490704`

**Under review**, v2, same folder:
- `PACKET_ROUND29_v2.md` — `f3734ae37ac5c261aa04149e4509af19bb473632adfe712c11c10bb2aa99089f`
- `PACKET_ROUND30_v2.md` — `aad13ad6fd1bb02f4c56c68179015c0dfec96a999495a3b36ff5de92387141bf`
- `PACKET_ROUND31_v2.md` — `9f0491fbcbaba304465b5dbc14d7a60945003a7f814dd15e2a6356df730b02d5`

The drafter's records (to check, not to trust), same folder:
- `SOURCES_R29_R31_v2.md` — `fe8386cf86df3382e13b29c24ded4c6a24af45c4ba82e565d216e492d1f7341e`
- `CHANGES_v1_to_v2.md` — `95a34decb3bd94a8e93a829c4653b5e6779c27899ab61ae0962b3112b65cc1c8`
- `NOTES_R29_R31_v2.md` — `8a45dc31786562d38d48059ccdc8c0e2c49101347b72e47b60aea50d76a2801b`

## What to check

1. **Each finding, 1–23.** For each finding, give one status:
   - resolved;
   - partly resolved, with what is still missing;
   - not resolved;
   - resolved differently from your smallest fix, with whether the difference is correct.

   Give the v2 packet and line, and the source `file:line` you checked it against.
2. **Every new or changed statement.**
   - Check each new fact, number, definition, threshold and quoted rule against its original `file:line` yourself. The drafter's source list tells you where to look; it is not evidence.
   - In particular, check the points where NOTES says the v2 wording follows the source rather than your proposed fix:
     - the first-round weights are normalised over the whole table;
     - S has its own joint tuning and tie rule, taken from C253;
     - the mixed-fold experiment "remains infeasible as written";
     - the existing CL308 gate order is preserved, and the item-16 correction.
   - For the infeasibility sentence, check that it is a sourced fact and not the drafter's judgement. If it is a judgement, it is a finding.
   - Also check that C253 is a file the drafting dispatch binds, by its SHA (NOTES cites HD:33).
3. **Unchanged text.** Make your own comparison of each v1 packet with its v2. Confirm that every difference maps to a numbered finding in `CHANGES_v1_to_v2.md`, or to a source-filename binding it names. Report any difference that maps to nothing. Confirm that no question was added or removed, and that no option or consequence text changed except where a finding required it.
4. **Scope.** Apply check 4 of the pre-check dispatch to the new text, especially the item-9 development facts:
   - they are labelled development-only and not predictive of the held-out set;
   - no sentence uses them, or any development structure, to reason about the held-out set;
   - no rule is carried between WOMD and nuPlan without a ruling that says so.
5. **Neutrality.** Apply check 7 of the pre-check dispatch to the new text. Check that:
   - the round-26 Codex answer appears only as the source of the fact that a band computed under a fixed fit does not include refitting uncertainty;
   - no new sentence quotes or paraphrases a past answer as an opinion;
   - no new sentence names a proposer.
6. **Consistency.** Apply check 6 of the pre-check dispatch across the three v2 packets, including any number now stated in more than one packet.
7. **Length.** Count whitespace-delimited words per question and per packet, as you did in finding 24. The drafter did not run a count. Report the longest question in each packet and any question over about 900 words.

## Output

Write `D:\Codex\2026-10-23\task-5\cl379_precheck_rounds_29_31\RESOLUTION_R29_R31_v2.md`, then print it in your reply with its SHA-256.

1. **Resolution table.** One row per finding 1–23: number, status, v2 location, evidence.
2. **New findings.** Use the same format as the pre-check: severity (MUST, SHOULD or NOTE), packet and line, evidence `file:line`, and the smallest wording change.
3. **Not checked, and why.**
4. **One line per packet:** "Ready to send" or "Not ready: N MUST".

No praise, no project summary, no proposals for new experiments.
