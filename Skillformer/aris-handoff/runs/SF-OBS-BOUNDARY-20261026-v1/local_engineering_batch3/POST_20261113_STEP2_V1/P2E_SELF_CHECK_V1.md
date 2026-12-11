# Package 2e: implementation self-check V1 (2026-11-16, Taipei)

中文摘要：
- 第 2e 包（修订 v6.3：批次 E 里训练 38,400 步的行，单条上限统一为 10 小时）按已通过的设计 V2（复审 ATTEMPT40 PASS）实现完毕。
- **派生：**
  - prepare_step2_v2c：配置新增 `v63` 钉；双向上限规则；
  - 执行链 s2ec：common v26c 加 v63_cap_rule，另有 6 个文件只改名字；
  - supervisor v17、remote v18 逐字节复制，SHA 已断言；
  - 走查脚本 walk_s2ec_v1。
  三份生成脚本重跑后，11 个文件逐字节一致。
- **241 测试：**
  - t241p2e1：3 处测试代码问题，派生模块都没问题；2b 的 5 个套件原样复跑，全部通过；
  - t241p2e2（最终字节）：p2ecap 5、life2e 3、p2eiso 1，全部通过。
- **服务器端不变：** s2ec 与 s2e 的服务器代码包，文件名到 SHA 的映射完全相同（56 个文件）。这一点在两个独立进程里比较过，所以不用重新上传代码包。
- **本地走查 ws2ec_w2：**
  - 上传、发射、读回各恰好 1 次注入的 SSH 调用；
  - W5 用真实的 validate_approval 检查：21 条一批被拒；16 条（到期设为 7 天减 1 小时）也被拒；10 + 11 条的两半都通过。
- **冻结清单复核：** 2a 13、2b 37、2c 21、2d 28、view v2 4、第 1 包 38，全部 OK。
- **复审方式：** 按用户委托，复审改由 API 调用 claude-fable-5-2 进行，记为同家族的临时复审。

## 1. What was built
| file | how | change |
|---|---|---|
| P2E/prepare_step2_v2c.py | P2E_BUILD_PARTS/derive_prepare_v2c.py from frozen prepare_step2_v2 (d3e54030…) | `v63` config key; constants V63_EXCERPT_SHA256 (092461d7…), V63_SECONDS 36,000, U_LENGTH 38,400, GENERAL_SECONDS_MAX 21,600; `cap_rule(config, segment, batch_rows, roster)` called in build right after check_d6_order (live and frozen regeneration both run it); the CLI sets up s2_paths |
| CHAIN_S2EC/a4_action_common_v26c.py | P2E_BUILD_PARTS/derive_chain_s2ec.py from frozen common v26 (700b4a60…) | the `seconds <= RUN_SECONDS_MAX` clause removed from the per-run check, and `v63_cap_rule(prep["config"], spec, requests)` at the end of task_config: segment from the pinned config; every request cross-checked through e_row (segment and updates); positive-int seconds; mixed updates refused; then the same three branches as prepare. P2E on the path; CHAIN_FILES names prepare_step2_v2c at P2E |
| CHAIN_S2EC/{gate v26c, runner v26c, accept v17c, accept_evidence v2c, executor v16c, bindings_s2_v2c} | same script | token swaps in the code body only; exact counts asserted per file and per token; no other chain name remains; each predecessor docstring is kept verbatim under a new header |
| CHAIN_S2EC/a4_detached_supervisor_v17.py, a4_detached_remote_v18.py | same script | byte-identical copies (SHA asserted before and after) |
| CHAIN_S2EC/walk_s2ec_v1.py | P2E_BUILD_PARTS/derive_walk_s2ec_v1.py from walk_s2_v2 | test only |
| tests | new | P2E/p2e_fixture_v1.py, test_p2e_cap_v1.py, test_p2e_life_v1.py, test_p2e_isolation_v1.py; FIXTURES_P2E (the real joint identity decision and the confirmed v6.3 V2 text) |

## 2. Refinements and deviations
1. **Test 5 (approval windows) runs in the local walk (W5), not on 241.**
   - It calls the real common v26c validate_approval in process, with an approval assembled as executor v16c assembles it (TEST probe, VPN and clock records).
   - The VPN method document and the real 241 probe bytes the evidence needs are local files.
   - Result:
     - 21 rows: refused;
     - 16 rows: refused, even launched at once with the run authorization expiry at 7 days − 1 h (it needs more than local_hard 601,535 s + margin 331 s = 601,866 s; that expiry gives about 601,200 s). The 7-day bound minus the few minutes since the reply allows about 604,560 s, so 16 rows are admissible only with an expiry within about 45 minutes of the 7-day bound and an immediate launch: conditionally admissible, as the design review said;
     - halves 10 and 11 (local_hard 381,575 and 418,235 s): admitted.
   - **Operator consequence:** Q2b runs as two batches of about 10 and 11 rows.
2. **The delayed-reply case for 16 rows (reply 2 days old)** is refused, but 16 rows are refused even at once. It shows the 7-day bound, not a separate effect.
3. **split_check refusals.** "Joint rows not last" is caught first by the coverage check, because moving a joint row changes the concatenated order. The dedicated joint-last check is still in split_check, after the coverage check.
4. **Three test-side fixes between the two runs;** derived modules unchanged:
   - (a) the E-det lifecycle part moved to its own test with a fresh world, because register_qb settles Q1 through the ledger API and the Q1 rows of the same ledger were already launched;
   - (b) p2eiso checked "a4_action_*" names too broadly and caught the chain's shared helpers (common v7/v20/v23, remote/runner v7, wire v3). Now the chain's own 10 modules must resolve in CHAIN_S2EC or P2E, and the shared helpers must be the same files with the same SHAs in both chains;
   - (c) the isolation probe imports the chain's preparation tool explicitly, as common.prepared does.
5. **The bundle map** (56 files, sha 815f22f2…) is equal in s2ec and s2e, both locally (two processes) and on 241 (p2eiso). The runner's payload sources for supervisor and remote are equal by content SHA. The derived local control modules naturally differ in name and hash.
6. **Q2b second batch: operator rule, not enforced in code.** It is not prepared while any first-batch row is pending or stopped (design V2 section 3.4). prepare already refuses unlaunchable rows of the second batch's own list.

## 3. Design section 4 tests to cases (t241p2e2 unless stated)
| design test | cases |
|---|---|
| 1 prepare cap | p2ecap Prepare: Q1 at 36,000 with the pin generated (6 requests at 36,000, updates 38,400). Refused: 21,600, 35,999, 36,001, no pin, a pin to other bytes. E-det pair (real Q-b lock) at 16,200 without the pin generated; refused at 36,000, with the pin, and both. Rule function: mixed updates refused; 19,200 rows GENERAL (<= 21,600, no pin), 36,000 or a pin refused |
| 2 common cap | p2ecap Common: the generated Q1 and E-det batches accepted. Refused: seconds 21,600 / 36,001, config without the pin, a pin to other bytes, a config segment differing from the rows, a row of another segment (e_row), spec and requests naming different runs; E-det at 36,000 and with the pin |
| 3 lifecycle | life2e test_3a: Q1 at 36,000 generated, admitted, registered 6, stage 1 (5 COMPLETE, 1 NOT_STARTED_DEADLINE), stage 2; the frozen plans validate after each step; a second admission refused; the late row's continuation generated and admitted. test_3b: E-det pair at 16,200 without the pin, valid from its frozen snapshot, admitted |
| 4 Q2b split | life2e test_4 (Q-b lock, Q1c and E-det settled, declared E-det report patch, the real joint decision pinned for batch B): batches A (10) and B (11) generated, valid, same gates and lock (the registered lock SHA), all requests at 36,000; split_check passes and refuses a pair cut, overlap, a missing row and joint not last |
| 5 approval windows | local walk W5 (section 2.1) |
| 6 walk | CHAIN_S2EC/test-evidence/ws2ec_w2: U1 and U2 FAILED_NO_RETRY, L1 LAUNCH_UNKNOWN (every Q1 row pending), R1 READBACK_FAILED; 1 injected SSH call per step, 0 real probe and clock calls |
| 7 untouched | t241p2e1: p2bunit 8, p2bledger 3, p2bprep 4, p2bedet 3, life2b 4 (U = 19,200 fixtures) unchanged. Frozen lists: P2A 13, P2B 37, P2C 21, P2D 28, view v2 4, P1 38 all OK |
| 8 isolation | p2eiso: fresh python -I processes; chain s2ec's 10 own modules resolve in CHAIN_S2EC or P2E; no s2e module loaded; the shared helpers are equal; supervisor and remote SHA equal to s2e's; bundle map and payload sources equal; the bindings and executor CLIs print their usage |

## 4. Design carry-forward (P2E_DESIGN_CARRY_FORWARD_V1)
| item | where |
|---|---|
| 1 bundle map and payload bytes | section 2.5; p2eiso |
| 2 validation kept | the existing positive-int and limits-equality checks untouched; roster and plan validation unchanged; the rule in build and in common |
| 3 timing wording | v6.3 V2 and design V2; nothing in code depends on it |
| 4 Q2b split | p2e_fixture_v1.d6_rows / split_check (D6 order built first); life2e test_4; section 2.6 |
| 5 windows | W5 (section 2.1); W bounds untouched (only the per-run check changed) |
| 6 tests are obligations | sections 2–3 report results, including the test-side fixes |

## 5. Not covered
- A real 36,000 s run on the GPU.
- A real server reply to the batch-E launch and readback (the walk stops at the SSH boundary).
- The evidence readback for batch E (walked after the first real stage 1, as for 2a and 2b).

## 6. Files
P2E_REVIEW_FILES.json lists every file with SHA-256. Server logs: POST_20261110_FORMAL_CHAIN_V1/SERVER_TESTS_t241p2e1.log and SERVER_TESTS_t241p2e2.log. Probes: s241p_2e_t1 and s241p_2e_t2, both CLEAR.
