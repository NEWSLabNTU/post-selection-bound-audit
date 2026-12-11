# Gate: CL807 seed 07 step 6, production candidate r1 and unsigned release

Tier 2 - if this gate is wrong, the owner signs a release that binds the wrong seed, source, NAS input or MTR process, or one that stops 07 production when MTR finishes; recovered by: this gate launches nothing, and a signed release is not used until its parent starts.
Action: none

Written 2026-12-07 11:14, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 r3 [C01]. Delivery: report [C02] and release r1 [C03], from CL462 接续 under dispatch 46d78c38 section 6 [C04] and the owner's step-6 rulings [C05].

## Verdict

- r1 conforms to dispatch section 6 and to both step-6 rulings; every row of the table below holds [N01].
- One foreseeable failure: the bound MTR run ends during 07 production, and r1's MTR control then ends the share in flight and refuses every later share (finding 1). I recommend release r2 before signing, through supplement 03 [C06][N02].
- One schedule point: at seed 08's GPU-segment exit, the 07 and 08 controls should run before 07 production (finding 2, supplement 03 section 0 item 2) [C06][N02].

## Check table

| # | Item | Source | Result |
|---|---|---|---|
| 1 | Delivered digests | sha256 on the PC; the claims file beside the report ends PASS with draft sha after fill 5c74f268 [C07] | both match [C02][C03] |
| 2 | Staged files | PREP_SHA256.txt [C08]: 9 of 9 OK on the PC, 12 of 12 OK on 142 [C09] | match |
| 3 | Plan digest before the first run | claims check of the plan at 10:45:13 records 4179531b [C10]; first derive output written 10:45:22 [C11] | recorded before |
| 4 | Entry changes | my own diff against a0df1c7c: lines 11-13, 15, 19, 65, 122, 132; none in the Production class [C12][C13] | inside ruling 1's list [C05] |
| 5 | NAS module | my diff: lines 7 and 38 [C14] | ruling 1 |
| 6 | MTR module | my diff: lines 15, 35, 39, 103 [C15] | rulings 1 and 2 |
| 7 | Continuation wrapper and admission | my diff: lines 19, 37, 39; admission byte-identical [C16] | ruling 1, form (i) |
| 8 | Numerical bundle | all 30 rows of seed 06's manifest appear unchanged in seed 07's; 4 rows added [C17][C18] | share and noise modules byte-identical to 06's; `run_cl807_s07.py` bounded by the 07 gate's A1 AST check [C19] |
| 9 | NAS input | copy receipt byte-identical to 06's; binding differs in seed and copy_receipt_path [C20][C21] | content identity of 06 |
| 10 | MTR binding | same pid, start ticks, run and timing file as 06's binding [C22]; parent capture checks process identity and a fresh timing window, not the binding's age [C23] | holds while the bound process lives |
| 11 | Release against 06's approved release | 06's keys plus `statements`; `validate_release` does not check the key set [C24]; 20 shares equal; status DRAFT_NOT_RELEASED; approval null [C03] | conforms to section 6 item 2 |
| 12 | Statements against section 6 item 2 | ledger ruling, order change, cross-seed check present, plus MTR, continuation, NAS and no pre-emption [C03] | complete |
| 13 | Template check | 8 cases, 0 unexpected [C25] | passes |
| 14 | Plan check on 142 | gate receipts of both scopes admitted before the plan event [C26]; 6 NAS reads, no writes outside its env, production root absent before and after [C09] | passes |
| 15 | Signing mechanics | execution needs status `approved` and an approval record under `/tmp3/thsxw_wf/cl807` with its digest [C27][C28] | as for seed 06 |

## Finding 1: MTR ends during 07 production

- The bound MTR run targets 40 epochs and was in epoch 35 at 10:45:51; at seed 06's epoch period of about 2.9 h it ends around midnight to early morning of 12-08 [C29][C30][C31][N03].
- 07 production cannot start before seed 08's GPU segment exits; seed 06 needed about 22 h for 11 of its 20 shares [C32][C33][N03].
- In r1, the share monitor runs the binding's process check every 2 s, and a stream silent for over 60 s ends the share with exit 75 [C34][C35][C36]; each share start checks the process again [C37]. Seed 06's first run stopped with the same message on 12-04 [C38].
- MTR writes `run_end_record.json` at a normal end [C39]. Supplement 03 has r2 recognise it and keeps every check unchanged before it [C06][N02].
- My error: dispatch section 6 item 1 asked for the MTR run "current at release time, or none if MTR has ended" [C40]. I did not set MTR's remaining epochs against production's length, although both were in this line's records. The executor built what I asked [N01].

## Finding 2: controls before production

The 07 and 08 F3 documents wait on the control receipts [C41]. Supplement 02 item 5, which I wrote, puts 07 production on the MIG as soon as 08's segment ends [C42]. Read with supplement 01's admission, that would hold the minutes-long controls behind the whole production run [C43][N03].

## Other items

- Disclosures accepted [C02]: the inline heredoc read was not used as evidence; the MTR query edit came before its first run and the plan binds the edited digest; line 103 was reported and ruled; the refused first draft is kept [N01].
- Seed 08 starter deviation (report section 4): disposed by the reviewer at 10:37, accepted with no restart; the record is in the ledger [N01].
- Not covered by any check: GPU forward on the production path, and the MTR end branch, which does not exist in r1 [N01].
- The executor's report has no generated premise section. Its claims bind every file it names, and I read them [N01].

## Reading

- Read in full: the report; the release; the plan; both scope notes; the owner's rulings; dispatch 46d78c38; supplements 01 and 02 (sections cited); the five derived code files; the r1 diff; the derive, AST, build, template, diff, plan-check and upload outputs; the MTR identity output; seed 06's approved release and continuation file; the guard module and `cl807_gpu_admission.py` (sections cited); the MTR entry's end path (lines 730-790) [N01].
- Read in part: seed 06's stop, resume, MTR status and completion reports, at the lines cited [N01].
- Closed by role, not read: the executor's tool scripts (derive, AST check, build, template check, MTR query, diff, upload batch, plan-check script). Their outputs were read, and items 4 to 9 were recomputed independently [N01].

```claims
C01 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C02 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_S07_GATES_AND_STEP6_PREP_20261207.md | 5c74f268a5a057d493ce0ca7c63461cda4b6b0ba718be40a7266f3fb36930f20
C03 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json | 89467f63bcb682b77790792fca255783ecc21e5fb1bb21bc9a17008b1a70c1fa
C04 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C05 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_STEP6_20261207.txt | 8df8ccb8eeadd0015a3d162d2b7f3bac750f1c8e3cd34340889d797f1143c309
C06 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 1 | contains "release r2: production continues past the normal end of the bound MTR run"
C07 | output | T5\cl807_wayformer_noise_production\CLAIMS_REPORT_CL807_S07_GATES_AND_STEP6_PREP_20261207.txt | regex ^draft sha256 after fill: 5c74f268a5a057d493ce0ca7c63461cda4b6b0ba718be40a7266f3fb36930f20 | exactly 1
C08 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\PREP_SHA256.txt | 4a13f2a1ad1f1a337f8b1d326ad25415141186b1e3c148e886d19618f7a397b1
C09 | sha | T5\cl807_wayformer_noise_production\records\CL807_S07_PREP_PLAN_CHECK_RAW.txt | b32718d8667385c83feed0e70fd10ff174b95c29149413b921fcafd09aff78fd
C10 | output | T5\cl807_wayformer_noise_production\records\PLAN_S07_PREP_r1_CLAIMS_CHECK.txt | regex ^DOCUMENT ACCEPTANCE_PLAN_CL807_S07_PRODUCTION_PREP_r1.md 4179531b | exactly 1
C11 | sha | T5\cl807_wayformer_noise_production\records\DERIVE_S07_PREP_CODE_OUTPUT.txt | 5f6d58f9ac914124537fbd7f8d50aabf331e4e06cd5ab99d80fd48d618e766c1
C12 | sha | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c
C13 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\run_cl807_production_nas_r4.py | 05750714f248d6a2151b5498112c9aae3fe1dd2b6d4df9f141db0ae84d058f0c
C14 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\cl807_nas_input_r1.py | bf31ec57be1e85640dfea37e1e3fffe15867c74bea0810ba5c9770de32e95abf
C15 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\cl807_mtr_record_r4.py | fddad390eb3ec2021005a8c6c7ea5b4787840e94ac934d61c40e0bd53f579eb9
C16 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\cl807_mig_memory_admission_v5.py | a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449
C17 | sha | T5\cl807_wayformer_noise_production\records\package_scopefix_r2\BUNDLE_SHA256.txt | cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf
C18 | sha | T5\cl807_wayformer_noise_production\records\package_s07_gates_r1\BUNDLE_SHA256.txt | 1ce1ee304235513843365f15d7d3ad060fa8969a1e9e15ce9c435b7d12720236
C19 | output | T5\cl807_wayformer_noise_production\records\PLAN_S07_A1_AST_CHECK_OUTPUT.txt | regex ^AST_CHECK PASS | exactly 1
C20 | output | T5\cl807_wayformer_noise_production\records\DIFF_S07_PREP_LOCAL_OUTPUT.txt | regex ^CMP .* identical$ | exactly 1
C21 | output | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_MATERIALS_OUTPUT.txt | regex ^NAS_BINDING_CHANGED_KEYS \['copy_receipt_path', 'seed'\] | exactly 1
C22 | output | T5\cl807_wayformer_noise_production\records\BUILD_S07_PREP_MATERIALS_OUTPUT.txt | regex ^MTR_SAME_PROCESS_AS_S06 True run_id_same_as_s06 True timing_same_as_s06 True | exactly 1
C23 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\cl807_mtr_record_r4.py | 66 | contains "time.time()-sample['source_mtime']>60"
C24 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\run_cl807_production_nas_r4.py | 15 | contains "doc['seed']!=20261007"
C25 | output | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S07_LOCAL_OUTPUT.txt | regex ^TEMPLATE_TOTAL 8 UNEXPECTED 0 | exactly 1
C26 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\run_cl807_production_nas_r4.py | 120 | contains "admit(run.positive_receipts('production'),run.binding,run.all_sha,'production',share_plan('production'))"
C27 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\run_cl807_production_nas_r4.py | 26 | contains "doc['status']!='approved'"
C28 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\run_cl807_production_nas_r4.py | 125 | contains "need(SOURCE.parent in approval.resolve().parents,'approval record outside task root')"
C29 | line | T5\cl807_wayformer_noise_production\REPORT_S06_MTR_STATUS_20261204_2024.md | 18 | contains "实际配置目标 40 轮"
C30 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_MTR_IDENTITY_RAW.txt | regex "end_epoch": 35 | exactly 1
C31 | line | T5\cl807_wayformer_noise_production\REPORT_S06_MTR_STATUS_ETA_20261205_01.md | 26 | contains "2.911 小时/epoch"
C32 | line | T5\cl807_wayformer_noise_production\REPORT_S06_MEMORY_RESUME_V5_DELIVERY_20261204.md | 12 | contains "15:26:55.159"
C33 | line | T5\cl807_wayformer_noise_production\REPORT_S06_FINAL_MANIFEST_COMPLETE_20261205.md | 15 | contains "13:31:15.709"
C34 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\cl807_mtr_record_r4.py | 114 | contains "monitor.observed=record_only_observer(original_observed,lambda:identity(doc,False))"
C35 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 168 | contains "raise ValueError('training timing stream went stale')"
C36 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 190 | contains "os._exit(75)"
C37 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r1\cl807_mtr_record_r4.py | 108 | contains "identity(doc)"
C38 | line | T5\cl807_wayformer_noise_production\REPORT_S06_STATUS_STOP_20261204_01.md | 21 | contains "timing monitor failed: ValueError: training timing stream went stale"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r3\train_entry.py | 785 | contains "run_end_record.json"
C40 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 85 | contains "bound to the MTR run current at release time, or none if MTR has ended"
C41 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 16 | contains "so their F3 documents wait on these receipts"
C42 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_02_CL807_S07_S08_GATES_S08_GPU_BEFORE_S07_PRODUCTION.md | 23 | contains "07 production takes the MIG after 08's segment ends"
C43 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md | 42 | contains "A control does not start while a CL807 07 or 08 GPU segment holds the MIG"
N01 | nocode | the reviewer's reading, disposition or scope statement; not an assertion about what existing code does
N02 | nocode | a recommendation to the owner, carried out by supplement 03 if the owner forwards it
N03 | nocode | an estimate or judgement of the reviewer's, with its basis on the same line
```
