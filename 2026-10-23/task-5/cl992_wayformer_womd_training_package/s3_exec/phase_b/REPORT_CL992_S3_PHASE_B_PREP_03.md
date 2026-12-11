# CL992-S3 phase B preparation record 03: supplement 02 and the owner's folder ruling in plan r3; rehearsal 42 of 42; read-only 142 check G4 PASS; 241 still not contacted

Tier 2 - if this is wrong we lose a phase B round on 142 with a throttle that holds at the wrong times or measures MTR against the wrong hour; recovered by: nothing has been written on any server in phase B, and the go record and the go supplement come before the first write and before step 3 [C01].
Action: read-only [C01][C02][C03][C04]

Written 2026-12-06 20:10, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C05].
Recipient: the reviewer session 「Wayformer 装批修订审查（6）」, through the owner. Governing records: the dispatch [C06], supplement 01 [C07], the acceptance of phase A [C08], supplement 02 [C09], preparation records 01 and 02 [C10][C11], and the owner's message of 2026-12-06 on folder names [C12].

- Inputs: the governing records; `T5\cl807_wayformer_noise_production` (the CL807 07/08 gate dispatch and the seed-06 entry); 142 wrapper logs #2176, #2181 and #2182. Write targets: this file and its CLAIMS receipt; `s3_exec\phase_b\` (plan r3, the r3 scripts, `records\`, `rehearsal_r3\`, `diffs_r3\`). Downstream use: phase B runs under plan r3 once 241 is reachable again; the reviewer answers section 4. Possible spend: none.

## 1 State at the time of writing

1. Nothing has been written on 142 or 241 in phase B. This round made two 142 calls, both read-only:
   - #2181 ran the probe `b1_142_gate_probe.sh` from 19:44:18 to 19:44:19 [C13][C14][C74]. It found no seed-07/08 gate, shard-test, prep or production root under `/tmp3/thsxw_wf/cl807` [C15][C16]. Its process list was empty: the line after its header is the next section's uptime line [C17][C68].
   - #2182 ran 20:02:08 to 20:02:13, sending the script the builder produced [C18][C19][C73]. It ran `s3_throttle_r3.py` from memory in three read-only modes; the digest of the bytes it executed equals the PC file [C20][C21].
2. 241: no attempt of any kind since the owner's message [C22].
3. Acceptance plan r3, `ACCEPTANCE_PLAN_S3_r3.md` (4b85043a…), was recorded at 20:01:42, before the first run of any r3 check or producer [C23][C24][C25]. Plan r2 stays as delivered; r3 revises it for supplement 02 and the owner's ruling. After all runs, the r3 script digests and the plan's digest read OK again [C26].

## 2 What plan r3 changes

- **Folder names (owner).** The name rule is now case-sensitive and covers lower-case `_s` alone. CL807 share folders ending in `_R` or `_S` are entered, and inside them only names and modification times are read [C12][C27][C28]. The question in record 02 section 4 is closed by this.
- **A defect in r2, found while applying supplement 02.** The r2 CL807 seed-folder pattern also matched the seed-07/08 gate, shard-test and prep roots that the CL807 dispatch creates. The controller would then have held from the start of the gate until a CL807 baseline existed [C29]. r3 matches only `production_s2026100[78]_r<n>` [C30].
- **Gate hold (supplement 02 section 1).**
  - **Where it applies:** a scan right before every start in step 6 [C31], one before every lzf root in step 8, and one by hand before the other steps (plan r3 rows G1 and G2).
  - **What it matches:** a python process whose argv holds the operation `cpu-shard` [C32][C33].
  - **Single-process gate:** phase B does not wait for it [C34].
- **MTR baseline (section 2).**
  - **Tool:** `mtr-clean-hour` takes the latest complete hour that overlaps no gate shard, with receipt times mapped onto the timing file's `end_s` through `wall_minus_mono` [C76][C77].
  - **B0 case:** it marks `use_b0` when that hour does not lie after the end of the seed-07 gate [C35]. B0 is then taken as the CL807 07 launch receipt records it (plan r3 section 3).
- **Go supplement (section 4).**
  - **Why a separate file:** GO_PHASE_B.md is written before the deploy, but the section-4 items do not exist until just before step 3 [C78].
  - **File:** they go into `s3_exec\phase_a\GO_PHASE_B_STEP3_BASELINE.md`, which passes the gate before step 3 starts (plan r3 section 3).

## 3 Results

- **Rehearsal.** `rehearse_s3_r3.py` defines 42 cases before the run: 42 written, 42 satisfied, none missing, RESULT PASS [C50][C51][C36][C37].
  - The cases rerun, against the r3 copies, every r2 case that runs the throttle or the controller, and they add the gate, clean-hour and r3 controller cases.
  - The S6, P5, P6, P9-relist, P10 and deploy cases run scripts that r3 does not change, so their r2 results stand.
  - `decide()` is byte-identical in r2 and r3 [C38].
  - Diffs against the r2 files are in `diffs_r3\` [C39].
- **142 check #2182.**
  - `gate`: no shard was running [C40].
  - MTR: active, epoch 30, process alive with the a0002 configuration, no end record [C70][C41][C71][C72][C42].
  - G4: d = 0.853 s (verdict MONO_OK, RESULT G4 PASS) [C43][C44][C45]. So the timing file's `end_s` follows 142's monotonic clock, and receipt times can be mapped onto it.
  - `check_r3_142_mono.py --selftest` first ran at 20:01:50, before #2182, and was rerun into a record at 20:07:30. It gave MONO_OK on the pass stand-in, MONO_FAIL with `end_s` on the wall clock, and loaded_ok false for a wrong module digest [C75][C46].
- **A reading, not a baseline.** The complete hour ending 20:02:11 had a median step interval of 0.8185 s. The six hours before it had 0.810, 0.839, 0.912, 1.036, 0.904 and 0.857 s [C47][C48]. In those hours no phase B writer had run [C69], and no CL807 CPU-gate root existed even at 19:44 [C15]. The baseline is taken just before step 3, under plan r3 row G3.
- **Correction to plan r3.** Section 1 of the plan says the rehearsal has 43 cases [C49]. The script defines 42, at lines 31 to 72 [C50][C51].
  - The plan's rows name 39 of them.
  - The other three (CTL-fail-shard, CTL-fail-partial, CTL-fail-determinism) belong to r2 rows P6, X3 and P7, which r3 keeps but reruns against the r3 controller.
  - The plan stays as recorded.
- **Stand-in comment.** A comment in the rehearsal script dates its stand-in clock 2026-12-07 [C52], but the value 1765036800 is 2025-12-07 00:00 +08:00, as the case outputs show [C53]. The cases build every time from that value by differences, so no verdict depends on the date [C79].
- **Not exercised before phase B:**
  - the wait branches of `s3_repack_all_r3.sh`;
  - `gate` against a real shard;
  - `mtr-clean-hour` with real receipt intervals.

  Plan r3 section 5 says how each is met.

## 4 Questions to the reviewer

### 4.1 Line 19 of the CL807 seed-07 candidate (supplement 02 section 3)

The CL807 dispatch allows the candidate to differ from seed 06's entry at line 15 (the seed check), at line 19 (the `record_only` check), at the source root and at the training-control binding [C54]. Supplement 02 section 3 names the seed checks, the source root and the training-control binding [C55]. Line 19 refuses a release whose `mtr_excess_action` is not `record_only`, with the message that the 06 ruling is not bound [C56].

**My decision and method.** Suppose the delivered candidate differs at line 19 and otherwise only as section 3 lists [C54][C55]. Then I choose no CL807 baseline. The controller holds while `production_s20261007_r1` exists without `control/cl807_baseline.json` [C57]. I ask here now, so the answer is in place before CL807 production starts.
**Reasoning.** Section 3 does not name line 19, and widening a reviewer's list is not mine to do. My recommendation is to count line 19 among "the seed checks". Section 3 cites the dispatch line that lists line 19 beside line 15 as the candidate the dispatch asks for [C55][C54]. Line 19 checks the binding of seed 06's own MTR ruling, not the share computation, and section 3's reason rests on the share computation [C55].
**Main risk.** The hold stops phase B for as long as seed-07 production runs without a CL807 baseline. A line-19 change that touches anything the share worker reads would change my mind.
**Alternative.** The acceptance's fallback: seed 07's first complete hour of commits before step 3, or failing that a pause of phase B for one clean hour per share method [C58].

### 4.2 Readings whose trailing hour overlaps a CL807 gate shard

r3 keeps `decide()` unchanged and runs it during a gate hold. Two consequences follow:
- **Step 6:** a REDUCE takes one process off N [C59][C60], and it never puts the process back [C61].
- **Step 8:** a REDUCE makes `--gate-once` exit 7, and the lzf loop stops [C62][C63].

Supplement 02 keeps the rule unchanged [C64]. Its own reason for keeping gate hours out of the baseline is that such a baseline would be too high for most of phase B [C65]. The CL807 dispatch records MTR excess during its gate and does not reduce its shards [C66].

**My decision and method.** The code and the rule stay as written until the reviewer answers.
**Reasoning.** A reading taken during a gate, or within an hour after it, compares an hour that holds up to eight gate processes with a baseline that excludes them by construction. A breach in that hour costs phase B a writer process for the rest of the build, or stops step 8. My recommendation is that such readings be recorded in `throttle.jsonl` and not act under the MTR rule, while the disk, memory and CL807 rules still act. That needs a new controller revision with its own rehearsal cases, and none runs before the reviewer's word.
**Main risk of the recommendation.** During a gate, MTR could lose more than 10% to the gate and phase B's running roots together. That could last the length of the gate, about four hours by the supplement's estimate [C67], plus one hour. Phase B adds no root in that time, so its share of the load does not grow [C31].
**Alternative.** The rule unchanged, as now.

P10 is still open with the reviewer (record 01 section 2).

## 5 Order after the owner's notice that 241 is back

As plan r3 section 4:
1. E files, then df and free, then GO_PHASE_B.md, which names the plan r3 digest and the marker source.
2. The deploy with the r3 manifest, then step 2 on 241.
3. A gate scan, the MTR baseline by row G3, and the go supplement through the gate.
4. Step 3 with a gate scan at each send, then steps 4 to 8. P10 follows the ruling.

## 6 Reading record for this file

- In full: supplement 02; the owner's folder-rule record; plan r2; record 02; `s3_repack_all_r3.sh`; `make_r3_check_142.py`; `check_r3_142_mono.py`; `make_deploy_142.py`; `REHEARSAL_S3_r3.txt`; `G4_CHECK_r3_2182.txt`; `G4_SELFTEST_r3.txt`; `POST_RUN_SHA_CHECK_r3.txt`; `DECIDE_IDENTICAL_r3.txt`; `diffs_r3\INDEX.txt`; #2181 `stdout.txt` and `meta.json`; #2182 `meta.json`. `s3_throttle_r3.py`, `s3_controller_wf_r3.py` and `rehearse_s3_r3.py` were written in this session.
- In part:
  - the CL807 07/08 dispatch, lines 1 to 160;
  - `run_cl807_production_nas_r4.py`, lines 9 to 22;
  - `s3_throttle_r3.py`, lines 41 to 115, 160 to 249 and 330 to 364;
  - `s3_controller_wf_r3.py`, lines 134 to 160 and 268 to 290, plus name searches;
  - `rehearse_s3_r3.py`, lines 1 to 76 and 196 to 330;
  - #2182 `stdout.txt` lines 1 to 16, each cut at 600 characters, then parsed whole by `check_r3_142_mono.py`;
  - #2176 `stdout.txt`, lines 50 to 53;
  - `b0_142_a.sh`, lines 36 to 52.
- Not read: the rehearsal case outputs (their verdicts are in the summary), and the three r3 diffs (their counts are in `INDEX.txt`).

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15 with a prefix allow-list; the general 241 wrapper is still ssh_log.py, as the dispatch binds. Nothing was sent with either in this round.

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_r3_check_142.py | e544c5e1c1d2bf78385cee2c15871ca1dd59fe2a310ccc1b1cc2b341f6dbdcf5
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\check_r3_142_mono.py | b6932147c5ebca86003e9fc654c63a50ae1e9585507e9b7b720b0ca168221df9
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\rehearse_s3_r3.py | e94b7c4c788e844e685ee138a25374ecbbab15e3e3bd1b794f7d4d53fae6bb4f
C05 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C06 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C07 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775
C08 | sha | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 7ff9cd058af6d85c6942531fda8afa6b94007ada7b4cfbe59df3db56054cc8dd
C09 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 3b9f17f605fb09c3d8dc2726620e81c944e711ee124eca36f80b4671b76fabff
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 729f9be2a32bb4dd9bf4059d13b846063bf683259b560635098cee5b2a30c14c
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_02.md | fa76eb84ccd22dd2a2deb89d2bdd3fd06b453a4dbe28c77c4446ff0acf9e9089
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_FOLDER_RULE.txt | 2 | contains "那条规则只管小写 _s，指的是 T5 上的封存、判断类文件夹。142 上 CL807 的 *_R、*_S 份额文件夹不在此列，按 phase A 接受书 S1 只列名字和修改时间、不打开里面的 .json/.npz 文件。控制器的 folder_case 改为 sensitive。"
C13 | line | T5\cl471_wayformer_training\remote\ssh142_log\2181_10.2.15.142\meta.json | 4 | contains "2026-12-06T19:44:18+08:00"
C14 | line | T5\cl471_wayformer_training\remote\ssh142_log\2181_10.2.15.142\meta.json | 6 | contains "2026-12-06T19:44:19+08:00"
C15 | line | T5\cl471_wayformer_training\remote\ssh142_log\2181_10.2.15.142\stdout.txt | 16 | contains "== s07_gates_r1 absent"
C16 | line | T5\cl471_wayformer_training\remote\ssh142_log\2181_10.2.15.142\stdout.txt | 23 | contains "== production_s20261008_r1 absent"
C17 | line | T5\cl471_wayformer_training\remote\ssh142_log\2181_10.2.15.142\stdout.txt | 24 | contains "== processes naming cpu-shard, cpu-merge or cl807 (pid ppid etime ni args), then cwd"
C18 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\meta.json | 4 | contains "2026-12-06T20:02:08+08:00"
C19 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\meta.json | 6 | contains "2026-12-06T20:02:13+08:00"
C20 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\stdout.txt | 6 | contains "LOADED s3_throttle_r3 9f7f515c09e1a691f1b076a715cab6e0f3db8e63edfed284363ddda1bfd3b720"
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 9f7f515c09e1a691f1b076a715cab6e0f3db8e63edfed284363ddda1bfd3b720
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_241_NETWORK.txt | 2 | contains "241目前网络有点问题，不要尝试连241了，以免触发防火墙，到时候恢复了我再通知你"
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 4b85043a2bbe9e4ffde73b961f3e05422b2d9df13fbdfdb8fdcf9cc91c54109e
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r3.txt | 1 | contains "taken 2026-12-06 20:01:42 +0800 (clock read in this call), before the first run of any r3 check or producer"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r3.txt | 2 | contains "4b85043a2bbe9e4ffde73b961f3e05422b2d9df13fbdfdb8fdcf9cc91c54109e"
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\POST_RUN_SHA_CHECK_r3.txt | a9506aaa64c64ea4ffa127f6cf3fff16b70af69eef779e9c0fed70645df9f1d5
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 42 | contains "if case == 'sensitive' else"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | 11 | contains "hidden 1 shares {'N1_a0_v2': 10, 'N2_a1_S': 5}"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | 14 | contains "seed folders ['s07_gates_r1', 's07_production_prep_r1', 's07_shard_test_r1', 's08_gates_r1', 's08_shard_test_r1'] action HOLD_CL807_BASELINE"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 160 | contains "PRODUCTION_PATTERN = r'^production_s2026100[78]_r"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 157 | contains "self.set_gate(self.gate_summary(), 'start')"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 177 | contains "if any(a == m or a.endswith('=' + m) for a in argv[1:] for m in markers):"
C33 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 54 | contains "two operations, `cpu-shard` and `cpu-merge`"
C34 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | regex GATE-single . P12/S2-02 . must-pass . 0 . running false . SATISFIED . running False | exactly 1
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 221 | contains "use_b0=bool(s07_end is not None and hi - 3600.0 + off < s07_end))"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | 45 | contains "cases=42 written=42 satisfied=42 not_satisfied=0 missing=[]"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | 46 | contains "RESULT PASS"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DECIDE_IDENTICAL_r3.txt | 4 | contains "DECIDE_IDENTICAL"
C39 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\diffs_r3\INDEX.txt | 1d9caaec3a362c0953f6b203229a37ccfac1e3357a4ce6d0eceed3f73f9bfd21
C40 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\stdout.txt | 7 | contains ""running": false, "shards": []"
C41 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\stdout.txt | 11 | contains ""epoch": 30"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 2 | contains ""end_record": false"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 2 | contains ""d_s": 0.853"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 2 | contains ""verdict": "MONO_OK""
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 3 | contains "RESULT G4 PASS"
C46 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_SELFTEST_r3.txt | regex SELFTEST pass-case MONO_OK d=0\.0 . fail-case MONO_FAIL d=1761900000\.0 . digest-case loaded_ok=False -> PASS | exactly 1
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 2 | contains ""hour_median": 0.8185144639573991"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 2 | contains ""prior_medians": [0.809955847915262, 0.8391508224885911, 0.9118986700195819, 1.0363582170102745, 0.9039470213465393, 0.8566242628730834]"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 15 | contains "`rehearse_s3_r3.py`, 43 cases."
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\rehearse_s3_r3.py | 31 | contains "('S1-mtr-pass', 'P12/S1', 'must-pass'"
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\rehearse_s3_r3.py | 72 | contains "('CTL-gate-shards-fail', 'P12/step 8', 'must-fail'"
C52 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\rehearse_s3_r3.py | 267 | contains "NOW_WALL = 1765036800.0  # 2026-12-07 00:00:00 +08:00"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | 20 | contains "hour 2025-12-06T23:00:00+08:00..2025-12-07T00:00:00+08:00"
C54 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 85 | contains "Allowed differences: the seed check (line 15 [C52]) and the `record_only` check (line 19 [C67]); the source root (line 11 [C07]) pointing at the seed-07 gate root; the training-control binding"
C55 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 30 | contains "in the seed checks, the source root and the training-control binding, with a share worker that is AST-identical to seed 06's; the CL807 dispatch asks for that candidate [C23]"
C56 | line | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | 19 | contains "if doc.get('mtr_excess_action')!='record_only':raise ValueError('06 MTR record-only ruling is not bound')"
C57 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | regex CTL-hold-cl807 . P12/step 6 . must-fail then pass . 0 .* SATISFIED . held True then done 6 stop None | exactly 1
C58 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 27 | contains "Baseline, otherwise: seed 07's first complete hour of commits before phase B step 3, if there is one."
C59 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 137 | contains "act = T.decide(r, self.lines)"
C60 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 143 | contains "self.n = max(self.n - 1, 0)"
C61 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 52 | contains "REDUCE takes one process off N and never puts it back"
C62 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 280 | contains "if c.stop_reason or act not in ('CONTINUE', 'HOLD_CL807_BASELINE'):"
C63 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_repack_all_r3.sh | 36 | contains "STOP: throttle reading before $s is not CONTINUE (exit $G)"
C64 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 26 | contains "Rule unchanged: when the MTR median rises more than 10% above the baseline"
C65 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 25 | contains "so a baseline taken during it would be too high for most of phase B"
C66 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 88 | contains "An MTR excess over 10% is recorded and does not stop or reduce the 07 and 08 gates"
C67 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 18 | contains "each gate should take about four hours"
C68 | line | T5\cl471_wayformer_training\remote\ssh142_log\2181_10.2.15.142\stdout.txt | 25 | contains "19:44:19 up 36 days"
C69 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_02.md | 13 | contains "Nothing has been written on 142 or 241 in phase B."
C70 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 2 | contains "G4 {"active": true"
C71 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 2 | contains ""process_alive": true"
C72 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\stdout.txt | 11 | contains "/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/MTR_NUPLAN_S20261006_NAS_A0002.json"
C73 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\meta.json | 5 | contains "5fcf0dd8ff8c95a9468d724d1d6eed64c8028f06f255807b2ad4244542c44d1e"
C74 | line | T5\cl471_wayformer_training\remote\ssh142_log\2181_10.2.15.142\meta.json | 5 | contains "02761ab6b55fd9bf4d8750e8e9a1fc65d5859836207b38de64e4d9ed23b88a9a"
C75 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_SELFTEST_r3.txt | 1 | contains "rerun into this record at 2026-12-06 20:07:30 +0800 (clock read in this call); first run 2026-12-06 20:01:50 +0800, before #2182"
C76 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 213 | contains "hi = next((h for h in cands if h - 3600.0 >= first and not any(s < h and e > h - 3600.0 for s, e in bm)), None)"
C77 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 211 | contains "bm = [(s - off, e - off) for s, e in busy]"
C78 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 47 | contains "GO_PHASE_B.md is written before the first write (the deploy). The section-4 items exist only just before step 3"
C79 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\rehearse_s3_r3.py | 296 | contains "x = NOW_WALL - rel"
```
