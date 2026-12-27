# CL1220 CL253 | Paired estimator offline fixture passed [C04]

Tier 1 - An incorrect inference about synthetic coverage could affect the next review. Preserve all attempts and stop before integration [N01].
Action: none

The offline supplement r2 and adjacent PASS matched supplied hashes. I inspected the permitted development source without running it. All work used PC source and invented inputs. No production inputs, study outputs, server connection, actual access records, protected retention operations, deployment, upload or registration edits [C09][C10][N01].

## Implementation and evidence

The paired scalar now uses math.fsum over the three per-window F0 differences divided by three before recording means. E equals error(S) minus error(N6) in mm. G negates E with endpoints reversed. The three separate systems share draws with the scalar. The held-out primary adapter was not changed by this revision [C02][C03][C09][C10].

PCG64 seed 20261021 first generates all sorted-city day matrices as int32. Each day occurrence in row-major order receives a vector of recording picks from that day's sorted recordings. Each draw uses the available support in each bin. Any invalid draw suppresses that interval without replacement. The scalar high-minus-low interval comes from the draw-wise difference [C02][C03][C10].

The initial conditional assertion and later interval assertion failures are preserved. The original synthetic.py hash remains unchanged. Running from cl1220_offline with python -B -X utf8, sys.path.insert(0,'paired_r2'), import offline1220 and runpy.run_path('synthetic.py',run_name='__main__') selected the module printed in the transcript. Python 3.9.13 and NumPy 2.0.2 completed all five fixture sections [C01][C04][C06][C07].

- History and identity checks covered the 30 m boundary, K cutpoints, invalid membership and no opportunity [C01][C04].
- Both Q10 counters, planted dates and rejection of one-sided numeric boundaries passed on synthetic examples [C01][C04].
- The mock checked 21 one-dimensional mean arrays, the single exclusive file open, signed-count call sequence, requested modes, in-memory digest and disabled all-action export [C01][C04].
- The paired example used 10000 draws and five days. Exact conditional values [1, 2, 3] and the E interval [−3.6, −0.4] passed, along with signs, common days, contributions, empty draws and nonzero difference refusal for L=0 [C01][C04].
- Static checks covered Q5 refusal code identity, one reader call, ordering and purpose agreement [C01][C04].

The incremental diff starts at means_r1. The cumulative diff contains the six proposed copies, replacement module and unchanged test source. It excludes the old code generator. The prior source list describes the original offline baseline, superseded for the module by C02 [C02][C03][C05][C08].

## Limits for WALK and EVIDENCE

The fixture uses a single synthetic city and a stand-in primary callback. It does not establish production index identity, multi-city replay, the actual day or two-way cluster bands, sparse-disclosure behavior on a study population, or a scientific result. The paired method and the held-out primary bands remain separate [C01][C02][N01].

Real mode remains blocked. A later signed scope would need the history roster adapter, the actual primary dependencies, a trusted signing and counting provider, external receipt and crash handling, and isolation from all automatic scanners and backup traversal. Any opening of retention needs prior signature, count and journal entry. Proposed creation accounts separately for the directory creation and exclusive file creation. The digest binds serialized bytes, with no readback. A keyless offset still joins to the ordered population. The tests simulate these operations in memory and cannot establish production permissions or enforcement [C02][C05][N01].

No remaining discrepancy in the unchanged fixture. No further action under this scope [C04][N01].

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\synthetic.py | 9b85f31305a99b45a24ffd0bbd51c4bb49bd525af7c1e93916ab0889dd12caab
C02 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\paired_r2\offline1220.py | 40c08738a5d5022f3f95aca8a00bf44573d41e4d49ac87022dfa58611f32ad1a
C03 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\paired_r2\paired.diff | bb282343e88a17319510d88ec5c7f14fe3532bb1e84afdf280e36c375f476db8
C04 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\paired_r2\synthetic_03.txt | 16e3526bf66c82e8b5f9d4464a317442eb8322c07aecb881bb7fa4825704a06c
C05 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\paired_r2\cumulative.diff | d45f4fd9c53dd15d91e02340dd4e414abfa63673ce7adb595ac6008464625c9e
C06 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\means_r1\synthetic_02.txt | f435350a07a243506a0a49f551452a35b839b01406a963e8c3c348ffd067c26e
C07 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\synthetic_01.txt | 4bafe78fa377e3080b3cd4176d6b2099f77b42bc479f30b6558825cadd0aad86
C08 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\sources.txt | fdc17e63471ba641c63a57a68aae554ce6aed57a32cd0bb567cc7ba280568a24
C09 | sha | T5\cl1220_multiobj_readiness_and_deployment\SUPPLEMENT_CL1220_PAIRED_ORDER_r2.md | 46637bf51b58f5fec31629d01bd4d18491e3cc448e6112de29885fdb2067704d
C10 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.py | a230ca8f110837de19d22977dbd669c639bda0a749ce12e72e64df4638b5ed01
N01 | nocode | Scope, interpretation and remaining integration gaps
```
