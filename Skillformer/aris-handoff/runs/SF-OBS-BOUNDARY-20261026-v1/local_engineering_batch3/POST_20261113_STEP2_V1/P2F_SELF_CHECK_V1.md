# Package 2f: implementation self-check before the Codex code review (2026-11-16)

中文摘要：
- **按设计 V3 实现**（设计复审 PASS：CODEX_REVIEW_ATTEMPT42）：
  - 账本 v2f；
  - 执行链 s2ef：remote v18f、gate/common v26f，其余文件只改名字；
  - 补完工具 finish_proven_withdraw_v1；
  - 旧版恢复工具 recover_nonstart_v1；
  - 测试与本地走查。
- **241 测试**（在 CPU 上，先探测再检查，探测显示没有我们的进程）：
  - 2f 的 4 个套件全部通过，运行编号 t241p2fb、t241p2fc；
  - 未改动的 2b 5 个套件、2e 4 个套件原样复跑，全部通过，运行编号 t241p2fa。
- **关键结果**：真实的 remote v18f 和真实的 supervisor v17 在 241 上走到 RUNNING。被替换的只有阶段入口，换成测试垫片，垫片调用真实的 stage v20 check_batch。
  - Q1 带 gates.json；
  - Q2b 带全部 4 个附加控制文件；
  - 冻结的 v18 对同一组控制文件仍然拒绝。
- **本地走查 f2a5**（只用副本）：
  - 用真实 b1 记录的副本恢复成功；
  - 各种续做、停止、拒绝的情形全部符合设计；
  - 执行器完整路径：拒绝后撤回账本行；中断后由补完工具补完；新批次可以 init 和登记。
- **自查发现并修复了 2 个实现缺陷**，测试运行前就发现了，见第 3 节：
  - 冻结的 remote v18 没有 EXTRA_CONTROLS 常量；
  - 恢复工具原先在写策略之后才检查账本。
- **另有 4 个测试代码问题**：跑测试时发现，已修复后重跑，见第 4 节。

## 1. Files (SHA-256)
| file | sha256 | role |
|---|---|---|
| P2F_BUILD_PARTS/derive_ledger_v2f.py | d70f6a8f… | derives ledger v2f from frozen v2 (925e045e…) |
| P2F_BUILD_PARTS/derive_chain_s2ef.py | b102522e… | derives chain s2ef from frozen s2ec |
| P2F/attempt_ledger_v2f.py | e5bf1754… | ledger v2f (adds last_transition, launch_withdrawn_on_proof) |
| CHAIN_S2EF/a4_detached_remote_v18f.py | 85089acc… | remote v18f |
| CHAIN_S2EF/a4_action_common_v26f.py | 2d1d7651… | common v26f (P2F path, CHAIN_FILES, ledger_v2f_for, proven_withdraw) |
| CHAIN_S2EF/a4_action_gate_v26f.py | 2fa9aa47… | gate v26f (proven_withdraw step) |
| CHAIN_S2EF/a4_action_runner_v26f.py | 3a9731a1… | name swaps |
| CHAIN_S2EF/a4_detached_accept_v17f.py | 78c881f7… | name swaps |
| CHAIN_S2EF/accept_evidence_v2f.py | e9abe2da… | name swaps |
| CHAIN_S2EF/execute_delegated_action_v16f.py | f2c4677a… | name swaps |
| CHAIN_S2EF/bindings_s2_v2f.py | 56200d4b… | name swaps |
| CHAIN_S2EF/a4_detached_supervisor_v17.py | 9246cd36… | byte-identical copy |
| P2F/finish_proven_withdraw_v1.py | 4d0f2f51… | finisher (design 3A) |
| P2F/recover_nonstart_v1.py | a4cbd8b1… | legacy recovery (design 3) |
| P2F/p2f_fixture_v1.py, test_p2f_ledger_v1.py, test_p2f_gate_v1.py, test_p2f_remote_v1.py, test_p2f_isolation_v1.py | 348dc51a…, 3bd5ddf5…, c880a6ca…, e28cd02a…, 159e8e7d… | tests |
| CHAIN_S2EF/walk_s2ef_v1.py | 4d64beed… | local walk (T5, W-2f) |
| ../POST_20261110_FORMAL_CHAIN_V1/run_server_tests_241p2f_v1.py | b8d84cb7… | 241 test runner layer |
| FIXTURES_P2F/* | byte copies (e_plan b99548f5…, U 851bea4e…, confirmation 4e087d80…, excerpt 96ddd879…, manifest 09ada549…) | T1 fixtures |

Diffs of every derived file against its frozen source: P2F_REVIEW_DIFFS_V1.txt.

## 2. Evidence
| design item | evidence | result |
|---|---|---|
| T1 real remote + real supervisor, Q1 (round-1 B3) | SERVER_TESTS_t241p2fb.log p2frem T1_q1 | LAUNCHED, ack state RUNNING, shim: real stage v20 preflight passed, terminal FAILED (the shim exits without a training result, as designed), 0 marker processes after; frozen v18 refuses the same controls |
| T1b Q2b, all four extra controls | t241p2fb T1b_q2b | 11 rows, continuation.json + gates.json + joint_identity_decision.json + q_lock.json written; LAUNCHED/RUNNING after the real check_batch |
| T2 refusals | t241p2fb T2_refusals | a1 control name, a2 bundle SHA, a3 cutoff, b window: LAUNCH_REFUSED + proof, root absent; c root present: no proof; d after write entered: LAUNCH_UNKNOWN (File exists) |
| T3 ledger v2f | t241p2fb p2fled | withdrawal on remote proof and on a recovery record; frozen v2 reads; prepare v2c re-generates s2_k1; 11 refusals incl. same attempt/other entry and frozen writer with an SSH call |
| T4 / T4b / T4c gate path (round-2 B1) | SERVER_TESTS_t241p2fc.log | see the log: proof+registered withdraws 6 and b2 passes init/conflict/admission/register 6; proof+not registered releases only; no proof keeps LAUNCH_UNKNOWN and prepare/conflict/admission/finisher refuse; stops after 0 and 3 rows: re-run record-result refused, legacy tool refused, finisher withdrew 6 / 3, second run 0, b2 passes; finisher and proven_withdraw refusals |
| T5 legacy recovery on copies of the real b1 records | CHAIN_S2EC/test-evidence/f2a5/WALK_RESULT.json | R0 entry exactly as design 3.3, 6 rows withdrawn; s2ec readback_target refuses b1 ("does not have active occupancy"); b902 init/conflict/admission/register 6; R1 fresh, R1 stale (RESUME_1, record unchanged), R2, R3 pass; S1 x2, S2 x4 and 10 refusals change no file |
| W-2f executor path | f2a5 W2f | L2 b903: one injected call, LAUNCH_REFUSED, RELEASED_NEVER_STARTED, 0 rows pending; L3 b905 with a row lock: 3 pending, finisher 3 + 3 done, second run 0; b906 passes |
| T6 isolation | t241p2fb p2fiso | only CHAIN_S2EF/P2E modules; ledger v2f from P2F; bundle map equal to s2ec; SOURCES differ only in remote v18f; EXTRA_CONTROLS equal |
| T7 unchanged suites | SERVER_TESTS_t241p2fa.log | p2bunit, p2bledger, p2bprep, life2b, p2bedet, p2ecap, life2e, p2eiso, p2esupp all OK |

## 3. Defects found by my self-check before running anything
1. **remote v18 defines no EXTRA_CONTROLS.** The constant lives in common only. v18f's new batch_controls line would have raised NameError (outside run()'s handlers) on every launch. Fixed in the derive script: v18f defines the constant; p2fiso and T1 assert equality with common's.
2. **The recovery tool checked ledger rows only after its policy write.** That violated design 3.2 ("nothing is written before all pass"). Added ledger_rows(): every row is classified before the record or the policy is written; the walk's S2 cases (row withdrawn by another record, with and without a record) now change no file.
3. **Round-3 NB3:** R2 validates the pinned resume record (schema, record SHA, folder), not just the presence of the pin. S1 matches both the plain and the numbered audit names (glob).

## 4. Test-code problems found by the runs and fixed (test files only)
- t241p2f1: the label existed from 2026-11-14; nothing ran; rerun as t241p2fa.
- t241p2fa: the p2e fixture's World.config imports common v26c (absent from the 2f path) -> p2f world_config; the frozen v2 and v2f each define LedgerError -> catch BoundaryError.
- t241p2fb: prepare already refuses to generate a batch for pending rows -> the T4b negative case generates its batch before the launch and records prepare's refusal as an extra guard.
- Walk: the b1 readback check first ran under chain s2ef (chain mismatch, wrong reason), then hit a copy-path artefact -> it now runs under b1's own chain s2ec with the original plan pin and is refused for released occupancy.

## 5. Declared test substitutions
- T1/T1b: the TEST bundle's stage entry is the shim (genuine bytes beside it); bundle_files/check_bundle/template location patched in the test process, as life2e.
- T4: runner run()'s transport replaced by run_remote (same payload, same command line, on 241); the launch entry seeded at CLOSED_PENDING_RESULT.
- W-2f: the injected call returns a LAUNCH_REFUSED reply built from the payload's config with remote v18f's keys (the real reply is exercised by p2fgate/p2frem); synthetic probe/VPN/clock records as in the 2e walk.

## 6. Not covered / for the reviewer
- The real recovery on the live policy and ledger has not run; it follows the code PASS (dry run on copies, Codex per-action review, then the real run).
- dependencies() is not called in T4b (it does not read the launch entry; the executor walk W-2f runs it with seeded upload rows).
