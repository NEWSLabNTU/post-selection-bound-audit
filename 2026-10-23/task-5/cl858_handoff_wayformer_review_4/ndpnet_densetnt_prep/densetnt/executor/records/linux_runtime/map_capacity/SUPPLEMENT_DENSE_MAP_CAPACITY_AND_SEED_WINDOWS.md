# Recover oversized Scenario maps and measure the three physical seed windows

Tier 1 - Dropping a road or giving a seed another order would contaminate the model comparison. Original source shards, published packs, a distinct runtime and the ordered cohort remain available.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\finish_packs.py

Real shard 00020 encountered the upstream fixed capacity for 1,000 dense feature IDs [C01][C02]. Keep the old runtime and its independent successful packs. The revised adapter retains every input feature and its original relative order [C03]. The Cython capacity is the larger of the original bound and the largest actual dense ID plus one [C04]. The CPU sample and cohort rules continue to govern [C05]. The revised formal entry adds seed-tagged memory accounting to future epoch checkpoints and retains the build routine [C06]. No formal training is authorized. [N01]

Deploy the revised adapter, generated C and measured formal entry into a fresh run03 private directory, compiling with the target NumPy headers, while existing workers continue to use run02 [C07][C08][C09]. Retry individual failed shards only after their previous attempt terminated [C09][N01], and run at most one additional sequential repair worker while the original three are active. Once the old build has exited, the same supervisor can finish missing shards with three workers, check every database member count and selection digest, sum actual logical and allocated bytes and read the first real minibatch for each of the three final seed orders. The original tasks' source, destination and per-shard acceptance apply [C02][C09][N01].

After the complete local packs are ready, issue three separate foreground processes on the designated idle RTX 4090 GPU 1. Use the first eight true batch-16 minibatches from each final global seed permutation, random initialization by that seed, the formal Adam setup and checkpoint-free exit. Record peak PyTorch allocated and reserved bytes, card UUID, whether an out-of-memory error occurred and the exact measurement window. The training process's full-run peak remains a later observation. The only outputs of these windows are status and timing logs on the PC and private runtime caches, with no formal checkpoint [C10]. [C06][C10][N01]

Use the existing pinned transport under the v4 discipline. An unbuilt center, mismatching cohort hash, bad library or occupied card prevents the affected result. Preserve previous raw exceptions and distinguish pre-correction successful packs from recomputed failures. [C02][C05][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202 # old files are inputs, deployment writes private run03 [C07]
WRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03
READ | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/training
READ | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
WRITE | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\deploy_capacity.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\finish_packs.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\seed_memory.py
```

```claims
C01 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\full_build.txt | 15 | contains "Scenario feature count exceeds native M2I road ID capacity"
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\SUPPLEMENT_DENSE_FULL_PACKS_AND_SHORT_TIMING.md | 95e18e91060a1cd45ca2489ed2055dc341b1d01649b89583f2b6e3e688c8a775
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\scenario_to_m2i.py | c6be75c165b4528ee1b4057859c80516c4fce2c5fbf8b846b4a46f2f02bd2355
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils_cython.pyx | fa236f432a467460778d66e22d4f1314bee421547a88c4c86ac59e64b5b35c29
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\DELIVERY_DENSE_LINUX_KERNEL_FIRST_PACK_AND_BATCH.md | d6092efb93c7b7a786da1bedebd6d72df9d2fa55e19793baeb7b27ca48b93d15
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\womd_dense.py | 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09
C07 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\deploy_capacity.py | 9ee6d1f231095c9c35f205df69a38709ecefb2d6446a9ff0c7d38ce3813a2a14
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\capacity.tar.gz | 409ff0fa6e88778bffd737b197034fdb23b784986c1db4feb66990c86108c440
C09 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\finish_packs.py | 883912cdf7db639517ac1fa9bb89f0e53d75b3822ff89b899c08402ce8d03ff3
C10 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\seed_memory.py | 21fe2352225f3d2de3f36c62ba017a40a8e10a71132150d3f8d309c3ed4d18fb
N01 | nocode | Requested scope, recoverability, requested CPU/GPU scheduling and limits.
```
