# Amendment v6.3 (draft V1, 2026-11-16): uniform 10 h per-run cap for the U-length rows of batch E

中文摘要：
- **问题：** U 已确认为 38,400。批次 E 的执行链 s2e 规定单条最多 6 小时，来自用户 2026-11-09 的规定。修订 v6.2 写明，U = 38,400 时 output_only 行会遇到同样的速度问题，单条上限要在 E 之前单独决定。
  - 实测：output_only 最慢的一次（批次 1 的 1001），按速度推算跑满约 6.0 小时，正好顶到 6 小时上限；
  - joint 头在 38,400 步上从没测过。
- **用户决定（原话）：** "C: uniform 10 h"（2026-11-16，选项文件 E_RUN_CAP_OPTIONS_V1.md 的选项 C）。
- **本修订只做一件事：** 批次 E 里所有训练 U = 38,400 步的行，单条上限统一为 36,000 秒（10 小时），所有头一视同仁。E-det（960 步）和其他一切不变。
- **不变：**
  - 门槛、指标、学习率选择与锁定规则；
  - 登记的重试与两层 OOM 定义；
  - 时限失败的处理：在 10 小时上限下仍然撞线，照旧停下报告，需要用户另作决定。
- **需要披露：** 这是看过校准结果（包括各条的训练时长和 U）之后做的资源决定，但 E 的任何一条都还没跑过，上限也不依赖任何 E 结果。
- **正式网格：** 用户选 C 时，选项文件写明正式网格沿用同一个常数。正式网格的协议参数登记时，本常数一并写入；这里不改正式网格的任何东西。
- **实现要改代码：** 冻结的 common v26 里的 RUN_SECONDS_MAX 要改。另做一个 s2e 派生链，单独设计、单独复审。

## 1. Facts this amendment rests on
- **U:** confirmed 38,400 (U_SELECTED_UMAX) on 2026-11-16 by the user's words "确认 U=38400 851bea4e5801". Record: CAL_B2/U_RUN_20261116/U_CONFIRMATION.json, checked by u_approval_check_v2. Every batch E row trains U = 38,400 updates except E-det (960; e_roster_v2.EDET_UPDATES).
- **Current cap.** The only per-run cap in the frozen batch-E chain is CHAIN_S2E/a4_action_common_v26.py RUN_SECONDS_MAX = 6 × 3600 (line 108, enforced at line 328), from the user's 2026-11-09 rule "a run's hard cap at most 6 h". A local search of the batch-E closure found no other per-run cap; the implementation design re-verifies this.
- **Measured speed for 38,400 updates** (training seconds from the accepted provenance files and the batch-1 failure record; read-only):

  | head | run | training s | h | GPU |
  |---|---|---|---|---|
  | raw | ucal_raw_1001 / 1002 / 1003 (b1) | 9,523 / 6,496 / 7,986 | 2.6 / 1.8 / 2.2 | not recorded |
  | output_only | ucal_out_1001 / 1002 / 1003 (b2) | 9,875 / 11,213 / 15,243 | 2.7 / 3.1 / 4.2 | mostly free / shared 3-way late / shared 4-way |
  | output_only | ucal_out_1001 original (b1) | 30,320 updates in 17,018 s | pace → ≈ 21,550 s ≈ 6.0 h | not recorded |

  - joint_original has never been timed at 38,400 updates. Neither have q ego_only and ego_map.
- **Batch E rows at U = 38,400 (Q branch; e_roster_v2.expected_rows):**
  - Q1: 6 (3 raw, 3 output_only);
  - Q1c: 6 (3 raw, 3 output_only);
  - Q2a: 15 (6 raw, 6 output_only, 3 joint) or Q2b: 21 (9 raw, 9 output_only, 3 joint);
  - E-det: 3 rows of 960 updates.
- **A time-budget failure in E today:** eng_gates_v3 (batch E's classifier) classifies it as an OTHER stop (_other_cause → TIME_LIMIT), stop and report. No registered retry covers time limits.

## 2. Rules (in force only after review and the user's confirmation of this text; written before any batch E run)
1. **Scope.** Every batch E row whose registered updates equal U = 38,400, in every segment of the selected branch (Q1, Q1c, Q2a or Q2b) and every head (raw_waypoint, output_only_frozen_D, joint_original) and q. E-det rows (960 updates) keep the existing cap. Nothing outside batch E changes.
2. **Per-run cap.** T_E = 36,000 s (10 h) for every row in scope, the same for all heads and q.
   - The user's 6 h general cap is relaxed for these rows only.
   - Basis:
     - the slowest observed output_only pace projects to about 6.0 h, right at the old cap;
     - the joint head and the ego_only/ego_map inputs are untimed;
     - a uniform cap is neutral across heads.
   - The cap is an upper bound only. It changes no training schedule, update count, validation interval or gate.
3. **Windows and approvals.** Each batch's action window follows the chain's formula with T_E: n × (36,000 + guard) + W.
   - Each run authorization expiry must cover its batch's window with the chain's margins, and each launch request states the window, the expiry and the launch deadline explicitly.
   - A user approval is valid at most 7 days, so one batch holds at most about 16 such rows. Q2b's 21 rows therefore run as two batches, each reviewed and approved separately.
4. **Outcomes unchanged.**
   - A time-budget failure under T_E is still an OTHER stop (stop and report). There is no automatic extension, and no further cap change without a new user decision.
   - Numerical failure, gate failure, OOM and disconnect (registered retry, two-tier OOM), evidence handling and every other outcome keep their current rules.
5. **Not result-driven.**
   - T_E is fixed before any batch E run and depends on no batch E result.
   - It rests on calibration timings and on the untimed joint head, not on any V0 value.
6. **Formal grid.** The options document the user chose from states that the formal grid uses the same constant. That constant is to be recorded with the formal-grid protocol parameters, which the S1–S9 unlock requires anyway. This amendment changes nothing in the formal grid itself.

## 3. Disclosures
- **Exposure:** a post-calibration resource decision. At decision time the user had seen:
  - the U result and its m/g/G values (U_CONFIRMATION_PACKAGE.md);
  - the calibration classes (all six CAL_PASS);
  - the per-run training durations above.
  No batch E result exists.
- **Consequences:**
  - longer authorization windows per batch;
  - Q2b split into two batches;
  - GPU time is unchanged, because the cap only bounds;
  - batch E starts about one day later (this amendment, then the implementation design, code and reviews).
- **Precedent:** amendment v6.2 (a 10 h cap for the three calibration output_only rows; reviewed, then confirmed by the user).

## 4. Implementation (separate design and review; listed so the reviewer can judge feasibility)
- **Chain s2e** (common v26, gate/runner v26, supervisor v17, remote v18, accept v17, accept_evidence_v2, executor v16, bindings_s2_v2) is frozen with RUN_SECONDS_MAX = 21,600. A derived chain is needed in which the batch-E cap rule allows exactly 36,000 s for U-length rows and keeps the old maximum for E-det. Like 2d, it would be produced by a derive script with asserted replacements, and frozen 2b stays untouched.
- **prepare_step2_v2** (the E preparation) takes limits.seconds from its config. The design checks whether it needs a pinned v6.3 reference, as v6.2 did with its `v62` key, so that a 36,000 s config cannot be generated without this amendment.
- **Re-verify** that stage v20, run v17 and the training boundary impose no other cap; adjust the batch window bounds, W_MIN/W_MAX and approval-expiry checks for T_E.
- **Tests:**
  - the cap rule in both directions: 36,000 s accepted for U-length rows with the v6.3 pin; refused without the pin, above 36,000, below it for U-length rows if exactness is required, and for E-det;
  - the lifecycle through the derived chain;
  - a walk to the SSH boundary;
  - the 2b suites unchanged.

## 5. Unchanged
- the contract (r2);
- the confirmatory hypotheses, data roles, test split and the access rules for B;
- U and the calibration record;
- batch E's rows, grids, branch and lock rules, E-det, E-nf and the C10 gates;
- the registered retry rule and the two-tier OOM definition;
- the formal grid (section 2 item 6 only records the stated intent).

This amendment authorizes no training and no server action.
