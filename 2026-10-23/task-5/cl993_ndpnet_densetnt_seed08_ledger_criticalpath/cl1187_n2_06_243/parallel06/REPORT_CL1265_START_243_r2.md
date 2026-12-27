# CL1265 | NDPNet 06 on 243 | Zero amplitude handover
Tier 1 - A tolerance decision cannot establish exact agreement. Hold scientific interpretation and preserve evidence.
Action: read-only

## Registered fields

The two startup windows show nonzero differences from the original formal actions on 243. First 30 frame maximum absolute coordinate difference is 9.536121524433838e-06 m and maximum score difference is 1.8477439880371094e-06. The 60 frame maximum is 1.3350880635698559e-05 m. Top changes are zero [C07][C16][C17]. Exact agreement fails on this sample. No attribution to concurrency and no extrapolation to unexamined shards [C07][C17][N01].

The check covered 653 of 653 expected rows [C07][C16]. Identity, keys and values had empty failure lists. The checker confirms window order, S0, D and R key sets, orders rows by key and looks up the same formal actions in that order. All seven existing controls detected their intended faults [C07][C16]. The reported zero equal rows count uses arithmetic equality across 60 frames, scores and first choice. It does not count rows differing in the first 30 frames alone or compare bytes directly [C07][C16]. The original startup gate returned zero and the approved job proceeded. No scientific release [C07][C08][C17][C18][C62].

## Actual handover

The PC plan was corrected for missing citation tags before deployment. The earlier refusal remains on disk [C01][C02][C15]. Approval and receipt [C18][C19]. The 68 existing files and three new files matched on 243. No unresolved items in the two manifests or staged files [C03][C04][C11][C12][C60]. The original preconditions were checked before the single arm [C05][C06][C14]. Only the verified sleeping switch PID 2855142 was retired [C07][C10][C21]. Original N1 worker 3065842 continued on s32. The N2 worker 3178867 started s00 at 13:12:10 on 2026-12-15, host time UTC+08. Six N2 windows were logged by 13:13:31 [C07]. No completed shard claim or speed comparison [C07][C08][C09][C10][C20][C61][N01].

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\PLAN_243_PARALLEL06_r2.md | 16f8131c5457f392db73e8183b818735f357773be72d94869fb8bd29a9d9611a
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\CLAIMS_PLAN_243_PARALLEL06_r2.txt | 633200f382c8d22550e82acb0b25907c000b3fd6c130d017782f8220a3db35c7
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\deployed.tsv | cb3c407518040255edfc5526ab4bb2bb03116cf4cb33e44c0ee8d9d462c0ad91
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9386_10.4.42.243\stdout.txt | 6bd749eb45bd1043faa054d906ffe569fb635720946c8cdde17c1ad730b1f820
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9387_10.4.42.243\stdout.txt | 63e69a9e12fbbfa3d26bad1eeda41c1ef7627fe9d6e656148776e447397586be
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9388_10.4.42.243\stdout.txt | 025a1cbe41d47d72505155d80145d194a977718063b22e17b40cf88d324ea6ff
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\stdout.txt | 4f649d7094602d0755ae25539a0f22140b450e8868d97674cca0f73b747a6eb2
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\takeover.sh | 6b047008b4bc0b2c66c17b9b640f4f3700a63cf1ea16c62f0b041981903b5cc1
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\parallel_runner.py | 4e1e7d238b96765765ec0dca13055a2462582df2b319325594626d12faac97a4
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\guard.py | ddec0659860237bc4dbd524757d50971f58f615d4be2f503989db99c92d58a18
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\stage.sh | 486aa13a8253cb85f75c96989ac072e5ce67ca5cb57e94969cb8da12f2261543
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\arm.sh | 2c6e45252fdd53d2a6ed027ae4a82fda5977e29839f18ef682d13b7ef5f65241
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\progress.sh | b380579238ada7b1d01436c924cc86af34246fde8607dee6159fbfca14f517e8
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\prearm.sh | 2eb72fee3cc420685c9275ffab90bb34f0579f577dd9259b1b9a7c773e3be7a7
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\CLAIMS_PLAN_243_PARALLEL06.txt | 64f96c46ed45ac227b84a7174e725d53fd65af2046c4a63f084e03911b288683
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C17 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
C18 | sha | T5\cl1265_ndpnet06_243_zero_parallel\APPROVAL_CL1265_NDPNET06_243_CONCURRENT_ZERO_r2.md | 14b63c77c58da0ee8242f391f980c686930e91eadde839b73bdd2e0704fba051
C19 | sha | T5\cl1265_ndpnet06_243_zero_parallel\CLAIMS_APPROVAL_CL1265_NDPNET06_243_CONCURRENT_ZERO_r2.txt | b7d8d699f5efe80404c914f6cb66571ffe417b44a4e1c268b6d57f30e0dbe440
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\readstart.sh | 70b7889113dfee910f39b3955384963c68f280c0fb2f25aa9973244f7d722516
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9389_10.4.42.243\stdout.txt | d0ef8515290afd84d0236bae7ea5942b095ff9220d86c275361615d8037b745c
N01 | nocode | Owner scope, operational decisions and limitations
C60 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\deployed.tsv | regex MATCH | exactly 71
C61 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\stdout.txt | regex SHARD_START N2_20261006_s00_ | exactly 1
C62 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\stdout.txt | regex START_CHECK rc=0 | exactly 1
```
