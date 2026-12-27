# MT-CL1308-a01 | 241 CPU runtime preflight
Tier 3 - Preserve any conflict and withhold entry.
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

CL635 release, research-core and research-analysis, v6 [C01][C02][C03][N01].
One logged 241 observation of root vacancy, CPU priority, runtime file identities, mount options and isolated id via bwrap [C04][C05]. No training paths opened, job control, reservation, GPU call, credential creation or candidate execution [C04][N01].

```access
READ | pc | T5\cl1309_keyan10\OWNER_CL1309.txt
READ | pc | T5\cl1308_keyan10
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\*
READ | 241 | /home/thsxw/mtr_formal_241
READ | 241 | /proc/self/maps
READ | 241 | /usr
READ | 241 | /proc/self/mountinfo
READ | 241 | /usr/bin
READ | 241 | /bin/bash
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
```

```claims
C01 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C02 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C03 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\runtime.sh | edf1e06dbb16fae65b04c99b8fbc90db36d1f19a6bdda7b62b4d08030e8e6620
C05 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | Scope, administrative limits and remaining conditions
```
