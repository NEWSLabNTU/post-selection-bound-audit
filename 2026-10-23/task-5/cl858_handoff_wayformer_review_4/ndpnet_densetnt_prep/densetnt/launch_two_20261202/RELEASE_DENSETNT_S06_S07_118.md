# Release DenseTNT formal seeds 20261006 and 20261007 on 118 GPU 1

Tier 2 - A bad launch could consume roughly 176 GPU hours. Retain separate seed outputs and the evidence of the serial transition.
Action: launch T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_control.py

The owner authorizes the first and second DenseTNT seeds in sequence on GPU 1 of 118. Launch the deployed controller once with the argument start using the existing cl823 interpreter and flags -I -B. Its private root is /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007. Use status to record the actual supervisor, child, first Adam update and GPU UUID after launch. The two order files, 100 packs, training entry and card are checked again before GPU spend. [C02][C03][C04][C09][C10][C11][C12][N01]

The supervisor runs seed 06, waits for a successful exit and reopens its epoch-30 checkpoint, including the expected run identity and 727,320 Adam steps [C03][C09]. It then starts seed 07 when GPU 1 is free and applies the same completion check. A failed child or checkpoint validation halts the queue. Preserve per-seed peaks from the checkpoint and epoch logs. The approved training cost and the later scientific interpretation are in the design, walk and evidence inventory. This release covers two DenseTNT training runs. [C09][C10][C11][C12][C13][C14][C15][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
NOWRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202 # writes within private serial child below
WRITE | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007
READ | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
READ | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202
READ | 118 | /home/thsxw/cl820/cl823/venv
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_control.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_worker.py
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_preflight.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\DELIVERY_DENSETNT_COMPLETE_DATA_AND_SEED_MEMORY.md | 340638392542a612c831133f3799dc1e39a41e813c0cd9aa42c7104ced9014a8
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\womd_dense.py | 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\coverage_total.json | 1bda1af5577bb0bbea7195f9654461aa4d4c64faab8e059f50176cd4533ecd29
C05 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C06 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\densetnt.yaml | b441206f7d45ec9c4158bd74f349c678b64a4ee8660c29f3809cbade8b53737d
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
C09 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_control.py | 5475241cff196f3000a56a6cb337624ea92f460b1dd5d99919387604995b9aa9
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_worker.py | cf95fc525576b33f908c2182a02aee6a7fbbc58b7ab985d381bc420a9882a428
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_preflight.py | 2324085f4fa0eb99a4749e769293475bb20e0a3e15100b17be6a81bb2b2c92b6
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\serial_rehearsal.txt | 3b3b87313a6fc57fea542e2fc629eca50035bbb6feea60d912447009c847b7b0
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\launch_two_20261202\DESIGN_DENSETNT_TWO_20261202.md | a70675fb4967d7f39e6f418c6b620b5e3d0ecf241608f96853da9779a9494046
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\launch_two_20261202\WALK_DENSETNT_TWO_20261202.md | a87398cdca27943fab2109aa5dabbeff061b13e25699d96eb9887d05c81e77c2
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\launch_two_20261202\EVIDENCE_DENSETNT_TWO_20261202.md | ae0197bc08b16433080bc7948d88f7ad963692bf12fda6f9d316c42c5bb7bf1e
N01 | nocode | Current owner authorization, scientific interpretation and cost estimate.
```
