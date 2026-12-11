# CL807 07/08 supplement 01 | T3 and the independent changed-batch test for seeds 20261007 and 20261008 by seed 06's method, and seed 07's in-place writeback comparison, on the MIG between CL807 segments

Tier 1 - if this is wrong, the 07 or 08 F3 document binds control receipts made on the wrong checkpoint or by a changed method, or a control holds the MIG when a CL807 segment is due; recovered by: the controls are label-free, write new roots on 142, and can be rerun in minutes of MIG per seed (seed 06's control parent ran from 20:50:08 to 20:53:48 [C20][C21]); nothing is sealed, frozen or label-read [N01].
Action: run [controls_s06.py 025d306e… C01] (seed-bound revisions derived from it)
- Recipient: the CL462 continuation session, which holds the MIG launch line [C02], through the owner. This supplements the CL807 07/08 gate dispatch [C43]. Language: English.
- Inputs: seed 06's control package, receipts and plan [C01][C08][C09][C38]; the 07 and 08 deliveries and bindings [C26][C25][C22][C23]; the registration and plan clauses cited below.
- Write targets: three new roots on 142 and one new PC folder, as the access block lists.
- Downstream use: the 07 and 08 F3-and-scoring documents prepared under CL1001 [C44] bind these receipts, as seed 06's F3 sheet bound its two [C06][C07].
- Possible spend: per seed one CPU preparation and one GPU parent of minutes at seed 06's times [C20][C21]; for the seed-07 writeback comparison, MIG time in proportion to the replacement count that step 1 reports [N02]. No label, truth or sealed read [N01].

Written 2026-12-07 00:18, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active` [C42], reviewer tools v6 r3.

## 0 Why now

1. The plan runs fixed permutation and changed-batch on every seed's final checkpoint, and T3 on all underfull S0 and all deletions on the list [C03]; the registration times T3 once per seed's final checkpoint, before that seed's dev scoring [C04].
2. For seed 06 the owner had the F3 sheet submitted once the T3 and changed-batch receipts existed [C05], and the sheet bound both receipts [C06][C07]. I apply the same order to 07 and 08, so their F3 documents wait on these receipts [N01].
3. Fixed permutation and the formal/certificate packing comparison keep their own receipts and are not part of this supplement [C13].
4. The registration has Wayformer repeat the CL137 writeback test [C28]; the plan assigns it to seed 07 alone, over all replacements on the bound speed list [C03]; seed 06's port schedule placed it at seed 07's label-free checkpoint acceptance [C41].

## 1 T3 and changed-batch, per seed

1. Package: seed 06's control package [C01][C38] with every seed-specific constant changed to seed s and the work root renamed, and no other change. Seed constants include `controls_s06.py` lines 105 and 216 [C15][C16], `run_controls_parent.py` line 33 [C17] and `build_package.py` line 15 [C18]; search every file type of the package and deliver the diff [N02]. The arm orders, RNG indices and P3 stream stay as the registration fixes them for all seeds [C14].
2. Inputs: the seed's final checkpoint (07: from the bindings file seed 06's request used [C22]; 08: from the 08 bindings file generated for the CL807 08 gate [C23][C24], checked at step 1 against 08's DELIVERY [C25]); cache, preflight and speed list as seed 06's request binds them, none of which is seed-specific [C19][N02]; the seed's own original model-control record, if step 1 finds one.
3. Support: arm A, the 959 underfull native S0 inputs, and arm B, the 3,100 deletions on the 100 speed-list windows, as for seed 06 [C11][C12]. The positive selection is made from inputs alone, so for 07 and 08 it repeats seed 06's: ordinal 0, window prefix 00a5a6579eb9, native slot 1, object d6a9f218d62f55bf, P1 constant 7 [C10]. A different selection stops the seed before its first forward [N02].
4. Dispositions follow seed 06's plan [C38]: an original repeat that is not bitwise identical stops attribution; a reproducible T3 difference is reported with the results it affects and does not block scoring; a changed-batch result outside the permutation tolerance is investigated before it is interpreted [C33][C29].
- Must fail: a seed-07 request that carries seed 06's checkpoint digest [N04].
- Must fail: a positive selection that differs from seed 06's, which stops before the first forward [N04].

## 2 Seed 07: in-place writeback comparison (CL137)

On the 100 windows of the bound speed list, forward every replacement action of the seed-07 formal ledger once in the in-place form and compare it action by action with the ledger's compacted output, under the permutation tolerance [C27][C29]. Port AutoBot's comparison [C30][C31] to the Wayformer 31-slot inputs, writing the field set that the Wayformer compaction moves. The result is recorded whatever it is, and the main line stays compaction [C27]. Report the largest first-30-frame difference, the largest probability difference, Top-1 changes and actions over tolerance, by slot [N02].
- Must fail: an in-place input that differs from S0 outside the replaced slot [N04].
- Must fail: a window whose replacement count differs from the ledger's [N04].

## 3 Not in this supplement

- The once-off comparison of the 403 tie-order records under the old and new map order, which the plan puts on seed 07 [C03][C32]: its inputs are H5 records, and this supplement opens no H5. I scope it separately [N01].

## 4 Order on the MIG and resources

- Order: 07 controls, then 08 controls, then the seed-07 writeback comparison [N02].
- Admission: seed 06's controls rule, at least 28 GiB free on the MIG [C19][C39], and no CL807 GPU segment on the MIG. A control does not start while a CL807 07 or 08 GPU segment holds the MIG; a CL807 segment that comes due during a control starts after that control exits [N02].
- Reason (my decision): the handoff keeps the GPU order 08 certificate closeout, CL807 07 noise, CL807 08 noise [C02], and records the queue instruction that 08 follows 07 without discretionary postponement [C47]; seed 06's control parent took 3 min 40 s [C20][C21]; the CL807 07 GPU chain follows the 07 CPU gate's merge and S5 comparison [C45]. Run in that gap, or after the 07 chain while the 07 release waits for the owner's signature, a control delays a CL807 segment by at most its own run [N01].
- CPU preparation runs under nice 15 and ionice best-effort level 7, one process at a time; the CL807 CPU-gate shards keep priority, and MTR is recorded as the CL807 dispatch says [C46][N02].
- SSH to 142 through ssh142.py [C37], with a step's commands in one call and status reads at least 15 minutes apart [N02].
- Do not stop or signal any peer process; if admission is not met, report the MIG reading and wait [N02].

## 5 Step 0 and step 1

Step 0: the CLAIMS receipt beside this file ends in RESULT: PASS and records the digest of the bytes received; for each reason above, name any file or observed state that contradicts it; stop on a contradiction backed by a file or raw output [N02].

Step 1, read-only, reported together: MIG memory and process list; the 07 and 08 checkpoint files and digests against their bindings and DELIVERY files [C22][C23][C25][C26]; whether `model_check.json` exists for seeds 07 and 08; that seed 06's control root on 142 is unchanged [C08]; `/tmp3` free space; the seed-07 replacement count on the 100 speed-list windows, from the formal ledger index [N02].

## 6 Plan and delivery

The acceptance plan carries seed 06's rows [C38] for each seed and adds rows for section 2, each with a passing case and a single-field failing case; record its digest before its first run [N02]. Deliver per seed: the dated binding, the positive selection, the LOADED records, the T3 and changed-batch receipts in English with their raw outputs listed by path and digest on 142, the PC copies in the new folder, and actual times; then the section 2 report. Receipts pass the v6 commit gate [N02].

## 7 Stops

- A step 1 digest differs from its bindings or DELIVERY file [N02].
- The diff touches anything other than seed constants and root names [N02].
- A must-fail case passes [N02].
- The positive selection differs from seed 06's [N02].

```access
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
WRITE  | pc  | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\*
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md
READ   | pc  | T5\cl137_inplace_equivalence
READ   | pc  | T5\cl143_t3_supplement\cl143_t3.py
READ   | pc  | T5\cl131_post_seed2_tools\tools\cl131\invariants.py
READ   | pc  | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md
READ   | pc  | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md
READ   | pc  | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\DISPATCH_WAYFORMER_PORTS_AND_T3_RECEIPT_20261205_r2.md
READ   | pc  | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\HANDOFF_CL462_S06_LABEL_FREE_CONTROLS.md
READ   | pc  | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\OWNER_MESSAGE_S06_20261205.txt
READ   | pc  | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py   # the 142 wrapper, executed on the PC [C37]
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints
READ   | 142 | /tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints
READ   | 142 | /tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive
READ   | 142 | /tmp3/thsxw_wf/cl788/full01_20261130_s05/full/input_check
READ   | 142 | /tmp3/thsxw_wf/cl788/controls_s06_20261205_01
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/model_check.json
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/DELIVERY.json
READ   | 142 | /home/thsxw/cl464
WRITE  | 142 | /tmp3/thsxw_wf/cl788/controls_s07_20261207_01
WRITE  | 142 | /tmp3/thsxw_wf/cl788/controls_s08_20261207_01
WRITE  | 142 | /tmp3/thsxw_wf/cl788/cl137wf_s07_20261207_01
WRITE  | 142 | /tmp   # bash here-document temporary file, created and removed by bash
RUN    | 142 | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\controls_s06.py   # seed-bound revisions derived from it run on 142
NOWRITE | 142 | /home/thsxw/cl464/venv310/bin/python   # the interpreter is executed, not written
NOWRITE | 142 | /tmp3/thsxw_wf/cl807   # CL807 gate roots stay as the gate dispatch writes them
NOWRITE | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6   # ledgers and deliveries are read, not written
NOWRITE | 142 | /tmp3/thsxw_wf/cl788/controls_s06_20261205_01   # seed 06's control root stays unchanged
```

```claims
C01 | exec | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\controls_s06.py | 025d306ee671a2381b6ddb9dda11aabad1ab0629d82ccf7cc63896dd23fe73dd
C02 | line | T5\cl788_wayformer_ledger_stage_b\HANDOFF_CL462_CONTINUATION_20261206.md | 7 | contains "GPU order remains 08 certificate closeout, CL807 07 noise, CL807 08 noise"
C03 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 72 | contains "固定置换与改批测试每颗末轮 checkpoint 均做；T3 补查全部未满槽 S0 及名单上全部删除"
C04 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 373 | contains "时点：每个种子的最终 checkpoint 各做一次，在该种子的 dev 打分之前"
C05 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\OWNER_MESSAGE_S06_20261205.txt | 5 | contains "T3 与改批回执齐备后，由 CL812 提交单用途 F3 放行单"
C06 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md | 15 | contains "T3 execution"
C07 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md | 16 | contains "Independent changed-batch"
C08 | sha | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_T3_S06_20261205_r2.md | 27ff26cfda9adc6615c06c5c7b7912a0b7c7f13a6cda7a8ecb3f970d8864d368
C09 | sha | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_CHANGED_BATCH_S06_20261205_r3.md | cbfb98edc0d29f1d3dedf587371e1e8d020aa122b3bc0fe4304174193d3a3e60
C10 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_T3_S06_20261205_r2.md | 33 | contains "ordinal **0**, window prefix **00a5a6579eb9**, native slot **1**, object **d6a9f218d62f55bf**, P1 constant **7**"
C11 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_T3_S06_20261205_r2.md | 45 | contains "A contains 959 underfull native inputs"
C12 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_T3_S06_20261205_r2.md | 46 | contains "B contains all 3100 deletions from the 100 locked speed windows"
C13 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\RECEIPT_T3_S06_20261205_r2.md | 75 | contains "neither fixed permutation nor formal/certificate packing is substituted here"
C14 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 377 | contains "各种子用同一份脚本"
C15 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\controls_s06.py | 105 | contains "seed=20261006"
C16 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\controls_s06.py | 216 | contains "20261006,'cuda:0')"
C17 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\run_controls_parent.py | 33 | contains "PYTHONHASHSEED='20261006'"
C18 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\build_package.py | 15 | contains "seed=20261006"
C19 | output | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\EXECUTION_REQUEST.json | regex "minimum_free_bytes": 30064771072 | exactly 1
C20 | output | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\records\final_01\execution\LAUNCH.json | regex "at": "2026-12-05T20:50:08 | exactly 1
C21 | output | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\records\final_01\execution\TERMINAL.json | regex ^\{"at": "2026-12-05T20:53:48 | exactly 1
C22 | line | T5\cl788_wayformer_ledger_stage_b\PRODUCTION_BINDINGS_CL788.json | 10 | contains "/tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt"
C23 | sha | T5\cl807_wayformer_noise_production\PRODUCTION_BINDINGS_CL788_S08_20261206.json | e05e764a9b7d165f924e4e49dae83ab90702b16825e4e4624e87f3a37f903aa4
C24 | line | T5\cl807_wayformer_noise_production\ACCEPTANCE_PLAN_CL807_S08_GATES_r1.md | 17 | contains "生成 `PRODUCTION_BINDINGS_CL788_S08_20261206.json`"
C25 | sha | T5\cl788_wayformer_ledger_stage_b\records\s08_disposition_142_copies_20261206_02\DELIVERY.json | c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4
C26 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_DELIVERY_20261206.json | cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84
C27 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 97 | contains "各前向一次，与压紧写法的账本逐动作比较，按 A4 的置换容差判读"
C28 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 99 | contains "Wayformer 单独做同一测试"
C29 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "置换／批次翻转≤1e−3 m 且 Top-1 相同"
C30 | sha | T5\cl137_inplace_equivalence\cl137_inplace.py | 9ceabbd741ff71b4543f7b7c218c25ca043391206fb1a5d67173880a0027e669
C31 | sha | T5\cl137_inplace_equivalence\REPORT_CL137.md | 322025ec5684451214b784645d9fdeb9139849f0d0ab784df55921507bd1e5d7
C32 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 385 | contains "新旧 H5 对照只做一次（种子 2）"
C33 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 71 | contains "可重现的 T3 填充差报告受影响结果，仍可打分。T5、置换或改批超差先调查后解释"
C37 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C38 | sha | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\ACCEPTANCE_AND_EXECUTION_PLAN_r4.md | 2cb515e3cd7e0a3a48f00bbd0ecfb17d83c993735bd8fd0cc00476d3e23b107e
C39 | line | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\ACCEPTANCE_AND_EXECUTION_PLAN_r4.md | 44 | contains "Reuse the existing 28 GiB capacity budget"
C41 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\DISPATCH_WAYFORMER_PORTS_AND_T3_RECEIPT_20261205_r2.md | 18 | contains "CL137 writeback belongs at seed 07 label-free checkpoint acceptance"
C42 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C43 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C44 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 9149c9212462bd5504e3aed684e3346a774948622ba016214efcc2cebc6bc36d
C45 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 26 | contains "5. Once the MIG is free (section 5): the chain zero, rehearsal, access"
C46 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 73 | contains "While shards run, an excess over 10% is recorded and does not reduce or stop the shards"
C47 | line | T5\cl788_wayformer_ledger_stage_b\HANDOFF_CL462_CONTINUATION_20261206.md | 21 | contains "08 follows 07 without discretionary postponement"
N01 | nocode | my reading, decision or recommendation; not an assertion about what existing code does
N02 | nocode | a property or instruction for the executor; not an assertion about what existing code does
N04 | nonacceptance | a case in which the executor's own check must fail; the executor derives that check and its plan row from this property, so no plan row exists yet
```
