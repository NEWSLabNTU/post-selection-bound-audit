# Package 2d: implementation self-check V1 (2026-11-15, Taipei)

中文摘要：
- 第 2d 包（修订 v6.2 时限延长）按已通过的设计 PACKAGE2D_TIMELIMIT_DESIGN_V2.md（复审 ATTEMPT32 PASS）实现完毕。
  - 6 个派生模块和执行链 s2t 的 9 个文件都由生成脚本对冻结源做断言替换得到，重跑后 15 个文件逐字节一致；
  - 新模块只有 u_extension_view_v1。
- 241 测试（CPU、nice 10、4 线程，先只读探测并写检查记录）：
  - t241p2d1：发现 3 处测试代码问题，已核实都不在受审模块；
  - t241p2d2（最终字节）：9 个套件全部通过。2d 有 p2dunit 8、life2d 4、p2dview 5；2a 有 ledger1 16、prep1 3、ubuild1 6、chain1 3、life1 4，另有 computeu4 5，均原样复跑。
- 本地走查 ws2t_w1 到 SSH 边界为止：动作窗口 124,380 秒；每步恰好 1 次注入的 SSH 调用；三行的 k2 发射前已登记，读回失败后记为 stage1_transport。
- 冻结清单复核：2a 13 个、2b 37 个、2c 21 个、第 1 包 38 个，全部 OK。
- 与设计不完全一致或未覆盖的地方，第 2、5 节逐条写明，最主要的四处：
  - stage 拒绝在 check_continuation 层测试；完整的 check_batch 要从服务器路径加载代码包，测试不上传代码包；
  - 被篡改的延长记录在准备阶段由账本读取先拒绝，抛的是 LedgerError，不是 PrepareError；两种情况都不写任何文件；
  - build_u_inputs_v1t 没有专门测试；
  - p2dview 和 computeu4 一样，替换了 H 臂。

## 1. What was built
| file | how | change |
|---|---|---|
| P2D/e_attempt_schema_v1t.py | derive_schema_gates_ledger_v1t.py from frozen e_attempt_schema_v1 | ORIGINAL constants, extension record, `_validate_extension`, `is_extension`, TIME_LIMIT_EXTENDED disposition, history and requeue rules (design 3.1) |
| P2D/eng_gates_v2t.py | same script, from eng_gates_v2 | imports v1t; FAILED_ACCEPTED last attempt with a validated record gives REQUEUE_UNDER_APPROVAL / TIME_LIMIT_EXTENSION (3.2) |
| P2D/attempt_ledger_v1t.py | same script, from attempt_ledger_v1 | imports only (3.3) |
| P2D/a4_remote_stage_v19t.py | derive_stage_prepare_build_v1t.py from stage v19 | REVIEWED adds the t pins; check_continuation imports v1t/v2t; calibration purpose only (3.3) |
| P2D/prepare_step2_v1t.py | same script, from prepare_step2_v1 | config keys `v62`, `entries_root`; the cap rule in both directions; `verify_original_evidence` before any batch with the record (3.4) |
| P2D/build_u_inputs_v1t.py | same script, from build_u_inputs_v1 | ledger v1t (3.6) |
| CHAIN_S2T/ (9 files) | derive_chain_s2t.py from frozen CHAIN_S2 | common v25t: `v62_cap_rule` at the end of task_config replaces the single 6 h check; every module name t-suffixed in imports (3.5) |
| P2D/u_extension_view_v1.py | new | `view` and `bind` (3.6; round 1 B1) |
| CHAIN_S2T/walk_s2t_v1.py | derive_walk_s2t_v1.py from walk_s2_v1 | test only |
| tests | new | P2D/test_p2d_units_v1.py, test_p2d_view_v1.py, test_p2d_lifecycle_v1.py, p2d_fixture_v1.py; FIXTURES_P2D (make_fixtures_p2d_v1.py) |

All derived files were regenerated into an empty folder after the final run and compared: 15 of 15 byte-equal.

## 2. Refinements and deviations from design V2
1. **Stage refusal tested at check_continuation.**
   - Design 5 item 2 asks that the real stage v19t check_batch refuse the b2 spec when the record is removed or altered. check_batch hands the continuation record to check_continuation, which holds the only record logic.
   - The full check_batch first loads the reviewed closure from the server bundle paths, which the tests do not upload. life2d therefore calls the real check_continuation with the generated continuation record and the rows built from task_config: it accepts the generated record and refuses it with the record removed, the decision text altered, or the failure SHA altered.
   - The real check_batch runs on 241 at launch.
2. **A malformed record is refused by the ledger read inside prepare.**
   - For "record altered" and "record on ucal_out_1002", prepare_step2_v1t.build refuses through attempt_ledger_v1t.LedgerError, raised by the live-ledger read with the given rulings, before its own checks. Both errors are ValueError subclasses.
   - build is pure, and bindings_s2_v1t writes nothing (tested: the output folder does not exist after a refusal). The prepare CLI does not catch LedgerError, so it ends with a traceback, not a "REFUSED" line.
   - I left this as is: changing it would mean editing derived code for a message only.
3. **Prepare re-verification reads the failure record through `step2_entries_v1.pinned_file` with RETURNED_CAP,** then checks phase, error, class, kind and evidence fields against ORIGINAL. A field cannot contradict while the SHA matches, so the field check is defence in depth. The test "failure bytes differ" covers the SHA path.
4. **The walk covers upload_bundle, launch and readback1 only.**
   - The plan folder a4_s2u_plan is already uploaded; its live policy row is present in the copies.
   - As in walk_s2_v1, the evidence readback needs a real released stage-1 readback and is not walked.
5. **p2dview patches compute_u_v4's H arm,** excerpt pin and preregistration source exactly as computeu4 does. The H arm's real path regenerates the handoff from the live ledger and policy.
   - Everything else is real: the view, compute_u_v4's calibration arm with artifacts v8 re-verification, and bind. bind re-executes compute_u_v4 in-process, after checking its file SHA against u_approval_check_v2.COMPUTE_U_V4_SHA256.
   - In the real bind (carry-forward item 1), the H arm runs unpatched, so a changed source refuses.
6. **Ledger for the U path.** Each p2dview World is a new ledger on the real plan. ucal_out_1001's first attempt is replayed through the real ledger API and asserted canonical-equal to the real h3 attempt; the extension then validates against it.
   - The raw rows carry synthetic accepted evidence (test_artifacts8_v1.Run, one Run per attempt id, provenance bound to that id), because the real raw evidence (about 209 MB in e1) is not uploaded to tests.
   - p2dunit and life2d use byte copies of the real ledger itself.
7. **Three test-side fixes between t241p2d1 and t241p2d2;** reviewed modules unchanged:
   - (a) the raw_row and ucal_out_1002 cases now rename the attempt id consistently, so the refusal comes from the extension check, not from the attempt schema's id rule;
   - (b) the prepare-refusal table accepts LedgerError (item 2);
   - (c) the "view before a later attempt" World has no synthetic evidence for the replayed original, and the view refuses first.
8. **Disconnect.** Unchanged: eng_gates_v2 DISCONNECT_EVIDENCE_KINDS is empty; this package creates no evidence form. Transport and UNKNOWN keep STOP_REPORT (tested).

## 3. Design section 5 tests to cases (t241p2d2 unless stated)
| design item | cases |
|---|---|
| 1 extension record | p2dunit Extension: accepted for the real ORIGINAL attempt (TIME_LIMIT_EXTENDED; requeue only with the record, in schema and gates). 19 cases refused at the extension check: other plan SHA same row; other attempt id; other request SHA; other failure SHA, with and without a matching record; a timeout under the new cap, with its own and with the original record; authorization expiry of the same kind; NUMERIC; tier-A OOM; other excerpt SHA; other decision text; malformed time; extra key; rereads 1; other stage-1 summary; raw row, with its own and with the original record; ucal_out_1002. The E identity case is refused by the attempt schema first. Also refused: a second extension in one history; an extension outside the history; the frozen schema v1 never accepts the record |
| 2 admission | p2dunit Admission: ledger v1t refuses k2 without the record, with an altered decision, another failure SHA, or a record naming k2. The original attempt replayed on the real plan is byte-equal to the real one, and k2 is admitted. The same replay on another plan SHA with the same row name is refused. verify_original_evidence: the real entries verify; refused for failure bytes changed, evidence summary changed, e1 missing, r1 missing, no entries_root. life2d: prepare refusals (item 4 below), stage check_continuation (section 2.1) |
| 3 lifecycle | p2dunit Lifecycle on the real ledger copy: real without the record STOP_REPORT TIME_LIMIT, with it REQUEUE_UNDER_APPROVAL TIME_LIMIT_EXTENSION. [orig, k2]: complete CAL_PASS; timeout STOP_REPORT TIME_LIMIT, then not launchable and a k2 record refused; NUMERIC and gate failure CAL_STOP_STABILITY; tier-A OOM INFRA_RETRY_ONCE with 0 retries; OOM+OOM INFRA_RETRY_SPENT; OOM+timeout TIME_LIMIT; transport, UNKNOWN STOP_REPORT; awaiting. Tier-B on k2: REGISTERED_OOM retry, NOT_OOM stop, no ruling STOP_REPORT_USER_RULING. out_1002 PAUSED then CAL_PASS; the record refused on out_1002 |
| 4 cap | life2d: the generated b2 is accepted (36,000 s, three rows, v62 pin). prepare refuses 18,000; 21,600 through the general branch; 36,001; no pin; a pin of other bytes; the mixed six-row first batch at 36,000. common v25t v62_cap_rule refuses the same violations from the generated plan in memory, plus a raw row alone at 36,000 |
| 5 U path | p2dview UPath: k2 complete gives U_SELECTED_H 19,200 with check and binding (view keeps every other history byte-equal; only the extension was removed from the rulings). Bound STOPPED_REPORT, U None, class equal to the full v2t history: k2 timeout, NUMERIC, gate failure, OOM+OOM, OOM+timeout, tier-B NOT_OOM (ruling byte-equal in the view). Refused with no output: tier-A OOM pending retry, tier-B REGISTERED_OOM, out_1002 or out_1003 never started, awaiting, incomplete before reread. A view while the original is last is refused and the folder is not created |
| 6 binding | p2dview Binding, refused for: another selected attempt; a later failure removed; another row changed; output of another snapshot; bound to another snapshot; edited output; edited report; arm naming the original attempt; arm with another retry count; view file changed; bundle changed. The genuine output still binds |
| 7 lifecycle s2t | life2d test_b2_lifecycle: generated plan is ce286e9e; b2 has k2 for the three rows at 36,000 s, action window 124,380. Admitted, registered 3, stage 1 (COMPLETE, COMPLETE, FAILED) and stage 2 (complete, complete, timeout) recorded; task_config and R1 validate after each; second admission refused; out_1003 timeout is final |
| 8 walk | CHAIN_S2T/test-evidence/ws2t_w1/WALK_RESULT.json: U2 FAILED_NO_RETRY, L1 LAUNCH_UNKNOWN (k2 pending on all three), R1 READBACK_FAILED (stage1_transport, 2 attempts each); 1 injected SSH call per step, 0 real probe and clock calls |
| 9 untouched | frozen lists: P2A 13/13, P2B 37/37, P2C 21/21, P1 refreeze 38/38 (sha256sum -c). 2a suites ledger1 16, prep1 3, ubuild1 6, chain1 3, life1 4 and computeu4 5 pass unchanged in t241p2d2 |

## 4. Carry-forward (P2D_DESIGN_CARRY_FORWARD_V1)
| item | where |
|---|---|
| 1 binding compares raw output and canonical report; H arm regenerates; nothing skipped | bind: `raw == output bytes` and `cu.canonical(report) == report bytes`; the real H arm runs inside cu.compute (section 2.5) |
| 2 both B2 checks stay | `_validate_extension` exact constants; `verify_original_evidence` in prepare build and again in the view |
| 3 real interfaces; view preserves non-exempt rows; STOPPED_REPORT vs refusal | sections 3 rows 5–7; view byte-equality assertions in derive_view and in the tests; bind re-derives from the authoritative ledger |
| 4 entries_root in config; distinct t names in imports; genuine frozen compute_u_v4; obligations | CONFIG_KEYS; derive scripts assert the import lines; `_frozen_compute_u`; section 3 row 9 |
| 5 U confirmation package | not yet (after b2 and C7); bound STOPPED_REPORT is not a U approval |
| 6 execution approval with window and margins | next step: the b2 bundle upload and launch requests, each with its own review and token |

## 5. Not covered
- build_u_inputs_v1t has no dedicated test.
  - It differs from the frozen build_u_inputs_v1 only by the ledger import.
  - ubuild1 covers v1's logic, and derive_view requires the bundle's histories to be byte-equal to the authoritative ledger.
  - A first real run happens locally after b2's C7 and before the user sees any U.
- The full stage v19t check_batch on 241 (section 2.1) and the evidence readback walk (section 2.4).
- The GPU path of the b2 runs (36,000 s), which only the real launch exercises.

## 6. Files
P2D_REVIEW_FILES.json lists every file of this package with SHA-256. The server logs are POST_20261110_FORMAL_CHAIN_V1/SERVER_TESTS_t241p2d1.log (first run, three test-side failures) and SERVER_TESTS_t241p2d2.log (final). Probes: s241p_2d_t1 and s241p_2d_t2, each with INSPECTION.json, verdict CLEAR.
