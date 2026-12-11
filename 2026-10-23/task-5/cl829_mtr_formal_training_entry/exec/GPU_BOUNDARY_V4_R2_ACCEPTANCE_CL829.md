# CL829 GPU boundary v4 r2 acceptance plan

Tier 1 - A false result could reject owned IPC or accept a descriptor with ambiguous provenance. Preserve the original review traces and record the expected outcomes before running the packaged auditor [C01][C03][N01].
Action: none

The v3 ruling governs this local revision. The checks use saved synthetic traces and the offline package [C01][N01].

| Property | Required observations |
|---|---|
| Birth ordering | Preserve the two original review traces. Reproduce the ordered acceptance and interleaved refusal under v3. Require both to pass under packaged v4 and require equivalent split clone3 and fork traces to pass [C01][C02][C03][C04][N01]. |
| Identity and generation | Refuse changed returned PID, absent return, wrong descriptor, child entry before creation, and a reused path with a different generation. Require the intended diagnostic for each case [C01][C02][C03][N01]. |
| Copy, sharing and ambiguity | A later parent open is visible to a shared table and absent from a copied table. A child close changes the parent view only for sharing [C02][C03][N01]. Refuse a shared sibling close during copied birth and one spanning the whole birth, including when the birth has a single trace line. Accept an independent sibling close and a sibling close after the copied birth has already been demonstrated [C01][C02][C03][N01]. |
| Exact package and regression | Verify each manifest member, the source binding, and byte identity of all retained members. Preserve the complete auditor diff. Run the inherited 42 cases and two v2 controls, then 20 concurrency cases including two v3 controls. Preserve preparer and test output as separate files [C02][C03][C04][C05][C06][N01]. |

Record the plan check and its digest before running the preparer or fixtures. The Linux trace and CUDA behavior, installed environment, actual device effects, and target cleanup remain separate validation under the ruling [C01][N01].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v3\RULING_CL829_GPU_V3_CONCURRENCY.md | bad22c0bdca093822b25f977cc92ecb282784ba560b2dff70fc52eb773ca9e17
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\audit_gpu_boundary_v4_r2.py | 9cba6abdd215246482e1481773674eaf002ba263ab74097003170bf2e84518c4
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\check_gpu_boundary_v4_r2_local.py | 524392a85fc8afea75d6da6017ddd9c18097461658d7a4d54144998af841f34b
C04 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v3\audit.py | 1dd654c3399b02f4d023db80e7db2dc3f3341dc101ae04af3818d1ff89395e01
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\prepare_gpu_boundary_v4_r2.py | 80ddf723e6d49dbc88bbb56ede21cc683cacf0a9a13be848ab5c17b591934da3
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\check_gpu_boundary_v3_local.py | 847fecf057a8287e938baa34aa4e339cd26b8fee5ea0569c7dd8b5e738dc32e2
N01 | nocode | Local scope, planned expected observations and separate target review
```
