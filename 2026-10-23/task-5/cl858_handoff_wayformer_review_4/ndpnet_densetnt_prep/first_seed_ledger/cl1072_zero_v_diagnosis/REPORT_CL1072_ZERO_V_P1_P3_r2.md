# CL1072: failed NDPNet zero segment, P1 and the observed part of P3 [C01][C02]

Tier 1 - This is a read-only diagnosis on one window, not an acceptance or a restart.
Action: none

## P1

All 962 expected original V keys were present [C02]. The three failed-segment SQLite products had their expected key sets, metadata and row counts, with no landed rows [C02]. Values below compare only the V arm with the original corresponding action, with the original xy60 restricted to the first 30 frames of every mode [C02][C03].

| Action class | Rows | All three equal | XY differs | Score differs | Top index differs | Maximum XY difference (m) | Maximum score difference |
|---|---:|---:|---:|---:|---:|---:|---:|
| S0 | 1 | 0 | 1 | 1 | 0 | 8.927963790483773e-8 | 1.1920928955078125e-7 | [C02]
| D | 31 | 0 | 31 | 26 | 0 | 4.916137186228298e-7 | 5.364418029785156e-7 | [C02]
| O | 31 | 0 | 31 | 25 | 0 | 2.2319363779388368e-7 | 1.1920928955078125e-7 | [C02]
| R | 899 | 0 | 899 | 723 | 0 | 1.564597368997056e-6 | 7.152557373046875e-7 | [C02]

The first five mismatches in stored key order, all at window 637f20cafde22ff8: D:1, D:10, D:11, D:12, D:13. All five differ in coordinates and scores, but not top index [C02]. Across the full 962 comparable actions, 775 scores differ and 0 top indices change [C02].
The auxiliary N1 and N1b comparisons to the original S0 contain 899 rows per arm, with 899 coordinate-byte mismatches per arm, 760/773 score-byte mismatches, 0/0 top changes and max coordinate differences 3.126860974589363e-7 and 3.275681592640467e-7 m. These are not N2 V rows [C02].
The original stop was an exact V assertion on D:1, rather than an out-of-memory message [C04]. Small differences across every class including S0 weaken an explanation confined to D or a single action constructor. They do not distinguish intrinsic repeat variability, a common path change, or different execution conditions. The registered bitwise rule was not modified [C01][C02].

## P3 observed before P2

Original 06 used predict_ledger_243_ndpnet.py, adapter digest starts 0c6702b5; the present noise entry is n0_ledger_r3.py, starts 2104c2ad. Both are observed on 243 and the original matches the launch's expected adapter [C02][C05]. The 06 launch record shows host 12-09 at 17:26:36, batch 1, with no GPU compute processes permitted at launch. The later #6620 check shows the 06 writer as the sole listed compute process at that snapshot, not a continuous record throughout the original run [C05][C06][C07].
The original SQLite metadata has no library-version fields. The current environment inventory reports Python 3.10.12, NumPy 1.21.5, torch-geometric 2.8.1, torch-scatter 2.1.2+pt28cu128, and two distributions named torch (2.8.0+cu128 and 1.8.0a0+unknown). This is installed metadata, not proof of which build the old or failed process imported. The current host exposes one RTX 5090, with driver 580.105.08 [C02].
P2 separate outputs and same-entry replicates have not yet been read back at this report cutoff. No classification as A/B/C is asserted [C01][C02].

## Step 0, acceptance plan and evidence scope

Report r2 appends source tags on original report lines 8 and 30; the first report and refusal are retained. No source, data or criterion changed [C02][C03][C09].

Dispatch CL1072 r2 and its nearby CLAIMS matched the received digest and PASS. The prior stop, the live key/metadata match and the numerical mismatch in every class are consistent with the dispatch's premise that the cause was not yet identified [C01][C02][C04].
The acceptance plan was hashed before fixture execution; the same numeric comparator and expected cases were kept [C03][C09]. The first fixture evaluated the positive and one-byte negative successfully but failed during Windows temporary cleanup due to open SQLite readers. The original failing output, exact fixture correction, and single successful retry are retained [C03][C08][C09][C10]. The r2 plan records the updated tool binding [C11].
Sources: #7267 is the raw P1/P3 observation, the dispatch and CL1070 stop report are governing context, the original launch script and two stored launcher observations supply historical provenance. The analysis used SQLite mode=ro and query_only, with CUDA hidden. No ground-truth paths, checkpoints, or raw production rows were copied to the PC. No production job was restarted for this report [C01][C02][C03][C04][C05][C06][C07].

```claims
C01 | sha | T5\cl1072_dispatch_ndp_noise_243_zero_v_diagnosis\DISPATCH_CL1072_NDP_NOISE_243_ZERO_V_DIAGNOSIS_r2.md | caaf6c492606f3292c7c7e39ffaf188bb7c4078568b97c9bc242ccf8163d648c
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7267_10.4.42.243\stdout.txt | 5d89e3616a0feeee20854995263af599b6d173da53166148bcde37fc42d95982
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\COMPARE_CL1072_ZERO_r2.py | 983bac8b6f5699c364a979a0a030674789cd93cd4fbccfeee31aff202704c0ec
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\cl1070_execution\REPORT_CL1070_NOISE_START_AND_STOP_r2.md | c84aed9e0ebe430f2f43b567be5ddeb190d9859d964cbe8574cd046ef5a0a588
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh | 4465f64c18891af30252b77b8979ec91b2fd62c281a9b328f7e6c1b8e49d78a8
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6618_10.4.42.243\stdout.txt | de69cffaecfabefb5a3487478e8b99c382b9ce0024f755491f88a39e88773b3c
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6620_10.4.42.243\stdout.txt | bec8562e33208ea9977f0f7e030dd5022186e48a8ab2d820ccdc2ef9bdec7ff8
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\records\CPU_FIXTURE.txt | 4db134fb050658576375ff96bfba46919fd2014a8cf4bfa44c74dd0254271211
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\records\DIFF_FIXTURE_R2.patch | 1b6fff80ca41aa2a5ea3768477643846e1c91bc2c45b708aa517b0c093d4d1ba
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\records\CPU_FIXTURE_r2.txt | 503c9ee2893bced7d94d3a887ad2301424328ce10f9b6b43693eac373fd9a39d
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\ACCEPTANCE_CL1072_r2.md | 1e0c500a52c0061a2743e93c27381c90b892ceb02a2eb652fbaf79c472f0cb4c
```
