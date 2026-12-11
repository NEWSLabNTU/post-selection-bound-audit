# CL992-T1 prelaunch WALK/EVIDENCE r2 — seed 06, review draft

Tier 1 - if the prelaunch evidence is interpreted incorrectly an unreleased run may be recommended; recovered by withholding release and reviewing the original receipts.
Action: none

Scope: local handoff for a future separate formal release, not a release or launch order. The owner approved the corrected interpretation and continuation of preparation in the 00:13 chat reply. The original frozen registration and original receipts remain unchanged. No remote configuration or launcher was staged or executed for this preparation.

| Walk item | Evidence and disposition |
|---|---|
| W1/W2 frozen cache and sample membership | P10 on seed 08 supplied the frozen 100-root manifest. Seed 06 loaded 486484 records from those 100 roots. #2495 compared both retained JSONL manifests as multisets of complete rows (not a set that drops duplicates): identical 486484 unique rows, zero excess rows either way, 103 positions match. Original hash mismatch is order only. [C01][C02] |
| W3/W5 configuration and launcher | The three local drafts retain same-seed nuPlan model and optimization settings. The original config-diff record shows allowed changes and rejects a changed batch; the readcheck data comparison rejects a changed path map. All three formal drafts resolve and pass the flow check off-host with POSIX path semantics. The launch draft invokes the same bound inner launcher, with a SHA supplied by a future formal release rather than inferred as approval from a file. The outer nuPlan dispatcher, its queue and configuration generator were not repurposed. These are local drafts, not a production preflight. [C03][C04][C05][C07][C08][C09] |
| W4 device | GPU1 was read as a full non-MIG device and unoccupied in the original data-only receipt at start; this is not current occupancy evidence. Re-read GPU1 and free space at release/launch. The original MIG production is not part of this run. [C02] |
| W6 data readcheck | Existing #2493 entry exited 0 at stopped_after_data and before train fit. Its wrapper exited 1 on the P10 ordered hash comparison; the later checkpoint inventory was not run. This is retained as the original result. The owner-approved only-read #2495 resolved the content discrepancy without a second GPU run [C01]. The standalone readcheck phase is server_test as separately approved; formal phase is unchanged. [C01][C02][C10] |
| W8 same-seed ordered comparison | Keep registration §3.4: compare formal 06 run_start with the retained 06 readcheck's run_start, not P10 seed 08. The reference is read from the already-written lineage, not substituted in either file. The local check accepts the original digest and rejects a copy differing by one character. The live same-seed comparison remains pending the actual authorized formal run_start. Seeds 07/08 still need their own segment readcheck before their formal launch. [C02][C06][C11] |
| W10/W11 status and failure | The local status script reads the recorded PID, GPU1 process list, free space against 2 times the configured floor, and last lineage/checkpoint_complete event. A co-tenant is reported, not killed. Only a log-confirmed external interruption can follow the approved new-identity-from-step-zero path [C13]; otherwise preserve the original and report. No automatic restart or stop was added. [C12][C13] |

Closed: existing seed-06 data membership evidence, explanation of the ordered mismatch, local scripts and config checks. Still open: independent formal release; binding the exact release bytes and staging them under that release; fresh target resource read; live same-seed comparison after a separately approved launch. The inherited nuPlan budget and stop/application fields were not amended or represented as a WOMD authorization; the bound local-budget path does not use the ledger application backend. The next decision is seed 06 only. [C14]

```claims
C01 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2495_10.2.15.142\stdout.txt | 37fb94de9778044ad40a9c3d9be5b1eb1ccda4ef5dad2fc0f3d908c1e8a84b1c
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\REPORT_CL992_T1_READCHECK_RESULT.md | 85b055c70cd8e0dde4b4955278738b4ca50963afa214c263ea80b85b0bd58949
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\DRAFT_launch_s06_142.sh | 9a9b1911fd35d02dafe993c294e159eb1d47f9068513505fda42ef1352eef700
C04 | exec | T5\cl471_wayformer_training\entry\entry_launcher.py | efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\records\READCHECK_DRAFT_VALIDATION.txt | 1ba98355419652882d296ffaef443e2780fc4ddf005635c418ca4371c984286a
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\compare_s06_same_seed_manifest.py | d9372046a4620b64902a86d7cbf6a80c6e6fa13ee0e8c892dbb6ba25e9ce429f
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\womd-s20261006-v1.formal-draft.json | 2d98a0c1ff691048c2d16dbfd679d8624f6a0c3c04e91af8ae7c1f70ace39cf7
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\womd-s20261007-v1.formal-draft.json | 0fd5e12dfd56516307d6db677e8c69e1a899c6563656bd4d957264ce950208de
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\womd-s20261008-v1.formal-draft.json | c44bb17c1277fbc1d202e7487e663b55dc98df1ee7ce4b9c9673cadef1c7b80f
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\womd-s20261006-v1-readcheck.json | c20e17b6c7ea1d9f2f8674225d73a5dd534c05ce87abbd1dd2da1294d5197866
C11 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\read_s06_formal_status_142.sh | bf8dff2a3c19547c11c118dd39f3df919f195b10dc0b6342e05409d1e7605421
C13 | sha | T5\cl992_wayformer_womd_prelaunch\DISPATCH_CL992_T1_WOMD_S06_READCHECK.md | 4cd9e9caaec7fa76ee0bfda8f9fbca2dbb12b488b3d7ec27806ee92a393d7523
C14 | sha | T5\cl471_wayformer_training\entry\entry_budget.py | 98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219
```
