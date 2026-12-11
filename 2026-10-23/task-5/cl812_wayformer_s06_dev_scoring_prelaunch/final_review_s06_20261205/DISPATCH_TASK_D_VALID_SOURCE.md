# Task D development conversion | Target validity provenance
Tier 3 - The result informs a future scoring access. A mistaken claim about mask membership could silently change which trajectory frames enter scores.
Action: read-only

Recipient: original Task D dev conversion production owner, author of task_D/HANDOFF.json. Use the Task C scheduler/converter records that Task D bound for this batch. Return one records-only answer to the forwarding owner for CL812, for the scoring decision. No server invocation, labels, scenario payloads, H5, conversion, scoring, rehearsal, source modification or new checks on data. [C01][C03][C04][N01]

Start with task_D/config/dev_conversion.actual.json and the dev production manifest. A local scheduler source candidate is D:/Codex/2026-10-23/task-4/task_C/code/production_entry.py. Compare its bytes with scheduler_entrypoint_sha256 in the actual config, then trace existing code/launch records to the specific converter and helper used. Scheduler identity alone cannot prove the helper version. Scope: original Task D and Task C chat records, task_D config/reports and handoff, task-4/task_C code, configs, handoff and named local producer/build metadata. Do not follow any reference into scenario data. [C03][C04][C05][N01]

Find the original assignment or enforced schema for ego track state.valid. Cite source paths, lines and full digests for initialization, assignment on observed timesteps, padding/default or missing states, overrides and serialization. Establish why the values reaching the target channel throughout this exact production batch are restricted to zero and one, or identify the first unproven link or documented counterexample. A version-matched construction proof suffices; do not enumerate dataset values. [C01][C04][C05][C06]

Use CL812's existing writer-through-reader trace. An equality check against an earlier build or a smoke check after Boolean casting cannot close membership of the original field. Return one of: established for this batch, contradicted by existing evidence, or unresolved with precise missing artifact, likely custodian and locator. Name the custodian and locator for any Task C helper needed [C04]. Leave scoring changes and any new access to the owner. [C01][C02][C06][N01]

Before work, match the dispatch digest to the adjacent PASS receipt. Use the CL635 check discipline v4 (cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md, separator through end) and reviewer tools v6. Deliver the English finding and its adjacent receipt in the directory containing this dispatch, preserving existing files. Record the metadata sources searched and unavailable items. This dispatch spends neither purpose. [N01]

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.md | 46e847c63817555d1de88b3948c1d5b191ad84789388a74b7e020ef15e463974
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/CLAIMS_HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.txt | 4c02def4d074a04265340346b7e7f16dca2d147ae34bc0a3fb068a06adfe0235
C03 | sha | task_D/HANDOFF.json | 45f29801821d4b64964bd9efe47ff38313910fda3ef208543f67079d1273b53c
C04 | sha | task_D/config/dev_conversion.actual.json | 3321a2cbc7fb3b73b261a120bcd4aea78b0cc8271a007bedd51b1c735f916d8e
C05 | sha | task_D/reports/server/dev_production_manifest.json | 9b5e688bee2d7602aa7d32846726d173420bd2b35a6f9c1265df2e076fc40fe4
C06 | sha | cl447_wayformer_train_h5_build/evidence/s14/real/real/h5/dev-v1-wayformer-full/writer_identity.json | 797a9941e6793ba47499e1632feb4a8514d635fa3349f960f0f66e66a8bfc2b5
N01 | nocode | Owner scope, routing and delivery requirements.
```
