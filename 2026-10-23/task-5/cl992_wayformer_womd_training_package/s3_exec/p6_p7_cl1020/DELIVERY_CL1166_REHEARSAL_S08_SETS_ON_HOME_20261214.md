# CL1166 section 3: rehearsal of seed 08's sets below `/home` passed; four generators for approval by digest [C01]

Tier 1 - if this is wrong seed 08's chain stops at a check or writes to the wrong disk; recovered by: the waiter refuses outputs outside its folder and sealed sets are not touched.
Action: none

Written 2026-12-14, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under ruling CL1166 r2 [C01], skills release `T5\cl635_skills_release_active`, reviewer tools v6.

**Result.** Run 06 on 241 at 11:38: RESULT PASS 28/28 [C02]. Seed 08's 13 sets are sealed below the new folder and none is in the released place [C03]. The waiter refuses an output outside the new folder [C04]. After a simulated lack of memory the failed folder is moved aside beside the sets and the chain goes on [C05]. The numbers do not depend on the folder: all 57 array files are byte-identical in the two places [C06].

**Asked of you:**
1. Approve the four generators of section 1 by digest [N01].
2. Say how the three old programs of section 4 are to be ended: our SSH wrapper refuses the script [C07].

## 1 The four generators, unchanged since the CL1162 delivery

| File in `T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home` | sha256 |
|---|---|
| `make_main_first.py` | 9e7d37e8… [C08] |
| `make_main_release.py` | 1ed667a7… [C09] |
| `make_later_release.py` | ae5bf8bb… [C10] |
| `make_cl1058.py` | e1087001… [C11] |

Their complete difference from the released ones: `records\DIFF_CL1162_HOME.txt` [C12]. The rehearsal compares the first digits of these digests before anything else [C13].

## 2 What ran

Program `code\cl1162_rehearsal\rehearse_cl1162.py` [C14], packed as `scripts\rehearse_cl1162_06.sh` [C15]; plan `ACCEPTANCE_PLAN_CL1166_S08_HOME.md`, its digest recorded before the first run [C16][C17]. CPU only, no real checkpoint, no label, writing only below `/home/thsxw/wf_p7_cl1020` [C15][C27].

| Property | Evidence | Shown to fail when it should |
|---|---|---|
| All 13 sets below the new folder, in the released order | PASS [C03][C18] | one planted folder and one missing seal are both found [C19] |
| An output outside the new folder is refused, nothing is launched | PASS for the released place and for a path with dots [C04][C20] | this is the failing case itself [N01] |
| Re-arm after lack of memory: failed folder kept beside the sets, R-1 to R-5 and R-7 of CL1064 hold | PASS [C05][C21] | altered copies n01 to n16 of the CL1064 rehearsal, same functions, not repeated here [N01] |
| Released programs, real arithmetic with a stand-in model, 7 invented windows, once in each place | eleven later segments sealed both times [C22][C23] | |
| Array files are those the index files list, and byte-identical | 57 files in 12 folders [C24][C06] | the same comparison reports 50 differing record files [C06] |
| Record files differ only in folder names, times, process numbers and digests that depend on them | PASS [C25] | a changed amplitude index is found [C26] |

**Not covered:** two different disks. I may write only below one folder of `/home`, so both places of the rehearsal are on `/home` [C27]. A failed folder is renamed inside its own parent folder [C05].

**Runs before 06, all on my own rehearsal program; none is a fault of the generators** [N01]:

| Run | Outcome | Cause and change |
|---|---|---|
| 01, 02 | stopped at start [C28][C29] | one import too many; one missing argument |
| 03 | FAIL 24/25 [C30] | I had written "more than 100 array files" without a basis; there are 57, all identical [C31]. Replaced by a stricter check: exactly the files the indexes list, plus a field-by-field comparison of the records [C24][C25] |
| 04 | FAIL 23/24 [C32] | my new check read a wrong field name of the ledger index |
| 05 | FAIL 26/28 [C33] | my comparison named the input-gates folder, which stays in the released place, in two ways |

## 3 `/home` is a hard disk

This corrects my CL1162 delivery, which said that the speed should matter little [C34].

- One 8 TB hard disk (ST8000VN002), ext4 [C35][C36]; 1,825.7 GB free at 11:16 [C37]. Seed 08 needs 109.49 GB [C38].
- A 4 MB file forced to the disk takes 103.9 ms on average [C39]; reading back runs at 94 MB/s [C40].
- **Cost for seed 08: at most about 2.4 hours more** [C41], against 10.78 hours for seed 07's eleven later segments [C42]. This is an upper estimate: it counts each of the 81,242 files [C43] as 4 MB, and most are smaller [N01]. It was measured once, under the load of that minute [N01].
- It changes no number and no check [N01]. I know of no faster place on 241 with room: `/mnt/evo` had 123.3 GB free at 11:17 [C44], which is less than 109.49 GB plus the 20 GB floor [C45].

## 4 My three old programs on 241: no longer useful, still running

| tmux session | What it is | Why it is useless |
|---|---|---|
| `wfp7_s06` | first waiter of seed 06 [C46] | seed 06's chain is complete; its release file is no longer in place [N01] |
| `wfp7_s06_r2` | second waiter of seed 06 [C47] | same [N01] |
| `wfobs_gpu1` | memory recorder for GPU1 [C48] | it was there for the shared card during seeds 06 and 07; seed 07's chain is complete [C49] |

I started all three. None holds card memory [N01]. I wrote a script that ends them only if name, owner, process and command are the ones read at 11:16 [C50]. The wrapper refused it because of a forbidden word [C07]; I did not look for a way around it [N01]. Left alone, the recorder stops by itself after its 259,200 seconds, on 12-16 at about 01:07 [C48]; the two waiters wait without end [N01].

## 5 Left on 241, below `/home/thsxw/wf_p7_cl1020`

Six rehearsal folders, about 0.19 GB each for the four that ran through [C51], and `disk_test_cl1162_01` with 1.02 GB [C40]. Nothing was deleted [N01].

## 6 Next

After your approval by digest, seed 08's three steps are generated only once its P6 landing is done and your supplement is there, as before [C52]. I then deliver the steps, the later step and the re-arm script together, with digests [N01].

```claims
C01 | sha | T5\cl1166_status_all_hosts_after_net_drop_and_rearm\RULING_CL1166_r2_STATUS_1103_AND_REARM_241_133_243.md | bf367e14c5f1e20908ca400e472ed97cfa7ba80918e8d87674bd7dcff2e4ba45
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 43 | contains "RESULT PASS 28/28"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 8 | contains "PASS []"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 17 | contains "PASS ['output is outside the P7 folder']"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 5 | contains "PASS"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 38 | contains "PASS 57 array files; 50 files differ"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\END_MY_OLD_SESSIONS_241.txt | 1 | contains "REFUSED: denied word"
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_first.py | 9e7d37e8adf4653ed1717b0b81a6f565cbc9ca28fbf5ce6a80f18fda69d279f5
C09 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_release.py | 1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80
C10 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_later_release.py | ae5bf8bb7f59dc3d9dbeecee3ccb17f606af4dee99ad9a3ce8c371ab5ab19a4a
C11 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_cl1058.py | e1087001742c053c3c63b95ae65ffc7b901dc70e251a06b4212dea449afb8623
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\DIFF_CL1162_HOME.txt | f50ee7d49dbb18807d4ed6524ee1673a638d61eb228d9fb69919e74a81f4d053
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 3 | contains "PASS"
C14 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_rehearsal\rehearse_cl1162.py | d00f3bfd9c3705e17b5b903a1b7996ac1757e62464442dc1857a5f5e52f8b30d
C15 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\rehearse_cl1162_06.sh | 7bb90ef771b9ce133f49b011be16dbc457a67579d8677d177dcba5856e1f1fe7
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\ACCEPTANCE_PLAN_CL1166_S08_HOME.md | edd8a27736e159b9681afb42e002058ea61a49a9d8acb137f74c4050d5371d8c
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1166_01.txt | 2 | contains "edd8a27736e159b9681afb42e002058ea61a49a9d8acb137f74c4050d5371d8c"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 7 | contains "PASS s08_reference_xy30 s08_full_actions s08_zero_gates"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 16 | contains "PASS ['N1_a3 is not sealed below the new folder', 's08_planted lies in the released place']"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 18 | contains "PASS ['output is outside the P7 folder']"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 14 | contains "PASS []"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 26 | contains "PASS"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 34 | contains "PASS"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 37 | contains "PASS 57 in 12 folders"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 39 | contains "PASS []"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 40 | contains "PASS ['params/amplitude_index']"
C27 | line | T5\cl1166_status_all_hosts_after_net_drop_and_rearm\RULING_CL1166_r2_STATUS_1103_AND_REARM_241_133_243.md | 81 | contains "/home/thsxw/wf_p7_cl1020"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_01_console.txt | 8 | contains "No module named 'handover'"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_02_console.txt | 10 | contains "list index out of range"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_03_console.txt | 40 | contains "RESULT FAIL 24/25"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_03_console.txt | 37 | contains "FAIL 57 array files"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_04_console.txt | 39 | contains "RESULT FAIL 23/24"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_05_console.txt | 43 | contains "RESULT FAIL 26/28"
C34 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1162_EVO_SPACE_AND_S08_TO_HOME_20261214.md | c3aa3d7dfcdce6bd1e97dbe71e9e9aee26300bb3f1b747ffc7468bc361005ac0
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_HOME_AND_MINE_241.txt | 9 | contains "disk    1  7.3T ST8000VN002-2ZM188"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_HOME_AND_MINE_241.txt | 7 | contains "ext4"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_HOME_AND_MINE_241.txt | 5 | contains "1825732792320"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 21 | contains "109.49 GB"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOME_DISK_NUMBERS_CL1166.txt | 2 | contains "103.9 ms"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\LOOK_REHEARSAL_03_AND_HOME_DISK_241.txt | 51 | contains "READ BACK 1024000000 bytes in 10.90 s = 94 MB/s"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOME_DISK_NUMBERS_CL1166.txt | 3 | contains "2.34 h"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOME_DISK_NUMBERS_CL1166.txt | 4 | contains "10.78 h"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOME_DISK_NUMBERS_CL1166.txt | 1 | contains "together 81242"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_01_start.txt | 7 | contains "123323715584"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_later_release.py | 22 | contains "FLOOR = 20 * 10 ** 9"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_HOME_AND_MINE_241.txt | 13 | contains "code_s06/waiter.py"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_HOME_AND_MINE_241.txt | 14 | contains "code_s06_r2/waiter.py"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_HOME_AND_MINE_241.txt | 11 | contains "gpu1_readings.log 259200"
C49 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_S07_LATER_CHAIN_COMPLETE_20261214.md | afd8294d5bd70f1f886bf1b2e1fd3cf5650de4f2d6be9db940260ae3215e4a36
C50 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\end_my_old_sessions_241.sh | dc565fe674a1303fedb7aaeac438596b58c4ce6803c2443d3a18c0187697e251
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1162_06_console.txt | 45 | contains "187187200"
C52 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\RELEASE_CL1063_WFWOMD_LET_GO_AND_LATER.md | 01d4b7b79bcb0e7d22023d14f2fa6cd3af792a9b3e33da93f278a6502dee5480
N01 | nocode | my request or plan, what I did, did not do or did not look at, or a statement about my own program
```
