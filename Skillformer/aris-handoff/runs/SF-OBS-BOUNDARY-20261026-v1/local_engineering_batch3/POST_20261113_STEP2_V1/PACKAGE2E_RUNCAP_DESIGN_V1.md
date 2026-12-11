# Package 2e: implementation design for amendment v6.3 (uniform 10 h per-run cap in batch E), V1 (2026-11-16)

中文摘要：
- **目标：** 落实已生效的修订 v6.3（V2，092461d7…）。批次 E 里训练 38,400 步的行，单条上限正好 36,000 秒；E-det 不变；没有 v6.3 钉住的文本，生成不出 36,000 秒的配置。
- **硬约束：** 第 2b 包冻结的执行链 s2e、prepare_step2_v2、stage v20 一律不改。第 2a、2c、2d 包也不碰。
- **核实结果：** 批次 E 里只有 common v26 第 328 行在管单条上限，其他地方都不管：
  - 训练边界 v17 只要求上限为正数，并且与授权里的上限相等；
  - stage v20 的 run-one 只拿请求自带的上限，去比剩余时间。
  窗口上下界已经随最长的单条上限自动放大，不需要改 W_MIN、W_MAX。
- **做法：** 两个生成脚本，对冻结源做断言替换：
  - prepare_step2_v2c：配置新增 `v63` 钉；双向上限规则；
  - 执行链 s2ec，7 个文件：common v26c（上限规则替换原来的 6 小时检查），以及引用 common 的 gate、runner、accept、accept_evidence、executor、bindings。
  stage v20、supervisor v17、remote v18 不变（不引用 common；服务器端没有新逻辑）。
- **Q2b 分批：**
  - 准备工具本来就支持行的子集；7 天批准上限也会拒绝过长的批次；
  - 分批时按登记顺序在两条主头的配对之间切开，joint 行留在后一批的最后；
  - 测试要证明两批都能生成、通过校验，而且顺序检查成立。
- **测试**（241，CPU）：
  - 上限规则的双向用例，在准备工具和 common 两边都测；
  - Q1 批次全流程；E-det 批次仍不超过 6 小时；Q2b 分两批；
  - 走查到 SSH 边界；
  - 2b 套件原样复跑；冻结清单复核。

## 1. What v6.3 V2 requires and where it is enforced
| v6.3 rule (section 2) | enforced in |
|---|---|
| item 1–2: exactly 36,000 s for every batch E row with updates = 38,400 (U), all heads and q | prepare_step2_v2c cap rule, re-checked by common v26c task_config (both read the generated requests) |
| item 2: E-det (960 updates) keeps the old maximum | same rule, other direction: E-det segments ≤ 21,600 s and no v63 pin |
| no 36,000 s without the confirmed text | the `v63` config pin (path + SHA) must equal V63_EXCERPT_SHA256 = 092461d79bdca9bed85d44cc26a9422186fd16365e3191d1d9ffab27abf2099f |
| item 3: windows and approvals | unchanged chain checks: t_max + guard + W_MIN ≤ action_seconds ≤ n × (t_max + guard) + W_MAX (W bounds not widened); the approval check (expiry − now > action_seconds + margin; expiry ≤ reply + 7 days); the launch-time authorization window check |
| item 3: Q2b split keeps order, pairing, references, lock | operator rule (section 3.4) + tests; each batch separately generated, reviewed and approved |
| item 4: outcomes unchanged | nothing in eng_gates_v3, the ledger, stage v20 or the runtime changes |

## 2. What stays frozen (verified, not assumed)
- 2b: chain s2e (common/gate/runner v26, supervisor v17, remote v18, accept v17, accept_evidence v2, executor v16, bindings_s2_v2), prepare_step2_v2, stage v20, eng_gates_v3, attempt_ledger_v2, e_attempt_schema_v2, e_roster_v2, make_e_plan_v1, lock/E-det tools. P2B_FROZEN_SHAS_20261115.txt is re-verified by the tests.
- 2a, 2c, 2d frozen lists: re-verified.
- **Search for other caps** (done for this design, repeated in the self-check):
  - CHAIN_S2E: RUN_SECONDS_MAX only at common v26 lines 108 and 328 (line 841 is the clock-freshness bound, unrelated);
  - formal_training_boundary_v17 lines 196–208: limits equal the authorization's, seconds positive and finite, no maximum;
  - formal_training_run_v17 line 628: the deadline is the request's own seconds;
  - stage v20 run_one lines 472–501: entry checks against the run's own seconds; no maximum.
  So the derived chain changes no server-side code: stage v20 and the bundle's server files stay as they are.

## 3. Components
### 3.1 prepare_step2_v2c (from prepare_step2_v2; P2E/; derive_prepare_v2c.py)
- CONFIG_KEYS adds `v63`: null or the pin {path, sha256} of the confirmed v6.3 text.
- Constants:
  - V63_EXCERPT_SHA256 (the V2 SHA above);
  - V63_SECONDS = 36,000;
  - U_LENGTH = 38,400;
  - GENERAL_SECONDS_MAX = 21,600 (unchanged value).
- **Cap rule (both directions)**, applied in build after the batch rows are fixed:
  - If the segment is an E-det segment, or any batch row's registered updates differ from U_LENGTH: limits.seconds ≤ 21,600 and v63 is null.
  - Otherwise (a non-E-det segment whose rows all train U_LENGTH updates): limits.seconds is exactly 36,000, v63 is not null, and the pinned file's bytes hash to V63_EXCERPT_SHA256.
  - A batch mixing E-det and U-length rows cannot occur (one segment per batch, already enforced); the rule refuses it anyway.
- Nothing else changes. The manifest records this tool's own SHA as before.

### 3.2 Chain s2ec (CHAIN_S2EC/; derive_chain_s2ec.py from frozen CHAIN_S2E)
- **common v26c:**
  - RUN_SECONDS_MAX stays (its comment cites v6.3). In task_config, the single `seconds <= RUN_SECONDS_MAX` check is replaced by `v63_cap_rule(prep_config_pin, spec, requests)`, the same rule as 3.1 read from the generated requests and the pinned prepare config.
  - The rule recomputes "U-length" from each request's training.updates and "E-det" from the spec's segment.
  - CHAIN_FILES and imports name the c files and prepare_step2_v2c (P2E on the path).
  - Command forms for the remote, supervisor and stage files stay v18/v17/v20.
- **gate v26c, runner v26c, accept v17c, accept_evidence v2c, executor v16c (EXECUTION_V16C), bindings_s2_v2c:** import swaps only, asserted.
- **Unchanged and still used:** supervisor v17, remote v18, stage v20.
- **Bundle check:** the design expects the server-file set to be unchanged. If check_bundle's composition includes chain file names that changed, the implementation states the exact bundle difference and a new bundle upload; the walk shows which.

### 3.3 Make-plan, lock, E-det, E-nf
Unchanged. E-nf (chain s2n) runs no training under this cap.

### 3.4 Q2b in two batches (only if the Q-b path is locked)
- **Order:** rows in the plan's D6 order. The first batch ends at a group boundary, so the two main heads of a (q, lr, seed, horizon, role) group are never split. Joint rows go last in the second batch.
- **Each batch:**
  - its own entry (b<n>) and its own config row list;
  - its continuation snapshot from the ledger at its generation;
  - the same registered lock and the same gates record.
- **Size:** the operator chooses the cut so that each batch's conservative envelope n × (36,000 + 660) + W, plus the approval margins, fits inside 7 days at launch. The chain's approval check refuses otherwise. Each launch request states its window, run authorization expiry and launch deadline.
- **Two-lane Q2:** two-lane execution (max_parallel 2 with the release-2 triple state) stays as approved. The envelope above is the conservative serial plan; a two-lane batch states its own window.

## 4. Tests (241, CPU, nice 10, 4 threads; walk local) — design obligations
1. **Cap rule, prepare_step2_v2c:**
   - accepted: a Q1 batch at 36,000 s with the v63 pin; an E-det batch at ≤ 21,600 without the pin;
   - refused (nothing written): Q1 at 21,600 or 35,999; 36,001; no pin; a pin to other bytes; E-det at 36,000; E-det with the pin.
2. **Cap rule, common v26c task_config:** the same refusals from a generated plan, with requests, spec and config altered in memory.
3. **Lifecycle through s2ec** (as life2b): a Q1 batch is prepared, then bindings, task_config, launch registration, stage-1 and stage-2 ledger steps. The frozen plan validates after each transition, and a second launch is refused.
4. **Q2b split:**
   - two batches generated from the same lock, each passing check_d6_order and task_config;
   - a cut inside a head pair refused;
   - joint rows last.
   Uses the life2b Q2 fixtures.
5. **Approval window:** a 16-row and a 21-row conservative envelope against the 7-day approval check. The 21-row batch's launch approval is refused, and each half is admissible.
6. **Walk** (walk_s2ec_v1 from walk_s2_v2): a Q1 batch's plan and bundle upload, launch and readback to the SSH boundary, on policy copies.
7. **Untouched:** the 2b suites (p2bunit, p2bledger, p2bprep, p2bedet, life2b) unchanged; the P2A/P2B/P2C/P2D/view-v2 frozen lists verify.

## 5. Decisions proposed here (engineering)
- The suffix "c" marks the cap line (prepare_step2_v2c, chain s2ec).
- One cap rule implementation, duplicated in prepare and common: the same constants, and the tests compare both.
- E-det keeps ≤ 21,600 s, not an exact value; v6.3 only says E-det keeps the existing cap.

## 6. Not decided here
- The Q2a/Q2b branch (the lock decides).
- Each batch's W and expiry (per-action approvals).
- The formal grid's chain (v6.3 item 6 records intent only).

This design authorizes no training and no server action.
