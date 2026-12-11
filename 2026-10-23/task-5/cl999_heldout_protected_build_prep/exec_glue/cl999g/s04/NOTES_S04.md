# CL999G supplement 04 working notes (mine, not a deliverable)

Task: SUPPLEMENT_04_CL999G.md 8cc58b77 (receipt _2 PASS). Build the label-join entry per DISPATCH_CL999G §1 (7 properties) and §2 (A/B/C
rehearsals on synthetic labels). Acceptance plan with digest recorded BEFORE first run. No labels read (held-out or dev).
Return: code + sums list, acceptance plan, A/B/C raw records; stop. Stop if: labels needed, bound module/seal change, frozen
registration change, anything unclear (ask).

Access: READ pc cl999 prep, cl965 exec2, cl949 exec_r2, cl413, cl943, cl439 out; WRITE exec_glue + ssh_log.
241 READ glue_rehearsal, W/code_r3, W/code_g1; WRITE join_build.  NOT W ledgers, NOT W private roots.

## Existing modules (load by digest, do not change)
- cl965 exec2 postlabel_analysis.py 37b506e8: analyze(prelabel, labels, stat, theta_references).
  prelabel[system] = {'windows': [row], 'unavailable': set of arm names}; row keys: key, city, vehicle_day, vehicle, date,
  recording, arms{name: action_id} (S0, C-med, N6, S, M1, M2, W-N6-system, W-N6-recording, W-S-system, W-S-recording),
  s_acted, s_menu (A-S menu incl chosen S), p_del None or {action, menu(14)}, g_direct None or {action, same_slot_swaps, deletion}.
  labels[system][key] = {action_id: loss_mm}.  Imports day_bands as day (SYSTEMS, Day, validated, shared_mean, allocate, call,
  signature, IntegrityError).  12 CONTRASTS + theta1-4; DELTA 3.18522...
- cl965 exec2 day_bands.py 6521c647 (wraps frozen stat_inference.py).
- cl949 exec_r2 postlabel.py 1fadad15 (M4 displacement share).

## Progress log
- a1 root = 13 files: manifest lists 10 (shared common.npz, displacement/sha256.json, package.json, driver_evidence.json;
  per system system_<s>.npz, displacement/<s>.json); plus PUBLIC.json, read.trace, seal_manifest.json (digests in CL999F
  record ssh_6495 lines 15,17-29). a1 DOES seal v1.1 displacement items (apply_heldout_r3 imports displacement/prelabel,
  prejoin.stage writes them). Driver: apply_heldout_r3.py 93d83f37 (local copy exec_glue/apply_heldout_r3.py).
- ledger accessor: mods.ledger.load_shard(ledger_dir, rows[key]) -> shard['a_type'], shard['traj'][:, :, :30, :2], shard['probs']
- 12-08 ~21:10 STOPPED before coding: STOP_CL999G_SUPP04_SCOPE.md 28352bcb (_2 PASS). Six defs outside READ (Policy reg,
  Stage 2 amendment, H, cl428 addendum 04 §12a, CL490 v0.10, frozen stat_inference.py). Awaiting 7b ruling / READ grant.
- Missing from W/code_r3: stat_inference.py, postlabel_analysis.py, day_bands.py, cl949 bands/postlabel (must be deployed).

## 12-08 21:2x resumed: SUPPLEMENT_04 now c4ef3f2b (7b answered the stop; scope NOT narrowed, READ granted)
- Claims precheck: all MATCH (C01 exec / C08 ruling are row kinds my precheck doesn't parse; checked by hand: OK).
- New READ: cl156 Policy reg, cl134 Stage 2, cl428 WOMD add04, CL490 v0.10 (freeze rec, CANDIDATE text, impl spec,
  cl485_core, cl474_core; cl240_core = a1 code-root copy 00ddbf73), cl162 stat_inference f102a34b, report.py 96f85996,
  core.py 44d0ecd4, __init__.py e3b0c442, FREEZE_RECORD_v1_1. 241 WRITE adds W/code_g1/inputs (copy si + cl162 pkg there).
- H defs: Stage2 L269 H_w = max(0, max_a D_w(a)); report.py L62-64: H[s,m,e]=max(0,max D rows), W=max(0,max -D),
  Hdel[s,e]=max(0,max Gdel 14 slots). NOT plan line 57.
- §1.1 seal check: seal_manifest.json vs a1 record line 15 (5267164302...), 10 listed files vs manifest,
  PUBLIC.json / read.trace vs ssh_6495 lines 17/25; values read by script from the records.
- Registration read fully (343 lines). Rows 33-52 + 4.2 + sections 5-11 are the spec. Key sections: 1.2 weights,
  2.1/12:19 post-join nonfinite = NA w/ reasons, 4.2 batch + theta calls, 6.3-6.8 W/A-S, 7.1-7.3 B1-B3, 8.2/12:19 Q9,
  11.3 O3, 11.4 quintile type7 cuts (Q1 x<=c1), 11.5 30w+5d display, 11.7 B1 regression, 11.8 speed bands,
  11.10 O10, 11.11 O11 + fixed notes, 11.13 cell quantities, 11.16 O16, 11.17 O17 dev cols .851/.830/.823,
  11.18 O18 (+C-med−S0 bg row, diff = unseen − seen, >=2 units per side), 11.19 M2 diag, 11.20 alloc + shared share.
- postlabel_analysis.analyze covers 12 contrasts + theta (bands, cluster, presentation). Needs prelabel rows
  (arms action ids, s_menu, p_del{action,menu14}, g_direct{action,same_slot_swaps,deletion}) + labels{key:{aid:loss}}.
- cl162 Reporter (report.py) needs a Dev-like object (n, day_names, rec_names, day, rec, rec_members, day_recs,
  day_city, alpha, window_id, L, v0, repl, widx, row_off, n_rows) + lab {D[3,3,rows], Gdel[3,3,n*K], JS0[3,3,n],
  switch}. policy() = P7 items 1-8,10; rswap(); b11(); bstar(); p8(). Bands via analyze_effect w/ present strata.
- Policy P7 (lines 172-196) = items 1-11 for H_cv(tuned & tau=0), G_direct, P_del, forced diag; R_swap subset.
- a1 structure (ssh_6519): system npz = actions (S0, C_med, N6{score,ungated_step,acted,output}, N6_1se, M1, M2{mapping,...},
  S{score,ungated_row,acted,output}, W_N6/W_S{pool,system,recordings,...}, A_S{acted,menus}, P_diff, cells, n6_pool_counts,
  s_nonfinite, references{H_cv,H_cv_tau0,G_direct,G_direct_forced,P_del: acted,feature_row,slot,candidate_index,score,
  tau,budget}), bindings, action_identity. Displacement only in displacement/<s>.json. Arm outputs are (n,30,2) Top-1.
  feature_row - row_off[w] = index among the window's swaps in ledger order (o asc, i asc); row_off = cumsum K*L.
- cl240_core (ssh_6520): A_S0/A_DEL/A_REP = 0/1/2; donor_pools(tiers, days, J0, ids); scaled_donor_fields; window_hw.
  cl253_core: hnat_true/hnat_placebo/donor_draw (uses CL240 stream prefix 20261117,31 -> plan (a) must use own stream).
- cl485_core.Seed.add(wid, traj, probs, y, kind, lw, donor_dirs{'min6','top1'} (0,30,2) ok); rows[wid][0:2] = L num/den.
- core.window_scores: pbest == s, so item 9 pred = sealed score.
- r2 rehearsal config (ssh_6521): ledgers /home/thsxw/cl131/formal_s2026100{6,7,8}/ledger, cache formal_s20261007/cache_v2,
  handoffs /home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/input/handoff_*.bin -> OUTSIDE this round's 241 READ.
  r2 exposure: 40 days, flags all None, no hit keys. Flag names: date_seen_dev, same_city_date_seen_training,
  vehicle_seen_dev, vehicle_seen_training.
- 12-08 ~21:45 STOPPED again (questions): STOP_CL999G_SUPP04_QUESTIONS.md 8ac47d85 (gate PASS first try). Q1 READ for r2
  dev ledgers + handoffs (or fully synthetic package); Q2 连通块 undefined; Q3 "date seen dev or train" flag (same-city
  only sealed); Q4 confirm Policy scope (Reporter.policy/item9/b11 on 5 refs + rswap; no pos.control/B*/P8);
  Q5 A13 pt 4 descriptors θ1-θ4 only. No acceptance plan, no code yet.

## 12-08 21:30 SUPPLEMENT_05 13a2a6b1 (receipt _2) answers all 5:
1 READ granted (241): formal_s2026100{6,7,8}/ledger, cl965_apply_entry/stage1_r2_retry/input (only ledgers + handoffs).
2 连通块 = bipartite graph vehicle-ID x date, each vehicle-day an edge, over ALL days in the seal (243 real); components
  sorted by size desc -> block 1,2,3; entry recomputes and requires sizes exactly (150,92,1) else stratum NA + reason.
  Points only on effective days. (Rehearsal: stand-in won't give 150/92/1 -> NA branch; maybe derived pkg to test.)
3 date seen = date_seen_dev OR same_city_date_seen_training; table note: training side same-city (narrower).
4 Policy: report.py policy/item9/b11/rswap on 5 sealed refs; no pos.control/B*/P8 (report reason); bands as report.py;
  theta bands per reg 4.2 five fixed strata.
5 A13 pt4 for theta1-4 only, per system + arithmetic mean of 3.
Accepted self-settled items (H/W/Hdel, W arms, plan(a) own stream, plan(c) adapter Seed.add).
Next: acceptance plan (digest before first run) -> code -> A/B/C in join_build. O18/Q9 via derived stand-in package.

## 12-08 21:45 interfaces (#6523) + acceptance plan
- #6523 (g4_04, rc 0): code_r3 tree, scoring.py (J via ego_scorer 2c422b83, not read), ledger.load_shard(dir,row) ->
  (a_type i8, i_index i32, o_slot i16, probs f32 (n,6), top1 i16, traj f32 (n,6,60,5)); r2 npz key structure; one shard.
- Action-ID scheme (plan D6): 'S0','C-med','n6u'=C-med-ungated_step, 'b:<idx>'=top1(idx)-correction, 'M1','M2',
  'n6_1se', 'a:<idx>' raw ledger top1 for theta/policy. Pre-label check: sealed S0 == ledger S0 top1 bitwise.
- ACCEPTANCE_PLAN_CL999G_S04.md 17558 B sha 352759fd29fd6703bf65b097e13191ec0691be98289bbeee5fdf47c216862ce50,
  recorded 21:45:38 in PLAN_DIGEST_RECORD_S04.txt BEFORE any code/run. Readings D1-D9 flagged for 7b WALK
  (D3 = O16 ①②③ day-equal means NA: seal has totals only).

## 12-08 22:08-22:19 first run (#6525 deploy, #6526 chain) and fixes
- #6525: 24 files deployed (tar ae8c58e2) to join_build/code_g4, join_build/bound, W/code_g1/inputs(+cl162); syntax/names PASS; selftest 12/12.
- #6526 chain (ROOT join_build/g4): make_standins rc 0 (2915 windows, 2455 replaceable, 1 non-finite v0, 11 configs); rehearse 1/14 PASS (#6528).
  - Defect 1 (join_entry v01 4382a1b7): CODE_R3 table bound only the named code_r3 files; the bound cl131 ledger imports cl131.native_rows -> every process refused at load (exit 2, before any seal check). So B1-B6 never reached their own checks. Fix v02: bind the whole code_r3 tree exactly as listed at #6519 (35 files).
  - Defect 2 (rehearse_g4 v01 64e4f6cc): wrapper cases used cmd[3:] (kept the join_entry path) -> arguments shifted; private root = the config digest string relative to the chain cwd (/home/thsxw). Three directories were written OUTSIDE the 241 WRITE scope: /home/thsxw/{2fdf868f...,bbec4a35...,d51f78c2...} (22:12:41-43), each stdout/stderr (empty), events.jsonl, failure.json ("config digest differs"), PUBLIC.json (windows_read 0). #6529/#6530 read-only checks. Left in place (no delete/move: also outside scope) -> question to 7b in the report.
  - Fix v02: cmd[4:], argument layout asserted per case, cwd=ROOT; join_entry v02 main refuses (exit 2, nothing written) unless CONFIG and PRIVATE_ROOT are absolute; chain runs with cwd join_build.
  - v01 copies kept: s04/code/v01/{join_entry.py 4382a1b7, rehearse_g4.py 64e4f6cc}; 241 code_g4 and g4 kept as the first run's record.
- #6531 (22:18): code_g4_02 deployed (tar 6b1848e5, 14 files; bound/inputs 10 files re-checked); selftest 12/12; chain g4_02 started pid 622431.

## 12-08 22:22-22:29 second run (#6531) and fix 3
- #6532: make_standins rc 0; rehearse 5/14 PASS (B1, B1c, B5, B6m, B6x). Every case that reaches prelabel refused: "swap reference slot/candidate differs from the ledger" (G_direct). No new stray dirs (count 3).
- Source reads #6533-#6536 (code_r3, read-only): first_round_refs.action_fields slot = actions.o = dev.row_o[row] (1..14), candidate_index = dev.row_i[row]; load_heldout.py checks ledger swaps o = repeat(1..K, L), i = tile(0..L-1, K) and deletions o in 1..K; feature row r = row_offset + (o-1) L + i.
- => ledger o_slot IS the registered slot (1..14). Plan reading "ledger o_slot = registered slot - 1" (section 5 / summary) was wrong. Defect 3 (join_labels v01 c4564323): swap_of and P_del matched o == slot - 1 (P_del would have silently taken the neighbouring deletion). handcheck v01 had the same assumption. Acts.o and the Gdel column layout already use 1-based slots (as report.py: w*K + o - 1) - unchanged.
- Fix: join_labels v02, handcheck_g4 v02, selftest_g4 v02 (U12 1-based + slot-shift refusal). v01 copies in s04/code/v01; v02 copies of join_entry/rehearse (as run at #6531) in s04/code/v02.
- #6538 (22:28): code_g4_03 deployed (tar 0828fc57), selftest 12/12, chain g4_03 started pid 1084828.

## 12-08 22:34-23:09 third run (#6538) + debug run A_04
- #6539: third chain 5/14 again; A: TypeError at join_entry handoff - code_r3 handoff.load returns (arrays, identity, layout) (#6542). Defect 4 -> join_entry v03: unpack, + bound validate_binding_values, + identity system == sid. NA records get 'where' (last 4 frames); join_supp v02 skip records get reason + where (v01 copy kept).
- Debug path (tools/make_dbg_g4.py): code_g4_04 (tar 078a3d9a), one join_entry run of stand-in A on the existing g4_03 stand-ins into g4_03/dbg/A_04 (#6543). dbg_g4.py / na_scan_g4.py print only steps, failures, NA/skip paths + reasons, leaf counts.
- A_04 (#6548/#6549): prelabel 3 systems PASS (systems 2/3 slow: cold ledger reads), labels_read 2915, masks mismatch 0, losses 3 systems, 22/22 registered computed (no top-level NA), registered_sealed 22 files, supplementary started 23:02.
- Nested flags reviewed: theta by_block NA (dev package is 40 days, not (150,92,1)) expected; o18 same_city NA expected; q9 undetermined NA (package A has no field; Ap has) expected; band 'usable false' reasons come from the bound band code on synthetic labels; b2 8/12 NA genuine: action_rates (#6550) N6 acted all 2455 repl (s1), 0 (s2, s3); S all 2455 (s2) -> one class empty in exactly 8 entries. W-S-recording day-equal rate == S (matching within recordings) consistent.
