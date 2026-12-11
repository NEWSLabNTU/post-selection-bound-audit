# Self-check: rerun chain code, round-3 review fixes (for code review round 4)

Author: Claude Opus 5.5. This self-check was written before the round-4 dispatch. Test results come only from saved logs. It extends `SELF_CHECK_RERUN_CODE_V3.md`, whose content (round-2 items, R3-1 to R3-5, the 241 profile) still stands.

中文摘要：
- 第 3 轮复审（gpt-6.1-sol，xhigh，同一会话）提出 5 项阻断，全部按一般规则修复，每项都有对抗用例。
- 第 1 项：243 原批次的复核放到独立进程里，在原站点命名空间中运行。
- 第 2 项：执行器、gate、runner 共用同一份进程树归属；等待进程和 GPU 覆盖规则作用到每个后代。
- 第 3 项：复审回复必须写明它审的是哪份请求记录（SHA）。
- 第 4 项：生产环境的监控只用实时策略和固定的节奏台账；测试覆盖须经单独授权；r3 之后不再监控。
- 第 5 项：判断 SSH 连接失败所认的主机，取自本站传输模块的端点。
- 测试：243 回归 77/77，241 全套 60/60；在新字节上的 241 整合走查 k7 见正文。
- 唯一未完成的是复审要求的"真实原始 readback 混合站点测试"：原始 readback 要等批次结束（11-12 04:10，北京时间）才存在，这一步作为首次准备重跑之前的必做步骤，已披露。

## General rules added in this round

- **G9. One namespace per site.** Evidence produced on a site is verified only in that site's module namespace. Another site's profile never re-verifies it in its own namespace.
- **G10. One attribution per fact.** A fact used at several boundaries (which processes belong to the other mainline) is computed by one function. Every check that depends on it uses that result.
- **G11. A review names its object.** A review response is accepted only for the exact request record that it names itself.
- **G12. Test overrides never reach production authority.** A test option either replaces the transport or passes its own authorization check. Production entry points have no override.

## Item-by-item

| # | Rule | Change | Adversarial cases (test) |
|---|---|---|---|
| 1 | G9 | `classify_attempt_v1.classify(policy, READBACK_ORIGINAL)` always runs `RERUN_V1/classify_attempt_v1.py --original-process …` in its own process. That file is the original-site folder's copy of these same classifier bytes, and the SHA equality is checked before the call. In that process `a4_action_common_v23` carries the original WORK. The original-process mode refuses any folder other than `RERUN_V1`, and any entry other than the original readback. The original authenticated bytes are unchanged. `amended_state` (243 and 241) reaches the original classification only through this path | `test_site_isolation_v1.py` (suite `siteiso`): routed to the original process, with this namespace's `reverify` tripwired; the original launch and upload plans validate in the original-site process (`/mnt/disk1/…`) and are refused in the 241 namespace ("remote root must be a unique child of our work root"), which is the reviewer's defect reproduced; mode guards: other entry, site folder |
| 2 | G10 | `coexistence_evidence_v2.attribute(rows)`: a row whose own command line names the other mainline's root takes the job key its command line names; a row whose ppid chain reaches such a row inherits that job. `classify` evaluates the waiter and GPU-work evidence of every attributed row from its own command line and GPU memory. The executor's probe reading takes its other-mainline rows from the same `attribute` (and checks that both modules use the same root). The gate and runner reach `classify` through `validate_approval`, so all three use one attribution. A descendant holding GPU memory is no longer refused at P1; it goes to the coverage rule, which requires its job to be listed | `test_probe_descendants_v1.py` (suite `probedesc`), each case through P1 `parse_probe` then P2 `classify` + `check_coverage` on the same probe text. Accepted: the job's nvidia-smi child and grandchild (job inherited); a GPU descendant of a listed job. Refused, each naming the descendant's pid: a rootless waiter child `python /tmp/wait.py`; a rootless pre-GPU child `python …/train_entry.py --mode train` of an unlisted job; a GPU descendant of an unlisted job; the same command line with another parent (P1); a stray child of the probe's own sshd (P1); no coexistence record (P1). The job process itself carries no waiter or GPU-work evidence, so each refusal is caused by the descendant |
| 3 | G11 | `c.reviewed_request(raw)`: the response must contain exactly one line `REVIEWED_REQUEST_SHA256: <sha>`. `check_rerun_approval` and the executor's `check_review` require it to equal the pinned request record's SHA. Review dispatches ask the reviewer to write this line | chain24r1, now 18 approval refusals, including `changed_request_unchanged_response` (a regenerated request record with changed files, the unchanged passing response and a freshly generated approval token) and `response_names_no_request` |
| 4 | G12 | `monitor_rerun_v1.main(bindings, label)` is the only CLI. It always uses the live policy, the fixed `MONITORS/<task>/` ledger and the real transport. `test_main` accepts a policy copy and another ledger only with an injected transport, or, with the real transport, under `test_authorization`: the copy is not the live policy, its target row is TEST_WALK_SYNTHETIC, the live policy holds no active occupancy for the task, and the ledger is outside the production one. `authorize` refuses once `<task>_r3` exists in any state other than LOCKED_NOT_STARTED, whatever the occupancy | chain24r1 `test_production_and_test_authority`: `main` has only (bindings, label), and the CLI has no `--policy`/`--root`. Refused before SSH (transport tripwired): copy not TEST_WALK_SYNTHETIC, live policy holds the task active, production ledger, copy is the live policy. The authorized copy reaches the transport (tripwire raised). `test_cli`: after the final readback (READBACK_PASS, CLOSED_PENDING_RESULT) → refused; the earlier cadence, lock, state and approval refusals are unchanged |
| 5 | G9 | `SSH_ENDPOINT` is one constant in common v24 (243: `10.4.42.243`); both failure expressions are built from it. The 241 profile sets it to the site host and requires it at import to equal the site transport's host | `siteiso`: the endpoint equals the host of the transport the runner loads; a real-shaped connect failure naming this endpoint is `transport_connect`, directly and through `predecessor_phase` on a pinned record; the same failure naming the other site, or a reset by the other site, is `other`. classify and chain24r1 fixtures now build their connect line from `c.SSH_ENDPOINT`, and the 241 run of the old fixture showed the fix: a 243 diagnostic under the 241 profile went to REPORT_USER |

## Results (saved logs)

243, round-4 regression on these bytes: `SERVER_TESTS_r4reg.log` (all suites), then `SERVER_TESTS_r4fix.log` (chain24r1 and classify again after the connect fixtures moved to `c.SSH_ENDPOINT`).

| Suite | Tests |
|---|---|
| chain24 | 7/7 |
| chain24r1 | 14/14 |
| classify | 24/24 |
| cpass | 2/2 |
| stage17r | 14/14 |
| sup15 | 5/5 |
| wdretry | 3/3 |
| probedesc | 2/2 |
| rbcensus | 1/1 |
| siteiso (new) | 5/5 |

Total on 243: 77/77.

241 full sweep: `SERVER_TESTS_t241s.log`. classify_241 failed there on the old 243 connect fixture, as described in item 5. It was rerun after the fixture fix in `SERVER_TESTS_t241t.log`, 24/24. The suites are site241 6, stage17r_241 14, classify_241 24, sup15_241 5, wdretry_241 3, probedesc_241 2, rbcensus_241 1 and siteiso_241 5.

Total on 241: 60/60.

The siteiso namespace case needs the original plans, which pin local files. It records "local-only" on the servers. It was run on the local host, as a light check of two plan validations, with both profiles passing (results quoted in item 1).

## Integrated walk on 241 on these bytes (label k7)

Records: `RERUN_V1_241/test-evidence/w241_k7/`. Server tests: `wk7p1`, `wk7p2`, `wk7p3`.

| Step | Result |
|---|---|
| r1 (window-end route) | READBACK_PASS, UNRESOLVED; occupancy retained. Its executor run passed the new review binding (the synthetic review names its request record) and the shared attribution. p1: the real launch payload gave LAUNCHED; the guard stopped at DEADLINE (failed `auth`); terminal COMPLETE with the watchdog proof |
| r2 (after MON_R2 via `test_main`, real transport, test authorization) | READBACK_PASS, RUNNING_BY_READBACK; occupancy retained |
| r3 (after MON_R3, more than 30 min later) | READBACK_PASS, COMPLETE; occupancy RELEASED by r3; launch SHA recovered by r3; p3 removed the test roots and the receipt |
| check | class (三), "never admitted (NOT_STARTED_DEADLINE)"; amended_state STOPPED_EXHAUSTED; five tampers refused (extra RETURNED/ file, another terminal registration, missing absence attestation, GPU cap substitution, bundle root substitution); a valid receipt accepted |
| after r3 | A further `test_main` monitor call was refused before any connection (`post_r3_monitor.txt`). Here the refusal came from the existing active-target check, because r3 had released occupancy. The new rule (r3 attempted, with occupancy still active) is covered by chain24r1 `test_cli` |

## Disclosures and open questions

- **Item 1, mixed-site run.** The reviewer asked for a mixed-site test that re-verifies an original 243 readback and then computes the next 241 action without mocking. The real original readback exists only after the diagnostic batch ends (window end 2026-11-11 20:10Z). That run is therefore a required step before the first rerun is prepared: `amended_state` on the live policy, which now classifies the original through the original-site process, with no mock. If it fails, nothing is prepared, and the result goes to the user. The walk's `check` still mocks the original classification, because the walk's policy copy holds a synthetic original readback.
- **Item 2, behaviour change.** Under R3-2, a descendant on the GPU was refused at P1. It is now attributed and judged by the coverage rule, which requires its job's reply record.
- **Item 3.** The synthetic review in the walk names its request record. Real per-action reviews must ask the reviewer for the `REVIEWED_REQUEST_SHA256` line.
- **Item 4.** The walk's real monitor calls now go through `test_main` with the real transport under the test authorization.
- The round-3 response is archived verbatim in `CODEX_REVIEW_RERUN_CODE_ATTEMPT3/RESPONSE_TEXT.md`.
