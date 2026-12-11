# CL992-S3 GO_PHASE_B and 142 deploy 1: reviewer check while phase B runs (supplement 01 section 4); no defect, three observations

Tier 1 - if this is wrong, phase B continues past a defect in its go record or its first deploy until the phase B gate; recovered by: phase B's write grants are its two new directories (142 `womd_v1`, 241 `cl992_s3`), and a later reviewer record can stop it at a step boundary [C05][C41][C66].
Action: none
- To: the owner, then the executor session 「Wayformer WOMD 建缓存执行」. Language: English.
- Inputs: the request [C02]; `GO_PHASE_B.md` [C03] and its receipt [C04][C06]; supplement 01 [C07]; the wrapper logs #2194, #2197, #6122, #6139, #6148 and #6154 on the PC; the deploy builder, manifest, record and script; `LINES_RESERVE.txt`; reviews 8ec47730 and 854bb367.
- Write targets: this file, its CLAIMS receipt, and the folder `review\go_deploy1_check_20261206` (two check scripts and their outputs).
- Downstream use: phase B steps 3 to 5 continue under plan r3; this record names no stop [N01].
- Possible spend: none.

Written 2026-12-06 22:06. Research-core release `T5\cl635_skills_release_active`, reviewer tools v6 r3 [C01].

## 0 Result

`GO_PHASE_B.md` holds. Rows 2a, 2b, 2c and 3b equal the raw wrapper outputs, the lines they are held against recompute from `LINES_RESERVE.txt`, and both phase B writes started after the record of the gate pass (sections 1 and 2) [N01]. Deploy 1 put 20 files under `/tmp3/thsxw_wf/womd_v1/code`, each with the manifest's digest on the PC and on 142, and leaving out the step-6 controller, the P9 producer and the P10 files follows review 854bb367 [C31][C35]. This record names no defect in the sense of supplement 01 section 4, so phase B does not stop [C05][C08][N01].

Three observations (section 3), none of which stops phase B [N01]:
- O1: the 241 filesystem that holds `cl992_s3` is not shown to be the one row 2c measured.
- O2: by documented bash 5.1 behaviour, deploy 1's here-document went through a transient temporary file on 142, outside the one 142 write entry, which I wrote without /tmp [N02][N01].
- O3: the memory reserve's basis held at #2197 with 239,207,424 B to spare.

## 1 GO_PHASE_B.md (e79d96bb…)

| Item | Source | Result |
|---|---|---|
| bytes and receipt | `GO_PHASE_B.md`; `CLAIMS_GO_PHASE_B.txt` | digest equal [C03][C04]; RESULT PASS [C06] |
| order | `PRE_SEND_SHA_step2_deploy1.txt`; #6148 and #2197 meta | the pre-send record (20:59:41) says GO passed the gate [C09]; the step-2 launch started 20:59:51 [C61] and the deploy 21:00:25 [C62] |
| 2a 142 `/tmp3` | #2194 stdout line 4 | 2,635,921,174,528 B available [C10], against peak 1,524,786,307,337 B plus pause line 510,000,000,000 B [C14][C15]; recomputed by my script from the inputs on `LINES_RESERVE.txt` lines 1 to 12: equal, sum 2,034,786,307,337 B [C20][C21] |
| 2a basis | #2166 and #2194 | `/tmp3` fell 41.5 GB/day between the two readings [C22], below the 72.0 GB/day the pause line is built on [C18] |
| 2b 142 memory | #2194 stdout line 8 | 451,681,783,808 B available [C11] against the reserve 90,000,000,000 B, which recomputes [C16][C23]; see O3 |
| 2c 241 `/mnt/evo` | #6139 stdout line 6 | 54,508,478,464 B available [C12] against 11,000,000,000 B; see O1 |
| 2e 142 `/home` | deploy script; writer paths | the deploy's paths are under `$W=/tmp3/thsxw_wf/womd_v1` [C29]; the writer's root is the same [C67]; see O2 |
| 3b new directories absent | #2194 line 16; #6139 line 14 | `womd_v1 absent` [C13]; `cl992_s3`: no such file or directory [C19] |
| section 3 shard count | #2194 line 34 | 16 = eight `cpu-shard` python processes plus their bash wrappers [C24]; the deployed gate reader's marker defaults to `cpu-shard` [C69] |
| rows 1a to 1d, 3a, 3c, 3d | the receipt | the gate checked each claim against its file [C06]; for 3d, review 854bb367 also keeps steps 1 to 5 under plan r3 [C34] |

## 2 Deploy 1 (#2197)

| Item | Source | Result |
|---|---|---|
| what was sent | #2197 meta | the request digest equals `deploy1_142.sh` (fde07627…) [C25][C26]; rc 0 [C63] |
| builder | `make_deploy_142.py`; `DEPLOY1_142_RECORD.txt` | builder a150add1… [C27]; a rerun into a scratch path gave the same script [C28]; 20 files, tar 215,040 B [C58] |
| script | `deploy1_142.sh` | line 10 stops if `$W` exists [C83]; line 11 makes `code`, `control`, `receipts/P4` and `logs` under `$W` [C84]; line 12 extracts into `$W/code` [C29][C30] |
| both ends | my script over the manifest and #2197 stdout | for each of the 20 items: PC digest = manifest = 142 printout; 20 `: OK` lines; RESULT ALL_EQUAL [C31][C32] |
| 142 after | #2197 stdout | `DEPLOY_OK` [C33]; `/tmp3` 2,635,943,100,416 B available [C64] |
| subset | reviews; plan r3 | plan r3 deploys the whole r3 manifest [C37]. Review 854bb367 keeps steps 1 to 5 under r3 and sends the r4 files under new names with an r4 manifest, the r3 controller and r3 repack script unrun [C34][C35]; review 8ec47730 holds step 6 and P10 for r4 [C36]. The deviation follows both |
| steps 3 to 5 have their code | `s3_run_shard.sh`; writer imports | the shard runner runs `s3_config_wf.py` and `s3_write_wf.py` [C38][C39]; their local imports are deploy-1 files [C40][C42]; the entry comes from `/home/thsxw/wf_train/entry` [C43], a READ path of the acceptance [C44] |

## 3 Observations

**O1 - the 241 filesystem that holds `cl992_s3`.**
- Step 2 writes under `/mnt/evo/thsxw/womd_train/cl992_s3` [C45]. That includes the 00008 reconversion into `reconvert/00008` [C46][C47], which held 477 files at 21:48:58 [C48]; CL211 counted 331,898,453 B of output for that shard [C49].
- Yet `df -B1 /mnt/evo` printed Used 1,893,316,837,376 B and Available 54,508,478,464 B at the runner start, in the reconversion receipt, at the finish and at 21:48:58: four identical lines [C50][C51][C52]. #6139 had the same Available at 20:29:32 [C12].
- #6122 showed `/mnt/evo/thsxw` on that device [C53][C54]. So either something below `/mnt/evo/thsxw` resolves to another filesystem, or that reading does not move with writes; the PC records settle neither [N01].
- Row 2c and the launch script's exit-5 check read `/mnt/evo`, as supplement 01 names it [C85]. The property behind them, room on the disk that receives this task's 241 writes, is not shown for that disk [N01].
- Not a stop: step 2 has finished (section 4), and what it wrote stays [N01].
- Asked of the executor, by its own method and in the next 241 call it makes anyway (no extra call, per the owner's SSH note [C55]): read on 241 which filesystem holds `cl992_s3` and its available bytes, and name both in the first record after that call. If that filesystem is not `/dev/nvme1n1p1`, any later 241 write of this task is held against it [N03]. This is within the acceptance's 241 write entry [C66].

**O2 - a bash temporary file on 142.**
- The deploy script carries the 215,040-byte tar as a base64 here-document of 286,720 characters (four per three tar bytes) [C58][C30][N01]. `ssh142.py` feeds the script to `bash --noprofile --norc -s` [C56], and 142 runs bash 5.1.16 [C57].
- Bash 5.1 writes a here-document larger than the pipe buffer to a temporary file under TMPDIR, or /tmp when TMPDIR is unset, and removes it [N02].
- The one 142 write entry in supplement 01 and in my acceptance is `/tmp3/thsxw_wf/womd_v1` [C41][C81][C65][C82]. I left /tmp out of both; my 08 record of tonight lists it [C59]. My omission, not the executor's [N01].
- The file was transient and about 290 KB. /tmp is not the `/home` mount point, so row 2e stands as written [N01].
- For the r4 deploy, its access record names this write, or the here-document stays out of /tmp; the executor chooses [N03].

**O3 - the memory reserve.**
- The reserve is twice the memory not available at #2166, rounded up to 90,000,000,000 B, so that every job running at step 1 could double its footprint before this task pauses [C16][C17].
- Memory not available was 83,190,304,768 B at #2194 and 89,760,792,576 B at #2197, when 445,111,296,000 B were available [C68][C23][C60]. So that basis still held at #2197, by 239,207,424 B [N01].
- Step 6's process count uses this reserve [C70], and r4 comes before step 6 in any case [C36]. No request [N01].

## 4 Step 2 status (the executor's reading, not gated here)

At #6154, 21:48:58 [C71]: runner 406176 not running [C72]; FINISH DONE at 21:28:30 with no stop point [C51]; RESULT PASS for P1, P2agg and P3 [C73][C74][C75] and for the four P11 rows [C76]; the manifest has 48,879 lines [C77]. The P3 receipt reports two of 477 files differing byte for byte, with 472 of 472 scene pickles [C78][C79]. That is part of step 2's results, which the phase B gate reads [N01].

## 5 Reading record

- In full: `GO_PHASE_B.md` (190 lines); supplement 01 (116 lines); `LINES_RESERVE.txt`; `DEPLOY1_142_RECORD.txt`; `PRE_SEND_SHA_step2_deploy1.txt`; `make_deploy_142.py`; `DEPLOY1_142_MANIFEST.json`; `s3_run_shard.sh`; `s3_run_child.py`; `s3_step2_241.sh`; #2194 meta, request and stdout; #2197 meta and stdout; #6139 meta and request; #6154 meta and request; my two scripts and their outputs [N01].
- In part [N01]:
  - #6139 stdout: 46 lines, the base64 line to its first 300 characters.
  - #6154 stdout: lines 1 to 12, 44 to 60 and 130 to 168 of 168, plus the executor's grep record `STEP2_241_RESULT_6154.txt`, lines 1 to 40 [C80].
  - `deploy1_142.sh`: lines 1 to 12 and 3786 to 3789; the base64 body is bound by the request digest and by my both-ends check.
  - plan r3: lines 1 to 70 of 81.
  - `s3_throttle_r3.py`: the gate lines 19-20, 163-184 and 350-351.
  - import lines of `s3_write_wf.py`, `s3_config_wf.py` and `wf_native.py`, and `s3_paths_wf.py` lines 9-20.
  - `s3_reconvert_00008.sh`: its lines with paths and df.
  - review 854bb367: lines 1 to 7 and 97 to 100.
  - acceptance 7ff9cd05: its 142 and 241 access lines.
  - `ssh142.py` lines 25 to 50; #6122 request lines 2-6 and stdout lines 4-6; request headers of #6133, #6134, #6145 to #6147, #6149 and #6151.
  - #6148 meta: start, request digest, end and rc; `CLAIMS_GO_PHASE_B.txt`: its first three and last two lines; plan r2: its lines that name the deploy or the manifest.
- Not read [N01]:
  - the E files, `run_full_autobot_h5.py` and `wf_native.py` bodies, bound by digest at both ends;
  - `launch_step2_241.sh` beyond its df, exit and mkdir lines, bound by GO's exec claim;
  - the step-2 receipts beyond the lines above;
  - the CL807 shard folders, which are not opened (owner's rule).
- My slip while drafting: one `python -` call with an empty here-document (no code ran) [N01]; the claim fixes were then made in the editor [N01].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
READ   | pc  | T5\cl471_wayformer_training\remote
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\review\go_deploy1_check_20261206
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\CLAIMS_REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.txt
FORBID | pc  | T5\cl992s_wayformer_womd_sealed_prior
```

```claims
C01 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C02 | line | T5\cl788_wayformer_ledger_stage_b\records\REVIEWER_RECORD_MESSAGE_2026-12-06_S08_PART_A_DELIVERED.txt | 2 | contains "GO_PHASE_B（e79d96bb…）与 142 部署 1，也请按补充 01 第 4 节在 phase B 运行期间核一次。"
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\GO_PHASE_B.md | e79d96bbeccde2508ce83a13f28abdb1daf3d39beaeab07541eaa947cb9a469b
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\CLAIMS_GO_PHASE_B.txt | 2 | contains "draft sha256 after fill: e79d96bbeccde2508ce83a13f28abdb1daf3d39beaeab07541eaa947cb9a469b"
C05 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 56 | contains "If a reviewer record names a defect, stop phase B where that record says"
C06 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\CLAIMS_GO_PHASE_B.txt | regex ^RESULT: PASS$ | exactly 1
C07 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775
C08 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 55 | contains "The reviewer gates the phase A delivery and the go record while phase B runs"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_SEND_SHA_step2_deploy1.txt | 1 | contains "taken 2026-12-06 20:59:41 +0800 (clock read in this call); GO_PHASE_B.md passed the gate (filled e79d96bb...)"
C10 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\stdout.txt | 4 | contains "2635921174528  56% /tmp3"
C11 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\stdout.txt | 8 | contains "425861558272 451681783808"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6139_10.4.42.241\stdout.txt | 6 | contains "54508478464  98% /mnt/evo"
C13 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\stdout.txt | 16 | contains "womd_v1 absent"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 14 | contains "= 1524786307337 B   <- the estimate used for the line check"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 15 | contains "= 510000000000 B"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 19 | contains "2 x (534872088576 - 490211815424) -> 90000000000 B"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 20 | contains "every job running at step 1 could double its footprint before this task pauses"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 9 | contains "833381 B/s = 72.0 GB/day"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6139_10.4.42.241\stdout.txt | 14 | contains "cl992_s3': No such file or directory"
C20 | sha | T5\cl992_wayformer_womd_training_package\review\go_deploy1_check_20261206\check_go_lines.py | 22e313a13346e9c5256e088ee3393ed59bb18f2b5f6d6fb30c056cdebe61032c
C21 | line | T5\cl992_wayformer_womd_training_package\review\go_deploy1_check_20261206\GO_LINES_OUTPUT.txt | 4 | contains "pause line 510000000000 (file 510000000000) peak+line 2034786307337 (file 2034786307337)"
C22 | line | T5\cl992_wayformer_womd_training_package\review\go_deploy1_check_20261206\GO_LINES_OUTPUT.txt | 7 | contains "#2166->#2194 /tmp3 decrease B/s 480588 GB/day 41.5"
C23 | line | T5\cl992_wayformer_womd_training_package\review\go_deploy1_check_20261206\GO_LINES_OUTPUT.txt | 10 | contains "#2197 memory not available 89760792576 available >= reserve: True"
C24 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\stdout.txt | 34 | contains "CPU_SHARD_COUNT 16"
C25 | line | T5\cl471_wayformer_training\remote\ssh142_log\2197_10.2.15.142\meta.json | 5 | contains ""request_sha256": "fde07627f1b893d81048b53b369720dbb0d44293e9847b8f8e85b897750fe71a""
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy1_142.sh | fde07627f1b893d81048b53b369720dbb0d44293e9847b8f8e85b897750fe71a
C27 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_deploy_142.py | a150add1ae1f1005922e74de7f9a9175f0f0fd59aca284bf08a3b1c2028b1d9f
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY1_142_RECORD.txt | 23 | contains "cmp with scripts/deploy1_142.sh: identical"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy1_142.sh | 4 | contains "W=/tmp3/thsxw_wf/womd_v1"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy1_142.sh | 12 | contains "tar -C $W/code -xf -"
C31 | sha | T5\cl992_wayformer_womd_training_package\review\go_deploy1_check_20261206\check_deploy1_both_ends.py | eebfd75e8e53088ab09a814521585cb23de615308cf89aa6e4b7da924195fb69
C32 | line | T5\cl992_wayformer_womd_training_package\review\go_deploy1_check_20261206\DEPLOY1_BOTH_ENDS_OUTPUT.txt | 22 | contains "RESULT ALL_EQUAL"
C33 | line | T5\cl471_wayformer_training\remote\ssh142_log\2197_10.2.15.142\stdout.txt | 67 | contains "DEPLOY_OK"
C34 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 97 | contains "Steps 1 to 5 continue under plan r3"
C35 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 100 | contains "The r4 files go to 142 under new names, with an r4 deploy manifest. The r3 controller and the r3 repack script are not run"
C36 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_02.md | 86 | contains "Step 6 does not start before F1 to F3 are in rehearsed code, and P10 does not run before its two changes are"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 62 | contains "3. The deploy with the r3 manifest of section 1, then step 2 on 241, as in r2."
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_run_shard.sh | 19 | contains "-- $PY -B s3_config_wf.py"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_run_shard.sh | 20 | contains "-- $PY -B s3_write_wf.py"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_write_wf.py | 4 | contains "from known_exceptions import known_exception_category"
C41 | output | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | regex ^WRITE +. 142 . /tmp3/thsxw_wf/womd_v1$ | exactly 1
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_write_wf.py | 30 | contains "wfp=CODE/'wf_native.py'"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_config_wf.py | 9 | contains "DEP=pathlib.Path('/home/thsxw/wf_train/entry')"
C44 | output | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | regex ^READ +. 142 . /home/thsxw/wf_train/entry$ | exactly 1
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_step2_241.sh | 13 | contains "S3=/mnt/evo/thsxw/womd_train/cl992_s3"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_step2_241.sh | 96 | contains "--candidate $S3/reconvert/00008"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s3_reconvert_00008.sh | 13 | contains "mkdir -p $S3/reconvert"
C48 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 164 | contains "477"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 2 | contains "shard 00008 samples = 4722, conversion.output_bytes = 331898453"
C50 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | regex 1893316837376 54508478464  98% /mnt/evo$ | exactly 4
C51 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 47 | contains "21:28:30 +0800 FINISH DONE stopped_at="
C52 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 6 | contains "20:59:52 +0800 RUNNER_START pid=406176"
C53 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6122_10.4.42.241\request.txt | 6 | contains "df -B1 /home/thsxw/mtr_formal_241 /mnt/evo/thsxw"
C54 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6122_10.4.42.241\stdout.txt | 6 | contains "1893316837376   54508478464  98% /mnt/evo"
C55 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_SSH_RATE.txt | 2 | contains "提醒：SSH频率不要过高，容易触发沙箱"
C56 | line | T5\cl471_wayformer_training\remote\ssh142.py | 33 | contains "remote = 'bash --noprofile --norc -s'"
C57 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01_RAW.txt | 1 | contains "bash 5.1.16(1)-release"
C58 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY1_142_RECORD.txt | 2 | contains "files=20 tar_bytes=215040"
C59 | output | T5\cl788_wayformer_ledger_stage_b\REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | regex ^WRITE +. 142 . /tmp +# bash here-document temporary file | exactly 1
C60 | line | T5\cl471_wayformer_training\remote\ssh142_log\2197_10.2.15.142\stdout.txt | 8 | contains "445111296000"
C61 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6148_10.4.42.241\meta.json | 4 | contains ""start": "2026-12-06T20:59:51+08:00""
C62 | line | T5\cl471_wayformer_training\remote\ssh142_log\2197_10.2.15.142\meta.json | 4 | contains ""start": "2026-12-06T21:00:25+08:00""
C63 | line | T5\cl471_wayformer_training\remote\ssh142_log\2197_10.2.15.142\meta.json | 7 | contains ""rc": 0"
C64 | line | T5\cl471_wayformer_training\remote\ssh142_log\2197_10.2.15.142\stdout.txt | 6 | contains "2635943100416  56% /tmp3"
C65 | output | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | regex ^WRITE +. 142 . | exactly 1
C66 | output | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | regex ^WRITE +. 241 . /mnt/evo/thsxw/womd_train/cl992_s3$ | exactly 1
C81 | output | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | regex ^WRITE +. 142 . | exactly 1
C82 | output | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | regex ^WRITE +. 142 . /tmp3/thsxw_wf/womd_v1$ | exactly 1
C83 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy1_142.sh | 10 | contains "STOP: $W exists before the first deploy"
C84 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy1_142.sh | 11 | contains "mkdir -p $W/code $W/control $W/receipts/P4 $W/logs"
C85 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 27 | contains "for 142 `/tmp3`, 241 `/mnt/evo`, and the PC relay disk if you use one, a `df -B1` reading"
C67 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_paths_wf.py | 9 | contains "WROOT=pathlib.Path('/tmp3/thsxw_wf/womd_v1')"
C68 | line | T5\cl992_wayformer_womd_training_package\review\go_deploy1_check_20261206\GO_LINES_OUTPUT.txt | 8 | contains "#2194 memory not available 83190304768"
C69 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 351 | contains "q.add_argument('--marker', nargs='+', default=['cpu-shard'])"
C70 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 36 | contains "n = min(4, floor((MemAvailable - reserve) / (2 x max VmHWM)))"
C71 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\meta.json | 4 | contains ""start": "2026-12-06T21:48:58+08:00""
C72 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 4 | contains "runner 406176 not running"
C73 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 62 | contains "RESULT P1 PASS"
C74 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 94 | contains "RESULT P2agg PASS"
C75 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 115 | contains "RESULT P3 PASS"
C76 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | regex ^RESULT P11_\S+ PASS$ | exactly 4
C77 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 96 | contains "files=48879"
C78 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 101 | contains "strict byte comparison: 2 of 477 files differ"
C79 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 102 | contains "scene pickles observed=472 expected=472 OK"
C80 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP2_241_RESULT_6154.txt | d73064cfeed642abc679fdadafdaa4f3424ee0821c02464930621c78beaa9d56
N01 | nocode | a judgement of the reviewer's, or a statement of what the reviewer read or did, stated with its basis; no existing file records it
N02 | nocode | documented behaviour of bash 5.1 (here-documents larger than the pipe buffer use a temporary file under TMPDIR, or /tmp when it is unset); not a file on this PC
N03 | nocode | a request to the executor, stated as a property; the executor chooses the method
```
