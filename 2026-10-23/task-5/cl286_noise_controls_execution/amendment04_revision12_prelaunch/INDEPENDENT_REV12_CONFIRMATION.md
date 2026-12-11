# Independent revision-12 candidate confirmation [C01][C02]
Tier 1 - a wrong confirmation would carry a candidate defect into release; the retained source snapshot and acceptance evidence delimit this decision.
Action: none

Decision: CONFIRM the revision-12 candidate and complete F4 synthetic acceptance for progression into the existing release chain. No new candidate defect requiring a code change was found in this scoped independent review. This is not production release, installation, or development-access approval.[C01][C02][C03][C04][C05][N01]

Reviewer: a separately delegated GPT agent. This is an independent agent reading, not a claim that a different model family was newly consulted.[N01]

| Existing property | Independently examined basis | Finding |
| --- | --- | --- |
| Permitted production delta | Complete retained revision-12 diff; original instruction, S1 and S2; current source snapshot | The production changes are runtime directory synchronization and the truth-stage capacity/recovery changes. S1 explicitly permits the runtime change. The remaining deployed member identities match revision 11.[C01][C06][C07][N01] |
| Pre-access capacity and recovery | Changed functions and their stage/role callers; S10 accepted generation evidence | Stage-start refusal and per-new-role reserve checks precede new accesses. Completed-role restoration precedes the per-role capacity check. Stage-start refusal remains intentional under F4e. Existing evidence eligibility and valid-ack requirements still apply to failed/capacity-refused runs.[C05][C06][N01] |
| Bounded post-read completion | Complete persistence function and role-finalization consumer; retained capacity derivation | The three-record budget is 67,108,864 bytes. Recorded maximum 9,444,798 multiplied by five is 47,223,990, below that budget. Recorded reserve 475,235,563 multiplied by five equals 2,376,177,815. Low-capacity required completion and optional raw-gain disposition remain distinct.[C06][C08][N01] |
| Error and evidence preservation | Role finalization; recovery checks; S2 unchanged exit-code rewrite | A failed required persistence does not become completed; earlier error text is retained separately from later errors. The prior completed-receipt exit-code rewrite remains in the original parent branch.[C03][C04][C06][C07][N01] |
| Candidate identity in F4 | Current 16-member snapshot, S7/S10 executable pins, six returned main-case trees and positive child witness | Current snapshot members match the candidate; Python source identities in all six returned main fixtures match the candidate. Positive native witness names the same runtime and truth digests. Synthetic configuration/freeze identities are appropriately distinct from a future production release.[C01][C02][C05][N01] |
| Existing acceptance | S4, S5, S10 and current main results | Existing accepted unit, regression and remote recovery results are retained. F4main's six original modes close the formerly missing native-main authentication evidence; no extra test suite is requested.[C02][C03][C04][C05] |

The pidfd compatibility changes belong to the synthetic target harness, not the 16-member production release snapshot. They do not justify replacing the production candidate or importing the synthetic wrapper into the formal launch.[C01][C02][N01]

Remaining release conditions are the already recorded CL848 M2–M5 and current release WALK/EVIDENCE disposition: canonical installation/recovery, uncertain-launch and journal-conflict handling, evidence writers and comparisons, exact CL822 binding, cross-line log coordination, and final release/preflight identity. This confirmation neither adds tests nor declares those operational conditions satisfied.[C09][N01]

Reading scope: full retained candidate diff, S1/S2, S4/S5 gates, existing S10 gate, main result and witness, current source snapshot; current changed functions and their recovery/stage/role consumers. Historical accepted tests are credited at their recorded identities rather than rerun. No server connection, label read, production-log read, sealed-judgement read, or candidate edit occurred in this review.[C01][C02][C03][C04][C05][C06][C07][N01]

```claims
C01 | sha | T5\cl286_noise_controls_execution\amendment04_revision12_prelaunch\SOURCE_REVIEW_CANDIDATE_REV12.json | 319419b1fd4e0b3a3f923d47918255e43f0e5aa3e92b49ab4e8b50cab2167f0d
C02 | sha | T5\cl286_noise_controls_execution\amendment04_revision12_prelaunch\F4_CLOSEOUT.md | 5bd5aa966a7846558838348e2f3ac4f55c06e1ed969d26d536d919ed5a5e741e
C03 | sha | T5\cl861_cl286_s4_gate\GATE_CL861_CL849_S4.md | da542d2a3e0312f78d76e827e1b1a793edb32a1de7c4b043493edaad0a0b4eba
C04 | sha | T5\cl862_cl286_s5_gate\GATE_CL862_CL849_S5.md | 84da7f0383b68291c4397781b1d13fda060ef7817c08921be9c0f11be9ac58f2
C05 | sha | T5\cl866_cl286_fable_process_consult\s10_gate_review\GATE_S10.md | d7ee57e4f34087c778a6c50165fd1c95349de941f37d89495b249cb202768504
C06 | sha | T5\cl286_noise_controls_execution\c849\CANDIDATE_REV12_STOP.diff | 6e02e80a68053553fa52a05f4f8c00bbb385dc9b4b03b3d00120db0e6240a889
C07 | sha | T5\cl849_cl286_revision12_capacity_resume\s2\SUPPLEMENT_CL849_S2_KEEP_EXIT_REWRITE.md | 0fb904844d935667c7615cbfff5094525818b2658e01b56f7e34ce69444674dc
C08 | sha | T5\cl286_noise_controls_execution\c849\STAT_DERIVATION.json | 5b966757428c3def3136883f00c2b3d63756ee6bba5b6d19bf34d8bd2d08bd56
C09 | sha | T5\cl848_cl286_gate_cl847_review\GATE_CL848_CL847_REVIEW_r2.md | aff41564391701a59681b22c55236a93525572595b80c099de2260549152951d
N01 | nocode | Independent review disposition, bounded source reasoning and scope; not a fresh whole-program proof or production approval.
```
