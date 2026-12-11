# Measure the highest compressed-input batch in each true seed order

Tier 1 - A window confined to the first shard leaves high-input-load peaks unmeasured. Independent short runs are repeatable.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\seed_memory_heavy.py

The original global first eight minibatches all fell inside the first shard because each seed preserves physical shard groups [C01][C02][C03]. Use SQLite length(data) without decoding to rank every actual complete sixteen-member batch by its summed compressed input bytes in each final physical order [C06]. The earliest maximum breaks ties. Save its batch index, byte total and a consecutive eight-batch window including the maximum, normally starting three batches before it [C06]. Compressed length chooses inputs [C06]. The peak comes from actual GPU execution [C04][C06]. Each seed enters a fresh process with the same designated 118 GPU, native model, random seed, optimizer, peak counters and immediate exit as the preceding approved GPU window [C04][C05]. Read the sealed-in-place local training packs and final member permutations. Record both endpoint physical identities, zero-based row interval, number of contributing shards, card UUID, byte peaks and any OOM. The reported maximum over observed windows remains a short-window measurement. No formal checkpoint, external dependency or epoch run is requested. [C04][C05][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity
READ | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202
READ | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
WRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03
NOWRITE | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202 # immutable SQLite reads [C06]
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final # only original order reads [C06]
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\choose_heavy_window.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\seed_memory_heavy.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\seed_memory_20261006.txt | fa50c466464027f210f04482fdcf4cd5d7d8fea02a7ad068a3d30c3365810af5
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\seed_memory_20261007.txt | 6879c3b02c3a66b19c93af1714408a6baa3fafa75d8649b0f336c79cfbbd7d32
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\seed_memory_20261008.txt | 4f13cbf5d8897724400d1fdbffd3a567994dae6a09bdd4348588cfccdc4dbda8
C04 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\seed_memory_heavy.py | 3cfb239295e045d6f8612b893f1f7e29cb4776f7cc7de289f3dbbf88b8bc6ec7
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\SUPPLEMENT_DENSE_MAP_CAPACITY_AND_SEED_WINDOWS.md | 71d333b1988d05e83de054e9f856f6e1b1eaea55f262c05d95cb7f57c64be53b
C06 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\choose_heavy_window.py | 61e3351044088f7e27a2d80159e1512dc16037af8b4b264ab041f167ed0ca58d
N01 | nocode | Bounded validation of the requested high-load window.
```
