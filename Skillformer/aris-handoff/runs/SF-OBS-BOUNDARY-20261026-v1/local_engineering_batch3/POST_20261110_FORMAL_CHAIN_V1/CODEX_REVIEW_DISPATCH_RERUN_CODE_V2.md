# Review request: rerun chain code, package R1 (code review, round 2)

> 中文摘要：第 1 轮代码复审的 10 个阻断项已按一般规则全部修复。所有修复都有对抗用例。服务器单元测试 57 项全部通过。新增服务器真实集成走查：r1 UNRESOLVED → r2 RUNNING_BY_READBACK → r3 COMPLETE，每一步都由真实 executor/gate/runner/accept 处理，SSH 载荷在服务器上原样执行；随后跑了 classify 与 amended_state，并做了篡改用例。走查发现一个测试夹具问题，已修正并如实披露。请一次列出全部阻断项。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only code review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`. All paths below are under `…/POST_20261110_FORMAL_CHAIN_V1/`.

**Inputs.**
- Round 1 (your BLOCK, 10 items): `CODEX_REVIEW_RERUN_CODE_ATTEMPT1/RESPONSE_TEXT.md` (`5a9c4c4dedc09181cadf8145153d5a972b3c2592d000dc060db3be7a1a26269a`).
- Design: `RERUN_CHAIN_DESIGN_V10_1.md` (`09664388ba1b2a1bc07220165377958ce6a3022e83e8246e8aa6ca63a62b7bce`), unchanged.
- Self-check: `SELF_CHECK_RERUN_CODE_V2.md` (`d342b647edc01be1de1d2cd3375450d8eed0b4fbdf140880b4bc8838acfbd90d`). It maps each item to a general rule, the change and its adversarial cases.

**Code** (`RERUN_V1/`; ✱ = changed since round 1):

| File | SHA-256 |
|---|---|
| `a4_remote_stage_v17r.py` | `76e6f38722dbe61171bc179ad6d317813d4b08bee92eeeae140ad7cacbab2dae` (unchanged; now a reviewed constant in common v24) |
| `a4_detached_supervisor_v15.py` | `931051fd16e5e6b273c13ffae5a1ddc685f281211de3373ef60089cc1da19760` (unchanged; reviewed constant) |
| `a4_detached_remote_v16.py` | `ffb48c40fc2bfeec0b66b27958307f07048a330e07b9add51e64251d97ec8021` (unchanged) |
| ✱ `a4_detached_accept_v15.py` | `01bf2fe3fc9c3e067138726e5ebd0042101856379e3113e46def452c71198e7f` (item 10; `RERUN_BUILD_PARTS/derive_accept_v15.py` `84c0f57f…d47b`) |
| ✱ `a4_action_common_v24.py` | `c1cf1aa9525502d534be16de0d88ed4ea37aa8e9a7016384f26e1b0e4474fe25` (items 1–6) |
| `a4_action_gate_v24.py` | `fb4af36a22fde0a9969fea12373fcb11b29ed9ba44aeea6bc7b5ee65eee2b369` (unchanged) |
| ✱ `a4_action_runner_v24.py` | `5bb31ef23a028a66650d81182547b2dc4feb87ca37c7e8273dd40b0e27a0cafa` (item 4 stream pins; `derive_gate_runner_v24.py` `9850dfc7…d9a6`) |
| ✱ `coexistence_evidence_v2.py` | `bb667c322108fb6fae40ab14ee44398ae7b7100166cbb8cb44bfd1fcb947c9ec` (item 2) |
| ✱ `classify_attempt_v1.py` | `152bdc1c50e508d18c6af6b540529b4b2ed4e9c2ff9969228468940c8a8e786a` (items 7–9) |
| ✱ `amended_state_v1.py` | `8c62fe18319dbbca33f40ea33eeeeb3ee945d92b758a4cc7b2249b0e06c23558` (item 6) |
| ✱ `execute_delegated_action_v14.py` | `243d2e6ddebf97053047a726fea49ec0d9a6fbd45012b6c560dc51ea5aba61b8` (items 1, 2, 5; `derive_executor_v14.py` `c4fddf65…a0c8`, `executor_v14_prepare.py` `05414836…0070`) |
| ✱ `prepare_rerun_v1.py` | `edf2d1477552e1fd9f5d87bddde1b4da6eaf8446b45359d914b47357a7b89fe1` (reply-token instruction) |
| new `monitor_rerun_v1.py` | `57bcdf3e50fb59c825bc01310447c1777af032ed513a4d7ab953226a66799175` (item 5) |

**Test tools** (test only; not part of the chain):
- `RERUN_V1/server_replay_rerun_v1.py`: `63c2457a5620cde53744e016e6f0246670ebe12effcc689f5121c06156cebb08`
- `RERUN_V1/walk_rerun_v2.py`: `35f91c3b0b8c7a08584c62774df6e7bea0159bfce17f397744ff8bd1989bbc4a`
- `run_server_tests_v4.py`: `e0fa1811990d30c6fbca347cb15ce04119378a6205881e46931172dfb36f7a7e` (v3 plus two suites and an uploaded fixture folder)
- `fetch_server_test_output_v1.py`: `3a7a6224dd07d431567e1c51619130c72242bb86f7bef8f7f15dabac077bc651` (one read-only `cat` of the test's own tmp file)

**Server unit tests** (records `SERVER_TESTS/r1u1343`, `SERVER_TESTS/r1c1356`):

| Suite | Result | Covers |
|---|---|---|
| `chain24` | 7/7 | round-1 coverage; the record helper now pins streams and marker |
| new `chain24r1` (`13e7b23c…0a5d`) | 9/9 | 14 approval refusals and the review parser; coexistence job binding (the real CL107 pair is absent on the server, so synthetic only); window in force; probe rows; replacement constants; codec-1 acceptance; stream pins; monitor checks |
| `classify` (`fb3b9693…d267`) | 22/22 | items 6–9 (see the self-check table) |
| `stage17r` (`5c859914…1a8c`) | 14/14 | adds `_k1`/`_k2`/`_k3` through the real `check_batch` identity/path check (attempt/path mismatches refused) |
| `sup15` | 5/5 | unchanged |

The first `classify` run had one error, in a test fixture: a record directory was reused within one test. It was fixed and rerun.

**Integrated walk** (your request for a positive terminal case, the nonterminal follow-ups and `_k3` through the real stage scope). Record: `RERUN_V1/test-evidence/walk2_i1/`. Server tests: `wp1a`, `wp2a`, `wp3a`. Fetched outputs: `SERVER_TESTS/<label>/FETCHED/`. Details are in the self-check.
- **Readbacks.**
  - r1, r2 and r3 each ran through the real executor v14, gate v24, runner v24 and accept v15 on a policy copy.
  - Only the SSH hop was replaced: each runner payload and remote command was executed byte for byte on the server.
  - The results were r1 UNRESOLVED, then r2 RUNNING_BY_READBACK, then r3 COMPLETE.
  - Occupancy was retained after r1 and r2. r3 released it and recovered the launch SHA `4bb7b389…`, which equals the server's real acknowledgement.
- **Launch.** The real stage v17r accepted `a4_dr_qout1003_k3` with its real `run_scope`, then stopped at the guard: DEADLINE, failed check `auth`, no admission, no training directory.
- **Final checks.** The real classifier gave (三). The real `amended_state` gave STOPPED_EXHAUSTED. These tampers were refused:
  - an extra file in RETURNED/;
  - a terminal registration naming another summary;
  - a substituted GPU cap in the receipt;
  - a substituted bundle root in the receipt.
- **Disclosures.**
  - The launch is registered directly as LAUNCH_UNKNOWN (test) with a 1 h run authorization. A launch the executor accepts needs ≥ 20 h and could start training.
  - The probe, clock, monitor, review and approval are synthetic. The VPN records are real.
  - r2 surfaced a gap in my test fixture: the launch entry lacked 3 ALL_AUTH switches. The gate refused, and the executor reported the refusal. I corrected the copy (marked) and the walk script, then reran the gate's own reconcile.
  - The RUNNING case uses stand-in processes in our own session. The files were restored byte for byte afterwards.

**Not in scope.** The R2 tools (`compute_u_v3`, `estimate_budget_v3`) and the package-1 formal chain.

Please list every blocking issue in one pass, and end with `VERDICT: PASS` or `VERDICT: BLOCK`.
