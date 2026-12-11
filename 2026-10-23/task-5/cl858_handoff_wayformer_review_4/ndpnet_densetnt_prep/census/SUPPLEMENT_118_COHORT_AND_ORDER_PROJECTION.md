# Measure supervised endpoints and publish both training populations for the two model lines

Tier 1 - A wrong training-target population changes the scientific comparison. The historical source and the original ordered records remain available for reconstruction.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\training_masks_118.py

Run one foreground CPU reader on 118 following the training-source landing [C01]. Retain the accepted original training records plus all three seed orders as the complete reference population [C02]. Also construct the shared subset whose fixed center has a valid raw frame 80. Training start time is raw frame 20. Full-window validity is a descriptive count. The owner selected the same raw-frame-80-valid subset for both formal training inputs. The complete cohort remains available to quantify exclusions [N01]. The dataset contains training records exclusively [C01]. The 241 scan supplied no usable per-shard count; the known shard 00008 controls remain available [C03][C04][C05].

Use the 118 environment and existing message descriptor through the pinned transport [C06][C07][C08][C09]. The published input filenames become visible after destination verification and atomic publication [C01]. The process waits on the next expected file in its active read, returning partial after a three-minute gap, and it must keep completed selection shards to resume without reading those raw records again [C07]. The PC receives aggregate counts and output digests [C07][C09]. Remote writes are restricted to the model-shared 118 cohort output and contain the physical selected identities per shard followed by the four final subsequences and their metadata [C07].

Acceptance recorded before the first reader. Subject every original physical sample to the same frame-80 validity predicate, report the frames 50/70/80 joint table, full and any supervision over 21–80 and validity at 10/20. A missing center, a duplicate match, a skipped shard or a mismatched source manifest invalidates a population-wide claim. Reconcile the totals against original membership and compare shard 00008 with both stored single-shard receipts [C02][C03][C04][C05][C07]. Retain the selected physical identities at 118 and filter each original seed order and the original membership by the same set, copying exact original lines. The final four files must have identical membership and preserve each original file's own order. Reordering, repeated rows, dropping a center because an intermediate frame is missing, or adding evaluation records constitutes a failure [C02][C07][N01]. Keep the full original source in place at its published path [C01][N01].

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\scenario_descriptor_set.pb
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | /home/thsxw/cl820/cl823/venv/bin/python
NOWRITE | pc | /home/thsxw/cl820/cl823/venv/bin/python # local receiver passes the known 118 interpreter as an argument
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\receive_census_118.py
READ | 118 | /home/thsxw/cl820/cl823/venv
READ | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202
NOWRITE | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202 # writes land at OUTPUT under local 118 home [C07]
WRITE | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\training_masks_118.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\SUPPLEMENT_SINGLE_SHARED_TRAIN_LANDING.md | 570aa07300da75a49278f4d13cdcfcb455fbf08d28a51b73a35251816a612098
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_womd_membership_full_v1_verify.txt | 05534692d9b32573959ea6e7b0b53242b810c0f762d1b2801f4f65823dd3484a
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\STATUS_TRAINING_MASK_CENSUS.md | abe46be6d187d0ca5ea705e9128e87132e98538162a6a790922566bdcb162ac7
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shard00008_training_support.json | be4e8c508a45a1aebe8402392a47e59cd00bc7a35a0bf83a08cd5033c931ee80
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shard00008_endpoint_support.json | fe4058f37fb72f9d1135ba72c622f723264ca6d4a350f266e3be52d59c85fa62
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\scenario_descriptor_set.pb | 3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a
C07 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\training_masks_118.py | 7f8eafcd4f07476c6424886a41855953c80949a067bf01842532df66d48fe437
C08 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C09 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\receive_census_118.py | c091decc1b0d389aec9bc764fc825f2da1a7bf60c3878cc458cc669013dcbb69
N01 | nocode | Owner selected raw80-valid training membership, with complete source retained for accounting.
```
