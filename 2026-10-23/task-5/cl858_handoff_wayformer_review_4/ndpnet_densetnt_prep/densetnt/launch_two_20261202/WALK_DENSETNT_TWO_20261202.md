# DenseTNT GPU 1 serial run walk

Tier 2 - An invalid serial transition costs GPU time or assigns the wrong realization to later scoring. Use the two private outputs and the last completed epoch to recover.
Action: none

| Step in the production process | Inputs and state for the next step | Failure and exercise |
|---|---|---|
| seed_control.start("formal") calls seed_preflight.verify | The PC invokes the deployed interpreter and controller. Verify GPU 1 UUID and occupancy, both physical orders and native entry dependencies. Compare each of 100 read-only pack selection digests and reconcile counts and bytes. Require unused formal output directories. | Input or occupancy failure precedes trainer launch. The earlier build verified SQL counts. The serial rehearsal read the production inventory and both full orders before constructing its one-center slices. [C02][C04][C09][C11][C12] |
| Detached supervisor holds the lock through its inherited descriptor and starts the first child | The parent acquired flock before spawning. Its boot ID/PID/start ticks and those of each worker are written to distinct exclusive-create launch records. GPU 1 is selected by physical UUID and each child runs in a fresh process. | A duplicate invocation cannot acquire the same live lock. Resource conflicts before the first seed stop this attempt. Existing receipts prevent accidental overwrite. Same control path and child layout in the serial exercise. [C09][C10][C11][C12] |
| Worker invokes the unchanged train subcommand | Actual order digest and 387,903 members per seed, batch 16, zero workers. Each batch reads local SQLite by physical key and performs a real backward pass and Adam step. The one-shot optimizer hook records populated state after update one. | An input, CUDA or optimization error propagates as a child failure and prevents the next seed from starting. Full-scale duration is projected. Real full batches were already exercised, and the private serial run exercised the last partial batch. [C02][C03][C09][C10][C12] |
| End of each epoch | Log cumulative allocated and reserved bytes and serialize last.pt through atomic replacement. Keep the previous completed epoch until the new checkpoint is published. | A disk or process failure can discard work since the last published checkpoint. The same trainer writes both rehearsal checkpoints and can reopen the one-center run. Real full-data step count per epoch is 24,244. [C02][C03][C09][C12] |
| Supervisor waits for child exit without a deadline and reopens its last.pt on CPU | Require normal exit, model weights, expected seed/order/count/batch, epoch 30 and maximum Adam state step equal to 30 times the expected updates [C09]. Record SHA, size, CUDA peaks and seed identity. | A failure halts the chain. Published earlier output can be inspected without rerunning the first seed. The rehearsal exercised the normal transition after 30 actual steps, versus 727,320 in the full run. [C03][C09][C12] |
| Supervisor checks GPU 1 and runs seed 07 through the same path | When the card is busy before the second seed, the supervisor waits 60 seconds and checks again. The first child has terminated before the second child starts. Existing checkpoint/logs stay in the first location. Seed 07 has a new physical order, RNG initialization, directory and allocator. | An unrelated job can defer the second seed. No automatic retries following worker failure. Successful second exit and terminal readback produce the second completion receipt and SERIAL_COMPLETE. This exercise covered both transitions. [C03][C09][C10][C11][C12] |

The longer data traversal, time-varying external loads and final formal peaks become observable during the production runs. Earlier measurements and the serial rehearsal establish the branches used for the decision. The active release and prelaunch card apply. [C02][C05][C06][C12][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\DELIVERY_DENSETNT_COMPLETE_DATA_AND_SEED_MEMORY.md | 340638392542a612c831133f3799dc1e39a41e813c0cd9aa42c7104ced9014a8
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\womd_dense.py | 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\coverage_total.json | 1bda1af5577bb0bbea7195f9654461aa4d4c64faab8e059f50176cd4533ecd29
C05 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C06 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\densetnt.yaml | b441206f7d45ec9c4158bd74f349c678b64a4ee8660c29f3809cbade8b53737d
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_control.py | 5475241cff196f3000a56a6cb337624ea92f460b1dd5d99919387604995b9aa9
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_worker.py | cf95fc525576b33f908c2182a02aee6a7fbbc58b7ab985d381bc420a9882a428
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_preflight.py | 2324085f4fa0eb99a4749e769293475bb20e0a3e15100b17be6a81bb2b2c92b6
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\serial_rehearsal.txt | 3b3b87313a6fc57fea542e2fc629eca50035bbb6feea60d912447009c847b7b0
N01 | nocode | Current owner authorization, scientific interpretation and cost estimate.
```
