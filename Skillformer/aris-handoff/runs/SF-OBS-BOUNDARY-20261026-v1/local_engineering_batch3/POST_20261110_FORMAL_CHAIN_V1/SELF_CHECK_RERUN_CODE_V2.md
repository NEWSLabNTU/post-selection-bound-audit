# Self-check: rerun chain code, round-1 fixes (for code review round 2)

Author: Claude Opus 5.5. This self-check was written before the round-2 dispatch, as the rules require. Its claims
are checked against the cited files and the server logs; test results are filled in only from saved logs.

中文摘要：逐条对应第 1 轮代码复审的 10 个阻断项，并按"一般规则"修复（不是只修被点名的例子）。每项都列出规则、改了什么、对抗用例表，以及对应的测试。新增：服务器上的真实集成走查（r1 UNRESOLVED → r2 RUNNING_BY_READBACK → r3 COMPLETE），每一步 SSH 载荷都在服务器上原样执行；`_k2/_k3` 通过真实的 `check_batch` 身份与路径检查。

## General rules applied

- **G1. One validator per decision.** It is shared by the executor, the gate and the runner (approval, review, predecessor eligibility).
- **G2. Authenticated inputs only.** Every value used for a decision is derived from authenticated inputs, never taken from a saved copy. This covers replayed guards, the probe-bound observations and the verified artifact map.
- **G3. Every ledger fact accounted for.**
  - An entry outside the table is routed to REPORT_USER and never skipped.
  - A next step is announced only if the gate would admit it.
- **G4. Absent is not empty.** Uncaptured streams, unverified prefix records and an absent stop sample each prove nothing.

## Item-by-item

| # | Rule | Change (file) | Adversarial cases (test) |
|---|------|---------------|--------------------------|
| 1 | G1: one strict approval validator, with exact action-key/run/k/manifest binding, reply == token, times, and a strict review covering every plan | `check_rerun_approval`, `review_passes`, `approval_token` (common v24); executor `check_review` uses `c.review_passes`; preparer asks for the token | refusal; token of another manifest; token plus condition; other run; other k; reply before request; future reply; swapped plan; readback of another launch; request without token; request without monitor scope; plan with another manifest; conflicting review; review not covering the readbacks (chain24r1 `Approval`, 14 refusals); parser table (8 cases) |
| 2 | G2: each record authorizes only its own job; the window must already be in force; observed = classify(parse(pinned probe)) | `coexistence_evidence_v2.check_record/load_record/parse_rows/check_window`; `validate_approval` (probe_stdout pin) | CL107-shaped pair under CL110; decision for another job; other pair under the CL107 key; changed reply; real CL107 pair under CL110 (where present); future start; too short |
| 3 | Reviewed constants; v23 codec-1 check restored | `REVIEWED_REPLACEMENTS`, `expected_bundle_shas`, `dependencies` | changed v17r bytes; changed constant; missing producer; request SHA; evidence SHA; codec-2 stage |
| 4 | G4: summary pins both streams (captured, bytes, SHA) and the marker; timeout needs zero stderr bytes | runner v24 `stream_pins`; `predecessor_phase`, `failure_phase` | stderr replaced after exit 255; other marker; uncaptured → other; uncaptured-then-present → refuse; `\n` stderr with timeout → other |
| 5 | Approved monitor bound to readbacks; probe allows only the exact target's tree; nonterminal readbacks retain occupancy | `monitor_rerun_v1.py`; `check_monitor`; executor `parse_probe(own_root)`, `monitor_evidence`, finalize | monitor: other command, stale, before previous action, STARTING state, non-canonical, output SHA; integrated walk r1 UNRESOLVED and r2 RUNNING through the real executor |
| 6 | G3 | `amended_state_v1.account`, `readback_chain_ok`, `predecessor_eligible` before AWAIT | the next readback is announced after RUNNING, after UNRESOLVED and after a proven transport-connect failure; 12 REPORT_USER cases: reservation of a passed run, r1 locked, r1 open, terminal outcome with the target active, r1 failed "other", r1 targeting another launch, r2 without r1, readback without task, three nonterminal readbacks, released by r1 with an r2, no-contact reservation with a readback, two active runs |
| 7 | G2: artifacts come only from the acceptor's map; RETURNED/ holds exactly that map; a terminal readback must be the target's registration | `classify_attempt_v1.reverify/returned` | artifact map only (unit); integrated: extra local file refused; terminal registration naming another summary refused |
| 8 | B uses validated diagnostic rows; F(ii) needs a step row; failure record and curve count only if the acceptor verified them | `classify_started` | diagnostic-only progress → (一); empty steps → (四) F; prefix evidence invalid or mismatched → (四) |
| 9 | G2: replay every admission guard and stop sample (EPS 1e-6, decision and failed set from the replay); exit 5 binds status, admission number, expiry, D_mono and the derived A_mono, and all four values are recomputed | `deadlines`, `replay_guard`, `replay_admission`, `replay_stop`, `refusal_kind` | ±0.6 s manufactured clock stop; substituted deadline; saved decision only; deadline stop without a sample; stop that replays PASS; clock stop saved as deadline; stop sample on a started run; exit-5 tampering (admission number, status, expiry, auth remainder, A_mono, failed_checks); admission guard off its replay |
| 10 | The full receipt contract is checked locally before a recovered SHA is registered | accept v15 `detached_terminal` (cap and bundle root) | integrated: the valid receipt is accepted; a substituted cap and a substituted bundle root are each refused, with the SHA recomputed |

## Integrated walk (requested positive and nonterminal cases)

Walk `walk2_i1` (record: `RERUN_V1/test-evidence/walk2_i1/`; server tests `wp1a`, `wp2a`, `wp3a`, outputs fetched by `fetch_server_test_output_v1.py` into `SERVER_TESTS/<label>/FETCHED/`). Identity NEXT_ATTEMPT(qout1003, 3) = `a4_dr_qout1003_k3`; the run authorization expired 1 h after preparation.

| Step | Server (exact payload replayed) | Local (real executor v14, gate v24, runner v24, accept v15) |
|---|---|---|
| r1 | task root absent → `UNRESOLVED` (606 B) | READBACK_PASS/UNRESOLVED, no reconcile, target stays LAUNCH_UNKNOWN; real `amended_state` → AWAIT_READBACK(2) |
| launch (test payload built by the real runner from the real preparer's plan) | LAUNCHED; real stage v17r accepted `_k3` with its real `run_scope`/`check_batch`; guard `DEADLINE`, failed `["auth"]`; run `NOT_STARTED_DEADLINE`, no training dir, no GPU-check dirs; terminal COMPLETE, watchdog cleared | registered as LAUNCH_UNKNOWN (test; lost acknowledgement) |
| r2 | stand-in session + RUNNING state (supervisor's own writer) → `RUNNING_BY_READBACK` (56,737 B); files restored byte for byte; no marked process after | READBACK_PASS/RUNNING_BY_READBACK; predecessor UNRESOLVED admitted; monitor record bound. Gate reconcile first refused "authorization switch set differs": my test launch entry lacked 3 of the ALL_AUTH switches the real gate always writes (all false). Fixture corrected in the copy (marked `TEST_WALK_FIXTURE_CORRECTION`) and in `walk_rerun_v2.py`; the gate's own reconcile then set RUNNING_BY_READBACK. The executor reported the refusal as a finalization stop (not hidden) |
| r3 | → `COMPLETE` (63,882 B); then both test roots removed | READBACK_PASS/COMPLETE; reconcile: occupancy RELEASED, `terminal_by_readback` = (r3, summary `b88c06c9…`, COMPLETE), launch SHA recovered `4bb7b389…` = the server's real acknowledgement SHA |
| check | — | real classifier on r3: qout1003 (三) "never admitted (NOT_STARTED_DEADLINE)"; real `amended_state` (only the original batch's classes synthetic: lraw1001 DEFINITE_FAIL, qout1003 (一)) → STOPPED_EXHAUSTED, attempt exhausted; tampers: extra RETURNED file refused; terminal registration naming another summary refused; receipt valid accepted, substituted GPU cap refused, substituted bundle root refused |

Unit suites on the server (records `r1u1343`, `r1c1356`): chain24 7/7, chain24r1 9/9, classify 22/22 (the first run's one error was a test fixture reusing a record directory; fixed), stage17r 14/14, sup15 5/5.

## Disclosures

- **Test launch registration.** The integrated walk registers the launch as LAUNCH_UNKNOWN (test). It does not launch through the executor:
  - a launch the executor accepts needs ≥ 20 h of run authorization, so the server guard would pass and training could start;
  - the test plan's run authorization expires 1 h after preparation, so the server guard stops before any admission.
- **Synthetic local inputs.** The probe, clock, monitor and review are synthetic, labelled TEST, as in walk v1. The VPN record for each executor call is real.
- **Server replay.** The server replay runs the exact payload bytes that the local runner produced. It touches only `a4_dr_qout1003_k3` and `a4_dr_bundle`, and removes both in p3.
- **Walk script changed after the run.** `walk_rerun_v2.py` was edited after r2: the ALL_AUTH fix above (one line). The chain code was not changed during or after the walk.
- **Stand-in processes.** The RUNNING_BY_READBACK case uses stand-in processes in our own test session, with a state written by the supervisor's own `state` writer. The real files are restored byte for byte afterwards.
