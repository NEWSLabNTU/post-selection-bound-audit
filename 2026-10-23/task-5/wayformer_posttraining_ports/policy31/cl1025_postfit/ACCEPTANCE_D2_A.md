# CL1025 D2-A acceptance plan
Tier 1 - Synthetic interface rehearsal only; re-run with a new synthetic output root if authorized.
Action: none

Expected values derive from CL1025 r3 section 2, the bound Wayformer runtime and the CL966 D2 launcher. This plan is fixed before the first run. The output is private to the rehearsal; no real label reader is armed. [C01][C02][C03][N01]

| Property | Checker | Expected and source | Must pass | One change must fail |
|---|---|---|---|---|
| D-1 | rehearse_d2.py [C02] | CL966 report comparison within 1e-9; no day table on failure [C03] | independently rebuilt synthetic P7 | make one vehicle-day count twice in one point |
| D-2 | rehearse_d2.py [C02] | SHA-bound Wayformer Delta JSON, not caller-provided numeric [C04] | correct lock JSON | change Delta to AutoBot value |
| D-3 | rehearse_d2.py [C02] | all feature/action/selection/report and fake label inputs under the CL1025 fixture [C01] | generated Wayformer-format inputs | point actions to AutoBot |
| D-4 | rehearse_d2.py [C02] | 31-slot topology, candidate identity, and OOF action digest agree [C01] | six synthetic actions and selections | change one slot |
| D-5 | rehearse_d2.py [C02] | existing output rejected [C03] | a fresh root | repeat with the same root |
| D-6 | rehearse_d2.py [C02] | day-equal aggregation, not windows-weighted [C01] | unequal-size days with equal final weights | use window count as day weight |

The single CPU fixture has all five fake folds, three seeds and unequal day window counts. Own selections are generated from synthetic actions with the real CSV writer, not from a re-fit. Production authorities and live fits are not read. [C02][N01]

```claims
C01 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_d2.py | 92fb7b76b9f2e75b7ac302d3510120e14b26ec02051e119692d751e8e9d63f69
C03 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 00c87c3606cb3c78cc705a05d53b799f022e9ed2ca1787aad2478f32281d9fc8
C04 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\delta_wf_lock_real_01\DELTA_WF.json | de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e
N01 | nocode | Acceptance plan only, no authority to read real labels.
```

