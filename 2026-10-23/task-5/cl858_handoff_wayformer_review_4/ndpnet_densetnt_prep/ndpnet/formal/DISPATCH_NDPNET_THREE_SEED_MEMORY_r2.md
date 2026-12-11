# NDPNet three-seed GPU memory measurement

Tier 1 - Understating the single-card memory peak could stall a multi-day training run. Measure the same formal entry and name the observed window precisely.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\measure_seed_windows_118.sh

Revision 2 replaces the prefix-only measurement specification. The 100-shard build succeeded with 387,903 real centers across 48,287 source scenes and four verified physical lists. The user added a second global order window for each seed. Read the native SQLite stored payload length once per scene. Score each actual eight-center batch by the sum of those compressed byte lengths, resolve equal totals by the original order, and include the maximum batch in a contiguous update-aligned 16-microbatch window. Run each seed/window in a fresh process, for six processes overall. The size proxy ranks serialized scenes and need not identify the true CUDA maximum. [C09][C10][N01]

Written 2026-12-02. The user requests the leading and size-selected windows for each physical training seed. After CRC-independent raw SHA and full membership reconciliation by the build, use the actual global filtered orders for 20261006, 20261007 and 20261008. Use a fresh 118 process on GPU-24d17003-cd42-7adc-fa80-2da689e6f151 for each seed. Run the normal Lightning forward, backward and AdamW accumulation: eight centers per microbatch, four microbatches per optimizer update, 16 microbatches per process. Read the task's complete local training store, seed ordering and existing private runtime; write a fresh measurement directory per seed and the named PC receipt. Stop after four updates. The scoped preparation excludes the formal 32-epoch run and protected evaluation data. [C01][C02][C03][C04][C05][C06][N01]

The modified entry records peak allocated and reserved PyTorch CUDA bytes and GiB, seed, device UUID, optimizer steps and rows in the short run. Report the actual ordered physical digest and optimizer state size. Its production mode also records cumulative peaks at epoch and fit boundaries, restoring earlier peaks on resumption. Report any out-of-memory seed and microbatch. Accumulation changes require common disposition across seeds. Run cost is approximately six short GPU processes including startup and loading. Check the existing 118 allocation and the complete-build receipt before use. The comparison is limited to the window actually run and cannot determine the future 32-epoch maximum. Apply research-core and v4 check discipline with its step-zero receipt. [C01][C03][C04][C05][C07][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\shared
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records
READ | 118 | /mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
READ | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
READ | 118 | /home/thsxw/cl820
WRITE | 118 | /home/thsxw/ndpnet_womd_prep_20261202
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\remote_118.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\measure_seed_windows_118.sh
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\select_memory_windows.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\DISPATCH_NDPNET_FULL_WOMD_BUILD.md | 9bb49b222507f5e3060bd024aafade6159ff999581ae7895dfb62f9ed32ede74
C03 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\measure_seed_windows_118.sh | 79c556f1511bbdb921de9f343683cf2a8a51eaa51cc955cb4c84c204021d8c1a
C04 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ca7002364df6099d74aa83ea66edfe67e80c2670f88ec091eb83396325d3604b
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 1ac2bf8fe2b2daf4ebdf6c8dd1d31c1f9453fc1bd82e4b007e6f6bd9bd854418
C06 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\remote_118.py | 86a36f8672395a69fc5e4ede721a59a500e67ac97ccacbcce9fc0a2edd8eb6ba
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C09 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\select_memory_windows.py | 6ea52aacf1ba22307e57d81c209e11c83892a9f34b16c291c47856b99de6e0f7
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\full_build_118.txt | 3dbb22f3c601ccdb110c7421dd167b3ef7a6b9df2e6fe8867d21523f09e7262c
C08 | server | complete 118 store and candidate GPU availability | executor verifies in step 1
N01 | nocode | Measurement scope, resource estimate and limits of inference.
```
