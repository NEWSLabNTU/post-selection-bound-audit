# Package 2g: implementation self-check before the Codex code review (2026-11-17)

中文摘要：
- 按设计 V1 实现（设计复审 PASS：CODEX_REVIEW_ATTEMPT46）。
- 由冻结的执行器 v16f 派生出 v16g：只改 parse_probe 认定"探测自己的 sshd"的方法，并在摘要里加一个记录字段，其余逐字节相同。
- 241 测试 t241p2g1：6 项全部通过。
  - 用真实的探测输出：v16f 拒绝多会话的情况，v16g 接受并记录其他会话；
  - 只有一个会话时，两者结果相同；
  - 对抗用例全部被拒；
  - check_probe 端到端测试通过；
  - 派生脚本能逐字节重现 v16g。
- r1 尚未被消耗：策略里没有 r1 条目，重试也还没执行。

## 1. Files
| file | sha256 |
|---|---|
| P2G_BUILD_PARTS/derive_executor_v16g.py | ac706c69… |
| CHAIN_S2EF/execute_delegated_action_v16g.py | 66384170… (from frozen v16f f2c4677a…) |
| P2G/test_p2g_probe_v1.py | b8926625… |
| FIXTURES_P2G/<label>/{PROBE.json, stdout.txt} | byte copies of SERVER_PROBES e2r1_p, e2r1_p2, e2ub_p, e2la_p, e2m_170622, e2m_170722, e2m_171322 |
| ../POST_20261110_FORMAL_CHAIN_V1/run_server_tests_241p2g_v1.py | a3de48e5… |

Diff against v16f: P2G_REVIEW_DIFF_V1.txt. The code body changes only in parse_probe:
- the head / sshd selection;
- the other_sessions list;
- the summary field.

The docstring has a new header. The code body has no self-name, as the derive script asserts.

## 2. Evidence (SERVER_TESTS_t241p2g1.log)
| design item | result |
|---|---|
| real multi-session outputs | e2r1_p, e2r1_p2 (3 sshd), e2m_171322 (2): v16f refuses; v16g accepts, other sessions 2 / 2 / 1 |
| single-session outputs | e2ub_p, e2la_p: v16f == v16g except recorded_other_sessions 0 (coexist on and off) |
| target tree | e2m_170722 (3 sshd + the running b2 tree): with the b2 readback own_root accepted, tree own, 2 others recorded; without own_root refused (could be ours); e2m_170622 (1 sshd + tree): v16f == v16g |
| adversarial (Codex NB1) | second full chain under another sshd, missing head, head parent bash, head parent a non-thsxw sshd, duplicated inner link, other session child naming our WORK root: all refused; other session child with an other-mainline command line: accepted and recorded; GPU threshold above free: refused (Codex NB2) |
| check_probe (Codex NB2) | accepted with a CLEAR inspection of the exact bytes; refused for an inspection of other bytes, a non-CLEAR inspection, a record stdout SHA mismatch, a record argv mismatch |
| derivation | the derive script reproduces v16g byte for byte; 10 changed code-body lines, all in parse_probe |

## 3. Carry-forward from the design review
- NB3: the plans' chain pins still name v16f. The method record and the new review binding identify v16g. The ATTEMPT45 approval is not reused: r1 gets a new binding, a new review and a new delegated approval.
- NB4: the extra sessions are described as "additional same-account interactive sessions" (their attribution is not proven).
- NB5: before preparing the new r1 package, I re-check that r1 was not consumed: no policy entry, no claim. The earlier refusal records (E_B2/r1_executor_console.txt, e2r1_p, e2r1_p2) are kept.

## 4. Not covered
- The executor's end-to-end run with v16g on a policy copy (the walk) is not run. The change is confined to parse_probe, which check_probe calls directly; the rest of the executor is byte-identical.
- The real r1 run follows the freeze and its own per-action review.
