# MT-CL1308-a01 | 241 CPU origin
Tier 3 - Wrong data scope or duplicate access invalidates this attempt. Preserve failures and hold the affected stage.
Action: none

CL635 release, research-core and research-analysis, pre-launch-gate, v6 [C10][C11][C12]. Executor record for owner lines 1–5 and request lines 10–22 [C01][C02][C03]. Effective independent receipt with suffix _2 covers the unchanged CPU entry [C04][C05][C06][C07][C08]. The owner-directed one-time input boundary precludes rehearsal on real records or opening later inputs [C01][C02][N01]. No additional reviewer approval or whole-chain rehearsal asserted [N01].

## HOLD after one CPU registration

The 241 root is /home/thsxw/mtr_formal_241/mt_cl1308_a01 [C15][C24]. No accepted identity projection, roster, counts or scientific result. Preserve the original attempt and hold all dependent execution without retry [C02][C19][C22][N01].

| Taipei | Observation | Scope |
|---|---|---|
| 14:34:03 | #9517 returned 0, exclusive inode 45501566, 267 dependencies, no-input isolation probe 0, personal quota unknown | placement and resources [C15][C16] |
| 14:36:11 | #9518 returned 0, supervisor PID 3352100 | submission of reviewed package with bound release [C17][C18][C25][C28][C29] |
| 14:36:12.128556 | START | one durable registration, no further registration permitted [C19][C24] |
| 14:36:12.623026 | linked HOLD | 0.494470 seconds after START, origin directory created [C19][C22] |
| 14:36:46 | #9519 returned 1 | administrative collection failed while parsing the outer receipt [C19][C20][C21][C26] |
| 14:37:19 | #9520 returned 0 | read-only marker reconciliation, PARENT empty, no EXIT or CLOSED [C22][C23][C27] |

The launcher catches exceptions after START and writes a linked HOLD without recording a reason [C24]. The observed state localizes the failure to the interval after origin directory creation and before durable worker exit capture [C22][C24]. The exact failed operation, whether the real child opened any input, and its exit code remain unknown [C22][C24][N01]. No claim of zero accesses, a bad input or a particular cause [N01].

The separate receipt supervisor I wrote opens PARENT.json in binary exclusive mode and passes it to json.dump, which writes text [C25]. That error explains the empty outer receipt after the launcher returned [C20][C22][C25]. It cannot explain the preceding HOLD [C22][C24][C25]. The launcher defines status 72 on caught failure, but no observed parent exit code survives [C22][C24][C25]. Keep both failures and all markers unchanged [C02][C13][C14]. No later real opening, GPU reservation, process control or additional monitoring [N01].

```claims
C01 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C02 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C03 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\REVIEW_r2.md | 9d648e78d828007636ad22d0e47a92f2c06119d03195b16b833ad1e730ef7042
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\CLAIMS_REVIEW_r2.txt | 73632f2bade10e3379107764072008450b3f6c90b4e4006b3483855d97e1b4cc
C06 | sha | T5\cl1309_mt_independent_review\REVIEW_MT_CL1308_CPU.md | cc5b799f39f2c17a84956be96eb0bb125ff37018cabbbc4bd6e97741e1a9a840
C07 | sha | T5\cl1309_mt_independent_review\CLAIMS_REVIEW_MT_CL1308_CPU_2.txt | 6cb9f9480e6c314ab5c0ce6f0d1fcfcae065722a41046f7b78874f0d956247f0
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\PACKAGE.tsv | 42ccf8464d5034fa63345190b0ac8f70ec2aece92037a4811c252fafe28deaff
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\EXPECTED_SCOPE.json | 25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05
C10 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C11 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C12 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\WALK_MT_CPU_20261216.md | 60824eb65a87c84517aa8d40616caa99d89923301ef2bc3683c052f07a209ca9
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\EVIDENCE_MT_CPU_20261216.md | 639c8e2a74e11c1a53183ae4649e0fef8c639b46ce10c096f428d692fae6719e
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9517_10.4.42.241\stdout.txt | 67ee813eaed1d17485323f8d96f03a344d7ec635d006eca5fd4c96e1c95d8c5c
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9517_10.4.42.241\meta.json | dca19d651bee3a153e9bfa8b4650e5f6d1ba715136994bd2de591120ea5865a4
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9518_10.4.42.241\stdout.txt | 3727e39b0cc41993489de161394c18341f9da1c69186fa18a6e913c3ebf4ec82
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9518_10.4.42.241\meta.json | 78b76b4d5bc86456e210092a3cf9b1008658688238ddd9ecf4fd4d7ee1f6e4be
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\stdout.txt | f146eb9989576f49076492fa2c11c7685b9f159ddf036a725d4c29758fefbb70
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\stderr.txt | c3ffa0e28371fcec20e2dc1adcbc89b24171863d9e5e866b243fc1da4e1fbec0
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\meta.json | 66e53774623c6da3348e56cc25667f21f0e4adb726998af8540cdda2fe137165
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9520_10.4.42.241\stdout.txt | b75feb88a04c0867ee63f8c2dae95ed29d3bd1eebefa13e240f5e0f89a079975
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9520_10.4.42.241\meta.json | dfd6d1994d2e108a6bf8407b101f946ebc5518e814ab978d921535ed5cc11fec
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\launch_cpu.py | e17c45efe49c66541646eb15b7b8f74a413a5ee2d790b8583b081995c5bc307f
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\issue.sh | 8056ffd9c4fe79e9e4820774754e523e7f75e6320c45845f52edcac451cdc671
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\collect.sh | fec5622051764d8f0f4e1a258842dcf7e1cb6e82286af069ed3bf414c07e51c6
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\hold_receipts.sh | 9493cb1c460e6e708d7a2d3dc11372d6d01b8add55760d7b3230c0d68fc0a43d
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\release.json | b7fe921cf1f2e2e0c84a9930dc9c36563f4a087f92523b2580434a5c2f0ed2c5
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\CLAIMS_ISSUE.txt | 4a89c0dca2ca84a0a32b88aca946a0965b226d23bfe0a3cb0cb34e0b04103ed6
N01 | nocode | Scope, administrative limits and remaining conditions
```
