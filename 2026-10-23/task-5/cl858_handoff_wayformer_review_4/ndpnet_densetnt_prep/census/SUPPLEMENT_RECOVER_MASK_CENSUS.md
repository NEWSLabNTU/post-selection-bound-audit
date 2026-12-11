# Recover the WOMD training-mask census

Tier 1 - Missing center counts would distort the training recipe decision. Recalculate aggregate counts from the bound original training population.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\resume_training_mask_census_241.sh

The first request timed out before publishing a complete shard [C01][C02]. The membership, raw inputs, scientific quantities, single-shard comparisons and aggregate-only output remain as defined in the original dispatch [C03]. The parent coordinator requested a single sequential source reader with below-normal CPU priority and best-effort low I/O priority. This recovery reads the membership in root order and calculates the source and membership bindings from the same inputs. The admitted source is restricted to the training population [C03]. [C03][C04][N01]

Read card status first and inspect only our own process table for the preceding nice-19 reader [C04]. If it is still present, report its presence and exit. The new one-pass program uses nice 5 and best-effort I/O level 7. It writes its stage, shard and total records to standard output. The local receiver streams them to a new PC receipt directory. When the raw read is again substantially contended, stop this line of 241 work and retain the available measurements for an eventual 118 landing. Validation of a full result requires a zero remote exit, its final membership digest, complete shard coverage, the original count reconciliations and the existing shard 00008 comparison. Use the release named by the original dispatch and retain its scientific acceptance plan. [C02][C03][C04][C05][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\receive_census.py
READ | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
READ | 241 | /mnt/evo/thsxw/womd_train/raw/training
READ | 241 | /home/thsxw/mtr_formal_241/membership_v1/membership.jsonl
RUN | 241 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\resume_training_mask_census_241.sh
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\ssh_log\0002_10.4.42.241\meta.json | 44f8eff873fbc1adef9ef92eb677d4526f7b193eaf18a9b6cb47223d64b32fb2
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\ssh_log\0002_10.4.42.241\stdout.txt | cfa6cfea9179e16892a9509f71c30108c7bb37c3d1da1e8f4320adf1bdc42a4e
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\SUPPLEMENT_WOMD_TRAINING_MASK_CENSUS.md | 284d578b238cabe04f3d349acb209d184c21f6be828ba51292f6916f0e1fed41
C04 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\resume_training_mask_census_241.sh | d89d3be5a199e348f65d0a6083d7fede065c59ff83df53b71663f4154ebb2174
C05 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\receive_census.py | 0675b69bb7be08163092704ea67c2b312e7ef8a8601926684a5aa8444bbaddc0
N01 | nocode | Coordinator's scope and recovery disposition.
```
