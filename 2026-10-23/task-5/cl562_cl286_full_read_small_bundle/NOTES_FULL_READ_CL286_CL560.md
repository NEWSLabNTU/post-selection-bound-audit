# cl562 working notes (CL286 full read after user's 10:54 order) — started 10:55
User order 10:54: read ALL of (new design; report 125+; P7 result, comparison JSON, diffs; fixtures, drivers, compare scripts; P2,P3,P5,P6,P9,P12,P13 raw outputs), check item by item, then a NEW dispatch. cl561 NOT sent (void). 10:56: invoke the 4 skills (done).
T5 base: cl286_noise_controls_execution (= X). cl560 dir = X/amendment04_revision09_cl560 ; cl558 dir = X/amendment04_revision09_cl558_retry

## Read in full so far
- DESIGN_..._CL560.md (115 lines, fe4c2629) full.
- Report cl560 1-124 re-read; 125-216 index; 217-1135 = 35 raw tool calls, scanned by script: no destructive command executed (hits: python `del`, 'kill' in design text, assembler's pattern list). One recursive file-name search `rg --files X -g *cl155*` inside own named folder.
- P7: P7_RESULT.json 64/64 ok true, rc 0 (run & collection), timing matches report. p7_guard_overlay.py, p7_remote_case_cl560.py, run_p7_cl560.py, prepare_p7.py, before/collect query, diff: all read.
  * P7 imports cl286_truth from cl558_p2_01/amendment04 = REV 08 (production_truth_sha256 c3f83f21). I AST-compared the 13 tail statements: identical in 08 (lines 967-1002) and 09 r1 (1046-1081). So P7 transfers, except receipts in 09 carry `raw_gains` dict into report['accesses'] -> render(json.dumps) : not exercised by P7 (trivial).
- 3 source diffs read in full: controller line 208 (3 text branches), roles 3 insertions (raw_gains chunks kept in memory for whole A search), truth persist_raw_gains (634-710) + call 770-771.
- 09 r1 truth.py run_role / child_role / run_truth_stage / main read (711-800, 940-1131).
  * RISK-A (mine): persist_raw_gains is called BEFORE atomic_record(actual.json) and send. An OOM *kill* (not MemoryError) during concat/savez (≈3 copies of raw in RAM) kills child after truth access complete -> parent EOF -> interrupted receipt -> stopped; continuation refuses reopen. Access spent, run dead. Also chunks retained during search (inside access). So full-scale N peak RSS is the decisive measurement. Design §6 lists it as residual "not simulated".
  * line-208 third branch ("未尝试") only when A receipt lacks raw_gains = failed A role; no P14 sequence reaches it.
- P14 drafts read in full: p14_common, entry, roles, runtime, writer, capture, lock_holder, prepare_remote, compare.
  * harness patches live in parent; children get them because p14_entry runs install() at module level (spawn re-imports main). OK.
  * RISK-B: p14_runtime inserts ROOT/amendment04 and cfg cl131_root at sys.path[0] in every process (parent+each child) -> can MASK a sys.path regression of the 11-22 kind (child importing wrong module). ROLE_SPAWNS records only a hash of sys.path in parent.
  * clear_refs failure -> exception inside patched writer -> run_role marks role stopped -> sequence dies (design: fail & stop). No fallback implemented (cl561 §2.2 fallback not in draft). F1/F2 use same wrapper => running F first probes clear_refs on 241 in minutes.
  * design has NO normal small sequence on 09 r1; F2 has A2/A3 written + full raw-vs-reduced check; F1/F2 reduced payload compared byte-for-byte to rev-08 baseline cl558_p2_01. ack-timeout+continue only in N (C1).
  * compare: every positive slice (N: 3x8x2455) reduce_draws == reduced payload; P32>0 for N; ROLE_SPAWNS == 15 roles in order; 6 cross completed.
## Still to read
cl286_roles.py (09 r1) full; fixture_distinct_scorers.py; p14_native_driver.py; package_p14_draft.py; PRODUCTION_COMPARISON.json; cl558 report body (P numbering); raw outputs P2,P3,P5,P6,P9,P12,P13; controller line 208 full; persist_role_result content (byte-compare feasibility).

## 11:04 — all listed items now read. Additional findings
- package_p14_draft.py full: candidate root MUST stay `...\amendment04` (payload `candidate/` = package dir; prepare_remote imports from ROOT/candidate). Right count is 16. "18" = whole candidate_r1 (16 + 2 in amendment04_authority). => cl561 §1 (unsent) was WRONG (my error: read only lines 18-19).
- stage-1 list: 18 rows for candidate_r1, 0 mismatches (my script), 16 under amendment04/. 08 vs 09 r1: 16 files each, only controller/roles/truth differ (my script). P2 remote core hashes == local 08 candidate.
- P2/P3 raw: 15 roles completed opens=closes=1, spawn order exact, parent sys.path hash constant over 15 spawns, 6 crosses, log copy = formal + 15 entries 47..61, marker 1; P3 89/89, generation 2. P5 raw: sys.path baseline==after, 5 receipts, 7 checks. P6 raw: 27 rows match report. P12/P9/P13 raw match stage-2 report (6 cases x 1,688,922 action rows; 12 SHA equal; P13 launch proxies 0-1 s, load 69).
- P12 => actions per (seed, share) = 1,688,922 rows incl. deletions => draws per share <= 1.69M => raw gains per A role <= 8 x 1.69M x 8 B = 108 MB (inference). OOM risk small.
- fixture_distinct_scorers.py (4267c3d3) full: MemoryRoles.search -> super().search (raw_gains set); small fixture L_w=1,k=14; u32 n_windows 0 => P32 None always in small.
- persist_role_result payload has no identity => byte compare vs cl558_p2_01 feasible.
- CANDIDATE FACT: cl286_preflight.py:316 hard-codes training PID 588710; training_epoch_check called only at preflight.py:623,638 (step h). cl286_truth.py truth stage never calls it. Draft harness: only prepare_remote.monitored (N baseline) calls it. => 30-min rule not enforced during truth stage / N main sequence; and monitor is tied to one past process. To raise with user before N / formal preflight.
- Small bundle = F1 + F2 only gives: writer written branch (F2 A2,A3), 4 not-written branches, line-208 two texts, 15 roles/6 crosses/47-61/publication on 09 r1. No ack-timeout on 09 r1 at small scale (N has it; new lines not involved) -> not added.
- cl562 ruling: packaging count fix; small bundle may run now; N not approved; ask Σ n_occ·L_w and PID 588710 state read-only.
- 11:06 also read: cl558 p2_r1_native_driver.py, p3_native_driver_r1.py, collect_small_fixture(_remote)_r1.py; cl540 p2_remote_entry.py, p3_remote_entry.py, p5_remote_case_r1.py, p2_fixture_bootstrap.py, p2_remote_builder.py, p6_remote_counts_body.py, p3_original_assertions.py. They do what the reports say. P2 fixture guard also forbade the real prediction root (bootstrap:15) -> added to small-bundle requirement.
- Not read: base64 payload bodies inside p2_r1_upload_and_build.py / p3_upload_and_build.py / p5_upload_and_run.py / p7_upload_cl560.py (members' SHAs are checked by the run scripts); report-assembly helpers; p14_scale_facts.py (never ran).
