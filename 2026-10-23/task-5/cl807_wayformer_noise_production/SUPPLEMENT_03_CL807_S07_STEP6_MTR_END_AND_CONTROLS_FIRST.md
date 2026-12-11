# CL807 seed 07 step 6, supplement 03 | release r2: production continues past the normal end of the bound MTR run; the 07 and 08 controls run before 07 production

Tier 2 - if this is wrong, seed 07 production stops when MTR run bb2dada5 finishes, about half a day into production and at night, or stops watching MTR while MTR still trains; or the 07 and 08 F3 documents wait about a day and a half for their control receipts; recovered by: this supplement launches nothing, the revision is confined to the MTR control module and staged in a new folder beside r1, and r2 returns through one reviewer gate and the owner's signature before any production start.
Action: run [C01]

Written 2026-12-07 11:14, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 r3 [C02].
Recipient: CL462 接续, which holds the MIG launch line, through the owner. Forwarding this supplement signs the two owner decisions in section 0. It supplements dispatch 46d78c38 section 6 [C03] and the owner's step-6 rulings [C04], and answers the step-6 delivery [C05] and its release r1 [C06].

- Inputs: r1 and its staged files [C06][C07]; the MTR entry's PC copy, read for its end record [C08]. Write targets: `records\s07_production_prep_r2` on the PC and `/tmp3/thsxw_wf/cl807/s07_production_prep_r2` on 142, both new; supplement 01's control roots as supplement 01 names them [C09]. Downstream use: the owner signs r2 in place of r1. Possible spend: executor work while seed 08's GPU segment holds the MIG; for the controls, minutes of MIG per seed at seed 06's time [C10][C11]. No label, truth or sealed read [N01].

## 0 Owner decisions signed by forwarding

1. **MTR end.** Seed 07 production continues past the normal end of MTR run bb2dada56e5546769cbf5c08950e2de9: once that run's own `run_end_record.json` exists, production stops watching MTR for the rest of the run and records the end; until then every MTR check acts as it does in r1 [N01]. r2 is staged in a new folder `s07_production_prep_r2`, with one upload and one plan check on 142 as for r1 [N01]. Reason: section 1. Rejected alternative: sign r1 unchanged; production then stops when MTR ends, and the remaining shares need this same change plus a continuation authorization, with the MIG idle in between [N03].
2. **Controls first at 08's exit.** When seed 08's GPU segment exits, supplement 01's T3 and changed-batch controls for seeds 07 and 08 run on the MIG before 07 production, and 07 production follows them. For this one gap this replaces supplement 02 item 5's order [C12] and the owner's words that 07 production takes the MIG once 08's segment ends [C13]. The CL137 writeback comparison keeps its place after the two controls in supplement 01, so it runs after 07 production [N01]. Reason: the 07 and 08 F3 documents wait on these control receipts [C14]; seed 06's control parent ran from 20:50:08 to 20:53:48 [C10][C11]; seed 06's production took about 22 h for 11 of its 20 shares [C15][C16][C17]. Rejected alternative: production first; the controls, and with them both F3 documents, would then wait for the whole production run [N03].

## 1 Why the MTR change

- The bound MTR run targets 40 epochs [C18]. Its timing stream was in epoch 35 at 10:45:51 [C19][C20], and seed 06's readings put the epoch period near 2.9 h [C21]. So it ends around midnight to early morning of 12-08, by my estimate [N03]. Seed 07 production starts after 08's segment and the controls, and at seed 06's pace it runs well past that time [C15][C16][C17][N03].
- Every 2 s, the share's monitor calls the binding's process check and the guard's freshness check [C22]. A timing stream silent for over 60 s raises `training timing stream went stale` [C23], and the monitor then ends the share with exit 75 [C24][C25]. Each share start checks the bound process again [C26][C27]. When MTR finishes, its process exits and its stream stops, so the share in flight ends and no later share can start. Seed 06's first production run stopped with the same message on 12-04 [C28].
- At a normal end, the MTR entry writes `run_end_record.json` in its run directory, naming the run_id and the terminal state [C29]. The PC copy read for this has the producer digest that r1's MTR binding names [C08][C30].

## 2 Release r2

Properties. The executor writes the checks, each with one case that passes and one single-field violation that fails, in an acceptance plan whose digest is recorded before its first run [N02].
- **M1 end handling.** With `<output>/runs/<run_id>/run_end_record.json` present for the bound run_id, no production operation (parent, share, manifest) ends or refuses because the bound process has exited or its timing stream has stopped [N01]. The share in flight continues; later shares skip the MTR process and sample checks; each writes the end record's path and SHA-256 into its MTR receipt [N01]. Must fail: the process gone and the stream stale with no end record, which ends or refuses as in r1 [N04]. Must fail: an end record naming another run_id [N04].
- **M2 unchanged before the end.** Before that record exists, the process identity check, the 60-second freshness rule, record-only excess and the parent's baseline capture act as in r1 [N01]. Must fail: a stale stream with the process alive and no end record, which ends the share with exit 75 [N04].
- **M3 scope.** Code changes sit in the MTR control module, plus the r2 folder constants that the owner's ruling 2 already covers [C04]. The share computation and noise drawing stay AST-identical to seed 06's, and the AST check lists every change [N01].
- **M4 stubs.** The end branch runs in real mode alone, so exercise it on the PC with a stub process, GPU listing, timing file and end record, in three cases: an end record that appears during a share; a share that starts after the end; no end record [N02].
- **Staging.** r1's folder is not written [N01]. The NAS module, NAS binding and MTR binding change in their folder fields alone. If the MTR process has changed since the 10:45:51 reading, rebuild the MTR binding with r1's read-only query and report [C20][N02]. Release r2 carries r1's fields with the new paths and digests and status `DRAFT_NOT_RELEASED`, and its MTR statement says what happens at MTR's end [N01].
- **Checks.** r1's template-check cases and one plan check on 142, as for r1 [C31][C32].
- **Residual risk, to report and not to fix.** If MTR's last checkpoint save leaves its stream silent for over 60 s before the end record appears, the share in flight still ends. The remaining shares then resume with no further code change, under an authorization the owner gives at that time [N03].

## 3 Controls at 08's exit

- Prepare supplement 01's packages for seeds 07 and 08 now, on CPU, while 08's segment holds the MIG. That work writes supplement 01's roots, not `s08_gates_r1` [C09][N02].
- At 08's exit, run the 07 control, then the 08 control, each under supplement 01's admission [C33]; then 07 production, once r2 is signed [N02].
- A control that fails its own checks is handled under supplement 01 and does not hold 07 production [N02].

## 4 Delivery

Deliver the r1-to-r2 diff, the AST output, the stub output, the template-check and plan-check outputs, the plan and its digest, and the actual times. The reviewer gates the difference from r1 once; then the owner signs r2 [N02].

Not opened: labels, truth, sealed payloads, the CL807 window `.json` and `.npz` prediction files of any seed, MTR checkpoints [N01].

```access
READ   | pc  | T5\cl807_wayformer_noise_production
WRITE  | pc  | T5\cl807_wayformer_noise_production\*
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/cl807
READ   | 142 | /home/thsxw/labdrive_home/wayformer_cl807
READ   | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
WRITE  | 142 | /tmp3/thsxw_wf/cl807/s07_production_prep_r2
RUN    | 142 | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\run_cl807_production_nas_r4.py
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/s07_production_prep_r1
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/production_s20261007_r1
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/s07_gates_r1
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/s08_gates_r1
NOWRITE | 142 | /tmp3/thsxw_mtr_formal
```

The RUN line names r1's entry for the plan check of section 2; r2's copy of it runs under the same line once the delivery shows it byte-identical or lists its diff [N01]. Supplement 01's own access block governs the control work of section 3 [C09][N01].

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C03 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C04 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_STEP6_20261207.txt | 8df8ccb8eeadd0015a3d162d2b7f3bac750f1c8e3cd34340889d797f1143c309
C05 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_S07_GATES_AND_STEP6_PREP_20261207.md | 5c74f268a5a057d493ce0ca7c63461cda4b6b0ba718be40a7266f3fb36930f20
C06 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json | 89467f63bcb682b77790792fca255783ecc21e5fb1bb21bc9a17008b1a70c1fa
C07 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\PREP_SHA256.txt | 4a13f2a1ad1f1a337f8b1d326ad25415141186b1e3c148e886d19618f7a397b1
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C09 | sha | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 8908f3d6d5f513e3b842aaf2301691359252c1cdb63ef35429f63be809e3ebe7
C10 | output | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\records\final_01\execution\LAUNCH.json | regex "at": "2026-12-05T20:50:08 | exactly 1
C11 | output | T5\cl788_wayformer_ledger_stage_b\s06_controls_20261205\records\final_01\execution\TERMINAL.json | regex ^\{"at": "2026-12-05T20:53:48 | exactly 1
C12 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_02_CL807_S07_S08_GATES_S08_GPU_BEFORE_S07_PRODUCTION.md | 23 | contains "07 production takes the MIG after 08's segment ends"
C13 | line | T5\cl807_wayformer_noise_production\records\OWNER_DECISION_S08_GPU_BEFORE_S07_PRODUCTION_20261207.txt | 3 | contains "07 生产等 08 这一段跑完再接 MIG"
C14 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 16 | contains "so their F3 documents wait on these receipts"
C15 | line | T5\cl807_wayformer_noise_production\REPORT_S06_MEMORY_RESUME_V5_DELIVERY_20261204.md | 12 | contains "15:26:55.159"
C16 | line | T5\cl807_wayformer_noise_production\REPORT_S06_FINAL_MANIFEST_COMPLETE_20261205.md | 15 | contains "13:31:15.709"
C17 | line | T5\cl807_wayformer_noise_production\REPORT_S06_FINAL_MANIFEST_COMPLETE_20261205.md | 21 | contains "控制器实际接回的 11 份退出码均为 0"
C18 | line | T5\cl807_wayformer_noise_production\REPORT_S06_MTR_STATUS_20261204_2024.md | 18 | contains "实际配置目标 40 轮"
C19 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_MTR_IDENTITY_RAW.txt | regex "end_epoch": 35 | exactly 1
C20 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_MTR_IDENTITY_RAW.txt | regex ^CL807_S07_MTR_IDENTITY \{"at": "2026-12-07T10:45:51 | exactly 1
C21 | line | T5\cl807_wayformer_noise_production\REPORT_S06_MTR_STATUS_ETA_20261205_01.md | 26 | contains "2.911 小时/epoch"
C22 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\cl807_mtr_record_r4.py | 114 | contains "monitor.observed=record_only_observer(original_observed,lambda:identity(doc,False))"
C23 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 168 | contains "raise ValueError('training timing stream went stale')"
C24 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 179 | contains "self.abort(f'timing monitor failed"
C25 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 190 | contains "os._exit(75)"
C26 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\cl807_mtr_record_r4.py | 108 | contains "identity(doc)"
C27 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\cl807_mtr_record_r4.py | 48 | contains "protected MTR process identity changed"
C28 | line | T5\cl807_wayformer_noise_production\REPORT_S06_STATUS_STOP_20261204_01.md | 21 | contains "timing monitor failed: ValueError: training timing stream went stale"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 785 | contains "run_end_record.json"
C30 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\MTR_WATCH_BINDING_S07_RECORD_r1.json | 34 | contains "1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0"
C31 | sha | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S07_LOCAL_OUTPUT.txt | decaa9c9e4b465995e1d752cd9726924f6a7a349899fc78391171074f92f6542
C32 | sha | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_PLAN_CHECK_RAW.txt | b32718d8667385c83feed0e70fd10ff174b95c29149413b921fcafd09aff78fd
C33 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 42 | contains "at least 28 GiB free on the MIG"
N01 | nocode | a requirement on the executor or a statement of scope, not an assertion about what existing code does
N02 | nocode | a step for the executor
N03 | nocode | a judgement or estimate of the reviewer's, with its basis stated on the same line
N04 | nonacceptance | names must-fail cases the executor writes into its own acceptance plan
```
