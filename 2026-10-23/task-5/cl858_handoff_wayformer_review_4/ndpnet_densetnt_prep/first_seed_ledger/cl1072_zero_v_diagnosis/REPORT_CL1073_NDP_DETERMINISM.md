# CL1073 NDPNet: strict single-window reproducibility probe
Tier 1 - One diagnostic window, unable to authorize production.
Action: none

The supplement, staged run, pre-run acceptance plan and previous default-setting evidence matched their bindings [C01][C02][C03][C04]. Host window identifier was 637f20cafde22ff8 and seed was 20261006. Execution remained one action per model call and wrote in the CL1073 diagnostic directory only [C02][C05][C06].

## Observations
- Q1: On CPU with the GPU hidden and without a model forward, two builds of the same N1:1:0 action agreed byte-for-byte on all 34 fields across six graph stores. This checks that sampled pre-batch graph, not all possible graphs or the CUDA batch [C05][C07].
- Q2 and Q3: Each fresh strict process produced 899 rows with one joint byte value, one coordinate value, one score value and one top-index value. Across the two processes, 0/899 rows differ in each field and the SQLite digests coincide. The original top indices still match. Torch 2.8.0+cu128 / CUDA 12.8 used deterministic algorithms with no warning-only override, cuDNN deterministic on and benchmarking off, and CUBLAS workspace :4096:8. Both exited 0, with 11,337 and 11,114 MiB free at their respective admissions. The emitted warning text was Matplotlib building its local font cache on the CPU stage, not a strict-op refusal [C05][C06][C07].
- Q4: Same N1 arm, 899 forwards in each observation. Default CL1072 arm walls were 78.531 and 94.244 s, with model segments 78.183 and 93.811 s. Strict Q2 and Q3 walls were 270.835 and 246.205 s, with model segments 269.307 and 244.857 s. These observed arm times imply a strict/default ratio of 2.61–3.45 across the two ranges. They are shared-host observations, not an isolated benchmark or a GPU kernel attribution. Strict process wall times including initialization were 292.886 and 277.079 s [C05].
- Q5: Each strict run versus the original seed-06 S0 anchor differs for 899/899 coordinates and 899/899 score byte strings, with 0/899 top-index changes. Max absolute coordinate difference is 8.932056516641751e-08 m; max absolute score difference is 1.1920928955078125e-07. This is an N1-to-S0 comparison, not an N2 V-gate pass [C05][C07].

The intervention restores repeatability for this N1 window in the measured setting, but it does not reproduce the original ledger byte-for-byte or isolate which operation caused the default-setting variability. The settings were applied together. The official noise process was not restarted, the V rule was unchanged, and no real labels or formal ledger writes were performed [C02][C04][C05][C07].

## Formal-ledger time readback on host 243

Log birth times are startup proxies, not proof of the exact first model call. 07 log birth was 2026-12-10 23:13:25 TST; final marker and exit 0 observed with exit-file mtime 2026-12-13 06:51:54 TST, 5,858 windows and 3,299,254 actions. 08 log birth was 2026-12-11 20:43:08 TST, consistent with its launch snapshot. At host 2026-12-13 11:59:51 TST, 08 had reached 3,947 windows and 2,254,715 actions, with no exit file. No completion time claimed for 08 [C08][C09][C10].

Read the supplement and receipt, bound local probe and shell, pre-run acceptance, CL1072 P2, and the two readback records. The PC fixture accepts equal synthetic records and detects a single flipped score byte. No record of the original 06 loaded runtime versions was available in CL1072 P3 [C03][C04][C06][C07][C08][C11].

```claims
C01 | sha | T5\cl1073_supp_cl1072_determinism_probe\SUPPLEMENT_CL1073_NDP_DETERMINISM_PROBE.md | 650e430951dfa7c8dc73e4d1d779a9bbd2b0c60b12faddcc53cafc13d8ddea45
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\RUN_CL1073_243.sh | 7ae71b1402e1807826cf30b1bb791fbb78f91e6b860101ae95085965f8e0d27e
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\ACCEPTANCE_CL1073.md | 9afc1fbb5bcb5a37d1ef11606acfd8aa561c4dfda958d2dfc5ec06176e30307c
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1072_ZERO_V_P2_r2.md | 7e27adb21355e662c2a43906596e92982eb038486ab1f68265b5fe2a0065ebde
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7273_10.4.42.243\stdout.txt | dae225f8b57e86905603c62a8ddb22445edc36cd00213bd3aba40f97a7baeef1
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7273_10.4.42.243\meta.json | 899608315b302981eef3ff19c460e89923505e2dd2ec448f6e89ec438dcc1384
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\PROBE_CL1073_r2.py | e30172d712bd1fa6430ba0829c8e49638ca16904dcd68db4fb597ab26fb98673
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7276_10.4.42.243\stdout.txt | 178865dba614e6a84d23f46020aa982fa1e4b7d7ae0e09b2c07726c2d17bff6d
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\cl1070_execution\DELIVERY_CL1070_NDP07_FORMAL_LEDGER.md | bd5c74cde32e85c2d94a90530fce3e422427c1a7ebb58a67c5d2274bf3c8d4b5
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6842_10.4.42.243\stdout.txt | 5779b6143d42c5f2ceb75fcb3d9df84ddea138e2507962452f874dc55c8396aa
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1072_ZERO_V_P1_P3_r2.md | 4453941a3be50bea355065ea80e4ddb5a420a5d137a7e9158c1ebdeb2c27abfa
```
