# CL1213 | Independent Codex review request for the AutoBot development subgroup plan [C01][C03]
Tier 1 - A biased subgroup rule could mislead interpretation. Review the proposed design before any use.
Action: none

科研（9） · 2026-12-14 21:41 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

Please review the attached plan as an exploratory, post hoc question. Use research-core and research-analysis. Restrict work to the cited local plan, inventory, design documents and public source code. No result values, scores, private logs, data, labels, input caches, server actions, script execution or registration edits. Return an independent written assessment only [C01][C03][C04][C18][N01].

1. Does the paired total-gain difference isolate S(F0) versus N6(F0), including windows without an available swap, with the correct sign, units and three-seed pairing [C04][C05][C06]?
2. Is the 30 m anchor-frame vehicle count comparable across datasets given candidate truncation, masks, duplicate identities and ego removal? Assess the dev-only cut rule, ties, empty groups, coverage and separate treatment of opportunity and speed [C01][C04][C07][C08][C09][C17].
3. Check equal weighting within group, recording and vehicle-day, common-day contrasts, support limits and the proposed paired uncertainty bands. Identify any incompatibility with existing registered methods, dependence across dates and vehicles, or selection bias [C01][C11][C16].
4. Separate a positive high-minus-low contrast from trend and sign reversal. Explain what patterns could arise from changes in swap availability alone. Assess whether the requirement to enter the single future held-out access is feasible without any other read [C01][C04][C12][C13][C14][C15][C18].

Deliver ACCEPT FOR DESIGN or REVISE, cite the exact section for each material issue and propose the minimum correction. Distinguish unresolved empirical coverage from flaws in the proposed reasoning. No permission to run follows from this review [C03][N01].

```claims
C01 | sha | T5\cl1213_autobot_complexity_dev_plan\PLAN_CL1213_AUTOBOT_SCENE_COMPLEXITY_STEP3.md | b755dcac6ba7e8402db1b53dd3aa35246bd24037f40b7a3be0234e4332b6cb56
C02 | sha | T5\cl1213_autobot_complexity_dev_plan\CLAIMS_PLAN_CL1213_AUTOBOT_SCENE_COMPLEXITY_STEP3.txt | dba71dc561735430f4dce475690e5b281d1593bca86c39d9a20e971b71d30605
C03 | sha | T5\cl1212_mtr07_exact_restore\OWNER_CL1212_POSITION.txt | 62371a3ad2df395e8602db15a50f866778d3ed52047b4599d83461e536900117
C04 | sha | T5\cl1209_autobot_complexity_inventory\INVENTORY_CL1209_AUTOBOT_COMPLEXITY_r2.md | 70f3b9b27bf81648b4ad49cc8d1e262e42b9431006372c84f83bbd38dfc23836
C05 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291
C06 | sha | T5\cl1005_multi_object_autobot_dev\code\cl1005_run.py | c986f6b56516047e960abb3b079ffd61010df0a91d00599d8bd40113d85f6b28
C07 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C08 | sha | T5\cl156_policy_stage_registration\REPORT_CL156.md | 771d7d1c535dd9fa5541b7853a4358a3619a1e57f1aa157173c1b8268af5573e
C09 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_entry.py | a7ada609a47539c7a81753bad55889052fc9669e280a27dad9a9e3542e33fbf3
C11 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_common.py | f3d6c0d5fa915f66c881dd671d3697b759a699796f79b26f08870afe7603408b
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_core.py | cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0
C14 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\DISPATCH_CL1183_MULTIOBJ_HELDOUT_LABEL_FREE_PREP.md | 697fc48ce8a478c0bc860790f77d0abc9b285650ad746f1ce9129200b01b0374
C15 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_stats.py | fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1
C17 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_child.py | 3d58f6b58b725033baa2989f91cf5f6970fd6a254660a521fb5655407299025e
C18 | sha | T5\cl1208_multiobj_heldout_prelaunch\GATE_SIGN_CL1208_HELDOUT_MULTI_DRAFT.md | 1c09eee93da29f6ffdb4065e6be8971d9cdb009e8f2f0ba3fb7b2910ba7d4f27
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
