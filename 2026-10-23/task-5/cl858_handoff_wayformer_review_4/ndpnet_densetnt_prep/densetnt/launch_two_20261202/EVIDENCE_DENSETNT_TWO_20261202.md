# DenseTNT per-seed evidence inventory

Tier 2 - The first update and process-to-device mapping are transient. Keep the launch receipt and independent seed logs and checkpoint records.
Action: none

| Needed by | Producer, fields and timing | Comparison and retention |
|---|---|---|
| Shared center population and reproducible order | coverage_total.json lists physical membership, count and both order SHA-256 values. The pack-build readback compares per-shard membership metadata and SQL row counts. womd_dense.py:166–169 prints the actual order digest, seed, members, batch and updates per epoch [C03]. | Compare both approved orders before the first spend, then each child's run header at its start. The source, cohort, build record and console logs persist. [C02][C03][C04] |
| Real endpoint supervision | model_args at womd_dense.py:32 consumes the YAML [C03]. The decoder constructs the goal score loss against the candidate associated with the real endpoint and uses the recorded validity mask for intermediate regression. | The accepted configuration and decoder remain available by digest. The raw80-valid training selection and later ego scoring membership have separate definitions. [C01][C02][C03][C04][C07][C08] |
| First formal optimizer update and card | The launcher receipt must join physical GPU UUID and child PID to that seed's header and a completed Adam step. The formal trainer calls optimizer.step at womd_dense.py:196 [C03]. | Preserve live PID/device and hook output at startup. A queued seed has no formal update or observed formal-run peak until its process starts. [C02][C03][N01] |
| Requested single-card peak for each seed | womd_dense.py:158–159 resets CUDA allocator peaks per process, lines 197–206 retain cumulative allocated/reserved bytes in epoch stdout and last.pt, lines 183–184 retain previous completed peaks on resume [C03]. | Read each seed's last completed epoch for an interim number and epoch 30 for the full observed run. In a hard crash, peaks between the most recent record and the crash can be lost. The prior short-window measurements remain separately identified. [C02][C03] |
| Final weights, update count and restart state | womd_dense.py:203–207 writes model, Adam state, RNG states, seed/order/config identity, epoch and peaks to a temporary file and atomically replaces last.pt [C03]. | Reopen on CPU after normal exit. Check identity, epoch 30 and 727,320 optimizer steps before advancing the queue. Keep each seed's output separately. Subsequent paired scoring consumes that seed's final weights. [C01][C02][C03][C04][N01] |

The active research release and pre-launch card govern this inventory. No evaluation outcome is observed here. [C05][C06][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\DELIVERY_DENSETNT_COMPLETE_DATA_AND_SEED_MEMORY.md | 340638392542a612c831133f3799dc1e39a41e813c0cd9aa42c7104ced9014a8
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\womd_dense.py | 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\coverage_total.json | 1bda1af5577bb0bbea7195f9654461aa4d4c64faab8e059f50176cd4533ecd29
C05 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C06 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\densetnt.yaml | b441206f7d45ec9c4158bd74f349c678b64a4ee8660c29f3809cbade8b53737d
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
N01 | nocode | Current owner authorization, scientific interpretation and cost estimate.
```
