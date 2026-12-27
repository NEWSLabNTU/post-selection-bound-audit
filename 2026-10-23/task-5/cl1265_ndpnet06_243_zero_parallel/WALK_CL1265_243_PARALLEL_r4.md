# CL1265 | Walk of the 243 scheduling change [N01]
Tier 2 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 13:13 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

Scope. Keep the existing 06 zero run and CL1199 walk except the serial switch. The owner permits only replacement of the sleeping waiter [C01]. A mistaken handover could lose the queue or double work for a day. Keep the evidence and reconcile before any recovery [C01][C05][C07][N01].

|Transition|Inputs and effect|Refusal and evidence|
|---|---|---|
|Stage|The stage script checks the host and original manifests, exclusively creates parallel06_01, then checks its three decoded files. I compared each embedded byte stream to the supplied file. The two original manifests cover 68 matches at this observation, three target hashes remain due [C23][C24][C25][C26][C28][C29][C31].|Stop on collision, bad digest or identity. No prior launch inferred [C16][C23][C30][N01].|
|Arm|The arm script repeats the checks and creates one tmux session. The controller locks runner_N2.lock, prints original check status and requires free memory of 16000 MiB and disk space of 200000000000 B. A printed status alone does not gate the header, so require a good precheck before arming [C22][C24][C09][C31][N01].|No takeover on low resources or lock conflict. Prior observation is not a reservation [C24][C32].|
|Replace waiter|Check the exact account, pane, argv, N1 parent, sleep child, WAIT_N1, no N2 or YIELD and distance from N1 completion [C25]. Send TERM via pidfd only to 2855142 and verify session exit and surviving N1 [C25][C01]. The old switch cannot then issue its own YIELD [C01][C04][C14][C24][C25][C30].|The prior guard ran without a signal. A guard change, timeout or uncertainty stops the handoff. If already retired there is no automatic backup switch [C25][C30][N01].|
|Two windows|Same windows, N2:0, model and start checks. The original gate still stops on failed reading. The wrapper releases its lock before the runner reacquires it. Only the assigned executor may start it [C01][C22][N01]. A competing holder yields refusal, no second start [C04][C09][C10][C24][C26][N01].|Inspect the start and actual shard receipt separately. A successful tmux creation does not establish a start [C22][C24][N01].|
|Run|I compared runner sources. Only seed, product and concurrency assertion, the exact N1 child exception and one extra memory reserve differ [C09][C26][C27]. N1 continues under its original scheduler. Outputs, rates, locks and completion keys are product-specific. Shared disk, GPU and YIELD still couple resource availability [C09][C10][C17][C26][C27].|Existing failure, check and retry limits apply. Do not infer a speed gain. Report an unexpected stop without starting another switch [C05][C26][N01].|

The original registered comparison and recovery evidence retain their prior scope. No exercise of the new live signal or production path is claimed here [C02][C03][C07][C08][C30][N01].

SUPERSEDED-OK ssh_log.py is the established PC logging route for these 243 receipts. The CL447 variant belongs to a different job [C05][C19][C30][C31][N01].

```claims
C01 | sha | T5\cl1265_ndpnet06_243_zero_parallel\OWNER_CL1265.txt | 62d0afcfe61d69692e4aa51091554f4099f13cf9816770ab0757c3f1c40b4a84
C02 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | c9eee9ec911438119868dfe3567a9922a98f8402a8e1738e632000c74a21ced3
C05 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\APPROVAL_CL1199_NDPNET_07_N1_118_AND_06_N2_243_BY_SHA.md | 76376b921e11dd163f0321f88a66b793a8fbac9c0c29cc2c14aba7fc0dba5a2c
C06 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
C07 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\WALK_CL1199_NDPNET_TWO_ZERO_ARMS.md | 78f6f1be75b81e36b78bf10c06553d97d57ce2dae36aacddb71024a8004a33c5
C08 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\EVIDENCE_CL1199_NDPNET_TWO_ZERO_ARMS.md | a93a9b22943233ef23e7345b7f5d545d7f82e12912f525ac5dca1b09819b7d1d
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\config_N2_06.json | 90931def7626e7acc7b8e16e4da51a538d27f113c6f231b22058b61ee76edc74
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\total_zero.py | 6f0978815f8611759ba1fe358a603b001611214a856e7c68a63035275b27e77c
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9377_10.4.42.243\stdout.txt | a638a0b0ad86f60e67b4ad9cb9b971b09df018d2d6a632418d22b97cbcd71c7e
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9378_10.4.42.243\stdout.txt | 7b4d994e11857652d16a37c633cba24a6b2a7782c5b136bff9a1733feca426af
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9379_10.4.42.243\stdout.txt | a340b91bc761fac8570fb722bb5615fad11c7786ce36100a9a797397033c9d5d
C16 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C17 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\config_N1_02.json | 17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457
C18 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CLAIMS_APPROVAL_CL1199_NDPNET_07_N1_118_AND_06_N2_243_BY_SHA.txt | 3332b485c436d727aaaa2e78b9355c1b83659d845e2b4545d9ba0f63fe96ee16
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C20 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C21 | sha | T5\cl1249_ndpnet08_host_placement\CLAIMS_RECORD_CL1249A_OWNER_AND_243_ZERO.txt | 42ae1cb88c8e48223b24c52cc7ce18bb690412de1b105ac7c720ae301e6802bd
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\arm.sh | 2c6e45252fdd53d2a6ed027ae4a82fda5977e29839f18ef682d13b7ef5f65241
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\stage.sh | 486aa13a8253cb85f75c96989ac072e5ce67ca5cb57e94969cb8da12f2261543
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\takeover.sh | 6b047008b4bc0b2c66c17b9b640f4f3700a63cf1ea16c62f0b041981903b5cc1
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\guard.py | ddec0659860237bc4dbd524757d50971f58f615d4be2f503989db99c92d58a18
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\parallel_runner.py | 4e1e7d238b96765765ec0dca13055a2462582df2b319325594626d12faac97a4
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\build.py | aedf51363e3dff2ffa718bb9912d8622f1c23f199ad01187b6c2e597c3a69171
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\pre.tsv | 24d9fd705ef54e0ef6c8c588c4d7e0c960b9355bc685483a5140c3084eb3dddd
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\site.py | 10e0018a72a725343d6ff31cd3906dd8fc754ac5830fb107a9e685ef2f55d23c
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9380_10.4.42.243\stdout.txt | d4d7c472aad233d4925fc4540ebcd127d7448e8c89905fa8e4dfdf8d8f1dccb4
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9381_10.4.42.243\stdout.txt | 2d0880eb07aa5407adc77348bd883363bda987bc24eef9c1853fd32686535d31
C32 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9384_10.4.42.243\stdout.txt | 1b30fd443545c5460d3a17bfabc8f7f20d54ea68210fc7c77abcbfc2503ba257
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
