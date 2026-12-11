# Package 2b implementation: self-check v1 (2026-11-14)

中文摘要：
- 第 2b 包按设计 V3（CODEX_REVIEW_ATTEMPT20 PASS）实现完毕。新代码在 `P2B/`，执行链 v26 在 `CHAIN_S2E/`；由冻结文件改出的文件都有生成脚本（`P2B_BUILD_PARTS/`），可逐字节复现。冻结的 2a 字节一个都没动（13 个文件 sha256sum -c 全部 OK）。
- 241 上的测试全部通过：
  - 2b 的 p2bunit 8/8、p2bledger 3/3、p2bprep 4/4（t241p2b4），life2b 4/4（t241p2b6）；
  - 2a 各套件原样复跑，全部通过（t241p2b5）；
  - 本地走查 ws2e_w2 与 2a 的走查一致。
- 第 2 节列出与设计措辞不同的实现细节和原因。最大的一项：E-nf 只交付计数核心，服务器上的只读 V0 闸门留到后续 stage v21。
- 第 4 节列出测试中发现并已修好的缺陷，第 5 节列出没有覆盖的部分。

Design: PACKAGE2B_DESIGN_ADDENDUM_V3.md (c5655297...), self-check V3, carry-forward P2B_DESIGN_CARRY_FORWARD_V1.md. User decisions: AMENDMENT_REQUEST.md, 2026-11-14 entry (10:13:32Z) and its supplement (11:33:47Z, broad reading).

## 1. File map
| design | file | how produced |
|---|---|---|
| 3 roster v2 (Q1c, plan schema v3) | P2B/e_roster_v2.py | derive_e_roster_v2.py from frozen v1 |
| 7 schema / gates | P2B/e_attempt_schema_v2.py, eng_gates_v3.py | derive_schema_v2_gates_v3.py (import swaps only) |
| 4.1-4.3 lock | P2B/lock_q_grid_v3.py | new |
| 4.4 registry | P2B/q_lock_registry_v1.py | new |
| 6.1 plan generator | P2B/make_e_plan_v1.py | new |
| 6.2 Q1 collector | P2B/q1_results_collect_v1.py | new |
| 5 E-det | P2B/edet_report_v3.py (derive_edet_report_v3.py); edet_triple_state_v1.py (new) | |
| 7 E entry | P2B/formal_eng_coverage_run_v3.py | derive_entry_v3.py |
| 8 C10 | P2B/enf_count_v1.py (counting core) | new; server gate deferred (2.1) |
| 7 stage | P2B/a4_remote_stage_v20.py | derive_stage_v20.py (closure pins computed from P2B) |
| 2, 4.4, 7 ledger | P2B/attempt_ledger_v2.py | derive_attempt_ledger_v2.py |
| 3-7 batches | P2B/prepare_step2_v2.py | new |
| 7 chain | CHAIN_S2E/a4_action_common_v26.py | derive_common_v26.py |
| 7 chain | CHAIN_S2E/ supervisor v17, remote v18, accept v17, accept_evidence_v2, gate v26, runner v26, executor v16, bindings_s2_v2 | derive_chain_s2e.py |
| 9 walk | CHAIN_S2E/walk_s2_v2.py | from walk_s2_v1 (test tool) |

## 2. Refinements and deviations (with reasons)
1. **C10 delivered as the counting core only (deviation from design 7/8, which put enf_readonly_eval in stage v20).** The server side needs a V0-only authorization gate outside boundary v17's common_gate: it accepts only formal_training / calibration_pilot and requires the D0+V0 roles. That is a new gate path that needs its own careful review. E-nf runs only after all E batches, so it is deferred to a later stage version (v21) with its own review; stage v20 states this. enf_count_v1 implements the counting loop, completeness, numerator, denominator, pooling and the null proportion exactly as design 8 and review round 1 B1 specify.
2. **Stage v20 closure keeps e_roster_v1 and e_attempt_schema_v1 beside v2.** The unchanged u_approval_check_v2 imports e_attempt_schema_v1 (strict_loads), which imports e_roster_v1. Test t241p2b2 found the missing import (section 4). Distinct module names prevent shadowing.
3. **Plan-folder ownership by a separate owner file** (`<plan8>/LEDGER_OWNER.json`), not a field in t0 as design section 2 wrote. The transition record's exact key set is frozen in the shared format, and a new key would make v1 and v2 records differ. In addition, ledger v2 refuses the calibration plan schema, and schema v1 refuses v3 E identities, so neither ledger can write the other's rows.
4. **First-lock freeze in the ledger keys on the existence of QLOCK/lock.json.** q_lock_registry_v1 is its only writer, and it writes lock.json only after its own checks. An incomplete registration (lock.json without lock_registration.json) is refused by the registry reader.
5. **The frozen snapshot carries the gates.** prepare_step2_v2 writes `task/gates.json` (registered lock SHA, Q1c gate, E-det triple state) and, for lock-gated segments, `task/q_lock.json` as launch control files. common v26 rebuilds the snapshot {histories, rulings, gates, lock} from the launch payload's pins, so validation never reads the live ledger or the registry (as 2a review B3 required for histories). The plan folder content (`plan/e_plan.json` plus the three U source files) is also emitted by prepare, so common v26 checks it as v25 did.
6. **Batch rows from the roster.** common v26's batch_row / e_row derive a run id's (segment, row) from e_roster_v2 through make_e_plan_v1.segment_rows, the plan's own generator, by trying both allowed U values and matching the request's updates. E-det rows have updates 960 for either U. No plan file is read on that path.
7. **Entry v3 keeps `_ucal_gate` as unreachable code** (derived bytes; eng_gate refuses any plan schema other than e_plan_v3 before it). Removing it would widen the derive diff for no behaviour change.
8. **Parallel flag semantics.** common v26 requires `edet_pair_parallel_authorized` to be present and true exactly for a two-lane batch without a triple-state pin (the E-det pair), and absent otherwise. Stage v20 refuses the flag outside the E-det pair batch and requires equal triple-state pins on two-lane Q2 batches.
9. **Collector report.** results.json carries per row the class, closeout, stop_reason, gate values and the history's verified gate_inputs (step-0 V0 and the 20 V0 points). REPORT.zh.md shows a table of class, stop reason, step-0 V0 and median of the last five points, and lists the Q1c rows that block stage 2.
10. **Q1c proceed record** schema skillformer_user_decision_v1, matter q1c_stop_proceed, decision PROCEED_TO_STAGE2, bound to the row's current history SHA. A pending launch on a Q1c row also needs either its closeout or a proceed record.
11. **Triple state "never trained"**: every attempt is an evidenced NEVER_STARTED stage-1 record (or no attempt). A transport-failed or UNKNOWN attempt does not count (carry-forward item 1). prepare v2 refuses a pair continuation in which a member has a training attempt.
12. **E-det report schema v3** and stage batch schemas v3 (spec, state, result), so 2a and 2b records never cross-validate.
13. **Ruling timestamp** must be UTC with a trailing Z (lock v3 UTC_RE).

## 3. Tests (all on 241, CPU, nice 10, four threads; each run after a read-only probe and INSPECTION.json)
| design test / carry-forward | suite / record | result |
|---|---|---|
| 1 roster v2 | p2bunit test_1 | pass |
| 2 lock table (incl. same/opposite-head H, EVIDENCE_INCOMPLETE O/H) | p2bunit test_2 | pass |
| 3 rulings | p2bunit test_3 | pass |
| 3b tier-B before registration (REGISTERED_OOM retry, NOT_OOM) | p2bunit test_3b; life2b f2 (prepare/ledger chain) | pass |
| 4 registry | p2bunit test_4; life2b f1 (collector registers, Q1 frozen) | pass |
| 5 parallelism | p2bprep test_1-6 (real stage v20 check_batch) | pass |
| 5b E-det progression (all section-5 rules; both-pair OOM INCOMPLETE; whole-pair and solo requeue; tier-B both ways; exhaustion) | p2bunit test_5b | pass |
| 6 make_e_plan | p2bprep setUp/test_1; p2bunit test_1 | pass |
| 7 stage 1 end to end, Q1c stage-2 gate | life2b f1, p2bprep test_5 | pass |
| 8 C10 counting core | p2bunit test_8 | pass |
| 9 walk | CHAIN_S2E/test-evidence/ws2e_w2/WALK_RESULT.json | one injected SSH call per step; launch pending; stage-1 transport recorded |
| 10 2a untouched | sha256sum -c P2A_FROZEN_SHAS (13 OK); t241p2b5 ledger1 16, prep1 3, ubuild1 6, chain1 3, life1 4 | pass |
| closure completeness (from defect 4.1) | p2bunit test_9 | pass |
| chain boot and C7 for E rows | life2b r1, r2 | pass |

Final records: SERVER_TESTS_t241p2b4.log, t241p2b5.log, t241p2b6.log (POST_20261110_FORMAL_CHAIN_V1), probes s241p_p2b4..6.

Declared patches:
- p2bprep test_6: the E-det determinism report, which needs real E-det training evidence, is replaced by a release-2 report dict. The triple state, its pin and every other check run unpatched.
- life2b Frozen: the bundle composition and the template-launch location, as in life1.
- life2b Remote: task_config, plan_rulings and readback_plan for the synthetic batches, as in life1.
- The walk: a policy copy in which the live calibration batch's occupancy is marked RELEASED (walk w1 showed the correct refusal).
- U sources: the synthetic consistent U output and confirmation, labelled TEST.

## 4. Defects found and fixed during testing
1. **Stage v20 closure missing e_attempt_schema_v1** (t241p2b2; real defect): fixed in derive_stage_v20.py. Generalized with p2bunit test_9, which parses every closure module's imports at any depth.
2. **Test helper**: `gatefail` passed to test_rules_v2.attempt, which has no such kind (t241p2b1). Fixed in the test.
3. **Test exception type** for the E-det pair at max_parallel 1 (refused by roster v2's RosterError) (t241p2b3). Fixed in the test.
4. **Inspection records**: the GPU note of s241p_p2b3 was parsed from the probe command text. An ERRATUM.txt sits beside it. Later records parse the GPU line itself.

## 5. Not covered here
- The C10 server gate and worker (2.1).
- E-det from real training evidence (the release rule itself is edet_report_v2's, reviewed; v3 changes only schemas and imports).
- The joint positive path (no user decision record exists; joint rows are refused, as tested).
- The Q2a branch end to end (symmetric to Q2b; the Q-a lock and the Edet_Qa batch are exercised in life2b f1).
- The first real batch-E actions, which are the end-to-end demonstration, as for 2a.
