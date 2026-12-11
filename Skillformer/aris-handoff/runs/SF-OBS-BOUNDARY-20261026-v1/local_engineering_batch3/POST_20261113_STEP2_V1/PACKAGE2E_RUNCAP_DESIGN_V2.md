# Package 2e: implementation design for amendment v6.3 (uniform 10 h per-run cap in batch E), V2 (2026-11-16)

中文摘要（V2）：
- 设计复审第 1 轮（CODEX_REVIEW_ATTEMPT39）为 BLOCK，两项阻断都已对照冻结代码核实，成立。
  - **B1：** V1 让 common 从批次规格里读 segment，但冻结的规格里没有这个字段（stage v20 的 SPEC_KEYS 是精确集合）。
    - 修法：segment 取自已校验的准备配置；再用 common 现有的 e_row（经 make_e_plan_v1 的行生成器）逐条核对：每个请求的行属于这个段，步数也一致；
    - 服务器规格不加任何字段。
  - **B2：** V1 只把 7 个派生文件放进新目录，可 supervisor v17、remote v18 留在旧目录，而 common 的 bundle_files、chain_pins，runner 的 SOURCES，以及验收模块的 import，都按本目录定位它们。
    - 修法：派生脚本把这两个文件逐字节复制进新目录，并断言 SHA 等于冻结值。服务器上的文件名和字节都不变；
    - 测试在全新的独立进程里检查 import、命令行和载荷路径，进程里事先不加载任何 s2e 模块。
- 非阻断意见 1–6 一并吸收：
  - 措辞改为"没有另外固定的 6 小时上限"；
  - 批准测试要覆盖 local_hard 和时钟余量；
  - Q2b 分批由测试辅助核对完整覆盖、配对、参考和锁（check_d6_order 本身不拒绝在配对中间切开）；
  - 夹具改用 U = 38,400 并含 joint 行；
  - bundle 的文件和 SHA 表要实际核对。
- V1 原样保留。

## 0. Round 1 (CODEX_REVIEW_ATTEMPT39) to fixes
| finding | fix in V2 |
|---|---|
| B1 the batch spec has no segment (stage v20 SPEC_KEYS exact) | section 3.2: v63_cap_rule reads segment from the pinned, validated prepare config and cross-checks every request through common.e_row (make_e_plan_v1.segment_rows): one segment for all rows, equal to the config's, and each request's training.updates equal to its plan row's. No spec field is added; tests use the real generated spec (E-det and U-length) |
| B2 unchanged supervisor/remote not resolvable from the new folder | section 3.2: the derive script copies a4_detached_supervisor_v17.py and a4_detached_remote_v18.py byte-identically into CHAIN_S2EC, asserting the frozen SHAs; common.bundle_files/chain_pins, runner.SOURCES and the acceptor imports resolve there unchanged. Server names and bytes are unchanged. Test 8 runs imports, the CLI and payload generation in a fresh isolated process |
| NB1 positive-int checks, request/authorization equality, both live and frozen regeneration | kept; the rule runs inside prepare build, which both paths execute (3.1) |
| NB2 wording of the timing finding | section 2: "no additional fixed six-hour ceiling"; the 10 h is the hard run budget (setup, finalization and the run v17 worker reserve included) |
| NB3 approval protections | test 5 exercises local_hard, the clock and run-expiry margins, and elapsed time since the reply; 16 rows only conditionally admissible, 21 rows refused |
| NB4 Q2b split | section 3.4 and test 4: a split helper checks combined ordered coverage (disjoint, complete), intact head pairs, references and the common lock; check_d6_order alone does not reject a pair cut; the second batch is generated from the then-current authoritative ledger; stop/report between batches is kept |
| NB5 fixtures | test fixtures with consistent U = 38,400 sources, including joint rows and the joint identity decision; the existing U = 19,200 / 2b tests stay as separate regressions |
| NB6 bundle | test 8 compares the resulting bundle {name: sha256} map with chain s2e's: expected equal |

## 1. What v6.3 V2 requires and where it is enforced
| v6.3 rule (section 2) | enforced in |
|---|---|
| items 1–2: exactly 36,000 s for every batch E row with updates = 38,400, all heads and q | prepare_step2_v2c cap rule (3.1), re-checked by common v26c task_config (3.2) |
| item 2: E-det (960 updates) keeps the old maximum | the same rule's other direction: E-det segments ≤ 21,600 s and no v63 pin |
| no 36,000 s without the confirmed text | the `v63` config pin must hash to V63_EXCERPT_SHA256 = 092461d79bdca9bed85d44cc26a9422186fd16365e3191d1d9ffab27abf2099f |
| item 3: windows and approvals | unchanged chain checks: t_max + guard + W_MIN ≤ action_seconds ≤ n × (t_max + guard) + W_MAX (W bounds not widened); the approval check (local_hard, clock and margins; expiry ≤ reply + 7 days); the launch-time authorization window check |
| item 3: Q2b split keeps order, pairing, references, lock | operator procedure (3.4) with a verification helper and tests; each batch separately generated, reviewed and approved |
| item 4: outcomes unchanged | nothing in eng_gates_v3, the ledger, stage v20 or the runtime changes |

## 2. What stays frozen, and the timing trace
- **Frozen 2b:**
  - chain s2e: common/gate/runner v26, supervisor v17, remote v18, accept v17, accept_evidence v2, executor v16, bindings_s2_v2;
  - prepare_step2_v2, stage v20, eng_gates_v3, attempt_ledger_v2, e_attempt_schema_v2, e_roster_v2, make_e_plan_v1, and the lock and E-det tools.
  P2B_FROZEN_SHAS_20261115.txt is re-verified by the tests.
- **Also re-verified:** the 2a, 2c and 2d frozen lists, and the view v2 list.
- **Timing trace:** there is no additional fixed six-hour ceiling outside common v26.
  - CHAIN_S2E: RUN_SECONDS_MAX only at common v26 lines 108 and 328 (line 841 is the clock-freshness bound).
  - formal_training_boundary_v17 lines 196–208: limits equal the authorization's, seconds positive and finite.
  - formal_training_run_v17 line 628: the deadline is the request's own seconds, with run v17's worker reserve.
  - stage v20 run_one lines 472–501: the run's own seconds, bounded by the authorization and supervision deadlines.
  These remain effective limits. The 10 h is the hard run budget, not 10 h reserved for training alone. No server-side code changes.

## 3. Components
### 3.1 prepare_step2_v2c (from prepare_step2_v2; P2E/; derive_prepare_v2c.py)
- CONFIG_KEYS adds `v63`: null or {path, sha256} of the confirmed v6.3 text.
- **Constants:**
  - V63_EXCERPT_SHA256 (above);
  - V63_SECONDS = 36,000;
  - U_LENGTH = 38,400;
  - GENERAL_SECONDS_MAX = 21,600.
- **Cap rule.** In build, after the batch rows are fixed, so both live generation and frozen-snapshot regeneration run it:
  - **E-det segment** (config segment in EDET_SEGMENTS): every row's updates equal EDET_UPDATES; limits.seconds ≤ 21,600; v63 null.
  - **Non-E-det segment with all rows at U_LENGTH:** limits.seconds exactly 36,000; v63 not null; the pinned file hashes to V63_EXCERPT_SHA256.
  - **Non-E-det segment with rows not at U_LENGTH** (U = 19,200; not the confirmed U, kept for completeness): limits.seconds ≤ 21,600; v63 null.
  - Mixed updates in one batch are refused.
- The existing positive-int checks and the request/authorization limits equality are unchanged.

### 3.2 Chain s2ec (CHAIN_S2EC/; derive_chain_s2ec.py from frozen CHAIN_S2E)
- **common v26c:**
  - In task_config, the check `seconds <= RUN_SECONDS_MAX` is replaced by `v63_cap_rule(prep["config"], spec, requests)`. The rule:
    1. reads the pinned prepare config (json_pin), taking `segment` and `v63` from it;
    2. for every request: `seg_i, row = e_row(rid, request["training"]["updates"])` (the existing path through make_e_plan_v1.segment_rows), requiring seg_i == config segment and row updates == request updates;
    3. applies the 3.1 rule to the requests' limits.seconds and the v63 pin.
  - CHAIN_FILES and imports name the c files and prepare_step2_v2c (P2E on the path; `prepared` imports prepare_step2_v2c).
  - The supervisor, remote and stage entries keep v17/v18/v20.
- **gate v26c, runner v26c, accept v17c, accept_evidence v2c, executor v16c (EXECUTION_V16C), bindings_s2_v2c:** asserted import and name swaps only.
- **Byte-identical copies (B2):** a4_detached_supervisor_v17.py and a4_detached_remote_v18.py are copied from CHAIN_S2E into CHAIN_S2EC. The derive script asserts their SHAs equal the frozen ones before and after the copy.
  - With the copies in place, these all resolve inside CHAIN_S2EC with unchanged bytes and names:
    - common.bundle_files (HERE / supervisor) and common.chain_pins (CHAIN_FILES[...] = HERE);
    - runner.SOURCES (HERE / supervisor, HERE / remote);
    - the acceptors' `import a4_detached_remote_v18 / a4_detached_supervisor_v17` (CHAIN_S2EC first on sys.path).
  - The server receives the same files.
- **Bundle:** expected {name: sha256} equal to chain s2e's bundle for the same template and stage (test 8).

### 3.3 Make-plan, lock, E-det, E-nf
Unchanged. E-nf (chain s2n) runs no training under this cap.

### 3.4 Q2b in two batches (only if the Q-b path is locked)
- **Order:** rows in the plan's D6 order. The first batch ends at a group boundary, so the two main heads of a (q, lr, seed, horizon, role) group are never split. Joint rows go last in the second batch. check_d6_order validates each list and allows a singleton head; it does not reject a pair cut across batches. A new local helper, split_check (in the test and operator tooling, not in the chain), checks:
  - the two row lists are disjoint;
  - their concatenation equals the segment's D6-ordered rows;
  - no head pair is cut;
  - low-end references point to rows in the same or an earlier batch;
  - both batches pin the same registered lock and gates record.
- **Second batch:** generated from the authoritative ledger at that time (its own continuation snapshot). Stop and report between batches is kept: the second batch is not prepared while any first-batch row is pending or stopped, unless the user decides otherwise.
- **Size:** each batch's conservative envelope n × (36,000 + 660) + W plus the approval margins fits inside 7 days at launch; the chain's approval check refuses otherwise. Each launch request states its window, run authorization expiry and launch deadline.
- **Two-lane Q2:** stays as approved (release-2 triple state). A two-lane batch states its own window.

## 4. Tests (241, CPU, nice 10, 4 threads; walk local) — design obligations
1. **Cap rule, prepare_step2_v2c, with U = 38,400 fixtures:**
   - accepted: a Q1 batch at 36,000 s with the v63 pin; an E-det batch at ≤ 21,600 without the pin;
   - refused (nothing written): Q1 at 21,600 or 35,999; 36,001; no pin; a pin to other bytes; E-det at 36,000; E-det with the pin; mixed updates.
2. **Cap rule, common v26c task_config,** on the real generated spec and requests (Q1 and E-det): the same refusals with config and requests altered in memory, and a request whose e_row segment differs from the config's.
3. **Lifecycle through s2ec** (as life2b; Q1, Q1c and E-det): prepare, bindings, task_config, launch registration, stage-1 and stage-2 ledger steps. The frozen plan validates after each transition, and a second launch is refused.
4. **Q2b split** (new U = 38,400 Q2 fixtures with joint rows and the joint identity decision):
   - two batches from the same lock, each passing check_d6_order and task_config, and split_check passing;
   - split_check refusing a pair cut, overlapping or missing rows, and a reference to a later batch.
5. **Approval window:**
   - the approval validation with local_hard, the clock offset, the run-expiry margins and elapsed time since the reply;
   - a 16-row batch admissible only with a short W and an immediate launch, refused when the launch is delayed;
   - a 21-row batch refused; each Q2b half admissible.
6. **Walk** (walk_s2ec_v1 from walk_s2_v2): a Q1 batch's plan and bundle upload, launch and readback to the SSH boundary, on policy copies.
7. **Untouched:** the 2b suites (p2bunit, p2bledger, p2bprep, p2bedet, life2b, with their U = 19,200 fixtures) unchanged; the P2A/P2B/P2C/P2D/view-v2 frozen lists verify.
8. **Fresh-process isolation** (B2):
   - a new Python process with only CHAIN_S2EC (and the chain's own path setup) imports gate, runner, executor, bindings and the acceptors;
   - it runs the bindings CLI and the runner's launch and readback payload generation, with no s2e module preloaded;
   - it asserts every module file resolves inside CHAIN_S2EC (or the closure folders), and that the bundle and payload source maps equal chain s2e's for supervisor and remote.

## 5. Decisions proposed here (engineering)
- The suffix "c" marks the cap line.
- One cap rule, duplicated in prepare and common with the same constants; the tests compare both.
- E-det keeps ≤ 21,600 s, not an exact value.
- Byte-identical copies instead of cross-folder resolution, which keeps the frozen chain's own paths untouched.

## 6. Not decided here
- The Q2a/Q2b branch (the lock decides).
- Each batch's W and expiry (per-action approvals).
- The formal grid's chain (v6.3 item 6 records intent only).

This design authorizes no training and no server action.
