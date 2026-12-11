# DenseTNT GPU 1 serial preparation and real terminal-checkpoint rehearsal

Tier 1 - An incorrect handover or unreadable checkpoint would waste a later launch. The private rehearsal preserves both terminal checkpoints and its process records.
Action: none

The 118 preflight confirmed GPU 1, UUID GPU-911e7491-9515-5b40-860a-2a3e24c60be8, had no compute process. The account process scan found no duplicate DenseTNT worker for either requested seed. GPU 0 had a separate compute process. Both global order digests and the run03 native entry, adapter, decoder, CUDA-compatible Linux extension, configuration and roster hashes matched. The 100 packs' selections and metadata totaled 387,903 centers and 42,949,128,192 logical bytes. The home output volume had 16,623,882,240 B free at observation. These values will be checked again at formal start. [C01][C02][C03][C04]

The controller took its exclusive serial lock and started a separate supervisor using detached session semantics while the foreground rehearsal waited for completion. For seed 20261006, the actual 118 PyTorch Adam post-step hook saw step one, 76 populated parameter states and a finite nonzero first-moment tensor. The native entry completed thirty epochs against its actual first physical member. The supervisor observed worker exit zero, loaded the checkpoint on CPU, verified seed, order digest, epoch 30 and Adam step 30, and then created the 20261007 worker [C01][C05]. The latter completed the same native path against its own first physical member. Both checkpoint files measured 5,907,239 B. The supervisor exited normally. The completed 06 checkpoint subsequently passed the original resume branch and exited without another update. The entire SSH operation returned zero. [C01][C05][C06][C07]

The observed order was 06 launch, native first update, normal exit and checkpoint read, then 07 launch, native first update, normal exit and checkpoint read. The original native train function used batch configuration 16, workers zero and thirty epochs throughout. The rehearsal's one member per seed produced one partial batch and one update per epoch. The future formal inputs have 24,244 updates per epoch. Both training directories are isolated from both rehearsal directories. No formal run was started by this preparation [C01][C05][C06][C07][C08].

The reviewed private controls live under /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007 [C01]. After formal release, the fixed control's start action takes the exclusive lock, starts 06, verifies its normal completion, checks the epoch-30 checkpoint and final Adam step, and then starts 07. An external GPU occupant at handover postpones 07; a failed worker or incorrect checkpoint stops progression. The first-update hook removes itself after its one observation per new run. Formal output, child logs, PID/start ticks/boot identities, and per-seed terminal receipts stay under the private root. The controller schedules just the two specified seeds. [C05][C06][C07][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\serial_rehearsal.txt | 3b3b87313a6fc57fea542e2fc629eca50035bbb6feea60d912447009c847b7b0
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\current_gpu.txt | 70d579db89bb24d77757a7a577c0ec3b4beec8365687f5c43debe2ecefba2ca2
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\current_compute.txt | 6fba47ca5b75c27cf3cc3eb780a8c6977d81c0f4ac8dfa30510cf3281d346338
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_preflight.py | 2324085f4fa0eb99a4749e769293475bb20e0a3e15100b17be6a81bb2b2c92b6
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_control.py | 5475241cff196f3000a56a6cb337624ea92f460b1dd5d99919387604995b9aa9
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_worker.py | cf95fc525576b33f908c2182a02aee6a7fbbc58b7ab985d381bc420a9882a428
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\SUPPLEMENT_PREPARE_TWO_SEED_SERIAL_CONTROL.md | a25ba3c06ae27229eb624ecf9de13bb9d642d338d5de7c521d6f2335f6d5030a
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\DELIVERY_DENSETNT_COMPLETE_DATA_AND_SEED_MEMORY.md | 340638392542a612c831133f3799dc1e39a41e813c0cd9aa42c7104ced9014a8
N01 | nocode | Scope, interpretation of the rehearsal, and formal-launch boundary.
```
