# CL992-S3 phase B preparation record 04: review; the owner rules the CL807 commit rate record-only during phase B; what changes inside r4 before step 6, without a plan r5; and the executor's response to my GO check

Tier 2 - if this is wrong, phase B's step 6 and step 8 run under a throttle other than the owner's: the CL807 commit rate still takes writers away or holds them, or disk, memory or MTR stop acting; recovered by: every change below is PC code that the executor rehearses in full before deploy 2, and step 6 and step 8 have not started [C18][C46].
Action: approve [s3_throttle_r4.py 6c276580… C01] (the r4 files the amended copies are made from; step 6 and step 8 run under the amended copies once their rehearsal passes)
- Recipient: the executor session 「Wayformer WOMD 建缓存执行」, through the owner. It adds to my reviews of prep records 02 and 03; the review of prep 03 stands wherever this record does not change it [C48].
- Inputs: prep record 04 [C05] and its receipt [C06][C07]; plan r4 [C10]; the r4 scripts [C01][C02][C03][C04]; the owner's message [C08][C09]; my GO check record [C38]; the executor's response to it [C50][C51].
- Write targets: this file and its CLAIMS receipt. Downstream use: the executor amends r4 under new file names, reruns the rehearsal, sends deploy 2 and runs step 6 and step 8. Possible spend: none on servers from this record; step 6 and step 8 as the dispatch [N01].

Written 2026-12-06 22:33, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 r3.

Supersedes `REVIEW_CL992_S3_PHASE_B_PREP_04.md` [C49], which was not sent. I wrote it without the executor's response of 22:23 [C50], and its section 3 took deploy 2 to carry a here-document, which the executor has since ruled out [C54].

## 1 The owner's ruling and what it changes

The owner's words are in `records\OWNER_MESSAGE_2026-12-06_CL807_RATE_RECORD_ONLY.txt` [C09]. During phase B the CL807 commit rate is recorded and does not act; disk, memory and MTR, with the gate-overlap exemption, act as before; the change goes into r4, with no r5 [C09].

What it changes, read against the governing text:
- The dispatch's throttle sentence has two halves. The MTR half stays [C12]. The certificate-throughput half is recorded and does not act during phase B [C11][C09].
- The acceptance's CL807 baselines [C13] become baselines for the recorded ratio only. Its fallback, under which phase B starts nothing new until a method's first clean hour is measured [C14], does not apply in phase B, because nothing acts on that measurement [N03].
- In my review of prep 03, section 3 keeps its property as the definition of the recorded rate [C16]. Its must-reduce case is superseded for phase B [C15].
- Plan r4's rule for min_commits [C17] and its order condition [C18] no longer decide when step 6 or step 8 starts [N03].

What stays:
- Disk and memory give PAUSE as in r4 [N01].
- MTR stops without a baseline and reduces above 1.10 times its baseline, with the 4.2 exemption [C21]. A REDUCE from MTR still never gives a process back [C41].
- The CL807 CPU-gate hold of supplement 02 [C42]. It holds on a running gate shard, not on the commit rate, and it is a separate owner ruling. This is my reading; the owner can say otherwise [N01].

## 2 Properties for the amended r4

The executor derives the checks, the code and the cases; for each property, a check of it must fail in the case named [N04].

1. **The CL807 commit rate never acts.** In a reading where disk, memory, MTR after 4.2, and the gate scan call for nothing, the action is CONTINUE, whatever the CL807 rate, its baseline, or which producing seeds have baseline files [N02].
   - Where r4 acts on it now: the hold in `decide` [C19] and the REDUCE below 0.90 [C20]; the controller turns the first into a hold [C23] and the second into one writer fewer [C22]; `--gate-once` turns the hold into exit 8 [C24], on which step 8 waits [C25].
   - Must fail: an action other than CONTINUE, or a step-8 reading that exits 7 or 8, for a reading where a producing seed runs at 80% of its baseline and nothing else breaches [N04].
   - Must fail: the same for a producing seed that has no baseline file [N04].
2. **The CL807 reading is recorded.** Every throttle row keeps the CL807 object as r4 builds it [C26] and logs it [C27], whether or not the rate is below 0.90 of its baseline [N02].
   - A seed with no baseline file is recorded with baseline null, and nothing holds for it [N02].
   - The F1, F2, X4 and X5 rules keep deciding when a rate is computed and recorded [N02].
   - Must fail: a row from a reading with a producing seed that lacks the rate or the baseline field [N04].
3. **Disk, memory, MTR and the gate hold act as in r4** [N02].
   - /tmp3 below the line gives PAUSE [N02].
   - An MTR median 20% above baseline gives REDUCE 70 minutes after the first clear gate scan, and no REDUCE 30 minutes after it [N02].
   - A running gate shard holds new starts, at step 6 and at step 8 [N02].
   - A CL807 rate at 80% of its baseline together with an MTR median 20% above baseline, outside the exemption, gives REDUCE, from MTR [N02].
4. **The P12 audit uses the same rule.** It derives each row's action with the CL807 term recorded and not acting, and the 4.2 exemption as in r4. Its `decide` now holds [C28] and reduces [C29] on the CL807 term [N03].
   - Must fail: an audit that passes a row logged REDUCE or HOLD_CL807_BASELINE when its sole cause is a CL807 rate below 0.90 or a missing baseline file [N04].
5. **min_commits decides no more than when a rate is recorded** [N02]. The executor sets the value in `controller_142.json` and writes its basis in the plan supplement. The F5 result NO_VALUE [C33] no longer blocks step 6 or step 8 [N02].

## 3 In r4, without an r5

- The owner asked for the change inside r4 and no r5 [C09].
- The r4 files had their digests recorded before their first run [C35][C34] and have run [C36]. So they stay as delivered: the changes go into new files within r4, a supplement to plan r4 and copies of the scripts that change, under names the executor chooses. There is no new revision number and no further preparation record before step 6 [N01].
- The digests of the new files are recorded before their first run, and the supplement's digest before the first run of the amended rehearsal [N02].
- The rehearsal reruns every r4 case against the amended files and adds the cases of section 2 [N02].
  - The supplement lists, before the run, each case whose satisfying outcome changes, with its r4 outcome, its new outcome and this record as the reason [N02].
  - Two such cases are F1-first-commit and F2-resumed, whose r4 outcomes are a hold [C30] and a REDUCE [C31].
- Deploy 2 sends the amended files in place of the r4 files they replace, in the form the executor chose for O2 (section 5) [N02].
- Step 6 and step 8 then start as plan r4 section 4 says, with the amended rehearsal's RESULT PASS in place of the r4 one, and the min_commits value of section 2 item 5 [N02]. Under supplement 01 the executor starts them and I check afterwards [C43]. The supplement, its digest record and the rehearsal summary go with the executor's next record [N02].

## 4 Prep record 04 against its evidence

| Item | Evidence | Result |
|---|---|---|
| 1.1 deploy 1 on 142 | my GO check record [C38] | consistent with that record: both ends equal [N01] |
| 1.2 step 2 on 241 | same record [C38] | consistent; the df observation is that record's O1, still open: the executor names the filesystem of `cl992_s3` in its next 241 call [N01] |
| 1.3 the 142 reads after deploy 1 | executor's reading | not checked here; nothing in this record rests on them beyond the F5 result [N01] |
| 1.4 gate shards running at 21:52:54 | executor's reading (prep 04 claims C56 and C57) | so no phase B step could start on 142 then; unchanged by this record [N01] |
| 2 plan r4 records and rehearsal | plan digest before the first r4 run [C34]; script digests before it [C35]; 78 of 78 [C37][C36] | accepted for r4; the amended rehearsal replaces it for step 6 and step 8 [N01] |
| 3 F5 stops at NO_VALUE | the rule was in plan r4 before the read [C17]; the result [C33] | the stop was right, and no value was chosen by hand; under the ruling F5 no longer gates [N01] |
| 3.1 seed 06's own pace and the departure from the first-choice baseline | executor's figures [C47] | not recomputed: they enter no judgement now. The recorded ratio may use r4's pooled baseline [N01] |
| 4 the recommendation of a plan r5 | the owner chose the alternative that the executor named [C45] | not adopted [N01] |
| 5 order | steps 3 to 5 under plan r3, with hand gate scans [C40] | stands; the next 142 read when step 3 is due [N01] |

## 5 The executor's response to my GO check

- **The digest.** The gated file is the one meant: its digest is the one its receipt records [C38][C52]. The value in the message the executor received [C53] matches neither; it appears in none of my messages to the owner in this session, so the slip lies in the copy that was forwarded [N01].
- **O1.** Accepted as planned: `df -B1` and the mount source in step 3's first 241 wrapper call, named in the first record after it [C57][N01].
- **O2.** Accepted: later server scripts carry no here-document, and a writing script exports TMPDIR first [C54]. My record left that choice to the executor [C58]. With it, deploy 2 and step 3 write nothing under /tmp, so the access block below names no /tmp entry [N01].
- **The 241 counterpart.** The executor disclosed that the step-2 launch on 241 also passed through a here-document, of 414,990 B [C55], outside the acceptance's one 241 write entry [C56]. My GO check named the 142 case and not this one [C39]. It was a transient file that bash removes; I record it as disclosed and ask for nothing more, since the O2 choice ends the pattern [N01].
- **O3.** Noted by the executor; no action [N01].

## 6 Decision, reasons, risk

- **Decision.** Sections 2 and 3 [N01].
- **Reasons.** The owner ruled record-only [C09]. The executor's own reading found seed 06's pace below 0.90 in 13 of 87 trailing hours [C47]. So a CL807 rule that acts would take writers away for CL807's own variation. Record-only keeps the readings for a later account of phase B's load on CL807 [N01]. CL807's own dispatch records MTR excess during its gates in the same way [C44].
- **Main risk.** Phase B could slow CL807 production by more than 10% while nothing reacts during phase B; the throttle rows will show it afterwards [N01]. Disk, memory and MTR still protect the host and the training job [N01]. If the owner later restores an acting rule, the executor's same-window baseline with a reversible REDUCE is the candidate [N01].
- **Rejected alternative.** The executor's plan r5: its condition A cannot be checked before seed 07 commits, and it needs another round. The owner chose not to [N01].

## 7 Reading record

- **In full:** prep record 04 lines 1 to 137; plan r4; the owner's message; the prose of the executor's response, lines 1 to 70.
- **In part:**
  - prep record 04's claims C09 to C18, C44 to C66 in part, and C89 to C111;
  - `s3_throttle_r4.py` lines 345 to 372 and 476 to 545;
  - `s3_controller_wf_r4.py` lines 1 to 45, 140 to 175 and 285 to 315;
  - `s3checks_r3.py` lines 1 to 30 and 695 to 775;
  - `s3_repack_all_r4.sh` lines 1 to 45;
  - the acceptance lines 22 to 28; the dispatch lines 80 to 90;
  - my review of prep 03 lines 1 to 14, 38 to 60, 76 to 100 and 125 to 155;
  - supplement 01, a search for its write entries and step lines; supplement 02, a search for its hold;
  - the tails of `REHEARSAL_S3_r4.txt` and the CLAIMS receipt of prep 04, line 1 of `PLAN_DIGEST_RECORD_r4.txt`, line 90 of `MIN_COMMITS_r4_2199.txt`;
  - the response's claims C02, C16, C17, C20 to C26 and C40, its receipt lines 2, 3 and the last, the executor's record of the owner's message lines 1 to 3, and line 8 of `HEREDOC_SIZES_20261206.txt`.
- **Not read:** `rehearse_s3_r4.py` and the 78 case outputs; the rest of `MIN_COMMITS_r4_2199.txt`; the `S06_ORDER` records; the 142 and 241 wrapper logs of this round. The properties above do not state what those files contain.

SUPERSEDED-OK REVIEW_CL992_S3_PHASE_B_PREP_03.md the review of prep 04 (this record and the unsent version it supersedes) adds to the prep 03 review and does not replace it.
SUPERSEDED-OK REVIEW_CL992_S3_PHASE_B_PREP_04.md is bound as the unsent version this record supersedes, nothing more.
SUPERSEDED-OK CLAIMS_REPORT_CL992_S3_PHASE_B_PREP_04_2.txt is the newer of the two receipts of prep record 04; the first one ends in REFUSE.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142_log
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1   # phase B's root, as supplement 01 [C32]
NOWRITE | 142 | /tmp3/thsxw_wf/cl807
```

```claims
C01 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r4.py | 6c2765806e338a354c6b41acbe26bf62c99b9712d490af576d4b3632268e4e23
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r4.py | eb06a7744adb7b652dbb59a848e465240e3cdcd4d3103c410c156a658bc27492
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3checks_r3.py | e7d6adc6081791168ebb27780e218e20ee7c55bd51ed068f14530ef9fc627dae
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_repack_all_r4.sh | 22819ac321091b8c4f07d5cbf5d16167688792ff36ee5f40b76ed84b1a1986cf
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_04.md | 7c58b458f7daf4c49ea62d2e1f1fe9519c99f6bd6762becee8c0b3110ae25bb9
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\CLAIMS_REPORT_CL992_S3_PHASE_B_PREP_04_2.txt | 2 | contains "draft sha256 after fill: 7c58b458f7daf4c49ea62d2e1f1fe9519c99f6bd6762becee8c0b3110ae25bb9"
C07 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\CLAIMS_REPORT_CL992_S3_PHASE_B_PREP_04_2.txt | regex ^RESULT: PASS$ | exactly 1
C08 | sha | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_CL807_RATE_RECORD_ONLY.txt | 466e9caad2beaa6397148130704163a9660fa984d46e1dce18921ba6c069b0ce
C09 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_CL807_RATE_RECORD_ONLY.txt | 2 | contains "补充：phase B 期间 CL807 的提交速度只记录不动作；盘、内存、MTR（含门重叠豁免）照常。请据此写进你对准备记录 04 的答复，让执行方在 r4 里改，不另做 r5。"
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 7facba680882b37207afb0f6f5a3375fd71130c3f99f9c6efe64961bebdfd87b
C11 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 86 | contains "or the certificate throughput falls more than 10% below its baseline, reduce the number of writer processes or pause"
C12 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 86 | contains "if the MTR nuPlan step-time median rises more than 10% above its baseline"
C13 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 26 | contains "and, within a share, the same windows"
C14 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 27 | contains "phase B starts no new step or root on 142 and lets running roots finish"
C15 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 55 | contains "Must still reduce: a share 30 minutes old at 80% of seed 06's pace gives REDUCE"
C16 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 51 | contains "Property: the rate compared is CL807's pace in the current share"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 40 | contains "If no k meets both, the executor stops and reports; no value is chosen by hand."
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 50 | contains "Steps 6 and 8 run under r4 only after"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r4.py | 487 | contains "return 'HOLD_CL807_BASELINE'"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r4.py | 490 | contains "c['rate'] < 0.90 * c['baseline']"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r4.py | 535 | contains "return decide(apply_exemption(row), lines)"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r4.py | 164 | contains "self.n = max(self.n - 1, 0)"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r4.py | 167 | contains "self.hold = act == 'HOLD_CL807_BASELINE'"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r4.py | 303 | contains "return 8 if (gate or act == 'HOLD_CL807_BASELINE') else 0"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_repack_all_r4.sh | 39 | contains "HOLD: throttle reading before $s is a hold"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r4.py | 150 | contains "r['cl807'] = dict(T.cl807_row(st, bl), seed_folders=st['seed_folders'], hidden=st['hidden'],"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r4.py | 172 | contains "self.log('throttle.jsonl', dict(r, action=act, n=self.n"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3checks_r3.py | 711 | contains "return 'HOLD_CL807_BASELINE'"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3checks_r3.py | 714 | contains "c['rate'] < 0.90 * c['baseline']"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 27 | contains "F1-first-commit (HOLD without baseline)"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 28 | contains "F2-resumed (exit record older than later commits: producing, REDUCE at 80%)"
C32 | output | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | regex ^WRITE +. 142 . /tmp3/thsxw_wf/womd_v1$ | exactly 1
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 90 | contains "NO_VALUE"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r4.txt | 1 | contains "taken 2026-12-06 21:52:06 +0800 (clock read in this call), after PRE_RUN_SHA_r4.txt and before the first run of any r4 file"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_r4.txt | 1 | contains "taken 2026-12-06 21:51:59 +0800 (clock read in this call). None of these files has run"
C36 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r4.txt | regex ^RESULT PASS$ | exactly 1
C37 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r4.txt | regex ^cases=78 written=78 satisfied=78 not_satisfied=0 | exactly 1
C38 | sha | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md | 12b2d9b769ab8469c2b9b3101d94915f640f4d2dc658ea2206a1d7db00fee1a9
C39 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md | 19 | contains "O2: by documented bash 5.1 behaviour, deploy 1's here-document went through a transient temporary file on 142"
C40 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 97 | contains "Steps 1 to 5 continue under plan r3, with the gate scans by hand that row G1 gives"
C41 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 80 | contains "REDUCE never gives a process back (plan r2"
C42 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 18 | contains "phase B starts no new step or root and lets running roots finish"
C43 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 9 | contains "phase B starts without waiting for the reviewer"
C44 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 88 | contains "An MTR excess over 10% is recorded and does not stop or reduce the 07 and 08 gates"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_04.md | 94 | contains "Record the CL807 ratio at every reading without acting on it"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_04.md | 25 | contains "Nothing after step 2 has run."
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_04.md | 46 | contains "In 87 trailing-hour readings taken every 600 s along seed 06's shares, 13 fall below 0.90 of the kind's pooled pace"
C48 | sha | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 854bb3675a88fa323641ddd181d394527f034148fdd2ae9634e9c8ef10252175
C49 | sha | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_04.md | 0e20cdc40a3713f13d9cb824f313708fe27a43ad8e7f7aa0b8ae3e73811981d7
C50 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\RESPONSE_CL992_S3_GO_DEPLOY1_REVIEW.md | 83c7552f039b046adecbbbd1eda5b2c7f3f73d3adf20a1ad0c1b2f636703a04f
C51 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\CLAIMS_RESPONSE_CL992_S3_GO_DEPLOY1_REVIEW.txt | regex ^RESULT: PASS$ | exactly 1
C52 | line | T5\cl992_wayformer_womd_training_package\CLAIMS_REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.txt | 2 | contains "draft sha256 after fill: 12b2d9b769ab8469c2b9b3101d94915f640f4d2dc658ea2206a1d7db00fee1a9"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_REVIEW_GO_DEPLOY1.txt | 3 | contains "12b2d9b769ab8469f5cff3a9c96ad8b7bb11e0d0adcef4bc33c19e9ece21c3d3"
C54 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\RESPONSE_CL992_S3_GO_DEPLOY1_REVIEW.md | 47 | contains "Later server scripts carry no here-document"
C55 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\HEREDOC_SIZES_20261206.txt | 8 | contains "phase_b/scripts/launch_step2_241.sh line 13 tag B64EOF bytes 414990"
C56 | output | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | regex ^WRITE +. 241 . /mnt/evo/thsxw/womd_train/cl992_s3$ | exactly 1
C57 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\RESPONSE_CL992_S3_GO_DEPLOY1_REVIEW.md | 28 | contains "and the mount source for"
C58 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md | 64 | contains "For the r4 deploy, its access record names this write, or the here-document stays out of /tmp; the executor chooses"
N01 | nocode | my reading, decision or record of what I checked; not an assertion about what existing code does
N02 | nocode | a property or instruction for the executor; not an assertion about what existing code does
N03 | nocode | a consequence drawn from the cited lines and the owner's ruling
N04 | nonacceptance | a case in which the executor's own check must fail; the executor derives that check and its plan row from this property, so no plan row exists yet
```
