# CL1312 | 139 MTR WOMD placement and one administrative observation
Tier 2 - Preserve active work and retained evidence. Hold the affected decision on conflicting or missing records.
Action: none

**Keep the original placement rule. At current capacity plan both 08 arms on /home, keeping runtime and inputs on NVMe.** No useful eligible copy set was established. No transfer, deletion, benchmark, background task, 241 contact or 08 issue. CL635 research-core and research-analysis v6, original authority unchanged [C01][C02][C03][C04][C05][C07][C08][C17][C18][C19][C26][C29][N01].

## 07 execution on 2026-12-16, PC Taipei clock

- One original collect returned zero at 21:52:52. F had 2,701 of 5,858 windows and 1,510,924 of 3,150,786 actions (47.95%). Parent 2496744 and F producer 2497101 were live with the original START and release. No HOLD, COMMON_STOP, F receipt, C count or terminal exit was present. The zero belongs to the collection [C09][C10][C11][C12][C13][C14][C22].
- Since 20:58:32 the F increment averaged about 458 actions/s. Since the 21:46:12 observation it averaged about 531 actions/s. These are PC observation intervals with different window sizes, unsuitable as single-row C speeds [C06][C13][C14][C15][C16][C20].
- The separate resource snapshot at 21:53:44–46 found the original GPU0 UUID and driver 580.105.08, one compute PID matching F at 6,718 MiB. Observed device use peaked at 6,728 MiB, free 25,382 MiB, utilization 66% then 0%. Two points cannot establish sustained spare capacity [C18][C20][C23][C24][C25][C26].
- Across about 2.21 seconds F stayed runnable, consumed 2.92 CPU seconds, wrote 73,695,232 bytes by process accounting and had no increase in reported delay ticks. Parent was in do_wait. Host CPU iowait was about 6.6% of aggregate tick changes. NVMe and home partition busy counters rose by 46 ms and 2,205 ms. Home was busy in this short interval. System counters cannot attribute that delay to F and a zero delay counter may be unavailable accounting [C24][C25][C26][N01].

## 08 capacity and custody

- The automatic hot threshold is 53,919,752,298 array bytes plus 11 GB, or 64,919,752,298 bytes. NVMe had 39,619,461,120 bytes free. The earlier F count leaves 28,063,147,826 raw bytes by 17,113 per action plus 60 per window. The resulting 53.363 GB deficit is approximate because the counts precede disk sampling by about 52 seconds and exclude remaining overhead [C13][C14][C18][C19][C25][C26].
- Home had 469,742,518,272 bytes free. Reserve 97,919,752,298 for 07 C and audit and 162,839,504,596 for all 08 areas including the original 11/12/32 GB extras. This leaves 208,983,261,378 bytes before unrelated changes. Both devices had ample inodes, writable ext4 and user/group ESRCH. The third disk had 1,778,602,979,328 bytes free but is outside the current automatic hot/cold selector. No 08 root was seen at the three locations [C14][C18][C19][C24][C25][C26].
- Preserve the current 07 hot and cold roots, four pins on both arms, both RUNTIME_END records, audit diagnostics and parent records in place for prior07. Preserve the two original medium productions, checkpoints, shared runtime, inputs, code and the 08 link to 07. Both checkpoint replicas are referenced by env.sha256 [C08][C17][C18][C20][C21][C26][C36].
- Bounded owner metadata on the separate candidate branches totals 9,384,357,888 single-link allocated bytes. Even crediting every byte would leave roughly 43.98 GB missing. The noise tree has one observed reference and two own-process inspections were incomplete. No proof of idleness follows from zero observed references elsewhere [C24][C26][C27][C28][C29][C35].
- The largest candidate, environment.tar, is 8,949,862,400 logical bytes. The historical 139 and NAS records agree on its digest. No current backup validation, restoration or path release is established. No large reread or copy was warranted given the shortfall [C04][C27][C29][C32][C33][C34][N01].
- At admission the original selector rechecks space and quota. On the home branch use /home/thsxw/MT139-CL1311-08-a01/{hot,cold,audit}. It avoids migration and waiting for uncommitted capacity. Home reads of F during C and readback may add latency. Waiting has no identified release event and the protected 07 roots must remain. No timing advantage from moving data or sharing the GPU is assumed [C03][C04][C17][C18][C19][C20][C26][C29][N01].

## Prepared C observation, unexecuted

From T5, one foreground invocation by the original operator when due, using a fresh local tag for each separately requested sample [C03][C08][C10][C11][C23][C30][C31][N01].

```powershell
python -B cl829_mtr_formal_training_entry/exec/cl1312_139/observeC.py c1312001
```

The wrapper uses the original collector for F stage exits, exact four pins, runtime digest and denominators. It returns after collection if C lacks a live producer or first count. Otherwise it binds the same F receipt, records two GPU, process and disk samples about three seconds apart and emits C action counts and at most 33 consecutive window sizes with diagnostic file timestamps. It opens no prediction shards or diagnostic contents [C10][C11][C17][C20][C23][C30][C31].

Use actions divided by producer elapsed seconds for cumulative throughput including startup. For recent throughput divide actions after the baseline by elapsed diagnostic nanoseconds times 1e-9 in the denominator. The timestamps precede ledger append and are proxies. Avoid zero durations, unstable counts and transition samples. PROC fields after the role are PID, state, parent, start ticks, user ticks, system ticks, delay ticks, wait channel, read and write bytes, and GPU MiB. Compare like PIDs and start ticks. DISK field 10 after the device is busy milliseconds. The collector records child begin and end times on the host clock. Preserve uncertainty or failure and do not automatically repeat [C11][C17][C20][C30][C31][N01].

```claims
C01 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C02 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C03 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C04 | sha | T5\cl_mainline_next_20261216\NEXT_KEYAN10_20261216.md | 0d4b4e8a6b60f4edae265effae0c823439cde2800847507a70ceeb2d07e52cb8
C05 | sha | T5\cl_mainline_next_after1311_20261216\CLAIMS_NEXT_KEYAN10_AFTER_CL1311_r2.txt | f4020fa32c2f8e0df1cd087a7e8ca9558fdd77f53cc5fe3809161210423a2d4e
C06 | sha | T5\cl_mainline_next_after1311_20261216\OBS_AFTER_CL1311.txt | c6a0398345abb41eceb379d008f004f726ce88163995a25746a50bc9b29fbfce
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\OWNER_139_CL1311.txt | 102b2e2d7b88b521983c347d86fdc05e9ffbadfca384f126f1b8b23b7448acae
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\CHAIN.sha256 | 8462138db24ff7d5bbaf32e2015e0361e9489e5815115dc8a62aed5a737381a0
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\release.py | 36e4129b1851de910696fc3f5cc4bc4197505158b69ea4bd615f6b0acb6bded9
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect.py | 9ed7e52ce4b2120505617156481933d0dc01bd54ddb90d4e8f52e01413a8c0ce
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07cl1312a01.command | 6c24ef8ca9941ea559f6ced5de5353fd8e914dc2084d92b7904925e6d47d8562
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07cl1312a01.status | c57a2fb8f32b652f847ff29be0792648474dbfa7bd2fdb9953cdaf1fdb429a7f
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07cl1312a01.out | d60172797b95b1e43574474e94c74dd88c74cdafa3d483d3aafb5a7b4a5477ff
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07a06.status | 8f21271b596ca11f580dbfad029e8b6c8107af0241d5c3cf7db85cf479ac440b
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07a06.out | aa93294f02f3fc8905a95e11a6e1d90d76b457518990183fd69e1d5bff0dafca
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\control.py | 756da731da80f99d1e48e3ae1d21129e7f9fc70e8dffda58b23ba3901f747390
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\site139.py | 63511c25f031363ba6bb3619e8465b4b9a2688982680198697808e316c052afd
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\placement.py | fea32006bf0e96873a9c4aa3c9f712a0d0a30a1af69923a9f9048a3360bd6412
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\pair139.py | ca2f9dabad30ae15b24dbcf6fe9e8a77ae77ad8f058cde0fd952d0afc144e847
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\env.sha256 | a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\release07.json | c4d1a287b35d8c214740d58c41b18ba36e378f52445bb661b9a52c8fbb6b416d
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\link.py | 579f82766a16ebddac37068bdb388d6f5aabd70e221eb1e3487d2904502066a8
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\resources.sh | 6ac13c080e0435404751e937cd71341ea5707c9ffae073fabfe1e2b8e2740019
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\site01_139.json | 5efd2cebd81f91c9bad95eb25f4818f2c4f809cd356f478b13952008b5413e52
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\site01_139.out | 36916294d736a6a055f20b728371d80d46d0e3d89eca5a0bb85d0474840e4211
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\cold.sh | c7ca7989d00bb3d244ddffd6c273759b843edcc25f94c42e5c18596f7b886d14
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\cold01_139.json | ef93730e4b9c2c294bd77f17c7324827872f54fb9662bc2d7720c82a40a60433
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\cold01_139.out | c9d60964265ab67c77dcaa2610e8964b689451b00508d97091b9474380f7f668
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\observeC.py | b95d68cb14b2ad0926541cf826348d5fb28e278ca8b653e5db725dd4e02f3aa8
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\Csample.sh | b3ce6074894fdb304121fa706e9274375b1e3826cdf35869fcf5241b3c61faab
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md | c6534ac77addcb2eb9bb3f6015b785e958a92eeca68b60f7f018928e602bd6be
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_01_stdout.txt | d351b491272ff2b21f85f82282a2894c69ecb3256ffee5b766bb473d2d03e22a
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_03_stdout.txt | b0fa45ffb6576acf680f85661fd13aa3fd5907fb2706d59a0f593e4679552b9d
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\REPORT_CL1037_MTR_WOMD_STATUS_20261213_r2.md | 1f4d65b1a9b11beaf09550fe8011ecc98db0be0e26776b47de338fc8b4fee648
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\reconcile.py | fb0f90c3edb74d59e8bc5d5ec324346d4dcc4d4dd093b8b3cd6700f28508aeb1
N01 | nocode | Scope, operator responsibility and unresolved conditions
```
