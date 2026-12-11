# Dispatch: issue CL298 specification v0.2 (Codex, the session that wrote v0.1)

Paste only the text below the line into the Codex session that wrote `SPEC_CL298_v0_1.md`.

---

Revise your CL298 specification to v0.2. You write documents only: you do not run anything, connect to any server, or write implementation code. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Inputs (check each SHA-256 first; stop and report if one differs)

All under `D:\Codex\2026-10-23\task-5\`.

- The independent review of your v0.1: `cl300_codex_review_cl298_and_addendum04\REVIEW_CODEX_CL298_v0_1.md` — `714904a56645e977888b11f0e827ec11cf662a9755d656f2be06bd6844bcb3ee`
- The reviewer's handling of that review (section 二) and of the review of the registration draft: `cl300_codex_review_cl298_and_addendum04\RULINGS_BY_REVIEWER_ON_CODEX_REVIEWS_CL298_AND_ADDENDUM04.md` — `659bf34d6787febffdfacc1ccce6a17cd9116e5af54d3a9b423e7b6f30e8c297`
- The reviewer's six earlier rulings: `cl300_codex_review_cl298_and_addendum04\RULINGS_BY_REVIEWER_CL298_v0_1.md` — `a21a5ff28bbe3915e3f10c1bea5a1583fcb5809c7481bb1c68e6feec165fa160`. Its item 1 says the stop on a stratum empty at both levels was "back-tested"; that is corrected in the file above (implemented on the WOMD path only, failure branch never exercised).
- The registration draft, now v0.5, which replaces v0.4 as the bound definition of every arm, endpoint and reading: `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_5.md` — `4e078a7102cd19964ac69274026588f3c92991f28f666e9c384901549cf85448`
- The user's ruling of 22:50: `cl265_womd_addendum04\RULINGS_2026-11-18_2250_three_confirmations.md` — `42b51b549749c6dd2ace963a720d9e17127655900be029ca2f4a6b1514c819e9`
- Your own v0.1 files and everything they bind (unchanged).

## What to change

1. Apply all nine findings of the review. The three MUST-FIX items as the review words them:
   - scoring and the choice of the winner for S(F0) and S_donor receive only ledger outputs and fitted predictions; the recipient's residual is used afterwards, in a separate call, to realise the fixed winner;
   - the six rulings are written into the specification and the brief as instructions, with no "pending" left: nominal 98.75% for every descriptive band; N6-1se stops with a report when the inner hold-out has fewer than two units; every N6-1se output and contrast carries the label "补充说明 04 未冻结"; the real nuPlan run still does not compute N6-1se;
   - the reading fields of part C use the wording of draft v0.5 section 7 (state tables for W1–W4, the three descriptive contrasts, plus the reported-only contrast N6 − M2), and every part C output stays marked as stand-in.
2. Re-bind every reference to the draft from v0.4 to v0.5 and re-check each cited line number against v0.5. Where v0.5 and v0.4 differ on an arm (units and forced-off windows of N6; the numerical path of S, S_donor and M2; scoped zero extension and tuning; the N6-1se example), follow v0.5; if v0.5 disagrees with the delivered CL259 or CL290 code on any window, do not choose: list it in the notes for the reviewer.
3. Add one synthetic test that builds an input with a stratum empty at both the decile and the three-tier level and confirms that the strict path raises; and state in the specification, as the review's finding 8 asks, what part B and part C each establish and the four groups of WOMD-only paths that neither covers.
4. Add to the brief: at the first connection to 241, record `date -Ins` on 241 and the local clock reading taken at the same moment, and report the offset (a record of an earlier task has a document time that cannot be ordered against a server time).
5. Change nothing else: no arm, grid, endpoint or stop line beyond what the review, the rulings and v0.5 require.

## Output

In `D:\Codex\2026-10-23\task-5\cl298_womd_one_forward_port\` (do not modify or delete the v0.1 files):

- `SPEC_CL298_v0_2.md`
- `PROMPT_CL298_v0_2.md` (the brief for the executor; it must say: no workflow skill, no sub-agents, no multi-agent orchestration)
- `BOUND_FILES_CL298_v0_2.txt`
- `CHANGES_CL298_v0_1_to_v0_2.md`: one row per finding (9) and per ruling (6), with the section and line of v0.2 that implements it
- `NOTES_FOR_REVIEWER_CL298_v0_2.md`: only items you could not settle from the inputs; write "none" if there are none

Reply with the five paths and their SHA-256, and the list of open items if any. This specification will be pushed to the timestamp repository before it is dispatched; do not dispatch it yourself.
