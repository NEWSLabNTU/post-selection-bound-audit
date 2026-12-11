# Gate: CL807 seed 07 step 6, release r2 (MTR end handling)

Tier 2 - if this gate is wrong, the owner signs a release whose MTR control stops 07 production at MTR's normal end, stops watching MTR while MTR still trains, or lets the continuation refuse after MTR's end; recovered by: this gate launches nothing, r1 and r2 sit in separate folders, and a signed release is not used until its parent starts.
Action: none

Written 2026-12-07 13:10, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 r3 [C01]. Delivery: report [C02] and release r2 [C03], from CL462 接续 under supplement 03 [C04], the owner's decisions on it [C05] and the owner's rulings of 11:03 [C06]. The owner's request for this gate [C07].

## Verdict

- r2 conforms to supplement 03 section 2 as the owner signed it; every row of the table below holds [N01].
- The owner's question: the continuation wrapper staged with r2 is r1's bytes, and once the bound run's end record exists, nothing on the wrapper's path checks the MTR process or its timing stream (rows 9 and 10) [C08][C09][N01].
- Report section 5 asked how the residual risk's continuation is authorized; the owner answers with a sentence in the approval record and no r3 [C10]. The entry binds the approval record by path and digest [C11][C12][N01].
- r2 can go to the owner for signature [N02].

## Check table

| # | Item | Source | Result |
|---|---|---|---|
| 1 | Delivered digests | report and release recomputed on the PC [C02][C03]; the report's receipt holds the filled digest and ends PASS [C13][C14] | match |
| 2 | Plan digest before the first run | recorded 12:16:48 [C15]; the first tool run, Q1, started 12:16:58 [C16] | recorded before |
| 3 | Staged files against r1 | five files byte-identical, entry, wrapper and admission among them [C17]; NAS module line 7 [C18]; NAS binding in one key [C19]; release in three keys [C20] | inside supplement 03 M3 and Staging [C21][C22] |
| 4 | MTR module changes | the AST output lists every top-level change; identity unchanged; capture_live and validate_live carry r1's bodies [C23][C24][C25] | as declared |
| 5 | End record path and fields | the module reads `<output>/runs/<run_id>/run_end_record.json` and refuses unless schema, run_id, terminal state and run_identity name the bound run [C26][C27][C28]; the trainer writes that file in its run directory with those fields, run_identity being the root_id it also writes into run_start [C29][C30][C31][C32][C33][C34]; the binding's output, root_id and timing path agree with that layout [C35][C36][C37] | consistent |
| 6 | The bound run writes an end record | the trainer writes it through its formal branch [C38][C39]; the formal branch means run_phase formal with an application bound [C40]; a0002's config, whose digest the binding names, has an application, run_phase formal and 40 epochs [C41][C42][C43][C44][C45]; the formal branch runs to 40 epochs [C46][C47] | a normal end of a0002 writes the record |
| 7 | M1, share in flight | the guard's monitor thread calls the instance's observed every poll and aborts on any exception [C48][C49]; r2 wraps observed so that, once the record exists, it writes `<receipt>.mtr_end.json` and returns False from then on [C50][C51][C52]; the guard's exit calls observed when its baseline is set, and in this branch that is r2's wrapper [C53] | no abort after the record |
| 8 | M1, share or parent after the end | with the record present, gpu_context skips identity, the sample check and the monitor thread, and writes the record into the MTR receipt [C54][C55][C56]; the guard sets its own baseline to None at enter and fills it while the Wayformer third seed runs, so in this branch its exit does not observe [C57][C58][C53]; capture returns the end form, and the parent's restart path calls validate_sample, which returns the end form [C59][C60][C61][C62] | no MTR refusal |
| 9 | Continuation wrapper bytes | r1 and r2 copies hash to the same digest on the PC [C08][C09]; the AST output says byte-identical [C63]; the 142 copy checks OK in P1 [C64] | r1's bytes |
| 10 | Continuation wrapper after the end | the wrapper checks the continuation file, the release against the destination's copy, the baseline digest and the entry, then runs the entry's share op in-process [C65][C66][C67][C68][C69]; the wrapper itself makes no MTR call [N01]; the share op checks the MTR module and binding as files and reaches MTR process checks through gpu_context alone [C70][C71][C72][C73][C74] | with the record present, row 8 applies |
| 11 | M2 before the end | T1: live baseline admitted with a ratio, no abort; T2: stale stream, process alive, no record, ends with 75 [C75][C76] | as r1 |
| 12 | M1 refusal cases | T3 and T3b (process gone, stream stale, no record) and T6 and T7 (record naming another run) refuse or end with 75 [C75] | hold |
| 13 | M4 stubs | T4, T5 and T8 pass [C75]; the stub test replaces the guard's enter and exit with its own context [C77][C78]; rows 7 and 8 cover the real exit by reading | covered |
| 14 | S1 r1 test 8 of 9 | T1 failed on the test's own premise (no rows after the baseline, ratio None) [C79]; r2b adds a 1 s wait and a docstring line [C80], logged before its first run [C81] | own tool defect, fixed and rerun |
| 15 | Release statements | MTR end handling with the residual-risk sentence [C82][C83]; continuation per ruling 4 and the 12:05 words [C84][C85][C86]; order 07 control, 08 control, CL137 comparison, then 07 production [C87][C88][C89] | match the owner's words |
| 16 | Template and plan checks | template check 1 pass, 7 refused [C90]; P1 12 digests OK, plan pass, no writes, production absent before and after [C91][C92][C93]; four result lines equal r1's [C94] | hold |

## Notes for the owner and the executor

- Scope of the confirmation: it holds once the end record exists. If MTR dies without an end record, every share start refuses in r2 as in r1, the continuation included, until the MTR binding is rebuilt [C75][N01]. Report section 5 says the same [C95].
- The owner's sentence for the approval record covers a share ended by a stale stream before the record appears [C10]. When the continuation then runs, either the record exists (row 8) or MTR still trains and r1's checks run against the fixed baseline [N01].
- After the end, 07 production watches no MTR run, a later job on the MTR card included, as decision 1 provides [C96][N01].
- For the continuation file: its entry is the r2 folder's entry, because the entry checks the MTR and NAS modules beside it against release r2 and refuses otherwise [C70][C71][C97]; its release is the signed release that the parent copies into the destination [C66][N02].
- Not verified: the PC copy of the trainer's entry_config (e2c900f0) is the copy that runs a0002; the trainer's own digest matches the binding [C98][C99][N01].
- My own record: supplement 03 line 20 said the MTR entry writes the end record at a normal end; I had not then checked that this happens through the formal branch. Row 6 checks it for a0002, and it holds [C100][N01].
- Report disclosures (section 7) accepted: the empty heredoc ran nothing; the sftp ls line failed after df printed; tool edits came before the plan digest; the refused first draft is kept [C02][N01].

## Reading

- Read in full: the report; the plan; the r1-to-r2 diff; the r2 MTR module; the continuation wrapper; the memory admission module; the production entry; the MTR binding; the build, rerun, AST, template, both stub-test, compare, plan-digest, plan-claims and run-log outputs; the owner's 12:05 decisions and 11:03 rulings; the r2b stub test and its diff from r2; `cl807_gpu_admission.py`; the diff script [N01].
- Read in part: the guard `gpu_rehearsal_r4.py` lines 100-235; the MTR trainer lines 540-552 and 700-795; entry_config lines 30-36 and 551-553; the a0002 config lines 261-264, 315-318 and 367-370; the MTR identity and plan-check raw outputs (every line, cut at 300-400 characters); the upload raw tail; the report receipt tail; supplement 03 lines 8-40; the a0002 handoff [N01].
- Closed by role, not read: the build, AST and template-check tool scripts; the upload batch; the plan-check script; the df raw. Their outputs were read [N01].
- TALLY, fixed rule (lowest SHA-256): the report's lowest-digest tooling row, the diff script 3804eb84, read in full and consistent with the diff output; my incidental closure with the lowest digest, the MTR trainer 1bfdeee0, read at lines 700-750 beyond its end path, where the formal branch returns through `_formal_end` [C39][N01].

```claims
C01 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C02 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_S07_RELEASE_R2_MTR_END_20261207.md | 4f78d4236349ea755379952b9a6e8eb79c5aa074b01a9496d341fe170bba6790
C03 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 5569ad7d1aa4566a3ee9523fdeface2364fd87c609158d4c559e462e3e174308
C04 | sha | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 041beb1fa8d11333c66b234fdf33ecb78657741965eb4e473cf7f3f9ccc70cf4
C05 | sha | T5\cl807_wayformer_noise_production\records\OWNER_DECISIONS_S07_SUPP03_20261207_1205.txt | 8d0909a572d14cb956f2e538aac45c8a6fd84c06cc4218ad979a07385196b6f9
C06 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C07 | line | T5\cl807_wayformer_noise_production\OWNER_REQUEST_S07_R2_GATE_AND_PLACEBO_RATIO_20261207_REVIEWER_COPY.txt | 6 | contains "续跑包装是 r1 的原字节，它在 MTR 已结束、结束记录已存在时不会因 MTR 检查而拒绝"
C08 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_resume_memory_v5.py | b950112a8ddbb647c97f3714f54aa47a6036867a5325f98e6e57bc241ab42408
C09 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\run_cl807_resume_memory_v5.py | b950112a8ddbb647c97f3714f54aa47a6036867a5325f98e6e57bc241ab42408
C10 | line | T5\cl807_wayformer_noise_production\OWNER_REQUEST_S07_R2_GATE_AND_PLACEBO_RATIO_20261207_REVIEWER_COPY.txt | 5 | contains "我签 r2 时会在批准记录里写这一句，不出 r3"
C11 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_production_nas_r4.py | 125 | contains "need(SOURCE.parent in approval.resolve().parents,'approval record outside task root')"
C12 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_production_nas_r4.py | 126 | contains "need(file_sha(approval)==doc['approval_record_sha256'],'approval record bytes differ')"
C13 | output | T5\cl807_wayformer_noise_production\CLAIMS_REPORT_CL807_S07_RELEASE_R2_MTR_END_20261207_2.txt | regex ^draft sha256 after fill: 4f78d4236349ea755379952b9a6e8eb79c5aa074b01a9496d341fe170bba6790 | exactly 1
C14 | output | T5\cl807_wayformer_noise_production\CLAIMS_REPORT_CL807_S07_RELEASE_R2_MTR_END_20261207_2.txt | regex ^RESULT: PASS | exactly 1
C15 | output | T5\cl807_wayformer_noise_production\records\PLAN_DIGEST_RECORD_S07_PREP_r2.txt | regex recorded 2026-12-07 12:16:48 before the first run of any tool it names | exactly 1
C16 | line | T5\cl807_wayformer_noise_production\records\RUN_LOG_S07_PREP_r2.md | 4 | contains "12:16:58-12:16:59 Q1 #2273"
C17 | output | T5\cl807_wayformer_noise_production\records\DIFF_S07_PREP_R1_R2.txt | regex ^=== .*: IDENTICAL [0-9a-f]{64} | exactly 5
C18 | line | T5\cl807_wayformer_noise_production\records\DIFF_S07_PREP_R1_R2.txt | 10 | contains "+PREP=Path('/tmp3/thsxw_wf/cl807/s07_production_prep_r2')"
C19 | output | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_R2_OUTPUT.txt | regex ^NAS_BINDING_CHANGED_KEYS \['copy_receipt_path'\] | exactly 1
C20 | output | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_R2_OUTPUT.txt | regex ^RELEASE_R2_CHANGED_KEYS \['nas_input', 'statements', 'training_control'\] | exactly 1
C21 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 27 | contains "Code changes sit in the MTR control module"
C22 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 29 | contains "The NAS module, NAS binding and MTR binding change in their folder fields alone"
C23 | output | T5\cl807_wayformer_noise_production\records\CHECK_S07_PREP_R2_AST_OUTPUT.txt | regex MTR_TOP identity unchanged | exactly 1
C24 | output | T5\cl807_wayformer_noise_production\records\CHECK_S07_PREP_R2_AST_OUTPUT.txt | regex MTR_TOP capture_live r1 capture renamed, body identical | exactly 1
C25 | output | T5\cl807_wayformer_noise_production\records\CHECK_S07_PREP_R2_AST_OUTPUT.txt | regex MTR_TOP validate_live r1 validate_sample renamed, body identical | exactly 1
C26 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 67 | contains "path=Path(doc['output'])/'runs'/doc['run_id']/'run_end_record.json'"
C27 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 84 | contains "rec.get('schema')!=END_SCHEMA or rec.get('run_id')!=doc['run_id'] or rec.get('terminal_state') not in END_STATES"
C28 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 85 | contains "rec.get('run_identity')!=doc['run_start_identity']['root_id']"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 548 | contains "run_dir = os.path.join(output, 'runs', run_id)"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 785 | contains "files.write_new(os.path.join(run_dir, 'run_end_record.json')"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 779 | contains "'schema': 'cl99-run-end-record-v1', 'terminal_state': state_name"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 781 | contains "'run_id': run_id, 'branch_id': branch_id, 'run_identity': root_id"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 546 | contains "root_id = values['run_identity']"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 685 | contains "'kind': 'run_start', 'schema': 'cl94-run-lineage-v2', 'run_id': run_id, 'root_id': root_id"
C35 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\MTR_WATCH_BINDING_S07_RECORD_r1.json | 30 | contains "/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002"
C36 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\MTR_WATCH_BINDING_S07_RECORD_r1.json | 50 | contains "cl829-mtr-nuplan-s20261006-a0002"
C37 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\MTR_WATCH_BINDING_S07_RECORD_r1.json | 57 | contains "cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9/timing_rank0.jsonl"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 693 | contains "formal = entry_config.is_formal_branch(values)"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 744 | contains "return _formal_end(values, files, guard, state, events, ctx, lineage_path, run_id, branch_id, root_id, run_dir, max_epochs)"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\entry_config.py | 553 | contains "return values.get('run_phase') == 'formal' and isinstance(values.get('formal_run_application'), dict)"
C41 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\formal_06\recovery_a0002\MTR_NUPLAN_S20261006_NAS_A0002.json | 844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24
C42 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\MTR_WATCH_BINDING_S07_RECORD_r1.json | 26 | contains "844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24"
C43 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\formal_06\recovery_a0002\MTR_NUPLAN_S20261006_NAS_A0002.json | 263 | contains "/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/application_s06_a0002.json"
C44 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\formal_06\recovery_a0002\MTR_NUPLAN_S20261006_NAS_A0002.json | 368 | contains "formal"
C45 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\formal_06\recovery_a0002\MTR_NUPLAN_S20261006_NAS_A0002.json | 316 | contains ": 40"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\entry_config.py | 30 | contains "FIXED_MAX_EPOCHS = 40"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 696 | contains "the formal branch runs to %d epochs"
C48 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 177 | contains "exceeded = self.observed()"
C49 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 179 | contains "self.abort(f'timing monitor failed"
C50 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 181 | contains "monitor.observed=end_aware_observer(record_only_observer("
C51 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 151 | contains "if 'end' in state:return False"
C52 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 155 | contains "json_new(receipt.with_suffix('.mtr_end.json')"
C53 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 214 | contains "exceeded = self.baseline is not None and self.observed()"
C54 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 171 | contains "_,end=unless_ended(doc,lambda:identity(doc))"
C55 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 174 | contains "live,end=unless_ended(doc,lambda:validate_live(doc,base))"
C56 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 192 | contains "mtr_checks='skipped: the bound MTR run has its end record'"
C57 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 137 | contains "self.baseline = None"
C58 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 139 | contains "if train.get('state') == 'running':"
C59 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 112 | contains "value,end=unless_ended(doc,lambda:capture_live(doc))"
C60 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 115 | contains "baseline=None,mtr_end=end)"
C61 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_production_nas_r4.py | 145 | contains "control.validate_sample(protected,fixed)"
C62 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 128 | contains "return value if end is None else (dict(mtr_end=end),None,False)"
C63 | output | T5\cl807_wayformer_noise_production\records\CHECK_S07_PREP_R2_AST_OUTPUT.txt | regex ^R2_AST_CASE run_cl807_resume_memory_v5.py OK byte_identical_to_r1 True | exactly 1
C64 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt | regex s07_production_prep_r2/run_cl807_resume_memory_v5.py: OK | exactly 1
C65 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_resume_memory_v5.py | 19 | contains "('cl807-continuation-v5',20261007,own,'owner_authorized')"
C66 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_resume_memory_v5.py | 23 | contains "(target/'PRODUCTION_RELEASE.json').read_bytes()!=raw"
C67 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_resume_memory_v5.py | 24 | contains "verified(target/'records/MTR_BASELINE.json',cfg['fixed_baseline_sha256'])"
C68 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_resume_memory_v5.py | 57 | contains "sys.argv=[str(entry),str(oldrelease),cfg['prediction_release_sha256'],args.op,*args.share]"
C69 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_resume_memory_v5.py | 58 | contains "runpy.run_path(str(entry),run_name='__main__')"
C70 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_production_nas_r4.py | 46 | contains "control_path=Path(__file__).with_name('cl807_mtr_record_r4.py')"
C71 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_production_nas_r4.py | 48 | contains "raise ValueError('training control module SHA differs')"
C72 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_production_nas_r4.py | 51 | contains "control.capture(protected) if args.op=='parent' else None"
C73 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mtr_record_r4.py | 41 | contains "if path.parent!=SOURCE.parent/'s07_production_prep_r2':raise ValueError('MTR binding path outside preparation')"
C74 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_production_nas_r4.py | 81 | contains "return control.gpu_context(self,purpose)"
C75 | output | T5\cl807_wayformer_noise_production\records\TEST_S07_MTR_END_R2B_OUTPUT.txt | regex ^SUMMARY 9/9 | exactly 1
C76 | output | T5\cl807_wayformer_noise_production\records\TEST_S07_MTR_END_R2B_OUTPUT.txt | regex ^PASS T2 M2 .*training timing stream went stale | exactly 1
C77 | line | T5\cl807_wayformer_noise_production\records\s07_prep_tools_r2\test_s07_mtr_end_r2b.py | 89 | contains "def guarded(purpose, work):"
C78 | line | T5\cl807_wayformer_noise_production\records\s07_prep_tools_r2\test_s07_mtr_end_r2b.py | 90 | contains "mon = Monitor(work / 'records' / (purpose + '.gpu.json'))"
C79 | output | T5\cl807_wayformer_noise_production\records\TEST_S07_MTR_END_R2_OUTPUT.txt | regex ^FAIL T1 | exactly 1
C80 | line | T5\cl807_wayformer_noise_production\records\s07_prep_tools_r2\test_s07_mtr_end_r2b.py | 210 | contains "time.sleep(1.0)  # r2b"
C81 | line | T5\cl807_wayformer_noise_production\records\RUN_LOG_S07_PREP_r2.md | 9 | contains "adds a 1 s wait in T1 only, before its first run"
C82 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 124 | contains "production stops watching MTR for the rest of the run"
C83 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 124 | contains "Residual risk, reported and not fixed (supplement 03 section 2)"
C84 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 125 | contains "the continuation file is authorized together with the release the owner signs, with no separate request"
C85 | line | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | 6 | contains "它随负责人签署的放行单一起获得授权，不另外请示"
C86 | line | T5\cl807_wayformer_noise_production\records\OWNER_DECISIONS_S07_SUPP03_20261207_1205.txt | 7 | contains "续跑文件随我签署的放行单一起获得授权，不另行请示"
C87 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 127 | contains "seed-07 control, seed-08 control and seed-07 CL137 writeback comparison in that order"
C88 | line | T5\cl807_wayformer_noise_production\records\OWNER_DECISIONS_S07_SUPP03_20261207_1205.txt | 6 | contains "08 链退出后在 MIG 空档里依次跑 07 对照、08 对照、CL137 写回比较，跑完再接 07 生产"
C89 | line | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | 5 | contains "就利用 MIG 空档先跑补充 01 的对照"
C90 | output | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S07_R2_LOCAL_OUTPUT.txt | regex ^TEMPLATE_TOTAL 8 UNEXPECTED 0 | exactly 1
C91 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt | regex : OK | exactly 12
C92 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt | regex ^CL807_S07_PLAN_WRITES_INSIDE_ENV \[\] | exactly 1
C93 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_R2_PLAN_CHECK_RAW.txt | regex ^=== production absent [a-z]*: yes | exactly 2
C94 | output | T5\cl807_wayformer_noise_production\records\CMP_S07_PLAN_CHECK_R1_R2.txt | regex ^CMP .* identical | exactly 4
C95 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_S07_RELEASE_R2_MTR_END_20261207.md | 117 | contains "MTR 若不是正常结束，训练入口不写结束记录，r2 就和 r1 一样停下"
C96 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 13 | contains "production stops watching MTR for the rest of the run and records the end"
C97 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_production_nas_r4.py | 54 | contains "raise ValueError('NAS input module SHA differs')"
C98 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C99 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\MTR_WATCH_BINDING_S07_RECORD_r1.json | 34 | contains "1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0"
C100 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 20 | contains "At a normal end, the MTR entry writes"
N01 | nocode | the reviewer's reading, disposition or scope statement; not an assertion about what existing code does
N02 | nocode | a recommendation or next step for the owner or the executor
```
