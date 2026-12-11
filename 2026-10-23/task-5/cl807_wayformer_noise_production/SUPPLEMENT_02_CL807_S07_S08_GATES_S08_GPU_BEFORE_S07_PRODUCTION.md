# CL807 07/08 supplement 02 | seed 08's GPU segment now, before seed 07 production, by the owner's decision

Tier 2 - if this is wrong, seed 08's R/V, rehearsal and access receipts are made on a binding other than seed 08's, or 07 production and 08's GPU segment contend for the MIG; recovered by: the 08 segment writes into the 08 gate root as seed 07's wrote into its own, and can be rerun under the same entry; no production starts, and nothing is sealed, frozen or label-read [N01].
Action: launch [run_cl807_s08.py 0545e0fb… C01] (seed 08's GPU segment: zero, rehearsal, access)
- Recipient: the CL462 continuation session, which holds the MIG launch line [C02], through the owner. This supplements the CL807 07/08 gate dispatch [C03] and supplement 01 [C04]. Language: English.
- Inputs: the owner's decision, recorded word for word [C05][C06]; dispatch section 5 [C07][C08]; seed 07's GPU segment as it ran [C09][C10][C11]; seed 08's merge and S5 result [C12][C13].
- Write targets: `s08_gates_r1` on 142 and the CL807 records folder on the PC, which the dispatch access block already lists [C14].
- Downstream use: seed 08's production RANK and B10 receipts enter seed 08's F3 under CL1001 [C15]; seed 08's production candidate and unsigned release follow under step 6.
- Possible spend: MIG time of the order of seed 07's segment, which started at 02:05:01 and whose eight receipts were read at 05:53 [C09][C11]; no label, truth or sealed read [N01].

Written 2026-12-07 10:23, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active` [C24], reviewer tools v6 r3.

## 0 What the owner changed

The owner changed the order in dispatch lines 29 and 81 [C06]. Line 29 put seed 08's step 5 after 07's production had left the MIG [C16]; line 81 said the same of the GPU segment [C17]. Seed 08's GPU segment now starts at once, by section 5's method and receipt requirements for seed 07 [C06]. The handoff recorded the queue instruction that 08 follows 07 [C18]; this decision of the owner's replaces that order for the 08 GPU segment [N01].

## 1 What runs

1. Seed 08's GPU segment: zero-amplitude R/V, then the positive rehearsal, then access with B10 and RANK, in that order [C07], as seed 07's segment ran [C09][C10]. It uses the seed-08 entry [C01] in `s08_gates_r1`, the registered MIG instance [C08], and the seed-08 process environment from 08's bindings file [C19][C20]. Derive the 08 starter from seed 07's starter [C10] by seed and root replacements alone, and deliver the diff [N02].
2. Start condition, unchanged from section 5: no live certificate launch of seeds 06, 07 or 08, and no process of another job on the MIG [C21]. Seed 08's merge exited 0 and its S5 comparison passed [C12][C13].
3. Confirm the start with the first status reading or the first receipt; then continue seed 07's step 6 under the owner's step 6 rulings [C22]. The two tasks do not write the same place on 142 at the same time [C06].
4. Receipts: the eight gate receipts, rehearsal and production scope for R, V, B10 and RANK, each with status pass, read back as seed 07's were [C11]. A receipt whose status is not pass is a stop item of the dispatch [C23].
5. No pre-emption: if the owner signs 07's release before 08's segment ends, 07 production takes the MIG after 08's segment ends, and 08's segment is not interrupted [C06].
6. When 08's segment ends and 07's release is still unsigned, the MIG stays free. Seed 08's production candidate is prepared under step 6 separately, and 08 production does not start without its own signed release [C06].
7. MTR is recorded as section 4 says, without action [C06][C17].
8. Supplement 01's controls, if they have been forwarded: a control does not start while 08's segment holds the MIG [C04][C25].
9. If 08's segment was already started on the owner's message before this supplement arrived, this supplement binds that start: do not restart it, and deliver its start record [N02].

## 2 Step 0 and delivery

Step 0: the CLAIMS receipt beside this file ends in RESULT: PASS and records the digest of the bytes received; for each reason above, name any file or observed state that contradicts it; stop on a contradiction backed by a file or raw output [N02].

Deliver for seed 08's GPU segment: the start record with its preflight, the first status reading, the starter diff, each phase's exit, the read-back of the eight receipts, the MTR readings and the actual times, in one report [N02].

## 3 Stops

- The dispatch's stop items, among them a receipt that is not pass and another job's process on the MIG at the R/V start [C23][C26].
- A write by the step 6 work into `s08_gates_r1`, or by the 08 segment into `s07_production_prep_r1` [N02].

```access
READ   | pc  | T5\cl807_wayformer_noise_production
WRITE  | pc  | T5\cl807_wayformer_noise_production\records\*
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py   # the 142 wrapper, executed on the PC
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/cl807
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6
READ   | 142 | /tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/daemon_state.json
READ   | 142 | /tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints
READ   | 142 | /home/thsxw/cl464
READ   | 142 | /tmp3/thsxw_mtr_formal/runs   # MTR timing for section 4 records; MTR checkpoints are not opened
WRITE  | 142 | /tmp3/thsxw_wf/cl807/s08_gates_r1
WRITE  | 142 | /tmp   # bash here-document temporary file, created and removed by bash
RUN    | 142 | T5\cl807_wayformer_noise_production\code\run_cl807_s08.py
NOWRITE | 142 | /home/thsxw/cl464/venv310/bin/python   # the interpreter is executed, not written
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/s07_gates_r1   # seed 07's gate root stays as its segment left it
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/r4_scopefix_a03
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/production_s20261006_r1
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/production_s20261007_r1   # 07 production starts on its signed release, not here
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/production_s20261008_r1   # 08 production starts on its own signed release, not here
NOWRITE | 142 | /tmp3/thsxw_wf/cl788
NOWRITE | 142 | /tmp3/thsxw_mtr_formal
```

```claims
C01 | exec | T5\cl807_wayformer_noise_production\code\run_cl807_s08.py | 0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741
C02 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 7 | contains "it holds the MIG launch line"
C03 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C04 | sha | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 8908f3d6d5f513e3b842aaf2301691359252c1cdb63ef35429f63be809e3ebe7
C05 | sha | T5\cl807_wayformer_noise_production\records\OWNER_DECISION_S08_GPU_BEFORE_S07_PRODUCTION_20261207.txt | 91e1b9f40c0a7c44917732327287370a7804ff101ef8d6b05f827dcb4bc09c3f
C06 | ruling | T5\cl807_wayformer_noise_production\records\OWNER_DECISION_S08_GPU_BEFORE_S07_PRODUCTION_20261207.txt | 2 | contains "负责人决定改派发 46d78c38 第 29、81 行的次序"
C07 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 78 | contains "phases zero, rehearsal and access in that order"
C08 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 16 | contains "MIG_UUID = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'"
C09 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_GPU_CHAIN_START_RAW.txt | regex CL807_S07_GPU_CHAIN_STARTED \{"at": "2026-12-07T02:05:01 | exactly 1
C10 | sha | T5\cl807_wayformer_noise_production\records\start_s07_gpu_chain_142.sh | 1534bf0b5d9314db4fc378c8b678af916a46a926b64882068fd140f07546bafa
C11 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_GPU_RECEIPTS_RAW.txt | regex CL807_S07_GPU_RECEIPTS total=8 not_pass_or_mismatch=0 | exactly 1
C12 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_MERGE_STATUS_01_RAW.txt | regex ^=== merge.exit: 0 | exactly 1
C13 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_MERGE_STATUS_01_RAW.txt | regex ^S5_RESULT PASS | exactly 1
C14 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 140 | contains "/tmp3/thsxw_wf/cl807/s08_gates_r1"
C15 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 9149c9212462bd5504e3aed684e3346a774948622ba016214efcc2cebc6bc36d
C16 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 29 | contains "step 5 after 07's production has left the MIG"
C17 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 81 | contains "MTR: recorded as in section 4. Seed 08's GPU segment starts after seed 07's production has left the MIG"
C18 | line | T5\cl788_wayformer_ledger_stage_b\HANDOFF_CL462_CONTINUATION_20261206.md | 21 | contains "08 follows 07 without discretionary postponement"
C19 | sha | T5\cl807_wayformer_noise_production\PRODUCTION_BINDINGS_CL788_S08_20261206.json | e05e764a9b7d165f924e4e49dae83ab90702b16825e4e4624e87f3a37f903aa4
C20 | line | T5\cl807_wayformer_noise_production\PRODUCTION_BINDINGS_CL788_S08_20261206.json | 333 | contains "20261008"
C21 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 79 | contains "finds no live certificate launch, parallel or serial, of seeds 06, 07 or 08"
C22 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_STEP6_20261207.txt | 8df8ccb8eeadd0015a3d162d2b7f3bac750f1c8e3cd34340889d797f1143c309
C23 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 112 | contains "A gate receipt whose status is not"
C24 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C25 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 42 | contains "A control does not start while a CL807 07 or 08 GPU segment holds the MIG"
C26 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 113 | contains "A process of another job on the MIG at the R/V start."
N01 | nocode | my reading, decision or recommendation; not an assertion about what existing code does
N02 | nocode | a property or instruction for the executor; not an assertion about what existing code does
```
