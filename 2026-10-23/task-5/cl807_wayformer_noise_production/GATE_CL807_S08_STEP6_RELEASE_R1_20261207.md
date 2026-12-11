# Gate: CL807 seed 08 step 6, production release r1 (derived from the signed seed-07 r2)

Tier 2 - if this gate is wrong, the owner signs a seed-08 release bound to a wrong seed, source root, NAS input or MTR run, or one whose continuation refuses; recovered by: this gate launches nothing, and seed 08 production waits for seed 07 production to exit.
Action: none

Written 2026-12-07 21:16, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 r3 [C01]. Delivery: report [C02] and unsigned release [C03], from CL462 接续 under the owner's ruling for seed 08 step 6 [C04]. The owner's request for this gate [C05].

## Verdict

- The derivation holds the owner's ruling: the signed 07 r2 files are the base, seed-identity constants change from 07 to 08, and the code is AST-equal otherwise; every row of the table below holds [C66][C14][C15][N01].
- The owner's question: the r2 wrapper file does not apply to seed 08 as it stands, because three of its lines bind seed 07 (the seed 20261007, the s07 continuation staging folder and the s07 gate source) [C21][C22][C23][C28].
- Seed 08's derived wrapper changes those three constants to seed-08 values and is AST-equal to r2's otherwise [C24][C25][C26][C27][C29][C30]. The r2 gate's finding for the wrapper path therefore carries over to it: once the bound run's end record exists, nothing on the wrapper's path refuses for MTR [C87][C88][C89][N01].
- The seed-08 continuation file binds the wrapper and entry in `s08_production_prep_r1`, as the seed-07 approval record did for the r2 folder (row 13) [C31][C80][N02].
- Release 5d2771ac can go to the owner for signature [N02].

## Check table

| # | Item | Source | Result |
|---|---|---|---|
| 1 | Delivered digests | report and release recomputed on the PC [C02][C03]; the report's receipt holds the filled digest and ends PASS [C06][C07] | match |
| 2 | Plan digest before the first run | plan [C82] recorded at 19:27:11 [C08]; R1, the first tool run, at 19:27:16 [C09] | recorded before |
| 3 | Base: the signed 07 r2 | my comparison [C12]: the approved r2 release differs from the signed candidate in status, approval_record and approval_record_sha256 [C10], and the shares are equal [C11]; the approval record [C71] names r2's wrapper and entry and holds the owner's sentence [C31][C13] | the base is the signed bytes |
| 4 | AST derivation | five code cases OK [C14], none with a change inside the Production class [C15]; the gate-root manifest has 31 of 34 lines the same [C16]; six self-tests caught [C17]; result PASS [C18] | seed constants, counted |
| 5 | Full diff | read in full [C19]; admission module and NAS copy receipt identical [C20]; wrapper 6 changed lines [C85] | agrees with row 4 |
| 6 | MTR binding | the 142 query read pid 632320, start ticks 278703683 [C41], run bb2dada5, no end record [C42]; the build found the same process and run as the seed-07 binding [C43]; binding keys changed: reading time, baseline fields and seed [C44] | the run still training at build, the ruling's first branch [C67] |
| 7 | MTR end handling | the seed-08 module is AST-equal to r2's with four constants changed [C51]; the stub test imports the seed-08 module by path [C48] and passes 9/9 [C47]; the release binds that module's digest [C49][C50] | as r2 |
| 8 | NAS binding | changed in seed and copy_receipt_path [C45]; build PASS [C46] | as statement 6 |
| 9 | Release against 07 approved | 12 keys changed, all seed-bound or statements [C77]; shares equal, n 20 [C11]; status draft and approval record null [C58][C59] | unsigned draft |
| 10 | Template check | 7 must-fail cases caught [C52]; 8 cases, 0 unexpected [C53] | hold |
| 11 | Plan check on 142 | 12 digests OK [C54]; production absent before and after [C55]; no writes inside the environment [C56]; the entry admits the rehearsal and production gate receipts at lines 119-120 before the plan event [C39][C40][C84], and the plan event printed [C57] | hold |
| 12 | Release statements | MTR record_only proposed, the owner decides by signing [C61]; same process and run as 07 [C60]; continuation asks whether 11:03 item 4 extends to 08 [C62]; 08 waits for 07's exit [C63]; derivation [C64] | match the rulings [C65][C66] |
| 13 | Continuation wrapper for 08 | r2's file binds seed 07 at lines 19, 37 and 39 [C21][C22][C23]; seed 08's differs at those lines [C24][C25][C26] and is AST-equal otherwise [C29][C30]; it checks its own digest, the destination's release copy and the entry digest [C32][C33][C34]; the admission module beside it is r2's bytes [C36][C37]; the entry beside it checks the MTR module digest [C35][C38] | r2's finding carries over to b596d01a |
| 14 | Report disclosures | drafts 1-3 kept in records [C68]; typed time corrected by stat [C69]; draft 4 refused by the gate on its own regex defect [C70] | accepted |

## Notes for the owner and the executor

- On the coordinator's suggestion: the owner's r2 sentence covers seed 07 as written [C13][C65]. My recommended wording for the 08 signature, my recommendation and not the owner's words [N02]:
  > 11:03 第 4 条延伸到 08：08 的续跑文件在 08 生产父进程启动之后再写，随本放行单获得授权，不另外请示，续跑文件指向 s08_production_prep_r1 文件夹里的包装（b596d01a）。若 MTR 写出结束记录之前，因计时流失鲜超过 60 秒导致正在跑的份额以 75 退出，剩余份额按续跑文件续跑，属于我 11:03 第 4 条的授权范围，不另行请示。
- The second sentence above is the owner's r2 sentence as recorded [C13][N01]. The release says the seed-08 continuation file is written after the parent starts [C90].
- Scope: if MTR dies without an end record, every share start refuses, the continuation included, until the MTR binding is rebuilt [C72][N01]. A rebuilt binding has a new digest, which the release binds, so it needs a new release and signature [C73][N01].
- If the end record already exists when the seed-08 parent starts, the parent writes it into MTR_BASELINE.json [C81]. After the end, seed-08 production watches no MTR run, a later job on the MTR card included [C74][N01].
- Seed 07 production, executor's reading at 21:03:46 (not verified by me): 4 of 20 shares finished [C76][C75]. Seed 08 waits for its exit [C63].
- The seed-08 GPU segment report was not gated by me before this gate [C79][N01]. The entry's admission of those gate receipts passed in the plan check (row 11) [C57][N01].
- My own record: at the r2 signature I said I would compare the approved release with the signed candidate. Row 3 does it, and the release differs in the three approval keys [C10][N01].

## Reading

- Read in full: the report; the plan; the diff and its counts; the AST, build, template, stub-test, plan-digest and run-log outputs; the release candidate; the owner's rulings for 08 step 6 and of 11:03; the seed-07 r2 approval record; my key comparison output and its script; the r2 wrapper (at the r2 gate) [N01].
- Read in part: the seed-08 wrapper lines 15-42, the rest by AST equality; the seed-08 entry lines 40-56 and 115-124, the rest by AST equality; the stub test script lines 1 and 45-58; the plan-check and MTR identity raw outputs (every line, cut at 260 characters); the progress-26 raw fields; the derive output [N01].
- Closed by role, not read: the derive, AST-check, build, template-check, MTR query and diff scripts; the report generators r1-r5; the upload batch; the plan-check script; the df and upload raw outputs; the seed-08 MTR and NAS modules beyond their AST cases. Their outputs were read [N01].
- TALLY, fixed rule (lowest SHA-256): the report's lowest-digest tooling row, the count helper 08789f88, read in full; its output format matches the counts file [C78][C85][N01]. My incidental closure with the lowest digest, the seed-08 GPU segment report 422e1437, read in full: eight gate receipts pass by its raw record, and the three launcher deviations were accepted at 11:03 [C79][C86][N01].

SUPERSEDED-OK DIFF_S07R2_S08_PREP.txt the newer DIFF_S07R2_S08_PREP_COUNTS.txt is a per-pair line count made from this diff and replaces nothing in it

```claims
C01 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C02 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_S08_STEP6_PREP_20261207.md | 42cac9164c9000cf89457d903c5349fb8a2588be8455558c03f2675904637a72
C03 | sha | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 5d2771acc39cb069fc12be0439a6155965069c257fda01a4addcbc45226bad84
C04 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S08_STEP6_20261207.txt | 93c75970e5f6f7064baeb4baa7ff98de752e90186398428c83f085ac232f8418
C05 | line | T5\cl807_wayformer_noise_production\OWNER_REQUEST_S08_STEP6_GATE_20261207_REVIEWER_COPY.txt | 5 | contains "请在把关里确认 r2 的续跑包装对 08 适用"
C06 | output | T5\cl807_wayformer_noise_production\CLAIMS_REPORT_CL807_S08_STEP6_PREP_20261207_2.txt | regex ^draft sha256 after fill: 42cac9164c9000cf89457d903c5349fb8a2588be8455558c03f2675904637a72 | exactly 1
C07 | output | T5\cl807_wayformer_noise_production\CLAIMS_REPORT_CL807_S08_STEP6_PREP_20261207_2.txt | regex ^RESULT: PASS | exactly 1
C08 | output | T5\cl807_wayformer_noise_production\records\PLAN_DIGEST_RECORD_S08_PREP_r1.txt | regex recorded 2026-12-07 19:27:11 before the first run of any tool it names | exactly 1
C09 | line | T5\cl807_wayformer_noise_production\records\RUN_LOG_S08_PREP_r1.md | 5 | contains "19:27:16 R1 derive rc 0"
C10 | output | T5\cl807_wayformer_noise_production\REVIEWER_RELEASE_KEYS_S07R2_S08R1_20261207.txt | regex ^CHANGED_KEYS \['approval_record', 'approval_record_sha256', 'status'\] | exactly 1
C11 | output | T5\cl807_wayformer_noise_production\REVIEWER_RELEASE_KEYS_S07R2_S08R1_20261207.txt | regex ^SHARES_EQUAL True n 20 | exactly 2
C12 | sha | T5\cl807_wayformer_noise_production\REVIEWER_release_keys_20261207.py | 73390a3576a7bc5a52c9ad8008503594cbefc234be94afe10dbdcdf291ee0378
C13 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt | 9 | contains "剩余份额按续跑文件续跑，属于我 11:03 第 4 条的授权范围，不另行请示"
C14 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^AST_CASE \S+ OK | exactly 5
C15 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex 'changes_inside_Production_class': \[\] | exactly 5
C16 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^MANIFEST_CASE 07_vs_08_gate_root OK \{'lines_07': 34, 'lines_08': 34, 'same': 31 | exactly 1
C17 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^AST_SELFTEST \S+ CAUGHT | exactly 6
C18 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^AST_RESULT PASS | exactly 1
C19 | sha | T5\cl807_wayformer_noise_production\records\DIFF_S07R2_S08_PREP.txt | 31e3d4ae38431b269a83fbb19ee3dd6f07b05ea8f6b7ba819e76eb5c165ffd86
C20 | output | T5\cl807_wayformer_noise_production\records\DIFF_S07R2_S08_PREP_COUNTS.txt | regex IDENTICAL | exactly 2
C21 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_resume_memory_v5.py | 19 | contains "('cl807-continuation-v5',20261007,own,'owner_authorized')"
C22 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_resume_memory_v5.py | 37 | contains "Path('/tmp3/thsxw_wf/cl807/s07_resume_memory_v5')"
C23 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_resume_memory_v5.py | 39 | contains "source=Path('/tmp3/thsxw_wf/cl807/s07_gates_r1')"
C24 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_resume_memory_v5.py | 19 | contains "('cl807-continuation-v5',20261008,own,'owner_authorized')"
C25 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_resume_memory_v5.py | 37 | contains "Path('/tmp3/thsxw_wf/cl807/s08_resume_memory_v5')"
C26 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_resume_memory_v5.py | 39 | contains "source=Path('/tmp3/thsxw_wf/cl807/s08_gates_r1')"
C27 | sha | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_resume_memory_v5.py | b596d01ac9a36bc6390b39f61ec4fbb86d241060f9a09adfb35362b1d8c9d489
C28 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\run_cl807_resume_memory_v5.py | b950112a8ddbb647c97f3714f54aa47a6036867a5325f98e6e57bc241ab42408
C29 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^AST_CASE run_cl807_resume_memory_v5.py OK b596d01ac9a36bc6390b39f61ec4fbb86d241060f9a09adfb35362b1d8c9d489 .*'ast_equal': True | exactly 1
C30 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ALLOWED run_cl807_resume_memory_v5.py line [0-9]+ const | exactly 3
C31 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt | 6 | contains "Continuation wrapper, as the owner directs (the wrapper in the r2 folder)"
C32 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_resume_memory_v5.py | 18 | contains "own=sha256(Path(__file__).read_bytes()).hexdigest()"
C33 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_resume_memory_v5.py | 23 | contains "(target/'PRODUCTION_RELEASE.json').read_bytes()!=raw"
C34 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_resume_memory_v5.py | 25 | contains "verified(entry,cfg['prediction_entry_sha256'])"
C35 | sha | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_production_nas_r4.py | 5bfba2c2e961f794bff8d90d86496081f15468511c5feefac5d325a8012244ab
C36 | sha | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\cl807_mig_memory_admission_v5.py | a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449
C37 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\cl807_mig_memory_admission_v5.py | a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449
C38 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_production_nas_r4.py | 48 | contains "raise ValueError('training control module SHA differs')"
C39 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_production_nas_r4.py | 119 | contains "admit(run.positive_receipts('rehearsal'),run.binding,run.rehearsal_sha,'rehearsal',share_plan('rehearsal'))"
C40 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_production_nas_r4.py | 121 | contains "if args.op=='plan':"
C41 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_MTR_IDENTITY_RAW.txt | regex "pid": 632320, "pid_start_ticks": "278703683" | exactly 1
C42 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_MTR_IDENTITY_RAW.txt | regex "run_end_record": false, "run_id": "bb2dada56e5546769cbf5c08950e2de9" | exactly 1
C43 | output | T5\cl807_wayformer_noise_production\records\BUILD_S08_PREP_MATERIALS_OUTPUT.txt | regex ^MTR_READING 2026-12-07T19:27:41\+08:00 same_process_and_run_as_s07_binding True run_end_record False | exactly 1
C44 | output | T5\cl807_wayformer_noise_production\records\BUILD_S08_PREP_MATERIALS_OUTPUT.txt | regex ^MTR_BINDING_CHANGED_KEYS_VS_S07 \['at', 'baseline', 'baseline_age_s', 'baseline_policy', 'cl807_seed'\] | exactly 1
C45 | output | T5\cl807_wayformer_noise_production\records\BUILD_S08_PREP_MATERIALS_OUTPUT.txt | regex ^NAS_BINDING_CHANGED_KEYS \['copy_receipt_path', 'seed'\] | exactly 1
C46 | output | T5\cl807_wayformer_noise_production\records\BUILD_S08_PREP_MATERIALS_OUTPUT.txt | regex ^BUILD_RESULT PASS | exactly 1
C47 | output | T5\cl807_wayformer_noise_production\records\TEST_S08_MTR_END_R1_OUTPUT.txt | regex ^SUMMARY 9/9 | exactly 1
C48 | line | T5\cl807_wayformer_noise_production\records\s08_prep_tools\test_s08_mtr_end_r1.py | 45 | contains "records/s08_production_prep_r1/cl807_mtr_record_r4.py"
C49 | sha | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\cl807_mtr_record_r4.py | 80f5407c5e240a9a023a9094f94c89a9da854fbbd203d2bee684f228bef7d6d4
C50 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 134 | contains "80f5407c5e240a9a023a9094f94c89a9da854fbbd203d2bee684f228bef7d6d4"
C51 | output | T5\cl807_wayformer_noise_production\records\CHECK_S08_PREP_AST_OUTPUT.txt | regex ^AST_CASE cl807_mtr_record_r4.py OK 80f5407c5e240a9a023a9094f94c89a9da854fbbd203d2bee684f228bef7d6d4 .*'ast_equal': True | exactly 1
C52 | output | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S08_OUTPUT.txt | regex ^TEMPLATE_MUSTFAIL \S+ CAUGHT | exactly 7
C53 | output | T5\cl807_wayformer_noise_production\records\TEMPLATE_CHECK_S08_OUTPUT.txt | regex ^TEMPLATE_TOTAL 8 UNEXPECTED 0 | exactly 1
C54 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | regex : OK | exactly 12
C55 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | regex ^=== production absent [a-z]*: yes | exactly 2
C56 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | regex ^CL807_S08_PLAN_WRITES_INSIDE_ENV \[\] | exactly 1
C57 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_PREP_PLAN_CHECK_RAW.txt | regex ^CL807_PRODUCTION_PLAN .*"execution": false | exactly 1
C58 | output | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | regex "status": "DRAFT_NOT_RELEASED" | exactly 1
C59 | output | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | regex "approval_record": null | exactly 1
C60 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 124 | contains "the same process instance and run as seed 07's binding"
C61 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 124 | contains "mtr_excess_action record_only is proposed for seed 08, as signed for seeds 06 and 07; the owner decides by signing"
C62 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 125 | contains "The owner is asked to state at signing whether it extends to seed 08"
C63 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 127 | contains "If this release is signed while seed 07 production runs, seed 08 waits."
C64 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 128 | contains "with counted replacements of seed-identity constants 07 -> 08 alone"
C65 | line | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | 6 | contains "它随负责人签署的放行单一起获得授权，不另外请示"
C66 | line | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S08_STEP6_20261207.txt | 5 | contains "以已签的 07 r2 为底，计数替换只改种子相关的身份常数（07→08）"
C67 | line | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S08_STEP6_20261207.txt | 5 | contains "MTR 绑定为建放行单时仍在跑的运行（若已结束写 none 并说明）"
C68 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_S08_STEP6_PREP_20261207.md | 46 | contains "本报告前三稿未交付，都留在 records/"
C69 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_S08_STEP6_PREP_20261207.md | 47 | contains "运行日志里第一稿撤回那一行的时刻是手打的"
C70 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_S08_STEP6_PREP_20261207.md | 48 | contains "第四稿被 v6 门的 claims 一项拒绝"
C71 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt | 31dbdd2b4e6ebd57abdb38b8c3b3bc4277d63ba5c711c91f34ade79a85e08d5a
C72 | output | T5\cl807_wayformer_noise_production\records\TEST_S08_MTR_END_R1_OUTPUT.txt | regex ^PASS T3 M1 must-fail: gone \+ stale \+ no end record | exactly 1
C73 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 133 | contains "9f2892e59f8a17b930d5cb3c9459fa0b604ad6f2e97581657da33e2eb5510788"
C74 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 124 | contains "production stops watching MTR for the rest of the run"
C75 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_26_RAW.txt | regex "finished_shares": 4, | exactly 1
C76 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_26_RAW.txt | regex "at": "2026-12-07T21:03:46 | exactly 1
C77 | output | T5\cl807_wayformer_noise_production\REVIEWER_RELEASE_KEYS_S07R2_S08R1_20261207.txt | regex ^CHANGED_KEYS \['approval_record', 'approval_record_sha256', 'destination', 'entry_sha256', 'nas_input', 'run_name', 'seed', 'source_manifest_sha256', 'source_wave_sha256', 'statements', 'status', 'training_control'\] | exactly 1
C78 | sha | T5\cl807_wayformer_noise_production\records\s08_prep_tools\count_diff_lines_s08.sh | 08789f885b9ce8e6c99be82a1632dc56625430be584cf6af75b7936f71cc13e3
C79 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_S08_GPU_SEGMENT_20261207.md | 422e14372a24f36722a58d27fd9ef0fd3a3111b2e4444b91ea48370e57c632a3
C80 | line | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt | 17 | contains "续跑文件指向 r2 文件夹里的包装"
C81 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 124 | contains "If the record already exists when seed 08's parent starts, the parent writes it into MTR_BASELINE.json"
C82 | sha | T5\cl807_wayformer_noise_production\ACCEPTANCE_PLAN_CL807_S08_PRODUCTION_PREP_r1.md | 1980d4621e336b813e2975d7211eed5037aaa09139747c8220e19959366210ff
C84 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\run_cl807_production_nas_r4.py | 122 | contains "event('CL807_PRODUCTION_PLAN',dict(seed=20261008"
C85 | output | T5\cl807_wayformer_noise_production\records\DIFF_S07R2_S08_PREP_COUNTS.txt | regex ^4 run_cl807_resume_memory_v5.py 6 changed | exactly 1
C86 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_S08_GPU_SEGMENT_20261207.md | 13 | contains "八份门回执（演练与生产各 R、V、B10、RANK）全部 pass"
C87 | sha | T5\cl807_wayformer_noise_production\GATE_CL807_S07_RELEASE_R2_20261207.md | f097bc3e6170a62a5d8d10c722dcb50648548586982ef72f2eac95f5160e9d23
C88 | line | T5\cl807_wayformer_noise_production\GATE_CL807_S07_RELEASE_R2_20261207.md | 26 | contains "M1, share or parent after the end"
C89 | line | T5\cl807_wayformer_noise_production\GATE_CL807_S07_RELEASE_R2_20261207.md | 28 | contains "Continuation wrapper after the end"
C90 | line | T5\cl807_wayformer_noise_production\records\s08_production_prep_r1\PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 125 | contains "it is written after the parent starts, as for seeds 06 and 07"
N01 | nocode | the reviewer's reading, disposition or scope statement; not an assertion about what existing code does
N02 | nocode | a recommendation or next step for the owner or the executor
```
