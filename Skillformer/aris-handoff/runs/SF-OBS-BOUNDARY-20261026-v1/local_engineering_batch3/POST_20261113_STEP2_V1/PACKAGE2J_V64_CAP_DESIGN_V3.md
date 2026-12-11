# Package 2j: implementing amendment v6.4 (64,800 s cap), design V3 (2026-11-19)

中文摘要：
- **V2 的复审结果：** BLOCK（CODEX_REVIEW_ATTEMPT63），一个阻断项：截止时间测试里"授权或监管截止更早、成为约束"这一情形到达不了。
  - run_one 的入口检查和记下开始时刻用的是同一次时钟读数，三个时钟都至少要剩 65,400 秒才放行，所以放行的运行硬截止永远是开始 + 64,800 秒；
  - V3 把这一情形换成可以到达的边界：三个时钟各自单独测，刚好剩 65,400 秒放行、65,399 秒拒绝；调度准入的 65,460 秒门槛和训练进程的 600 秒预留保留；
  - 非阻断意见照办：记录器放在 supervise_and_accept 交接处，并提供确定的启动 GPU 观测；Q2 的通道说明写准确（释放 2 才允许两个通道，用户决定 Q2 仍是一个通道）。
- **V1 的复审结果：** BLOCK（CODEX_REVIEW_ATTEMPT62，gpt-6.2-astra），三个阻断项。都已在代码里核实属实，V2 的改法：
  1. **时间路径追错了：** 批次 E 的运行走的是 stage v20 的 run_one，不是 formal_training_run_v17.run()。
     - run_one 的截止时间是 min(开始 + 64,800, 授权截止, 监管截止)；
     - 训练进程再提前 600 秒停（WORKER_RESERVE_SECONDS），所以实际训练截止在开始 + 64,200 秒，软 UTC 截止是授权截止前 600 秒；
     - 准入另有 660 秒的保护检查。
     
     表格已改正。测试改为用固定时钟走这条路径，并测时间不够时在准入和 run_one 入口被拒。
  2. **漏了 E-det 前提：** 生成 Q2 批次要求 E-det 三元组是 COMPLETE_VALID，单通道也一样。所以 Edet_Qa 必须先跑完，才能生成任何 Q2a 批次。
     - walk 改用只在测试里构造的账本和报告，经真实检查达到 COMPLETE_VALID；保留 PENDING 时被拒的检查。
     - Edet_Qa 是 960 步、最多 21,600 秒，不受 v6.4 影响，可以用已冻结的链 s2ei 先跑，与本包的实现并行。这需要单独决定。
  3. **测试打错了地方：** 旧格式、旧键的拒绝在 prepare.build 和 common.task_config 里，不在两个上限函数里。改为经这两个入口测试；64,799、64,800、64,801 和引用的测试仍放在上限函数上。
- **非阻断意见：**
  - walk 用 W = 14,400 秒；
  - bindings 里对 prepare 的引用也要换；
  - 派生的测试夹具要用新格式、64,800 秒、v64 键和修订文件。
  
  这三条照办。supervisor 和 remote 保持原名原字节，复审认可。

## 0a. Round-2 table (CODEX_REVIEW_ATTEMPT63, BLOCK)
| item | V3 answer | section |
|---|---|---|
| B1 unreachable binding-limit case | replaced by reachable boundaries per clock: accept at exactly 65,400 s remaining, refuse at 65,399 s; admission threshold 65,460 s kept; 600 s worker reserve kept | 4 item 2 |
| NB1 recorder placement | recorder at the supervise_and_accept handoff (captures the actual deadline, calls the real soft_limits, stops there); deterministic startup GPU observation supplied | 4 item 2 |
| NB2 Q2 lanes wording | release 1 permits one lane, release 2 two; the user's decision keeps Q2 at one lane | 5 |
| NB3 B3 closed | unchanged | 4 item 1 |

## 0. Round-1 table (CODEX_REVIEW_ATTEMPT62, BLOCK)
| item | V2 answer | section |
|---|---|---|
| B1 the run_one deadline path and the worker reserve | table corrected; fixed-clock tests of run_one entry checks, the hard deadline, the worker's soft limits and the refusals | 2, 4 item 2 |
| B2 the E-det prerequisite | test-only E-det ledger and report reaching COMPLETE_VALID through the real triple_state; a PENDING refusal case; Edet_Qa named as a live prerequisite | 4 item 4, 5 |
| B3 schema and key rejection at the right layer | through prepare.build and common.task_config; the boundary and pin tests stay at the helpers | 4 item 1 |
| NB1 walk W | W = 14,400 s | 4 item 4 |
| NB2 bindings import and fixture | bindings v2j imports prepare v2d; derived fixture uses the new schema, 64,800 s, `v64` and the amendment file | 3, 4 item 3 |
| NB3 byte copies | kept | 3 |

## 1. The rule today and the rule to implement (as V1)
- **Today** (frozen; the v6.3 V2 pin is 092461d7…):
  - common v26i v63_cap_rule (lines 126-128, 354, 358-390) and prepare v2c cap_rule (82-85, 168-191);
  - E-det: 960 updates, ≤ 21,600 s, no pin;
  - U-length (38,400) non-E-det: exactly 36,000 s with the v63 pin;
  - otherwise: ≤ 21,600 s, no pin.
- **v6.4** (V2 text e4c19638e528c9c02d7b4c923705caeb5015265f41f1aec309efc60d92b37440):
  - E-det and other update counts: unchanged;
  - U-length non-E-det: exactly 64,800 s with a `v64` pin whose bytes hash to e4c19638…;
  - a U-length config with any other seconds, a v63 pin, or no pin is refused.
- **Refusing old configs:**
  - prepare v2d replaces the config key `v63` with `v64` and bumps CONFIG_SCHEMA, so a v2c config is refused by the key-set and schema checks (prepare 144-146, 315);
  - common v26j reaches the same checks, because task_config regenerates the controls through prepare (273-277, 302-314).

## 2. Timing limits on the 64,800 s path (traced; corrected)
| place | how it uses the per-run seconds | change |
|---|---|---|
| prepare cap_rule (v2c 172-191) | exact 36,000 with v63 | v2d: exact 64,800 with v64 |
| common task_config / cap rule (v26i 354, 358-390) | the same rule on the pinned prepare config | v26j: the v64 rule |
| common launch limits (v26i 414-449; W_MIN 4 h, W_MAX 72 h at 130) | action_seconds within [t_max + guard + W_MIN, runs × (t_max + guard) + W_MAX] | none |
| bindings batch() (v2i 82-104) | action_seconds = runs × (t_max + stage_guard) + W; calls prepare before common validates | v2j: imports prepare v2d |
| common approval checks (v26i 937-955) | expiry covers action_seconds + margin; the approval is at most 7 days old | none (this is what limits a batch to about 8 rows) |
| stage v20 admission (181-183, 712-727) | admission needs seconds + GUARD_MARGIN (660 s) of remaining time | none (bundle file) |
| stage v20 run_one entry (478-492) | refuses (SpawnLate) unless elapsed ≤ SPAWN_LIMIT and remaining supervised, auth-monotonic and auth-wall time ≥ run_seconds + ENTRY_MARGIN | none |
| stage v20 run_one deadline (494-514) | requires request seconds == run_seconds; hard deadline = min(started + run_seconds, auth_deadline, supervised_deadline); passed to supervise_and_accept | none |
| formal_training_run_v17 soft_limits / reserve_ok (96-110, 314-332, 576-583) | the worker's own checks fire at deadline − 600 s (WORKER_RESERVE_SECONDS) and at auth expiry − 600 s | none: effective training cutoff start + 64,200 s when the hard deadline is start + 64,800 |
| stage v20 child deadline (859) | spawn + SPAWN_LIMIT + seconds + CHILD_GRACE | none |
| formal_training_boundary_v17 (197) | seconds finite and > 0 | none |
| supervisor v17i / remote v18i timeouts | derived from the plan's limits | none (byte copies) |

The design-time search for other per-run caps in the batch-E closure found only the two rule sites. The code review re-runs it on the derived files.

## 3. Derivation (P2J_BUILD_PARTS/derive_chain_s2ej.py)
- **Sources (frozen):**
  - CHAIN_S2EI (P2I_FROZEN_SHAS_20261117.txt);
  - P2E/prepare_step2_v2c.py;
  - P2I/finish_proven_withdraw_v1i.py.
- **Functional edits:**
  - **common v26j:**
    - V64_EXCERPT_SHA256 = e4c19638… and V64_SECONDS = 64800;
    - v64_cap_rule, with the same structure as v63_cap_rule and the config key `v64`;
    - prepared() imports prepare_step2_v2d from P2J.
  - **prepare v2d:**
    - a new CONFIG_SCHEMA version; CONFIG_KEYS with `v64` instead of `v63`;
    - V64 constants; cap_rule returns "V64";
    - the `v64` shape check.
  - **bindings v2j:** imports prepare_step2_v2d (NB2).
- **Name swaps only:**
  - gate v26j, runner v26j, accept v17j, accept_evidence v2j;
  - executor v16j, from v16i: EXECUTION_V16J;
  - finisher v1j, from v1i.
- **Byte copies, not renamed:** supervisor v17i and remote v18i. The bundle file set equals b3's, and own-tree identity stays per batch (NB3).
- **Assertions:**
  - token counts per file body;
  - the 2i post-derivation sweep: no CHAIN_FILES member outside CHAIN_S2EJ names an s2ei module or prepare v2c in code;
  - CHAIN_FILES names prepare_step2_v2d in P2J and the j files.

## 4. Tests
1. **Cap and schema** (P2J/test_p2j_cap_v1.py, 241 CPU).
   - **At the helpers** (prepare v2d cap_rule and common v26j v64_cap_rule, each case through both):
     - U-length Q2a rows at 64,800 with the v64 pin: accepted;
     - refused: 64,799, 64,801, 36,000 with v64, 64,800 without a pin, 64,800 with the v63 pin, and a pin to other bytes;
     - E-det: 21,600 without a pin accepted; 64,800 or any pin refused.
   - **Through prepare.build and common.task_config** (B3):
     - a config with the v2c schema refused;
     - a config carrying the `v63` key refused;
     - a config missing `v64` refused;
     - the valid v2d config accepted and its controls reproduced byte for byte.
2. **Deadline path with a fixed clock** (P2J/test_p2j_deadline_v1.py, 241 CPU; B1).
   - **Accepted run, ample time:** stage v20 run_one is driven with a patched monotonic and UTC clock. Two disclosed substitutions:
     - a recorder replaces supervise_and_accept at its handoff: it captures the actual deadline and scope, calls the real formal_training_run_v17.soft_limits on them, and stops the test there (NB1);
     - observe_gpu returns a fixed, deterministic startup observation, so no GPU query runs.
     
     Assert that:
     - the entry checks pass;
     - the hard deadline equals start + 64,800;
     - the worker's soft_limits give start + 64,200 and auth expiry − 600 s.
   - **Entry boundaries, per clock** (B1): remaining supervised, auth-monotonic and auth-wall time are each set separately, the other two ample.
     - At exactly 64,800 + ENTRY_MARGIN = 65,400 s, run_one hands off, with hard deadline start + 64,800 and soft start + 64,200.
     - At 65,399 s it raises SpawnLate naming that clock's check, and the recorder is never reached.
     - An admitted run's hard deadline is always start + 64,800: the entry check and `started` use the same monotonic sample, and both other deadlines are then at least start + 65,400.
   - **Refusals:**
     - remaining supervised, auth-monotonic or auth-wall time below 64,800 + ENTRY_MARGIN gives SpawnLate with the failing check named, and the worker is never called;
     - at admission, remaining time below 64,800 + GUARD_MARGIN = 65,460 s means not admitted; exactly 65,460 s is admitted.
   - **Old cap:** the same checks at 36,000 s show the old cutoff (start + 35,400). This documents the b3 stop: the worker exited by its own soft budget.
3. **Derived 2i suites through s2ej** (derive_tests_p2j.py; NB2: the fixture uses the new config schema, 64,800 s, the `v64` key and the amendment file pin):
   - p2jrem, p2jgate (T4c with finisher v1j), p2jreceipt (regression), p2jprobe (v16j equals v16i).
4. **Local walk walk_s2ej_v1** (B2, NB1):
   - copies of the live policy and ledger;
   - a test-only E-det Qa history in the copied ledger, plus a matching E-det report that triple_state accepts as COMPLETE_VALID through the real code;
   - a TEST Q2a-subset batch (b96N, eight main rows in four head pairs, W = 14,400) generated by bindings v2j at 64,800 s with the v64 pin and the genuine Q1c proceed record;
   - gate init, conflict, admission and register_launches;
   - an executor v16j launch with the injected LAUNCH_REFUSED reply, then the finisher path;
   - refusal case: without the E-det history, generation stops with "E-det is PENDING".

## 5. Live order afterwards (not in this package)
1. **Edet_Qa first** (prerequisite for any Q2 batch, B2): 3 rows of 960 updates, outside v6.4 (≤ 21,600 s, no pin).
   - It can be generated and run on the frozen chain s2ei with prepare v2c now, in parallel with this package. It needs its own per-action review and delegated approval.
   - The registered E-det rule is the pair parallel and the solo alone. The user's 2026-11-14 decision: only E-det runs in parallel.
   - Running it now is a separate step, to be put to the user.
2. **Q2a in two batches** on chain s2ej after the freeze. An E-det release of 1 permits one Q2 lane and a release of 2 permits two (edet_triple_state_v1 138-146); the user's 2026-11-14 decision keeps Q2 at one lane. The batches: eight main rows in four head pairs; then four main rows in two pairs followed by the three joint rows.
   - Prepare accepts a D6-ordered subset (330-334).
   - The joint batch pins the user's joint identity decision (391-398).
   - The Q1c gate uses the proceed record 681e0aa9….
   - The E-det gate needs Edet_Qa COMPLETE_VALID.

## 6. Scope and approvals (as V1)
- **Basis:** amendment v6.4, confirmed by "确认 v6.4 e4c19638e528".
- **Process:** Codex design and code reviews, 241 tests, then a user freeze approval.
- **Unchanged:** no contract, hypothesis, roster, gate, lock, retry/OOM or W-bound change.
- **Not authorized here:** no server action except the reviewed test runs.
