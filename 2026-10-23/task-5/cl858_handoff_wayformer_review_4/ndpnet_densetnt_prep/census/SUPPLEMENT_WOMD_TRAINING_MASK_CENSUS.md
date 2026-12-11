# WOMD training cohort supervision-mask census

Tier 1 - Incorrect coverage changes a decision about excluding training centers. The original membership and training shards permit a repeat.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\training_mask_census_241.sh

Issued 2026-12-02 20:49 (Taipei). This supplement extends the measured training-shard endpoint count to every training shard listed by the bound inventory. Its purpose is to quantify the population lost under alternative endpoint requirements before the owner chooses the training recipe. The bound historical training population supplies the denominator [C02]. Use the active research release and v4 discipline. [C01][C02][C03][C04][N01]

Execute the bound shell input through the task-local byte-identical logged transport on host 241. First command reads card status. Stream the named raw TFRecords sequentially using the previously working ScenarioNet interpreter and decoder. Read the small source-inventory digest and the physical-membership digest, then join on shard and physical scene/track ID. The counts use time-index validity bits [C05]. The elapsed time, shard identifiers and aggregate counts return to the PC. Do not install packages, export per-record data, create remote files, allocate a GPU or change a dataset. [C01][C05][C06][N01]

Acceptance plan, recorded before running. For every shard, the unique matched and unmatched reference centers must reconstruct its physical denominator. Report raw duplicate matches and repeated reference identities separately. Endpoints are an ordered three-bit pattern at frames 50, 70, 80. Its eight disjoint cells must reconstruct the unique matched denominator. Count anchor validity at frames 10 and 20, any and complete supervision over frames 21 through 80, and each endpoint marginal. The complete-cohort counts must be sums of the per-shard counts. A dropped member or a duplicate raw match cannot increase the numerator. Compare shared fields for 00008 directly to both bound single-shard receipts. Inspect the stored remote exit code. Report any actual discrepancy with its count. [C02][C03][C05][C07][C08][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # static rejection predicate in transport
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # static rejection predicate in transport
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\ssh_log.py
READ | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
READ | 241 | /mnt/evo/thsxw/womd_train/raw/training
READ | 241 | /home/thsxw/mtr_formal_241/membership_v1/membership.jsonl
RUN | 241 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\training_mask_census_241.sh
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\SUPPLEMENT_TRAINING_ENDPOINT_SUPPORT.md | b670456f078990d65e1c1e9c56bdd3f6adaa599384c4d2a3fdb62a43e7888924
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_womd_membership_full_v1_verify.txt | 05534692d9b32573959ea6e7b0b53242b810c0f762d1b2801f4f65823dd3484a
C03 | sha | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\training_mask_census_241.sh | 07f521450673198ad42c2722391bed6ec2f24d949ced0c979b371cb73af27adb
C06 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shard00008_endpoint_support.json | fe4058f37fb72f9d1135ba72c622f723264ca6d4a350f266e3be52d59c85fa62
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shard00008_training_support.json | be4e8c508a45a1aebe8402392a47e59cd00bc7a35a0bf83a08cd5033c931ee80
N01 | nocode | Scoped preparation authorization, measurements and reporting protocol.
```
