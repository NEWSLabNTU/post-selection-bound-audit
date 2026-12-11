# CL436 supplement 02 working notes (review 831757cd; brief 77b17b85)

Per finding: code/spec lines opened, decision, implementation location, stand-in coverage.

## F7 (A) null boundary distances
- Opened: items18.py:51-71; CL250 window_candidates_cl250.py:92-98 (invalid anchor -> current_distance None);
  CL152 cl152_desc.py:156-177 (InvariantFailed unless isfinite(distance) == current_valid on all feat objects; ties = ledger order).
- Decision: implement. Validity tested before conversion; nearest valid candidate; ties by native index; missing when either
  endpoint unavailable. CL152 invariant (finite iff valid) checked on every stage-0 object in label-free preflight.
- Done: items18.boundary_swap (validity first, nearest valid, native-order ties); census.check_stage0_objects in prepare_mapping
  (stop 'stage0_schema' before access). Stand-in: cohort must emit None for invalid anchors (outside and outgoing) -> TODO.

# F20 done: item11.in_covariate_span exact (Fraction rank of integer Gram of doubled ranks); partial NA with reason; unit-tested locally.

## F1 (C) single access
- Opened provider.py old 37-46,177-181,205-300; entry.py 22-39; spec 9,12-13,43,49,441,503.
- Done: provider.consume_attempt (O_CREAT|O_EXCL run/ACCESS_<seed>.jsonl + fsync file and dir, before first lookup, both
  providers); scan/annotations single-use per provider object + synthetic per-process counter; RealProvider requires
  release.VerifiedRelease (token class) and run_dir under verified.run_root; seed_main.check_seed_order (earlier seeds
  'complete' in run/STATUS.json, this seed no state and no ACCESS file); W.seed_state preflight/access/complete/stopped.

## F2 (C) release before seed one
- Done: womdr/release.py (new). verify_release: run_root, seed_order, label-free inventory paths admitted before any hash,
  envelopes CREDENTIAL_<item>.json (item/status/date tz-aware not future/evidence digests/all seeds for per-seed items),
  timestamp record must contain push_commit and ruling SHA, registered checkpoints (also named in evidence), scientific
  freeze commit 25271c86 named in evidence, reader spec + addendum, CL308_ROOT_30.json 30 sets + seed seals, final code
  manifest, standin/independent/scorer evidence result pass + 0 failed + digest, all-seed cross-binding of configured digests.
  match_manifest: mandatory stages arms/item12/noise + noise seal, deployed tree == manifest files, every loaded non-system
  module listed by realpath, third-party versions, cfg_inputs(cfg) == manifest inputs. Real mode: provider.check_source_metadata
  (locator/annotation metadata only).

## F5 / F6 (A/C) real provider
- Done in provider.RealProvider.scan/annotations: source scenario + SDC vs locator vs census row; distinct source per scenario
  (metadata preflight); 30 binary bits; native path only cached and all-valid; centred id/scenario, mask, shape, finite; copy
  30x2; del buffers. Annotations: one read, own TFRecord framing on the same bytes, union of labelers, distinct malformed
  strings per scenario, join map required per annotated final scenario, final roster only. seed_main: annotations after
  eligibility; truth only for cached eligible; gt for any other row stops.

## F10 (B/C) boundary
- Done: womdr/environment.py establish() first in seed (and joint): RLIMIT_CORE (0,0) + PR_SET_DUMPABLE 0, no active swap
  (241 has none, survey ssh #990), thread vars 1, CUDA_VISIBLE_DEVICES '', nice 19, ioprio class 2 level 7 or class 3,
  workers 1, task_root confinement of root and TMPDIR, -B, disk budget + reserve (70 GB on /mnt/evo), MemAvailable >= budget.
  arms workers=1 hard-coded (cl298_core fork pool unreachable). Outer catch BaseException in run_seed/run_joint and entry;
  stop_record writes bounded category/stage only (no detail). entry rc: 0/4/3/5/7/1. Writer: capacity before each write,
  fsync, partial product removed on failure.

## F11 (B) release path
- Done: run/RELEASE.json written once by seed 20261006, later seeds verify equality; RELEASE_<seed> removed from ALLOW;
  run/STATUS.json atomic replace via listed run/STATUS.json.tmp.

## F9 (B) small cells
- Opened wrappers.py 189-205, 395-440; seed_main aggregates; item11.py 35-40; noise.py 292-310; item12.py 101-109,
  173-185; arms.py 121-154; writers.py 47-54; spec 437-452, 538, 546.
- Done: writers.addendum_cell (<=4 distinct supporting scenes: identity strings, support counts, marker only). Applied to
  noise.search_stats (all cells + Spearman support), item12 12a (+ RATIO_COMPONENTS: one suppressed row, no draws),
  arms descriptive, item11 (count only), joint n2_quantities (all cells, Spearman, H'/H). Frozen wrapper means kept,
  bands suppressed in B.mean (T1/T2 and BANDS.json copy). seed aggregates: gate endpoints and all CL197 dicts with
  integer n (value-form ratios, top-5% share, median_ci95) via suppress; history cuts at n<=4. ARM_GAINS `_acted` column
  removed. Bias handoff = E{mean,n}, T{mean,n} only (A95 and ratio removed; ratio computed in joint bias_reading).

## F3 (C) gate receipts
- Opened receipts.py 12-58; seed_main receipts stage; noise.py 64-75; CL308 cl308_cpu.py 28-100,340-372,560-624;
  cl308_gpu.py 236-272,380-460,572-608; cl308_common.py 100-160.
- Done: receipts.bind_noise_gates(spec, seed, roster_totals, cfg): ROSTER/P/T/U/K/R/V/PSEUDOTRUTH/seal/CODE_PIN each by
  own schema. P/T/U: gate name, subset None, expected == counts == totals from this cache (windows, sum_kL, n2, 14 sum_kL,
  sum_k+sum_L), seed_independence, cache_windows binding, producer files == pin; pin lists ROSTER/P/T/U digests.
  K: requested seed's 10 partitions rows + partition_stats + N2 kinds. PSEUDOTRUTH: per_seed[seed] counts, status
  string, real/fixtures passed. R: seed mandatory, coverage, pass flag == numeric_ok & coverage_ok & !t1d_stop &
  (investigation explained if needed). V: seed, shards/equal/actions/files_left. Seal: seed, 10 partitions failures 0,
  gate_receipts_sha256 == bound digests, code_pin_sha256 == bound pin, registered checkpoint, formal ledger trio, cache
  binding, identity map. same_pin_all_seeds. Noise seal mandatory (was optional).

## F4 (C) superset preflight
- Opened seed_main 54-81,138-151; inputs.py 52-66,73-113,126-156; arms.py 45-58,73-88; item12.py 36-42,157-175;
  noise.py 185-191,214-227; scoring.py 49-56; CL152 cl152_desc.py 53,205-224; forward_cl250_r3.py 116-215; cl131
  semantics.enumerate_actions; cl308 Roster 324-395; cl429_tables.py 100-194; cl254 mean_median.
- Done: womdr/preflight.py (new): check_stage_a (5 markers + DONE_inputs_shared artifact leaves), check_cache_superset
  (CL308 roster rules + every NPZ keys/shapes/masks/finite), check_ledger_superset (DONE_ledger contents, header seed/
  store/batch/registered checkpoint, ACTION_IDENTITIES reconciled to cache maps and shard arrays, dtypes, shapes, finite,
  psum 1e-6, first-argmax Top-1 incl. order controls), check_features (history + s0 rows once per cached ID, finite
  columns, L_w), check_cl429 (seed, upstream RECORDS digest, n_records, n_fast, cuts, cells_count sum, every 12b leaf
  schema and small-cell form). header_seed override removed. scoring psum check before pw. CL308 superset shard checks:
  see F8 (NoiseHook.prepare).

## F17 (A) population
- Opened receipts.py 34-43,84-110; readings.py 296-315; item12.py 173-185; spec 24-25,30,164,364,430; CL213
  restart_v2/config_actual_<seed>.json fields; CL211 receipts (category names only); forward_cl250_r3.py 100-116.
- Done: REGISTERED_POPULATION constants (spec row 269 + CL429 36,854 / 19,468 / RECORDS 4e95462a); cfg registered must
  have exactly these keys, real mode must equal the constants; epochs/batch/seed from bound training_config[seed];
  CL429 records + high-speed reconciled; row 002 status = registered tolerance criterion; producer bitwise check
  reported separately. training_records no longer defaults to -1.

## F8 (A/C) CL308 binding
- Opened noise.py 67-267; cl308_cpu.py 176-200; cl308_forward.py 200-311 (VERSION, header, index, zero rows);
  cl308_gpu.py 462-608 (LAUNCHES/RUNS, verify_partition manifest lines, seal); cl308_consumer.py 23-60; cl308_common 426.
- Done: noise.Seal rewritten: seal seed/passed, pin bound (code_pin), manifest+imap digests, imap == independent lexical
  order with w rank, k/L/slots/cands/superset/fold/meta+npz files+digests/formal_shards[seed]==ledger INDEX row/counts/
  null pre-eligibility fields; manifest sorted by path bytes, unique, fields, seed/method/a/amplitude_m, seal files/bytes
  totals; all ten partitions required; per partition exact header dict (version from pin producer_version, seed str, exp,
  amplitude, root_seed, batch 128, store, fields order, row/window order strings, cache, formal ledger trio, checkpoint ==
  seal checkpoint (registered), tools, producer {pin_sha256, producer_files, tools}); INDEX rows w/k/L/n_rows/q/cache sha,
  zero-row convention (file/sha None, bytes 0, no shard), shard file 'w/'+cache npz basename, path scoped, index==manifest
  sha/bytes (no fallback), n_batches, manifest w/q/rows/cache sha; LAUNCHES pin; RUNS identity + last launch digest; root30
  index/header digests; seal partition counts; every shard content (fields, dtypes, shapes, finite, first argmax, N2 key
  dtypes+keys, aligned prefix 448) in prepare (superset, before access); load() re-verifies in run. Missing noise config
  stops (no unavailable branch).

## F12 (A/C) joint handoff
- Opened joint_main.py 29-192; seed_main 225-229; spec 51-62, 441-456; W:83.
- Done: joint_main rewritten: Products (run/STATUS three 'complete' + products_sha256 == seed SHA256SUMS digest; required
  products listed; every read hashes the bytes it parses); FINAL_IDS/INPUT_STATUS/CENSUS/MAPPING equality; INDEX/PREFIX
  receipts from seed-1 manifest; matrix digest + fresh build_matrix digest; prefix receipt recomputed and compared;
  load_ledger exact roster/order, canonical key grid, one-to-one slot/index->ID maps, unique T1 targets; store offsets vs
  ledger counts; window_quantities exact; four source SHAs per CL168 stage (+ CL176 sources incl. CL168 SHA256SUMS);
  verify_stage exhaustive file set; check_triplet reads RUN_CHECKS m_mm, WRAPPER_VALUES meta m_mm and T4 class labels back
  (rc 5 on mismatch); m_mm provenance (reference seed, registered checkpoint, ledger digests, aggregates/windows SHAs);
  T3/T4 for CL176 from sealed CSVs by unique selectors (both T4 counts). ENV.establish + catch-all in joint. seed_main
  writes seed/<seed>/SHA256SUMS.txt and STATUS products_sha256.

## F13 (A) step 1a
- Opened step1a.py 29-160; readings.py 218-223,375-388; harness_more 97-106; spec 59,62,85,121,505; A:394; X:46-56.
- Done: step1a rewritten (passing sources/targets only; failed seeds archived; T needs two passing incoming sources;
  join_source validates seed/ledger/kind, genuine abstention, source positive maximum + tie count, source IDs, target IDs,
  target ledger label; integrity counts; original_implicated). readings: integrity stop -> retest sentences suppressed,
  unissued witnesses and R investigation listed, cleared values labelled 第 10 项不完整、不作判读; original implicated ->
  search/retest held with global flag. Stand-in expectation fix pending (harness_more).

## F14 (A/D) prefix series and CL176
- Opened step1a.py 101-108; wrappers.py 128-138,334-440; joint 103-113; harness 325-354; cl176_cross.py 100-200,300-330;
  cl172_analysis full_fit/window_tables/b7_window; W:78-83.
- Done: cl168_run returns ordinary-path series (transfer and Hbar mean draws on M[:2000]); step1a.compare_prefix compares
  ratio and numerator per draw, defined state, tol 1e-9, stop 'step1a_prefix'. Outgoing ID mismatch stops. cl176_run: B7
  R2 reconstructed via A.b7_window per seed incl NA status; rank census A1 (row/col means) and A2 near-constant counters;
  reconciliation adds both-abstain count vs sealed T4 (row 085), R2 and NA status.

## F15 (A) components and row 158
- Opened item12.py 101-115,180-182; noise.py 295-302; step1a 76-86; joint 131-134; readings 257-293; harness_more 125-142.
- Done: 12a point row stores sums in *_sum; search rho draw components kept; RATIO_COMPONENTS written once by seed_main
  with final_list_sha256 + matrix_sha256 columns (12a + search rho); STEP1A_COMPONENTS same digest columns; row 158
  enumerates registered keys (search 6 stats x 8 sets, N2 7 stats x 2 eps, step1a R/T'/S'/H'/H (+S at 0.1), ordinary T)
  and issues mean or explicit NA with the seeds lacking an operand; RESULTS rows 158.

## F16 (A) readings
- Opened readings.py 75-103,156-183,190-215,319-359,419-425,500-512; spec rows 158-178; A:386-411, 438-490.
- Done: registered sentences from frozen lines (Frozen.quoted / arrows): A:463-464 descriptive, A:480-482 bias, A:485 12a,
  A:448 optional W1/W4 sentence. pass_status labels (two-passer literal / one-passer numbers only / zero-passer NA) on
  pooled arms, endpoints, descriptive, 12a, forecasts; NA rows emitted instead of omitted; per-seed rows for all seeds with
  archive status for failed seeds; zero-passer bias NA, one-passer not applied, P3 不适用 <2; CL197 median/q25/q75 rows and
  rows 021-024 median + median_ci95; 12a rows 163-178; forecast tally adds applicable directions; row 002 note separates
  the registered criterion from the producer bitwise check; CL429 records in 269.

## F18 (D) bands and tolerances
- Opened harness_extra5.py 37-40,64-91,268-316,373-377; harness.py 105-146; harness_extra.py 143-164; harness_extra3.py 25-28.
- Done: every harness close() absolute (tol 1e-9, W:78-82). harness_s02.items_full: own CL197 field arithmetic (n, mean,
  F95 both endpoints, median, q25, q75, median_ci95 for E/H/Hdel/W, suppressed state at <=4) for E, H, W, Hdel, Hdelall,
  Hcomb, random_swap, order x3, boundary, boundary_absolute (null-distance schema, validity first), CV, model_minus_CV;
  ratios 018-020 value + band; gate point/both endpoints/pass; boundary defined count; null-distance case exercised.
  harness_extra5.check_12b: A95 both endpoints per eval cell (own strict band over 20,000 own draws) and absence at <=4.

## F19 (D) independent arms / scorer / step 1a
- Opened harness.py 107-152,243-250,296-354; harness_extra2.py 117-144; harness_more.py 174-178,250-270; harness_supp.py
  136-175; readings.py 123-135.
- Done: production now stops ('arms_identity') when W1 = W2 + W4 fails by scene, point or any draw. harness_s02:
  w_identity (three levels from ARM_GAINS, own draws) + W1 point/both A95 endpoints; arms_kernel (harness assembles the arm
  inputs itself, calls cl298_core.score_ext, compares every arm total/increment, C-train, C-eval per scene and per-fold
  choices/gates/menus); keyed_scorer (CL308 isolated array scorer executed from its bound bytes cl308ref/cl308_kernel.py
  87dd559b vs production score_ledger_window and NOISE_SCORES, keyed by scene/action and scene/method/amplitude/q);
  step1a_all (every STEP1A_COMPONENTS row the reference covers, all 20,000 draws, sums/counts/value/defined; exact key set;
  prefix-series comparison against INTEGRITY; points with passing sources only). Literals: every issued retest sentence
  compared as full bytes; integrity-stop branch records the unissued witness. Tamper: a missing reading fails; fixtures
  re-bound by digest; unbound edit stops rc 7.

## Stand-in real-shape additions (vs CL250 Stage-A writer, CL308 producer, CL429 writer)
- CL250: invalid anchors with current_distance null (outside and outgoing; one scene with every outside anchor invalid);
  cache rows/meta status 'cached', t1 flags, full NPZ key set (s0_/cand_ agent fields, w_ map fields, predicted index 0,
  L = 0 candidate arrays of length 0); DONE_ledger_<seed> marker; ledger header checkpoint with the registered digest;
  canonical ACTION_IDENTITIES; Stage-A markers with DONE_inputs_shared artifact map; INPUT_SUMMARY under the formal root.
- CL308: lexical identity map (w = UTF-8 rank, differs from stored order) with meta/npz files, formal shards for all seeds,
  null pre-eligibility fields; zero-row INDEX entries (file/sha null, bytes 0, no n_batches); shard files named by the cache
  NPZ basename; exact headers (version, row/window order strings, checkpoint dict, producer pin); LAUNCHES/RUNS records;
  manifest sorted by path bytes with seed/method/a/amplitude_m and shard w/q/rows/cache digest; seal with partitions
  counts (zero_count only when > 0), files/bytes totals, gate digests, pin, checkpoint, formal ledger, cache, identity map;
  GATE_ROSTER/P/T/U (subset null, expected, counts with an extra counter, seed independence, bindings), K (all seeds,
  partition_stats, N2 kinds), PSEUDOTRUTH (per_seed, status string), R per seed (one with investigation needed and
  explained), V per seed, CODE_PIN.
- CL429: own seed, upstream RECORDS digest, n_records = P3 cell sum, n_fast = layer sum, error_field e_<seed>, cuts equal
  to the NPZ, a0 cells inside P3 (unestimable records in no a0 cell), an empty cell {'n': 0}, a small cell (count, mean,
  small_cell flag, no median/HSM).
- Population: CL213-format per-seed training configurations; complete registered expectation incl. CL429 counts.
- Release: credential envelopes, timestamp record, CL308_ROOT_30.json, code manifest (tree, external PYTHONPATH modules,
  versions, inputs), run root, label-free roots; 16 refusal variants.
- Branches added: second attempt, out-of-order seed, environment breach, joint without three statuses, registered
  incomplete, epochs changed, Stage-A artifact mismatch, missing CL308 partition, R gate fail, bitwise-only repeat.

# Supplement 03 (brief 373de1ea; resolution check a36b880c; start dev19 af8ee618)

Scope: seven items only; CL308 receipt binding (receipts.py CL308 part, noise.py Seal) untouched.
- Item 1: provider.RealProvider._prepare (config keys, file existence, CL196 Stage0 import + UniTraj root identity, two
  YAMLs, Stage0Dataset, CausalLabels proto import, annotation file existence) runs in the constructor, before
  consume_attempt; check_source_metadata requires a join-map entry for every pre-native scenario, each a non-empty
  {str: int>=1} with the SDC counted once; native preprocess/process run inside _quiet() (stdout and stderr discarded).
  Same-class fixes: exact top-level `id` (converter assertion) instead of metadata/split; (T,1) validity squeezed;
  annotations only after this provider completed its scan (both providers).
- Item 2: standin/rehearse_real.py; training shards 00008, 00020 (/mnt/evo/thsxw/womd_train/converted_v2), 60 natural
  scenes + 2 derived copies with one SDC validity bit cleared (no natural invalid future in these shards); synthetic
  CausalLabels TFRecord with the real proto. Iterations on 241: rehearsal_20a (release builder lacked seed-seal files,
  rehearsal-side fix), rehearsal_b (22/22), rehearsal_c (no natural ineligible), rehearsal_d (23/23).
- Item 3: readings row 007 reads suppressed gate with .get, writes no endpoints, keeps n and state; pool_ok gate on
  pooled arms/endpoints/descriptive at n <= 4; step1a scrubs targets and components at n <= 4; history cuts support =
  scenes contributing history objects.
- Item 4: rows 028 / 033 carry R2 / held-out R2 median, quartiles and F95 median band (none left on 026 / 032); row 002
  count = W when the registered criterion holds, else no count; REGISTERED_POPULATION cl429 fast_records 31,736;
  preflight checks C-train layer total == P3 mid + high; row 269 lists records / moving / high-speed separately.
- Item 5: harness_s02.keyed_scorer adds N2 eps0/eps1 keyed ADE, gain on own S0', scorable state vs CL308 kernel.
- Item 6: cohort N_w = n_occ + L (stage-0 N, meta N_w, history N_w and N/100); PSEUDOTRUTH max_D_mm 0.0; CL429 with
  registered counts (5,118 / 12,268 / 19,468), unequal layers summing to 31,736, cv_e = -u from one shared array.
- Item 7: seed_main.check_existing first in run_seed (before environment and release); a hit returns rc 4 without any
  write.
- Dry runs: harness_20 (cohort layer-sum constant wrong, harness-side), harness_21 (1071 checks, 2 failures: 4-scene
  cohort stops in frozen arm kernel ValueError -> replaced by raised-threshold in-process joint on a base-run copy;
  real SEED_SEAL_20261006 now exists -> binder refuses 'gate P code differs from the producer pin' = review judgement 2,
  deferred; pinned as known state), harness_22 = candidate dev22 c08bc01b: 1077/1077, evidence 5973088f, 34:37.

# Supplement 04 (brief 9808af6f; start dev22 c08bc01b)

Scope: receipts.py CL308 part, noise.py Seal.__init__, plus release.configured_digests (one expression, needed so the
GUARD record and both common versions are release-bound).
- Real wave 1 on 241 (/home/thsxw/cl131/cl308_womd_noise_w1): six shared receipts record deploy_s03 digests of
  cl308_common.py AND sandbox.sh; GUARD_CHANGE_RECORD.json 6dc2126f keeps per-file versions {deploy_s03, w1r3,
  w1r4_now}, reused_receipts by name, reuse_checks.logs counts (is_blocked/unitraj/h5py all 0), dispatches = RESUME3
  13ae51e7 / RESUME4 babba771 (checked against the dispatch files). No stop condition.
- Section 1: code_matches_pin (receipts.py:197-212): pin digest, or (listed by own name in reused_receipts AND recorded
  == deploy_s03 AND w1r4_now == pin), per producer file. GUARD record = 11th bound item, record not gate; R/V now also
  code-checked (pin only).
- Section 2 (plan A, ruling fef85b26): cfg noise.waves list; load_waves verifies later waves vs wave 1 (pin equal except
  common digest, ast table location + line comparison outside SEEDS/LEDGER_SHA/CHECKPOINT/TRAIN_CONFIG, append-only
  tables, deviation names both digests, identity maps equal except new seed's formal_shards). Seal selects its wave from
  its own seal (pin, imap, directory). Real cl308_common.py:119 ALL_SEED_SLOTS sits between the tables; must stay equal.
- Stand-in: two waves (cohort.py:149-445), tampers wave2_common_extra_line / wave2_imap_changes_earlier /
  guard_is_blocked (stop at preflight: the noise hook's Seal runs load_waves first, seed_main.py:136), harness_s04.py
  33 mutation checks, harness_supp real check, standin/real_preaccess.py (real chain to before access).
- Runs: smoke_23 (#1188/1189), dev24 (superseded: unused RECEIPT_GUARD_NAME -> named reuse rule), dev25 harness 1121
  checks / 6 harness-side failures (tamper stage expected 'receipts', actually 'preflight'), preaccess_25: 06 passed to
  before access (Seal 3889 s over 34.7 GB), 07 stops preflight noise_seal; dev26 = candidate (see report).
- Candidate dev26 2e43ebe8 (only standin/harness.py differs from dev25): harness_26 1121/1121 in 13 classes, evidence
  28827eb8, 1:33:46; preaccess_26 rc 0: 06 passed to before access (Seal 5141 s), 07 stops preflight noise_seal,
  evidence 5a98f241. Report REPORT_CL436_SUPPLEMENT_04.md. Not frozen.

# Supplement 05 (brief 8a42ba68; start dev26 2e43ebe8; owner-confirmed widening of plan A)

- Wave 2 may differ from wave 1 in three pinned files only, each "append 20261008": cl308_common.py (supp 04 rule),
  cl308_config.json (JSON: one binds block added, field set == 20261007's, path/sha == TRAIN_CONFIG[08]), sandbox.sh
  (old lines kept as an in-order subsequence; inserted lines = new variables before the A=( array pointing at 08's
  checkpoint / training config / ledger dir / ledger parent, or --ro-bind pairs inside the array binding exactly those;
  ledger may land on the earlier seeds' in-sandbox location parent/ledger_20261008). All other pinned files identical.
- Real: pinned config e713eff6, sandbox 83e468ad (binds at :16-21 / :31-32, brief said 17-21 / 34-35); 08 ledger is
  /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008 while CL308 reads LEDGER_ROOT (phase_b_r3)/ledger_<seed>
  (cl308_common.py:104, 423) -> wave-2 sandbox will likely bind phase_b_s3/ledger_20261008 onto $LEDGER/ledger_20261008.
- Runs: dev27 8dcd4487 quick gate refused on an arbitrary ">= 60 checks" self-count (58); dropped -> dev28 5249ea0e:
  quick gate 97/97, harness_28 1161/1161 (evidence b4a1a6e3, 1:35:40), preaccess_28 06 passed (5698 s Seal; evidence
  6bf63b2a), 07 stops preflight (no seal). Watcher watch07_28 on 241 runs preaccess07_28 once SEED_SEAL_20261007 is
  stable for 15 min (window 40 h from 11-21 22:38).

# Supplement 06 (brief 22efdd7a; ruling RULINGS_2026-11-22_0100 items 1-3; CL308 plan 0dfcb4ea; start dev28)

- receipts.py only: WAVE_PIN_FIELDS without 'config'; each wave's pin config == parsed bound cl308_config.json
  (cl308_gpu.py:424 stores the parsed file); stage.sh all-code digest in {d7a06ea0, 0e88a38b} on both sides then dropped
  from the comparison; ROSTER must be the one listed by the seed's own wave pin (P/T/U still wave 1's).
- Stand-in: pins carry config, all-code carries stage.sh, wave 2 re-runs ROSTER; tampers wave2_pin_config_mismatch,
  wave2_stage_sh_third (preflight), wave2_roster_not_listed (08 stops at receipts, 06/07 complete).
- Positive: harness_supp.real_wave2_proposed_check builds the plan 3.5 layout on 241 (gates_wave1 copies, proposed
  files bundled under receipts_real/cl308_wave2_proposed, wave-2 pin derived from wave 1's, imap + real 08 INDEX) ->
  accepted (5 sandbox lines), 06 binds through gates_wave1, Seal (partitions stubbed) selects wave 1.
- dev29 c38b1237: quick gate 115/115; harness_29 1188/1188 (be1ddd42, 1:26:36); preaccess_29 06 passed (5565 s Seal;
  7bd332a6). dev28 watcher disarmed by a plain file at preaccess07_28; watcher watch07_29 armed. ssh_log default
  timeout is 3600 s -> long waits need --timeout.

# Supplements 07 / 08 (briefs f76c3d99 / f128b931; code unchanged, dev29 c38b1237; freeze paused)

- Wave-1 config repointed to gates_wave1 (paths only); 20261007 passed to before access on dev29 via exec/s07/run_s07.py
  (evidence 5633d208). 20261006 not rerun on the new config (supp 08).
- watch07_29 had already fired with old paths (stopped at pin digest; not counted). First s07 launcher was broken by
  local heredoc expansion and exited at once; after a launch, verify the started marker / process, not the echo.
- Survey: SURVEY_PROJECTION_SIGN_MODULE.md 05660da6; open: empty pools (two Group instances), passers vs all seeds,
  spec output-contract amendment.
