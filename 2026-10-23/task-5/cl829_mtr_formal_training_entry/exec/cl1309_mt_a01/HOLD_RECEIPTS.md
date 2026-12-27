# MT-CL1308-a01 | HOLD_RECEIPTS
Tier 3 - Preserve failures and hold the affected stage on wrong or duplicate data access.
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

SUPERSEDED-OK ssh_log.py Original 241 route retained. The CL447 branch expands unrelated removal paths [C14][N01].

CL635 release, research-core and research-analysis, v6 [C10][C11][C12][N01]. Owner lines 1–5 and request lines 10–22 [C01][C02][C03]. The original review and independent receipt cover the CPU origin [C04][C05][C06][C07][C08][C09].
Read the original administrative marker sizes, timestamps, digests and hold linkage following the failed collection [C13][C14][C15][C16][C17]. No change, replay, private output, training input or process access [C13][N01].

```access
READ | pc | T5\cl1309_keyan10
READ | pc | T5\cl1308_keyan10
READ | pc | T5\cl1309_mt_independent_review
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\*
READ | 241 | /proc/meminfo
READ | 241 | /usr
READ | 241 | /bin/bash
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a01
WRITE | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a01
```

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
C13 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\hold_receipts.sh | 9493cb1c460e6e708d7a2d3dc11372d6d01b8add55760d7b3230c0d68fc0a43d
C14 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\stdout.txt | f146eb9989576f49076492fa2c11c7685b9f159ddf036a725d4c29758fefbb70
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\meta.json | 66e53774623c6da3348e56cc25667f21f0e4adb726998af8540cdda2fe137165
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\stderr.txt | c3ffa0e28371fcec20e2dc1adcbc89b24171863d9e5e866b243fc1da4e1fbec0
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\issue.sh | 8056ffd9c4fe79e9e4820774754e523e7f75e6320c45845f52edcac451cdc671
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\launch_cpu.py | e17c45efe49c66541646eb15b7b8f74a413a5ee2d790b8583b081995c5bc307f
N01 | nocode | Scope, administrative limits and remaining conditions
```
