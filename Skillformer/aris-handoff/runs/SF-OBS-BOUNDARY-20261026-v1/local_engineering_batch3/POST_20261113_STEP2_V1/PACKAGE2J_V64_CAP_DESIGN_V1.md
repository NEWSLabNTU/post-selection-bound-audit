# Package 2j: implementing amendment v6.4 (64,800 s cap), design V1 (2026-11-19)

中文摘要：
- **依据：** 修订 v6.4 V2，SHA-256 e4c19638…。文本复审 PASS（CODEX_REVIEW_ATTEMPT61），用户原话"确认 v6.4 e4c19638e528"。
- **要改的只有上限规则这一处：**
  - U = 38,400 步的非 E-det 批次，`limits.seconds` 必须正好是 64,800，并固定引用 v6.4 确认文本；
  - E-det 和其他批次仍然最多 21,600 秒、不带引用；
  - 新批次拒绝 36,000 秒和 v6.3 的引用。
- **改动位置：**
  - 冻结链 s2ei 的 common v26i（v63_cap_rule）；
  - prepare v2c（cap_rule 和配置键 v63）。
- **派生：** 按 2e、2i 的做法，派生链 s2ej 和 prepare v2d。
  - 只有 common 和 prepare 有功能改动；
  - gate、runner、accept、accept_evidence、bindings、执行器和撤回补完工具只改名字；
  - supervisor v17i 和 remote v18i 原样拷贝，不改名，所以运行时的进程树仍是 v17i；
  - 链 s2ei、prepare v2c 保持冻结。
- **其他时间限制都已逐一追踪：** stage v20 的调度和 run-one、训练进程自己的截止时间、训练边界、supervisor 的期限、动作窗口范围、7 天批准有效期，都直接取请求里的 `limits.seconds`，或从中推出。没有别处还卡在 36,000 秒。设计附有逐处表格。
- **测试：**
  - 上限规则两面都测，包括 64,799 和 64,801 秒；
  - 让一个 64,800 秒的请求一路走到调度器、训练截止时间和清理预留；
  - 在 241 上跑派生后的 2i 套件和 walk。
- **不改：** 合同、批次 E 的名单、门槛、锁、重试和 OOM 规则、W 的边界。Q2a 拆两批，不需要改代码，prepare 本来就接受一个分段的子集。

## 1. The rule today and the rule to implement
- **Today** (frozen; the v6.3 V2 pin is 092461d7…):
  - common v26i v63_cap_rule (lines 126-128, 354, 358-390) and prepare v2c cap_rule (lines 82-85, 168-191);
  - E-det: updates 960, ≤ 21,600 s, no pin;
  - U-length (38,400) non-E-det: exactly 36,000 s with the v63 pin;
  - otherwise: ≤ 21,600 s, no pin.
- **v6.4** (V2 text e4c19638e528c9c02d7b4c923705caeb5015265f41f1aec309efc60d92b37440):
  - E-det and other update counts: unchanged (≤ 21,600 s, no pin);
  - U-length non-E-det: exactly 64,800 s with a `v64` pin, whose bytes must hash to e4c19638…;
  - a config with seconds 36,000, any other value, a v63 pin, or no pin is refused for U-length batches.
- **Refusing old configs:**
  - prepare v2d replaces the config key `v63` with `v64` and bumps CONFIG_SCHEMA to a new version, so a v2c config (key set or schema) is refused;
  - common v26j reads `v64` and its own constants.
- **Batches outside this rule:** batches already generated under v2c / s2ei (b3 and earlier) keep verifying through their own frozen chains.

## 2. Timing limits on the 64,800 s path (traced; read-only)
| place | how it uses the per-run seconds | change |
|---|---|---|
| prepare v2c cap_rule (172-191) | exact rule 36,000 with v63 | v2d: exact 64,800 with v64 |
| common v26i task_config / v63_cap_rule (354, 358-390) | the same rule, checked on the pinned prepare config | v26j: the v64 rule |
| common v26i launch limits (414-449) | action_seconds within [t_max + guard + W_MIN, runs × (t_max + guard) + W_MAX], with W_MIN 4 h and W_MAX 72 h (line 130) | none: the range scales with t_max, and W bounds stay |
| bindings v2i batch() (99-104) | action_seconds = runs × (t_max + stage_guard) + W | none (name swap only) |
| common v26i approval checks (948-955) | expiry must cover action_seconds + margin; the approval must be at most 7 days old | none: this is what limits a batch to about 8 rows |
| stage v20 (428, 500, 718, 859) | run-one identity seconds == request seconds; admission needs seconds + GUARD_MARGIN; the child deadline is spawn + SPAWN_LIMIT + seconds + CHILD_GRACE | none (bundle file, unchanged) |
| formal_training_run_v17 run() (622-629) | deadline = min(started + request seconds, time to auth expiry) | none: the worker's own budget is the request's seconds |
| formal_training_boundary_v17 (197) | seconds finite and > 0 | none |
| supervisor v17i / remote v18i timeouts | derived from the plan's limits (proc.times(origin, timeouts(limits))) | none (byte copies) |

The design-time search for other per-run caps in the batch-E closure (prepare, common, P2B stage/roster/gates, the training run and boundary) found only the two rule sites. The code review re-runs this search on the derived files.

## 3. Derivation (P2J_BUILD_PARTS/derive_chain_s2ej.py)
- **Sources (frozen):**
  - CHAIN_S2EI (P2I_FROZEN_SHAS_20261117.txt);
  - P2E/prepare_step2_v2c.py;
  - P2I/finish_proven_withdraw_v1i.py.
- **Functional edits:**
  - **common v26j:**
    - V63_EXCERPT_SHA256/V63_SECONDS become V64_EXCERPT_SHA256 = e4c19638… and V64_SECONDS = 64800;
    - v63_cap_rule becomes v64_cap_rule, with the same structure, messages naming v6.4 and the config key `v64`;
    - prepared() imports prepare_step2_v2d from P2J.
  - **prepare v2d:**
    - CONFIG_SCHEMA is a new version;
    - CONFIG_KEYS swap `v63` for `v64`;
    - V64 constants; cap_rule returns "V64";
    - the config-shape check for `v64`.
- **Name swaps only:**
  - gate v26j, runner v26j, accept v17j, accept_evidence v2j, bindings v2j;
  - executor v16j, from v16i: records under EXECUTION_V16J;
  - finisher v1j, from v1i.
- **Byte copies, not renamed:**
  - supervisor v17i and remote v18i. Their bytes and names do not change, so the bundle file set equals b3's, and the own-tree probe pattern (supervisor v17i) stays valid.
  - The cross-chain refusal disclosed in P2I_SELF_CHECK_V1_ADDENDUM.md therefore does not arise between s2ei and s2ej trees: both run v17i, and own-tree identity is per batch through own_root.
- **Assertions:**
  - token counts per file body, as in 2i;
  - the 2i post-derivation sweep: no CHAIN_FILES member outside CHAIN_S2EJ names an s2ei module in code;
  - CHAIN_FILES names prepare_step2_v2d in P2J and the j files.

## 4. Tests
1. **Rule unit tests** (P2J/test_p2j_cap_v1.py; 241 CPU; prepare v2d and common v26j). Each case is checked by both prepare cap_rule and common v64_cap_rule:
   - U-length Q2a rows at 64,800 with the v64 pin: accepted;
   - refused cases:
     - 64,799 or 64,801;
     - 36,000 with v64;
     - 64,800 without a pin;
     - 64,800 with the v63 pin;
     - a pin to other bytes;
     - a v2c-schema config;
     - a config carrying the `v63` key;
   - E-det: 21,600 without a pin accepted; 64,800, or any pin, refused.
2. **Trace test.** A generated Q2a-shaped batch at 64,800 s, through the bindings v2j batch() and the launch plan checks:
   - action_seconds within the range;
   - stage v20's run-one identity seconds;
   - the formal_training_run_v17 deadline computation with a fixed clock: deadline = started + 64,800 when the expiry is later; the expiry otherwise;
   - the existing cleanup reserve, checked against the stage's GUARD_MARGIN.
3. **Derived 2i suites through s2ej** (derive_tests_p2j.py, as 2i did): p2jrem, p2jgate (T4c with finisher v1j), p2jreceipt (unchanged supervisor, run once more as a regression), p2jprobe (v16j equals v16i).
4. **Local walk walk_s2ej_v1:**
   - copies of the live policy and ledger;
   - a TEST Q2a-subset batch (b96N, eight main rows) generated by bindings v2j at 64,800 s with the v64 pin;
   - gate init, conflict, admission, register_launches;
   - an executor v16j launch with the injected LAUNCH_REFUSED reply, then the finisher path.

## 5. Q2a batches afterwards (not in this package)
- **Two batches** (amendment V2 item 3): eight main rows in four head pairs; then four main rows in two pairs followed by the three joint rows.
- **No code change needed:** prepare accepts a D6-ordered subset of a segment (v2c 330-334, unchanged in v2d).
- **The joint batch** must pin the user's recorded joint identity decision (prepare 391-398).
- **The Q1c gate** uses the pinned proceed record (E_B3/Q1C_PROCEED_q1c_r_f_1e4_1003.json, 681e0aa9…).
- **Per batch:** a per-action review and a delegated approval.

## 6. Scope and approvals
- **Basis:** amendment v6.4, confirmed by the user's words "确认 v6.4 e4c19638e528".
- **Process:** Codex design and code reviews, 241 tests, then a user freeze approval.
- **Unchanged:** no contract, hypothesis, roster, gate, lock, retry/OOM or W-bound change.
- **Not authorized here:** no server action except the reviewed test runs.
