# Package 2i code self-check V1 (2026-11-17)

中文摘要：
- **已实现：** 按设计 V2（CODEX_REVIEW_ATTEMPT57 PASS）派生链 s2ei。
  - 唯一的功能改动是 supervisor v17i：写 watchdog 证明的期限改为 120 秒，仍以 hard − 0.5 为上限；
  - 其余模块只改名字，执行器从 v16g 派生；
  - 新增撤回补完工具 finish_proven_withdraw_v1i。
- **241 测试（t241p2i2，CPU，我们自己的 selftests 目录），14/14 通过：**
  - 期限单元测试 4/4：v17 重现 b2 的状态，v17i 写成功；接近 hard 时仍被截住；超时的写入进程被杀并被回收；
  - 远端测试 3/3：在 s2ei 上真实发射，v17i 写成 watchdog.json（NOT_NEEDED），没有 .pending；
  - 门测试 7/7：包括撤回补完的回归测试。
- **本地 walk（i2w1）通过：**
  - 发射被拒后，占用释放，6 行撤回；
  - 门停在撤回 3 行或 0 行时，s2ef 的旧补完工具拒绝 s2ei 的计划，v1i 只补完剩下的行，第二次运行什么都不写。
- **第一轮 241 测试（t241p2i1）的问题：** 远端测试 T1 出错。原因在测试本身：派生后的路径上没有冻结旧版远端回归检查所需的 supervisor v17。已在测试派生脚本里修正，门测试和夹具重新生成后字节不变。两次运行的日志都保留。

## 1. Files
| file | SHA-256 | role |
|---|---|---|
| P2I_BUILD_PARTS/derive_chain_s2ei.py | a46f5a0fec15c68b88361f6207a4b3c4763e6048dc9c342ab64ab28b9780d89f | chain derivation (asserted) |
| P2I_BUILD_PARTS/derive_tests_p2i.py | e32ebbdfe388e99f3a1355104d703d39bf449597da71936260bff033c70a75c9 | test derivation (asserted) |
| CHAIN_S2EI/a4_detached_supervisor_v17i.py | c0840cc86f65ae1d04e9cf74efd6a575fd5c2fedd81a425f3c4448298beb92be | the functional change |
| CHAIN_S2EI/a4_action_common_v26i.py | e7b1d27d68ce66673edc60f3b2b499a65647fa3ef96a87cfa8ac33475562bf51 | names, P2I path, CHAIN_FILES |
| CHAIN_S2EI/a4_action_gate_v26i.py | d8498e212a5e48109be857e43ab7a8c300456731137b0154a799e43330b626b4 | names |
| CHAIN_S2EI/a4_action_runner_v26i.py | e14bdb21bbf7819b74b3f9114424fe5afdccff3c295d165973bed25a62d93233 | names |
| CHAIN_S2EI/a4_detached_accept_v17i.py | 501d95ac7782040bedc8b0c59e60b0151f0573f132ed1a26bfd072080dacbce0 | names |
| CHAIN_S2EI/accept_evidence_v2i.py | 1907534288c27db533ae46ed38090a34eea58be9d415a66faade7766a19a3247 | names |
| CHAIN_S2EI/bindings_s2_v2i.py | f4afa672748a2ff6e00ff60fc4481d3845eac08a524639b08a9d1d972bb78473 | names |
| CHAIN_S2EI/a4_detached_remote_v18i.py | 43823bb34e432e04f2628553f94438d216bc9c8c5284be299e4e51513bac0c17 | names |
| CHAIN_S2EI/execute_delegated_action_v16i.py | cb39eb936cf5bee837a160677c77070619a302c5da4396d012f27595d9c2af2a | names (from v16g) |
| P2I/finish_proven_withdraw_v1i.py | fb7cef102a729b66e873c66d221909a938e82fe9d46627bf853436fbc4811175 | B1 finisher |
| P2I/test_p2i_receipt_v1.py | 438eede2903e2343759ea2c664f7bfa7847d45f14b446245cc4733ea3cc10d6b | 241 unit test (new) |
| P2I/test_p2i_remote_v1.py | bf78cfb8c7787d1c6d95356a5b0253362043e8286a104aee306df77fe4a4167f | derived remote suite |
| P2I/test_p2i_gate_v1.py | 358eef00be03cf90d27ad0e94f60d172d25c4cdc447a36e444d77a12d265099f | derived gate suite |
| P2I/p2i_fixture_v1.py | 411bf1db2d1b97e78e6ac349b801861f31ca8c1fb95bc8da7144f0bca6f42820 | derived fixture |
| CHAIN_S2EI/walk_s2ei_v1.py | d6d2889a6a8aa577fb19a614f57d19de9ba015611b8fd5f16ca99aa7a4821076 | local walk |
| ../POST_20261110_FORMAL_CHAIN_V1/run_server_tests_241p2i_v1.py | 7db1521ead2a4c3b8d946a1cba58146ca4fcd0dd6d308e913397295201c22d70 | 241 runner layer |
| P2I_REVIEW_DIFF_V1.txt | (review aid) | unified diffs of the 13 derived files against their frozen sources |

## 2. Design → code
| design V2 | code / evidence |
|---|---|
| 2.1 v17i | P2I_REVIEW_DIFF_V1.txt, first file: the header, `RECEIPT_SECONDS = 120`, and the one deadline line; nothing else |
| 2.2 name swaps | derive_chain_s2ei.py asserts exact token counts per file body (from the frozen bytes) and the absence of every other old name. Provenance comments (# v26f, # v18f, # v16g) are kept. The diff file shows only name tokens and headers, plus the three common edits: P2I constant, P2I on sys.path, and CHAIN_FILES finisher → P2I |
| 2.2 finisher v1i (B1) | CHAIN_S2EI path, common/runner v26i imports; record root through common v26i record_path (unchanged code) |
| 2.3 sweep | after writing, derive_chain_s2ei imports common v26i and checks that every CHAIN_FILES member outside CHAIN_S2EI names no s2ef module in code (comments stripped); passed. CHAIN_FILES contains finish_proven_withdraw_v1i.py and the i files |
| 3.1 receipt test | test_p2i_receipt_v1 (below) |
| 3.2 derivation check | the derivation asserts; P2I_REVIEW_DIFF_V1.txt for the reviewer |
| 3.3 detached suites | p2irem / p2igate derived by derive_tests_p2i.py (token counts asserted). The disclosed edits: the watchdog receipt assertion, the legacy-tool path to P2F, the test bundle's v17i bytes, CHAIN_S2EF appended for the frozen v18 regression |
| 3.4 / 3.5 walk and B1 regression | walk_s2ei_v1 (local) and p2igate T4c (241) |

## 3. Results
### 241, t241p2i2 (SERVER_TESTS_t241p2i2.log f401e0ed…; probe s241p_2i_171541 CLEAR)
- **p2ireceipt 4/4:**
  - (a) v17: False after 0.94 s, signal SENT, reaped by bounded_receipt, complete .pending and no watchdog.json (b2's state). v17i: True after about 2.3 s, watchdog.json published;
  - (b) hard = now + 5: v17 False, v17i True after about 2.2 s;
  - (c) hard = now + 1.5: v17i False after about 0.9 s, SENT, reaped;
  - (d) budget 3, delay 10: v17i False after about 2.9 s, SENT, reaped.
  - Every False case asserted: the writer's identity (ppid = helper), the SENT status, the exit/reaping, and a complete canonical .pending.
  - Limitation stated: a sleeping writer does not prove termination under uninterruptible I/O.
- **p2irem 3/3:**
  - T1 (Q1) and T1b (Q2b, four extra controls): a real launch through remote v18i runs supervisor v17i with the shim's real stage preflight to LAUNCHED/RUNNING. After the stop file, watchdog.json NOT_NEEDED is published with no .pending, and no marker process is left.
  - The terminal state is FAILED because the shim's batch state is minimal, the same as in 2f's t241p2f runs.
  - T1's frozen-v18 regression still refuses the control set.
  - T2: the pre-write refusals as in 2f.
- **p2igate 7/7:**
  - T4 / T4b as in 2f;
  - T4c (B1 regression on 241): row-lock stops after the policy commit before any row and after 3 of 6; record-result cannot be repeated; the legacy tool refuses; finish_proven_withdraw_v1i withdraws exactly the remaining rows; a second run writes nothing; the next batch passes admission;
  - the finisher refusals, including a plan whose chain is not s2ei.

### 241, t241p2i1 (first run; kept)
- p2ireceipt 4/4 and p2igate 7/7 passed. In p2irem, T1b and T2 passed (T1b already showed the published NOT_NEEDED receipt).
- T1 errored in the test's frozen-v18 regression helper: `No module named 'a4_detached_supervisor_v17'`, because CHAIN_S2EF was no longer on the derived test's path.
- Fix in derive_tests_p2i.py: append CHAIN_S2EF to sys.path inside that helper only. Re-derived: the gate test and fixture are byte-identical; only the remote test changed.

### Local walk i2w1 (CHAIN_S2EI/test-evidence/i2w1/WALK_RESULT.json 3fff270a…; copies of the live policy and LEDGER_S2)
- **L2, b951 (Q1c rows):** executor v16i → LAUNCH_REFUSED, RELEASED_NEVER_STARTED, all six rows launch_withdrawn.
- **L3, b953 (row-lock 3):**
  - 3 rows left pending;
  - the P2F finisher refused ("step-2 chain SHA differs");
  - v1i withdrew 3, and a second run withdrew 0.
- **L3b, b954 (row-lock 0):** 6 left pending; v1i withdrew 6, and a second run withdrew 0.

## 4. Adversarial table
| risk | handling |
|---|---|
| a missed name site makes s2ei call s2ef code | asserted counts plus an absence check per file; the post-derivation import sweep; 241 suites run only s2ei modules (T1's regression loads s2ec v18 explicitly) |
| a v17i bundle with a v17-named launch command | remote v18i names a4_detached_supervisor_v17i.py; p2irem's real launch ran it (watchdog.json published by v17i) |
| a longer receipt hides a stuck writer | the writer is still SIGKILLed at the deadline (d); the deadline is capped at hard − 0.5 (c) |
| the post-kill path changes | (b) shows the up-to-4.5 s case; the term/kill schedule is unchanged |
| a concurrent readback during a delayed write | unchanged conservative behavior (active census → RUNNING_BY_READBACK/UNRESOLVED); not newly tested |
| the finisher missing for s2ei | v1i in CHAIN_FILES; tested on 241 (T4c) and locally (L3, L3b) |

## 5. Not done here
- Freeze (user approval).
- The Q1c batch: bindings v2i, a bundle upload with v17i, and per-action reviews.
- The deferred readback fallback.
