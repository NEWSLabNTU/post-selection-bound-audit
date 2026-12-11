# Construct the remaining DenseTNT train packs and time one practical batch size

Tier 1 - Wrong physical order or packing could invalidate a later training launch. The original training source and upstream cohort are retained, and the foreground build is recoverable per shard.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\build_remaining.py

The coordinator authorizes the remaining train-only packs on 118 plus a short batch-time measurement. First use the already verified 00008 database and Linux binary for five updates of sixteen physical samples each on the currently idle GPU 1, with a newly initialized model and the formal Adam/loader settings [C01][C02][C03]. The first update is warm-up. Record each of the remaining four actual loader and compute intervals, memory and usable batch. The first seed's physical order is restricted to accepted members in shard 00008. No checkpoint or formal training process is created. The program exits after this foreground sample. [C03][N01]

After the two model lines have finished their paired media comparisons and the raw transfer and all selections are ready, use the task-owned NVMe destination containing the verified first pack [C04][C05]. Run the original formal per-shard builder under three single-thread CPU workers. The transmitted supervisor [C06] logs every success or failure, rechecks membership bindings of completed shards, sums actual logical and allocated bytes, and retrieves a physical minibatch from each final seed order. An already published pack follows the formal builder's existing selection check. No GPU is used in this stage. A conversion failure preserves separate successful packs for recovery. The coordinator receives unsupported feature exceptions and any discrepancy before an affected shard can be used. Both external training sources and the physical cohort remain read-only. Active release follows the prior 118 build authorization [C07][N01].

Acceptance plan: retain remote exits and the per-shard records, the actual sum against the final training cohort, the memberships and decoded sample batch for every seed, exact size and path, and timed warm/steady calls for the measured microbatch. Missing shards, inconsistent membership or missing seed samples prevent a claim of a complete usable cache. This is preparation of the data and schedule. The unattended formal launch remains a separate decision. [C03][C06][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime
READ | 118 | /home/thsxw/cl820
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202 # reads private run and cache; short order and caches use run02 [C03][C06]
WRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202/run02
READ | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202
NOWRITE | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/membership_v1/order_20261006.jsonl # source order used to select real rows [C03]
NOWRITE | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/training # stream original training files [C06]
READ | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202 # membership is read [C06]
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/shards/00008.json # selected IDs read [C03]
WRITE | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\measure_training_steps.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\build_remaining.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\formal_shard00008.txt | 7738b5f1944cf9d78e9a260183aaed9d96f528aa3a6fd25b5a66495c00d56947
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\corrected_step.txt | be244237bd52a0bc1729479faf0d8349f1d18eae1206f68184b14ad91a98abcd
C03 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\measure_training_steps.py | 9f180d476bb12f786cae22f0ac5b96a297d6c08fc4cc8a11cc7fe897ec2291e7
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\SUPPLEMENT_DENSE_PACK_MEDIA.md | 3781bd810a6494b4f82384e3f9b3dc0a710a5c7f37c40f23f183eb5336ae6a49
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\SUPPLEMENT_SINGLE_SHARED_TRAIN_LANDING.md | 570aa07300da75a49278f4d13cdcfcb455fbf08d28a51b73a35251816a612098
C06 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\build_remaining.py | 26ce9c063499a4e6ad1e5e06fd848cabde398a02ed7bf2021fe625e2d7470ab1
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\SUPPLEMENT_DENSE_LINUX_NATIVE_SAMPLE.md | e037a4f9e84d33d18973f8985a0d9470a428f572946f87ed96cae13cbf2e2cdb
N01 | nocode | Scope, scheduling constraints and acceptance decisions.
```
