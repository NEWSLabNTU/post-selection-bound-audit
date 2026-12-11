# CL436 design notes (working file; executor's own notes, not a deliverable)

Started 2026-11-20 ~22:10 local. Brief `PROMPT_CL436_womd_reader_implementation.md` 4a517df9…a0a3 verified.
Spec `cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md` 6c92681d…6c12 verified; 639 lines; quantity table rows 001–272
(271 data rows; 025 absent, 129–272 contiguous). All 59 source-register files + 2 disposition dispatches + REPORT_CL429
verified against their SHA (0 problems).

## Hard constraints (brief)
- No truth: never open/list label-bearing content under /mnt/evo/thsxw/womd_eval/ (converted/*, annotations
  causal_labels.tfrecord). Real provider code written, never constructed; entry refuses without signed release file;
  a test proves it. Synthetic vs real provider chosen before construction.
- Numbers exactly per spec; number-changing gaps -> STOP and report. Spec vs frozen text conflict -> frozen wins, STOP.
- Frozen cores (CL279 analysis_core, CL298 v3 core, CL168/176 window rules, CL197 statistics) reused; every touch logged
  (file, function, SHA before/after, spec line).
- Writes only the closed list in spec "Files written" (classes K/L/J/G/D); applies to logs/tmp/exceptions too.
- One process per seed, one source scan, eligibility first; cross-seed step without label provider.
- CL429 tables: load bound via TABLES_SHA256SUMS.txt f2b79434…; NEVER print their values (logs, report, chat).
- Stand-in: one production-entry invocation; ten comparison classes; independent step-1a reference in a separate file
  importing no production module.
- No workflow/subagents. GPU not needed; low I/O priority; CL308/CL417 have priority on 241.

## Stop-and-report triggers
spec vs frozen mismatch; number-changing gap; must change frozen core beyond spec; any step touching truth; stand-in
comparison failing for reasons outside own code; server rule at risk.

## Module plan (draft)
- `womdr/provider.py`: ProviderSelector (synthetic|real chosen first), RealProvider (never constructed without
  RELEASE.json signed), SyntheticProvider; access log (run/ACCESS_<seed>.jsonl) before lookup.
- `womdr/release.py`: preflight/release evidence checks (fail closed).
- `womdr/eligibility.py`: pre-native census, C/F/cap, compact k, lexical w, FINAL_IDS, MAPPING, CENSUS.
- `womdr/matrix.py`: M (2000+18000 rows, PCG64(20261115)), prefix receipt, digests.
- `womdr/score.py`: ADE/Top-1/gains for native, deletions, swaps, order controls; CV; H/Hdel/Hdelall/Hcomb/W/...
- `womdr/stats.py`: reducers F95/Fpair/A95/A98/AF, CL197 reducers (import frozen statistics_core).
- `womdr/items_1_8.py`, `fit.py` (item 4), `oracle5.py` (item 5), `order6.py`, `annot8.py`.
- `womdr/wrap168.py`, `wrap176.py` (WOMD ports, scene keys, scene-equal).
- `womdr/noise.py` (CL308 seal consumer, items 9/10), `step1a.py`, `item11.py`.
- `womdr/placebo12a.py`, `profile12b.py`, `arms13_14.py` (adapters around CL279/CL298 v3 core), `endpoints15.py`,
  `forecasts.py`, `readings.py` (literals).
- `womdr/writers.py`: allowlisted serializers (closed list), suppression, safe exception records.
- `womdr/seed_main.py`, `joint_main.py`, `entry.py` (production entry).
- `standin/cohort.py` (synthetic cohorts), `standin/ref_step1a.py` (independent, no production import),
  `standin/ref_*.py` other independent recomputations, `standin/harness.py`.

## W = SPEC_CL306_v0_2 (wrapper port & window order) key contracts
- Mapping row per cached scenario: scenario_id, superset_index, lexical_ordinal (rank by raw UTF-8 bytes over 5,858),
  fold, eligible, compact_ordinal (k by ascending stored superset_index among eligible), bootstrap_row (=k).
- Pre-read: lists A (by stored index) vs B (by UTF-8 bytes); record equality / #diff positions / hashes; keep permutation.
- Pre-native census: stage0/windows.jsonl (DONE_windows pins it), EXCLUDED_INPUT_WINDOWS.jsonl, converted/*/raw_identity.jsonl
  + conversion_stats.json (raw_identity_sha256). Accept only registered empty-mask IndexError in find_true_segments.
  Eligibility: ego frames 21–50 all valid on EVERY pre-native candidate; C cached&valid, F native-failed&valid;
  stop if F > floor((C+F)/100) (equality passes); n=C>0.
- Fold: SHA256(UTF-8 "womd-fold-v1|"+ID) as int mod 5.
- M: Generator(PCG64(20261115)).integers(0,n,(2000,n)) then (18000,n) on advanced state (spec v0.3 extends to 20000).
- Streams: item4 holdout [20261114,197,k]; item5 U32 [20261114,155,k,32] (abstaining U32 = fsum(max(0,max_draw))/100);
  item8 permutation [20261114,1973,k]; noise [20261117,exp,amp_idx,u] u=lexical superset ordinal; 12a [20261118,12,seed_idx,u].
- Ledger original shard: actions = 1+n_occ+14L+n_occ (incl order controls); traj [A,6,30,2] m; probs, top1, a_type,o_slot,i_index;
  order_traj/order_probs/order_top1 for order control only; full_s0 vs native xy30 check.
- N2 ledger: exactly traj,probs,top1,a_type,o_slot,i_index; 1+n_occ+14L rows; no order, no full_s0.
- Scorer: first 30 xy, argmax prob lowest index ties; ADE = 1000 × mean valid-frame Euclid (m→mm).
- CL168 actions.csv 7 cols window_id,a_type,o_slot,o_id,i_id,J_top1_mm,D_mm; windows.csv window_id,vehicle_day,recording_id,
  L_w,n_occ,H_w_mm,J_S0_mm,max_G_del_mm,best_swap (map to scenario). T1_B1 rows item,metric,stratum,stat,value with
  "H (oracle headroom)" and "H^del (policy-legal deletion oracle)", "Top-1 ADE","all","scenario-equal mean".
- CL168 tie rule (selection only): equal max -> smaller outgoing slot, then incoming Track.id UTF-8 bytes; deletion ties
  smallest slot; D=J0-J identity <=1e-9; max<=0 abstains. CL176 requires zero positive ties (even L=1).
- Selector literal: "day-equal mean" -> "scenario-equal mean"; "sum of the five scenario-equal means".
- m_mm = 0.01 × E_ref (ref 20261007 if passing else lowest passer else archived 20261007); verify M_MM, classify default,
  RUN_CHECKS.checks.m_mm.
- N2 five outputs: R, T1 H/H' Spearman (replaceable), T2 mean within D/D' Spearman + exclusions, same count/all replaceable,
  mean |J0'-J0| all eligible. N2 zero-mean-H exception. Ordinary undefined self swap ratio -> rc 3 stop.
- Item 7 banded rows: primary95 (0.025,0.975) & nominal9875 (0.00625,0.99375) on same draws, nanquantile.
- Draft-defined (9,10,12,13–15): any undefined required draw -> band NA (strict); items 1–8 use CL197 missing-ignoring.
- Suppression: <=4 distinct units -> count + suppression marker only.
- Exit codes: CL168 rc3 recon fail; both originals rc4 caught Stop; wrapper precondition 7; threshold triplet mismatch 5.
- Original code: cl168_cross.py ed64ad2a, cl176_cross.py 20dabc5a, cl172_analysis.py 60965bf6, cl172_sampler.py e4afc1bb,
  wrap_cl168.py 2396758f, wrap_cl176.py 73866feb, cl152_desc.py 072fa085, cl169_store.py cfdd44d3,
  cl131 scoring.py 3c8b4678, semantics.py ca3bd07a, stat_inference.py f102a34b, ego_scorer.py 2c422b83,
  reference_predictors.py c742eae5, cl155_posthoc.py 4ae24d7d, statistics_core.py ccbc5d38, score_and_analyze.py 6ea7478d.

## X = AMENDMENT_01_SPEC_CL306 key points
- A2: M = concat(rng.integers(0,n,(2000,n)), rng.integers(0,n,(18000,n))) same rng PCG64(20261115); prefix receipt from
  fresh generator; hashes: ordered-ID compact UTF-8 JSON (ensure_ascii=False, separators (',',':'), no BOM/newline),
  matrix '<i8' C-order bytes.
- A3: items 1–8 draws 0–1999 CL197 reducers; item-7 bands two fields; addendum bands draws 0–19999 strict.
- A3a: incoming transfer series on first 2000 draws must match ordinary-pair calc (values and NA status).
- A6: step 1a fields; D' = J_B(S0') − J_B(selected action on B'); T'=(Q'_A+Q'_C)/2, S'=(R−T')/(1−T').
- A7: integrity: one explicit winner/abstention per source × expected scene; unmatched/duplicate/misbound must be 0.
- A8/A8a: search/retest literal order; A9 companion 98.75% label for N6−M1 and M2−C-eval.

## CL197 frozen code facts (statistics_core.py ccbc5d38, score_and_analyze.py 6ea7478d)
- pair_probability(effect, selected, side, subset, matched, ranks): None if no pos or no neg; matched pairs each selected p
  with min over unselected by (|rank diff|, rank); diff>0 +0.5 ties; side 'out' negates diff.
- additive(D,index): L<2 -> ({},None); full_fit from cl172_analysis; R2, R2_above_09, interaction_rms sqrt(SSE/(K L)),
  row_only_rmse, col_only_rmse; holdout via PCG64(SeedSequence([20261114,197,index])), n=max(1,floor(.2KL)), 100 attempts
  (rng.choice(KL,n,replace=False)), unavailable -> holdout_unavailable=1 & return; sample_fit; sst==0 -> undefined=1.
- candidate_alignment(D,deletions,index): L<32 -> {}; colmax=D.max(0); stream [20261114,155,index,32]
  maxima = colmax[rng.choice(L,32,replace=False)].max() ×100; abstaining U32 via C155.sample_curve(colmax, D.min(0), index,
  32, reps=100) with C155.SEED_HEAD=(20261114,155); keys alignment_{raw,abstain}_{D,U1,U32,Uall,U1_minus_D,...}.
- label_values: stream [20261114,1973,index]; sides in (outside, beta) then out (context, alpha); permutation only if main
  defined: mean over 200 of pair_probability(effect, rng.permutation(selected), side); swap endpoint: best_swap=(slot,cand)
  in-> selected[cand], out-> not selected[slot]; distance endpoint in->objects[0], out->objects[-1]; deletion endpoint
  out only if legal_delete and deletions.max()>0 -> argmax.
  FORMAL CHANGES (spec): index=k compact; absolute on both sides P(|sel|>|unsel|) (B:74–76 reverse probe's out sign).
- bootstrap(rows): CL197 used PCG64(20261114) internal; formal uses M[0:2000] (B:78 seed 20261115). Reducer: counts@values
  over finite / counts@finite; nanquantile [.025,.975]; per key n, mean, ci95, median,q25,q75; label_ support '无法判断' n<150;
  H_over_E and Hcomb_over_E: ratio of draw means, np.quantile (non-nan) -> any nonfinite -> NA (Disposition 2);
  top_5pct_H_share: m=max(1,ceil(.05N)); per draw sum top m of h[indices] / total; nanquantile; value None if h.sum()==0;
  median_ci95 for E,H,Hdel,W,R2,holdout_R2 via nanmedian over values[indices].
- analyze(): row fields E=S0_top1,H=H_top1,Hdel,Hdelall,Hcomb,W,random_swap=E_rand,boundary=b_D,boundary_absolute=b_absD,
  CV, model_minus_CV, order_mean/abs/max over oj=J0-order_J (n_occ>0), swap_best=H. deletions=J0-J[1:1+n];
  D=(J0-J[1+n:]).reshape(14,L); best=argmax D if L and D.max()>0. counts dict incl annotated etc.
  E_over_nuPlan NOT in formal (Disposition 3). Gate: model_minus_CV ci95 upper < 0.

## CL152 window_row (cl152_desc.py 072fa085, lines 141–273)
- For each metric X in (top1 J_top1, pw = fsum(p_k*ADE_k), min = minADE): D=X[s0]-X; S0_=X[s0]; H_=posmax(D[swap]);
  W_=posmax(-D[swap]); Hdel_=posmax(D[dele]) if L>=1 else 0; Hdelall_=posmax(D[dele]); Hcomb_=posmax(D[swap|dele]) if L>=1 else 0.
  posmax(empty)=0.
- E_rand = fsum(Ds)/len(Ds) if swaps else 0.0 (random swap). a_star: max D over swaps if >0, ties sorted by (o_slot, i_index)
  [NB: CL168 uses Track.id bytes for its own selection; CL152 a_star uses index].
- Boundary: ob = nv-1 (last occupied slot = natively farthest), its anchor validity & dist; candidates valid; dmin; ties ->
  ledger order first; b_D = D[that swap], b_absD=|b_D|; None if L=0 or 'distance undefined'.
  Formal: distance/validity from stage-0 objects (current_distance, current_valid), not probe feats.
- Requires all 30 scoring frames valid; probs sum |fsum-1| <= TOL_PSUM.

## DONE: seed-3 F0 (2026-11-20 22:17, 241 ssh #768/#772)
- Builder code/f0_seed3.py (e06ce1a7…); deploy tar exec/stage/code_f0.tar 9c2d0d90…; run 94 s, rc 0, RSS 139 MB.
- /home/thsxw/cl436_womd_reader/f0/FEATURES_WOMD_S0_s20261008.csv sha 373b256b273853d4d7b5aa42c3d53d7247f8ed175046c19d13d28ea8e6b0798d
  F0_SEED3_RECEIPT.json ab2fa11f…; seeds 1/2 rebuilt CSV == CL279 files (7dfd7efe…, 9e355d5c…).
- 5858 windows, 4972 replaceable; actions w/o order 2,427,836 each seed; s0_full_match 5858 each; all finite.
- rep view (4972,36) f64le sha: s1 453d46c3…, s2 ea129671…, s3 db861e4c…; all view (5858,20): 6c1c28fa…, 076ccd56…, 91cafa08….

## Scoring kernel decision
- Reader scores ledgers through bound cl131.scoring.score_window (3c8b4678) with ES = bound ego_scorer (2c422b83,
  reference_predictors c742eae5) — identical to CL308 pseudo-truth contract (Z:51 "pure score_window path"). Noise draw rows
  via ES.multimodal_metrics (same primitive). CV via RP.references(history xy, valid) consecutive pair (/DT).
- 12b CV is a different predictor (CL247/CL254: last two valid observed positions, actual frame separation).

## 241 environment
- Python 3.10.22, numpy 2.2.6, scipy 1.15.3; 24 cores; /mnt/evo 214 GB free (keep >=70 GB). Task root /home/thsxw/cl436_womd_reader.
- PYTHONPATH=$C2/code:$V12 with C2=/home/thsxw/cl131/formal_s20261007 (cl131), V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code (cl162).
- CL429 tables in /home/thsxw/cl429_womd_train_tables/out: C_TRAIN_<seed>.npz/_META.json, TABLE_12B_<seed>.json; list
  TABLES_SHA256SUMS.txt f2b79434 (contains RECORDS.npz upstream line). NEVER print values.
- CL308 seal: not produced (resume 3 stopped before R; h5py import blocked model load). Consumer = spec schema + synthetic.

## Formal label-free formats (241 probe #774)
- cache/WINDOWS.jsonl row: window_id, scenario_id, superset_index, status, meta_file, npz_file, meta_sha256, npz_sha256,
  native, deletion, replacement, order (ints).
- meta json: L_w, N_w, cand_ids[L], future_zero, n_occ, scenario_id, slot_ids[15] (ego + occupied + padding), status,
  superset_index, t1{...bools}, window_id.
- cache npz: s0_obj_trajs f32 (15,21,39), s0_obj_trajs_mask bool (15,21), s0_obj_trajs_pos f32 (15,21,3),
  s0_obj_trajs_last_pos (15,3), cand_obj_trajs (L,21,39), cand_obj_trajs_mask (L,21), cand_obj_trajs_pos (L,21,3),
  cand_obj_trajs_last_pos (L,3), w_map_polylines (256,20,29), w_map_polylines_mask, w_map_polylines_center (256,3),
  w_track_index_to_predict int64 (), w_center_objects_world (10,), w_map_center (3,), w_center_objects_type int64 ().
- stage0/windows.jsonl (5,867 rows): scenario_id, superset_index, sdc_id, N, context_occupancy, L,
  context[14]{track_id, object_type, rank, current_valid, current_distance, sorting_distance, history_valid_frames},
  outside[L]{same}.
- EXCLUDED_INPUT_WINDOWS.jsonl (9 rows, formal_v1 root): exception_type, message, file, line, function, scenario_id, superset_index.
- DONE_windows lines "<sha>  <relpath>": CONVERSION_SUMMARY.json, WINDOW_SCHEMA_CHECK.json, stage0/windows.jsonl 968ef870…,
  stage0/crosscheck_200.json, stage0/tensor_crosscheck_summary.json. Formal root also has INPUT_SUMMARY.json, DONE_inputs_shared,
  STORAGE_POLICY.json, CONFIG_DIFF_CL250.json, DONE_conversion.
- ledger INDEX.json: list of {actions, file, scenario_id, sha256, superset_index}; HEADER keys batch_size, cache_index_sha256,
  checkpoint{...}, deterministic, device, gpu, matmul_precision, seed, store, tools_sha256.
- ACTION_IDENTITIES.jsonl row: action_ids [[a_type,o_slot,i_index]...], candidate_ids, order_slots[n_occ], scenario_id,
  slot_ids, superset_index.
- ledger npz: top1 i16 (A,), probs f32 (A,6), a_type i8, o_slot i16, i_index i32, traj f32 (A,6,30,2),
  order_traj f32 (n_occ,6,30,2), order_probs f32 (n_occ,6), order_top1 i16 (n_occ,), full_s0 f32 (6,60,5).

## CL429 table structure (#776/#777; values never printed)
- C_TRAIN_<seed>.npz: cuts f64 (9,), values f64 (10,30,2) -> analysis_core.CorrectionTable(**np.load(..)) (minimum_speed 0.5).
  META keys: cuts, cuts_repr, error_field, file, input_sha256, layer_counts(list 10), load, minimum_speed, n_fast, n_records, rule, seed.
- TABLE_12B_<seed>.json keys: cells_count{cell:int}, component 'x', cv_e, input_sha256, mix_e, n_records, seed,
  small_cell_rule 'n <= 4: count and mean only (no median, no HSM), addendum 04 section 7', times{...}, top1_e, u, weighting
  'record-equal'. Cells: 'P3=static|mid|high' and 'P3=<l>|a0=dec|flat|acc'. Leaf t[src][cell]['t10'|'t20'|'t30'] =
  {mean, median, n} (+hsm for u). T = top1_e['P3=high']['t30']['mean'], n.

## Progress log
- 22:5x dev01 (tar 05088a5b…) spine PASS on 241 (#779): 3 synthetic seeds, census C=158 F=1 cap=1 (equality pass),
  gate computed, items 1-8 rows, boundary: real_constructed 0, real lookups 0, synthetic scans 1/seed; real-mode refusal
  before construction. ~20 s/seed. NOTE: invalid_cached position 9 hit an L=33 scene -> only one L>=32 scene; fix layout.
- Code so far: womdr/{common,draws,items18,scoring,provider,inputs,census,writers,seed_main,entry,hooks,joint_main(stub)}.py,
  standin/{cohort,dev_spine}.py, exec/build_deploy.py, remote/s_10_dev.template.sh (deploy dirs dev_<TAG>, devrun_<TAG>).
- NEXT: arms.py (CL298 core adapter, CL429 C-train), item12.py, noise.py (+N2, CL308 consumer), joint (wrappers, step1a,
  item11, endpoints, readings, forecasts), stand-in harness with 10 classes + independent refs, report.
- 23:3x dev04 (tar 78ad262a…) FULL PIPELINE PASS on 241 (#783 failed CL176 arg bug -> fixed; #788 inspect): 3 seeds with
  stages arms,item12,noise + joint rc 0. joint: thresholds (Delta_W, m_mm ref 20261007), census 3 passers, endpoints
  W1-W4 states (A95) + AF states, W1=W2+W4 identity pass (draw max 1.1e-16), search 'numbers only', retest 'branch 3',
  step1a integrity clean + prefix check true, item11 (stratified NA: undersized cells), 12a pooled, bias reading,
  disclosures 8, forecasts P1-P15/P1'/A1-C1 + counts. Sizes: joint 46 MB (STEP1A_COMPONENTS), shared 25 MB.
- Code modules now: womdr/{common,draws,items18,scoring,provider,inputs,census,writers,seed_main,entry,hooks,arms,item12,
  noise,wrappers,joint_main,step1a,item11,readings}.py; standin/{cohort (base + make_cl429 + make_noise), dev_spine}.py.
- Config keys: formal_root, cache{dir,index_sha256,expected_n}, stage0, excluded, folds, history, s0_features{seed},
  ledgers{seed:{dir,index_sha256,header_sha256,identities_sha256}}, standin_truth, cl429{dir,list_sha256,records_sha256},
  noise{root,manifest_sha256,gate_V_pass}, addendum[path,sha], bound_code{name:[path,sha]}, scorer_dir, frozen_dir,
  stages[...], workers, chunk.
- Remote: exec/remote/s_10_dev.template.sh (build_deploy.py <tar> s_10_dev.template.sh <out.sh> <TAG> "<args>"),
  s_11/s_12 inspect templates (__TAG__). Dirs on 241: /home/thsxw/cl436_womd_reader/dev_<TAG>, devrun_<TAG>.
- NEXT (big): standin/harness.py = ONE invocation running named cohorts (success + stop branches) through the production
  entry, + independent references per class (Receipts/Scalar, Noise, Fit/Annotations, Pair, Draws, Placebo/Profile, Arms,
  Census/Forecasts, Step 1a [separate file ref_step1a.py, NO womdr import], Literals); evidence JSON. Then report.
- Known gaps to report: CL308 real seal schema unknown (consumer schema declared); real provider never run (by design);
  release signature mechanism unspecified (detached-digest + signer fields).
- 2026-11-20 23:2x-00:40: harness 06-11. Fixes: Literals dict keys (06), forbidden_field '…mask' key rename (07),
  rows 209-223/228/229 + receipts binder rows 001-004 (after 07), rows 154/155 (after 08). Extra independent batches
  standin/harness_extra{,2,3,4}.py. run 09 (dev09) 747/747 pass; run 10 (dev10, ionice -c3) starved by I/O pressure,
  left running (ssh_log refuses kill); run 11 = byte-identical rebuild of dev10 (1e6684aa) with ionice -c2 -n7:
  775/775 pass, 10:55 wall. Evidence exec/STANDIN_EVIDENCE_11.json d1333c0e. Row table: 237 D / 18 B / 16 X.
- DELIVERED: REPORT_CL436.md, FREEZE_CANDIDATE_CL436.md (not frozen), CODE_SHA256SUMS.txt, exec/FROZEN_TOUCH_LEDGER.json.

## Supplement 01 (brief cl448\PROMPT_CL436_SUPPLEMENT_01.md 387e3e44, 2026-11-21)
- Real formats probed read-only (#864/#866/#867): CL308 gates GATE_P/T/U/K/PSEUDOTRUTH.json, GATE_R/V_<seed>.json (`passed`);
  SEED_SEAL/SEED_MANIFEST per CL308 pinned consumer code (not yet produced on 241); IDENTITY_MAP.jsonl keys; partition
  HEADER/INDEX keys; CL250 VERIFICATION_PHASE_B*.json seeds.<seed>.gate fields; INPUT_SUMMARY/CONVERSION_SUMMARY keys.
- Production: provider.verify_release (items path+sha, ruling, push commit, cross-binding), receipts.py (bind_controls,
  bind_noise_gates, bind_population), noise.py rewritten to CL308 real layout, seed_main receipts stage, readings rows
  001-004 counts and 269 from receipts, writers RELEASE_<seed>.json.
- Stand-in: cohort make_noise (real layout), make_receipts / make_population / make_release; harness_extra5 (16 rows,
  item 11 large, 12a/12b), harness_supp (release, population, early array, real receipts); item11_large cohort 600 scenes.
- dev12 spine rc 0 (#878). run 13 crashed in make_release (exclusive-create collision across variants; my harness bug);
  fixed (dir per variant) + guarded supplement steps; run 14 = dev14.tar 919072bd launched 02:05 (#912).
- Real CL308 partition 20261006/N1/a0 (in production, 5,5xx/5,858 rows, no RUNS.jsonl): production Seal.partition passes on
  the produced prefix (#892); full partition correctly refused as incomplete (#889).
- ionice changed to -c2 -n7 (supplement: lowest normal I/O priority). ssh resets / timeouts at ~02:30; retry loop.
- run 14 (dev14 919072bd): 1 failure = my readings bug (row 269 census from gate census, no C/F/cap/n) -> fixed (eligibility census + agg n).
- run 15 = dev15.tar e2dc3987 (FREEZE CANDIDATE): 899/899 checks, no step errors, 28:46 wall; evidence exec/STANDIN_EVIDENCE_15.json 34d3b5b3.
- DELIVERED supp 01: REPORT_CL436_SUPPLEMENT_01.md 2dc28d6a, FREEZE_CANDIDATE_CL436.md a9bf1de7, CODE_SHA256SUMS.txt 532280f1; REPORT_CL436.md unchanged.
