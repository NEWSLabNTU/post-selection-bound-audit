# CL1162 section 3: space of 241 `/mnt/evo` measured; proposal to write seed 08's sets to `/home` [C01]

Tier 1 - if this is wrong a chain stops at a disk check; recovered by: the checks refuse before anything is overwritten, and a sealed set is not touched.
Action: none

Written 2026-12-14 01:55, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under ruling CL1162 [C01], skills release `T5\cl635_skills_release_active`, reviewer tools v6.

**Result.** 149.21 GB are free [C02]. Seed 07's chain still writes 23.97 GB [C03] and, if nobody else writes, ends with 125.24 GB free [C02]. Neither of your two reporting cases is met [C04][C05]. Your inference holds: the drop since 19:46 is ours, 62.23 GB by seed 07's chain [C06] and 8.01 GB by another task under our account [C07].

**Seed 08 does not fit on `/mnt/evo` in any order.** One seed takes 109.49 GB, which would leave 15.75 GB [C08]. That is under the floor of 20 GB that the chain's own programs need [C09]. I therefore propose `/home` for all of seed 08, not only until the multi-object run has passed its gate [C08][N01].

**Asked of you:** approve the four changed generator files of section 4 by digest, and write access to `/home/thsxw/wf_p7_cl1020` on 241 for one short rehearsal and then for seed 08 [N01].

Units: GB = 1e9 bytes, allocated on disk. One read-only reading on 12-14 at 01:51, with nothing deleted and nothing written on 241 [C10][N01].

## 1 Your item 1: sets of seeds 06 and 07

| Set | Seed 06 | Seed 07 | Still to write |
|---|---|---|---|
| reference xy30 | 0.05 GB | 0.05 GB | 0 [N02] |
| full actions | 23.24 GB | 23.24 GB | 0 [N02] |
| zero gates | 0.001 GB | 0.001 GB | 0 [N02] |
| N2, two sets | 23.72 GB each | 23.72 GB each, sealed | 0 [C11][N02] |
| N1 a0, N1b a0, N1 a1 | 4.84 GB each | 4.84 GB each, sealed | 0 [C12][N02] |
| N1b a1 | 4.84 GB | 0.25 GB, in writing | 4.59 GB [C13] |
| N1 a2, N1b a2, N1 a3, N1b a3 | 4.84 GB each | not started | 4.84 GB each [C14][N02] |

- 6 of the chain's 11 segments are sealed, 5 are not, one of these in writing [C15].
- The chain has had no failure and its re-arm program has not acted [C10]. At seed 07's own pace it ends on 12-14 between about 05:34 and 06:22 [C16].

## 2 Your item 2: free space and who wrote

| | |
|---|---|
| Free on 12-13 at 19:46:55 | 219.46 GB [C17] |
| Free on 12-14 at 01:51 | 149.21 GB, a drop of 70.25 GB [C17] |
| Written by seed 07's chain | 62.23 GB [C06] |
| Written below `/mnt/evo/thsxw/cl1137_reader_real_inputs` | 8.01 GB; our account, not my task [C07] |
| Not explained by our account | 7.7 MB [C18] |

- **Under 85 GB at the end:** no, 125.24 GB [C04].
- **20 GB more gone than the chain explains:** no, 8.02 GB [C05].
- The multi-object gate of 70 GB is met now and at the end of seed 07's chain, if nobody else writes [N01].

## 3 Your item 3: top of `/mnt/evo`

| Folder | Size |
|---|---|
| `thsxw` (ours), parts measured | 998.09 GB [C19] |
| `aeon`, `t`, `tkyen`, `waynecheng191` | other owners; readable, not entered, so no size [C20][N01] |
| These four, `womd_eval/raw` and folders with protected names, together | 800.53 GB, as used space less what I measured [C21] |

The largest of ours:

| Folder below `thsxw` | Size |
|---|---|
| `cl417_exposure` | 481.36 GB [C22] |
| `womd_eval/wf_p7_cl1020` | 207.93 GB [C19] |
| `mtr_formal_241_evo_20261202` | 207.71 GB [C23] |

This is a list, not a proposal to delete anything [N01]. Below my own folder, 24 folders with protected names were not entered; their size is in the 800.53 GB [C24][C21].

## 4 Seed 08 to `/home`: what changes

**Places to change: four files on the PC, none on 241.** The generators get one new key, `sets`, the folder for a seed's sets [C25]. For seed 08 it is `/home/thsxw/wf_p7_cl1020/sets`. Input gates, action cache, code, release files, waiter folders and the P6 landing stay where they are on `/mnt/evo`; the change does not touch their paths [C34][C35].

| File in `T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home` | sha256 | Change |
|---|---|---|
| `make_main_first.py` | 9e7d37e8… [C26] | the key; outputs of segments 1 and 2 |
| `make_main_release.py` | 1ed667a7… [C27] | the key; also the exact tmux name you asked for in CL1063 |
| `make_later_release.py` | ae5bf8bb… [C28] | the key; outputs of zero gates and positive sets |
| `make_cl1058.py` | e1087001… [C29] | the key; import from the same folder |

The complete difference is in `records\DIFF_CL1162_HOME.txt` [C30]. The re-arm generator needs no change: it takes the output folders from the release file [C31].

**Does the numerical path change? No.**
- The programs that compute are the released `code_s06` and `code_p7g`, checked by the same manifest digests [C32][C33].
- In the release files and waiter configs only folder names change: every changed value is the same path below the other folder [C34][C35].
- The recorded parameter digests and the seals differ, because the parameters contain the folder name [N01].

**Tested on the PC, with seed 07's manifest as the stand-in** [C36]:
- Without the key, with the released tools embedded, all 17 files of seed 07's released main and later steps come out byte for byte [C37][C38].
- The two changed tools without the key differ from the released ones in one line, the exact tmux name [C39].
- The comparison finds a changed amplitude index, so it can fail [C40].

**Is a rehearsal needed? Yes, one, short, on the CPU of 241.** No released rehearsal had the sets on another disk than the waiter folder [N01]. It uses the CL1058 rehearsal with the key set [C41], and has to show:
1. all segments sealed below `/home`, none below `/mnt/evo` [C34][N01];
2. a release whose output lies outside the new folder is refused by the waiter [C42];
3. with the stand-ins of the CL1064 rehearsal [C49], a re-arm after a simulated lack of memory moves the failed folder aside on `/home`;
4. free space, disk type and read speed of `/home`.

**What I have not measured:** `/home`. Your ruling quotes 1,859,979,694,080 bytes free there [C43]. Its speed should matter little: the zero gates read the 23 GB ledger once, spread over the run [C44], and a positive set reads back only what it has just written [C48]. Readers that look for seed 08 below `/mnt/evo/…/sets` need the new folder; I change my own, and I have not looked at other sessions' [N01].

## 5 Next

- On your approval by digest: I build the rehearsal, deliver it with its digest, and run it once released [N01].
- Seed 08's three steps are generated only after its P6 landing and your supplement, as before [C50].

## 6 Raw text

`records\READ_EVO_SPACE_CL1162_241.txt` [C10], `records\EVO_SPACE_NUMBERS_CL1162.txt` [C45], `records\TEST_CL1162_HOME.txt` [C36], digests recorded before the first run [C46][C47].

```claims
C01 | sha | T5\cl1162_ruling_multiobj_womd_abc_accepted_and_241_evo_space\RULING_CL1162_MULTIOBJ_WOMD_ABC_ACCEPTED_AND_241_EVO_SPACE.md | 365fdb0e759c5401bc8c265ffaafb9bbed0fe43cb717fca3255ee253fbf9f2ab
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 14 | contains "= 149.21 GB; free when the seed 07 chain ends, if nobody else writes: 125.24 GB"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 13 | contains "23965188096 bytes = 23.97 GB"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 15 | contains "end value under 85 GB: False"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 19 | contains "8.02 GB; under 20 GB: True"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 17 | contains "62.23 GB"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 18 | contains "cl1137_reader_real_inputs: 8.01 GB"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 21 | contains "109.49 GB; seed 08 on /mnt/evo after seed 07 would leave 15.75 GB"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_later_release.py | 22 | contains "FLOOR = 20 * 10 ** 9"
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_EVO_SPACE_CL1162_241.txt | 15b7b8297131d9427c1dd1b29f23e4485a4012986f26399a3d7fc2f9c06f607e
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 5 | contains "written 23.72 GB  seed 06 23.72 GB"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 6 | contains "written 4.84 GB   seed 06 4.84 GB"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 7 | contains "written 0.25 GB   seed 06 4.84 GB   still to write 4.59 GB"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 11 | contains "still to write 4.84 GB"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 12 | contains "not sealed yet 5 (one of them in writing)"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 28 | contains "12-14 05:34 to 12-14 06:22"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 16 | contains "219.46 GB; drop until now 70.25 GB"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 20 | contains "7.7 MB"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 24 | contains "207.93 GB; our parts measured together 998.09 GB"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_EVO_SPACE_CL1162_241.txt | 53 | contains "readable NOT ENTERED"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 25 | contains "800.53 GB"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_EVO_SPACE_CL1162_241.txt | 62 | contains "481356177408"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_EVO_SPACE_CL1162_241.txt | 66 | contains "207712239616"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 26 | contains "24"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_first.py | 81 | contains "or p7 + '/sets'"
C26 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_first.py | 9e7d37e8adf4653ed1717b0b81a6f565cbc9ca28fbf5ce6a80f18fda69d279f5
C27 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_release.py | 1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80
C28 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_later_release.py | ae5bf8bb7f59dc3d9dbeecee3ccb17f606af4dee99ad9a3ce8c371ab5ab19a4a
C29 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_cl1058.py | e1087001742c053c3c63b95ae65ffc7b901dc70e251a06b4212dea449afb8623
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\DIFF_CL1162_HOME.txt | f50ee7d49dbb18807d4ed6524ee1673a638d61eb228d9fb69919e74a81f4d053
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 63 | contains "outputs=[p['output'] for p in self.doc['segments']]"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_first.py | 20 | contains "code_1_manifest='1af7b7669f3597777890b5bd064bab827f2ce8945329aac75c22e673ae9ff076'"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_first.py | 21 | contains "code_2_manifest='89d17248a9e76c216f988c89614031e80a40ae4b076cd0b4a0458336ee9190d0'"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\TEST_CL1162_HOME.txt | 5 | contains "32 values changed, all the same path below /home/thsxw/wf_p7_cl1020/sets; others: []"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\TEST_CL1162_HOME.txt | 9 | contains "2 values changed, all the same path below /home/thsxw/wf_p7_cl1020/sets; others: []"
C36 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\TEST_CL1162_HOME.txt | 530b61211626c3c575f2b200c010ca60bad7112dd68b1dab9710cf57e1d3cb9d
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\TEST_CL1162_HOME.txt | 1 | contains "PASS 15 files compared with release_cl1058/s07_main_first; different: []"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\TEST_CL1162_HOME.txt | 2 | contains "PASS 2 files compared with release_cl1058/s07_later; different: []"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\TEST_CL1162_HOME.txt | 3 | contains "make_main_release/arm_and_place_241.sh"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\TEST_CL1162_HOME.txt | 22 | contains "a changed amplitude index is found"
C41 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058_rehearsal\rehearse_cl1058.py | b7450c47c8224fe3e6155c784e66eb6bf3ec85b5b9cdfe6cb633dd9da547636f
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 136 | contains "return None, 'output is outside the P7 folder'"
C43 | line | T5\cl1162_ruling_multiobj_womd_abc_accepted_and_241_evo_space\RULING_CL1162_MULTIOBJ_WOMD_ABC_ACCEPTED_AND_241_EVO_SPACE.md | 78 | contains "1859979694080"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 208 | contains "ledger.read_predictions(doc)"
C45 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 1dc35c5a6a3b63a06074cfcb9f6082e4c0989612ceb93dc5f0972e42f1acf532
C46 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1162_READ.txt | c085475bcd712724297ab2baf071264e576cbe7af78a73f8fad8fb6d302792d3
C47 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1162_HOME.txt | 3de5f7417b38183f876cc4634f1786f40062650accc859bc1a0ef3329aa86a67
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 244 | contains "produce() has read the shard back from disk"
C49 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064_rehearsal\rehearse_cl1064.py | 96812de0c151a6799eab4625b44c26a8c1b24704b25b9fdfff94712ca9831215
C50 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\RELEASE_CL1063_WFWOMD_LET_GO_AND_LATER.md | 01d4b7b79bcb0e7d22023d14f2fa6cd3af792a9b3e33da93f278a6502dee5480
N01 | nocode | my proposal, request or plan, what I did or did not look at, or a comparison with the limits named in the ruling
N02 | nocode | sizes in the same reading and number file, in bytes there, rounded here
```
