# MT-CL1308-a02 | STATUS02
Tier 3 - Preserve failures and hold the affected stage on wrong or duplicate data access.
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

SUPERSEDED-OK ssh_log.py Original 241 route retained. The CL447 branch expands unrelated removal paths [C14][N01].

CL635 release, research-core and research-analysis, v6 [C10][C11][C12][N01]. Owner lines 1–5 and request lines 10–22 [C01][C02][C03]. Recovery r2 lines 14–20 and final delta review govern this CPU replacement [C04][C05][C06][C07][C08][C09].
Read administrative marker presence, START identity, and live I/O counters of the issued supervisor tree for progress [C13][C14][C15][C16][C17][C18]. No input files, private products or process control [C13][N01].

```access
READ | pc | T5\cl1309_keyan10
READ | pc | T5\cl1308_keyan10
READ | pc | T5\cl1309_mt_independent_review
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\*
READ | 241 | /proc/meminfo
READ | 241 | /usr
READ | 241 | /bin/bash
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a02
WRITE | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a02
READ | 241 | /proc/*/io
READ | 241 | /proc/*/task/*/children
READ | 241 | /proc/223947/cmdline
```

```claims
C01 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C02 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C03 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C04 | sha | T5\cl1309_keyan10\OWNER_MT_A02_CL1309.txt | 0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b
C05 | sha | T5\cl1309_keyan10\REQUEST_MT_RECOVERY_CL1309_r2.md | b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7
C06 | sha | T5\cl1309_keyan10\CLAIMS_REQUEST_MT_RECOVERY_CL1309_r2.txt | 23542887e7561970ad1a388a9e126511125db7d520ce424cfa1e16a6c52bc4b0
C07 | sha | T5\cl1309_mt_independent_review\BOUND_MT_CL1308_A02.md | a4bd87cf66b635b59a7e26939776cae5b84b7c5888a539a3ac04d5a50f884d72
C08 | sha | T5\cl1309_mt_independent_review\CLAIMS_BOUND_MT_CL1308_A02.txt | 0046c5ed331212b45d5d5dd6e20f3c724e4c0f2a8876c3db7dbe312b3edb064a
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CHAIN.tsv | 1e1e674efbe71329e35135e08e64f2f79c14a1cbf28176683e696491f3431748
C10 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C11 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C12 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C13 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\status02.sh | 35d5d31dc66d8b7a3df0bfb1e7b395083ab74f67ea32bc30edb5c52c0462e3e7
C14 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9524_10.4.42.241\stdout.txt | eafccd279c3db90062eaece12faeda0a57aac9a5a550b21d8d1b3e0e9fbf0fd3
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9524_10.4.42.241\meta.json | ae032af62af8ab829c573d5d1d664f47ac21e8e304c7ffa8103074f3bd5207c2
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\send02.sh | 1b3d45a9f18c54ac6870993ce184f458fe1e6152d43f069ce76123f6f4866160
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\release02.json | f00cc746f58cbd00e48259875e5d3d5de84b41ee94346cfa34712dde1996b15c
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\call_chain.py | e4ce9853f9f5da602a316ad7cc7abfb59643681a28b52fd7b0b7ad91baf3c20a
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\collect.sh | 75916483b042a16c77c0b95718602dcf3a7ec7997e52f0b4647228dd347fa4ea
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\launch_cpu.py | 2f9fa1230f38d0bd867e560b44a8e29055df14809ce94afe691814511edd806e
N01 | nocode | Scope, administrative limits and remaining conditions
```
