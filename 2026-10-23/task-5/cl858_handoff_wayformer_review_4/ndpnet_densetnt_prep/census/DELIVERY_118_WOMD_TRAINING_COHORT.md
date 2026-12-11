# Shared WOMD training cohort and three seed orders on 118

Tier 1 - Misstated training membership changes the comparison population. The unmodified source cohort and the four reference order digests permit reconstruction.
Action: none

The completed read covers the 100 WOMD v1.1 training shards on the account-owned NAS, 43,399,739,986 input bytes and 48,379 raw scenarios. All 486,484 reference centers matched their shard, scenario ID and physical track ID. The reference had zero duplicate physical centers. The scan had zero missing centers and zero repeated raw matches. The 118 process returned zero, produced the complete-cohort total and published the three ordered subsequences. The local reconciliation compared the shard identities against the original ordered list, summed all per-shard quantities, and reproduced the earlier shard 00008 controls. [C01][C02][C03][C04][C05][C07][C08]

## Training population

The owner's raw-frame-80 rule retains 387,903 centers (79.7360%) and removes 98,581 (20.2640%). Raw frame 20 is current time, so this selection requires a label at +6 seconds. Requiring all sixty future frames would remove a further 32,303 retained centers. The published cohort includes those centers. Every training center has at least one valid future frame. These measurements concern the fixed WOMD training population. They supply no evaluation filter. [C01][C04][N01]

| Validity condition on the same original center | Eligible centers |
|---|---:|
| Raw 10 | 454,052 |
| Raw 20, the common anchor | 486,484 |
| Raw 50, +3 s | 471,469 |
| Raw 70, +5 s | 415,327 |
| Raw 80, +6 s | 387,903 |
| All three specified endpoints | 384,704 |
| Every raw frame from 21 through 80 | 355,600 |

Counts and joint patterns are in [C01][C02]. In bit order raw 50, 70, 80, the mutually exclusive counts were 000 = 13,105, 001 = 67, 010 = 426, 011 = 1,417, 100 = 56,270, 101 = 1,715, 110 = 28,780, and 111 = 384,704. [C01][C02]

## Inputs for both model builders

The original membership and its three complete seed sequences remain on the shared NAS under `/home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/membership_v1`. The 100 training TFRecords and their original manifest remain under the adjacent `training` directory. The common selection lives on 118 local storage under `/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202`. Per-shard files are `shards/NNNNN.json`. Their `selected_ids` field contains pairs of strings, scenario ID followed by the original target track ID. The shard establishes the corresponding root ID. These per-shard pairs support building model-specific representations independently of data-loader order. [C01][C04][C06]

The atomically published `final` directory contains `membership.jsonl` and `order_20261006.jsonl`, `order_20261007.jsonl`, `order_20261008.jsonl`. Each has 387,903 rows. The writer streamed each original file, checked its source digest, copied each selected line verbatim in its original sequence, and checked the complete physical-key set against the selection with no duplicate. The four selected output digests appear in `final/selection.json` and in the local copy of the aggregate receipt. Both builders received the final paths and digests. [C01][C03][C04][C06][N01]

The 118 build entry directly statted each of the four selected JSONL files at 111,015,458 B, totaling 444,061,832 B. The 1,013 B selection manifest brings the final directory files to 444,062,845 B. The 100 per-shard selection files total 10,587,243 B. The two directories therefore contain 454,650,088 B (0.455 GB) of logical file payload. These sizes exclude filesystem allocation overhead. [C10][C11][C12]

The elapsed time to the census total was 1,516.915 seconds, including waiting for training-source shards to land. Final order projection finished at 1,527.006 seconds. This describes one overlapping preparation run. New-model training throughput remains outside this measurement. The earlier 241 attempt and its specifically identified reader's verified exit are documented separately. [C01][C03][C09]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\coverage_total.json | 1bda1af5577bb0bbea7195f9654461aa4d4c64faab8e059f50176cd4533ecd29
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\coverage_by_shard.jsonl | 21304e429bc3e9850bc7d5c8014eb0379a1674454708747293d388027044943c
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\census118_20261202_212449\meta.json | fe24fdafde1e0d07452faa3bb3335429765f6eae6bfdba403c090c3dd5cab9c6
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\training_masks_118.py | 7f8eafcd4f07476c6424886a41855953c80949a067bf01842532df66d48fe437
C05 | sha | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\census118_20261202_212449\stdout.txt | a0f577287a13aba84ae77be8a59533b98e575ed663fcf4466294b894f360cf8a
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shard00008_training_support.json | be4e8c508a45a1aebe8402392a47e59cd00bc7a35a0bf83a08cd5033c931ee80
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shard00008_endpoint_support.json | fe4058f37fb72f9d1135ba72c622f723264ca6d4a350f266e3be52d59c85fa62
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\STATUS_TRAINING_MASK_CENSUS.md | abe46be6d187d0ca5ea705e9128e87132e98538162a6a790922566bdcb162ac7
C10 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\full_build_118.txt | regex ^cohort_bytes 111015458 | exactly 4
C11 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\full_build_118.txt | regex ^cohort_bytes 1013 | exactly 1
C12 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\full_build_118.txt | regex ^shard_selection_files 100 bytes 10587243 | exactly 1
N01 | nocode | Owner's approved selection rule and coordinator's handoff.
```
