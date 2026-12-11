# Gate: CL999F dispatch for the formal label-free apply run of held-out round 2 (r3 driver, 241, CPU), after the plan push

Tier 3 - if this gate is wrong, the sealed pre-label package is not the registered one, or a failure after the policy step is retried as a second look; recovered by: none after the seal manifest is written.
Action: none

Written 2026-12-08 14:52, coordinator session 「科研（6）」, skills release `T5\cl635_skills_release_active`, reviewer tools v6 r3. The dispatch names three conditions for sending: the cross-family review handled, the supplementary-analysis plan timestamped, and the coordinator's release [C01].

## Verdict

- After one in-place edit (below), the dispatch may go to 「留出套用连接」 [C01].
- The plan was pushed in commit 775414ec at 14:50:02 and verified from a fresh clone [C02][C03].
- The bound driver is the one the dispatch names [C04]; the policy step sits at r3 line 648, after the per-system loader, handoff decode and eligibility, and before the staging call at line 660 [C05][C06][C07].
- The cross-family review's verdict was "launch after the listed fixes" [C08]; the response adopts the blockers [C09].

## Edit required before sending

- Dispatch line 42 still says the next step is to write the supplementary-analysis plan [C10]; the plan is already written and pushed [C02]. Replace that clause so that the next step reads: the seal manifest digest goes into the next push, then the WALK for the held-out label join.

## Check table

| # | Item | Source | Result |
|---|---|---|---|
| 1 | Plan push done and verified | push report | commit and fresh-clone check [C02][C03] |
| 2 | Driver digest | r3 file on the PC | equals the dispatch binding [C04] |
| 3 | Attempt-rule boundary | r3 lines 632, 648, 660 | decode before apply before stage [C05][C06][C07] |
| 4 | Cross-family review and response | review and response files | blockers adopted [C08][C09] |
| 5 | Dispatch receipt | claims receipt _3 | PASS [C11] |
| 6 | Stale next-step clause | dispatch line 42 | to be replaced [C10] |

Remark: the loop runs per system, so a failure at a line before 648 in the second or third system occurs after the first system's policies were applied in memory; nothing is written or read out before line 660, so a retry under the rule is still not a second look [C05][C06][C07][N01].

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999F_APPLY_FORMAL_RUN.md | 7101abb27a9eb1a73a691918afc6ba465ba70216f65824b2a8e109e8d2eafb1a
C02 | output | T5\cl999_push_ho7b_01\REPORT_PUSH_HO7B_01.md | regex commit 775414ec105b560a41b21a5499447e2c23aff5e5 at 2026-12-08T14:50:02 | exactly 1
C03 | output | T5\cl999_push_ho7b_01\REPORT_PUSH_HO7B_01.md | regex DONE: pushed and verified from a fresh clone | exactly 1
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824
C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 632 | contains "load_handoff(entry['handoff']"
C06 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 648 | contains "apply_system(batch, arrays"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 660 | contains "passed = stage(common_batch"
C08 | output | T5\cl999_heldout_protected_build_prep\apply_review_packet\review\REVIEW_APPLY_FORMAL_GPT.md | regex launch after the listed fixes | exactly 1
C09 | sha | T5\cl999_heldout_protected_build_prep\RESPONSE_GPT_APPLY_FORMAL.md | ea462f38c8a85015f6af708ff8c42fb29d7d2134f651afde638f582a0cc04e52
C10 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999F_APPLY_FORMAL_RUN.md | 42 | contains "再写补充分析计划"
C11 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_DISPATCH_CL999F_APPLY_FORMAL_RUN_3.txt | regex ^RESULT: PASS$ | exactly 1
N01 | nocode | the coordinator's reading of the per-system loop in r3, stated as a finding
```
