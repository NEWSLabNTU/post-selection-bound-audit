# DenseTNT WOMD training data and measured 118 GPU budget

Tier 1 - An erroneous population, storage location or device budget could invalidate a later launch. The accepted source, physical orders, individual SQLite packs and measurements are retained.
Action: none

**Ready on 118.** All 100 formal training packs are published under /mnt/renegade/ndpnet_densetnt_dense_packs_20261202 [C01]. The build verified each pack's public selection digest and SQL member count. Together they contain 387,903 selected physical centers. Three distinct seed orders each have that many members, and their actual first minibatches decoded from the complete local store. No formal training seed has started under this preparation. The final local volume had 118,462,976,000 B available after the build. [C01][C02][C03][N01]

The SQLite files occupy 42,949,128,192 logical B and 42,949,537,792 allocated B (42.950 GB or 40.000 GiB allocated). This excludes raw files, code and future checkpoints. The first-pack extrapolation was 44.059 GB for this cohort. Actual pack occupancy is now known. The one shared copy of the 100 upstream TFRecords remains on the owner NAS; the derived cohort and three seed subsequences are in the 118 home cohort's final directory [C01][C02][C04]. The checkpoint-free sample timing gave 0.43657 s at batch 16, with 24,244 updates per epoch including its partial last batch. At that measured rate, 30 epochs project to 88.2 hours for one seed or 11.0 days for three sequential seeds on one card. This projection excludes initialization, checkpointing, full-run workload variation and interference. [C02][C05][N01]

**Conversion recovery.** The old fixed 1,000-feature capacity accepted 60 whole shards; the other 40 stopped with the same named limit. The separate run03 implementation preserves dense IDs, order and numerical operations while sizing that buffer to the actual ID range when required. These 40 shards were recomputed in three recorded groups of six, six and twenty-eight. The old worker's exit 1 is retained. Every corrected group exited zero, as did the final 100-pack reconciliation. The deliverable scientific population and its three physical orders are unchanged by expanding the buffer. [C01][C02][C06][C07][C08][C09][C10]

**Training media.** After the raw upload completed, the same 432,181,248-B first-shard pack was copied from the owner NAS to local NVMe in 4.239 s. The same seed-ordered set of 512 centers yielded 416,092,672 decoded matrix bytes and 30,603 valid future points on every pass. The formal reader performed the SQLite lookup, decompression and unpickling [C11]. The first pass followed an OS hint to evict this file from the client cache; the server cache state was unknown. [C11][N01]

| Destination | First read, centers/s | Repeat read, centers/s | Allocated bytes for the measured pack |
| --- | ---: | ---: | ---: |
| Owner NAS over SSHFS | 102.79 | 100.93 | 432,181,248 [C11] |
| 118 local NVMe at /mnt/renegade | 461.62 | 1,057.26 | 432,185,344 [C11] |

Use the local dataset path for training. On the first pass its measured loader was 4.49 times as fast, with the same input bytes; this is not a fourfold GPU training speed claim. The separately timed device step averaged 0.36167 s compute and 0.07490 s loader at batch 16 on the home NVMe before these paired media measurements. [C05][C11][N01]

**Per-seed memory.** Each measurement used RTX 4090 GPU 1, UUID GPU-911e7491-9515-5b40-860a-2a3e24c60be8. Per seed, two new processes initialized the formal model, reset allocator peaks and ran eight Adam updates of sixteen real members each, using the final global permutation. The first 128 members are in shard 00008 in every global permutation. For the second window, each seed's 24,243 complete aligned batches were ranked by summed compressed member bytes, and eight consecutive complete batches around the greatest were executed. Load size selected the window; the device allocator measured the peak. Every window exited without an out-of-memory error. [C12][C13][C14][C15][C16][C17][C18][C19]

| Seed | First window allocated / reserved B | High-input window, zero-based row interval and shard | High-input window allocated / reserved B | Observed maximum allocated / reserved GiB |
| --- | ---: | --- | ---: | ---: |
| 20261006 | 5,505,821,696 / 6,937,378,816 | [336816, 336944), shard 00906 | 5,758,105,088 / 7,165,968,384 | 5.3627 / 6.6738 [C12][C15][C16] |
| 20261007 | 5,517,612,544 / 6,830,424,064 | [260464, 260592), shard 00751 | 5,322,827,776 / 6,153,043,968 | 5.1387 / 6.3613 [C13][C15][C17] |
| 20261008 | 5,632,555,520 / 5,937,037,312 | [291936, 292064), shard 00829 | 5,168,780,288 / 6,008,340,480 | 5.2457 / 5.5957 [C14][C15][C18] |

Allocated counts tensor memory while reserved includes blocks held by the PyTorch caching allocator. The two maxima are taken independently across the two windows. They describe those inputs and do not bound a full epoch. The deployed training entry is /home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03/densetnt/formal/womd_dense.py [C07][C09]. It consumes the local cache and /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final [C01][C02]. Its train subcommand accepts the seed, batch size, worker count and a seed-private output directory. The entry records cumulative allocated and reserved peaks per epoch and preserves earlier peaks if a run resumes from its last checkpoint [C20]. The measured starting configuration uses batch 16 and zero loader workers. The single-card schedule is sequential across the three seeds. [C05][C09][C20][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\final_build.txt | 3a969e9912abf99960da78e6b53c0abcf6988c89f7980d7b5af7b831cd3edc0d
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\DELIVERY_118_WOMD_TRAINING_COHORT.md | fd87791f43df058a5c9fd2aa68347fbe38fb96feb9b3fce6e1ad4887723b5e99
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\finish_packs.py | 883912cdf7db639517ac1fa9bb89f0e53d75b3822ff89b899c08402ce8d03ff3
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\DELIVERY_SHARED_TRAIN_SOURCE_118.md | 7ea3fa57558dd20b4aef7aa56c21e0ae94ab80a49519c312e36ab4758462b552
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\DELIVERY_DENSE_LINUX_KERNEL_FIRST_PACK_AND_BATCH.md | d6092efb93c7b7a786da1bedebd6d72df9d2fa55e19793baeb7b27ca48b93d15
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\full_build.txt | 5309f5fea15c497e40b30f350bc742f8c67f25a99264e53714584995be367dd0
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\capacity_deploy.txt | 346cf946ebb95dc0d3ef629d4f8efaf1d9413110331284dd1f62950cb416e4e2
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\first_capacity_retries.txt | 45b5d0c4cada2c4a7f2445da508ede9bc221fc91e5a9cdabdd70777bf9848d6c
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\SUPPLEMENT_DENSE_MAP_CAPACITY_AND_SEED_WINDOWS.md | 71d333b1988d05e83de054e9f856f6e1b1eaea55f262c05d95cb7f57c64be53b
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\second_capacity_retries.txt | 325ea759600a64161c4ad59f16e07c157567f616a7a778ccc3162af489b289ed
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\pack_media.txt | f5b662113043e17a8236a9c1cc67797cd1e93292ffe7a0af0b76a56e38669586
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\seed_memory_20261006.txt | fa50c466464027f210f04482fdcf4cd5d7d8fea02a7ad068a3d30c3365810af5
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\seed_memory_20261007.txt | 6879c3b02c3a66b19c93af1714408a6baa3fafa75d8649b0f336c79cfbbd7d32
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\seed_memory_20261008.txt | 4f13cbf5d8897724400d1fdbffd3a567994dae6a09bdd4348588cfccdc4dbda8
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\heavy_selection.txt | def39c1de375bde6492aa252b988fa892d5fb24854c48697dea54df474e00ee7
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\heavy_memory_20261006.txt | 8df084a2ce4fa7bf0aa8af0068ebabb292081940ca6fe03488d3715764a31245
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\heavy_memory_20261007.txt | c370cd07d352af5284fd5fbd15c04aa23be94c41a34c83569dd8058e98b26465
C18 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\heavy_memory_20261008.txt | fcc8b3be97e35a1a5d7e4eec64368857addeed5826ecc16d720077af4e42fccb
C19 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\SUPPLEMENT_DENSE_HIGH_LOAD_SEED_WINDOW.md | cba493d1c52034df9d7465f4162b9b0bc8fd1e193da01e0ea09f739cf1bb6fbc
C20 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\womd_dense.py | 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09
N01 | nocode | Interpretation of budgets and measurements, resource assignment and formal-launch status.
```
