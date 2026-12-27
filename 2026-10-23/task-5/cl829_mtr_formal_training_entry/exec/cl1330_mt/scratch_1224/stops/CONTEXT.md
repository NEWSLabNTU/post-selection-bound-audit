# Context for the list of stops (MTR WOMD first read), 2026-12-25

Program: `V/code` = D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_s_donor/code (80 files, never change).
Machine list: `V/records/stops47/STOPS_WITH_TRACE.tsv` (file, line, function, kind, text, ran_in, deciding_line). ran_in: letters of the steps in which the
statement ran in 15 whole made-up reads: P = label-free pass, b = seed step before the labels were scanned, S = seed step after, J = joint step, - = never seen (acceptance programs were not traced:
check_records42.py and check_extra42.py always run after the opening; faults that never happened show the deciding line if that ran).

What is asked (coordinator and mainline): every place where the program refuses, asserts or stops AFTER the labels of a seed are open (after ACCESS_<seed>.jsonl
is written) and whose firing depends on data (labels, or the structure of the ledgers). Disk, memory, process faults only need a mark ENV.

Order of the run
1. parent41.py: release check; `prelabel` for 06, 07, 08 (whole stage on the real ledgers with a stand-in truth, records kept nowhere); then `seed` 06, 07, 08 one after another, then `joint`.
   07 starts only with HANDED_06, 08 only with HANDED_06 and _07 (seed41.py:145); joint41.py:23 opens all three HANDED. A seed that ends with `end` (exit 20) without HANDED therefore stops the later seeds and the joint step.
2. seed41.py: Truth.open writes ACCESS, scans every window (labels41), then annotations. common41.stage -> staged_r11.seed_stage:
   F journal row by row and sealed; three_r3.one -> main.summarize_one (native.reduce_window per window, native.fit_seed incl. the usability gate, the fits of all arms, item 12a placebo; independent.review = second fit
   and compare_fold, check_train, donor draws, donors; native27; executed29 (caught)); three_r3.compact -> dual.one; THEN F_product is sealed (staged_r11.py about line 442),
   then F_statistics, F_acted, F_decision, projection, profile, endpoint (each fault caught: only that record), then C (caught: C_failed).
3. A refusal before F_product is sealed: HOLD stage_failed, allowed `stage` (once more, same bytes, a deterministic refusal repeats) or `end` (seed spent, no HANDED). The F journal is sealed, but no program continues from it; that would be a second use of labels.
   After F_product: every HOLD can be answered `accept` by a person, the seed is handed over, 07/08/joint go on.
4. check_records42.py per seed (acceptance): refusal -> HOLD acceptance_refused (check/accept/end). Exit 3 = C absent.
5. joint41.py: restore the three sealed derived records, staged_r11.combined (joint.summarize, stored ratios of item 12a, dual.summarize, native27, fitted24.after_joint = supplement, attach_executed),
   beside() (never raises), paired() (F against C), THEN mtr_sink40.finish -> mtr_parent29.close writes the MAIN TABLE first, then the supplement, C status, statistics, projection, profile, endpoint, exit record; then check_extra42.py.
   An exception before the writing = exit 10, no main table. The joint step reads no label and spends nothing: it can be started again, but a deterministic refusal repeats and needs a changed program; the sealed records of the three seeds stay.
Real-ledger pre-run of 2026-12-24 (label-free pass, stand-in truth 0.7 of the way from S0 to another kept path): rc 0 for all three seeds, 5858 windows each, stage incl. C through, two fits at most 1.5e-11 mm apart (tolerance 1e-7).
Running now on 241: many48.py (15 stand-in truths on the three real ledgers through fits and joint tables) and chain48.py (the formal entry on the real ledgers with a made-up truth, records, acceptance, joint).
Found today: check_records42.py:441 refuses item 12a when a ratio has no value although more than 4 windows were used; the program (fit29/joint.py:20) writes no value when the mean true gain is zero. Seen with 25 made-up windows, acceptance only.

Governing papers (read only what you need, these files only):
- D:/Codex/2026-10-23/task-5/cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md  (registration page S7: Parts A, B, C and the annexes)
- D:/Codex/2026-10-23/task-5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md  (analysis contract R3)
- V/code/projection_sign/governing/*  (addendum on projection and sign, packaged with the program)
- D:/Codex/2026-10-23/task-5/cl_mainline_signatures_20261224 and .../cl_mainline_mtr_first_read_20261224 (science lock release and notes; list the folder, open what a rule names)
- the docstring at the top of each program file names the page or dispatch its rule comes from; if the paper itself is not among the files above, quote the docstring line as source and say so.
