# Package 2h code self-check V1 (2026-11-17)

中文摘要：
- **已实现：** 恢复工具 P2H/recover_watchdog_pending_v1.py，按设计 V3（CODEX_REVIEW_ATTEMPT52 PASS）实现，不新写任何判定逻辑，全部交给冻结的 runner、acceptor、账本和写入器。
- **测试：** walk P2H/walk_p2h_v1.py，在真实 b2/r1 记录、真实策略、真实账本的副本上运行；不连服务器，不写任何真实文件。结果见 CHAIN_S2EF/test-evidence/h2f3/WALK_RESULT.json：
  - 工具共调用 116 次，用时 281 秒，以低优先级在本机运行，全部符合预期；
  - 完整运行的结果，与门自己的 ledger_step 参考结果逐字节相同；
  - 之后 C7 准入通过；
  - 22 个中间状态都能续做到完成；
  - 工具在 46 种情形下拒绝，拒绝时一个文件都不改；
  - 另有 3 项冻结门的检查：释放前 C7 和另一批发射都被拒绝；r2 在 P1 之后被拒绝。
- **与设计不同的一处（如实说明）：** 设计 2.7 写的是"241 CPU"。但真实的 b2/r1 计划钉住的是 Windows 绝对路径，冻结的 task_config 要按这些路径重跑 prepare，所以真实数据的验收只能在本机做。这与 2f 包的 T5 做法相同；运行很轻，只处理 JSON 和哈希，不用 torch。
- **真实运行前：** 实时策略、账本和 entries 都还处于 S0；E_B2/RECOVERY_R1 和 ENTRIES_S2/<r1> 都不存在。

## 1. Files
| file | SHA-256 | role |
|---|---|---|
| P2H/recover_watchdog_pending_v1.py | f982aa420c717895df2b0ad7b7ba04f2243f35fab6f7b26e81339f85e1a90fa4 | the tool (565 lines) |
| P2H/walk_p2h_v1.py | 03b9942d464de1e08bfb8b6fdd7f13bca4debe4d76bcb0b9d4921a273bbaf03b | the walk (test only) |
| CHAIN_S2EF/test-evidence/h2f3/WALK_RESULT.json | 091e86c49c31733bd32fa89abbb929770a38cca2e9b3d7e28f21c9b77b0ef6ce | the walk result (run f3) |

Earlier walk runs, kept as records:
- h2s1: case A only;
- h2f1: B failed on its own comparison of record pins, which differ per copy by design; walk fixed;
- h2f2: all cases passed, before the two added F cases.

## 2. Design → code
| design V3 | code |
|---|---|
| 2.2 O by phase (B1) | phase_r1 (174): neither key → readback_result; both → readback_result_as_returned and readback_result rebuilt as original; one key → refuse. authenticate requires O UNRESOLVED and `runner.record_result(...) == {"readback_result": O}` with b2's marker and acknowledged launch SHA (exactly the gate's reconcile call). In P-P1/DONE, `policy[R1] == x_p1` and `policy[B2] == x_p2` |
| 2.2 look record (NB3) | look_pending (133): on-disk LOOK.json fields; tool SHA 895763af; load_exact of the pinned tool; transport SHA 6af123c0; `tool.R` = b2 root; argv = `transport.ssh_argv(tool.REMOTE)`; stdout SHA; exact layout parse; sha256sum and ls size; < 64 KiB; canonical |
| 2.2 wire and derived copy | authenticate: wire watchdog None, UNRESOLVED, state COMPLETE, terminal SHA = state.result_sha256, census clear; deep copy; changed keys asserted == ["outcome", "watchdog"]; frozen `accept.verify_wire(canonical(derived), r1 plan, r1 SHA, identity, b2 plan, 0, launch_sha=known)` (the runner's own validate path, including identity and transport-interval checks); requires COMPLETE and the known launch SHA; completion bytes from the acceptor's data |
| 2.3 record | record_doc: input pins, original-result SHA, pending SHA/bytes/status, derived-wire SHA and changed keys, recovered-result SHA, classes, completion SHAs, stage-1 SHA, tool SHA, decision section and words (no file SHA, since AMENDMENT_REQUEST.md grows); no timestamp, no progress |
| 2.4 order, file rule | step_names: R1..R8, E1..E7, L1..L6, P1, P2; write_new = open "xb" + fsync; prefix() accepts only equal present prefixes; only_listed() refuses other files (RUN_n, AUDIT_P1/P2 allowed in the recovery folder) |
| 2.4 E | before E1, the frozen `accept.stage1_completions(out, recovered)` must equal X's completions; E file bytes = `E.dumps(accept.stage1_summary(recovered, b2 plan, r1))` and the completions (step2_entries layout) |
| 2.4 L | `c.ledger_for(...).stage1(row, attempt, {status, readback_entry, summary_sha256}, r1, s1_sha, rulings)`, as gate ledger_step |
| 2.4 P1/P2 | writer v8 configured as gate v26f (lines 97-100), mode recover-watchdog-pending, audits AUDIT_P1/P2; build() requires the entry to equal the reconstructed original. readback_result = dict(verified, evidence_sha256 = O's); terminal_by_readback = {readback_entry, summary_sha256, **readback_result, recovered_by} |
| 2.4a exclusivity (B2) | exclusivity (302): b2-prefixed policy entries outside the three; other entries naming b2, its plan SHA or marker; USER_APPROVAL_READBACK2/3 or approvals naming other b2-series entries; b2-series folders in EXECUTION_V16F, EXECUTION_V16G, A4_ACTIONS; any `policy.gate-v8-*.pending` |
| 2.5 states | find_state (391): R/E prefixes, ledger prefix (ledger_rows), r1/b2 phases, audit presence iff the entry changed; the transitions table; next step |
| run records | run_record: write-once RUN_<n> (probe, state found, steps, stopped_after) after a non-refused invocation; a refusal writes nothing |
| live safety | paths(): the live policy forces every live root, the pinned look record and decision; a copy needs every root explicit and may never name the live ledger, entries or recovery folder |

## 3. Walk results (h2f3)
- **A:**
  - S0 → DONE in 23 steps;
  - entries exactly as design 2.4 (all other keys equal to the live entries);
  - every pin resolves, and the pending copy has SHA 77154ed8…;
  - the original r1 record is unchanged;
  - the entry files and the whole ledger are byte-equal to the frozen gate.ledger_step("stage1", …) run on a second copy;
  - a C7 plan from bindings v2f `evidence` passes evidence_target and check_evidence_admission;
  - conflict for a b1-plan launch passes after DONE;
  - a rerun on DONE writes only a RUN record.
- **B:** after each of R1..R8, E1..E7, L1..L6 and P1 (22 copies):
  - the copy stopped with exit 3;
  - the real fields held at that point: r1 had no recovery keys through P-L6, and b2 stayed LAUNCHED;
  - the resumed run reported the expected state (P-R(i), P-R, P-E(i), P-E, P-Lk, P-L6, P-P1) and reached a DONE equal to A's. Copy-specific record pins were each checked against their own file first.
- **C:** a torn R file, a differing completion, an extra file in RETURNED and a torn E file were all refused.
- **D:** at S0, P-E and P-L3, each of these was refused by exclusivity: an r2 entry, an r2 approval, an A4_ACTIONS r2 claim, an EXECUTION_V16F r2 folder, an e1 entry.
- **G:** at P-L6:
  - C7 was refused by evidence_target;
  - another launch was refused by conflict;
  - r2 init was PERMITTED by check_readback_sequence, which shows why the operator rule is needed;
  - after P1, r2 init was refused ("predecessor outcome is not eligible").
- **F:** 27 refusals, each with the policy, ledger, entries and recovery-folder listing unchanged. They cover:
  - the pending bytes, the look stdout, argv/root, tool SHA, a non-canonical proof, another marker, another plan, the status, the budget;
  - the r1 SUMMARY and stdout, the launch acknowledgement, a non-COMPLETE state, an unclear census;
  - a probe naming b2 (the real e2m_171222 bytes), a stale probe;
  - P-P1 with readback_result or readback_result_as_returned differing, one recovery key only;
  - a row with another stage1, rows out of spec order, r1 changed with rows missing, b2 released with r1 original;
  - a writer pending file, a changed stage-1 file, a changed record, an audit with the policy unchanged.

## 4. Adversarial table (what could still go wrong)
| risk | handling |
|---|---|
| the derived wire changes something besides the proof | the tool computes the changed-key set and requires exactly outcome and watchdog; the acceptor re-binds watchdog, launch, state, terminal, batch files and run receipts |
| COMPLETE rests on our parsing of the look | the bytes must equal the server's sha256sum and listed size, and LOOK.json's stdout digest, argv (from the pinned tool and transport) and tool SHA must match; the acceptor then binds the proof's watchdog identity to state.watchdog (same_instance), the target and the launch budget |
| an r2 started while the state is partial | operator rule; tool check at every start and resume (D cases). Not detectable: an action started elsewhere with no policy, approval or folder trace. No cron or monitor job exists (Codex ATTEMPT52 NB2: confirm again before the real run) |
| crash inside the policy writer | audit written, policy unchanged → stop and report (F audit case); a leftover pending file → exclusivity refusal (F case). Neither is repaired automatically |
| crash inside a ledger write | the frozen ledger's own checks (lock file or an incomplete version) refuse its state(); the tool stops and reports |
| record pins differ by environment | the record names absolute input paths, so X differs per environment by design; on the live run all paths are the fixed live ones, and a resume recomputes the same bytes |
| evidence_sha256 | O's (the r1 RETURNED artifacts), as design 2.4; the saved completions live in E_B2/RECOVERY_R1/RETURNED, pinned by the record |
| --stop-after | test aid only; an unknown step is refused; exit 3 |

## 5. Not done here
- Freeze (user approval).
- The real run, which needs a fresh probe, a Codex per-action review and user approval. Its preconditions:
  - live S0 (verified now);
  - no scheduled job;
  - exclusivity clear.
- Part B.
