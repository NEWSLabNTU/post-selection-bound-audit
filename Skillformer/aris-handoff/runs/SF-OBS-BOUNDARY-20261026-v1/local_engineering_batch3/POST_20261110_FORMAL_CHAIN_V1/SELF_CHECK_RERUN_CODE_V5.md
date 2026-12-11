# Self-check: rerun chain code, round-4 review fixes (for code review round 5)

Author: Claude Opus 5.5. This self-check was written before the round-5 dispatch. Test results come only from saved logs. It extends `SELF_CHECK_RERUN_CODE_V4.md` and `SELF_CHECK_RERUN_CODE_V3.md`, which still stand.

中文摘要：
- 第 4 轮复审（Codex / GPT-6，high，同一会话）剩 2 项阻断，均已按一般规则修复，并有对抗用例：
  - 第 1 项：把"是否属于另一主线"和"属于哪个作业"拆开。进程自己命令行里有作业 key 的，一律以自己的为准；只有没有 key 的，才继承最近祖先的作业。
  - 第 2 项：监控的测试入口一律拒绝真实传输。换了策略副本或台账，就只能用注入的传输。演练改用自带的测试传输，它只允许读演练自己的测试任务。
- 测试：243 回归 79/79，241 全套 62/62。

## Rules

- **G10, refined (round 4 item 1).** Membership and identity are two facts. A process's own command line decides its job whenever it names one. Inheritance only fills an absent key.
- **G12, refined (round 4 item 2).** No copy of production state grants real transport. In the chain's monitor, a policy or ledger override is possible only with an injected transport.

## Item-by-item

| # | Change | Adversarial cases (test) |
|---|---|---|
| 1 | `coexistence_evidence_v2.attribute`. Membership: the row's own command line names the other mainline's root, or its ppid chain reaches such a row (unchanged). Identity: a member's own `job_key` whenever it names one; otherwise the key of its nearest ancestor that has one; otherwise none. With no key, the coverage rule refuses GPU work. The executor, gate and runner still share this one function | `test_probe_descendants_v1.py`, class `Identity`, each case through P1 then P2. An X parent (listed) with a child naming `task_Y_formal` in its own command line, both with and without the other mainline's root: the child's identity is Y; with only X listed it is refused, naming pid 63; with X and Y listed it is covered. A child with the environment root but no job key of its own, holding GPU memory: it inherits X, is covered with X listed and refused with nothing listed. A keyless member without a keyed ancestor (ppid 1) has no job: its GPU work is refused. The existing descendant cases are unchanged |
| 2 | `monitor_rerun_v1.test_main(…, popen)`: `popen` is required, and the real transport (`REAL_POPEN` or `subprocess.Popen`) is refused before anything else; the production ledger is refused. The `TEST_WALK_SYNTHETIC` path is removed: no copy, flag or ledger can authorize a real connection. Production stays `main(bindings, label)` (live policy, fixed ledger, real transport). The walk now supplies its own `walk_transport`. That is test code: it starts a process only when the argv is exactly `monitor_argv` of the walk's test task, and only when the live policy holds no entry of that name | chain24r1 `test_production_and_test_authority`, with `capture` tripwired. Refused before transport, with no ledger folder created: a stale active copy with the live target RELEASED; a copy without the final readback; a second ledger for the same target (all three with the real transport); plain `subprocess.Popen`; the production ledger with an injected transport. An injected transport with a copy and its own ledger works. `test_cli`'s cadence, lock, state, approval and post-final-readback refusals are unchanged |

## Results (saved logs)

| Server | Log | Suites | Total |
|---|---|---|---|
| 243 | `SERVER_TESTS_r5reg.log` | chain24 7, chain24r1 14, classify 24, cpass 2, stage17r 14, sup15 5, wdretry 3, probedesc 4, rbcensus 1, siteiso 5 | 79/79 |
| 241 | `SERVER_TESTS_t241u.log` | site241 6, stage17r_241 14, classify_241 24, sup15_241 5, wdretry_241 3, probedesc_241 4, rbcensus_241 1, siteiso_241 5 | 62/62 |

Some server methods record "local-only", as before: site241 `rebase` and `bundle`, and the siteiso namespace case. A total therefore does not mean that every check ran on both servers. The siteiso namespace case ran on the local host in round 4. Its inputs (the original plans and the original-site classifier) are unchanged in this round.

The 243 probe inspection `s243p_r5t1` states a wrong local time (00:00 instead of 23:37). A correction note sits beside it (`INSPECTION_CORRECTION.txt`). The file was left unchanged because the run had started with it.

## Integrated walk on 241 (label k8)

Records: `RERUN_V1_241/test-evidence/w241_k8/`. Server tests: `wk8p1`, `wk8p2`, `wk8p3`.

| Step | Result |
|---|---|
| r1 (window-end route) | READBACK_PASS, UNRESOLVED; occupancy retained. p1: the real launch payload gave LAUNCHED; the guard stopped at DEADLINE (failed `auth`), with no admission; terminal COMPLETE with the watchdog proof |
| r2 (after MON_R2) | READBACK_PASS, RUNNING_BY_READBACK; occupancy retained. MON_R2 was a real call through the walk's own `walk_transport`, via `test_main` with an injected transport |
| r3 (after MON_R3, more than 30 min later) | READBACK_PASS, COMPLETE; occupancy RELEASED by r3; launch SHA recovered by r3; p3 removed the test roots and the receipt |
| check | class (三), "never admitted (NOT_STARTED_DEADLINE)"; amended_state STOPPED_EXHAUSTED; five tampers refused; a valid receipt accepted |

Every executor run used the round-4 attribution on real 241 probes. On each probe, the other mainline's CL125 rows passed P1 and P2.

## Disclosures

- Unchanged: the mixed-site run on the real original readback (`amended_state` on the live policy, original classified in the original-site process, no mock) is a required step before the first rerun is prepared, after the diagnostic batch ends.
- Item 2 changes the walk's monitor calls: they go through the walk's own transport, which is test code outside the chain.
- The round-4 response is archived verbatim in `CODEX_REVIEW_RERUN_CODE_ATTEMPT4/RESPONSE_TEXT.md`.
