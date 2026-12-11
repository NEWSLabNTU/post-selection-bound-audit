# NDPNet final allocator record after Lightning teardown

Tier 1 - A missing final CUDA record could conceal a seed's full-training peak. Repeat the measured 20261006 prefix to inspect both recorded events.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\measure_fit_end_118.sh

The six independent seed/windows requested in the preceding dispatch completed four actual optimizer updates each. The epoch-end hook recorded the peaks. Lightning returned the module to the CPU before the fit-end hook inspected its device, so the final duplicate-boundary record was absent. The correction retains the actual strategy CUDA device through teardown. It preserves the previously measured training operations and accumulation, records CUDA peaks across epochs, and carries the cumulative maxima when loading an epoch checkpoint. [C01][C02][C03][N01]

Stage the revised entry in the existing task directory and run one fresh process for the same 20261006 leading 128 centers at microbatch eight and four accumulation steps. Use the allocated 118 GPU0 and fresh memory_fit_end_06 output directory. Compare the epoch-end and fit-end byte counts and identities from the emitted JSONL. Record any difference and the affected field. The other five workloads have already finished. This supplement exercises final-record persistence; full 32-epoch training remains outside the execution. Apply research-core and v4 discipline including the step-zero receipt. [C01][C02][C03][C04][C05][C06][N01]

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
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\measure_fit_end_118.sh
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\DISPATCH_NDPNET_THREE_SEED_MEMORY_r2.md | f76775fba3330f9c996a1d6628d943372e631a13db2cacbf6001bb333b220bfb
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\seed_windows_118.txt | e2af36c9a66f26de414a3761951585351c64e6c21bae49f54b821c1345cff99f
C03 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
C04 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\measure_fit_end_118.sh | f1ca8d96934095216cf7b19520cae057645f74302f316ba99fcafe9a6501ae59
C05 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\remote_118.py | 86a36f8672395a69fc5e4ede721a59a500e67ac97ccacbcce9fc0a2edd8eb6ba
C06 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | Scope, cause of the final-boundary issue, correction and short verification.
```
