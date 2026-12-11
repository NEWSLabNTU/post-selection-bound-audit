# CL992-S3 phase A delivery (Wayformer WOMD training cache); phase B held

Tier 2 - if this is wrong we lose up to about two days of 142 CPU and disk time in phase B, or slow the 08 certificate and MTR nuPlan on 142 under an unmeasured throttle; recovered by: phase A wrote nothing on any server, every phase B step writes into new directories, and phase B can start from this delivery once the reviewer's acceptance adds the read paths and rulings of section 3.
Action: read-only [C01][C02]

Written 2026-12-06 17:12, executor session 「Wayformer WOMD 建缓存执行」, for dispatch CL992-S3 [C03] and supplement 01 [C04]; skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C05]. This session took the dispatch under the clause of dispatch line 7 that lets it go to another executor session reaching 142 and 241 through the two wrappers [C06].

- Inputs: the files of dispatch section 2 and the step-1 server readings. Write targets: `T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\` and the two wrapper log folders; nothing on 142 or 241. Downstream use: the reviewer gates this delivery; phase B waits for the reviewer's written acceptance [C07]. Possible spend: none beyond what phase A used (read-only SSH calls, PC CPU).

Result. Step 0 passed. Step 1 is complete except the throttle baselines. Six stop items stand (S1 to S6, sections 1 and 3); S1 alone stops phase B under the dispatch and supplement 01 [C08][C09][C99]. `GO_PHASE_B.md` is not written and no phase B command was sent [C07].

## 1 Statements (the premise table points at these numbers)

1. Step 0 passed: 21 rows of dispatch section 2 checked with 0 failures, and the dispatch, supplement 01 and S2 digests equal the values forwarded to this session [C11][C12][C03][C04][C10]. The CLAIMS receipts beside the dispatch and supplement 01 end in `RESULT: PASS` and record the received digests [C13][C14]. The first dispatch receipt (`CLAIMS_..._BUILD.txt`, a REFUSE of an earlier draft) was not used; its `_2` successor is the usable one [C13].
2. Step-0 contradictions: one is backed by raw output, S2 (statement 10). The other reasons of the dispatch and of r3 sections 1.4 and 2.2 met no file or observed state against them; statements 16 to 18 are differences in reference numbers, not contradictions of a reason [C56][C82].
3. The new directories do not exist: 142 `/tmp3/thsxw_wf/womd_v1` at #2164 and 241 `/mnt/evo/thsxw/womd_train/cl992_s3` at #6112 [C15][C16].
4. The 142 baseline config `formal-s20261008-v1.json` has digest prefix c6c8e65a, as the dispatch records, and its `unitraj_root` is `/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch` (#2164) [C17][C18][C19].
5. The 142 bound tree and the tree CL211 used on 241 have equal digests for `base_dataset.py` and `common_utils.py`, so the two exception locations and the counting lines are those of the registration [C20][C21]. The 142 config's bound-source digests equal the observed files [C23]. The trees differ in model files (AutoBot files on 241, Wayformer files on 142) and in the imported module `torch/optim/adamw.py`, which the Wayformer config imports and the AutoBot one does not [C22]. Every shared file on the writer's path is equal (`records\TREE_DIFF.txt`) [C20][C21].
6. The AutoBot identity list on 241 has the digest of addendum 02 line 10, and the raw hash list has the digest of registration line 30 (#6112) [C24][C25][C26][C27].
7. Resource readings, each with its observation time:
   - 142 `/tmp3` available 2,643,444,928,512 B at 16:20:53 (#2164) and 2,643,261,190,144 B at 16:24:44 (#2166) [C28][C29][C30][C31].
   - 142 `/home` available 73,702,649,856 B, 100% used (#2164) [C33]. 142 memory available 490,211,815,424 B at 16:24:44 (#2166) [C32].
   - 241 `/mnt/evo` available 54,508,478,464 B at 16:20:58 (#6112) and the same at 16:34:02 (#6116) [C34][C35][C36][C37]. 241 memory available 106,195,447,808 B (#6115) [C40].
   - On 142 at 16:20:53 the 08 certificate ran eight `run_full_ledger02_r7.py` worker processes near one core each, about 1.47 GB RSS each, and MTR nuPlan ran its training process at 79% of a core with 3.27 GB RSS plus eight data workers (#2164) [C38][C39]. Neither job was touched; GPU readings were `nvidia-smi` queries.
8. Lines, reserve and process count are those of `records\LINES_RESERVE.txt`, summarised in section 2 [C41][C42][C43][C44][C45][C46][C47][C48][C49].
9. **S1, throttle baselines.** The MTR nuPlan step times and the certificate throughput are written under `/tmp3/thsxw_mtr_formal/...` and `/tmp3/thsxw_wf/cl788/...`, the paths of the two jobs' processes at #2164 [C38][C39]. Neither path is in the 142 read list of the access block [C52][C53]. The one MTR pace on the PC is the reviewer's estimate from the first epoch on 2026-12-03, not a window before phase B [C54]. With no valid baseline the dispatch says to stop and report, and supplement 01 lists this as a stop item [C08][C09][C99].
10. **S2, the per-file manifest.** CL211's per-file manifest of `converted_v2` was not found on 241 [C58][C59]. Dispatch step 2 and r3 section 1.4 item 3 check `converted_v2` against CL211's per-file manifest [C55][C56]. The CL211 report says the per-file lists stay in 241 `cl211_logs` [C57]. The name search there and in `converted_v2` found identity manifests, archive and cleanup inventories and 100 `conversion_stats.json` files, and no per-file digest list of `converted_v2` (#6113) [C58][C59]. The 35,777-line `archive_source_sha256.txt` lists the stage-1 archive, whose source is `/mnt/evo/thsxw/womd_probe/stage1`, with no line naming `converted_v2` (#6115) [C60][C61]. The 100 lines naming `converted_v2` in CL211's `final_validation.json` are resolved `cache_path` strings, not file digests [C62]. This contradicts the step as written; it is backed by raw output.
11. **S3, formal training entry outside the access block.** The 142 daemon's code root is `/home/thsxw/wf_train` and the run-config writer's entry directory is `/home/thsxw/wf_train/entry` (#2166) [C63][C64]. The 142 read list holds `/tmp3/thsxw_wf/formal_v3_2` and `/home/thsxw/cl464` [C52][C53]. The entry digests, the configuration resolution through the entry (the P5 producer) and the formal-entry read (P10) cannot be done.
12. **S4, writer modules absent from the readable paths.** CL211's writer wrapper loads its writer from `/home/thsxw/cl133/code/run_full_autobot_h5.py`, a 241 path outside the 241 read list [C65]. CL447's native path imports the unchanged writer `run_dynamic_autobot_sample.py` [C66]. A name search on 142 inside the two read paths returned nothing (#2165, the search header directly followed by the next header) [C67][C68], and `records\ABSENT_LISTINGS.txt` shows neither file in the readable PC folders [C100]. The P6 and P7 producers cannot reproduce the registered write flow without them.
13. **S5, P3 byte identity cannot hold for two per-shard files.** The conversion writes the absolute output path into each `raw_identity.jsonl` row and writes `elapsed_seconds` into `conversion_stats.json` [C69][C70]. A reconversion into `cl992_s3/reconvert/00008` therefore differs from `converted_v2/00008` in those two files whatever the scene pickles do, against the dispatch's "byte-identical" [C72]. CL211's own re-pilot compared the 472 scene pickles byte for byte [C71]. `s3checks.py p3` prints the strict per-file comparison and gives its verdict by the rule in section 3 [C101].
14. **S6, P5 against CL211's resolved config cannot pass as worded.** Dispatch section 3 item 3 allows the four CL447 fields plus paths and run names to differ from the resolved config CL211 used [C73][C102]. That resolved config carries the AutoBot method block (for example `hidden_size` 128, `learning_rate` 0.00075, #6112), and the bound `wayformer.yaml` has `hidden_size` 256 and `learning_rate` 0.0001 (#2165) [C74][C75][C76][C77]. The four fields themselves differ as CL447 lists (for example `max_num_roads` 256 against 384) [C103][C104].
15. The acceptance plan's digest was recorded at 16:49:49, before the first run of any plan check [C94][C95]. The rehearsal ran 49 cases on PC stand-ins and every case met its written outcome: each must-pass case exited 0 and each single-field violation exited 3 [C96][C97].
16. Information: the registration's 00008 reference is 4/472 skipped (3 TypeError, 1 IndexError), while CL211's registered 00008 run skipped one scene, an IndexError [C82][C83][C84]. Phase B reports the Wayformer count as observed.
17. Information: in the bound tree `wayformer.py` returns a OneCycleLR with `steps_per_epoch=1, epochs=150`, and `train.py` takes `max_epochs` from the method config, 150 in `wayformer.yaml` (#2166, #2165) [C78][C79][C80]. The scheduler is returned without an interval, which in Lightning means one step per epoch (the library default, not checked in the 142 venv), so its 150 total steps would span the 150 epochs and do not encode a nuPlan step count [C78]. Whether the formal entry (its file list includes `entry_lr_adapter.py`) changes this is unknown because the entry is unreadable (S3) [C105]. r3 stops training on a value hard-coded from nuPlan; the reviewer decides that before training [C81].
18. Information: the sum of CL211's per-shard `output_bytes` is 33,920,772,455 B against 33,920,809,078 B in the CL211 report, a difference of 36,623 B; that the difference is the `conversion_stats.json` files is plausible and not verified [C85][C86].
19. Information: 142 `/home` had 73,702,649,856 B available (written by others) [C33]. This task writes nothing there; every interpreter runs with `-B` and `PYTHONDONTWRITEBYTECODE=1` (plan row X1) [C87][C106].
20. Information: the 241 reconversion environment has h5py 3.14.0 and numpy 1.23.5; the AutoBot `file_list.pkl` refers to `numpy._core`, a numpy 2 module, and does not unpickle there (#6115) [C88][C89]. The AutoBot identity keys for P8 are therefore read from `0.h5` with h5py, which works (#6116: 4,722 groups in 00008, with `scenario_id` and `center_objects_id`) [C90]. The first #6115 read failed on this and was rerun once under a new script `s1_241_d.sh` with the reason in its header (discipline E, own harness) [C107].
21. Scripts: the five copies of CL211 and CL465 scripts move every write path under the new directories, as dispatch section 4 asks, and `records\DIFFS_COPIES.txt` holds each `diff -u` with both digests [C91][C92]. `s3_convert_00008.py` keeps `convert_shard` unchanged; it changes the guard import (a copy with a read-deny list for 241 `womd_eval`), the paths import, and replaces CL211's `raw_verification.json` gate with this run's P1 receipt [C92].
22. The destructive-command scan covers the session record from the `research-core` marker to 2026-12-06T08:57:26Z, 230 tool calls (`records\SCAN_SESSION_02.txt`; the first scan `SCAN_SESSION_01.txt` is kept) [C98][C108]. Flags are this session's own file writes, output redirections into its records and `2>/dev/null`; no `rm`, no `mv` outside the stand-in relay folder `rehearsal/p4/dst`, and no server write [C108].

## 2 Lines, reserve and writer processes (basis in `records\LINES_RESERVE.txt`)

| Item | Value | Basis |
|---|---|---|
| 142 `/tmp3` peak | 898,864,140,281 B base; 1,524,786,307,337 B upper, used for the check [C51][C41] | converted copy + raw cache (r3 line 103) + two independent 00008 roots + lzf + 5 GB logs; upper takes lzf as large as the raw cache |
| 142 `/tmp3` pause line | 510,000,000,000 B [C42] | 7 days of the decrease by other users observed between 11:02 and 16:24 (833,381 B/s, 72.0 GB/day) [C50] |
| 142 `/tmp3` check at step 1 | True, margin 608,474,882,807 B [C43] | 2,643,261,190,144 B available (#2166) [C30] |
| 142 memory reserve | 90,000,000,000 B [C44] | 2 x memory not available at #2166, rounded up to 10 GB; check True [C45] |
| 241 `/mnt/evo` peak and line | 1e9 B peak, 10,000,000,000 B line [C46] | one shard reconverted (00008 output 331,898,453 B) + lists + logs; check True at 54,508,478,464 B available [C47] |
| PC relay disk | not used | streamed relay after CL465 `xfer_batch.sh`, ledgers and receipts under `s3_exec\` [C113] |
| writer processes | 4 at the start of step 6 [C48] | then `n = min(4, floor((MemAvailable - reserve) / (2 x max VmHWM)))` from the two step-5 processes' VmHWM [C49] |

Two lines of `LINES_RESERVE.txt` print "10%%" for 10% (a format slip of `lines_reserve.py`); the values are unaffected and the file is not rerun.

Supplement 01 condition 2 needs a `df`/`free` reading taken after this delivery; none is taken, because a stop item stands [C07].

## 3 Rulings asked (S1 to S6)

- **S1.** Add read access on 142 to the two progress records the throttle needs: the MTR nuPlan step log of run `cl829-mtr-nuplan-s20261006` and the 08 certificate's progress output under `/tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01` [C39][C38]. I do not know the file names; the acceptance record should name them. Window: the latest complete hour before phase B step 3, the first step that loads 142. Alternative: the owning sessions give the two baselines with their window.
- **S2.** My recommendation: accept the substitute `p2agg` (per shard: raw-identity digest, scene names, counts and byte sums against CL211 `final_aggregate.json`), and let phase B step 2 write a per-file manifest of `converted_v2` that P4 then uses [C101]. Its blind spot is a same-size byte change in the 99 shards not reconverted, and the rehearsal case P2agg-info-blindspot shows it [C109]. Alternative: reconvert all 100 shards and compare per file (about 65 min of 241 CPU at the 00008 pace of 39 s per shard [C110]); with 54.5 GB free on 241 `/mnt/evo` this needs either writes that are later removed (no deletion is authorised) or a changed conversion that does not write, so it needs a new script and a plan revision [C34].
- **S3.** Add read access on 142 to `/home/thsxw/wf_train/entry` [C64]. Then phase B can take the entry digests, resolve the WOMD config through the entry as CL211 did through the AutoBot entry, and run the P10 read.
- **S4.** My recommendation: add read access on 241 to `/home/thsxw/cl133/code` (CL211's writer source) and name where CL447's `run_dynamic_autobot_sample.py` lives on 142, so the registered writer runs unchanged with CL447's four-field configuration on 142 (code copied into `womd_v1/code`, digests checked) [C65][C66]. What these modules import beyond what CL211 and CL447 show is not read yet. Alternative: a new native wrapper on 142 (temporary pickle, `process_data_chunk`, native h5py, a df pause in place of the quota object), which changes the write flow and needs a plan revision for P6 and P7.
- **S5.** Accept the P3 rule as implemented: scene pickles, `sd_*.pkl`, `dataset_summary.pkl`, `dataset_mapping.pkl` and `conversion_failures.jsonl` byte-identical; `raw_identity.jsonl` identical after unifying the output-root prefix; `conversion_stats.json` equal except `elapsed_seconds`, `raw_identity_sha256` and `output_bytes`, with the `output_bytes` delta equal to the prefix-length difference times the converted rows [C101][C69][C70].
- **S6.** Accept the P5 comparison against CL211's resolved config on the preprocessing keys the bound dataset code reads, with the full literal key diff printed beside it [C101][C73].

## 4 Acceptance plan, scripts and rehearsal

The plan `ACCEPTANCE_PLAN_S3.md` has rows P1 to P13 and three unlisted rows X1 to X3 (bound tree unchanged and nothing on 142 `/home`; relayed input pinned read-only; resume integrity) [C111]. The producers of P5, P6, P7 and P10 are not written because their inputs are those of S3 and S4; they come after the ruling, under new file names, rehearsed, with a plan revision whose digest is recorded before their first run [C111]. Rehearsal summary: `records\REHEARSAL_S3.txt`, case outputs in `records\rehearsal_out\` [C96][C97]. Script digests are in the claims block (C112 to C130); the step-1 scripts' digests were recorded before each run in `records\PRE_RUN_SHA_*.txt` [C131].

Engineering repairs made before first runs, each before its digest was recorded: the `tree_diff.py` marker, a backslash in a grep pattern of `s1_241_c.sh`, two filler lines of a rehearsal stand-in, the `output_bytes` rule of `s3checks.py p3` (a stand-in had hidden the difference) and `.get` in the P8 identity function [C131][C101][C119][C125][C109]. The current digests of these files equal their pre-run records [C131][C139].

## 5 Premises, absent files and scope

- Premise table: `records\PREMISES_S3_PHASE_A.tsv`, 237 rows from the base list of `SCAN_SESSION_02.txt`, each marked premise, context or tooling, premise rows with the statement numbers above (121 premise, 24 context, 92 tooling) [C132][C133]. It was produced by `scripts\mark_premises.py`, whose ordered rule table leaves no row unmarked [C134].
- The scan's ssh sub-list misses the three 142 wrapper calls, and the table adds them by hand: #2164 (lines 1 to 760, from 16:20:53), #2165 (1 to 618, from 16:23:06), #2166 (1 to 123, from 16:24:44) [C29][C147][C31]. The 241 calls are #6112 (from 16:20:58), #6113 (16:23:10), #6115 (16:33:27) and #6116 (from 16:34:02) [C35][C148][C149][C37].
- Expected but absent [C58][C60][C67][C100][C135]: CL211's per-file manifest of `converted_v2` (#6113 name search, #6115); the Wayformer formal entry inside the 142 read paths (#2165); the writer modules of S4 on 142 and on the PC (#2165, and `records\ABSENT_LISTINGS.txt`, an `ls` of the three PC code folders and a name-only `find`, which printed nothing).
- Not covered by the scan and handled here: wrapper output ranges (cited above); the commands inside the step-1 scripts (in the scripts themselves, digests in the claims); the calls after 08:57:26Z (the two read-only listings into `ABSENT_LISTINGS.txt`, writing this report, its digest and the gate). One call at 16:56 ran a stray `python -I -B -c "print(1)"`, which printed the digit and opened nothing [C108].
- Outside the access block, used because the dispatch and the discipline require them: the reviewer tools v6 in `T5\cl958_reviewer_tools_v6\r3` and the scan script in `T5\cl637_reviewer_tools_v4` [C136][C137]. Session memory notes were read as context.
- 142 MIG and GPU1 processes and every other user's process were left untouched; no `sudo`, no process signal [C108].

SUPERSEDED-OK ssh_log.py the newer sibling ssh_log_cl447_s15.py is a retired CL447 step-15 variant with a prefix allow-list; the dispatch binds ssh_log.py and this session sent with it [C02].

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C04 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775
C05 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C06 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 7 | contains "The owner may give it to another executor session that can reach 142 and 241 through the two wrappers in section 8"
C07 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 51 | contains "Phase A ends as the dispatch says: deliver and stop. Phase B waits for the reviewer's written acceptance"
C08 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 86 | contains "With no valid baseline, stop and report"
C09 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 37 | contains "a throttle baseline that cannot be established, which the dispatch already treats as a stop"
C10 | sha | T5\cl992_wayformer_womd_training_package\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 2479fc899a7a381f9a5c05dc2d7612571c7afbccce33b7c6b6b3c9c5c8fe644f
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\STEP0_DIGESTS.txt | 36 | contains "SUMMARY sec2_rows_checked=21 fails=0"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\STEP0_DIGESTS.txt | 37 | contains "RESULT: PASS"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\STEP0_DIGESTS.txt | 5 | contains "received_sha=c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751 -> USABLE"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\STEP0_DIGESTS.txt | 7 | contains "received_sha=61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775 -> USABLE"
C15 | line | T5\cl471_wayformer_training\remote\ssh142_log\2164_10.2.15.142\stdout.txt | 170 | contains "cannot access '/tmp3/thsxw_wf/womd_v1': No such file or directory"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6112_10.4.42.241\stdout.txt | 94 | contains "cannot access '/mnt/evo/thsxw/womd_train/cl992_s3': No such file or directory"
C17 | line | T5\cl471_wayformer_training\remote\ssh142_log\2164_10.2.15.142\stdout.txt | 197 | contains "c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b  /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json"
C18 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 45 | contains "prefix `c6c8e65a`"
C19 | line | T5\cl471_wayformer_training\remote\ssh142_log\2164_10.2.15.142\stdout.txt | 715 | contains "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\TREE_DIFF.txt | 11 | contains "c190bd89   c190bd89   equal"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\TREE_DIFF.txt | 12 | contains "f26f3866   f26f3866   equal"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\TREE_DIFF.txt | 44 | contains "torch/optim/adamw.py"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\TREE_DIFF.txt | 3 | contains "B config vs B observed: all equal"
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6112_10.4.42.241\stdout.txt | 159 | contains "9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c"
C25 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 10 | contains "9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6112_10.4.42.241\stdout.txt | 701 | contains "a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c"
C27 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 30 | contains "a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c"
C28 | line | T5\cl471_wayformer_training\remote\ssh142_log\2164_10.2.15.142\stdout.txt | 59 | contains "2643444928512  56% /tmp3"
C29 | line | T5\cl471_wayformer_training\remote\ssh142_log\2164_10.2.15.142\stdout.txt | 46 | contains "2026-12-06T16:20:53+08:00"
C30 | line | T5\cl471_wayformer_training\remote\ssh142_log\2166_10.2.15.142\stdout.txt | 121 | contains "2643261190144  56% /tmp3"
C31 | line | T5\cl471_wayformer_training\remote\ssh142_log\2166_10.2.15.142\stdout.txt | 5 | contains "2026-12-06T16:24:44+08:00"
C32 | line | T5\cl471_wayformer_training\remote\ssh142_log\2166_10.2.15.142\stdout.txt | 117 | contains "490211815424"
C33 | line | T5\cl471_wayformer_training\remote\ssh142_log\2164_10.2.15.142\stdout.txt | 60 | contains "73702649856 100% /home"
C34 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6112_10.4.42.241\stdout.txt | 43 | contains "54508478464  98% /mnt/evo"
C35 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6112_10.4.42.241\stdout.txt | 30 | contains "2026-12-06T16:20:58+08:00"
C36 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6116_10.4.42.241\stdout.txt | 14 | contains "54508478464  98% /mnt/evo"
C37 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6116_10.4.42.241\stdout.txt | 4 | contains "2026-12-06T16:34:02+08:00"
C38 | line | T5\cl471_wayformer_training\remote\ssh142_log\2164_10.2.15.142\stdout.txt | 93 | contains "run_full_ledger02_r7.py worker"
C39 | line | T5\cl471_wayformer_training\remote\ssh142_log\2164_10.2.15.142\stdout.txt | 102 | contains "/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry/train_entry.py"
C40 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6115_10.4.42.241\stdout.txt | 75 | contains "106195447808"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 14 | contains "1524786307337 B"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 15 | contains "510000000000 B"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 17 | contains "True (margin 608474882807 B)"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 19 | contains "-> 90000000000 B"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 21 | contains "available 490211815424 >= reserve 90000000000 : True"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 24 | contains "10000000000 B"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 27 | contains "available 54508478464 >= peak + line 11000000000 : True"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 32 | contains "WRITER PROCESSES at the start of step 6: 4."
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 36 | contains "n = min(4, floor((MemAvailable - reserve) / (2 x max VmHWM)))"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 9 | contains "833381 B/s = 72.0 GB/day"
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 12 | contains "898864140281 B"
C52 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 151 | contains "/tmp3/thsxw_wf/formal_v3_2"
C53 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 152 | contains "/home/thsxw/cl464"
C54 | line | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_MTR_142_01.txt | 1 | contains "first_progress 2026-12-03T02:01:50.371378+08:00"
C55 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 77 | contains "`converted_v2` against CL211's per-file manifest"
C56 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 74 | contains "使用前在 241 核三件事，任一不符即停"
C57 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 73 | contains "完整逐文件清单、校验与删除日志留在 241 的 cl211_logs"
C58 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6113_10.4.42.241\stdout.txt | 102 | contains "=== names matching manifest/sha256 under converted_v2 (depth 2)"
C59 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6113_10.4.42.241\stdout.txt | 103 | contains "converted_v2/00635/conversion_stats.json"
C60 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6115_10.4.42.241\stdout.txt | 6 | contains "35777 /mnt/evo/thsxw/womd_train/cl211_logs/archive_source_sha256.txt"
C61 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6115_10.4.42.241\stdout.txt | 25 | contains "/mnt/evo/thsxw/womd_probe/stage1"
C62 | line | T5\cl211_womd_train_repilot\final_validation.json | 34 | contains "/mnt/evo/thsxw/womd_train/converted_v2/training-00008/cache_v2"
C63 | line | T5\cl471_wayformer_training\remote\ssh142_log\2166_10.2.15.142\stdout.txt | 13 | contains "CODE = '/home/thsxw/wf_train'"
C64 | line | T5\cl471_wayformer_training\remote\ssh142_log\2166_10.2.15.142\stdout.txt | 22 | contains "ENTRY = kv.get('entry_dir', '/home/thsxw/wf_train/entry')"
C65 | line | T5\cl211_womd_train_repilot\full_code\write_native_pilot.py | 15 | contains "/home/thsxw/cl133/code/run_full_autobot_h5.py"
C66 | line | T5\cl447_wayformer_train_h5_build\code\wf_native.py | 2 | contains "run_dynamic_autobot_sample.py, 74afc0e0"
C67 | line | T5\cl471_wayformer_training\remote\ssh142_log\2165_10.2.15.142\stdout.txt | 241 | contains "=== find writer/entry modules by name (no venv)"
C68 | line | T5\cl471_wayformer_training\remote\ssh142_log\2165_10.2.15.142\stdout.txt | 242 | contains "=== bound UniTraj sources sha256"
C69 | line | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py | 82 | contains "identity['converted_file']=str(out/filename)"
C70 | line | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py | 94 | contains "result['elapsed_seconds']=time.monotonic()-started"
C71 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 22 | contains "场景 pickle 472/472 逐字节相同"
C72 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 98 | contains "byte-identical to `converted_v2/00008`"
C73 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 54 | contains "Against the resolved config CL211 used for `cache_v2`, the fields that may differ are the four CL447 changed for Wayformer"
C74 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6112_10.4.42.241\stdout.txt | 224 | contains ""hidden_size": 128"
C75 | line | T5\cl471_wayformer_training\remote\ssh142_log\2165_10.2.15.142\stdout.txt | 476 | contains "hidden_size: 256"
C76 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6112_10.4.42.241\stdout.txt | 234 | contains ""learning_rate": 0.00075"
C77 | line | T5\cl471_wayformer_training\remote\ssh142_log\2165_10.2.15.142\stdout.txt | 490 | contains "learning_rate: 0.0001"
C78 | line | T5\cl471_wayformer_training\remote\ssh142_log\2166_10.2.15.142\stdout.txt | 55 | contains "OneCycleLR(optimizer, max_lr=0.0002, steps_per_epoch=1, epochs=150,"
C79 | line | T5\cl471_wayformer_training\remote\ssh142_log\2166_10.2.15.142\stdout.txt | 95 | contains "max_epochs=cfg.method.max_epochs,"
C80 | line | T5\cl471_wayformer_training\remote\ssh142_log\2165_10.2.15.142\stdout.txt | 489 | contains "max_epochs: 150"
C81 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 194 | contains "若写死为 nuPlan 的数，开训前停报"
C82 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 41 | contains "单分片实测：4/472 跳过（TypeError 3、IndexError 1）"
C83 | line | T5\cl211_womd_train_repilot\final_aggregate.json | 10 | contains ""preprocess_skipped": 1"
C84 | line | T5\cl211_womd_train_repilot\final_aggregate.json | 23 | contains "IndexError: index 0 is out of bounds for axis 0 with size 0"
C85 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 1 | contains "= 33920772455"
C86 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 12 | contains "converted_v2 共 33,920,809,078 B"
C87 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 88 | contains "Write nothing on 142 `/home`"
C88 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6115_10.4.42.241\stderr.txt | 3 | contains "No module named 'numpy._core'"
C89 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6116_10.4.42.241\stdout.txt | 5 | contains "h5py 3.14.0 numpy 1.23.5"
C90 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6116_10.4.42.241\stdout.txt | 6 | contains "h5 groups 4722"
C91 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 90 | contains "with every write path moved under the new directories, and deliver each copy's diff against the original"
C92 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\DIFFS_COPIES.txt | 47b12bb871a949180623f509791d704d19e8a00537831382ec0af41232b2c3f2
C94 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\PLAN_DIGEST_RECORD.txt | 1 | contains "acceptance plan digest recorded 2026-12-06 16:49:49"
C95 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\PLAN_DIGEST_RECORD.txt | 2 | contains "dc0b6b17dad1ce815a1a7c7ad82d4aa18ec2e97de7a0ce7e46d615531c355ff4  ACCEPTANCE_PLAN_S3.md"
C96 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\REHEARSAL_S3.txt | 52 | contains "cases=49 satisfied=49 not_satisfied=0"
C97 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\REHEARSAL_S3.txt | 53 | contains "RESULT PASS"
C98 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\SCAN_SESSION_02.txt | 6 | contains "tool calls from the marker: 230"
C99 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 124 | contains "the throttle rule without a valid baseline"
C100 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\ABSENT_LISTINGS.txt | c6bd8c31329a6dd07e70d853bdd52ebdd2ee832025f1dfd2f14889733d44bbb3
C101 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s3checks.py | 52eec094d4dddbd1bafc1f2619c302ffe7e8e4da72491e4c078436477f05cb27
C102 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 200 | contains "`max_num_agents` 15→32（K）、`max_num_roads` 256→384（地图容量）"
C103 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6112_10.4.42.241\stdout.txt | 250 | contains ""max_num_roads": 256"
C104 | line | T5\cl471_wayformer_training\remote\ssh142_log\2165_10.2.15.142\stdout.txt | 502 | contains "max_num_roads: 384"
C105 | line | T5\cl471_wayformer_training\remote\ssh142_log\2166_10.2.15.142\stdout.txt | 24 | contains "'entry_lr_adapter.py'"
C106 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\ACCEPTANCE_PLAN_S3.md | 36 | contains "every interpreter with `-B` and `PYTHONDONTWRITEBYTECODE=1`"
C107 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s1_241_d.sh | 5cb9e01f6434f756164926bc885688f6a6319540fe569548fd928425b78f6b20
C108 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\SCAN_SESSION_02.txt | a9cf7083c28c79689e2d655a5895e890d2af884099b8e79b1500396bde044282
C109 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\rehearse_s3.py | dc8aa139fb61a07582bd124cc259e4192c79d3ef62d67afc9102728e8dda9b7f
C110 | line | T5\cl211_womd_train_repilot\final_aggregate.json | 17 | contains ""conversion_seconds": 38.922201938927174"
C111 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\ACCEPTANCE_PLAN_S3.md | dc0b6b17dad1ce815a1a7c7ad82d4aa18ec2e97de7a0ce7e46d615531c355ff4
C112 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s3_guard.py | fa09b4075cf940d81b38d89153665a3a63096161f1d589a204b9346d84d01dc9
C113 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s3_relay.sh | 9e0e27b11a8c71d2f8c1c2e429b7df3f59d623a4780fa79ffb5dd79a9e7192db
C114 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s3_convert_00008.py | baeb535b7203417db6a9a599c64b490b99cf1f0c929541e307a8e94c497209b6
C115 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s3_paths.py | edb2454c935264271f67985b893d871ad5a2a0fa127586c25e724bbaa32c1e53
C116 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s3_reconvert_00008.sh | 141e70c2172383762094a910a47dfa85d4d6bf675121de002a693b92fa6dfc2f
C117 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\step0_digests.py | df5dadec8216304bb62c9ada8ac0ef1a3e161de413d797b4a5cf9f4d84f6af20
C118 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\lines_reserve.py | cda80c732b236e6abcaf5562e8a2d4c38d17d322b86be3a9db2b2e203a24966c
C119 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\tree_diff.py | 0f9443f3cea970a69f3c7e9d7b5cd9673fd33630bf10658ee7a70c29a7460bae
C120 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s1_142_a.sh | ffd92a85a8df4b51bedaeec1206df362f01a56162204f76727276c62d69abc25
C121 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s1_142_b.sh | c89228b532ac85b5429bac216d6d662b246449aeb56d0d14abba1e3b8a38600f
C122 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s1_142_c.sh | bc66e72fbe7093dd627f7b7f0343c27afdbfa25efd7839efe7e39a2a410bfc61
C123 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s1_241_a.sh | b72fff41b3889f064b0b44393816016b22e722028a247f6abd46408f33a0559b
C124 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s1_241_b.sh | f1bc5164c3f286300296e1f11dffa4c53d8316b0a1e9a642e22e3485ccf8bfa2
C125 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s1_241_c.sh | bf38c7d376eeb9faa24d2bc67504de5a375423c16ef59f67011187b56bb8e141
C126 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 7dc1b1d43747ef55d2a8b42f55c556611201891af0c20626079fd0ab065f8b21
C127 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\TREE_DIFF.txt | bc965531beccba63e89b7dd7609478f96310cdf4a42191cbb100fe81957d6a71
C128 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\STEP0_DIGESTS.txt | 60ac131a409113e7c124e8ad56a91cd30076006cdc2edcd12e4b5bbad817b9ad
C129 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\REHEARSAL_S3.txt | b6a9880f82c7674f130e3d4260509583a6cc0148fa8ee3701fad3360c79dbd92
C130 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\PLAN_DIGEST_RECORD.txt | fff772adf63b0935b17c1b30669fb1338631694c20f513419aa35d4a2b1e4281
C131 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\PRE_RUN_SHA_checks.txt | cd048646a8681712061eb3fb2c4cda828f810be63304c8b03e3b4abb593a4fc6
C132 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\PREMISES_S3_PHASE_A.tsv | 73e4bf09c94fbd76c92c9a7d177d387a602efb2c313367accae62e6f7813bed9
C133 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\PREMISES_S3_PHASE_A.tsv | 1 | contains "statements"
C134 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\mark_premises.py | 47a8b0859fd1a7be57e7f358fee562ff098e7b5bb68960fae7e283f5b624268b
C135 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\ABSENT_LISTINGS.txt | 94 | contains "find_rc=0 matches_printed_above=none_if_empty"
C136 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C137 | sha | T5\cl637_reviewer_tools_v4\scan_session.py | 9b46d3408d719d824a60cd29ccaa2697c0f6b32c646394d31f97895c5f8aec03
C138 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\SCAN_SESSION_01.txt | b1c3718a44bcd178fb82bca2a651695b8c0e04e5d55e369c8b2b80650bfacc3a
C139 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\PRE_RUN_SHA_s1_241_d.txt | d2b8d240f1dd7310d68a3c823b158580280bff8c955f17c69f2abbb15ee67b8c
C140 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\s1_142_a.console.txt | 470feeaab33bb107c28866cf9a48e4301e0f1ab25497834ddc2fa3db85b32f42
C141 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\s1_142_b.console.txt | 056a9ff187170534ba2fa691f3d15e347d89d7bd99bc86473c89a2a3f1b3503f
C142 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\s1_142_c.console.txt | b3f882f43c7a88f92762386bc540bc575bf72736ed52d2808526e1bc56d5133c
C143 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\s1_241_a.console.txt | ab11ea3aa60a5b8a60ffa925c3b4eac808b56bfc46e86426eb6cb7907473f381
C144 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\s1_241_b.console.txt | e75a29b413682c4ed334283eb003e13c114609a4c065b4dfabaee36869328571
C145 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\s1_241_c.console.txt | 8cb9b933d9e7e7d360b41c68ab35415289a5d13b05997f7e3ab74b03aa86dc3c
C146 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\s1_241_d.console.txt | 42d85c78f60fae6dab5a766d9050653d7a3654824133b21a28ed9fd712ac480d
C147 | line | T5\cl471_wayformer_training\remote\ssh142_log\2165_10.2.15.142\stdout.txt | 5 | contains "2026-12-06T16:23:06+08:00"
C148 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6113_10.4.42.241\stdout.txt | 4 | contains "2026-12-06T16:23:10+08:00"
C149 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6115_10.4.42.241\stdout.txt | 4 | contains "2026-12-06T16:33:27+08:00"
```
