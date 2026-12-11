# NDPNet WOMD training input and training preparation

Tier 1 - A wrong target, roster or seed order would invalidate paired exposure. The raw training shards and physical membership allow rebuilding each database independently.
Action: none

## Completed training inputs

The 118 build completed all 100 training databases with 387,903 selected physical targets across 48,287 member-bearing source scenes counted within their shards. The SQLite files sum to 10,203,480,064 bytes (9.503 GiB). Four single-thread shard workers took 1,858.179 seconds including readback. Shard 00008 was reused and verified. The four reference files matched the emitted physical set without missing or repeated keys. The three ordered first graphs were 97d1e2710ba38b/1161, 3879613071be0a89/630 and daa2fb7f298b634a/510, in seed order. [C01][C02][C03][C04][C16]

The 118 training store is /mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store. Each SQLite file holds one compressed native map and actor record per member-bearing scene, plus the complete ranked actor IDs for each selected target. The reader expands it into one center graph per row of the selected seed order. The build compares physical center keys, the source and descriptor digests and the stored raw80 center mask against the common cohort. Each seed order opened an actual first sample via the production loader. The detailed receipt provides every shard's byte count, SHA and center count. [C03][C04][C16]

## Scientific and model binding

Use 21 observed states at raw frames 0–20, 60 future states at 21–80 and the common physical raw80-valid training subset. The fixed center is the sole decoder query and sole supervised actor. Up to 31 additional actors are drawn from the shared CL250 rank; a history-present actor absent at frame 20 receives the original sentinel distance and the original NumPy sort handles ties. Deletion supplies an explicit survivor roster without replacement. An exchange explicitly removes one actor and introduces a member of the ranked reserve. Both preserve the map and physical center. The graph rebuilds actor edges in the native encoder. Registered evaluation retains its independently defined ego windows, six refined modes, native scores and first 30 steps of the mode with the largest score. No evaluation data were needed for preparation. [C01][C04][C05][C06][C07][N01]

The model retains proposal and refinement Laplace regression, six native sigmoid scores and per-step valid-center normalization. The score focal loss uses the original factor 10 and ignores competing matched modes. Both 3 s and 5 s must have valid truth; the match thresholds are [2.0, 1.0] and [3.6, 1.8] metres with the source speed scaling. The native pose and heading consistency weights remain 0.5 and 0.1. Their masks require adjacent valid states, including the observed anchor for the first transition. The denominator counts queried vehicle centers in the microbatch, including a vehicle with a masked individual transition. Context vehicles never enter it. The heading variant retains the upstream no-head x-scale channel and the previous-minus-current ground-truth heading increment. These choices preserve the declared consistency implementation on the new supervision population. [C01][C04][C06][C12][C13][C14]

Training-only scenario 7e56d643fe08a4ed exercised a non-SDC target, physical center 0, on 118. Removing SDC 35 from its eleven-actor input retained the other ten IDs in order. Baseline and deletion each produced [1,6,60,2] positions, [1,6] scores and [1,30,2] top-mode positions. A baseline forward, backward and optimizer update gave finite gradients for 1,259 parameters. The initial single-center GPU measurement took 0.848 s with 585,475,584 allocated peak bytes. It measures a different workload from the batch timings below. [C07][N01]

## Paired 118 storage and compute measurements

Both drives read the same 128 shard-00008 targets in seed-20261006 order. The actual graph loader used two workers and batch size 8. The paired end-to-end pass additionally moved batches to the RTX 4090, ran the production loss, performed backward and one AdamW step per eight examples, and synchronized CUDA. File-scoped POSIX_FADV_DONTNEED preceded each pass; server and device caches were unobserved. Copying and syncing the 100,196,352-byte pilot from NAS to local scratch took 2.551 s. The later reverse comparison reused the digest-matched copy. [C07][C08][C09][C10][C15]

| Source transfer | Storage | Loader centers/s | Loader after first batch | GPU centers/s | GPU after first batch |
|---|---|---:|---:|---:|---:|
| Active | NAS | 119.14 | 150.38 | 30.81 | 33.70 |
| Active | Local | 221.16 | 285.47 | 26.68 | 30.70 |
| Finished | NAS | 125.26 | 144.33 | 24.57 | 28.65 |
| Finished | Local | 179.33 | 237.79 | 30.20 | 32.29 |

The two local loader passes were faster than their paired NAS passes. The GPU ranking reversed with run order. Peak allocated memory was approximately 13.61–13.63 GB. Local scratch is the prepared training medium. The fastest reader contributes headroom, while 16 short GPU batches do not establish a repeatable training speedup. The two local post-first rates give 106.8–112.3 single-card hours per 32-epoch seed, or 13.35–14.04 days for three sequential seeds. This extrapolation uses one shard's maps and omits checkpointing; the measurement updated every microbatch, whereas formal training accumulates four. Full-population throughput and the maximum scene memory remain unobserved. [C08][C09][C10][C16][N01]

## Per-seed single-card memory

Six fresh processes on the 118 RTX 4090 (GPU-24d17003-cd42-7adc-fa80-2da689e6f151) each ran 128 actual order rows, 16 microbatches of eight, four optimizer updates and 1,259 AdamW parameter states. The leading window begins at global row zero for each seed. The second window contains the batch with the largest sum of compressed SQLite scene payload lengths out of 48,488 actual microbatches in that seed order. It begins at an accumulation boundary. Scene bytes are an observable approximation to graph load. The first source row, batch numbers and raw shard point to each heavy window, and the receipt supplies its physical IDs. [C06][C16][C17][C18][C20]

| Seed | Window | First global row | Heavy batch (zero-based) / shard | Peak allocated bytes | Peak reserved bytes | Allocated / reserved GiB |
|---|---|---:|---|---:|---:|---|
| 20261006 | Leading | 0 | — | 13,636,715,520 | 24,186,454,016 | 12.700181 / 22.525391 |
| 20261006 | Heavy | 250,048 | 31,258 / 00736 | 18,318,190,592 | 23,846,715,392 | 17.060144 / 22.208984 |
| 20261007 | Leading | 0 | — | 13,744,711,168 | 24,347,934,720 | 12.800760 / 22.675781 |
| 20261007 | Heavy | 74,112 | 9,265 / 00198 | 20,267,975,680 | 24,264,048,640 | 18.876023 / 22.597656 |
| 20261008 | Leading | 0 | — | 14,002,266,624 | 22,385,000,448 | 13.040627 / 20.847656 |
| 20261008 | Heavy | 142,336 | 17,795 / 00390 | 17,794,681,856 | 24,364,711,936 | 16.572589 / 22.691406 |

Allocated describes live tensor storage at the peak. Reserved includes caching allocator blocks. Their maxima can occur at different instants. All six windows fit the card. The 06/07/08 maxima across the two measured windows were 17.060144/22.525391, 18.876023/22.675781 and 16.572589/22.691406 GiB allocated/reserved respectively. Other windows and full 32-epoch runs may attain higher values. The six measured rates after the first optimizer update ranged from 29.52 to 38.23 centers/s. Directly extrapolating that short-slice variation gives roughly 90.2–116.8 single-card hours per seed, excluding checkpoint time and wider scene variation. [C17][C18][N01]

Formal training appends the cumulative allocator byte maxima, seed, GPU and update number to gpu_memory.jsonl each epoch and at fit end. Checkpoint callback state and the existing per-seed journal retain the prior process maxima on resume. In the six-window run the epoch-end records were complete. Lightning moved the module to CPU before the final duplicate boundary was written. The final entry now retains the strategy's CUDA device through teardown. One replay of the identical 06 leading window wrote both records and reproduced the byte counts and physical digest. Formal checkpoint resumption has not been exercised in a long training run. [C06][C17][C19][C20][C21][N01]

## Prepared training entry

The launch configuration uses one available RTX 4090, microbatch 8, four gradient-accumulation steps, two workers, AdamW at 0.0002, weight decay 0.1 and cosine decay over 32 epochs. The upstream recipe uses four devices with eight scenes per device. Here each microbatch independently normalizes its masked losses. The 387,903 rows give 48,488 microbatches and 12,122 optimizer updates per epoch. The last microbatch has seven centers and the last optimizer update therefore sees 31. There are 387,904 optimizer updates in a full 32-epoch seed. The three physical orders bind seeds 20261006, 20261007 and 20261008. [C01][C06][C11][C12][C16][N01]

Use the task's existing interpreter /home/thsxw/cl820/cl823/venv/bin/python with the private dependency overlay /home/thsxw/ndpnet_womd_prep_20261202/deps. The staged entry is ndpnet/formal/train_womd.py under that task root. Positional arguments are the local store, /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final, seed and a fresh seed-specific output directory. The recipe arguments are --batch-size 8 --accumulate 4 --workers 2 --accelerator gpu. The training configuration binds order digest, target count, seed and optimizer batch settings. Each completed epoch writes a rolling last.ckpt. To resume from the last completed epoch, pass the same arguments with --resume-last. The fixed final deliverable is epoch32.ckpt. The short measurements ran in their own fresh processes. A full training run, production checkpoint and protected evaluation remain pending. [C01][C06][C07][C16][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\DISPATCH_NDPNET_FULL_WOMD_BUILD.md | 9bb49b222507f5e3060bd024aafade6159ff999581ae7895dfb62f9ed32ede74
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\build_training_set.py | ae462235b83f4487482f4906305d2d9ecc958184019ceac957605aac433e86e0
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 1ac2bf8fe2b2daf4ebdf6c8dd1d31c1f9453fc1bd82e4b007e6f6bd9bd854418
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\shared\womd_roster.py | b46d21d9cb7b74051b8b768170430544a74023842fb31643733f164baa663761
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\measure_gpu_118_r2.txt | 61a4484f1e072b531af0cd4196877210bfaa687c2fe5a062503011a73fd3d197
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\storage_clean_118.txt | 6409438a47932e3880f4accdf25f18c79ebe599436bf1702a03286b2ff718436
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\storage_118.txt | 8c7a864c05dc18d849ac70b2f58af00a25c07c6601bd4e47c3aef0aa43d15c41
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\measure_storage.py | 7e7003eeef2db2bf86c7e37b9dfba41e67eebae51bcb0c7a6b16ccaa213dce2b
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\README.md | ad7d17057016201b317d4789fbaccbb4fc85926bb3524d23461151bfa80f0994
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\predictors\NDPNet.py | 00c9dafdb7d179f7cdaade39804c04fef6c1c5d13e43498e1109b53ffe873d26
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\losses\motion_consistency_loss.py | dfdc10fefd3ff6bca1ccbfd8ad32dedc0ff9c368d31ae22d169d51d698ab4de4
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\transforms\target_builder.py | e52c4c2ba522dcb453237dd3b2af2f822dd333c9d4290c27c02909e379018804
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\build_00008_118_r2.txt | db0b02e7195d54850265a31016893116bebff451ee2482ce5870c969c32beca5
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\full_build_118.txt | 3dbb22f3c601ccdb110c7421dd167b3ef7a6b9df2e6fe8867d21523f09e7262c
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\seed_windows_118.txt | e2af36c9a66f26de414a3761951585351c64e6c21bae49f54b821c1345cff99f
C18 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\select_memory_windows.py | 6ea52aacf1ba22307e57d81c209e11c83892a9f34b16c291c47856b99de6e0f7
C19 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\fit_end_118.txt | 6a55106535d1103c56a1fc373afd5f7fb5cb5e0463c04e7e93faae5fd72e6dc8
C20 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\DISPATCH_NDPNET_THREE_SEED_MEMORY_r2.md | f76775fba3330f9c996a1d6628d943372e631a13db2cacbf6001bb333b220bfb
C21 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\SUPPLEMENT_NDPNET_FINAL_MEMORY_RECORD.md | d56e0e258967ee0f4e34cda46e06e1bd542c9ac1a83e5e1d00671994816a78e3
N01 | nocode | Scope of the training-only preparation, rates and limitations of short-window extrapolation.
```

