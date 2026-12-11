# Package 1, round 2: specification and self-check, v2 (2026-11-14; resubmission after CODEX_REVIEW_ATTEMPT8)

中文摘要：
- v2 是对第 2 轮复审 CODEX_REVIEW_ATTEMPT8（BLOCK，1 项阻断）的回应，见第 0 节：补上在真实 run v17 工作进程与父进程监督上的收尾故障回归 run17fin（6 个用例全部通过）；按非阻断第 2 项把 600 秒改称工程预留，不再声称由证据推导出上界，也不承诺任意卡顿下必然写成证据。被测模块中只有 run v17 的说明文字有改动（随之 stage v19 的钉住哈希更新）。
- 本文件说明第 1 包第 2 轮的全部改动，供 Codex 第 2 轮代码复审使用。第 1 轮（CODEX_REVIEW_P1_ATTEMPT1，BLOCK）的 7 项阻断和 2 项非阻断，逐项给出通用规则、改动文件和覆盖测试。
- 同时落实三项用户决定：共存放宽（准入只看显存）、修订 v6.1（U 加倍检验与单独批准的 U 前校准批次）、OOM 两层定义。
- 17 条工程取舍已全部实现；偏离设计文字之处和需要披露的取舍单列。
- 所有测试只在 241 上运行（只用 CPU）。新文件只新增、不改已复审文件。
- 仍待用户决定：Q 下 joint 的身份、并行数、Q-b 保护。仍未做：compute_u_v4（单独复审）和第 2 包。

## 0. Response to CODEX_REVIEW_ATTEMPT8 (round 2: BLOCK, 1 blocking item)
| item | change | evidence |
|---|---|---|
| Blocking 1: finding 5 needs a regression through the real run v17 worker and parent supervision | new test_run17_finalization_v1 (suite run17fin) and its fault wrapper run17_fault_worker_v1. The route is the parent's real supervise_and_accept -> real bounded_call (spawned child) -> real training_worker -> real trainer v8 with the captured native model on 40/6 synthetic records, 20 updates; real DiagnosticRecorder, PrefixWriter, records and publication. Only native_types (captured sources) and load_d0_v0 (synthetic data) are replaced, plus exactly one injected fault inside the child. The on-disk artifacts go through failed_run_evidence (recorder files included, observed checkpoint SHA, prefix listing) and stage v19 classify_failure. Cases: control (COMPLETE); post-training budget before provenance (worker_finalization, OTHER time_or_authorization_limit, products absent); recorder close failure (worker_finalization, OTHER configuration_or_contract, recording error `close`); failure after publication (worker_finalization, both products required, the parent's own record attempt keeps the existing worker record); parent acceptance failure (parent_acceptance record bound to the published products); shortened reserve (reserve 40 s, checks slowed 1 s, hard deadline 90 s: the worker ended itself at 54.9 s with a complete record; the parent received the worker's budget failure, not a child termination). No completion receipt and no pending file in any failed case. | t241s2k: 6/6 OK (2,260 s); final bytes: t241s2l (section 8) |
| Non-blocking 2: reserve justification | WORKER_RESERVE_DERIVATION_V2.md replaces V1: 600 s is an engineering allowance (decision 2's floor). The 241 evidence is consistent with it but does not bound every gap; the post-load wait does check; a finite reserve does not guarantee a durable record under arbitrary stalls or I/O failures (missing evidence = stop and report). Run v17's docstring and this self-check use the same wording. | run v17 1892de1e… (docstring and comment only); stage v19 re-pinned: 07d96bb1… |
| Non-blocking 1, 3, 4 | no change needed: the review's closure assessment and acceptance notes. Package-2 items stay deferred as stated. | — |

## 1. Scope and inputs
- Folder P1 = local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1; records in POST_20261113_STEP2_V1.
- Inputs, in priority order:
  1. the user decisions at the end of AMENDMENT_REQUEST.md: coexistence relaxation 2026-11-13; amendment v6.1, user-decided, method review PASS (CODEX_REVIEW_ATTEMPT7); the two-tier OOM definition;
  2. ENGINEERING_DECISIONS_V1.md (17 decisions);
  3. P1_FIX_DESIGN_WORKFLOW_V1.json (16d90f70…);
  4. CODEX_REVIEW_P1_ATTEMPT1/RESPONSE_TEXT.md;
  5. P1_ROUND2_BUILD_BRIEF_V1.md.
- Policy:
  - new file versions only; reviewed files are never edited;
  - every fix closes the whole class (the design's general rule), with the adversarial cases tested;
  - no registered rule changes;
  - tests run on 241 only (user, 2026-11-09).
- Frozen SHAs: P1_ROUND2_FROZEN_SHAS_20261114.txt (all files below). Stage v19 = 07d96bb1… (after the run v17 docstring correction; was ff2255b0… in round 2). Its REVIEWED closure pins the 11 round-2 modules and the 241 a4_action_wire_v3 copy (b1286507…).

## 2. Files
| file | role | replaces |
|---|---|---|
| failure_kind_v1.py | one producer classification of failure kinds; verify_kind; tier-A OOM_KINDS; memory_like labels | run v16 other_kind, trainer v7 local copies |
| e_roster_v1.py | registered D3 roster as code; the separate amendment v6.1 calibration roster; E-det composition | (new) |
| e_attempt_schema_v1.py | frozen attempt/history schema (decision 3); tier-B rulings | (new) |
| eng_gates_v2.py | the only path to ACCEPTED_PASS (classify_segment); calibration classifier (v6.1 item 7) | eng_gates_v1 |
| formal_s6_train_v8.py | NUMERIC-FIRST trainer (per-batch fail-stop, latch) | trainer v7 |
| stabilization_artifacts_v8.py | evidence validation: bitwise, self-sufficient failure records, products, kind re-verification | artifacts v7 |
| lock_q_grid_v2.py | Q grid lock recomputed from histories; canonical lock; server binding; disabled HEAD_DISCORDANT_STOP hook | lock_q_grid_v1 |
| u_approval_check_v2.py | U approval from compute_u_v4 output only; recomputation; candidate binding | u_approval_check_v1 |
| formal_training_boundary_v17.py | closure-only successor plus the recorder choke point; formal gate closed (opens in v18) | boundary v16 |
| formal_training_run_v17.py | preload checks, run-written records, parent failure record, supervise_and_accept, WORKER_RESERVE_SECONDS 600 (engineering allowance) | run v16 |
| formal_eng_coverage_run_v2.py | gate only (E plans and the pre-U calibration plan); no execution route | entry v1 |
| a4_remote_stage_v19.py | stage2_batch scheduler: real batch check, v17r spawn-clock rules, scheduler binding, artifacts v8 classification | stage v18 |
| edet_report_v2.py | E-det release function (local tool, pure) | edet_report_v1 |
| tests + run_server_tests_241s2_v1.py, fetch_server_test_output_241_v1.py, s2_paths_v1.py | 241 test harness | — |

## 3. Findings: general rule → change → tests
| finding | general rule (design) | change | tests (suite) |
|---|---|---|---|
| 1 (branch, roster, lock) | I-BIND: every admitted identity or decision is recomputed from SHA-pinned evidence by a reviewed pure function; no labels, no self-describing rows | u_approval_check_v2 binds the candidate and recomputes g, G, status and U; entry v2 checks the whole plan against e_roster_v1 (roster tool SHA pinned), takes grids from the roster, binds the Q lock (check_lock_binding) and the authorization's lock SHA; lock_q_grid_v2 recomputes the six Q1 classes with classify_segment and byte-compares a rebuilt lock; stage v19 admits one plan, one segment, one lock | eroster, locku2, entry2run17, stage19b |
| 2 (E-det release) | parallelism is released only by a pure, fail-closed function on SHA-bound accepted evidence | edet_report_v2 (three distinct accepted runs of one configuration, roles from batch membership, bit patterns, product checkpoint, integer-microsecond timing); e_roster_v1.check_edet_batch and stage v19 composition; artifacts v8 compares duplicated values by bits | edet2, stage19b, artifacts8 |
| 3 (low-end skip) | ACCEPTED_PASS only after every applicable rule is evaluated by the tool from the admitted roster | eng_gates_v2.classify_segment derives the low-end requirement and reference from the roster; caller-supplied gates, low_end, horizon or zeroed_count refused | rules2 |
| 4 (recorder quota) | every condition the control bytes decide is decided at the gate, before any data, codec, GPU or output action, at one choke point | boundary v17 check_recorder_block in common_gate (RECORDER_BLOCK exact, 320 MiB); entry v2 requires the block; run v17 preload_checks repeats it first in the worker; stage v19 requires equal blocks | entry2run17 (boundary17, preload), stage19b |
| 5 (failure after training) | every reachable outcome leaves one authenticated, self-sufficient artifact written before any supervisor can end the writer | run v17 run_written_record with worker_outputs; record_parent_failure writes its own pending file and links it (never overwrites); supervise_and_accept; WORKER_RESERVE_SECONDS; artifacts v8 expected_products / failed_run_evidence; stage v19 classifies with failed_run_evidence | run17fin (real worker and parent supervision, six cases), artifacts8, entry2run17 (real PrefixWriter prefix → artifacts v8 ACCEPTED), stage19c |
| 6 (V0 masking) | NUMERIC-FIRST: once a numerical fail-stop is observed, the record is NUMERIC with that observation | trainer v8 per-batch fail-stop and latch; artifacts v8 refuses latched-incomplete evidence (decision 11) | trainer8bw, trainer8fr, trainer8ok, trainer8eg, artifacts8 |
| 7 (OOM label) | an acted-on kind is a pure function of evidence in the same record, re-verified by every consumer | failure_kind_v1 single classification; tier A anchored (two-tier decision); verify_kind in artifacts v8 and eng_gates_v2; retry count from the history; tier-B rulings | trainer8ok, artifacts8, eattempt, rules2, tierb |
| NB(a) NOT_STARTED_PAUSED | closed state enums mapped totally at every hop | eng_gates_v2 / e_attempt_schema_v1 NEVER_STARTED includes PAUSED; stage v19 terminal-state invariant and not_started_cause | rules2, eattempt, stage19 |
| NB(b) standalone E CLI | the only route is the walked one | entry v2 main() refuses (exit 2) before reading anything; run v17 preload_checks requires the stage's PASS startup observation | entry2run17 |

## 4. User decisions implemented
- **Coexistence relaxation (2026-11-13):** stage v19 admits on VRAM only (free − our unallocated caps ≥ cap + 2,048 MiB). Other users' processes never block admission and are never signalled.
- **Amendment v6.1:**
  - e_roster_v1 has a separate calibration roster: six rows, full / 3e-4 / qk_rms, 38,400 updates, V0 every 1,920.
  - entry v2 accepts the pre-U calibration plan only with the reviewed excerpt (96ddd879…) and without a U approval.
  - eng_gates_v2.classify_calibration applies item 7 with diagnostic_gates (horizon 38,400, alarm_after 7,680). Malformed evidence is an evidence problem, never instability.
  - u_approval_check_v2 accepts only the compute_u_v4 contract.
  - Calibration rows never enter E.
- **Two-tier OOM:**
  - tier A: anchored torch.OutOfMemoryError or MemoryError, retry-eligible within the registered single retry;
  - tier B: memory_like labels, stop for a user ruling;
  - a pinned ruling of REGISTERED_OOM uses the same single retry;
  - neither tier is instability or a Q-b trigger.

## 5. Engineering decisions (ENGINEERING_DECISIONS_V1): status
1. **Boundary v17 closure-only, formal gate in v18:** done.
2. **One WORKER_RESERVE_SECONDS = 600 s:** an engineering allowance, the floor of decision 2 (WORKER_RESERVE_DERIVATION_V2.md). The 241 evidence is consistent with it but does not prove it sufficient for every gap or stall.
3. **Frozen attempt schema:** done.
4. **Canonical helpers from formal_data_boundary_v3; 241 wire pin:** done.
5. **Paused outcome option A:** batch_status PAUSED_AFTER_FAILURE inside a complete result. The supervisor side is package 2.
6. **v17r spawn-clock rules in stage v19:** done.
7. **One Q lock per plan:** done. The lock SHA is in the authorization; the registry of the first lock per plan is package 2.
8. **Continuation guard:** a pinned continuation record, checked by stage v19.
9. **compute_u_v3:** done and reviewed (ATTEMPT5).
10. **Recorder close failure fails the run:** run v17.
11. **Latched-incomplete evidence refused:** artifacts v8.
12. **OOM before the output exists:** missing evidence; stop and report.
13. **Incomplete E-det triple restarts under a new identity:** edet_report_v2 refuses anything but three accepted runs, and stage v19 never readmits a decided row.
14. **Storage cap re-derivation:** package 2 (C5).
15. **Q joint rows gated on a user decision record:** entry v2.
16. **E-det release:** product checkpoint SHA; snapshot SHA disclosed only; 2 s + 0.1 % tolerance as a constant.
17. **Roster readings:** e_roster_v1 READINGS.

## 6. Deviations and disclosures (for the reviewer)
- **Stage v19, never-started statuses:**
  - The statuses stay the three of e_attempt_schema_v1. A clock-consistency stop or an exhausted spawn-late run is NOT_STARTED_DEADLINE, with `not_started_cause` CLOCK_INCONSISTENT or SPAWN_LATE and the stop sample. This deviates from v17r's own literals.
  - The terminal invariant allows exit 3 or 5 admissions for never-started rows. The design text names exit 3 only, because v17r adds exit 5.
- **Stage v19, spec and result schemas:**
  - spec skillformer_stage2_batch_v2 (exact keys, with `continuation`);
  - result skillformer_stage2_batch_result_v2;
  - output directories must be `<root>/<run_id>/training`;
  - both supervised deadlines (monotonic and UTC) come from the package-2 supervisor.
- **Stage v19, E-det pair:** the pair needs `edet_pair_parallel_authorized: true` in every run's authorization (pending user matter). Other batches keep max_parallel from the approved spec (build brief).
- **edet_report_v2 vs. its design:**
  - It takes {request_raw, completion_raw, returned} per run and recomputes acceptance with artifacts v8 complete_run_evidence plus the completion receipt, instead of a `verdict` label (stronger under I-BIND; C7 does not exist yet).
  - The registered preregistration SHA is an argument (a registered constant), checked against every provenance.
  - The plan is the whole-branch E plan v2 (the E-det segment is derived), not a segment-only plan.
- **u_approval_check_v2:** the user confirmation record must be canonical bytes, as its docstring states. The code first allowed non-canonical bytes; fixed before freezing.
- **COMPUTE_U_V4_SHA256 placeholder:** it stays a placeholder, so every U approval is refused. u_approval_check_v2, and with it stage v19's REVIEWED, is re-frozen when compute_u_v4 is frozen.
- **Test harness:**
  - s2_paths_v1 puts the closure folders on sys.path and checks every frozen pin.
  - The trainer suites are split for 241's CPU time: trainer8bw 9,000 s, trainer8eg 4,200 s, trainer8fr 9,000 s, trainer8ok 18,000 s. The unsplit trainer8 suite was dropped as a duplicate.

## 7. Adversarial cases (selection; each is a test assertion)
| # | case | expected | suite |
|---|---|---|---|
| 1 | U output v2 or v3; STOPPED_REPORT; a recorded U, g, G or status that disagrees with the recomputation; G exactly 0.01 | refused; U_max at G = 0.01 | locku2 |
| 2 | confirmation naming another output, U or candidate; plan of branch L; plan U as float | refused | locku2 |
| 3 | lock built for another plan, U or approval; added key; other tool SHA; hook flag on; Q2b under Q-a | refused at the server binding | locku2 |
| 4 | Q1 with one accepted stability failure, the rest unresolved | Q-b (registered rule; hook disabled) | locku2 |
| 5 | e_run_id outside the plan; training block differing in lr or attention; lock on Q1; Q2a without lock; joint row without an APPROVED decision | refused by entry v2 | entry2run17 |
| 6 | calibration plan with another excerpt, five rows, a lock, candidate L, lr 1e-3 | refused | entry2run17 |
| 7 | recorder cap 321 MiB or 64 MiB; float cap; int anomaly_norm; missing or extra key; codec-1 with a block | refused before any data or GPU action | entry2run17 |
| 8 | worker without a PASS startup observation, cap mismatch, undisclosed timing | refused in preload_checks; no data load or GPU spy called | entry2run17 |
| 9 | parent failure after a written candidate | run-written record ACCEPTED by artifacts v8, products bound; an existing record is kept; no pending file left | entry2run17 |
| 10 | batch with two segments, plans, locks, caps or purposes; differing recorder; D6 order broken; output inside the batch dir; shared attempt id | refused by check_batch | stage19b |
| 11 | E-det pair without the flag, one flag only, serial pair, pair plus solo, parallel solo | refused | stage19b |
| 12 | continuation: decided row; spent retry; unruled tier-B; repeated attempt id; other plan or segment; row outside the batch; duplicate JSON key | refused; never-started and single-OOM histories accepted | stage19b |
| 13 | clock skew 5 s; deadline short; authorization expiring | NOT_STARTED_DEADLINE with cause CLOCK_INCONSISTENT / DEADLINE; nothing spawned | stage19 |
| 14 | late spawn once / always | readmitted / NOT_STARTED_DEADLINE cause SPAWN_LATE | stage19 |
| 15 | run-one without state, from another parent, after the batch, with the old state schema | exit 2 before any closure load; late spawn exit 5 | stage19 |
| 16 | inconsistent end state (pending, PAUSED without pause, pause naming a success, never-started with a training dir) | refused; no result written | stage19 |
| 17 | failure record flipped to NUMERIC; another identity; over its cap; stray pending prefix file; orphan checkpoint.pt; symlinked record | OTHER_FAILURE (INVALID) | stage19c |
| 18 | tier-B ruling for a tier-A, NUMERIC or passing attempt; differing label; local time; blank reply | refused | tierb |
| 19 | tier-B unruled / REGISTERED_OOM / NOT_OOM / after a tier-A retry | stop / INFRA_RETRY_ONCE / stop / INFRA_RETRY_SPENT (E and calibration) | tierb |
| 20 | E-det: overlapping windows; throughput below 1.2×; overlap below 90 %; differing loss bits; timing outside admission; clock disagreement | release 1 with that reason | edet2 |
| 21 | E-det: other plan SHA; two runs; receipt for another provenance; requests differing outside per-run keys; shared attempt; non-canonical request; swapped roles; paused batch; spec off its pin; garbage | release 1, not_established, never raises | edet2 |
| 22 | bits(): -0.0 vs +0.0; int; NaN; bool | different / refused | edet2 |
| 23 | OOM phrase in a RuntimeError, NotImplementedError, foreign class or OSError | not tier A (other_exception / io_error) | trainer8ok, artifacts8 |
| 24 | real worker: budget after training, recorder close failure, failure after publication, parent acceptance failure, shortened reserve | the expected OTHER records; no receipt; existing record kept; record complete before the hard deadline | run17fin |

## 8. Test evidence (241, CPU only; records in P1/SERVER_TESTS/<label>)
- **Final bytes (run v17 1892de1e…, stage v19 07d96bb1…), t241s2l:** eroster 18, eattempt 6, tierb 4, locku2 6, stage19 14, stage19b 3, stage19c 2, entry2run17 9, rules2 25 (1 skipped, as below), artifacts8 17, edet2 4, run17fin 6 (2,278 s): all OK (outputs fetched: SERVER_TESTS/t241s2l/FETCHED). The trainer suites below were not rerun: trainer v8 and their test files are unchanged, and they do not import run v17 or stage v19.
- **run17fin first passing run:** t241s2k, 6/6 OK. (t241s2j failed 6/6 in 9 s on a recursion bug in the test's own fault wrapper, fixed before t241s2k.)
- **Frozen bytes (all modules under review as frozen; every suite passed):**

| run | suite | tests | result |
|---|---|---|---|
| t241s2d | eroster / eattempt / tierb / locku2 | 18 / 6 / 4 / 6 | OK |
| t241s2d | stage19 / stage19b / stage19c | 14 / 3 / 2 | OK |
| t241s2d | entry2run17 / artifacts8 | 9 / 17 | OK |
| t241s2d | rules2 | 25 | OK (1 skipped: the preregistration file is not in the test copy; only the literal was checked) |
| t241s2d | trainer8fr | 16 | OK (1,456 s) |
| t241s2e | trainer8bw | 5 | OK (3,497 s) |
| t241s2g | edet2 | 4 | OK |
| t241s2h | trainer8ok | 1 | OK (1,067 s; memory guard never triggered) |
| t241s2i | trainer8eg | 3 | OK (515 s) |

- **Test-harness fixes during these runs (tests only; no module under review changed):**
  - t241s2f trainer8ok, first attempt: SIGKILL (exit 137) a few minutes in, the same as the earlier "Killed" of trainer8f in t241s2c. The likely cause is the kernel OOM killer on 241 (128 GB, no swap, shared): re-raised exception objects kept every finished training's frames alive.
    - The fix is in test_trainer8_v1.run: it clears the traceback chain of caught exceptions and checks RSS after every training (12 GiB guard; the test fails rather than strain the server).
    - The kernel log is not readable without root (SERVER_TESTS/MEMCHECK).
  - t241s2d trainer8eg: test_oom_type_guard_and_single_source searched the trainer's text for "import formal_s6_train_v7", which its docstring contains ("v8 does not import formal_s6_train_v7"). The test now checks the syntax tree's import statements; v8 imports failure_kind_v1, v6 and v2, not v7.
  - trainer8fr and trainer8bw ran with the earlier test_trainer8_v1 bytes (before these two harness fixes, same tested logic); trainer8ok and trainer8eg ran with the final test bytes. The final test file SHAs are in P1_ROUND2_FROZEN_SHAS_20261114.txt.
- **Before freezing (same logic):**
  - t241s2a stage19 14/14 PASS;
  - t241s2b all fast suites PASS except rules2 (a test bug, fixed);
  - t241s2c rules2 PASS;
  - trainer8b 3 bitwise tests PASS before its time limit;
  - trainer8f 3 tests PASS before its time limit.

## 9. Open issues (not in this round)
- **compute_u_v4:** separate review; then the U approval constant and the re-freeze.
- **Package 2:**
  - supervisor and accept successors: result v2 schema, the not_started_cause pass-through, paused terminal path, both deadlines;
  - C7, emitting e_attempt_schema_v1 exactly;
  - common v25: the coexistence cascade and the storage re-derivation;
  - the first-lock-per-plan registry;
  - the walk of the real entry on a policy copy to the SSH boundary.
- **Local tools:** make_e_plan_v1, q1_results_collect_v1.
- **Pending user matters:**
  - joint identity under Q (entry v2 refuses Q2a/Q2b joint rows until a decision record exists);
  - parallelism (the E-det pair flag);
  - Q-b protection (HEAD_DISCORDANT_STOP stays disabled).
