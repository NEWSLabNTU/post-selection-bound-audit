# CL999G S04 — Rehearsal handoff
Tier 1 — If incorrect this misstates readiness; recover by correcting the report against the same original evidence.
Action: none. Prepared for 7b and coordinator, not sent. Terminal status verified; no formal held-out labels, new runs or changes.

- Supplement 05 gate receipt _2 ends PASS. The plan digest was recorded at 21:45:38 before the first run (#6523 had only read interfaces) [C02].
- Debug A_04 was inspected separately [C03]; the final full chain is reported below.
- #6553 verified tar, 14 deployed files, 10 retained dependencies, syntax and names and 12/12 existing selftests. The deployment receipt records the server chain binding [C04]. The chain started 23:18:07; stand-ins complete 23:21:39 (2915 windows, 2455 replaceable, 1 nonfinite v0, 11 configs).
- #6558 at 23:58:25 saw chain/rehearse and the Cp partial-write child alive; stray count unchanged at three. The subsequent terminal readback is below.

## Four defects
1. Missing transitive import cl131.native_rows made processes refuse before seal checks; bound the known complete 35-file r3 tree (#6519/#6528/#6531).
2. Wrapper cmd[3:] instead of cmd[4:] shifted args; corrected and set case cwd/absolute paths. Three digest-named dirs written outside intended root left untouched; 7b to decide disposition (#6529/#6530/#6558).
3. Frozen-plan reading of slot minus one mistaken: source ledger uses one-based registered slot and zero-based candidate index. G_direct refused; P_del would have read neighboring deletion. Fixed in join_labels/handcheck; flattened-array offset w*K+o-1 unchanged (#6532–#6536). Record in WALK, do not change frozen bytes.
4. handoff.load returns (arrays, identity, layout), not dict; fixed unpack plus existing validation/system match (#6542/#6551).

Debug-A NAs have fixture explanations: 40 days vs (150,92,1) split, empty same-city flag, Q9 field absent in A but available in derived A′, explicit unusable bootstrap reasons, and B2 AUC 8/12 with a zero-weight class. No values or protected labels copied. These are debug-A observations, not a re-scan of the final case outputs.

## Terminal readback

On 241, the existing g4_05 stand-in chain ended at 00:08:58 Taipei. Readback #6561 at 00:35:59 reports rehearsal rc 0, 14/14 PASS across the 11 case invocations, HANDCHECK PASS with eight reported numerical comparisons, and handcheck rc 0 [C01]. Case A retained 2915 windows, with all 22 registered outputs present and no top-level NA. The seal preceded the three supplementary outputs. The deliberately broken fixtures produced their expected refusals, partial read, integrity exceptions or isolated supplementary skip [C01]. The C leakage check reported zero bytes across all three streams [C01]. Three prior stray directories were unchanged and remain untouched [C01].
The passing stand-in exercises establish behavior on this fixture only. No protected evaluation labels were opened; no formal application was started. No disposition of the three directories is made here.

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6561_10.4.42.241\stdout.txt | f0e71fa33a7e04f2d336fd159aecdc375b4d3df25396e91b5df55b9c62c3704f
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\ACCEPTANCE_PLAN_CL999G_S04.md | 352759fd29fd6703bf65b097e13191ec0691be98289bbee5fdf47c216862ce50
C03 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\records\ssh_6551_stdout.txt | regex EVENT supplementary_done | exactly 1
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\records\ssh_6553_stdout.txt | fbeb5f63f5e8053f5826a9821677c655e6d1d4ea418079a18bd0086006cc6751
```
