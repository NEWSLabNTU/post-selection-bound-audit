# Rehearse the DenseTNT GPU 1 serial controller on one real center per seed

Tier 1 - A broken handover or checkpoint read could waste a later multi-day launch. This foreground rehearsal uses two short private one-center orders.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\stage_rehearsal.py

The owner requests DenseTNT serially on GPU 1 with seeds 20261006 and 20261007. This preparation stages the fixed controls and exercises their serial path on exactly one physical training member per seed [C05][C07]. It does not invoke the formal start mode. The coordinator will separately issue formal release after the pre-launch evidence. The earlier formal data, pack location and GPU budget are already bound [C01]. A live 118 GPU query found no compute process on GPU 1 and identified a GPU 0 compute process which this work leaves alone [C02][C03].

Stage the three reviewed control files in the fresh task-private serial directory, validate their digests and invoke rehearsal [C04][C05]. Preflight checks both seed order digests, the deployed model/kernel, the local 100-pack inventory, current GPU occupancy and duplicate processes [C06]. The controller acquires an exclusive GPU-1 serial lock shared with its child. It runs 06 first, waits for normal exit, reads epoch 30 and the real Adam state, then runs 07 and reads its terminal checkpoint. Exercise the completed resume branch for the first rehearsal checkpoint. The source entry executes with one real center from the corresponding actual seed, batch 16, zero data-loader workers and 30 very short epochs [C07][C08]. A one-time post-update observer records a populated real Adam step on the actual device [C08]. The test output is isolated from the two formal target directories. No seed is automatically restarted on error. Active research-core discipline follows the governing preparation and the later launch remains under the coordinator's pre-launch gate. [C01][N01]

The executor returns the raw GPU, pack identity, both terminal checkpoint reads, first-update evidence and normal supervisor/worker exits with source bindings. A bad device, changed input, wrong checkpoint identity, wrong order or absent completed Adam state cannot satisfy its corresponding property. Use the pinned 118 transport and check the actual SSH return. Formal output is intentionally absent at the end of this preparation. [C05][C06][C07][C08][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202 # outputs under the new private serial child [C05][C07]
WRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007
READ | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
READ | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\stage_rehearsal.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_preflight.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_control.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_worker.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\DELIVERY_DENSETNT_COMPLETE_DATA_AND_SEED_MEMORY.md | 340638392542a612c831133f3799dc1e39a41e813c0cd9aa42c7104ced9014a8
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\current_gpu.txt | 70d579db89bb24d77757a7a577c0ec3b4beec8365687f5c43debe2ecefba2ca2
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\current_compute.txt | 6fba47ca5b75c27cf3cc3eb780a8c6977d81c0f4ac8dfa30510cf3281d346338
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\serial_controls.tgz | f1e7cb83745f73f34a676abc740d32900eafe7801a6a0f519529981155f3694c
C05 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\stage_rehearsal.py | 6ad07704e499e6e96cb5354921fa52a0a21822bfe52386705450af342f0415fb
C06 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_preflight.py | 2324085f4fa0eb99a4749e769293475bb20e0a3e15100b17be6a81bb2b2c92b6
C07 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_control.py | 5475241cff196f3000a56a6cb337624ea92f460b1dd5d99919387604995b9aa9
C08 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_worker.py | cf95fc525576b33f908c2182a02aee6a7fbbc58b7ab985d381bc420a9882a428
N01 | nocode | Authorized bounded rehearsal and downstream release boundary.
```
