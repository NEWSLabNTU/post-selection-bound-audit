# NDPNet three-seed GPU memory measurement

Tier 1 - Understating the single-card memory peak could stall a multi-day training run. Measure the same formal entry and name the observed window precisely.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\measure_seed_peaks_118.sh

Written 2026-12-02. The user requests one actual single-card memory measurement for each physical training seed. After CRC-independent raw SHA and full membership reconciliation by the build, use the actual global filtered orders for 20261006, 20261007 and 20261008. Use a fresh 118 process on GPU-24d17003-cd42-7adc-fa80-2da689e6f151 for each seed. Run the normal Lightning forward, backward and AdamW accumulation: eight centers per microbatch, four microbatches per optimizer update, 16 microbatches per process. Read the task's complete local training store, seed ordering and existing private runtime; write a fresh measurement directory per seed and the named PC receipt. Stop after four updates. The scoped preparation excludes the formal 32-epoch run and protected evaluation data. [C01][C02][C03][C04][C05][C06][N01]

The modified entry records peak allocated and reserved PyTorch CUDA bytes and GiB, seed, device UUID, optimizer steps and rows in the short run. Report the actual ordered physical digest and optimizer state size. Its production mode also records cumulative peaks at epoch and fit boundaries, restoring earlier peaks on resumption. Report any out-of-memory seed and microbatch. Accumulation changes require common disposition across seeds. Run cost is approximately three short GPU processes including startup and loading. Check the existing 118 allocation and the complete-build receipt before use. The comparison is limited to the window actually run and cannot determine the future 32-epoch maximum. Apply research-core and v4 check discipline with its step-zero receipt. [C01][C03][C04][C05][C07][N01]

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
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\measure_seed_peaks_118.sh
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\DISPATCH_NDPNET_FULL_WOMD_BUILD.md | 9bb49b222507f5e3060bd024aafade6159ff999581ae7895dfb62f9ed32ede74
C03 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\measure_seed_peaks_118.sh | ffcdecb610e09fd0a314c11cb6b34e0847997a5b15889ec5b7882f60be1963d9
C04 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | 93287a0b592ef4b56838f1eaf99abd351fa93e6efc53842acb55ec816e9cb369
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 1ac2bf8fe2b2daf4ebdf6c8dd1d31c1f9453fc1bd82e4b007e6f6bd9bd854418
C06 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\remote_118.py | 8a4807cd7e4956a457211f233b44542a7ccccebbcce022713b728bf424644b4f
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | server | complete 118 store and candidate GPU availability | executor verifies in step 1
N01 | nocode | Measurement scope, resource estimate and limits of inference.
```

