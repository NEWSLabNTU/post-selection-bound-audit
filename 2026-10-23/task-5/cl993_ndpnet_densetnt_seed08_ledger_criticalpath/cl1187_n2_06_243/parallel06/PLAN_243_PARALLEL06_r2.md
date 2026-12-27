# CL1265 | NDPNet 06 on 243
Tier 1 - Concurrent owners could duplicate a shard. Preserve evidence and allow only one N2 writer [C05][N01].
Action: none

The owner permits replacing the sleeping WAIT_N1 switch only. No change to N1, another computation, the other seeds, or positive amplitude [C17][N01]. The existing switch waits for N1 and would request the card via YIELD. Its original bytes remain intact [C14]. PID 2855142 was observed with only a sleeping child [C09][C10]. The N1 runner is PID 2288322. Completed 32 of 48 N1 shards, with the next shard advancing from three to four windows [C08][C09][C10][C11][C12].

The 68 manifest entries matched on 243, three scheduler files pending placement and target verification [C07][C11][C60]. Stage first, then arm once by digest after coordination [C01][C02][N01]. The original N2 lock covers the handover and two windows. The sole runner reacquires it for the shards. Recheck the old switch and its sleeping child by identity, signal only the switch through a PID descriptor and confirm exit before starting [C03][C04][C05]. If a failure follows retirement, report the uncovered wait and keep further starts on hold [N01].

The parallel scheduler recognizes only the verified N1 child, keeps the original one-process N2 order and requires 16000 MiB free before each N2 shard [C05][C13]. The extra 8000 MiB reserves room for N1. The original entry, config, shards, keys, checks, batch placement and output area remain unchanged [C03][C05][C06][C13][C15][C16]. Screen numerical differences separately from the start threshold. Stop scientific interpretation on any registered mismatch. An arithmetic zero does not certify byte identity [C16][C18][N01].
```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\arm.sh | 2c6e45252fdd53d2a6ed027ae4a82fda5977e29839f18ef682d13b7ef5f65241
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\stage.sh | 486aa13a8253cb85f75c96989ac072e5ce67ca5cb57e94969cb8da12f2261543
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\takeover.sh | 6b047008b4bc0b2c66c17b9b640f4f3700a63cf1ea16c62f0b041981903b5cc1
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\guard.py | ddec0659860237bc4dbd524757d50971f58f615d4be2f503989db99c92d58a18
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\parallel_runner.py | 4e1e7d238b96765765ec0dca13055a2462582df2b319325594626d12faac97a4
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\build.py | aedf51363e3dff2ffa718bb9912d8622f1c23f199ad01187b6c2e597c3a69171
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\pre.tsv | 24d9fd705ef54e0ef6c8c588c4d7e0c960b9355bc685483a5140c3084eb3dddd
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9378_10.4.42.243\stdout.txt | 7b4d994e11857652d16a37c633cba24a6b2a7782c5b136bff9a1733feca426af
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9379_10.4.42.243\stdout.txt | a340b91bc761fac8570fb722bb5615fad11c7786ce36100a9a797397033c9d5d
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9380_10.4.42.243\stdout.txt | d4d7c472aad233d4925fc4540ebcd127d7448e8c89905fa8e4dfdf8d8f1dccb4
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9381_10.4.42.243\stdout.txt | 2d0880eb07aa5407adc77348bd883363bda987bc24eef9c1853fd32686535d31
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9384_10.4.42.243\stdout.txt | 1b30fd443545c5460d3a17bfabc8f7f20d54ea68210fc7c77abcbfc2503ba257
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\config_N2_06.json | 90931def7626e7acc7b8e16e4da51a538d27f113c6f231b22058b61ee76edc74
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | c9eee9ec911438119868dfe3567a9922a98f8402a8e1738e632000c74a21ced3
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C17 | sha | T5\cl1265_ndpnet06_243_zero_parallel\OWNER_CL1265.txt | 62d0afcfe61d69692e4aa51091554f4099f13cf9816770ab0757c3f1c40b4a84
C18 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
N01 | nocode | Owner scope, operational decisions and limitations
C60 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\pre.tsv | regex MATCH | exactly 68
```
